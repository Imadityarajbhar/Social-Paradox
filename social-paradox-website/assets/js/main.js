/* ============================================================
   SOCIAL PARADOX - Interactive Controls (Stitch Architecture)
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
    vid.addEventListener("click", (e) => {
      if (card.closest("[data-feed-carousel]") && !card.classList.contains("is-center")) return;
      e.stopPropagation();
      toggleReel();
    });
    vid.addEventListener("play", syncIcon);
    vid.addEventListener("pause", syncIcon);
    vid.addEventListener("ended", syncIcon);
    vid.addEventListener("volumechange", syncIcon);
  });

  /* ---------- Built For The Feed: Continuous Right-to-Left 5-Card 3D Coverflow ---------- */
  document.querySelectorAll("[data-feed-carousel]").forEach((shell) => {
    const viewport = shell.querySelector("[data-carousel-viewport]");
    const track = shell.querySelector(".sp-carousel-track");
    const prevBtn = shell.querySelector("[data-carousel-prev]");
    const nextBtn = shell.querySelector("[data-carousel-next]");
    if (!viewport || !track) return;

    const cards = Array.from(track.querySelectorAll(".sp-reel-card"));
    const count = cards.length;
    if (count === 0) return;

    let pos = 0;
    let snapTarget = null;
    let manualPauseUntil = 0;
    let lastTs = 0;
    let dragging = false;
    let dragStartX = 0;
    let dragStartPos = 0;

    const wrapDiff = (raw) => {
      let d = ((raw % count) + count) % count;
      if (d > count / 2) d -= count;
      return d;
    };

    const getStageMetrics = () => {
      const stageW = viewport.clientWidth || 1260;
      const cardW = cards[0].offsetWidth || 244;
      if (stageW >= 1024) {
        return { spacing: Math.min(256, Math.max(206, stageW * 0.202)), maxVis: 2.6, centerScale: 1.08, stepScale: 0.18, minScale: 0.68, rotStep: 13 };
      }
      if (stageW >= 640) {
        return { spacing: Math.min(180, stageW * 0.21), maxVis: 2.5, centerScale: 1.07, stepScale: 0.17, minScale: 0.68, rotStep: 14 };
      }
      return { spacing: Math.max(115, cardW * 0.68), maxVis: 2.2, centerScale: 1.04, stepScale: 0.18, minScale: 0.66, rotStep: 16 };
    };

    const renderCoverflow = () => {
      const m = getStageMetrics();
      let closestIdx = 0;
      let closestAbs = Infinity;

      cards.forEach((card, i) => {
        const diff = wrapDiff(i - pos);
        const absD = Math.abs(diff);
        if (absD < closestAbs) {
          closestAbs = absD;
          closestIdx = i;
        }
        if (absD > m.maxVis) {
          card.style.opacity = "0";
          card.style.visibility = "hidden";
          card.style.pointerEvents = "none";
          card.style.zIndex = "0";
          card.style.transform = `translate3d(-50%, -50%, -260px) scale(0.6)`;
          card.classList.remove("is-center");
          return;
        }

        // Compress spacing slightly on outer slots (|diff| > 1) so 5 cards nest symmetrically
        const sign = diff < 0 ? -1 : 1;
        const x =
          absD <= 1
            ? diff * m.spacing
            : sign * (m.spacing + (absD - 1) * m.spacing * 0.84);
        const scale = Math.max(m.minScale, m.centerScale - absD * m.stepScale);
        const z = -absD * 68;
        const rotY = Math.max(-28, Math.min(28, -diff * m.rotStep));
        const opacity = Math.max(0, 1 - absD * 0.22);
        const zIndex = Math.round(20 - absD * 4);

        card.style.visibility = "visible";
        card.style.pointerEvents = "auto";
        card.style.opacity = opacity.toFixed(3);
        card.style.zIndex = String(zIndex);
        card.style.transform = `translate3d(calc(-50% + ${x.toFixed(1)}px), -50%, ${z.toFixed(1)}px) rotateY(${rotY.toFixed(2)}deg) scale(${scale.toFixed(3)})`;
        card.classList.toggle("is-center", absD < 0.38);
      });

      shell.dataset.activeIndex = String(((closestIdx % count) + count) % count);
      shell.dataset.pos = pos.toFixed(3);
    };

    const stepCard = (dir) => {
      manualPauseUntil = performance.now() + 2400;
      snapTarget = Math.round(pos) + dir;
      if (reducedMotion) {
        pos = snapTarget;
        snapTarget = null;
        renderCoverflow();
      }
    };

    if (prevBtn) prevBtn.addEventListener("click", () => stepCard(-1));
    if (nextBtn) nextBtn.addEventListener("click", () => stepCard(1));

    // Clicking a side reel card centers it smoothly without interrupting button toggles
    cards.forEach((card, i) => {
      card.addEventListener("click", (e) => {
        if (e.target.closest("[data-reel-toggle]")) return;
        const diff = wrapDiff(i - pos);
        if (Math.abs(diff) > 0.35) {
          manualPauseUntil = performance.now() + 2400;
          snapTarget = pos + diff;
        }
      });
    });

    // Touch / pointer swipe support
    viewport.addEventListener("pointerdown", (e) => {
      if (e.target.closest("[data-reel-toggle]") || e.target.closest("[data-carousel-prev]") || e.target.closest("[data-carousel-next]")) return;
      dragging = true;
      snapTarget = null;
      dragStartX = e.clientX;
      dragStartPos = pos;
    });
    window.addEventListener("pointermove", (e) => {
      if (!dragging) return;
      const m = getStageMetrics();
      const dx = e.clientX - dragStartX;
      pos = dragStartPos - dx / m.spacing;
      renderCoverflow();
    });
    const endDrag = () => {
      if (!dragging) return;
      dragging = false;
      manualPauseUntil = performance.now() + 1800;
      snapTarget = Math.round(pos);
    };
    window.addEventListener("pointerup", endDrag);
    window.addEventListener("pointercancel", endDrag);

    window.addEventListener("resize", renderCoverflow, { passive: true });
    renderCoverflow();

    if (!reducedMotion) {
      const hasUnmutedReel = () =>
        cards.some((c) => {
          const v = c.querySelector("video");
          return v && !v.muted && !v.paused;
        });

      const tick = (ts) => {
        if (!lastTs) lastTs = ts;
        const dt = Math.min(0.05, (ts - lastTs) / 1000);
        lastTs = ts;

        if (!dragging) {
          if (snapTarget !== null) {
            const delta = snapTarget - pos;
            if (Math.abs(delta) < 0.004) {
              pos = ((snapTarget % count) + count) % count;
              snapTarget = null;
            } else {
              pos += delta * Math.min(1, dt * 8.5);
            }
          } else if (ts >= manualPauseUntil && !hasUnmutedReel()) {
            // Continuous right-to-left motion (~0.26 cards/sec)
            pos = (pos + dt * 0.26) % count;
          }
          renderCoverflow();
        }
        requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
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

  /* ---------- Multi-Website Browser Switcher (Storefront / AIM's / Agency UI) ---------- */
  document.querySelectorAll("[data-site-switcher]").forEach((root) => {
    const tabs = Array.from(root.querySelectorAll("[data-site-tab]"));
    const img = root.querySelector("[data-site-img]");
    if (!tabs.length || !img) return;
    let activeIdx = 0;
    let paused = false;

    const activateSite = (idx) => {
      activeIdx = idx;
      const tab = tabs[idx];
      tabs.forEach((t, i) => {
        const on = i === idx;
        t.classList.toggle("is-active", on);
        t.setAttribute("aria-selected", on ? "true" : "false");
      });
      const nextSrc = tab.getAttribute("data-site-src");
      const nextAlt = tab.getAttribute("data-site-alt") || "";
      if (nextSrc && img.getAttribute("src") !== nextSrc) {
        img.src = nextSrc;
        img.alt = nextAlt;
      }
    };

    tabs.forEach((tab, idx) => {
      tab.addEventListener("click", (e) => {
        e.stopPropagation();
        paused = true;
        activateSite(idx);
      });
    });

    root.addEventListener("pointerenter", () => { paused = true; });
    root.addEventListener("pointerleave", () => { paused = false; });

    if (!reducedMotion) {
      const rot = window.setInterval(() => {
        if (paused) return;
        activateSite((activeIdx + 1) % tabs.length);
      }, 6500);
      window.addEventListener("pagehide", () => clearInterval(rot));
    }
  });

  /* ---------- Case Studies Switcher (Minimal Bento + Editorial List) ---------- */
  document.querySelectorAll("[data-cases-switcher]").forEach((root) => {
    const tabs = Array.from(root.querySelectorAll("[data-case-tab]"));
    const panels = Array.from(root.querySelectorAll("[data-case-panel]"));
    if (!tabs.length || !panels.length) return;

    const selectCase = (idx) => {
      tabs.forEach((tab, i) => {
        const on = i === idx;
        tab.classList.toggle("is-active", on);
        tab.setAttribute("aria-selected", on ? "true" : "false");
      });
      panels.forEach((panel, i) => {
        const on = i === idx;
        panel.classList.toggle("is-active", on);
        panel.hidden = !on;
        const vid = panel.querySelector("video");
        if (vid && on) ensureMutedAutoplay(vid);
      });
    };

    tabs.forEach((tab, idx) => {
      tab.addEventListener("click", () => selectCase(idx));
      tab.addEventListener("keydown", (e) => {
        if (e.key === "ArrowDown" || e.key === "ArrowRight") {
          e.preventDefault();
          const next = (idx + 1) % tabs.length;
          selectCase(next);
          tabs[next].focus();
        } else if (e.key === "ArrowUp" || e.key === "ArrowLeft") {
          e.preventDefault();
          const prev = (idx - 1 + tabs.length) % tabs.length;
          selectCase(prev);
          tabs[prev].focus();
        }
      });
    });
  });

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

      const subject = `Project enquiry: ${name} (${svcEl?.value || "Social Paradox"})`;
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

  /* ---------- Hero Metric Count-Up ---------- */
  const counterEls = Array.from(document.querySelectorAll("[data-count-to]"));
  if (counterEls.length && !reducedMotion) {
    const animateCounter = (el) => {
      if (el.dataset.counted === "1") return;
      el.dataset.counted = "1";
      const target = Number(el.getAttribute("data-count-to"));
      const suffix = el.getAttribute("data-count-suffix") || "";
      if (!Number.isFinite(target)) return;
      const duration = 1200;
      const startTime = performance.now();
      el.textContent = `0${suffix}`;
      const tick = (now) => {
        const progress = Math.min((now - startTime) / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        const current = Math.round(target * eased);
        el.textContent = `${current}${suffix}`;
        if (progress < 1) {
          requestAnimationFrame(tick);
        } else {
          el.textContent = `${target}${suffix}`;
        }
      };
      requestAnimationFrame(tick);
    };

    if ("IntersectionObserver" in window) {
      const counterIo = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            animateCounter(entry.target);
            counterIo.unobserve(entry.target);
          });
        },
        { threshold: 0.25 }
      );
      counterEls.forEach((el) => counterIo.observe(el));
    } else {
      counterEls.forEach(animateCounter);
    }
  }
})();
