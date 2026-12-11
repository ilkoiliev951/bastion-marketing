(() => {
  "use strict";
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  if (window.lucide) window.lucide.createIcons();

  /* ---------- Links between subdomains ----------
     Each niche lives on its own subdomain (dental.example.com).
     Links carry data-site="dental" (or "root") and are rewritten for the
     domain the page is actually served from, so the same build works on
     localhost (dental.localhost:5178) and on the live domain. */
  const SITES = (document.body.dataset.sites || "").split(",").filter(Boolean);
  const host = location.hostname;
  const labels = host.split(".");
  const rootHost = SITES.includes(labels[0]) || labels[0] === "www" ? labels.slice(1).join(".") : host;
  const isLocalFile = location.protocol === "file:";
  if (!isLocalFile && rootHost) {
    const port = location.port ? ":" + location.port : "";
    $$("a[data-site]").forEach((a) => {
      const site = a.dataset.site;
      const hash = a.getAttribute("href").split("#")[1];
      a.href = `${location.protocol}//${site === "root" ? "" : site + "."}${rootHost}${port}/${hash ? "#" + hash : ""}`;
    });
  }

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

  /* ---------- Booking form (front-end only) ---------- */
  const form = $("#lead-form");
  if (form) {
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
