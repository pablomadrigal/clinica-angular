/* ===================================================================
   CLÍNICA ANGULAR — Interacciones + parallax (GSAP / ScrollTrigger)
   Animaciones MUY sutiles, deshabilitadas si el usuario prefiere
   movimiento reducido (WCAG 2.2 — 2.3.3 Animación por interacción).
   Si GSAP no carga (sin conexión, bloqueador), el sitio se ve completo:
   el contenido nunca depende de la animación.
   =================================================================== */

document.addEventListener("DOMContentLoaded", function () {
  initMobileNav();
  initMotion();
});

/* ---------- Menú móvil ---------- */
function initMobileNav() {
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.querySelector(".main-nav");
  if (!toggle || !nav) return;

  var desktop = window.matchMedia("(min-width: 80rem)");
  var backdrop = document.createElement("div");
  backdrop.className = "nav-backdrop";
  backdrop.setAttribute("aria-hidden", "true");
  document.body.appendChild(backdrop);

  function setOpen(open, returnFocus) {
    nav.classList.toggle("nav-open", open);
    backdrop.classList.toggle("is-visible", open);
    document.body.classList.toggle("nav-is-open", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    toggle.setAttribute("aria-label", open ? "Cerrar menú" : "Abrir menú");
    if (open) {
      var first = nav.querySelector("a");
      if (first) first.focus({ preventScroll: true });
    } else if (returnFocus) {
      toggle.focus();
    }
  }

  toggle.addEventListener("click", function () {
    setOpen(!nav.classList.contains("nav-open"), false);
  });
  backdrop.addEventListener("click", function () { setOpen(false, false); });
  nav.addEventListener("click", function (e) {
    if (e.target.closest("a")) setOpen(false, false);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && nav.classList.contains("nav-open")) setOpen(false, true);
  });
  // Al pasar a escritorio (o rotar la tablet) el panel móvil se cierra solo.
  var onChange = function (e) { if (e.matches) setOpen(false, false); };
  if (desktop.addEventListener) desktop.addEventListener("change", onChange);
  else if (desktop.addListener) desktop.addListener(onChange);
}

/* ---------- Animaciones ---------- */
function initMotion() {
  var prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (prefersReducedMotion || typeof gsap === "undefined" || typeof ScrollTrigger === "undefined") {
    return;
  }

  document.documentElement.classList.add("motion-ok");
  gsap.registerPlugin(ScrollTrigger);

  var heroImg = document.querySelector(".hero-media img");
  if (heroImg) {
    gsap.fromTo(
      heroImg,
      { scale: 1.08, yPercent: -4 },
      {
        scale: 1,
        yPercent: 6,
        ease: "none",
        scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: 0.6 },
      }
    );
  }

  document.querySelectorAll(".reveal-media img").forEach(function (img) {
    gsap.fromTo(
      img,
      { scale: 1.15 },
      {
        scale: 1,
        ease: "none",
        scrollTrigger: { trigger: img.closest(".reveal-media"), start: "top 85%", end: "bottom 30%", scrub: 0.8 },
      }
    );
  });

  // Rejillas con entrada escalonada: cada tarjeta aparece tras la anterior
  document.querySelectorAll("[data-stagger]").forEach(function (grid) {
    gsap.fromTo(
      grid.children,
      { opacity: 0, y: 36, scale: 0.97 },
      { opacity: 1, y: 0, scale: 1, duration: 0.75, ease: "power3.out", stagger: 0.12,
        clearProps: "transform", scrollTrigger: { trigger: grid, start: "top 85%", once: true } }
    );
  });

  document.querySelectorAll("[data-animate]").forEach(function (el) {
    gsap.fromTo(
      el,
      { opacity: 0, y: 28 },
      { opacity: 1, y: 0, duration: 0.8, ease: "power2.out", scrollTrigger: { trigger: el, start: "top 88%", once: true } }
    );
  });

  // El HTML ya trae la cifra final; solo se anima de 0 a esa cifra si la
  // animación está disponible.
  document.querySelectorAll("[data-count]").forEach(function (el) {
    var target = parseFloat(el.getAttribute("data-count"));
    if (isNaN(target)) return;
    var counter = { val: 0 };
    el.textContent = "0";
    ScrollTrigger.create({
      trigger: el,
      start: "top 90%",
      once: true,
      onEnter: function () {
        gsap.to(counter, {
          val: target,
          duration: 1.4,
          ease: "power1.out",
          onUpdate: function () { el.textContent = Math.round(counter.val); },
        });
      },
    });
  });
}
