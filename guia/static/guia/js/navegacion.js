"use strict";

const cabecera = document.querySelector(".rq-cabecera");
if (cabecera) {
  cabecera.classList.add("con-js");
  const boton = cabecera.querySelector(".rq-menu-boton");
  const menu = cabecera.querySelector(".rq-nav");
  boton.addEventListener("click", () => {
    const abierto = menu.classList.toggle("abierto");
    boton.setAttribute("aria-expanded", String(abierto));
  });
  cabecera.addEventListener("keydown", (evento) => {
    if (evento.key === "Escape" && menu.classList.contains("abierto")) {
      menu.classList.remove("abierto");
      boton.setAttribute("aria-expanded", "false");
      boton.focus();
    }
  });
}
