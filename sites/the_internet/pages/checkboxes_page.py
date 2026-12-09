"""Page object for the the_internet "checkboxes" page.

Scaffolded by pom-generate, then edited by hand. The scanner flagged the checkboxes as not unique
(they have no label, id or name), so the YAML holds one locator for all of them and this class picks
one by position. Position is the only thing that tells them apart on this page.
"""

from pathlib import Path
from typing import Self

from playwright.sync_api import Locator

from framework.base_page import BasePage


class CheckboxesPage(BasePage):
    PAGE_NAME = "checkboxes"
    LOCATORS_FILE = Path(__file__).parent.parent / "locators" / "checkboxes.yaml"

    # --- Locators ------------------------------------------------------------------------------

    @property
    def checkboxes(self) -> Locator:
        return self.loc("checkboxes")

    def checkbox(self, index: int) -> Locator:
        """0-based. nth() is acceptable here: the checkboxes have nothing else to identify them."""
        return self.checkboxes.nth(index)

    # --- Actions -------------------------------------------------------------------------------

    def set_checked(self, index: int, checked: bool) -> Self:
        self.checkbox(index).set_checked(checked)
        return self
