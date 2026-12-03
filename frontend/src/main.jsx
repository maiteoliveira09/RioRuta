
import React from "react";
import { createRoot } from "react-dom/client";
import EstimarTiempo from "./pages/EstimarTiempo.jsx";
import ClasificarFoto from "./pages/ClasificarFoto.jsx";
import "./styles.css";

const ruta = location.pathname;

function App() {
  return (
    <>
      <header>
        <nav aria-label="Menú principal">
          <a className="marca" href="/">RíoRutas</a>
          <a href="/estimar">Estimar tiempo</a>
          <a href="/clasificar">Clasificar embarcación</a>
        </nav>
      </header>
      <main>
        {["/", "/estimar", "/estimar/"].includes(ruta) && <EstimarTiempo />}
        {["/clasificar", "/clasificar/"].includes(ruta) && <ClasificarFoto />}
        {!["/", "/estimar", "/estimar/", "/clasificar", "/clasificar/"].includes(ruta) &&
          <p>Página no disponible.</p>}
      </main>
    </>
  );
}

createRoot(document.getElementById("root")).render(<App />);
