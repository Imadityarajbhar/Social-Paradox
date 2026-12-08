/* ============================================================
   SOCIAL PARADOX — Interactive Controls (Stitch Architecture)
   mobile drawer · dropdown tap · inline 9:16 reels · contact form
   ============================================================ */
(function () {
  "use strict";

  const PLAY_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>';
  const PAUSE_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 5h4v14H6zm8 0h4v14h-4z"/></svg>';

  /* ---------- Mobile menu ---------- */
  const burger = document.querySelector(".sp-burger");
  const mobileMenu = document.getElementById("mobile-menu");
  const setMenu = (open) => {
    document.body.classList.toggle("menu-open", open);
    if (burger) {
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      burger.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    }
    if (mobileMenu) mobileMenu.setAttribute("aria-hidden", open ? "false" : "true");
    document.body.style.overflow = open ? "hidden" : "";
  };
  if (burger) {
    burger.addEventListener("click", () => setMenu(!document.body.classList.contains("menu-open")));
    document.querySelectorAll(".sp-mobile-menu a").forEach((a) =>
      a.addEventListener("click", () => setMenu(false))
    );
  }

  /* ---------- Dropdown tap support (touch) + Escape ---------- */
  const closeDropdowns = () => {
    document.querySelectorAll(".sp-nav-item.open-tap").forEach((item) => {
      item.classList.remove("open-tap");
      const link = item.querySelector(":scope > .sp-nav-link[aria-expanded]");
      if (link) link.setAttribute("aria-expanded", "false");
    });
  };
  document.querySelectorAll(".sp-nav-item > .sp-nav-link").forEach((link) => {
    link.addEventListener("click", (e) => {
      const item = link.parentElement;
      const dd = item.querySelector(".sp-dd");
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
    if (!e.target.closest(".sp-nav-item")) closeDropdowns();
  });
  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape") return;
    if (document.body.classList.contains("menu-open")) {
      setMenu(false);
      if (burger) burger.focus();
    }
    closeDropdowns();
  });

  /* ---------- Single-active playback across all <video> elements ---------- */
  const stopOtherVideos = (current) => {
    document.querySelectorAll("video").forEach((v) => {
      if (v !== current && !v.paused) {
        v.pause();
      }
    });
    document.querySelectorAll("[data-reel-toggle]").forEach((btn) => {
      const card = btn.closest("article");
      const vid = card ? card.querySelector("video") : null;
      if (vid && vid !== current) {
        btn.innerHTML = PLAY_SVG;
        btn.setAttribute("aria-pressed", "false");
      }
    });
  };

  document.querySelectorAll("video[controls]").forEach((vid) => {
    vid.addEventListener("play", () => stopOtherVideos(vid));
  });

  /* ---------- 9:16 Reel play/pause buttons ---------- */
  document.querySelectorAll("[data-reel-toggle]").forEach((btn) => {
    const card = btn.closest("article");
    const vid = card ? card.querySelector("video") : null;
    if (!vid) return;

    const syncIcon = () => {
      const playing = !vid.paused && !vid.ended;
      btn.innerHTML = playing ? PAUSE_SVG : PLAY_SVG;
      btn.setAttribute("aria-pressed", playing ? "true" : "false");
    };

    const togglePlay = () => {
      if (vid.paused || vid.ended) {
        stopOtherVideos(vid);
        vid.muted = false;
        const p = vid.play();
        if (p && typeof p.catch === "function") {
          p.catch(() => {
            vid.muted = true;
            vid.play().catch(() => {});
          });
        }
      } else {
        vid.pause();
      }
    };

    btn.addEventListener("click", togglePlay);
    vid.addEventListener("click", togglePlay);
    vid.addEventListener("play", syncIcon);
    vid.addEventListener("pause", syncIcon);
    vid.addEventListener("ended", syncIcon);
  });

  /* ---------- Hero Reels: Option B (Cursor Depth Parallax) + Option C (Muted Loop Sequence) ---------- */
  const heroSection = document.getElementById("hero");
  const heroReels = document.querySelector("[data-hero-reels]");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  if (heroReels && !reducedMotion) {
    const cards = Array.from(heroReels.querySelectorAll(".sp-hcard"));
    let activeIdx = 0;
    let hoveredCard = null;

    const activateCard = (idx) => {
      cards.forEach((card, i) => {
        const vid = card.querySelector("video");
        const on = i === idx;
        card.classList.toggle("is-live", on);
        if (!vid) return;
        if (on) {
          vid.muted = true;
          const p = vid.play();
          if (p && typeof p.catch === "function") p.catch(() => {});
        } else if (!vid.paused) {
          vid.pause();
        }
      });
    };

    activateCard(0);
    let seqTimer = window.setInterval(() => {
      if (hoveredCard !== null) return;
      activeIdx = (activeIdx + 1) % cards.length;
      activateCard(activeIdx);
    }, 4500);

    cards.forEach((card, idx) => {
      card.addEventListener("pointerenter", () => {
        hoveredCard = idx;
        activateCard(idx);
      });
      card.addEventListener("pointerleave", () => {
        if (hoveredCard === idx) hoveredCard = null;
      });
    });

    if (heroSection && finePointer) {
      let raf = 0;
      heroSection.addEventListener("pointermove", (e) => {
        if (raf) return;
        raf = requestAnimationFrame(() => {
          raf = 0;
          const r = heroSection.getBoundingClientRect();
          const dx = Math.max(-1, Math.min(1, ((e.clientX - r.left) / r.width - 0.5) * 2));
          const dy = Math.max(-1, Math.min(1, ((e.clientY - r.top) / r.height - 0.5) * 2));
          cards.forEach((card) => {
            const d = parseFloat(card.dataset.depth || "0.6") * 10;
            card.style.setProperty("--px", `${(dx * d).toFixed(1)}px`);
            card.style.setProperty("--py", `${(dy * d * 0.7).toFixed(1)}px`);
          });
        });
      }, { passive: true });

      heroSection.addEventListener("pointerleave", () => {
        cards.forEach((card) => {
          card.style.setProperty("--px", "0px");
          card.style.setProperty("--py", "0px");
        });
      });
    }
    window.addEventListener("pagehide", () => clearInterval(seqTimer));
  }

  /* ---------- Contact form validation & mailto fallback ---------- */
  const form = document.getElementById("contact-form");
  if (form) {
    const errEl = document.getElementById("cf-error");
    const okEl = document.getElementById("cf-success");
    const nameEl = document.getElementById("cf-name");
    const emailEl = document.getElementById("cf-email");
    const msgEl = document.getElementById("cf-msg");
    const bizEl = document.getElementById("cf-biz");
    const phoneEl = document.getElementById("cf-phone");
    const svcEl = document.getElementById("cf-service");

    const clearInvalid = (el) => {
      if (el) el.removeAttribute("aria-invalid");
      if (errEl) errEl.hidden = true;
    };
    [nameEl, emailEl, msgEl].forEach((el) => el && el.addEventListener("input", () => clearInvalid(el)));

    form.addEventListener("submit", (e) => {
      e.preventDefault();
      if (errEl) errEl.hidden = true;
      if (okEl) okEl.hidden = true;

      const name = (nameEl?.value || "").trim();
      const email = (emailEl?.value || "").trim();
      const msg = (msgEl?.value || "").trim();
      const emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);

      let firstBad = null;
      if (!name) { nameEl.setAttribute("aria-invalid", "true"); firstBad = firstBad || nameEl; }
      if (!emailOk) { emailEl.setAttribute("aria-invalid", "true"); firstBad = firstBad || emailEl; }
      if (!msg) { msgEl.setAttribute("aria-invalid", "true"); firstBad = firstBad || msgEl; }

      if (firstBad) {
        if (errEl) errEl.hidden = false;
        firstBad.focus();
        return;
      }

      const subject = `Project enquiry — ${name} (${svcEl?.value || "Social Paradox"})`;
      const bodyLines = [
        `Name: ${name}`,
        `Business: ${(bizEl?.value || "").trim() || "Not specified"}`,
        `Email: ${email}`,
        `Phone / WhatsApp: ${(phoneEl?.value || "").trim() || "Not specified"}`,
        `Service: ${svcEl?.value || "Not specified"}`,
        "",
        msg,
      ];
      const mailto = `mailto:contact@socialparadox.in?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(bodyLines.join("\n"))}`;
      if (okEl) okEl.hidden = false;
      window.location.href = mailto;
    });
  }
})();
