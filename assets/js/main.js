/* ============================================================
   SOCIAL PARADOX — Interactive Controls (Stitch Architecture)
   mobile drawer · dropdown tap · inline 9:16 reels · contact form
   ============================================================ */
(function () {
  "use strict";

  const PLAY_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>';
  const VOL_OFF_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5L6 9H2v6h4l5 4V5z"/><path d="M22 9l-6 6M16 9l6 6"/></svg>';
  const VOL_ON_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5L6 9H2v6h4l5 4V5z"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/></svg>';
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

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

  /* ---------- Single-active audio (preserve muted ambient autoplay) ---------- */
  const muteOtherAudio = (current) => {
    document.querySelectorAll("video").forEach((v) => {
      if (v !== current) {
        if (!v.muted) v.muted = true;
        if (!v.hasAttribute("autoplay") && !v.paused) v.pause();
      }
    });
  };

  const ensureMutedAutoplay = (vid) => {
    if (!vid || reducedMotion) return;
    vid.muted = true;
    if (vid.paused) {
      const p = vid.play();
      if (p && typeof p.catch === "function") p.catch(() => {});
    }
  };

  document.querySelectorAll("video[autoplay]").forEach((vid) => {
    if (reducedMotion) {
      vid.pause();
      vid.removeAttribute("autoplay");
    } else {
      ensureMutedAutoplay(vid);
    }
  });

  if (!reducedMotion && "IntersectionObserver" in window) {
    const vidIo = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) ensureMutedAutoplay(entry.target);
        });
      },
      { threshold: 0.15 }
    );
    document.querySelectorAll("video[autoplay]").forEach((v) => vidIo.observe(v));
  }

  document.querySelectorAll("video[controls]").forEach((vid) => {
    vid.addEventListener("volumechange", () => {
      if (!vid.muted && !vid.paused) muteOtherAudio(vid);
    });
    vid.addEventListener("play", () => {
      if (!vid.muted) muteOtherAudio(vid);
    });
  });

  /* ---------- 9:16 Reel sound / play controls ---------- */
  document.querySelectorAll("[data-reel-toggle]").forEach((btn) => {
    const card = btn.closest("article");
    const vid = card ? card.querySelector("video") : null;
    if (!vid) return;

    const syncIcon = () => {
      const playing = !vid.paused && !vid.ended;
      const unmuted = playing && !vid.muted;
      if (!playing) {
        btn.innerHTML = PLAY_SVG;
        btn.classList.remove("is-unmuted");
        btn.setAttribute("aria-pressed", "false");
        btn.setAttribute("aria-label", "Play reel");
      } else if (unmuted) {
        btn.innerHTML = VOL_ON_SVG;
        btn.classList.add("is-unmuted");
        btn.setAttribute("aria-pressed", "true");
        btn.setAttribute("aria-label", "Mute reel");
      } else {
        btn.innerHTML = VOL_OFF_SVG;
        btn.classList.remove("is-unmuted");
        btn.setAttribute("aria-pressed", "false");
        btn.setAttribute("aria-label", "Unmute reel");
      }
    };

    const toggleReel = () => {
      if (vid.paused || vid.ended) {
        muteOtherAudio(vid);
        vid.muted = false;
        const p = vid.play();
        if (p && typeof p.catch === "function") {
          p.catch(() => {
            vid.muted = true;
            vid.play().catch(() => {});
          });
        }
      } else if (vid.muted) {
        muteOtherAudio(vid);
        vid.muted = false;
      } else {
        vid.muted = true;
      }
      syncIcon();
    };

    syncIcon();
    btn.addEventListener("click", toggleReel);
    vid.addEventListener("click", toggleReel);
    vid.addEventListener("play", syncIcon);
    vid.addEventListener("pause", syncIcon);
    vid.addEventListener("ended", syncIcon);
    vid.addEventListener("volumechange", syncIcon);
  });

  /* ---------- Built For The Feed: Autoplay Carousel + Left/Right Arrows ---------- */
  document.querySelectorAll("[data-feed-carousel]").forEach((shell) => {
    const viewport = shell.querySelector("[data-carousel-viewport]");
    const track = shell.querySelector(".sp-carousel-track");
    const prevBtn = shell.querySelector("[data-carousel-prev]");
    const nextBtn = shell.querySelector("[data-carousel-next]");
    if (!viewport || !track) return;

    const getStep = () => {
      const firstCard = track.querySelector(".sp-reel-card");
      if (!firstCard) return 320;
      const gap = parseFloat(getComputedStyle(track).columnGap || getComputedStyle(track).gap || "20") || 20;
      return firstCard.getBoundingClientRect().width + gap;
    };

    const stepSlide = (dir) => {
      const maxScroll = viewport.scrollWidth - viewport.clientWidth;
      if (maxScroll <= 4) return;
      const step = getStep();
      if (dir > 0) {
        if (viewport.scrollLeft >= maxScroll - 8) {
          viewport.scrollTo({ left: 0, behavior: reducedMotion ? "auto" : "smooth" });
        } else {
          viewport.scrollBy({ left: step, behavior: reducedMotion ? "auto" : "smooth" });
        }
      } else {
        if (viewport.scrollLeft <= 8) {
          viewport.scrollTo({ left: maxScroll, behavior: reducedMotion ? "auto" : "smooth" });
        } else {
          viewport.scrollBy({ left: -step, behavior: reducedMotion ? "auto" : "smooth" });
        }
      }
    };

    let pauseUntil = 0;
    const pauseBriefly = () => { pauseUntil = Date.now() + 7000; };

    if (prevBtn) prevBtn.addEventListener("click", () => { pauseBriefly(); stepSlide(-1); });
    if (nextBtn) nextBtn.addEventListener("click", () => { pauseBriefly(); stepSlide(1); });

    let isPointerInside = false;
    shell.addEventListener("pointerenter", () => { isPointerInside = true; });
    shell.addEventListener("pointerleave", () => { isPointerInside = false; });
    viewport.addEventListener("touchstart", pauseBriefly, { passive: true });
    viewport.addEventListener("wheel", pauseBriefly, { passive: true });

    if (!reducedMotion) {
      const hasUnmutedReel = () =>
        Array.from(shell.querySelectorAll("video")).some((v) => !v.muted && !v.paused);
      const timer = window.setInterval(() => {
        if (isPointerInside || Date.now() < pauseUntil || shell.contains(document.activeElement) || hasUnmutedReel()) {
          return;
        }
        stepSlide(1);
      }, 3600);
      window.addEventListener("pagehide", () => clearInterval(timer));
    }
  });

  /* ---------- Hero Reels: All 3 Autoplay + Option B/C Highlights ---------- */
  const heroSection = document.getElementById("hero");
  const heroReels = document.querySelector("[data-hero-reels]");

  if (heroReels && !reducedMotion) {
    const cards = Array.from(heroReels.querySelectorAll(".sp-hcard"));
    let activeIdx = 0;
    let hoveredCard = null;

    cards.forEach((card) => ensureMutedAutoplay(card.querySelector("video")));

    const activateCard = (idx) => {
      cards.forEach((card, i) => {
        card.classList.toggle("is-live", i === idx);
        ensureMutedAutoplay(card.querySelector("video"));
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
