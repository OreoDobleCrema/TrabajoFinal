"use strict";

const portada = document.getElementById("portada");
const numero = document.getElementById("numero-diapositiva");
if (portada && numero) {
  portada.addEventListener("slid.bs.carousel", (evento) => {
    numero.textContent = String(evento.to + 1);
  });
}

const ventana = document.getElementById("plan-modal");
if (ventana) {
  const abrir = document.getElementById("abrir-plan");
  const aviso = document.getElementById("aviso-plan");
  const modal = bootstrap.Modal.getOrCreateInstance(ventana);
  abrir.addEventListener("click", () => {
    aviso.replaceChildren();
    modal.show();
  });
  ventana.addEventListener("hidden.bs.modal", () => abrir.focus());

  document.getElementById("copiar-plan").addEventListener("click", async () => {
    const destino = document.getElementById("plan-destino").textContent;
    const pasos = Array.from(document.querySelectorAll("#plan-pasos li"), (paso, i) => (i + 1) + ". " + paso.textContent);
    const alerta = document.createElement("div");
    try {
      await navigator.clipboard.writeText([destino, ...pasos].join("\n"));
      alerta.className = "alert alert-success";
      alerta.textContent = "Plan copiado. Ya puedes pegarlo en tus notas.";
    } catch {
      alerta.className = "alert alert-warning";
      alerta.textContent = "El navegador no dio acceso al portapapeles. Puedes seleccionar y copiar el plan de esta ventana.";
    }
    aviso.replaceChildren(alerta);
  });
}

const contacto = document.querySelector("[data-contacto]");
if (contacto) {
  const enviar = contacto.querySelector("[type='submit']");
  contacto.addEventListener("submit", () => {
    enviar.disabled = true;
    enviar.textContent = "Enviando…";
  });
  window.addEventListener("pageshow", () => {
    enviar.disabled = false;
    enviar.textContent = "Enviar mensaje";
  });
}
