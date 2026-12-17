(() => {
  "use strict";
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  if (window.lucide) window.lucide.createIcons();

  /* ---------- Header + mobile menu ---------- */
  const header = $(".header");
  const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 10);
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  const burger = $("#burger"), nav = $("#nav");
  const setMenu = (open) => {
    nav.classList.toggle("is-open", open);
    burger.setAttribute("aria-expanded", String(open));
    burger.setAttribute("aria-label", open ? "Close menu" : "Open menu");
  };
  burger.addEventListener("click", () => setMenu(!nav.classList.contains("is-open")));
  $$("a", nav).forEach((a) => a.addEventListener("click", () => setMenu(false)));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") setMenu(false); });

  /* ---------- Hero slider ---------- */
  const slider = $(".slider");
  if (slider) {
    const slides = $$(".slide", slider);
    const dots = $$(".slider__dot", slider);
    const countEl = $(".slider__count b", slider);
    const DURATION = 6500;
    slider.style.setProperty("--slide-ms", DURATION + "ms");
    let index = 0, timer = null, paused = false, startedAt = 0, remaining = DURATION;

    const go = (n) => {
      index = (n + slides.length) % slides.length;
      slides.forEach((s, i) => {
        s.classList.toggle("is-active", i === index);
        s.setAttribute("aria-hidden", String(i !== index));
      });
      dots.forEach((d, i) => {
        d.classList.remove("is-active", "is-done");
        void d.offsetWidth; // restart the progress animation
        if (i < index) d.classList.add("is-done");
        if (i === index) d.classList.add("is-active");
        d.setAttribute("aria-current", i === index ? "true" : "false");
      });
      if (countEl) countEl.textContent = String(index + 1).padStart(2, "0");
      remaining = DURATION;
      schedule();
    };
    const schedule = () => {
      clearTimeout(timer);
      if (paused || slides.length < 2) return;
      startedAt = Date.now();
      timer = setTimeout(() => go(index + 1), remaining);
    };
    const pause = () => {
      if (paused) return;
      paused = true;
      slider.classList.add("is-paused");
      clearTimeout(timer);
      remaining = Math.max(0, remaining - (Date.now() - startedAt));
    };
    const resume = () => {
      if (!paused) return;
      paused = false;
      slider.classList.remove("is-paused");
      schedule();
    };

    dots.forEach((d, i) => d.addEventListener("click", () => go(i)));
    $(".slider__prev", slider)?.addEventListener("click", () => go(index - 1));
    $(".slider__next", slider)?.addEventListener("click", () => go(index + 1));
    slider.addEventListener("mouseenter", pause);
    slider.addEventListener("mouseleave", resume);
    slider.addEventListener("focusin", pause);
    slider.addEventListener("focusout", resume);
    document.addEventListener("visibilitychange", () => (document.hidden ? pause() : resume()));
    slider.addEventListener("keydown", (e) => {
      if (e.key === "ArrowLeft") go(index - 1);
      if (e.key === "ArrowRight") go(index + 1);
    });

    // Swipe
    let x0 = null;
    slider.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; }, { passive: true });
    slider.addEventListener("touchend", (e) => {
      if (x0 === null) return;
      const dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 45) go(index + (dx < 0 ? 1 : -1));
      x0 = null;
    });

    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) paused = true;
    go(0);
  }

  /* ---------- VSL player ---------- */
  $$(".vsl__player").forEach((player) => {
    const poster = $(".vsl__poster", player);
    const embed = player.dataset.embed;
    poster.addEventListener("click", () => {
      if (!embed) {
        const soon = $(".vsl__soon", player);
        soon.classList.add("is-shown");
        setTimeout(() => soon.classList.remove("is-shown"), 2500);
        return;
      }
      const src = embed + (embed.includes("?") ? "&" : "?") + "autoplay=1";
      player.innerHTML = `<iframe src="${src}" title="${poster.getAttribute("aria-label") || "Video"}" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe>`;
    });
  });

  /* ---------- Reveal on scroll ---------- */
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-visible");
        io.unobserve(entry.target);
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    $$(".reveal").forEach((el) => io.observe(el));
  } else {
    $$(".reveal").forEach((el) => el.classList.add("is-visible"));
  }

  /* ---------- Booking: Calendly (lazy) with fallback to the form ---------- */
  // UTM parameters on this page are passed on to Calendly and to the form.
  const utm = [...new URLSearchParams(location.search)].filter(([k]) => k.startsWith("utm_"));
  const CAL = document.body.dataset.calendly || ""; // empty while the placeholder link is set
  const withUtm = (u) => {
    const url = new URL(u);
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
    }).catch(() => {
      // Calendly unreachable: show the call-back form instead.
      inline.hidden = true;
      const alt = $(".book__alt");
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

  // Every "#book" button opens the Calendly popup when a real link is set;
  // otherwise it keeps its default behaviour (scroll to the booking form).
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

  /* ---------- Sticky booking bar (mobile) ---------- */
  const sticky = $("#stickycta");
  if (sticky && "IntersectionObserver" in window) {
    const hero = $(".slider") || $(".hero"), book = $("#book"), footer = $(".footer");
    const state = new Map();
    const update = () => {
      const show = state.get(hero) === false && !state.get(book) && !state.get(footer);
      sticky.classList.toggle("is-shown", show);
      sticky.setAttribute("aria-hidden", String(!show));
      $("a", sticky).tabIndex = show ? 0 : -1;
    };
    const stickyIo = new IntersectionObserver((entries) => {
      entries.forEach((en) => state.set(en.target, en.isIntersecting));
      update();
    });
    [hero, book, footer].filter(Boolean).forEach((el) => stickyIo.observe(el));
  }

  /* ---------- Booking form (front-end only) ---------- */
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
      const endpoint = form.dataset.endpoint;
      if (endpoint) {
        fetch(endpoint, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } }).catch(() => {});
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
