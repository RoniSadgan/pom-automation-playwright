// MockSocial: a local practice app. All state lives in this browser's localStorage, so every
// fresh Playwright context starts from the same seed data and nothing is shared between runs.
(() => {
  "use strict";

  const DEMO_USER = { email: "demo@mocksocial.test", password: "Demo123!" };
  const KEYS = { session: "mocksocial.session", posts: "mocksocial.posts.v2", settings: "mocksocial.settings" };
  const DEFAULT_SETTINGS = { displayName: "Demo User", bio: "Exploring MockSocial one locator at a time.", theme: "light", emailNotifications: true };
  const ME = "demo";

  // Mock users. The signed-in demo user's name and bio come from settings instead.
  const USERS = {
    demo: { handle: "@demo", badge: "You", hue: 262 },
    ada: { name: "Ada Tester", handle: "@adatests", badge: "QA Lead", hue: 330 },
    grace: { name: "Grace Locator", handle: "@gracel", badge: "Automation", hue: 190 },
    linus: { name: "Linus Pipeline", handle: "@linus_ci", badge: "DevOps", hue: 28 },
    maya: { name: "Maya Pixel", handle: "@mayapixel", badge: "Designer", hue: 145 },
  };

  const SEED_POSTS = [
    { id: 5, authorId: "maya", at: "2026-12-10T16:45:00Z", likes: 12, liked: false,
      body: "Shipped a new color system today 🎨 Every button now has a visible focus ring. #design #a11y",
      comments: [
        { id: 51, authorId: "ada", at: "2026-12-10T17:02:00Z", body: "Focus rings make keyboard testing so much easier 🙌" },
        { id: 52, authorId: "linus", at: "2026-12-10T17:20:00Z", body: "Visual regression baseline updated. No surprises." },
      ] },
    { id: 4, authorId: "ada", at: "2026-12-10T09:12:00Z", likes: 4, liked: false,
      body: "Flaky tests are just tests that haven't told you their secret yet. #testing #flaky",
      comments: [{ id: 41, authorId: "linus", at: "2026-12-10T09:40:00Z", body: "Retries hide secrets. Traces reveal them." }] },
    { id: 3, authorId: "grace", at: "2026-12-09T14:30:00Z", likes: 7, liked: false,
      body: "Prefer roles and test ids over brittle CSS. #playwright #locators",
      comments: [
        { id: 31, authorId: "ada", at: "2026-12-09T14:51:00Z", body: "data-testid gang 💜" },
        { id: 32, authorId: "maya", at: "2026-12-09T15:05:00Z", body: "Roles first, then test ids. Users don't see CSS classes!" },
      ] },
    { id: 2, authorId: "linus", at: "2026-12-08T19:05:00Z", likes: 9, liked: false,
      body: "CI went green on the first try. Screenshot taken for posterity. #ci",
      comments: [{ id: 21, authorId: "grace", at: "2026-12-08T19:30:00Z", body: "Frame it and hang it in the office." }] },
    { id: 1, authorId: "demo", at: "2026-12-08T08:00:00Z", likes: 1, liked: false,
      body: "Hello, MockSocial! 👋 #hello",
      comments: [{ id: 11, authorId: "ada", at: "2026-12-08T08:15:00Z", body: "Welcome aboard!" }] },
  ];

  const read = (key, fallback) => {
    try { const v = localStorage.getItem(key); return v === null ? fallback : JSON.parse(v); } catch { return fallback; }
  };
  const write = (key, value) => localStorage.setItem(key, JSON.stringify(value));
  const $ = (testId, root = document) => root.querySelector(`[data-testid="${testId}"]`);
  const settings = () => ({ ...DEFAULT_SETTINGS, ...read(KEYS.settings, {}) });

  const page = document.body.dataset.page;
  const signedIn = read(KEYS.session, null) !== null;
  if (page !== "login" && !signedIn) { location.replace("/login"); return; }
  if (page === "login" && signedIn) { location.replace("/feed"); return; }

  document.documentElement.dataset.theme = settings().theme;

  // --- helpers ----------------------------------------------------------------------------------

  function user(id) {
    const u = USERS[id] || { name: "Unknown", handle: "@unknown", badge: "Member", hue: 220 };
    return id === ME ? { ...u, name: settings().displayName } : u;
  }

  function initials(name) {
    return name.split(/\s+/).filter(Boolean).slice(0, 2).map((w) => w[0].toUpperCase()).join("") || "?";
  }

  function paintAvatar(el, id) {
    const u = user(id);
    el.textContent = initials(u.name);
    el.style.setProperty("--hue", u.hue);
  }

  const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  const pad = (n) => String(n).padStart(2, "0");

  // Recent times read "just now" / "5m ago" / "3h ago"; older ones are absolute (UTC, so stable everywhere).
  function paintTime(el, iso) {
    const date = new Date(iso);
    const minutes = Math.floor((Date.now() - date.getTime()) / 60000);
    el.dateTime = iso;
    el.title = date.toUTCString();
    if (minutes < 1) el.textContent = "just now";
    else if (minutes < 60) el.textContent = `${minutes}m ago`;
    else if (minutes < 24 * 60) el.textContent = `${Math.floor(minutes / 60)}h ago`;
    else el.textContent = `${MONTHS[date.getUTCMonth()]} ${date.getUTCDate()} · ${pad(date.getUTCHours())}:${pad(date.getUTCMinutes())}`;
  }

  const plural = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;
  const tagsOf = (text) => [...new Set((text.match(/#[\p{L}\p{N}_]+/gu) || []).map((t) => t.toLowerCase()))];
  function showMessage(el, text) { el.textContent = text; el.hidden = !text; }

  function initHeader() {
    const s = settings();
    $("current-user").textContent = s.displayName;
    paintAvatar($("current-user-avatar"), ME);
    $("sign-out-button").addEventListener("click", () => {
      localStorage.removeItem(KEYS.session);
      location.assign("/login");
    });
  }

  // --- pages ------------------------------------------------------------------------------------

  function initLogin() {
    $("use-demo-button").addEventListener("click", () => {
      $("email-input").value = DEMO_USER.email;
      $("password-input").value = DEMO_USER.password;
      $("sign-in-button").focus();
    });
    $("login-form").addEventListener("submit", (event) => {
      event.preventDefault();
      const email = $("email-input").value.trim();
      const password = $("password-input").value;
      if (!email || !password) return showMessage($("login-error"), "Email and password are required.");
      if (email !== DEMO_USER.email || password !== DEMO_USER.password) {
        return showMessage($("login-error"), "Invalid email or password.");
      }
      write(KEYS.session, { email });
      location.assign("/feed");
    });
  }

  function initFeed() {
    initHeader();
    const posts = read(KEYS.posts, SEED_POSTS);
    const save = () => write(KEYS.posts, posts);
    const nextId = () => 1 + Math.max(0, ...posts.flatMap((p) => [p.id, ...p.comments.map((c) => c.id)]));
    const list = $("post-list");
    const postTemplate = document.getElementById("post-template");
    const commentTemplate = document.getElementById("comment-template");

    function renderSidebars() {
      const s = settings();
      paintAvatar($("profile-avatar"), ME);
      $("profile-name").textContent = s.displayName;
      $("profile-bio").textContent = s.bio || "No bio yet.";
      $("profile-post-count").textContent = posts.filter((p) => p.authorId === ME).length;
      $("profile-like-count").textContent = posts.filter((p) => p.liked).length;
      const counts = {};
      posts.forEach((p) => tagsOf(p.body).forEach((t) => { counts[t] = (counts[t] || 0) + 1; }));
      const top = Object.entries(counts).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 5);
      $("trending-list").replaceChildren(...top.map(([tag, n]) => {
        const li = document.createElement("li");
        li.className = "trend";
        li.dataset.testid = "trending-tag";
        const name = document.createElement("span");
        name.className = "badge tag";
        name.dataset.testid = "trending-tag-name";
        name.textContent = tag;
        const count = document.createElement("span");
        count.className = "muted";
        count.dataset.testid = "trending-tag-count";
        count.textContent = plural(n, "post");
        li.append(name, count);
        return li;
      }));
    }

    function renderComment(comment) {
      const item = commentTemplate.content.cloneNode(true);
      paintAvatar($("comment-avatar", item), comment.authorId);
      $("comment-author", item).textContent = user(comment.authorId).name;
      paintTime($("comment-time", item), comment.at);
      $("comment-body", item).textContent = comment.body;
      return item;
    }

    function renderPost(post) {
      const item = postTemplate.content.cloneNode(true);
      const author = user(post.authorId);
      const card = $("post-card", item);
      card.dataset.postId = post.id;
      paintAvatar($("post-avatar", item), post.authorId);
      $("post-author", item).textContent = author.name;
      const badge = $("post-author-badge", item);
      badge.textContent = author.badge;
      badge.classList.toggle("me", post.authorId === ME);
      $("post-handle", item).textContent = author.handle;
      paintTime($("post-time", item), post.at);
      $("post-body", item).textContent = post.body;

      const tags = tagsOf(post.body);
      const tagList = $("post-tags", item);
      tagList.hidden = tags.length === 0;
      tagList.replaceChildren(...tags.map((tag) => {
        const li = document.createElement("li");
        li.className = "badge tag";
        li.dataset.testid = "post-tag";
        li.textContent = tag;
        return li;
      }));

      const like = $("like-button", item);
      like.setAttribute("aria-pressed", String(post.liked));
      $("like-label", item).textContent = post.liked ? "Unlike" : "Like";
      $("like-count", item).textContent = plural(post.likes, "like");
      like.addEventListener("click", () => {
        post.liked = !post.liked;
        post.likes += post.liked ? 1 : -1;
        save();
        render();
        // render() rebuilds every card: keep keyboard focus on this post's Like button.
        list.querySelector(`[data-post-id="${post.id}"] [data-testid="like-button"]`)?.focus();
      });

      $("comment-count", item).textContent = plural(post.comments.length, "comment");
      $("comment-list", item).replaceChildren(...post.comments.map(renderComment));

      const input = $("comment-input", item);
      const inputId = `comment-input-${post.id}`;
      input.id = inputId;
      item.querySelector(".comment-form label").htmlFor = inputId;
      const commentCount = $("comment-char-count", item);
      const updateCommentCount = () => { commentCount.textContent = `${input.value.length}/${input.maxLength}`; };
      input.addEventListener("input", updateCommentCount);
      updateCommentCount();
      $("comment-form", item).addEventListener("submit", (event) => {
        event.preventDefault();
        const body = input.value.trim();
        const error = card.querySelector('[data-testid="comment-error"]');
        if (!body) return showMessage(error, "Write a comment before sending.");
        post.comments.push({ id: nextId(), authorId: ME, at: new Date().toISOString(), body });
        save();
        render();
        list.querySelector(`[data-post-id="${post.id}"] [data-testid="comment-input"]`)?.focus();
      });
      return item;
    }

    function render() {
      list.replaceChildren(...posts.map(renderPost));
      renderSidebars();
    }

    const composer = $("post-input");
    const charCount = $("post-char-count");
    const updateCount = () => { charCount.textContent = `${composer.value.length}/280`; };
    composer.addEventListener("input", updateCount);
    paintAvatar($("composer-avatar"), ME);

    $("new-post-form").addEventListener("submit", (event) => {
      event.preventDefault();
      const body = composer.value.trim();
      if (!body) return showMessage($("post-error"), "Write something before posting.");
      showMessage($("post-error"), "");
      posts.unshift({ id: nextId(), authorId: ME, at: new Date().toISOString(), body, likes: 0, liked: false, comments: [] });
      save();
      composer.value = "";
      updateCount();
      render();
    });
    updateCount();
    render();
  }

  function initSettings() {
    initHeader();
    const current = settings();
    const preview = () => {
      const name = $("display-name-input").value.trim() || DEFAULT_SETTINGS.displayName;
      const avatar = $("settings-avatar");
      avatar.textContent = initials(name);
      avatar.style.setProperty("--hue", USERS[ME].hue);
      $("settings-preview-name").textContent = name;
    };
    $("display-name-input").value = current.displayName;
    $("bio-input").value = current.bio;
    $("theme-select").value = current.theme;
    $("email-notifications-checkbox").checked = current.emailNotifications;
    $("display-name-input").addEventListener("input", preview);
    preview();

    $("settings-form").addEventListener("submit", (event) => {
      event.preventDefault();
      const updated = {
        displayName: $("display-name-input").value.trim() || DEFAULT_SETTINGS.displayName,
        bio: $("bio-input").value.trim(),
        theme: $("theme-select").value,
        emailNotifications: $("email-notifications-checkbox").checked,
      };
      write(KEYS.settings, updated);
      document.documentElement.dataset.theme = updated.theme;
      $("current-user").textContent = updated.displayName;
      paintAvatar($("current-user-avatar"), ME);
      showMessage($("settings-status"), "Settings saved.");
    });
  }

  ({ login: initLogin, feed: initFeed, settings: initSettings })[page]();
})();
