import re
import pdfplumber

# Traductor de acordes en español a cifrado americano
MAPA_ACORDES = {
    "DO": "C", "RE": "D", "MI": "E", "FA": "F",
    "SOL": "G", "LA": "A", "SI": "B"
}

REGEX_ACORDE = re.compile(
    r"^(DO|RE|MI|FA|SOL|LA|SI)(#|b)?(m|M|maj|7|m7|maj7)?$",
    re.IGNORECASE
)

def traducir_acorde(texto):
    # Limpia errores comunes de OCR en tu PDF (Mlm -> MIm, Slm -> SIm)
    limpio = texto.replace("Mlm", "MIm").replace("Slm", "SIm").replace("S17", "SI7")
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
    # Si al menos el 70% de las palabras del renglón son acordes, es línea de acordes
    return (acordes_validos / len(palabras)) >= 0.7

def agrupar_por_lineas(palabras, tolerancia_y=5):
    palabras_ordenadas = sorted(palabras, key=lambda p: (round(p["top"] / tolerancia_y), p["x0"]))
    lineas = []
    for p in palabras_ordenadas:
        if "mandolina" in p["text"].lower():
            continue
        if not lineas or abs(p["top"] - lineas[-1][0]["top"]) > tolerancia_y:
            lineas.append([p])
        else:
            lineas[-1].append(p)
    # Ordena cada línea de izquierda a derecha
    for linea in lineas:
        linea.sort(key=lambda p: p["x0"])
    return lineas

def fusionar_acordes_y_letra(linea_acordes, linea_letra):
    # Reconstruye la letra guardando el rango X de cada carácter aproximado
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

        # Inserta acordes que caen antes o dentro de esta palabra
        fragmento = texto
        offset = 0
        restantes = []
        for x_acorde, acorde in acordes_pendientes:
            if x_acorde <= x_fin:
                # Calcula en qué letra exacta cae el acorde según su X
                proporcion = max(0.0, (x_acorde - x_inicio) / ancho)
                idx = min(int(round(proporcion * len(texto))), len(texto))
                etiqueta = f"[{acorde}]"
                fragmento = fragmento[: idx + offset] + etiqueta + fragmento[idx + offset :]
                offset += len(etiqueta)
            else:
                restantes.append((x_acorde, acorde))
        acordes_pendientes = restantes
        resultado.append(fragmento)

    # Si sobró algún acorde al final de la línea, lo agrega al cierre
    for _, acorde in acordes_pendientes:
        resultado.append(f"[{acorde}]")

    return " ".join(resultado)

def convertir_pagina(pdf, num_pagina):
    pagina = pdf.pages[num_pagina - 1]  # pdfplumber cuenta desde 0
    lineas = agrupar_por_lineas(pagina.extract_words())
    salida = []
    i = 0
    while i < len(lineas):
        if es_linea_de_acordes(lineas[i]) and i + 1 < len(lineas) and not es_linea_de_acordes(lineas[i + 1]):
            salida.append(fusionar_acordes_y_letra(lineas[i], lineas[i + 1]))
            i += 2
        else:
            salida.append(" ".join(p["text"] for p in lineas[i]))
            i += 1
    return "\n".join(salida)

# Prueba con la página 9 (Prometiste Regresar) y la 19 (A Dios Sea la Gloria)
with pdfplumber.open("Alabanzas y adoracion Guitarra.pdf") as pdf:
    for pag in [9, 19]:
        print(f"\n================ PÁGINA {pag} ================\n")
        print(convertir_pagina(pdf, pag))