function showScope(){
  const scope = document.getElementById("scope");
  const control = document.getElementById("reviewControl");
  scope.hidden = !scope.hidden;
  control.setAttribute("aria-expanded",String(!scope.hidden));
  control.textContent = scope.hidden ? "Mostrar limites técnicos" : "Ocultar limites técnicos";
}
document.getElementById("reviewControl").addEventListener("click",showScope);
