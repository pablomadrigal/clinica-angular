/* Transiciones de la página Nuestra Clínica.
   Solo corren si main.js habilitó la animación (GSAP cargado y sin
   "reducir movimiento"); si no, el contenido se muestra completo y estático. */
document.addEventListener("DOMContentLoaded", function () {
  if (!document.documentElement.classList.contains("motion-ok")) return;
  var ease = "power3.out";

  // Barra de progreso de lectura.
  var bar = document.querySelector(".nc-progress");
  if (bar) {
    gsap.to(bar, {
      scaleX: 1, ease: "none",
      scrollTrigger: { trigger: document.body, start: "top top", end: "bottom bottom", scrub: 0.3 },
    });
  }

  document.querySelectorAll(".nc-chapter").forEach(function (chapter) {
    var tl = gsap.timeline({ scrollTrigger: { trigger: chapter, start: "top 82%", once: true } });

    var eyebrow = chapter.querySelector(".nc-eyebrow");
    if (eyebrow) {
      tl.fromTo(eyebrow.querySelector(".nc-rule"), { scaleX: 0 }, { scaleX: 1, duration: 0.7, ease: ease }, 0)
        .fromTo([eyebrow.querySelector(".nc-num"), eyebrow.querySelector(".nc-label")],
          { opacity: 0, x: -10 }, { opacity: 1, x: 0, duration: 0.6, ease: ease, stagger: 0.08 }, 0.1);
    }

    // Capítulo 1: cada bloque entra en cascada.
    var stagger = chapter.querySelector(".nc-stagger");
    if (stagger) {
      var kids = Array.prototype.filter.call(stagger.children, function (el) { return !el.classList.contains("nc-eyebrow"); });
      tl.fromTo(kids, { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.7, ease: ease, stagger: 0.07 }, 0.2);
      return;
    }

    // Misión y visión: dos columnas y una línea dorada que las separa.
    var cards = chapter.querySelectorAll(".nc-card");
    if (cards.length) {
      tl.fromTo(cards, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.8, ease: ease, stagger: 0.15 }, 0.2);
      var vline = chapter.querySelector(".nc-vline");
      if (vline) tl.fromTo(vline, { scaleY: 0 }, { scaleY: 1, duration: 1, ease: "power2.inOut" }, 0.3);
      return;
    }

    var h2 = chapter.querySelector("h2");
    if (h2) tl.fromTo(h2, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.7, ease: ease }, 0.15);
    var intro = chapter.querySelector("h2 + p");
    if (intro) tl.fromTo(intro, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.6, ease: ease }, 0.3);

    // Valores y diferenciales: tarjetas en cascada, cada una al entrar en pantalla.
    chapter.querySelectorAll(".nc-list li").forEach(function (li, i) {
      gsap.fromTo(li, { opacity: 0, y: 18 }, {
        opacity: 1, y: 0, duration: 0.6, ease: ease, delay: (i % 2) * 0.08,
        scrollTrigger: { trigger: li, start: "top 90%", once: true },
      });
    });

    // Calidad: cada punto se "verifica" con un check que se dibuja.
    chapter.querySelectorAll(".nc-checks li").forEach(function (li) {
      var circle = li.querySelector("circle"), path = li.querySelector("path");
      var cl = circle.getTotalLength(), pl = path.getTotalLength();
      gsap.set(circle, { strokeDasharray: cl, strokeDashoffset: cl });
      gsap.set(path, { strokeDasharray: pl, strokeDashoffset: pl });
      gsap.timeline({ scrollTrigger: { trigger: li, start: "top 88%", once: true } })
        .fromTo(li.querySelector("span"), { opacity: 0, x: 12 }, { opacity: 1, x: 0, duration: 0.6, ease: ease }, 0)
        .to(circle, { strokeDashoffset: 0, duration: 0.6, ease: "power1.inOut" }, 0)
        .to(path, { strokeDashoffset: 0, duration: 0.35, ease: "power2.out" }, 0.45);
    });
    var tail = chapter.querySelector(".nc-checks + p");
    if (tail) gsap.fromTo(tail, { opacity: 0 }, { opacity: 1, duration: 0.8, scrollTrigger: { trigger: tail, start: "top 92%", once: true } });
  });
});
