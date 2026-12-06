/* ============================================================
   SOCIAL PARADOX — interactions
   sticky header · dropdowns · mobile menu · reveals ·
   counters · sliders · marquee · accordion extras
   ============================================================ */
(function () {
  "use strict";

  /* ---------- Sticky header ---------- */
  const header = document.querySelector(".site-header");
  const onScroll = () => {
    if (!header) return;
    header.classList.toggle("scrolled", window.scrollY > 40);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Mobile menu ---------- */
  const burger = document.querySelector(".burger");
  if (burger) {
    burger.addEventListener("click", () => {
      const open = document.body.classList.toggle("menu-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.style.overflow = open ? "hidden" : "";
    });
    document.querySelectorAll(".mobile-menu a").forEach((a) =>
      a.addEventListener("click", () => {
        document.body.classList.remove("menu-open");
        document.body.style.overflow = "";
      })
    );
  }

  /* ---------- Dropdown tap support (touch) ---------- */
  document.querySelectorAll(".nav-item > .nav-link").forEach((link) => {
    link.addEventListener("click", (e) => {
      const item = link.parentElement;
      const dd = item.querySelector(".dropdown");
      if (dd && window.matchMedia("(hover: none)").matches) {
        e.preventDefault();
        document.querySelectorAll(".nav-item").forEach((i) => {
          if (i !== item) i.classList.remove("open-tap");
        });
        item.classList.toggle("open-tap");
      }
    });
  });
  const style = document.createElement("style");
  style.textContent = ".nav-item.open-tap .dropdown{opacity:1;visibility:visible;transform:translateY(0)}";
  document.head.appendChild(style);

  /* ---------- Scroll reveal ---------- */
  const revealEls = document.querySelectorAll(".reveal, .reveal-left, .reveal-right, .reveal-scale");
  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("in-view");
          io.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.14, rootMargin: "0px 0px -40px 0px" }
  );
  revealEls.forEach((el) => io.observe(el));

  /* ---------- Animated counters ---------- */
  const counters = document.querySelectorAll("[data-count]");
  const cio = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        const el = entry.target;
        cio.unobserve(el);
        const target = parseFloat(el.dataset.count);
        const decimals = (el.dataset.count.split(".")[1] || "").length;
        const suffix = el.dataset.suffix || "";
        const prefix = el.dataset.prefix || "";
        const dur = 1600;
        const t0 = performance.now();
        const tick = (t) => {
          const p = Math.min((t - t0) / dur, 1);
          const eased = 1 - Math.pow(1 - p, 4);
          el.textContent = prefix + (target * eased).toFixed(decimals) + suffix;
          if (p < 1) requestAnimationFrame(tick);
        };
        requestAnimationFrame(tick);
      });
    },
    { threshold: 0.5 }
  );
  counters.forEach((el) => cio.observe(el));

  /* ---------- Testimonial / platform sliders ---------- */
  document.querySelectorAll("[data-slider]").forEach((wrap) => {
    const track = wrap.querySelector(".tslider, .pslider");
    const prev = wrap.querySelector("[data-prev]");
    const next = wrap.querySelector("[data-next]");
    if (!track) return;
    const step = () => Math.min(track.clientWidth * 0.9, 460);
    if (prev) prev.addEventListener("click", () => track.scrollBy({ left: -step(), behavior: "smooth" }));
    if (next) next.addEventListener("click", () => track.scrollBy({ left: step(), behavior: "smooth" }));
    // drag to scroll
    let isDown = false, startX = 0, startLeft = 0;
    track.addEventListener("pointerdown", (e) => {
      isDown = true; startX = e.clientX; startLeft = track.scrollLeft;
      track.setPointerCapture(e.pointerId);
    });
    track.addEventListener("pointermove", (e) => {
      if (!isDown) return;
      track.scrollLeft = startLeft - (e.clientX - startX);
    });
    ["pointerup", "pointercancel"].forEach((ev) =>
      track.addEventListener(ev, () => { isDown = false; })
    );
  });

  /* ---------- FAQ: close others when one opens ---------- */
  document.querySelectorAll(".faq").forEach((faq) => {
    const items = faq.querySelectorAll("details");
    items.forEach((d) =>
      d.addEventListener("toggle", () => {
        if (d.open) items.forEach((o) => { if (o !== d) o.open = false; });
      })
    );
  });

  /* ---------- Footer mega wordmark subtle parallax ---------- */
  const mega = document.querySelector(".footer-mega");
  if (mega) {
    window.addEventListener("scroll", () => {
      const r = mega.getBoundingClientRect();
      if (r.top < window.innerHeight && r.bottom > 0) {
        const p = (window.innerHeight - r.top) / (window.innerHeight + r.height);
        mega.style.letterSpacing = 0.02 + p * 0.03 + "em";
      }
    }, { passive: true });
  }

  /* ---------- Hero parallax float on mouse ---------- */
  const heroVisual = document.querySelector(".hero-visual");
  if (heroVisual && window.matchMedia("(hover: hover)").matches) {
    const layers = heroVisual.querySelectorAll(".float-card");
    window.addEventListener("mousemove", (e) => {
      const cx = window.innerWidth / 2, cy = window.innerHeight / 2;
      const dx = (e.clientX - cx) / cx, dy = (e.clientY - cy) / cy;
      layers.forEach((l, i) => {
        const f = (i + 1) * 6;
        l.style.translate = dx * f + "px " + dy * f + "px";
      });
    });
  }
  /* ---------- Contact form (composes a real mailto submission) ---------- */
  const form = document.getElementById("contact-form");
  if (form) {
    const CONTACT_EMAIL = "contact@socialparadox.in";
    const err = form.querySelector("#cf-error");
    const ok = form.querySelector("#cf-success");
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const data = new FormData(form);
      const val = (k) => (data.get(k) || "").toString().trim();
      const name = val("name");
      const email = val("email");
      const msg = val("message");
      const emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
      if (!name || !emailOk || !msg) {
        if (err) err.hidden = false;
        if (ok) ok.hidden = true;
        return;
      }
      if (err) err.hidden = true;
      const biz = val("business");
      const phone = val("phone");
      const service = val("service");
      const subject = "Project enquiry \u2014 " + (service || "General") + (biz ? " \u2014 " + biz : "");
      const body = [
        "Name: " + name,
        biz ? "Business: " + biz : "",
        "Email: " + email,
        phone ? "Phone/WhatsApp: " + phone : "",
        "Service needed: " + service,
        "",
        msg,
      ].filter(Boolean).join("\n");
      window.location.href =
        "mailto:" + CONTACT_EMAIL +
        "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(body);
      if (ok) ok.hidden = false;
    });
  }
})();
