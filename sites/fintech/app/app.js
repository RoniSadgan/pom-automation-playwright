// PayFlow: a local practice wallet app. All state lives in this browser's localStorage, so every
// fresh Playwright context starts from the same seed data and nothing is shared between runs.
// Money is kept in USD internally; the display currency only changes how amounts are shown and entered.
(() => {
  "use strict";

  const DEMO_USER = { email: "demo@payflow.test", password: "PayFlow123!" };
  const KEYS = { session: "payflow.session", wallet: "payflow.wallet.v1" };
  const CURRENCIES = {
    USD: { symbol: "$", rate: 1 },
    EUR: { symbol: "€", rate: 0.92 },
    ILS: { symbol: "₪", rate: 3.65 },
  };
  const CONTACTS = [
    { name: "Maya Chen", email: "maya@payflow.test" },
    { name: "Daniel Levi", email: "daniel@payflow.test" },
    { name: "Sofia Rossi", email: "sofia@payflow.test" },
    { name: "Omar Haddad", email: "omar@payflow.test" },
  ];

  // kind: sent | received | request. Requests have a direction: "in" (someone asks you to pay, money
  // goes out when paid) or "out" (you asked someone, created with the Request Money form).
  const SEED = {
    balance: 2450,
    holderName: "Alex Morgan",
    currency: "USD",
    transferLimit: 1000,
    cardFrozen: false,
    transactions: [
      { id: 1008, kind: "received", counterparty: "Acme Studio", title: "Freelance invoice #214", category: "Income",
        note: "Website redesign", amount: 1200, status: "Completed", at: "2026-12-10T15:20:00Z" },
      { id: 1007, kind: "sent", counterparty: "Maya Chen", title: "Dinner split", category: "Food & Drink",
        note: "Sushi night", amount: 42.5, status: "Completed", at: "2026-12-09T20:05:00Z" },
      { id: 1006, kind: "request", direction: "in", counterparty: "Daniel Levi", title: "Jazz night tickets",
        category: "Entertainment", note: "Row 12, Friday", amount: 75, status: "Pending", at: "2026-12-09T11:00:00Z" },
      { id: 1005, kind: "sent", counterparty: "City Power Co.", title: "Electricity bill", category: "Utilities",
        note: "", amount: 86.2, status: "Completed", at: "2026-12-08T09:30:00Z" },
      { id: 1004, kind: "received", counterparty: "Sofia Rossi", title: "Rent share", category: "Housing",
        note: "December", amount: 650, status: "Completed", at: "2026-12-07T18:00:00Z" },
      { id: 1003, kind: "request", direction: "in", counterparty: "Omar Haddad", title: "Team lunch",
        category: "Food & Drink", note: "Thursday lunch", amount: 18.75, status: "Pending", at: "2026-12-06T13:15:00Z" },
      { id: 1002, kind: "sent", counterparty: "FreshMart", title: "Groceries", category: "Shopping",
        note: "Weekly groceries", amount: 134.9, status: "Completed", at: "2026-12-05T17:40:00Z" },
      { id: 1001, kind: "received", counterparty: "Maya Chen", title: "Concert refund", category: "Refund",
        note: "", amount: 25, status: "Completed", at: "2026-12-03T10:00:00Z" },
    ],
  };

  const read = (key, fallback) => {
    try { const v = localStorage.getItem(key); return v === null ? fallback : JSON.parse(v); } catch { return fallback; }
  };
  const write = (key, value) => localStorage.setItem(key, JSON.stringify(value));
  const $ = (testId, root = document) => root.querySelector(`[data-testid="${testId}"]`);
  const clone = (value) => JSON.parse(JSON.stringify(value));

  const page = document.body.dataset.page;
  const signedIn = read(KEYS.session, null) !== null;
  if (page !== "login" && !signedIn) { location.replace("/login"); return; }
  if (page === "login" && signedIn) { location.replace("/dashboard"); return; }

  const wallet = { ...clone(SEED), ...read(KEYS.wallet, {}) };
  const save = () => write(KEYS.wallet, wallet);

  // --- money ------------------------------------------------------------------------------------

  const cur = () => CURRENCIES[wallet.currency] || CURRENCIES.USD;
  const round2 = (n) => Math.round(n * 100) / 100;
  const toDisplay = (usd) => round2(usd * cur().rate);
  const toUsd = (display) => display / cur().rate;

  function money(usd, { sign = "" } = {}) {
    let value = toDisplay(usd);
    if (Math.abs(value) < 0.005) value = 0;
    const [int, dec] = Math.abs(value).toFixed(2).split(".");
    const grouped = int.replace(/\B(?=(\d{3})+(?!\d))/g, ",");
    const prefix = sign || (value < 0 ? "-" : "");
    return `${prefix}${cur().symbol}${grouped}.${dec}`;
  }

  // Strict amount parsing: digits with at most two decimals. Returns {value} or {error}.
  function parseAmount(raw) {
    const text = String(raw).trim().replace(/,/g, "");
    if (!text) return { error: "Enter an amount greater than zero." };
    if (!/^-?\d+(\.\d{1,2})?$/.test(text) && !/^-?\.\d{1,2}$/.test(text)) {
      return { error: "Enter a valid amount, like 25.00." };
    }
    const value = Number(text);
    if (!(value > 0)) return { error: "Enter an amount greater than zero." };
    return { value };
  }

  const balanceDisplay = () => toDisplay(wallet.balance);
  const fitsBalance = (display) => display <= balanceDisplay() + 1e-9;
  const withinLimit = (usd) => usd <= wallet.transferLimit + 1e-6;

  function spend(usd) {
    wallet.balance -= usd;
    if (Math.abs(wallet.balance) < 1e-6) wallet.balance = 0;
  }

  function totals() {
    let received = 0, sent = 0;
    for (const t of wallet.transactions) {
      if (t.status !== "Completed") continue;
      if (t.kind === "received" || (t.kind === "request" && t.direction === "out")) received += t.amount;
      else sent += t.amount;
    }
    return { received, sent };
  }

  const nextId = () => 1 + Math.max(1000, ...wallet.transactions.map((t) => t.id));

  // --- shared rendering -------------------------------------------------------------------------

  const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  const formatDate = (iso) => { const d = new Date(iso); return `${MONTHS[d.getUTCMonth()]} ${d.getUTCDate()}, ${d.getUTCFullYear()}`; };
  const initials = (name) => name.split(/\s+/).filter(Boolean).slice(0, 2).map((w) => w[0].toUpperCase()).join("") || "?";

  function show(el, text) { el.textContent = text; el.hidden = !text; }
  function clearMessages(...els) { els.forEach((el) => show(el, "")); }

  const isIncoming = (t) => t.kind === "received" || (t.kind === "request" && t.direction === "out");
  function typeLabel(t) {
    if (t.kind === "sent") return "Sent";
    if (t.kind === "received") return "Received";
    if (t.direction === "out") return "You requested";
    return t.status === "Pending" ? "Request to you" : "Request paid";
  }

  function paintBadge(el, status) {
    el.textContent = status;
    el.className = `badge badge-${status.toLowerCase()}`;
  }

  function renderTransaction(t, { actions = false } = {}) {
    const item = document.getElementById("tx-template").content.cloneNode(true);
    const row = $("activity-item", item);
    const incoming = isIncoming(t);
    row.dataset.txId = t.id;
    row.classList.add(incoming ? "tx-in" : "tx-out");
    if (t.status === "Pending") row.classList.add("tx-pending");
    row.querySelector(".tx-icon").textContent = incoming ? "↙" : "↗";
    $("activity-counterparty", item).textContent = t.counterparty;
    $("activity-type", item).textContent = typeLabel(t);
    $("activity-title", item).textContent = t.title;
    $("activity-category", item).textContent = t.category;
    const note = $("activity-note", item);
    note.textContent = t.note ? `“${t.note}”` : "";
    note.hidden = !t.note;
    $("activity-amount", item).textContent = money(t.amount, { sign: incoming ? "+" : "-" });
    paintBadge($("activity-status", item), t.status);
    const date = $("activity-date", item);
    date.dateTime = t.at;
    date.textContent = formatDate(t.at);
    const actionBox = $("request-actions", item);
    if (actionBox) {
      // Only pending requests get actions; other rows drop the box instead of hiding it.
      if (!(actions && t.kind === "request" && t.status === "Pending")) actionBox.remove();
      else if (t.direction === "out") {
        $("pay-request-button", item).remove();  // you can't pay your own request, only cancel it
        $("decline-request-button", item).textContent = "Cancel Request";
      }
    }
    return item;
  }

  const newestFirst = (a, b) => b.at.localeCompare(a.at) || b.id - a.id;

  function paintHeader() {
    $("user-name").textContent = wallet.holderName;
    $("user-avatar").textContent = initials(wallet.holderName);
    $("currency-badge").textContent = wallet.currency;
  }

  function initHeader() {
    paintHeader();
    $("logout-button").addEventListener("click", () => {
      localStorage.removeItem(KEYS.session);
      location.assign("/login");
    });
  }

  // --- pages ------------------------------------------------------------------------------------

  function initLogin() {
    const error = $("login-error");
    $("fill-demo-button").addEventListener("click", () => {
      $("email-input").value = DEMO_USER.email;
      $("password-input").value = DEMO_USER.password;
      show(error, "");
      $("login-button").focus();
    });
    $("login-form").addEventListener("submit", (event) => {
      event.preventDefault();
      const email = $("email-input").value.trim().toLowerCase();
      const password = $("password-input").value;
      if (!email || !password) return show(error, "Enter your email and password.");
      if (email !== DEMO_USER.email || password !== DEMO_USER.password) {
        return show(error, "Incorrect email or password. Please try again.");
      }
      write(KEYS.session, { email, at: new Date().toISOString() });
      location.assign("/dashboard");
    });
  }

  function initDashboard() {
    initHeader();
    const sendError = $("send-error"), sendSuccess = $("send-success");
    const fundsError = $("add-funds-error"), fundsSuccess = $("add-funds-success");

    function render() {
      const firstName = wallet.holderName.split(/\s+/)[0] || wallet.holderName;
      $("greeting").textContent = `Good to see you, ${firstName}`;
      $("balance-amount").textContent = money(wallet.balance);
      $("balance-currency").textContent = wallet.currency;
      paintBadge($("hero-card-status"), wallet.cardFrozen ? "Frozen" : "Active");
      $("limit-hint").textContent = `Max per transfer: ${money(wallet.transferLimit)}`;
      $("amount-symbol").textContent = cur().symbol;
      $("funds-symbol").textContent = cur().symbol;
      const { received, sent } = totals();
      $("total-received").textContent = money(received);
      $("total-sent").textContent = money(sent);
      const recent = [...wallet.transactions].sort(newestFirst).slice(0, 5);
      $("recent-activity").replaceChildren(...recent.map((t) => renderTransaction(t)));
    }

    const contactTemplate = document.getElementById("contact-template");
    $("contact-list").replaceChildren(...CONTACTS.map((c) => {
      const item = contactTemplate.content.cloneNode(true);
      $("contact-avatar", item).textContent = initials(c.name);
      $("contact-name", item).textContent = c.name;
      const chip = $("contact-chip", item);
      chip.title = c.email;
      chip.addEventListener("click", () => {
        $("recipient-input").value = c.name;
        clearMessages(sendError, sendSuccess);
        $("amount-input").focus();
      });
      return item;
    }));

    $("send-money-form").addEventListener("submit", (event) => {
      event.preventDefault();
      clearMessages(sendError, sendSuccess);
      if (wallet.cardFrozen) {
        return show(sendError, "Your card is frozen. Unfreeze it in Cards & Settings to send money.");
      }
      const recipient = $("recipient-input").value.trim();
      if (!recipient) return show(sendError, "Enter a recipient.");
      const parsed = parseAmount($("amount-input").value);
      if (parsed.error) return show(sendError, parsed.error);
      if (!fitsBalance(parsed.value)) {
        return show(sendError, `Insufficient funds. Your available balance is ${money(wallet.balance)}.`);
      }
      const usd = toUsd(parsed.value);
      if (!withinLimit(usd)) {
        return show(sendError, `This transfer exceeds your limit of ${money(wallet.transferLimit)} per transfer.`);
      }
      spend(usd);
      const note = $("note-input").value.trim();
      wallet.transactions.unshift({ id: nextId(), kind: "sent", counterparty: recipient, title: "Payment sent",
        category: "Transfer", note, amount: usd, status: "Completed", at: new Date().toISOString() });
      save();
      event.target.reset();
      render();
      show(sendSuccess, `You sent ${money(usd)} to ${recipient}.`);
    });

    $("add-funds-form").addEventListener("submit", (event) => {
      event.preventDefault();
      clearMessages(fundsError, fundsSuccess);
      const parsed = parseAmount($("add-funds-input").value);
      if (parsed.error) return show(fundsError, parsed.error);
      const usd = toUsd(parsed.value);
      if (usd > 10000 + 1e-6) return show(fundsError, `You can add up to ${money(10000)} at a time.`);
      wallet.balance += usd;
      wallet.transactions.unshift({ id: nextId(), kind: "received", counterparty: "Linked bank •••• 7310",
        title: "Bank top-up", category: "Top-up", note: "", amount: usd, status: "Completed", at: new Date().toISOString() });
      save();
      event.target.reset();
      render();
      show(fundsSuccess, `${money(usd)} added to your balance.`);
    });

    render();
  }

  function initActivity() {
    initHeader();
    const search = $("activity-search-input"), type = $("activity-type-filter"), sort = $("activity-sort-select");
    const message = $("activity-message"), error = $("activity-error");
    const requestError = $("request-error"), requestSuccess = $("request-success");

    const matchesType = (t) => type.value === "all"
      || (type.value === "requests" ? t.kind === "request" : t.kind === type.value);
    function matchesSearch(t) {
      const q = search.value.trim().toLowerCase();
      return !q || [t.counterparty, t.title, t.category, t.note].some((f) => (f || "").toLowerCase().includes(q));
    }
    const SORTS = {
      newest: newestFirst,
      "amount-desc": (a, b) => b.amount - a.amount || newestFirst(a, b),
      "amount-asc": (a, b) => a.amount - b.amount || newestFirst(a, b),
    };

    function render() {
      $("activity-balance").textContent = money(wallet.balance);
      $("request-symbol").textContent = cur().symbol;
      const rows = wallet.transactions.filter((t) => matchesType(t) && matchesSearch(t)).sort(SORTS[sort.value]);
      $("activity-list").replaceChildren(...rows.map((t) => renderTransaction(t, { actions: true })));
      $("activity-empty").hidden = rows.length > 0;
      $("activity-count").textContent = `Showing ${rows.length} of ${wallet.transactions.length} transactions`;
    }

    const rerender = () => { clearMessages(message, error); render(); };
    search.addEventListener("input", rerender);
    type.addEventListener("change", rerender);
    sort.addEventListener("change", rerender);
    $("activity-reset-button").addEventListener("click", () => {
      search.value = "";
      type.value = "all";
      sort.value = "newest";
      rerender();
    });

    $("activity-list").addEventListener("click", (event) => {
      const button = event.target.closest("button");
      const row = event.target.closest('[data-testid="activity-item"]');
      if (!button || !row) return;
      const t = wallet.transactions.find((x) => String(x.id) === row.dataset.txId);
      if (!t || t.status !== "Pending") return;
      clearMessages(message, error);
      if (button.dataset.testid === "decline-request-button") {
        wallet.transactions = wallet.transactions.filter((x) => x !== t);
        save();
        render();
        return show(message, t.direction === "in"
          ? `Declined ${t.counterparty}'s request for ${money(t.amount)}.`
          : `Cancelled your request to ${t.counterparty}.`);
      }
      if (button.dataset.testid === "pay-request-button") {
        if (wallet.cardFrozen) return show(error, "Your card is frozen. Unfreeze it in Cards & Settings to pay requests.");
        if (!fitsBalance(toDisplay(t.amount))) {
          return show(error, `Insufficient funds to pay ${t.counterparty}. Your available balance is ${money(wallet.balance)}.`);
        }
        if (!withinLimit(t.amount)) {
          return show(error, `This payment exceeds your limit of ${money(wallet.transferLimit)} per transfer.`);
        }
        spend(t.amount);
        t.status = "Completed";
        t.paidAt = new Date().toISOString();
        save();
        render();
        show(message, `You paid ${money(t.amount)} to ${t.counterparty}.`);
      }
    });

    $("request-form").addEventListener("submit", (event) => {
      event.preventDefault();
      clearMessages(requestError, requestSuccess);
      const from = $("request-from-input").value.trim();
      if (!from) return show(requestError, "Enter who you're requesting money from.");
      const parsed = parseAmount($("request-amount-input").value);
      if (parsed.error) return show(requestError, parsed.error);
      const usd = toUsd(parsed.value);
      const note = $("request-note-input").value.trim();
      wallet.transactions.unshift({ id: nextId(), kind: "request", direction: "out", counterparty: from,
        title: "Money request", category: "Request", note, amount: usd, status: "Pending", at: new Date().toISOString() });
      save();
      event.target.reset();
      render();
      show(requestSuccess, `Requested ${money(usd)} from ${from}.`);
    });

    render();
  }

  function initWallet() {
    initHeader();
    const cardMessage = $("card-message");
    const prefsError = $("preferences-error"), prefsSuccess = $("preferences-success");

    function renderCard() {
      $("wallet-balance").textContent = money(wallet.balance);
      $("card-holder").textContent = wallet.holderName.toUpperCase();
      paintBadge($("card-status"), wallet.cardFrozen ? "Frozen" : "Active");
      $("virtual-card").classList.toggle("frozen", wallet.cardFrozen);
      const toggle = $("freeze-toggle-button");
      toggle.textContent = wallet.cardFrozen ? "Unfreeze Card" : "Freeze Card";
      toggle.setAttribute("aria-pressed", String(wallet.cardFrozen));
      const rate = cur().rate;
      $("rate-note").textContent = wallet.currency === "USD"
        ? "Amounts are shown in US dollars." : `1 USD = ${rate.toFixed(2)} ${wallet.currency}`;
    }

    function fillPreferences() {
      $("holder-name-input").value = wallet.holderName;
      $("currency-select").value = wallet.currency;
      $("limit-input").value = wallet.transferLimit.toFixed(2);
    }

    $("freeze-toggle-button").addEventListener("click", () => {
      wallet.cardFrozen = !wallet.cardFrozen;
      save();
      renderCard();
      show(cardMessage, wallet.cardFrozen
        ? "Card frozen. Payments and transfers are blocked until you unfreeze it."
        : "Card unfrozen. You can send money again.");
    });

    $("reset-demo-button").addEventListener("click", () => {
      Object.assign(wallet, clone(SEED));
      localStorage.removeItem(KEYS.wallet);
      clearMessages(prefsError, prefsSuccess);
      fillPreferences();
      paintHeader();
      renderCard();
      show(cardMessage, "Demo data reset. Your wallet is back to its starting balance.");
    });

    $("preferences-form").addEventListener("submit", (event) => {
      event.preventDefault();
      clearMessages(prefsError, prefsSuccess);
      const name = $("holder-name-input").value.trim().replace(/\s+/g, " ");
      if (!name) return show(prefsError, "Enter the account holder's name.");
      const limit = parseAmount($("limit-input").value);
      if (limit.error) return show(prefsError, `Transfer limit: ${limit.error}`);
      const currency = $("currency-select").value;
      if (!CURRENCIES[currency]) return show(prefsError, "Choose a supported currency.");
      Object.assign(wallet, { holderName: name, currency, transferLimit: limit.value });
      save();
      fillPreferences();
      paintHeader();
      renderCard();
      show(prefsSuccess, "Preferences saved.");
    });

    fillPreferences();
    renderCard();
  }

  ({ login: initLogin, dashboard: initDashboard, activity: initActivity, wallet: initWallet })[page]?.();
})();
