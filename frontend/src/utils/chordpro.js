// Las 12 notas musicales en orden cromático
const NOTAS = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'];
const EQUIVALENTES = { 'Db': 'C#', 'Eb': 'D#', 'Gb': 'F#', 'Ab': 'G#', 'Bb': 'A#' };

/**
 * Sube o baja un acorde según la cantidad de semitonos (+1, -1, etc.)
 * Ejemplo: transponerAcorde("Am7", 2) -> "Bm7"
 */
export function transponerAcorde(acorde, semitonos) {
  if (!acorde || semitonos === 0) return acorde;

  // Separa la nota raíz (ej: "F#" o "C") del resto (ej: "m", "7")
  const match = acorde.match(/^([A-G][#b]?)(.*)$/);
  if (!match) return acorde;

  let notaBase = match[1];
  const sufijo = match[2];

  if (EQUIVALENTES[notaBase]) notaBase = EQUIVALENTES[notaBase];

  const indiceActual = NOTAS.indexOf(notaBase);
  if (indiceActual === -1) return acorde;

  // Fórmula circular para que al subir desde B vuelva a C (y al bajar desde C vuelva a B)
  const nuevoIndice = (indiceActual + (semitonos % 12) + 12) % 12;
  return NOTAS[nuevoIndice] + sufijo;
}

/**
 * Convierte una línea ChordPro en pares de { acorde, texto }
 * Ejemplo: "Cuan [G]grande" -> [{ acorde: "", texto: "Cuan " }, { acorde: "G", texto: "grande" }]
 */
export function parsearLinea(linea, semitonos = 0) {
  const partes = linea.split(/(\[[^\]]+\])/g);
  const bloques = [];

  for (let i = 0; i < partes.length; i++) {
    const parte = partes[i];
    if (parte.startsWith('[') && parte.endsWith(']')) {
      const acordeOriginal = parte.slice(1, -1);
      const acordeNuevo = transponerAcorde(acordeOriginal, semitonos);
      const textoSiguiente =
        partes[i + 1] && !partes[i + 1].startsWith('[') ? partes[i + 1] : '';

      bloques.push({ acorde: acordeNuevo, texto: textoSiguiente });
      if (textoSiguiente) i++; // Ya usamos el texto siguiente, así que lo saltamos
    } else if (parte !== '') {
      bloques.push({ acorde: '', texto: parte });
    }
  }
  return bloques;
}