(() => {
  "use strict";
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  /* ---------- Mobile menu (slide-in drawer) ---------- */
  const burger = $("#burger"), nav = $("#nav");
  const setMenu = (open) => {
    nav.classList.toggle("is-open", open);
    document.body.classList.toggle("nav-open", open);
    burger.setAttribute("aria-expanded", String(open));
    burger.setAttribute("aria-label", open ? "Close menu" : "Open menu");
  };
  burger.addEventListener("click", () => setMenu(!nav.classList.contains("is-open")));
  $$("a", nav).forEach((a) => a.addEventListener("click", () => setMenu(false)));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") setMenu(false); });
  document.addEventListener("click", (e) => {
    if (nav.classList.contains("is-open") && !nav.contains(e.target) && !burger.contains(e.target)) setMenu(false);
  });

  /* ---------- Reveal on scroll ---------- */
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        en.target.classList.add("in");
        io.unobserve(en.target);
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    $$(".reveal").forEach((el) => io.observe(el));
  } else {
    $$(".reveal").forEach((el) => el.classList.add("in"));
  }

  /* ---------- Calendly (lazy) with UTM pass-through and form fallback ---------- */
  const utm = [...new URLSearchParams(location.search)].filter(([k]) => k.startsWith("utm_"));
  const CAL = document.body.dataset.calendly || "";
  const withUtm = (u) => {
    const url = new URL(u);
    // Match the site's colours and drop Calendly's cookie banner and profile details.
    Object.entries({ hide_gdpr_banner: "1", hide_landing_page_details: "1", hide_event_type_details: "1", background_color: "ffffff", text_color: "0e1a2b", primary_color: "0b7a53" })
      .forEach(([k, v]) => url.searchParams.set(k, v));
    utm.forEach(([k, v]) => url.searchParams.set(k, v));
    return url.toString();
  };
  let calReady = null;
  const loadCalendly = () => calReady || (calReady = new Promise((resolve, reject) => {
    const css = document.createElement("link");
    css.rel = "stylesheet";
    css.href = "https://assets.calendly.com/assets/external/widget.css";
    document.head.appendChild(css);
    const js = document.createElement("script");
    js.src = "https://assets.calendly.com/assets/external/widget.js";
    js.async = true;
    js.onload = () => (window.Calendly ? resolve(window.Calendly) : reject());
    js.onerror = reject;
    document.head.appendChild(js);
  }));

  const inline = $("#calendly-inline");
  const startInline = () => {
    if (!inline || inline.dataset.started) return;
    inline.dataset.started = "1";
    loadCalendly().then((Calendly) => {
      inline.innerHTML = "";
      Calendly.initInlineWidget({ url: withUtm(inline.dataset.url), parentElement: inline });
      const frame = $("iframe", inline);
      if (frame) frame.title = "Booking calendar";
    }).catch(() => {
      inline.hidden = true;
      const alt = $(".alt");
      if (alt) alt.open = true;
    });
  };
  if (inline) {
    if ("IntersectionObserver" in window) {
      const calIo = new IntersectionObserver((entries) => {
        if (entries.some((en) => en.isIntersecting)) { startInline(); calIo.disconnect(); }
      }, { rootMargin: "800px 0px" });
      calIo.observe(inline);
    } else {
      startInline();
    }
  }

  // Booking buttons open the Calendly popup; without a Calendly link they scroll to #book.
  if (CAL) {
    document.addEventListener("click", (e) => {
      const a = e.target.closest('a[href="#book"]');
      if (!a || e.metaKey || e.ctrlKey) return;
      e.preventDefault();
      setMenu(false);
      loadCalendly()
        .then((Calendly) => Calendly.initPopupWidget({ url: withUtm(CAL) }))
        .catch(() => $("#book").scrollIntoView({ behavior: "smooth" }));
    });
  }

  /* ---------- Sticky booking bar (mobile) + back-to-top ---------- */
  const sticky = $("#stickycta"), totop = $(".totop");
  const hero = $(".hero"), book = $("#book"), footer = $(".ft");
  const seen = new Map();
  const update = () => {
    const pastHero = seen.get(hero) === false;
    const show = pastHero && !seen.get(book) && !seen.get(footer);
    if (sticky) {
      sticky.classList.toggle("is-shown", show);
      sticky.setAttribute("aria-hidden", String(!show));
      $("a", sticky).tabIndex = show ? 0 : -1;
    }
    if (totop) {
      totop.classList.toggle("is-shown", pastHero);
      // Keep the button clear of the booking bar when it is up (mobile).
      const barUp = sticky && show && getComputedStyle(sticky).display !== "none";
      totop.style.setProperty("--totop-lift", barUp ? sticky.offsetHeight + 16 + "px" : "0px");
    }
  };
  if (totop) totop.addEventListener("click", (ev) => {
    ev.preventDefault();
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
    history.replaceState(null, "", location.pathname + location.search);
  });
  if ("IntersectionObserver" in window) {
    const watch = new IntersectionObserver((entries) => {
      entries.forEach((en) => seen.set(en.target, en.isIntersecting));
      update();
    });
    [hero, book, footer].filter(Boolean).forEach((el) => watch.observe(el));
  }

  /* ---------- Fallback form ---------- */
  const form = $("#lead-form");
  if (form) {
    utm.forEach(([k, v]) => {
      const input = document.createElement("input");
      input.type = "hidden"; input.name = k; input.value = v;
      form.appendChild(input);
    });
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      let ok = true;
      $$("[required]", form).forEach((field) => {
        const valid = field.checkValidity() && field.value.trim() !== "";
        field.classList.toggle("is-invalid", !valid);
        if (!valid && ok) { field.focus(); ok = false; }
      });
      if (!ok) return;
      if (form.dataset.endpoint) {
        fetch(form.dataset.endpoint, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } }).catch(() => {});
      }
      $("#form-success").hidden = false;
    });
    form.addEventListener("input", (e) => {
      if (e.target.classList.contains("is-invalid") && e.target.checkValidity()) e.target.classList.remove("is-invalid");
    });
  }

  const year = $("#year");
  if (year) year.textContent = new Date().getFullYear();
})();
