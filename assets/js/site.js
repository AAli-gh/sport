(function () {
  "use strict";

  const API_BASE = (window.SPORT_CONFIG && window.SPORT_CONFIG.API_BASE_URL) ||
    "https://django-sport.iran.liara.run/api/club";
  const TOKEN_KEY = "sport_access_token";
  const REFRESH_KEY = "sport_refresh_token";
  const $ = (selector, root) => (root || document).querySelector(selector);
  const $$ = (selector, root) => Array.from((root || document).querySelectorAll(selector));

  function toast(message, isError) {
    let node = $("#siteToast");
    if (!node) {
      node = document.createElement("div");
      node.id = "siteToast";
      node.className = "toast";
      node.setAttribute("role", "status");
      document.body.appendChild(node);
    }
    node.textContent = message;
    node.style.borderColor = isError ? "rgba(255,119,119,.7)" : "";
    node.classList.add("show");
    window.clearTimeout(toast.timer);
    toast.timer = window.setTimeout(() => node.classList.remove("show"), 4200);
  }

  function saveTokens(data) {
    if (data.access) sessionStorage.setItem(TOKEN_KEY, data.access);
    if (data.refresh) sessionStorage.setItem(REFRESH_KEY, data.refresh);
    document.body.classList.toggle("is-authenticated", Boolean(data.access));
    $$("[data-auth-link]").forEach(link => {
      link.textContent = data.access ? "پنل اعضا" : "ورود اعضا";
      link.href = data.access ? "dashboard.html" : "login.html";
    });
  }

  function clearTokens() {
    sessionStorage.removeItem(TOKEN_KEY);
    sessionStorage.removeItem(REFRESH_KEY);
    document.body.classList.remove("is-authenticated");
    $$("[data-auth-link]").forEach(link => {
      link.textContent = "ورود اعضا";
      link.href = "login.html";
    });
  }

  async function refreshAccessToken() {
    const refresh = sessionStorage.getItem(REFRESH_KEY);
    if (!refresh) return null;
    const response = await fetch(API_BASE + "/auth/token/refresh/", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({refresh})
    });
    if (!response.ok) {
      clearTokens();
      return null;
    }
    const data = await response.json();
    if (data.access) sessionStorage.setItem(TOKEN_KEY, data.access);
    return data.access || null;
  }

  async function api(path, options, needsAuth, allowRefresh) {
    options = options || {};
    const headers = new Headers(options.headers || {});
    if (options.body && !headers.has("Content-Type")) headers.set("Content-Type", "application/json");
    if (needsAuth) {
      const token = sessionStorage.getItem(TOKEN_KEY);
      if (token) headers.set("Authorization", "Bearer " + token);
    }
    let response;
    try {
      response = await fetch(API_BASE + path, Object.assign({}, options, {headers}));
    } catch (error) {
      throw new Error("سرور سامانه در دسترس نیست. اتصال API را بررسی کنید.");
    }
    if (response.status === 401 && needsAuth && allowRefresh !== false) {
      const fresh = await refreshAccessToken();
      if (fresh) {
        headers.set("Authorization", "Bearer " + fresh);
        response = await fetch(API_BASE + path, Object.assign({}, options, {headers}));
      }
    }
    let data = {};
    try { data = await response.json(); } catch (_) { data = {}; }
    if (!response.ok) {
      let detail = data.detail || data.error || data.message;
      if (!detail && typeof data === "object") {
        const first = Object.values(data)[0];
        detail = Array.isArray(first) ? first.join(" ") : first;
      }
      throw new Error(detail || "درخواست انجام نشد. دوباره تلاش کنید.");
    }
    return data;
  }

  function showFormMessage(form, message, isError) {
    let box = $(".form-status", form);
    if (!box) {
      box = document.createElement("div");
      box.className = "form-status";
      form.appendChild(box);
    }
    box.textContent = message;
    box.classList.toggle("error", Boolean(isError));
  }

  function addText(parent, tag, value, className) {
    const node = document.createElement(tag);
    node.textContent = value == null ? "" : String(value);
    if (className) node.className = className;
    parent.appendChild(node);
    return node;
  }

  function imageUrl(url, fallback) {
    return typeof url === "string" && /^https:\/\//i.test(url) ? url : fallback;
  }

  function renderPlans(plans, container) {
    if (!container || !plans || !plans.length) return;
    container.innerHTML = "";
    plans.forEach(plan => {
      const card = document.createElement("article");
      card.className = "plan-card" + (plan.is_featured ? " featured" : "");
      if (plan.is_featured) addText(card, "span", "پیشنهاد ویژه", "plan-badge");
      addText(card, "h3", plan.name);
      addText(card, "p", plan.description || "پلن عضویت باشگاه");
      const price = addText(card, "div", Number(plan.price).toLocaleString("fa-IR"), "plan-price");
      addText(price, "small", " تومان");
      addText(card, "div", "اعتبار " + Number(plan.duration_days).toLocaleString("fa-IR") + " روز", "plan-meta");
      const list = document.createElement("ul");
      list.className = "plan-features";
      (plan.features || []).forEach(feature => {
        const li = document.createElement("li");
        const icon = document.createElement("i");
        icon.className = "fa-solid fa-check";
        li.appendChild(icon);
        li.appendChild(document.createTextNode(" " + feature));
        list.appendChild(li);
      });
      card.appendChild(list);
      const button = addText(card, "a", "انتخاب این پلن ←", "btn " + (plan.is_featured ? "btn-primary" : "btn-outline") + " btn-block");
      button.href = sessionStorage.getItem(TOKEN_KEY) ? "dashboard.html?plan=" + encodeURIComponent(plan.id) : "register.html?plan=" + encodeURIComponent(plan.id);
      container.appendChild(card);
    });
  }

  function renderPrograms(programs, container) {
    if (!container || !programs || !programs.length) return;
    container.innerHTML = "";
    programs.forEach(program => {
      const card = document.createElement("article");
      card.className = "content-card";
      card.dataset.category = program.category || "all";
      const img = document.createElement("img");
      img.loading = "lazy";
      img.src = imageUrl(program.image_url, "https://images.pexels.com/photos/4720777/pexels-photo-4720777.jpeg?cs=srgb&dl=pexels-ketut-subiyanto-4720777.jpg&fm=jpg");
      img.alt = program.name;
      card.appendChild(img);
      const body = document.createElement("div");
      body.className = "content-card-body";
      addText(body, "h3", program.name);
      addText(body, "p", program.description);
      const meta = addText(body, "div", "", "content-card-meta");
      addText(meta, "span", program.level_display || "همه سطوح");
      addText(meta, "span", Number(program.duration_minutes || 0).toLocaleString("fa-IR") + " دقیقه");
      card.appendChild(body);
      container.appendChild(card);
    });
  }

  function renderTrainers(trainers, container) {
    if (!container || !trainers || !trainers.length) return;
    container.innerHTML = "";
    trainers.forEach(trainer => {
      const card = document.createElement("article");
      card.className = "trainer-card";
      const photo = document.createElement("div");
      photo.className = "trainer-photo";
      const img = document.createElement("img");
      img.loading = "lazy";
      img.src = imageUrl(trainer.image_url, "https://images.pexels.com/photos/4854267/pexels-photo-4854267.jpeg?cs=srgb&dl=pexels-ketut-subiyanto-4854267.jpg&fm=jpg");
      img.alt = trainer.name;
      photo.appendChild(img);
      addText(photo, "span", trainer.years_experience ? Number(trainer.years_experience).toLocaleString("fa-IR") + " سال تجربه" : "تیم فیت‌زون", "trainer-tag");
      card.appendChild(photo);
      const info = document.createElement("div");
      info.className = "trainer-info";
      addText(info, "h3", trainer.name);
      addText(info, "p", trainer.title || trainer.specialties || "مربی باشگاه");
      card.appendChild(info);
      container.appendChild(card);
    });
  }

  async function loadOverview() {
    if (!$("[data-overview]")) return;
    try {
      const data = await api("/public/overview/");
      renderPlans(data.plans, $("#dynamicPlans"));
      renderPrograms(data.programs, $("#dynamicPrograms"));
      renderTrainers(data.trainers, $("#dynamicTrainers"));
      $$("[data-api-state]").forEach(node => node.textContent = "اطلاعات به‌روز شد");
    } catch (error) {
      console.warn("Public API unavailable:", error.message);
    }
  }

  function setupNavigation() {
    const toggle = $("#menuToggle");
    const nav = $("#mainNav");
    if (toggle && nav) {
      toggle.addEventListener("click", () => {
        const open = nav.classList.toggle("open");
        document.body.classList.toggle("menu-open", open);
        toggle.setAttribute("aria-expanded", String(open));
        toggle.innerHTML = open ? '<i class="fa-solid fa-xmark"></i>' : '<i class="fa-solid fa-bars"></i>';
      });
      $$("a", nav).forEach(link => link.addEventListener("click", () => {
        nav.classList.remove("open");
        document.body.classList.remove("menu-open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.innerHTML = '<i class="fa-solid fa-bars"></i>';
      }));
    }
    const current = location.pathname.split("/").pop() || "index.html";
    $$("[data-nav-page]").forEach(link => {
      if (link.getAttribute("href") === current) link.classList.add("active");
    });
  }

  function setupMotion() {
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    }, {threshold: .12});
    $$(".reveal").forEach(el => observer.observe(el));
    const counterObserver = new IntersectionObserver(entries => entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      const element = entry.target;
      const target = Number(element.dataset.count || 0);
      let value = 0;
      const step = Math.max(1, Math.ceil(target / 45));
      const timer = setInterval(() => {
        value = Math.min(target, value + step);
        element.textContent = value.toLocaleString("fa-IR");
        if (value >= target) clearInterval(timer);
      }, 24);
      counterObserver.unobserve(element);
    }), {threshold: .6});
    $$("[data-count]").forEach(el => counterObserver.observe(el));
  }

  function setupFaq() {
    $$(".faq-question").forEach(button => button.addEventListener("click", () => {
      const item = button.closest(".faq-item");
      const open = item.classList.toggle("open");
      button.setAttribute("aria-expanded", String(open));
    }));
  }

  function setupFilters() {
    const buttons = $$("[data-filter]");
    if (!buttons.length) return;
    buttons.forEach(button => button.addEventListener("click", () => {
      const filter = button.dataset.filter;
      buttons.forEach(item => item.classList.toggle("active", item === button));
      $$("[data-category]").forEach(card => {
        card.hidden = filter !== "all" && card.dataset.category !== filter;
      });
    }));
  }

  function setupLightbox() {
    $$("[data-lightbox]").forEach(img => {
      img.style.cursor = "zoom-in";
      img.addEventListener("click", () => {
        const overlay = document.createElement("div");
        overlay.style.cssText = "position:fixed;inset:0;z-index:100;background:#000e;display:grid;place-items:center;padding:25px;cursor:zoom-out";
        const image = document.createElement("img");
        image.src = img.src;
        image.alt = img.alt;
        image.style.cssText = "max-width:min(100%,1100px);max-height:90vh;object-fit:contain;border-radius:12px";
        overlay.appendChild(image);
        overlay.addEventListener("click", () => overlay.remove());
        document.body.appendChild(overlay);
      });
    });
  }

  function setupLogin() {
    const form = $("#loginForm");
    if (!form) return;
    form.addEventListener("submit", async event => {
      event.preventDefault();
      const data = new FormData(form);
      const button = $('button[type="submit"]', form);
      button.disabled = true;
      showFormMessage(form, "در حال بررسی اطلاعات...", false);
      try {
        const result = await api("/auth/token/", {
          method: "POST",
          body: JSON.stringify({username: data.get("username"), password: data.get("password")})
        });
        saveTokens(result);
        const next = new URLSearchParams(location.search).get("next");
        const safeNext = ["dashboard.html", "admin-dashboard.html"].includes(next) ? next : "dashboard.html";
        location.href = safeNext;
      } catch (error) {
        showFormMessage(form, error.message, true);
      } finally {
        button.disabled = false;
      }
    });
  }

  function setupRegister() {
    const form = $("#registerForm");
    if (!form) return;
    const planId = new URLSearchParams(location.search).get("plan");
    if (planId && $("#registerPlan")) $("#registerPlan").value = planId;
    form.addEventListener("submit", async event => {
      event.preventDefault();
      const data = new FormData(form);
      const payload = {};
      ["first_name","last_name","username","phone","email","password"].forEach(key => payload[key] = data.get(key));
      const button = $('button[type="submit"]', form);
      button.disabled = true;
      showFormMessage(form, "در حال ساخت حساب کاربری...", false);
      try {
        const result = await api("/auth/register/", {method:"POST", body:JSON.stringify(payload)});
        saveTokens(result);
        location.href = planId ? "dashboard.html?plan=" + encodeURIComponent(planId) : "dashboard.html";
      } catch (error) {
        showFormMessage(form, error.message, true);
      } finally {
        button.disabled = false;
      }
    });
  }

  function setupContact() {
    const form = $("#contactForm");
    if (!form) return;
    form.addEventListener("submit", async event => {
      event.preventDefault();
      const data = new FormData(form);
      const button = $('button[type="submit"]', form);
      button.disabled = true;
      showFormMessage(form, "در حال ارسال پیام...", false);
      try {
        await api("/contact/", {
          method: "POST",
          body: JSON.stringify({
            full_name: data.get("full_name"),
            phone: data.get("phone"),
            email: data.get("email"),
            subject: data.get("subject"),
            message: data.get("message")
          })
        });
        form.reset();
        showFormMessage(form, "پیام شما ثبت شد. همکاران باشگاه با شما تماس می‌گیرند.", false);
      } catch (error) {
        showFormMessage(form, error.message, true);
      } finally {
        button.disabled = false;
      }
    });
  }

  function renderRows(target, rows, type) {
    target.innerHTML = "";
    if (!rows || !rows.length) {
      addText(target, "div", type === "membership" ? "هنوز اشتراکی برای حساب شما ثبت نشده است." : "درخواستی ثبت نشده است.", "empty-state");
      return;
    }
    rows.forEach(row => {
      const item = document.createElement("div");
      item.className = "dashboard-row";
      const info = document.createElement("div");
      info.className = "dashboard-row-info";
      addText(info, "strong", type === "membership" ? (row.plan && row.plan.name) : row.plan_name);
      addText(info, "small", type === "membership" ? ("پایان اعتبار: " + (row.ends_on || "در انتظار تأیید")) : ("تاریخ درخواست: " + (row.created_at || "—")));
      item.appendChild(info);
      addText(item, "span", type === "membership" ? (row.status_display || row.status) : row.status_display, "status");
      target.appendChild(item);
    });
  }

  async function setupMemberDashboard() {
    const root = $("[data-member-dashboard]");
    if (!root) return;
    if (!sessionStorage.getItem(TOKEN_KEY)) {
      location.replace("login.html?next=dashboard.html");
      return;
    }
    try {
      const [me, data, overview] = await Promise.all([
        api("/auth/me/", {}, true),
        api("/my/", {}, true),
        api("/public/overview/")
      ]);
      const fullName = [me.user.first_name, me.user.last_name].filter(Boolean).join(" ") || me.user.username;
      if ($("#memberName")) $("#memberName").textContent = fullName;
      if ($("#memberGreeting")) $("#memberGreeting").textContent = "خوش آمدی، " + fullName;
      if ($("#memberAvatar")) $("#memberAvatar").textContent = (fullName.trim()[0] || "م").toUpperCase();
      if ($("#memberEmail")) $("#memberEmail").textContent = me.user.email;
      if ($("#memberFullName")) $("#memberFullName").value = fullName;
      if ($("#memberPhone")) $("#memberPhone").value = me.profile.phone || "";
      if ($("#membershipCount")) $("#membershipCount").textContent = Number(data.memberships.length).toLocaleString("fa-IR");
      if ($("#requestCount")) $("#requestCount").textContent = Number(data.requests.length).toLocaleString("fa-IR");
      if ($("#activeMembershipCount")) $("#activeMembershipCount").textContent = Number(data.memberships.filter(item => item.status === "active").length).toLocaleString("fa-IR");
      renderRows($("#memberMemberships"), data.memberships, "membership");
      renderRows($("#memberRequests"), data.requests, "request");
      if ($("#membershipPlan")) {
        $("#membershipPlan").innerHTML = '<option value="">انتخاب پلن</option>';
        (overview.plans || []).forEach(plan => {
          const option = document.createElement("option");
          option.value = plan.id;
          option.textContent = plan.name + " — " + Number(plan.price).toLocaleString("fa-IR") + " تومان";
          $("#membershipPlan").appendChild(option);
        });
      }
      const selectedPlan = new URLSearchParams(location.search).get("plan");
      if (selectedPlan && $("#membershipPlan")) $("#membershipPlan").value = selectedPlan;
    } catch (error) {
      toast(error.message, true);
      if (error.message.includes("401")) {
        clearTokens();
        location.replace("login.html");
      }
    }

    const requestForm = $("#membershipRequestForm");
    if (requestForm) {
      requestForm.addEventListener("submit", async event => {
        event.preventDefault();
        const data = new FormData(requestForm);
        const button = $('button[type="submit"]', requestForm);
        button.disabled = true;
        showFormMessage(requestForm, "در حال ثبت درخواست...", false);
        try {
          await api("/membership-requests/", {
            method: "POST",
            body: JSON.stringify({
              full_name: data.get("full_name"),
              phone: data.get("phone"),
              plan: Number(data.get("plan")),
              message: data.get("message")
            })
          }, true);
          requestForm.reset();
          showFormMessage(requestForm, "درخواست شما ثبت شد و پس از بررسی باشگاه در پنل نمایش داده می‌شود.", false);
          showFormMessage(requestForm, "درخواست ثبت شد. صفحه برای نمایش وضعیت جدید به‌روزرسانی می‌شود.", false);
          window.setTimeout(() => location.reload(), 700);
        } catch (error) {
          showFormMessage(requestForm, error.message, true);
        } finally {
          button.disabled = false;
        }
      });
    }
  }

  async function setupAdminDashboard() {
    const root = $("[data-admin-dashboard]");
    if (!root) return;
    if (!sessionStorage.getItem(TOKEN_KEY)) {
      location.replace("login.html?next=admin-dashboard.html");
      return;
    }
    try {
      const data = await api("/admin/summary/", {}, true);
      const entries = [
        ["اعضای فعال", data.members],
        ["اشتراک‌های فعال", data.active_memberships],
        ["درخواست‌های جدید", data.pending_membership_requests],
        ["پیام‌های خوانده‌نشده", data.unread_messages]
      ];
      const grid = $("#adminStats");
      if (grid) {
        grid.innerHTML = "";
        entries.forEach(([label,value]) => {
          const card = document.createElement("div");
          card.className = "dash-stat";
          addText(card, "span", label);
          addText(card, "strong", Number(value || 0).toLocaleString("fa-IR"));
          grid.appendChild(card);
        });
      }
    } catch (error) {
      toast("این بخش فقط برای مدیران مجاز است: " + error.message, true);
      if (error.message.includes("403")) setTimeout(() => location.replace("dashboard.html"), 1800);
    }
  }

  function setupLogout() {
    $$("[data-logout]").forEach(button => button.addEventListener("click", () => {
      clearTokens();
      location.href = "index.html";
    }));
  }

  function init() {
    setupNavigation();
    setupMotion();
    setupFaq();
    setupFilters();
    setupLightbox();
    setupLogin();
    setupRegister();
    setupContact();
    setupMemberDashboard();
    setupAdminDashboard();
    setupLogout();
    loadOverview();
    if (sessionStorage.getItem(TOKEN_KEY)) {
      $$("[data-auth-link]").forEach(link => {
        link.textContent = "پنل اعضا";
        link.href = "dashboard.html";
      });
    }
  }

  window.SportClub = {api, toast, saveTokens, clearTokens};
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
