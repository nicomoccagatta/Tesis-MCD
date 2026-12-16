"""Δ LCP mes a mes de 2025, para los histogramas de la entrega 7.

Para cada sitio y cada par de meses consecutivos con p75 de LCP en ambos:
Δ = LCP(mes t) − LCP(mes t−1). Hasta 11 Δ por sitio (ene→feb … nov→dic).

Con cambio = el sitio tiene al menos un cambio en Wappalyzer + aurora en 2025; todos sus
Δ mes a mes van a ese grupo. Sin cambio = el resto de la cohorte fija.

Uso: analisis/.venv/bin/python analisis/delta_lcp_mensual.py
"""

import json

import duckdb

from fuentes import CRUX_2025, PANELES, SALIDAS

SALIDA = SALIDAS / "delta_lcp_mensual.json"
DISPOSITIVO = {"mobile": "phone", "desktop": "desktop"}


def redondo(valor):
    return int(valor) if valor == int(valor) else valor


def deltas_mes_a_mes(serie):
    """Lista de Δ en ms entre meses consecutivos con dato en ambos lados."""
    salida = []
    for t in range(1, 12):
        if serie[t] is not None and serie[t - 1] is not None:
            salida.append(redondo(serie[t] - serie[t - 1]))
    return salida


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

    todos, deltas_con, deltas_sin = [], [], []
    sitios_con, sitios_sin, sitios_sin_par = 0, 0, 0
    for origin in origenes:
        deltas = deltas_mes_a_mes(por_origen.get(origin, [None] * 12))
        if not deltas:
            sitios_sin_par += 1
            continue
        todos.extend(deltas)
        if origin in con_cambio:
            deltas_con.extend(deltas)
            sitios_con += 1
        else:
            deltas_sin.extend(deltas)
            sitios_sin += 1

    salida[cliente] = {
        "cohorte": len(origenes),
        "sitios_con_cambio": sitios_con,
        "sitios_sin_cambio": sitios_sin,
        "sitios_sin_par": sitios_sin_par,
        "todos": todos,
        "con_cambio": deltas_con,
        "sin_cambio": deltas_sin,
    }

SALIDA.write_text(json.dumps(salida, ensure_ascii=False, separators=(",", ":")))
for cliente, datos in salida.items():
    print(
        cliente,
        "cohorte", datos["cohorte"],
        "Δ", len(datos["todos"]),
        "con", len(datos["con_cambio"]),
        "sin", len(datos["sin_cambio"]),
        "sitios_con", datos["sitios_con_cambio"],
        "sitios_sin", datos["sitios_sin_cambio"],
        "sin_par", datos["sitios_sin_par"],
    )
