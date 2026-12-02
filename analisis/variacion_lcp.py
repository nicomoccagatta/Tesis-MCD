"""Δ LCP de punta a punta de 2025, para los histogramas de la entrega 6.

Δ = mediana del p75 de los últimos meses con dato menos la de los primeros. Hasta 3 meses de cada
lado, sin compartir meses. Hacen falta al menos 2 de cada lado.

Con cambio = el sitio tiene al menos un cambio en Wappalyzer + aurora. Sin cambio = el resto de la
cohorte fija. Esta salida guarda el Δ de los sitios sin cambio. El de los sitios con cambio se
calcula en la bitácora desde su serie mensual, con esta misma regla.

Uso: analisis/.venv/bin/python analisis/variacion_lcp.py
"""

import json

import duckdb

from fuentes import CRUX_2025, PANELES, SALIDAS

SALIDA = SALIDAS / "variacion_lcp.json"
DISPOSITIVO = {"mobile": "phone", "desktop": "desktop"}


def mediana(valores):
    ordenados = sorted(valores)
    medio = len(ordenados) // 2
    return ordenados[medio] if len(ordenados) % 2 else (ordenados[medio - 1] + ordenados[medio]) / 2


def delta(valores):
    """Δ en milisegundos, o None si no hay 2 meses con dato de cada lado."""
    observados = [v for v in valores if v is not None]
    lado = min(3, len(observados) // 2)
    if lado < 2:
        return None
    return mediana(observados[-lado:]) - mediana(observados[:lado])


def redondo(valor):
    return int(valor) if valor == int(valor) else valor


con = duckdb.connect()
salida = {}
for cliente, panel in PANELES.items():
    origenes = [fila[0] for fila in con.execute(f"SELECT DISTINCT origin FROM '{panel}'").fetchall()]
    por_origen = {}
    for origin, mes, lcp in con.execute(f"""
        SELECT origin, month(date), p75_lcp FROM '{CRUX_2025}' WHERE device = '{DISPOSITIVO[cliente]}'
    """).fetchall():
        por_origen.setdefault(origin, [None] * 12)[mes - 1] = lcp
    cambios = json.loads((SALIDAS / f"cambios_frontend_{cliente}_aurora.json").read_text())
    con_cambio = {sitio["origin"] for sitio in cambios["sitios"] if sitio["cambios"]}
    sin_cambio, sin_delta = [], 0
    for origin in origenes:
        if origin in con_cambio:
            continue
        valor = delta(por_origen.get(origin, [None] * 12))
        if valor is None:
            sin_delta += 1
        else:
            sin_cambio.append(redondo(valor))
    salida[cliente] = {"cohorte": len(origenes), "sin_cambio": sin_cambio, "sin_cambio_sin_delta": sin_delta}

SALIDA.write_text(json.dumps(salida, ensure_ascii=False, separators=(",", ":")))
for cliente, datos in salida.items():
    print(cliente, datos["cohorte"], "sin cambio", len(datos["sin_cambio"]), "sin delta", datos["sin_cambio_sin_delta"])
