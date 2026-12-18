import json
import re
import pdfplumber

PDF_PATH = "Alabanzas y adoracion Guitarra.pdf"
JSON_SALIDA = "alabanzas_pdf.json"

MAPA_ACORDES = {
    "DO": "C", "RE": "D", "MI": "E", "FA": "F",
    "SOL": "G", "LA": "A", "SI": "B",
}

MAPA_TONOS_TITULO = {
    "DO MAYOR": "C", "DO": "C", "DOm": "Cm", "DO MENOR": "Cm",
    "RE MAYOR": "D", "RE": "D", "REm": "Dm", "RE MENOR": "Dm",
    "MI MAYOR": "E", "MI": "E", "MIm": "Em", "MI MENOR": "Em",
    "FA MAYOR": "F", "FA": "F", "FAm": "Fm", "FA#m": "F#m", "FA#M": "F#m",
    "SOL MAYOR": "G", "SOL": "G", "SOLm": "Gm", "SOL MENOR": "Gm",
    "LA MAYOR": "A", "LA": "A", "LAm": "Am", "LA MENOR": "Am",
    "SI MAYOR": "B", "SI": "B", "SIm": "Bm", "SI MENOR": "Bm",
}

REGEX_ACORDE = re.compile(
    r"^(DO|RE|MI|FA|SOL|LA|SI)(#|b)?(m|M|maj|7|m7|maj7)?$",
    re.IGNORECASE,
)

def traducir_acorde(texto):
    limpio = (
        texto.strip(",;./()")
        .replace("Mlm", "MIm")
        .replace("Slm", "SIm")
        .replace("S17", "SI7")
        .replace("Slb", "SIb")
        .replace("M17", "MI7")
        .replace("LAZ", "LA7")
    )
    match = REGEX_ACORDE.match(limpio)
    if not match:
        return None
    nota, alteracion, sufijo = match.groups()
    base = MAPA_ACORDES[nota.upper()]
    alt = alteracion or ""
    suf = sufijo or ""
    if suf.lower() == "m":
        suf = "m"
    elif suf.lower() == "maj":
        suf = ""
    return f"{base}{alt}{suf}"

def es_linea_de_acordes(palabras):
    if not palabras:
        return False
    acordes_validos = sum(1 for p in palabras if traducir_acorde(p["text"]))
    return (acordes_validos / len(palabras)) >= 0.65

def agrupar_por_lineas(palabras, tolerancia_y=5):
    palabras_ordenadas = sorted(
        palabras, key=lambda p: (round(p["top"] / tolerancia_y), p["x0"])
    )
    lineas = []
    for p in palabras_ordenadas:
        txt = p["text"].strip()
        if not txt or "mandolina" in txt.lower():
            continue
        if not lineas or abs(p["top"] - lineas[-1][0]["top"]) > tolerancia_y:
            lineas.append([p])
        else:
            lineas[-1].append(p)
    for linea in lineas:
        linea.sort(key=lambda p: p["x0"])
    return lineas

def fusionar_acordes_y_letra(linea_acordes, linea_letra):
    resultado = []
    acordes_pendientes = [
        (p["x0"], traducir_acorde(p["text"]))
        for p in linea_acordes
        if traducir_acorde(p["text"])
    ]

    for palabra in linea_letra:
        texto = palabra["text"]
        x_inicio = palabra["x0"]
        x_fin = palabra["x1"]
        ancho = max(x_fin - x_inicio, 1)

        fragmento = texto
        offset = 0
        restantes = []
        for x_acorde, acorde in acordes_pendientes:
            if x_acorde <= x_fin:
                proporcion = max(0.0, (x_acorde - x_inicio) / ancho)
                idx = min(int(round(proporcion * len(texto))), len(texto))
                etiqueta = f"[{acorde}]"
                fragmento = (
                    fragmento[: idx + offset] + etiqueta + fragmento[idx + offset :]
                )
                offset += len(etiqueta)
            else:
                restantes.append((x_acorde, acorde))
        acordes_pendientes = restantes
        resultado.append(fragmento)

    for _, acorde in acordes_pendientes:
        resultado.append(f"[{acorde}]")

    return " ".join(resultado)

def extraer_titulo_y_tono(linea_texto):
    # Busca tono entre corchetes, ej: [SOL MAYOR] o [MIm]
    tono = "G"
    match_tono = re.search(r"\[([^\]]+)\]", linea_texto)
    if match_tono:
        raw_tono = match_tono.group(1).strip().upper()
        for k, v in MAPA_TONOS_TITULO.items():
            if k.upper() == raw_tono:
                tono = v
                break

    # Limpia el título quitando corchetes, tiempos y guiones finales
    titulo = re.split(r"\[|\(", linea_texto)[0]
    titulo = re.sub(r"[\-–—]+$", "", titulo).strip()
    # Pasa de MAYÚSCULAS a formato Título más legible
    titulo = titulo.title()
    return titulo, tono

def procesar_pdf(inicio=9, fin=117):
    canciones = []
    with pdfplumber.open(PDF_PATH) as pdf:
        for num_pag in range(inicio, fin + 1):
            pagina = pdf.pages[num_pag - 1]
            lineas = agrupar_por_lineas(pagina.extract_words())

            # Filtra líneas que son solo el número de página (ej. "9", "101")
            lineas = [
                l for l in lineas
                if not (len(l) == 1 and l[0]["text"].isdigit())
            ]
            if not lineas:
                continue

            # La primera línea es el encabezado (Título + Tono)
            encabezado = " ".join(p["text"] for p in lineas[0])
            titulo, tonalidad = extraer_titulo_y_tono(encabezado)

            salida = []
            i = 1
            while i < len(lineas):
                if (
                    es_linea_de_acordes(lineas[i])
                    and i + 1 < len(lineas)
                    and not es_linea_de_acordes(lineas[i + 1])
                ):
                    salida.append(fusionar_acordes_y_letra(lineas[i], lineas[i + 1]))
                    i += 2
                else:
                    salida.append(" ".join(p["text"] for p in lineas[i]))
                    i += 1

            canciones.append({
                "titulo": titulo,
                "categoria": "especial",
                "tonalidad": tonalidad,
                "letra_acordes": "\n".join(salida).strip(),
            })

    with open(JSON_SALIDA, "w", encoding="utf-8") as f:
        json.dump(canciones, f, ensure_ascii=False, indent=2)

    print(f"¡Listo! Se exportaron {len(canciones)} canciones a {JSON_SALIDA}")

if __name__ == "__main__":
    procesar_pdf(9, 117)