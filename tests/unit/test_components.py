"""Component tests: grouping repeated structures in the scanner, BaseComponent at runtime, the generator's
component classes, and verify/fix on component locators. All offline, against tests/unit/fixtures."""

from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from framework.base_component import BaseComponent
from framework.base_page import BasePage
from framework.config import SiteConfig
from framework.locator_spec import LocatorSpec, load_components, load_locators
from framework.naming import component_members, plural
from generator.render import generate_site
from scanner import scan_page, write_locator_file
from scanner.components import SIMILARITY, cluster_siblings, similarity
from scanner.extract import COMPONENT_ATTR, SCAN_ATTR
from scanner.fix import apply_fixes
from scanner.verify import check_page_object, find_page_object, load_ignore, verify_page

FIXTURE = Path(__file__).parent / "fixtures" / "components.html"
VARIANTS = Path(__file__).parent / "fixtures" / "components_variants.html"
SITE = SiteConfig(name="demo", base_url="https://example.test", pages={"shop": "/shop"})


@pytest.fixture
def scan(page: Page):
    page.set_content(FIXTURE.read_text())
    return scan_page(page)


@pytest.fixture
def product(scan):
    assert [c.name for c in scan.components] == ["product"]
    return scan.components[0]


@pytest.fixture
def locator_file(page: Page, scan, tmp_path: Path) -> Path:
    """The fixture page's locator file, as pom-scan writes it."""
    path = tmp_path / "sites" / "demo" / "locators" / "shop.yaml"
    write_locator_file(path, "shop", "https://example.test/shop", scan.suggestions, scan.components)
    return path


# --- scanner: grouping -----------------------------------------------------------------------------


def test_cards_become_one_component_with_a_shared_root(product):
    assert product.root == LocatorSpec("test_id", "product", attribute="data-test")
    assert product.matches == 3
    assert product.root_fallbacks == [LocatorSpec("css", "li.card")]  # role=listitem also hits the social links
    assert product.class_name == "Product"


def test_component_locators_are_shared_by_every_instance(product):
    slots = {s.name: s.spec for s in product.locators}
    assert slots == {
        "image": LocatorSpec("role", "img"),  # bare role: the alt text differs per card
        "link": LocatorSpec("role", "link"),
        "price": LocatorSpec("test_id", "price", attribute="data-test"),  # prefix-free name
        # role=button alone also matches the qty buttons, so the shared name is needed
        "add_to_cart_button": LocatorSpec("role", "button", name="Add to cart"),
    }
    price = next(s for s in product.locators if s.name == "price")
    assert LocatorSpec("css", "span.price") in price.fallbacks


def test_per_item_values_are_never_used(product):
    for spec in [s.spec for s in product.locators] + [f for s in product.locators for f in s.fallbacks]:
        assert "backpack" not in repr(spec).lower() and "$" not in repr(spec)


def test_nested_repeats_without_a_shared_locator_are_skipped_not_dropped(product):
    assert product.skipped == ["button Decrease", "button Increase"]


def test_card_elements_leave_the_flat_list_and_small_repeats_stay(scan):
    flat = {s.name for s in scan.suggestions}
    assert {"home_link", "menu_button", "x_link", "facebook_link"} <= flat
    assert not [name for name in flat if "add" in name or "price" in name or "backpack" in name]
    assert not flat & component_members("product")


def test_flat_scan_keeps_everything(page: Page):
    page.set_content(FIXTURE.read_text())
    result = scan_page(page, components=False)
    assert result.components == []
    assert any(s.spec == LocatorSpec("test_id", "add-backpack", attribute="data-test") for s in result.suggestions)


def test_scan_cleans_up_both_marker_attributes(page: Page, scan):
    assert page.locator(f"[{SCAN_ATTR}], [{COMPONENT_ATTR}]").count() == 0


def test_locator_file_round_trips_components(locator_file):
    component = load_components(locator_file)["product"]
    assert component.root.spec == LocatorSpec("test_id", "product", attribute="data-test")
    assert component.root.matches == 3
    assert component.root.fallbacks == [LocatorSpec("css", "li.card")]
    assert set(component.locators) == {"image", "link", "price", "add_to_cart_button"}
    assert "price" not in load_locators(locator_file)  # component locators stay out of the page's own


# --- scanner: grouping cards that differ ------------------------------------------------------------


@pytest.fixture
def variants(page: Page):
    page.set_content(VARIANTS.read_text())
    result = scan_page(page)
    return {c.name: c for c in result.components}, {s.name for s in result.suggestions}


def test_cards_with_extra_or_missing_elements_stay_one_component(variants):
    components, _ = variants
    product = components["product"]
    assert product.root == LocatorSpec("test_id", "product", attribute="data-test")
    assert product.matches == 4  # the "Sale" card and the sold-out card included


def test_slots_are_aggregated_across_every_card(variants):
    components, _ = variants
    product = components["product"]
    slots = {s.name: s for s in product.locators}
    assert {name: s.spec for name, s in slots.items()} == {
        "image": LocatorSpec("role", "img"),
        "link": LocatorSpec("role", "link"),
        # data-test="price" is missing from the sold-out card; span.price finds all four, so it wins
        "price": LocatorSpec("css", "span.price"),
        "add_to_cart_button": LocatorSpec("role", "button"),  # bare role: one button per card
    }
    assert [(name, s.optional, s.present_in) for name, s in slots.items() if s.optional] == [
        ("add_to_cart_button", True, 3)]
    # Fallbacks find exactly the same elements as the chosen locator.
    assert LocatorSpec("role", "button", name="Add to cart") in slots["add_to_cart_button"].fallbacks
    assert LocatorSpec("test_id", "price", attribute="data-test") not in slots["price"].fallbacks


def test_an_element_in_one_card_only_is_skipped(variants):
    components, _ = variants
    assert components["product"].skipped == ["span Sale"]  # indistinguishable from per-item content


def test_per_item_values_are_never_used_across_variants(variants):
    components, _ = variants
    specs = [spec for c in components.values() for s in c.locators for spec in [s.spec, *s.fallbacks]]
    for name in ("backpack", "bike", "onesie", "jacket", "ana", "ben", "$"):
        assert not [spec for spec in specs if name in repr(spec).lower()], name


def test_cards_without_test_ids_group_by_similar_structure(variants):
    components, _ = variants
    review = components["review"]
    assert review.matches == 3  # one review has an extra image, one has no author link
    slots = {s.name: s for s in review.locators}
    assert set(slots) == {"helpful_button", "report_button", "link"}
    # The link is missing from the first review but found in the other two.
    assert (slots["link"].spec, slots["link"].optional, slots["link"].present_in) == (LocatorSpec("role", "link"), True, 2)
    assert review.skipped == []


def test_unrelated_siblings_with_the_same_tag_do_not_merge(variants):
    components, flat = variants
    assert set(components) == {"product", "review"}
    assert {"user_input", "password_input", "sign_in_button", "terms_link", "privacy_link"} <= flat
    assert not [name for name in flat if "price" in name or "add" in name or "badge" in name]


@pytest.fixture
def variants_file(page: Page, tmp_path: Path) -> Path:
    page.set_content(VARIANTS.read_text())
    result = scan_page(page)
    path = tmp_path / "sites" / "demo" / "locators" / "shop.yaml"
    write_locator_file(path, "shop", "https://example.test/shop", result.suggestions, result.components)
    return path


def test_optional_locators_round_trip(variants_file: Path):
    assert "unique: true\n        optional: true\n        present_in: 3\n" in variants_file.read_text()
    product = load_components(variants_file)["product"]
    button = product.locators["add_to_cart_button"]
    assert (button.optional, button.present_in) == (True, 3)
    assert (product.locators["price"].optional, product.locators["price"].present_in) == (False, None)


def test_optional_slot_missing_from_some_instances_is_not_drift(page: Page, variants_file: Path):
    assert _verify(page, VARIANTS.read_text(), variants_file) == {}
    # One more card without the button: still fine.
    html = VARIANTS.read_text().replace('<button data-test="add-onesie">Add to cart</button>', "")
    assert _verify(page, html, variants_file) == {}


def test_optional_slot_missing_from_every_instance_is_broken(page: Page, variants_file: Path):
    html = VARIANTS.read_text()
    for item in ("backpack", "bike-light", "onesie"):
        html = html.replace(f'<button data-test="add-{item}">Add to cart</button>', "")
    drift = _verify(page, html, variants_file)
    assert drift["product.add_to_cart_button"].kind == "broken"
    assert drift["product.add_to_cart_button"].detail == "matches nothing in any instance"


def test_required_slot_missing_from_some_instances_is_still_broken(page: Page, variants_file: Path):
    html = VARIANTS.read_text().replace('<span class="price" data-test="price">$9.99</span>', "")
    assert _verify(page, html, variants_file)["product.price"].detail.startswith("missing in 1 of 4")


def test_optional_slot_falls_back_and_fix_keeps_the_optional_keys(page: Page, variants_file: Path):
    # A second button in every card that has one makes bare role=button ambiguous; the named role still works.
    html = VARIANTS.read_text().replace(">Add to cart</button>", ">Add to cart</button><button>Wishlist</button>")
    drift = _verify(page, html, variants_file)
    button = drift["product.add_to_cart_button"]
    assert button.kind == "ambiguous"
    assert button.new == LocatorSpec("role", "button", name="Add to cart")

    apply_fixes(variants_file, [button])
    entry = load_components(variants_file)["product"].locators["add_to_cart_button"]
    assert entry.spec == LocatorSpec("role", "button", name="Add to cart")
    assert (entry.optional, entry.present_in) == (True, 3)


def test_generated_component_documents_optional_properties(variants_file: Path, tmp_path: Path):
    config = tmp_path / "config"
    config.mkdir()
    (config / "demo.yaml").write_text("base_url: https://example.test\npages:\n  shop: /shop\n")
    generate_site("demo", sites_dir=tmp_path / "sites", config_dir=config)
    source = (tmp_path / "sites" / "demo" / "pages" / "shop_page.py").read_text()
    compile(source, "shop_page.py", "exec")
    assert '"""Optional: not in every product (in 3 of 4 when scanned)."""' in source
    assert source.count('"""Optional:') == 2  # add_to_cart_button and the review link


# --- verify: new component locators -----------------------------------------------------------------


def _with_badge_in_card_3(html: str) -> str:
    return html.replace('<img src="onesie.png" alt="Onesie" data-test="img-onesie">',
                        '<img src="onesie.png" alt="Onesie" data-test="img-onesie">\n'
                        '      <span class="badge" data-test="badge">Sale</span>')


def test_element_in_some_instances_is_suggested_as_an_optional_locator(page: Page, variants_file: Path):
    drift = _verify(page, _with_badge_in_card_3(VARIANTS.read_text()), variants_file)
    assert set(drift) == {"product.badge"}
    badge = drift["product.badge"]
    assert (badge.kind, badge.component, badge.optional, badge.present_in) == ("new", "product", True, 2)
    assert badge.new == LocatorSpec("test_id", "badge", attribute="data-test")
    assert badge.detail == "new in 2 of 4 instances (optional)"
    assert badge.to_dict()["name"] == "product.badge" and badge.to_dict()["optional"] is True


def test_new_component_locator_is_fixed_into_the_component(page: Page, variants_file: Path):
    html = _with_badge_in_card_3(VARIANTS.read_text())
    apply_fixes(variants_file, list(_verify(page, html, variants_file).values()))
    text = variants_file.read_text()
    assert "      badge:  # added by pom-scan --verify\n" in text
    badge = load_components(variants_file)["product"].locators["badge"]
    assert (badge.spec, badge.optional, badge.present_in) == (
        LocatorSpec("test_id", "badge", attribute="data-test"), True, 2)
    assert "badge" not in load_locators(variants_file)
    assert _verify(page, html, variants_file) == {}


def test_element_in_every_instance_is_suggested_as_a_required_locator(page: Page, variants_file: Path):
    html = VARIANTS.read_text().replace('<div class="title">', '<span data-test="rating">4.5</span><div class="title">')
    rating = _verify(page, html, variants_file)["product.rating"]
    assert (rating.kind, rating.optional, rating.present_in) == ("new", False, None)
    assert rating.detail == "new in every instance"


def test_component_ignore_stops_suggestions(page: Page, variants_file: Path):
    text = variants_file.read_text()
    assert "\n  product:\n" in text
    variants_file.write_text(text.replace("\n  product:\n", "\n  product:\n    ignore:\n    - span.badge\n", 1))
    assert load_components(variants_file)["product"].ignore == [LocatorSpec("css", "span.badge")]
    assert _verify(page, _with_badge_in_card_3(VARIANTS.read_text()), variants_file) == {}


def test_renamed_slot_without_a_working_fallback_is_paired_with_its_new_locator(page: Page, locator_file: Path):
    # data-test="price" -> "product-price" (same derived name once the prefix is stripped), and the class
    # changes too, so the saved span.price fallback no longer works.
    html = FIXTURE.read_text().replace('class="price" data-test="price"', 'class="amount" data-test="product-price"')
    drift = _verify(page, html, locator_file)
    assert set(drift) == {"product.price"}
    price = drift["product.price"]
    assert price.kind == "broken" and price.detail.endswith("the scanner found the same element under a new locator")
    assert price.new == LocatorSpec("test_id", "product-price", attribute="data-test")
    apply_fixes(locator_file, [price])
    assert _verify(page, html, locator_file) == {}


def test_property_stubs_for_new_component_locators_go_under_their_class(tmp_path: Path):
    from scanner.report import property_stubs
    from scanner.verify import Finding, PageReport

    report = PageReport("demo", "shop", "https://example.test/shop", tmp_path / "shop.yaml",
                        page_object=tmp_path / "shop_page.py", page_object_locs=frozenset({"title"}),
                        component_classes={"product": ("Product", frozenset({"price"}))})
    applied = [Finding("new", "badge", "", component="product", optional=True, present_in=2),
               Finding("new", "price", "", component="product", optional=False),  # already in the class
               Finding("new", "x", "", component="review"),  # no class for it in the module
               Finding("new", "menu_button", "")]
    stubs = property_stubs(report, applied)
    assert stubs == (
        '    @property\n    def menu_button(self) -> Locator:\n        return self.loc("menu_button")\n\n'
        "    # in class Product:\n"
        '    @property\n    def badge(self) -> Locator:\n        """Optional: not in every instance."""\n'
        '        return self.loc("badge")\n'
    )


def _sibling(tag="li", paths=("li", "li>img", "li>a", "li>span", "li>button"), classes=(), test_ids=None):
    return {"tag": tag, "paths": list(paths), "classes": list(classes), "test_ids": test_ids or {}, "marked": 3}


def test_similarity_is_jaccard_of_paths_and_root_classes():
    card = _sibling(classes=["card"])
    assert similarity(card, card) == 1.0
    assert similarity(card, _sibling(classes=["card"], paths=["li", "li>img", "li>a", "li>span", "li>button",
                                                              "li>div"])) == 6 / 7
    assert similarity(_sibling(paths=["div", "div>input"]), _sibling(paths=["div", "div>a"])) == 1 / 3


def test_cluster_siblings():
    card = _sibling()
    badge_card = _sibling(paths=card["paths"] + ["li>div", "li>div>span"])
    other = _sibling(paths=["li", "li>p"])
    assert cluster_siblings([card, badge_card, card, other]) == [[0, 1, 2], [3]]
    # Different tags never cluster, even with identical structure.
    assert cluster_siblings([card, _sibling(tag="div")]) == [[0], [1]]
    # A shared root test id groups siblings whose structure differs a lot.
    ids = {"data-test": "product"}
    assert cluster_siblings([_sibling(test_ids=ids), _sibling(paths=["li", "li>p"], test_ids=ids)]) == [[0, 1]]
    # The threshold is the boundary.
    assert similarity(card, badge_card) < 1 and cluster_siblings([card, badge_card], threshold=1.0) == [[0], [1]]
    assert SIMILARITY <= similarity(card, badge_card)


CUSTOM_ELEMENTS = """<!doctype html><html><body>
  <article-list>
    <article-card><a class="author" href="/u/ana">ana</a><button>♥ 3</button><a class="title" href="/a/1">One</a></article-card>
    <article-card><a class="author" href="/u/ben">ben</a><button>♥ 0</button><a class="title" href="/a/2">Two</a></article-card>
    <article-card><a class="author" href="/u/cy">cy</a><button>♥ 9</button><a class="title" href="/a/3">Three</a></article-card>
  </article-list>
</body></html>"""


def test_custom_element_cards_without_classes_or_test_ids_become_a_component(page: Page):
    # Like Angular's <app-article-preview>: no class, test id, role or parent id to build a root from.
    page.set_content(CUSTOM_ELEMENTS)
    [card] = scan_page(page).components
    assert (card.name, card.root, card.matches) == ("article_card", LocatorSpec("css", "article-card"), 3)
    assert {s.name: s.spec for s in card.locators} == {
        "author_link": LocatorSpec("css", "a.author"),
        "button": LocatorSpec("role", "button"),  # the name is a per-item count: bare role
        "title_link": LocatorSpec("css", "a.title"),
    }


def test_plural():
    assert [plural(n) for n in ("product", "entry", "box", "day")] == ["products", "entries", "boxes", "days"]


# --- runtime: BaseComponent ------------------------------------------------------------------------


def _classes(locator_file: Path):
    class Product(BaseComponent):
        COMPONENT_NAME = "product"
        LOCATORS_FILE = locator_file

        @property
        def price(self):
            return self.loc("price")

    class ShopPage(BasePage):
        PAGE_NAME = "shop"
        LOCATORS_FILE = locator_file

    return Product, ShopPage


def test_component_locators_resolve_inside_one_instance(page: Page, locator_file: Path):
    Product, ShopPage = _classes(locator_file)
    shop = ShopPage(page, SITE)
    expect(shop.component_roots("product")).to_have_count(3)
    expect(shop.component(Product, has_text="Bike Light").price).to_have_text("$9.99")
    assert [p.price.inner_text() for p in shop.components(Product)] == ["$29.99", "$9.99", "$7.99"]


def test_component_over_all_roots_gives_list_locators(page: Page, locator_file: Path):
    Product, ShopPage = _classes(locator_file)
    all_cards = Product(ShopPage(page, SITE).component_roots("product"))
    expect(all_cards.price).to_have_count(3)


def test_unknown_component_locator_names_the_available_ones(page: Page, locator_file: Path):
    Product, ShopPage = _classes(locator_file)
    with pytest.raises(KeyError, match=r"No locator named 'size' in component 'product'.*'price'"):
        Product(ShopPage(page, SITE).component_roots("product")).loc("size")


# --- generator -------------------------------------------------------------------------------------


@pytest.fixture
def generated(locator_file: Path, tmp_path: Path) -> tuple[str, str]:
    config = tmp_path / "config"
    config.mkdir()
    (config / "demo.yaml").write_text("base_url: https://example.test\npages:\n  shop: /shop\n")
    generate_site("demo", sites_dir=tmp_path / "sites", config_dir=config)
    site = tmp_path / "sites" / "demo"
    return (site / "pages" / "shop_page.py").read_text(), (site / "tests" / "test_shop_smoke.py").read_text()


def test_generated_page_object_has_a_component_class(generated):
    source, smoke = generated
    compile(source, "shop_page.py", "exec")
    compile(smoke, "test_shop_smoke.py", "exec")
    assert "class Product(BaseComponent):" in source
    assert 'COMPONENT_NAME = "product"' in source
    for slot in ("image", "link", "price", "add_to_cart_button"):
        assert f'return self.loc("{slot}")' in source
    assert "def products(self) -> Locator:" in source
    assert "def product_list(self) -> list[Product]:" in source
    assert "def product(self, has_text: str) -> Product:" in source
    assert source.index("class Product(") < source.index("class ShopPage(")
    assert "expect(shop_page.products.first).to_be_visible()" in smoke


# --- verify / fix ----------------------------------------------------------------------------------


def _verify(page: Page, html: str, locator_file: Path) -> dict:
    page.set_content(html)
    findings = verify_page(page, load_locators(locator_file), load_ignore(locator_file),
                           load_components(locator_file))
    return {f.label: f for f in findings}


def test_unchanged_page_has_no_component_drift(page: Page, locator_file: Path):
    assert _verify(page, FIXTURE.read_text(), locator_file) == {}


def test_component_drift_is_reported_per_instance_and_fixed(page: Page, locator_file: Path):
    html = FIXTURE.read_text()
    html = html.replace('data-test="price"', 'data-test="cost"')  # renamed in every card
    first_card_end = html.index("</li>") + len("</li>")
    html = html[: html.index('    <li class="card"')] + html[first_card_end:]  # one card fewer
    drift = _verify(page, html, locator_file)

    price = drift["product.price"]
    assert price.kind == "broken" and price.component == "product"
    assert price.new == LocatorSpec("css", "span.price")  # the fallback works in every card
    count = drift["product"]
    assert count.kind == "list_count" and count.matches == 2
    assert not [f for f in drift.values() if f.kind == "new"]  # card internals are covered

    apply_fixes(locator_file, list(drift.values()))
    component = load_components(locator_file)["product"]
    assert component.locators["price"].spec == LocatorSpec("css", "span.price")
    assert component.root.matches == 2
    assert _verify(page, html, locator_file) == {}


def test_slot_missing_in_some_instances_is_broken(page: Page, locator_file: Path):
    html = FIXTURE.read_text().replace('<button data-test="add-onesie">Add to cart</button>', "")
    drift = _verify(page, html, locator_file)
    assert drift["product.add_to_cart_button"].detail.startswith("missing in 1 of 3 instances")


def test_page_object_component_classes_are_checked(locator_file: Path, tmp_path: Path):
    pages = tmp_path / "pages"
    pages.mkdir()
    (pages / "shop_page.py").write_text(
        "class Product(BaseComponent):\n"
        '    COMPONENT_NAME = "product"\n'
        "    def size(self):\n"
        '        return self.loc("size")\n'
        "class Review(BaseComponent):\n"
        '    COMPONENT_NAME = "review"\n'
        "class ShopPage(BasePage):\n"
        '    PAGE_NAME = "shop"\n'
        "    def cards(self):\n"
        '        return self.component_roots("product")\n'
    )
    info = find_page_object(pages, "shop")
    findings = check_page_object(info, load_locators(locator_file), locator_file, load_components(locator_file))
    assert sorted(f.label for f in findings) == ["product.size", "review"]
    assert all(f.kind == "missing_key" for f in findings)
