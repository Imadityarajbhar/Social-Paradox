/* ============================================================
   SOCIAL PARADOX — interactions
   sticky header · dropdowns · mobile menu · reveals ·
   counters · sliders · marquee · accordion extras
   ============================================================ */
(function () {
  "use strict";

  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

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
  const mobileMenu = document.getElementById("mobile-menu");
  const setMenu = (open) => {
    document.body.classList.toggle("menu-open", open);
    if (burger) burger.setAttribute("aria-expanded", open ? "true" : "false");
    if (mobileMenu) mobileMenu.setAttribute("aria-hidden", open ? "false" : "true");
    document.body.style.overflow = open ? "hidden" : "";
  };
  if (burger) {
    burger.addEventListener("click", () => setMenu(!document.body.classList.contains("menu-open")));
    document.querySelectorAll(".mobile-menu a").forEach((a) =>
      a.addEventListener("click", () => setMenu(false))
    );
  }

  /* ---------- Dropdown tap support (touch) + keyboard escape ---------- */
  const closeDropdowns = () => {
    document.querySelectorAll(".nav-item.open-tap").forEach((item) => {
      item.classList.remove("open-tap");
      const link = item.querySelector(":scope > .nav-link[aria-expanded]");
      if (link) link.setAttribute("aria-expanded", "false");
    });
  };
  document.querySelectorAll(".nav-item > .nav-link").forEach((link) => {
    link.addEventListener("click", (e) => {
      const item = link.parentElement;
      const dd = item.querySelector(".dropdown");
      if (dd && window.matchMedia("(hover: none)").matches) {
        e.preventDefault();
        const willOpen = !item.classList.contains("open-tap");
        closeDropdowns();
        if (willOpen) {
          item.classList.add("open-tap");
          link.setAttribute("aria-expanded", "true");
        }
      }
    });
  });
  document.addEventListener("click", (e) => {
    if (!e.target.closest(".nav-item")) closeDropdowns();
  });
  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape") return;
    if (document.body.classList.contains("menu-open")) {
      setMenu(false);
      if (burger) burger.focus();
    }
    closeDropdowns();
  });

  /* ---------- Scroll reveal (including silk reveals) ---------- */
  const revealEls = document.querySelectorAll(".reveal, .reveal-left, .reveal-right, .reveal-scale, .silk-reveal");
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
        if (reducedMotion) {
          el.textContent = prefix + target.toFixed(decimals) + suffix;
          return;
        }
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
  if (heroVisual && !reducedMotion && window.matchMedia("(hover: hover)").matches) {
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
  /* ---------- Hero reel & single-active video playback ---------- */
  const heroReel = document.querySelector("[data-hero-reel]");
  if (heroReel && !reducedMotion) {
    const p = heroReel.play();
    if (p && typeof p.catch === "function") p.catch(() => {});
  }
  const allVideos = document.querySelectorAll("video[controls]");
  allVideos.forEach((vid) => {
    vid.addEventListener("play", () => {
      allVideos.forEach((other) => {
        if (other !== vid && !other.paused) other.pause();
      });
    });
  });

  /* ---------- Desktop-only motion: Follow Text, Photo Trail, Spotlight ---------- */
  const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  if (finePointer && !reducedMotion && window.innerWidth >= 900) {
    // 1. Follow Text (subtle cursor-responsive offset / tracking)
    document.querySelectorAll("[data-follow-text]").forEach((el) => {
      const host = el.closest("section, .work-card, .case-card") || el;
      let raf = 0;
      const isPillar = el.classList.contains("pillar-line");
      host.addEventListener("pointermove", (e) => {
        if (raf) return;
        raf = requestAnimationFrame(() => {
          raf = 0;
          const r = host.getBoundingClientRect();
          const dx = Math.max(-1, Math.min(1, ((e.clientX - r.left) / r.width - 0.5) * 2));
          const dy = Math.max(-1, Math.min(1, ((e.clientY - r.top) / r.height - 0.5) * 2));
          el.style.transform = `translate3d(${(dx * 5).toFixed(1)}px, ${(dy * 3).toFixed(1)}px, 0)`;
          if (isPillar) el.style.letterSpacing = `${(0.2 + Math.abs(dx) * 0.025).toFixed(3)}em`;
        });
      }, { passive: true });
      host.addEventListener("pointerleave", () => {
        el.style.transform = "";
        if (isPillar) el.style.letterSpacing = "";
      });
    });

    // 2. Photo Trail (Selected Work / Reels — max 4 nodes, non-blocking)
    document.querySelectorAll("[data-photo-trail]").forEach((zone) => {
      const imgs = (zone.dataset.photoTrail || "").split(",").map((s) => s.trim()).filter(Boolean);
      if (!imgs.length) return;
      let idx = 0, lastX = 0, lastY = 0;
      const active = [];
      zone.addEventListener("pointermove", (e) => {
        const dist = Math.hypot(e.clientX - lastX, e.clientY - lastY);
        if (dist < 95) return;
        lastX = e.clientX; lastY = e.clientY;
        const r = zone.getBoundingClientRect();
        const img = document.createElement("img");
        img.className = "trail-photo";
        img.src = imgs[idx % imgs.length];
        img.alt = "";
        img.setAttribute("aria-hidden", "true");
        img.style.left = `${e.clientX - r.left}px`;
        img.style.top = `${e.clientY - r.top}px`;
        img.style.setProperty("--r", `${((idx % 2 === 0 ? 1 : -1) * (3 + (idx % 4))).toFixed(1)}deg`);
        idx++;
        zone.appendChild(img);
        active.push(img);
        requestAnimationFrame(() => img.classList.add("show"));
        if (active.length > 4) {
          const old = active.shift();
          if (old && old.parentNode) old.remove();
        }
        setTimeout(() => {
          img.classList.remove("show");
          img.classList.add("out");
          setTimeout(() => { if (img.parentNode) img.remove(); }, 450);
        }, 700);
      }, { passive: true });
    });

    // 3. Service Spotlight (ADVERTISE cards & frames)
    document.querySelectorAll("[data-spotlight]").forEach((box) => {
      box.addEventListener("pointermove", (e) => {
        const r = box.getBoundingClientRect();
        box.style.setProperty("--mx", `${e.clientX - r.left}px`);
        box.style.setProperty("--my", `${e.clientY - r.top}px`);
      }, { passive: true });
    });
  }

  /* ---------- Pond Ripple (restrained single pulse on interaction) ---------- */
  if (!reducedMotion) {
    document.querySelectorAll(".btn, .work-card .sc-visual, .reel-frame, .contact-card").forEach((el) => {
      el.addEventListener("pointerdown", (e) => {
        if (e.button !== 0 && e.pointerType === "mouse") return;
        const prev = el.querySelector(".pond-ripple");
        if (prev) prev.remove();
        const r = el.getBoundingClientRect();
        const size = Math.max(r.width, r.height) * 1.4;
        const rip = document.createElement("span");
        rip.className = "pond-ripple";
        rip.style.width = `${size}px`;
        rip.style.height = `${size}px`;
        rip.style.left = `${e.clientX - r.left - size / 2}px`;
        rip.style.top = `${e.clientY - r.top - size / 2}px`;
        el.appendChild(rip);
        const clean = () => { if (rip.parentNode) rip.remove(); };
        rip.addEventListener("animationend", clean, { once: true });
        setTimeout(clean, 600);
      }, { passive: true });
    });
  }

  /* ---------- Contact form (composes a real mailto submission) ---------- */
  const form = document.getElementById("contact-form");
  if (form) {
    const CONTACT_EMAIL = "contact@socialparadox.in";
    const err = form.querySelector("#cf-error");
    const ok = form.querySelector("#cf-success");
    const nameEl = form.querySelector("#cf-name");
    const emailEl = form.querySelector("#cf-email");
    const msgEl = form.querySelector("#cf-msg");
    const isEmail = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);

    [nameEl, emailEl, msgEl].forEach((field) => {
      if (!field) return;
      field.addEventListener("input", () => {
        const v = field.value.trim();
        const valid = field === emailEl ? isEmail(v) : Boolean(v);
        if (valid) field.removeAttribute("aria-invalid");
        if (err && !err.hidden && nameEl.value.trim() && isEmail(emailEl.value.trim()) && msgEl.value.trim()) {
          err.hidden = true;
        }
      });
    });

    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const data = new FormData(form);
      const val = (k) => (data.get(k) || "").toString().trim();
      const name = val("name");
      const email = val("email");
      const msg = val("message");
      const invalid = [
        [!name, nameEl],
        [!isEmail(email), emailEl],
        [!msg, msgEl],
      ];
      invalid.forEach(([bad, el]) => {
        if (!el) return;
        if (bad) el.setAttribute("aria-invalid", "true");
        else el.removeAttribute("aria-invalid");
      });
      const firstBad = invalid.find(([bad]) => bad);
      if (firstBad) {
        if (err) err.hidden = false;
        if (ok) ok.hidden = true;
        if (firstBad[1]) firstBad[1].focus();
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
