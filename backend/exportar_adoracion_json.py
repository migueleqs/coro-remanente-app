import json
import re
import pdfplumber

PDF_PATH = "Alabanzas y adoracion Guitarra.pdf"
JSON_SALIDA = "adoracion_pdf.json"

MAPA_ACORDES = {
    "DO": "C", "RE": "D", "MI": "E", "FA": "F",
    "SOL": "G", "LA": "A", "SI": "B",
}

REGEX_ACORDE = re.compile(
    r"^(DO|RE|MI|FA|SOL|LA|SI)(#|b)?(m|M|maj|7|m7|maj7)?$",
    re.IGNORECASE,
)

IGNORA_TITULO = {"CORO", "CORO:", "ADORACION", "INTRO", "INTRO:", "FINAL", "FINAL:"}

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
    # Soporta acordes pegados con "/" como FA/SOL o DO/LAm
    tokens = []
    for p in palabras:
        tokens.extend(t for t in p["text"].split("/") if t)
    if not tokens:
        return False
    acordes_validos = sum(1 for t in tokens if traducir_acorde(t))
    return (acordes_validos / len(tokens)) >= 0.65

def es_titulo_cancion(texto):
    limpio = texto.strip().replace("//", "").strip()
    if not limpio or limpio.upper() in IGNORA_TITULO:
        return False
    if len(limpio) < 4 or limpio.isdigit():
        return False
    # Debe tener letras y estar prácticamente todo en MAYÚSCULAS
    letras = [c for c in limpio if c.isalpha()]
    if not letras:
        return False
    mayusculas = sum(1 for c in letras if c.isupper())
    return (mayusculas / len(letras)) >= 0.85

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
    acordes_pendientes = []
    for p in linea_acordes:
        # Si viene "FA/SOL", toma cada acorde
        for parte in p["text"].split("/"):
            ac = traducir_acorde(parte)
            if ac:
                acordes_pendientes.append((p["x0"], ac))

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

def detectar_primer_tono(letra_acordes):
    match = re.search(r"\[([A-G][#b]?m?)", letra_acordes)
    return match.group(1) if match else "C"

def extraer_paginas_adoracion(inicio=118, fin=152):
    canciones = []
    actual = None

    with pdfplumber.open(PDF_PATH) as pdf:
        for num_pag in range(inicio, fin + 1):
            pagina = pdf.pages[num_pag - 1]
            # Si la página tiene 2 columnas, procesa primero la izquierda y luego la derecha
            mitad = pagina.width / 2
            palabras = pagina.extract_words()
            izq = [p for p in palabras if p["x0"] < mitad - 10]
            der = [p for p in palabras if p["x0"] >= mitad - 10]

            # Verifica si realmente hay texto en la columna derecha (2 columnas)
            bloques = [izq, der] if len(der) > 15 else [palabras]

            for bloque in bloques:
                lineas = agrupar_por_lineas(bloque)
                lineas = [
                    l for l in lineas
                    if not (len(l) == 1 and l[0]["text"].isdigit())
                ]

                i = 0
                while i < len(lineas):
                    texto_linea = " ".join(p["text"] for p in lineas[i])

                    if not es_linea_de_acordes(lineas[i]) and es_titulo_cancion(texto_linea):
                        # Guarda la canción anterior antes de empezar una nueva
                        if actual and actual["lineas"]:
                            letra = "\n".join(actual["lineas"]).strip()
                            canciones.append({
                                "titulo": actual["titulo"],
                                "categoria": "meditacion",
                                "tonalidad": detectar_primer_tono(letra),
                                "letra_acordes": letra,
                            })
                        titulo_limpio = texto_linea.replace("//", "").strip().title()
                        actual = {"titulo": titulo_limpio, "lineas": []}
                        i += 1
                        continue

                    if actual is None:
                        i += 1
                        continue

                    if (
                        es_linea_de_acordes(lineas[i])
                        and i + 1 < len(lineas)
                        and not es_linea_de_acordes(lineas[i + 1])
                    ):
                        actual["lineas"].append(
                            fusionar_acordes_y_letra(lineas[i], lineas[i + 1])
                        )
                        i += 2
                    else:
                        actual["lineas"].append(texto_linea)
                        i += 1

    # Guarda la última canción del PDF
    if actual and actual["lineas"]:
        letra = "\n".join(actual["lineas"]).strip()
        canciones.append({
            "titulo": actual["titulo"],
            "categoria": "meditacion",
            "tonalidad": detectar_primer_tono(letra),
            "letra_acordes": letra,
        })

    with open(JSON_SALIDA, "w", encoding="utf-8") as f:
        json.dump(canciones, f, ensure_ascii=False, indent=2)

    print(f"¡Listo! Se exportaron {len(canciones)} canciones de adoración a {JSON_SALIDA}")

if __name__ == "__main__":
    extraer_paginas_adoracion(118, 152)