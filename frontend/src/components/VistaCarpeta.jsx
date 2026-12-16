import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';

const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';

function VistaCarpeta() {
  const [items, setItems] = useState([]);
  const [busqueda, setBusqueda] = useState('');
  const [categoria, setCategoria] = useState('');
  const [tono, setTono] = useState('');
  const [cargando, setCargando] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    const obtenerCarpeta = async () => {
      setCargando(true);
      try {
        const params = new URLSearchParams();
        if (busqueda) params.append('search', busqueda);
        if (categoria) params.append('categoria', categoria);
        if (tono) params.append('tono_hombre', tono);

        const url = `${API_URL}/api/carpeta/?${params.toString()}`;
        const respuesta = await fetch(url);
        const datos = await respuesta.json();
        setItems(datos);
      } catch (error) {
        console.error('Error al cargar la carpeta:', error);
      } finally {
        setCargando(false);
      }
    };

    obtenerCarpeta();
  }, [busqueda, categoria, tono]);

  // Agrupa los resultados por "Categoría • Tono" igual que en el Word
  const grupos = items.reduce((acc, item) => {
    let encabezado = item.categoria_nombre;
    if (item.tono_hombre) encabezado += ` — H: ${item.tono_hombre}`;
    if (item.tono_mujer) encabezado += ` / M: ${item.tono_mujer}`;

    if (!acc[encabezado]) acc[encabezado] = [];
    acc[encabezado].push(item);
    return acc;
  }, {});

  return (
    <div className="vista-carpeta">
      <button className="btn-volver" onClick={() => navigate('/')}>
        ← Volver al inicio
      </button>

      <header className="header">
        <h1>📁 Carpeta del Coro</h1>
        <p>Índice de coritos y meditaciones ({items.length})</p>
      </header>

      {/* Buscador y Filtros */}
      <section className="filtros">
        <input
          type="text"
          placeholder="Buscar corito o meditación..."
          value={busqueda}
          onChange={(e) => setBusqueda(e.target.value)}
          className="input-busqueda"
        />

        <div className="selects-fila">
          <select
            value={categoria}
            onChange={(e) => setCategoria(e.target.value)}
            className="select-filtro"
          >
            <option value="">Categorías</option>
            <option value="corito">Corito</option>
            <option value="meditacion">Meditación</option>
            <option value="especial">Alabanza Especial</option>
          </select>

          <select
            value={tono}
            onChange={(e) => setTono(e.target.value)}
            className="select-filtro"
          >
            <option value="">Tonos</option>
            <option value="G - Sol">G - Sol</option>
            <option value="D - Re">D - Re</option>
            <option value="C - Do">C - Do</option>
            <option value="A - La">A - La</option>
            <option value="Em - Mim">Em - Mim</option>
            <option value="Am - Lam">Am - Lam</option>
          </select>
        </div>
      </section>

      {/* Lista Compacta Agrupada */}
      <main className="carpeta-grupos">
        {cargando ? (
          <p className="mensaje">Cargando carpeta...</p>
        ) : items.length === 0 ? (
          <p className="mensaje">No se encontraron canciones con esos filtros.</p>
        ) : (
          Object.entries(grupos).map(([encabezado, canciones]) => (
            <div key={encabezado} className="carpeta-grupo">
              <div className="carpeta-grupo-header">
                <span>{encabezado}</span>
                <span className="carpeta-contador">{canciones.length}</span>
              </div>

              <ul className="carpeta-lista-compacta">
                {canciones.map((item) => {
                  const tieneLetra = Boolean(item.letra_acordes && item.letra_acordes.trim());
                  return (
                    <li
                      key={item.id}
                      className={`carpeta-fila ${tieneLetra ? 'clicable' : ''}`}
                      onClick={() => {
                        if (!tieneLetra) return;
                        navigate(`/carpeta/${item.id}`, {
                          state: {
                            cancion: {
                              titulo: item.titulo,
                              categoria_nombre: item.categoria_nombre,
                              tonalidad: item.tono_hombre ? item.tono_hombre.split(' - ')[0] : '',
                              letra_acordes: item.letra_acordes,
                            },
                          },
                        });
                      }}
                    >
                      <span>{item.titulo}</span>
                      <div className="carpeta-fila-derecha">
                        {item.es_nuevo && <span className="badge-nuevo">NUEVO</span>}
                        {tieneLetra && <span className="icono-abrir">›</span>}
                      </div>
                    </li>
                  );
                })}
              </ul>
            </div>
          ))
        )}
      </main>
    </div>
  );
}

export default VistaCarpeta;