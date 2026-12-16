import { useState, useEffect } from 'react';
import { useParams, useLocation, useNavigate } from 'react-router-dom';
import VistaCancion from './VistaCancion';

const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';

function DetalleCancion({ tipo }) {
  const { id } = useParams();
  const location = useLocation();
  const navigate = useNavigate();

  // Si venimos de la lista, ya traemos los datos listos (carga instantánea)
  const [cancion, setCancion] = useState(location.state?.cancion || null);
  const [cargando, setCargando] = useState(!location.state?.cancion);

  useEffect(() => {
    if (cancion) return;

    const endpoint = tipo === 'carpeta' ? 'carpeta' : 'alabanzas';
    fetch(`${API_URL}/api/${endpoint}/${id}/`)
      .then((res) => res.json())
      .then((data) => {
        if (tipo === 'carpeta') {
          setCancion({
            titulo: data.titulo,
            categoria_nombre: data.categoria_nombre,
            tonalidad: data.tono_hombre ? data.tono_hombre.split(' - ')[0] : '',
            letra_acordes: data.letra_acordes || '',
          });
        } else {
          setCancion(data);
        }
      })
      .catch((err) => console.error('Error cargando canción:', err))
      .finally(() => setCargando(false));
  }, [id, tipo, cancion]);

  const volver = () => {
    // Si hay historial vuelve atrás; si abrió el link directo va a la lista
    if (window.history.length > 1) {
      navigate(-1);
    } else {
      navigate(tipo === 'carpeta' ? '/carpeta' : '/cancionero');
    }
  };

  if (cargando) return <div className="contenedor"><p className="mensaje">Cargando...</p></div>;
  if (!cancion) return <div className="contenedor"><p className="mensaje">Canción no encontrada.</p></div>;

  return (
    <div className="contenedor">
      <VistaCancion cancion={cancion} onVolver={volver} />
    </div>
  );
}

export default DetalleCancion;