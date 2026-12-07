(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Header: solid once scrolled, tucks away when scrolling down
  const head = $(".site-head"), menu = $("#menu"), menuBtn = $(".menu-btn");
  let last = scrollY;
  const onScroll = () => {
    const y = scrollY;
    head.classList.toggle("solid", y > 24);
    head.classList.toggle("away", y > 500 && y > last && menu.hidden);
    last = y;
  };
  addEventListener("scroll", onScroll, { passive: true }); onScroll();

  // Mobile menu
  const setMenu = (open) => { menu.hidden = !open; menuBtn.setAttribute("aria-expanded", String(open)); menuBtn.textContent = open ? "Close" : "Menu"; };
  menuBtn.addEventListener("click", () => setMenu(menu.hidden));
  menu.addEventListener("click", (ev) => { if (ev.target.closest("a")) setMenu(false); });
  addEventListener("keydown", (ev) => { if (ev.key === "Escape" && !menu.hidden) { setMenu(false); menuBtn.focus(); } });

  // Reveal on scroll
  const rv = $$(".rv");
  if (calm || !("IntersectionObserver" in window)) rv.forEach((n) => n.classList.add("in"));
  else {
    const io = new IntersectionObserver((es) => es.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } }), { rootMargin: "0px 0px -6% 0px" });
    rv.forEach((n) => io.observe(n));
  }

  // "Where you are" tabs
  const tabs = $$('[role="tab"]');
  const select = (t, focus) => {
    tabs.forEach((x) => { const on = x === t; x.setAttribute("aria-selected", String(on)); on ? x.removeAttribute("tabindex") : x.setAttribute("tabindex", "-1"); $("#" + x.getAttribute("aria-controls")).hidden = !on; });
    if (focus) t.focus();
  };
  if (tabs.length) select(tabs[0]);
  tabs.forEach((t, i) => {
    t.addEventListener("click", () => select(t));
    t.addEventListener("keydown", (ev) => {
      const d = ev.key === "ArrowRight" ? 1 : ev.key === "ArrowLeft" ? -1 : 0;
      if (d) { ev.preventDefault(); select(tabs[(i + d + tabs.length) % tabs.length], true); }
    });
  });

  // Videos play only while on screen, and never for people who ask for less motion
  // Phones can refuse autoplay (Low Power Mode, for example). When that happens, give the visitor normal video controls.
  const tryPlay = (v) => { const p = v.play(); if (p) p.catch((err) => { if (err.name === "NotAllowedError") v.controls = true; }); };
  $$("video[data-auto]").forEach((v) => {
    v.addEventListener("click", () => { if (!v.controls) v.paused ? tryPlay(v) : v.pause(); });
    if (calm) v.controls = true;
  });
  const reel = $("#reel-video"), play = $("#reel-play"), sound = $("#reel-sound");
  let reelPaused = calm;
  const vids = $$("video[data-auto]").concat(reel ? [reel] : []);
  if (reel && play) {
    if (calm) play.textContent = "Play";
    play.addEventListener("click", () => {
      reelPaused = !reelPaused;
      reelPaused ? reel.pause() : reel.play().catch(() => {});
      play.textContent = reelPaused ? "Play" : "Pause";
    });
    sound.addEventListener("click", () => {
      reel.muted = !reel.muted;
      sound.textContent = reel.muted ? "Sound on" : "Sound off";
      if (!reel.muted && reel.paused) { reelPaused = false; play.textContent = "Pause"; reel.play().catch(() => {}); }
    });
  }
  if (!calm && "IntersectionObserver" in window) {
    const vio = new IntersectionObserver((es) => es.forEach(({ target: v, isIntersecting: on }) => {
      if (on && !(v === reel && reelPaused)) tryPlay(v); else if (!on) v.pause();
    }), { threshold: 0.25 });
    vids.forEach((v) => vio.observe(v));
  }

  // Forms: saved through /api/submit. If saving fails, the visitor is told and given another way to reach us.
  const FALLBACK = 'We couldn’t send that. Your details are still here, so please email <a href="mailto:info@stvndigital.com">info@stvndigital.com</a> or call <a href="tel:+12395247382">(239) 524-7382</a>.';
  $$("form[data-form]").forEach((form) => {
    const trap = document.createElement("input");
    Object.assign(trap, { type: "text", name: "company_website", tabIndex: -1, autocomplete: "off" });
    trap.setAttribute("aria-hidden", "true"); trap.className = "trap";
    form.appendChild(trap);
    const note = document.createElement("p");
    note.className = "form-error"; note.setAttribute("role", "alert"); note.hidden = true;
    form.appendChild(note);
    form.addEventListener("submit", async (ev) => {
      ev.preventDefault();
      const btn = $('button[type="submit"]', form), data = new FormData(form);
      data.set("_table", form.dataset.form); data.set("_page", location.pathname);
      btn.disabled = true; note.hidden = true;
      let ok = false;
      try { ok = (await fetch("/api/submit", { method: "POST", body: data })).ok; } catch {}
      btn.disabled = false;
      if (ok) {
        const done = document.createElement("div");
        done.className = "form-done"; done.setAttribute("role", "status"); done.tabIndex = -1;
        done.innerHTML = "<h3>Got it, thank you.</h3><p>We’ll get back to you within a few hours.</p>";
        form.replaceWith(done); done.focus();
      } else { note.innerHTML = FALLBACK; note.hidden = false; }
    });
  });
})();
