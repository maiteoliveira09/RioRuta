

import React, { useEffect, useRef, useState } from "react";
import * as tmImage from "@teachablemachine/image";

const API = "http://127.0.0.1:8000/api/clasificaciones/";
const MODEL_URL = "/modelo-embarcaciones/";

const CLASES = {
  LANCHAS: "lancha",
  "RÁPIDOS": "rapido",
  RAPIDOS: "rapido",
  FERRY: "ferry",
  OTROS: "otro",
};

const NOMBRES = {
  lancha: "Lancha",
  rapido: "Rápido",
  ferry: "Ferry",
  otro: "Otro",
};

export default function ClasificarFoto() {
  const [modelo, setModelo] = useState(null);
  const [foto, setFoto] = useState(null);
  const [archivoNombre, setArchivoNombre] = useState("");
  const [resultado, setResultado] = useState(null);
  const [historial, setHistorial] = useState([]);
  const [cargando, setCargando] = useState(false);
  const [mensaje, setMensaje] = useState("");
  const [error, setError] = useState(false);

  const imagenRef = useRef(null);
  const fotoAnterior = useRef(null);

  useEffect(() => {
    async function iniciar() {
      try {
        const cargado = await tmImage.load(
          MODEL_URL + "model.json",
          MODEL_URL + "metadata.json"
        );
        setModelo(cargado);
        setMensaje("Modelo de embarcaciones cargado correctamente.");
        setError(false);
      } catch (e) {
        console.error(e);
        setMensaje("No se pudo cargar el modelo de embarcaciones.");
        setError(true);
      }
      cargarHistorial();
    }

    iniciar();

    return () => {
      if (fotoAnterior.current) {
        URL.revokeObjectURL(fotoAnterior.current);
      }
    };
  }, []);

  async function cargarHistorial() {
    try {
      const respuesta = await fetch(API);
      if (!respuesta.ok) throw new Error("No se pudo consultar Django.");
      const datos = await respuesta.json();
      setHistorial(Array.isArray(datos) ? datos : datos.results || []);
    } catch (e) {
      console.error(e);
      setMensaje("No se pudo cargar el historial de Django.");
      setError(true);
    }
  }

  function seleccionarFoto(evento) {
    const archivo = evento.target.files?.[0];
    if (!archivo) return;

    if (!archivo.type.startsWith("image/")) {
      setMensaje("Selecciona una imagen válida.");
      setError(true);
      return;
    }

    if (fotoAnterior.current) {
      URL.revokeObjectURL(fotoAnterior.current);
    }

    const nuevaFoto = URL.createObjectURL(archivo);
    fotoAnterior.current = nuevaFoto;

    setFoto(nuevaFoto);
    setArchivoNombre(archivo.name);
    setResultado(null);
    setMensaje("");
    setError(false);
  }

  async function clasificar() {
    if (!modelo || !imagenRef.current || !foto) {
      setMensaje("Selecciona una fotografía primero.");
      setError(true);
      return;
    }

    setCargando(true);
    setMensaje("");
    setError(false);

    try {
      const predicciones = await modelo.predict(imagenRef.current);

      predicciones.sort((a, b) => b.probability - a.probability);

      const mejor = predicciones[0];
      if (!mejor) throw new Error("No se obtuvo una predicción.");

      const etiqueta = mejor.className.trim().toUpperCase();
      const tipo = CLASES[etiqueta];

      if (!tipo) {
        throw new Error(
          `Clase no reconocida: "${mejor.className}". Revisa metadata.json.`
        );
      }

      const confianza = Number(mejor.probability);

      const nuevoResultado = {
        tipo,
        confianza,
        porcentaje: (confianza * 100).toFixed(1),
        predicciones,
      };

      setResultado(nuevoResultado);

      const respuesta = await fetch(API, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify({
          tipo,
          confianza,
          origen: "web",
        }),
      });

      if (!respuesta.ok) {
        const detalle = await respuesta.text();
        throw new Error(
          `La clasificación se realizó, pero no se guardó en Django (${respuesta.status}): ${detalle}`
        );
      }

      const registro = await respuesta.json();

      setMensaje(
        `¡Clasificación guardada correctamente! Registro N.º ${registro.id}.`
      );
      setError(false);

      await cargarHistorial();
    } catch (e) {
      console.error("Error:", e);
      setMensaje(e.message || "Error al clasificar la fotografía.");
      setError(true);
    } finally {
      setCargando(false);
    }
  }

  return (
    <section className="panel">
      <h1>Clasificador de embarcaciones</h1>

      <p>
        Selecciona una fotografía para identificar si corresponde
        a una lancha, rápido, ferry u otra categoría.
      </p>

      <div className="clasificador">
        <label htmlFor="foto">Seleccionar fotografía</label>

        <input
          id="foto"
          type="file"
          accept="image/*"
          capture="environment"
          onChange={seleccionarFoto}
        />

        {archivoNombre && (
          <p>
            Fotografía seleccionada: <strong>{archivoNombre}</strong>
          </p>
        )}

        {foto && (
          <img
            ref={imagenRef}
            src={foto}
            alt="Fotografía seleccionada"
            className="foto-preview"
          />
        )}

        <button
          type="button"
          onClick={clasificar}
          disabled={!modelo || !foto || cargando}
        >
          {cargando ? "Clasificando y guardando..." : "Clasificar embarcación"}
        </button>

        {resultado && (
          <div className="resultado">
            <h2>Resultado de clasificación</h2>
            <h3>{NOMBRES[resultado.tipo]}</h3>

            <strong>{resultado.porcentaje} % de confianza</strong>

            <h3>Confianza por categoría</h3>

            {resultado.predicciones.map((item) => {
              const clase =
                CLASES[item.className.trim().toUpperCase()];

              return (
                <div key={item.className}>
                  <p>
                    {NOMBRES[clase] || item.className}
                    {" "}
                    <strong>
                      {(item.probability * 100).toFixed(1)} %
                    </strong>
                  </p>
                  <progress
                    value={item.probability * 100}
                    max="100"
                    style={{ width: "100%" }}
                  />
                </div>
              );
            })}
          </div>
        )}

        {mensaje && (
          <p
            className="mensaje-clasificador"
            role="status"
            style={{
              color: error ? "#b42318" : "#16803c",
              marginTop: "15px",
            }}
          >
            {mensaje}
          </p>
        )}
      </div>

      <hr />

      <h2>Historial de clasificaciones</h2>

      <button type="button" onClick={cargarHistorial}>
        Actualizar historial
      </button>

      {historial.length === 0 ? (
        <p>Aún no hay clasificaciones registradas.</p>
      ) : (
        <div className="tabla-contenedor">
          <table>
            <thead>
              <tr>
                <th>Tipo</th>
                <th>Confianza</th>
                <th>Origen</th>
                <th>Fecha</th>
              </tr>
            </thead>
            <tbody>
              {historial.map((item) => (
                <tr key={item.id}>
                  <td>{NOMBRES[item.tipo] || item.tipo}</td>
                  <td>{(item.confianza * 100).toFixed(1)} %</td>
                  <td>{item.origen}</td>
                  <td>
                    {new Date(item.creado).toLocaleString("es-PE")}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
