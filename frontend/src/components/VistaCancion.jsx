import { useState } from 'react';
import { parsearLinea, transponerAcorde } from '../utils/chordpro';

function VistaCancion({ cancion, onVolver }) {
  const [semitonos, setSemitonos] = useState(0);
  const [tamanoLetra, setTamanoLetra] = useState(16); // en píxeles
  const [mostrarAcordes, setMostrarAcordes] = useState(true);

  // Dividimos toda la canción en líneas individuales
  const lineas = cancion.letra_acordes.split('\n');
  const tieneAcordes = cancion.letra_acordes.includes('[');
  const tonoActual = cancion.tonalidad
    ? transponerAcorde(cancion.tonalidad, semitonos)
    : '';

  return (
    <div className="vista-cancion">
      {/* Botón volver */}
      <button className="btn-volver" onClick={onVolver}>
        ← Volver a la lista
      </button>

      {/* Encabezado de la alabanza */}
      <div className="cancion-header">
        <h2>
          {cancion.numero_himno ? `#${cancion.numero_himno} - ` : ''}
          {cancion.titulo}
        </h2>
     
      </div>
<div className="barra-controles">
        {tieneAcordes && mostrarAcordes && (
          <div className="control-grupo">
            <button onClick={() => setSemitonos(semitonos - 1)}>-1</button>
            <span className="tono-display">Tono: <strong>{tonoActual}</strong></span>
            <button onClick={() => setSemitonos(semitonos + 1)}>+1</button>
            {semitonos !== 0 && (
              <button className="btn-reset" onClick={() => setSemitonos(0)}>Original</button>
            )}
          </div>
        )}

        <div className="control-grupo">
          <button onClick={() => setTamanoLetra(Math.max(12, tamanoLetra - 2))}>A-</button>
          <button onClick={() => setTamanoLetra(Math.min(28, tamanoLetra + 2))}>A+</button>
          {tieneAcordes && (
            <button
              className={mostrarAcordes ? 'btn-activo' : ''}
              onClick={() => setMostrarAcordes(!mostrarAcordes)}
            >
              {mostrarAcordes ? 'Ocultar acordes' : 'Ver acordes'}
            </button>
          )}
        </div>
      </div>

      {/* Letra y acordes renderizados */}
      <div className="letra-contenedor" style={{ fontSize: `${tamanoLetra}px` }}>
        {lineas.map((linea, idxLinea) => {
          // Si la línea está vacía, dejamos un espacio entre estrofas
          if (linea.trim() === '') {
            return <div key={idxLinea} className="linea-vacia"></div>;
          }

          const bloques = parsearLinea(linea, semitonos);
          return (
            <div key={idxLinea} className="linea-cancion">
              {bloques.map((bloque, idxBloque) => (
                <span key={idxBloque} className="bloque-acorde">
                    {mostrarAcordes && tieneAcordes && (
                    <span className="acorde">{bloque.acorde || '\u00A0'}</span>
                    )}
                    <span className="texto-letra">{bloque.texto || '\u00A0'}</span>
                </span>
                ))}
            </div>
          );
        })}
      </div>
    </div>
  );
}

export default VistaCancion;