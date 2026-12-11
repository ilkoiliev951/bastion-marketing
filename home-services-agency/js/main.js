(() => {
  "use strict";

  // Icons (Lucide)
  if (window.lucide) window.lucide.createIcons();

  // Duplicate marquee items so the loop is seamless
  const track = document.querySelector(".marquee__track");
  if (track) track.innerHTML += track.innerHTML;

  // Sticky header shadow
  const header = document.querySelector(".header");
  const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 10);
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  // Mobile menu
  const burger = document.getElementById("burger");
  const nav = document.getElementById("nav");
  const setMenu = (open) => {
    nav.classList.toggle("is-open", open);
    burger.setAttribute("aria-expanded", String(open));
    burger.setAttribute("aria-label", open ? "Close menu" : "Open menu");
  };
  burger.addEventListener("click", () => setMenu(!nav.classList.contains("is-open")));
  nav.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => setMenu(false)));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") setMenu(false); });

  // Reveal on scroll + count-up stats
  const countUp = (el) => {
    const target = Number(el.dataset.count);
    const start = performance.now();
    const dur = 1400;
    const tick = (now) => {
      const p = Math.min((now - start) / dur, 1);
      el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };

  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-visible");
        entry.target.querySelectorAll("[data-count]").forEach(countUp);
        io.unobserve(entry.target);
      });
    }, { threshold: 0.15, rootMargin: "0px 0px -40px 0px" });
    document.querySelectorAll(".reveal").forEach((el) => io.observe(el));
  } else {
    document.querySelectorAll(".reveal").forEach((el) => el.classList.add("is-visible"));
    document.querySelectorAll("[data-count]").forEach((el) => (el.textContent = el.dataset.count));
  }

  // ROI calculator
  const $ = (id) => document.getElementById(id);
  const money = (n) => "$" + Math.round(n).toLocaleString("en-US");
  const inputs = ["budget", "cpl", "rate", "ticket"].map((k) => $("i-" + k));

  const paint = (input) => {
    const p = ((input.value - input.min) / (input.max - input.min)) * 100;
    input.style.setProperty("--p", p + "%");
  };

  const calc = () => {
    const budget = +$("i-budget").value;
    const cpl = +$("i-cpl").value;
    const rate = +$("i-rate").value / 100;
    const ticket = +$("i-ticket").value;

    const leads = budget / cpl;
    const jobs = leads * rate;
    const revenue = jobs * ticket;
    const roas = revenue / budget;

    $("o-budget").textContent = money(budget);
    $("o-cpl").textContent = money(cpl);
    $("o-rate").textContent = Math.round(rate * 100) + "%";
    $("o-ticket").textContent = money(ticket);

    $("r-leads").textContent = Math.round(leads).toLocaleString("en-US");
    $("r-jobs").textContent = Math.round(jobs).toLocaleString("en-US");
    $("r-cpj").textContent = jobs > 0 ? money(budget / jobs) : "—";
    $("r-rev").textContent = money(revenue);
    $("r-roas").textContent = roas.toFixed(1) + "x ROAS";

    inputs.forEach(paint);
  };
  inputs.forEach((i) => i.addEventListener("input", calc));
  calc();

  // Lead form (front-end only — connect it to Formspree, Netlify Forms or your CRM)
  const form = $("lead-form");
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    let ok = true;
    form.querySelectorAll("[required]").forEach((field) => {
      const valid = field.checkValidity() && field.value.trim() !== "";
      field.classList.toggle("is-invalid", !valid);
      if (!valid && ok) { field.focus(); ok = false; }
    });
    if (!ok) return;

    // TODO: send the data somewhere, e.g.
    // fetch("https://formspree.io/f/YOUR_ID", { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
    $("form-success").hidden = false;
  });
  form.addEventListener("input", (e) => {
    if (e.target.classList.contains("is-invalid") && e.target.checkValidity()) e.target.classList.remove("is-invalid");
  });

  // Footer year
  $("year").textContent = new Date().getFullYear();
})();
