#!/usr/bin/env python3
"""Exemplo: monta a série de nível do mar de uma estação a partir do arquivo.
Uso: python scripts/ler.py cabedelo  -> imprime CSV tempo_utc,nivel_m,coletado_utc
Mantém, para cada hora, o valor da coleta mais recente (análise/curto prazo)."""
import gzip, json, sys, pathlib
RAIZ = pathlib.Path(__file__).resolve().parent.parent
alvo = sys.argv[1] if len(sys.argv) > 1 else "cabedelo"
serie = {}
for arq in sorted((RAIZ / "data").rglob("*.json.gz")):
    d = json.loads(gzip.open(arq).read())
    if "mar" not in d: continue
    i = [e["id"] for e in d["estacoes"]].index(alvo)
    h = d["mar"][i]["hourly"]
    for t, z in zip(h["time"], h["sea_level_height_msl"]):
        if z is not None: serie[t] = (z, d["coletado_utc"])
print("tempo_utc,nivel_m,coletado_utc")
for t in sorted(serie): print(f"{t},{serie[t][0]},{serie[t][1]}")
