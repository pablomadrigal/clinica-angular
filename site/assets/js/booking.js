(function () {
  var form = document.getElementById("booking-form");
  if (!form) return;

  var panels = form.querySelectorAll(".booking-panel");
  var pills = form.querySelectorAll(".step-pill");

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function markStep(step) {
    pills.forEach(function (pill) {
      var current = pill.getAttribute("data-step") === String(step);
      pill.classList.toggle("active", current);
      if (current) pill.setAttribute("aria-current", "step");
      else pill.removeAttribute("aria-current");
    });
  }

  function showPanel(step) {
    panels.forEach(function (p) { p.hidden = p.getAttribute("data-panel") !== String(step); });
    markStep(step);
    // Lleva a la vista el inicio del formulario (pasos + panel), no solo el panel,
    // para que en teléfono se vea en qué paso va la persona.
    var anchor = form.querySelector("#booking-steps") || form;
    if (step === "confirmacion") anchor = form.querySelector('[data-panel="confirmacion"]') || anchor;
    anchor.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "start" });
    // Foco al panel (no a un campo) para lectores de pantalla, sin abrir el teclado en el teléfono.
    var panel = form.querySelector('[data-panel="' + step + '"]');
    if (panel) {
      panel.setAttribute("tabindex", "-1");
      panel.focus({ preventScroll: true });
    }
  }

  markStep(1);

  form.querySelectorAll("[data-next]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var panel = btn.closest(".booking-panel");
      if (!validatePanel(panel)) return;
      showPanel(btn.getAttribute("data-next"));
    });
  });
  form.querySelectorAll("[data-prev]").forEach(function (btn) {
    btn.addEventListener("click", function () { showPanel(btn.getAttribute("data-prev")); });
  });

  function validatePanel(panel) {
    var ok = true;
    panel.querySelectorAll("[required]").forEach(function (field) {
      var wrapper = field.closest(".form-field");
      var valid = field.checkValidity();
      if (wrapper) wrapper.classList.toggle("has-error", !valid);
      if (!valid) ok = false;
    });
    return ok;
  }

  var origenField = document.getElementById("origen");
  if (origenField) {
    var params = new URLSearchParams(window.location.search);
    origenField.value = params.get("servicio") || document.referrer || "directo";
    var servicioSelect = document.getElementById("servicio");
    if (servicioSelect && params.get("servicio")) servicioSelect.value = params.get("servicio");
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var lastPanel = form.querySelector('[data-panel="5"]');
    if (!validatePanel(lastPanel)) return;

    var data = Object.fromEntries(new FormData(form).entries());
    data.paginaOrigen = window.location.href;
    data.fechaSolicitud = new Date().toISOString();
    console.log("Cita a enviar al backend:", data);

    var resumen = document.getElementById("resumen-cita");
    if (resumen) {
      resumen.textContent = data.nombre + " · " + (data.servicio || "servicio a confirmar") + " · " + (data.fecha || "fecha a confirmar") + " " + (data.hora || "");
    }
    showPanel("confirmacion");
  });
})();
