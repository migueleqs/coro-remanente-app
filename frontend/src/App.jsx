import { useState, useEffect } from 'react';
import './App.css';
import VistaCancion from './components/VistaCancion';
import VistaCarpeta from './components/VistaCarpeta';

const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';

function App() {
  // 1. Estados (memoria) para los datos y los filtros
  const [alabanzas, setAlabanzas] = useState([]);
  const [busqueda, setBusqueda] = useState('');
  const [categoria, setCategoria] = useState('');
  const [tonalidad, setTonalidad] = useState('');
  const [cargando, setCargando] = useState(true);
  const [cancionSeleccionada, setCancionSeleccionada] = useState(null);
  const [vista, setVista] = useState('inicio'); // 'inicio' | 'cancionero' | 'carpeta'

  // 2. Efecto: se ejecuta al cargar la página y cada vez que cambia un filtro
  useEffect(() => {
    const obtenerAlabanzas = async () => {
      setCargando(true);
      try {
        // Construimos la URL con los filtros dinámicos (ej: ?categoria=corito&tonalidad=G)
        const params = new URLSearchParams();
        if (busqueda) params.append('search', busqueda);
        if (categoria) params.append('categoria', categoria);
        if (tonalidad) params.append('tonalidad', tonalidad);

        const url = `${API_URL}/api/alabanzas/?${params.toString()}`
        
        // Llamamos a tu API de Django
        const respuesta = await fetch(url);
        const datos = await respuesta.json();
        setAlabanzas(datos);
      } catch (error) {
        console.error('Error al conectar con Django:', error);
      } finally {
        setCargando(false);
      }
    };

    obtenerAlabanzas();
  }, [busqueda, categoria, tonalidad]); // <-- Se vuelve a ejecutar si alguno de estos cambia
  // 1. Pantalla de Inicio (Menú Principal)
if (vista === 'inicio') {
  return (
    <div className="contenedor menu-inicio">
      <header className="header">
        <img src="/logo.png" alt="Logo Coro Remanente" className="header-logo" />
        <h1>Coro Remanente</h1>
        <p>Acordes y Alabanzas</p>
      </header>

      <div className="menu-botones">
        <button className="btn-menu" onClick={() => setVista('cancionero')}>
          <span className="btn-menu-icono">🎸</span>
          <div>
            <h2>Cancionero con Acordes</h2>
            <p>Letras, acordes y cambio de tono en vivo</p>
          </div>
        </button>

        <button className="btn-menu" onClick={() => setVista('carpeta')}>
          <span className="btn-menu-icono">📁</span>
          <div>
            <h2>Carpeta del Coro</h2>
            <p>Índice completo de coritos y meditaciones por tono</p>
          </div>
        </button>
      </div>
    </div>
  );
}

// 2. Vista Carpeta del Coro
if (vista === 'carpeta') {
  return (
    <div className="contenedor">
      <VistaCarpeta onVolver={() => setVista('inicio')} />
    </div>
  );
}
  if (cancionSeleccionada) {
  return (
    <div className="contenedor">
      <VistaCancion
        cancion={cancionSeleccionada}
        onVolver={() => setCancionSeleccionada(null)}
      />
    </div>
  );
}

  return (
    <div className="contenedor">
      <button className="btn-volver" onClick={() => setVista('inicio')}>
  ← Volver al inicio
</button>
     <header className="header">
        <img src="/logo.png" alt="Logo Coro Remanente" className="header-logo" />
        <p>Acordes y Alabanzas</p>
    </header>

      {/* Panel de Buscador y Filtros */}
      <section className="filtros">
        <input
          type="text"
          placeholder="Buscar por título o N° de himno..."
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
            <option value="">Todas las categorías</option>
            <option value="himno">Himno</option>
            <option value="corito">Corito</option>
            <option value="especial">Alabanza Especial</option>
            <option value="meditacion">Meditación</option>
          </select>

          <select
            value={tonalidad}
            onChange={(e) => setTonalidad(e.target.value)}
            className="select-filtro"
          >
            <option value="">Todos los tonos</option>
            <option value="C">C - Do</option>
            <option value="Cm">Cm - Dom</option>
            <option value="D">D - Re</option>
            <option value="Dm">Dm - Rem</option>
            <option value="E">E - Mi</option>
            <option value="Em">Em - Mim</option>
            <option value="F">F - Fa</option>
            <option value="G">G - Sol</option>
            <option value="Gm">Gm - Solm</option>
            <option value="A">A - La</option>
            <option value="Am">Am - Lam</option>
            <option value="B">B - Si</option>
            <option value="Bm">Bm - Sim</option>
          </select>
        </div>
      </section>

      {/* Lista de Alabanzas */}
      <main className="lista">
        {cargando ? (
          <p className="mensaje">Cargando alabanzas...</p>
        ) : alabanzas.length === 0 ? (
          <p className="mensaje">No se encontraron alabanzas con esos filtros.</p>
        ) : (
          alabanzas.map((cancion) => (
           <div
              key={cancion.id}
              className="tarjeta"
              onClick={() => setCancionSeleccionada(cancion)}
>
              <div className="tarjeta-info">
                <h3>
                  {cancion.numero_himno ? `#${cancion.numero_himno} - ` : ''}
                  {cancion.titulo}
                </h3>
                <span className="badge-categoria">{cancion.categoria_nombre}</span>
              </div>
              <div className="badge-tono">{cancion.tonalidad}</div>
            </div>
          ))
        )}
      </main>
    </div>
  );
}

export default App;