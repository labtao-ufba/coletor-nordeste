#!/usr/bin/env python3
"""Coletor Nordeste (LAB.TAO / ICTI-UFBA).

A cada execução baixa da Open-Meteo as previsões de maré (nível do mar),
correntes, ondas, temperatura da superfície do mar, vento e pressão para as
estações de scripts/estacoes.json e grava a resposta bruta, sem alterações,
em data/AAAA/MM/AAAA-MM-DDTHHMMZ.json.gz (tempo em UTC).

O objetivo é formar uma série para validar esses produtos contra tábuas de maré
e marégrafos oficiais (erro de amplitude e fase, erro por horizonte de previsão).
"""
import json, gzip, time, sys, pathlib, urllib.request, urllib.parse, datetime as dt

RAIZ = pathlib.Path(__file__).resolve().parent.parent
EST = json.loads((RAIZ / "scripts" / "estacoes.json").read_text(encoding="utf-8"))
COMUM = {"timezone": "GMT", "past_days": 2, "forecast_days": 10}   # 10 dias desde 21/12/2026 (antes, 3)
MAR = ("sea_level_height_msl,ocean_current_velocity,ocean_current_direction,"
       "wave_height,wave_direction,wave_period,sea_surface_temperature")
ATM = "wind_speed_10m,wind_direction_10m,pressure_msl"
# Rodada dos modelos marinhos (metadados da Open-Meteo): permite calcular o horizonte de cada previsão.
RODADAS = {"correntes_nivel": "meteofrance_currents", "ondas": "meteofrance_wave",
           "tsm": "meteofrance_sea_surface_temperature"}
META = "https://marine-api.open-meteo.com/data/{}/static/meta.json"

def get(url, params, tentativas=3):
    q = urllib.parse.urlencode(params, safe=",")
    for k in range(tentativas):
        try:
            with urllib.request.urlopen(f"{url}?{q}", timeout=90) as r:
                d = json.load(r)
            return d if isinstance(d, list) else [d]
        except Exception as e:
            erro = e; time.sleep(10 * (k + 1))
    raise erro

def rodadas():
    """Metadados da última rodada de cada modelo. Uma falha aqui não impede a coleta."""
    r = {}
    for nome, modelo in RODADAS.items():
        try:
            with urllib.request.urlopen(META.format(modelo), timeout=30) as f:
                r[nome] = {"modelo": modelo, **json.load(f)}
        except Exception as e:
            r[nome] = {"modelo": modelo, "erro": str(e)}
    return r

def main():
    agora = dt.datetime.now(dt.timezone.utc)
    lat = ",".join(str(e["lat"]) for e in EST); lon = ",".join(str(e["lon"]) for e in EST)
    out = {"coletado_utc": agora.strftime("%Y-%m-%dT%H:%MZ"), "fonte": "Open-Meteo (CC BY 4.0)",
           "parametros": COMUM, "estacoes": EST}
    out["rodadas"] = rodadas()
    falhas = []
    try:
        out["mar"] = get("https://marine-api.open-meteo.com/v1/marine",
                         {**COMUM, "latitude": lat, "longitude": lon, "hourly": MAR, "cell_selection": "sea"})
    except Exception as e:
        falhas.append(f"mar: {e}")
    try:
        out["atm"] = get("https://api.open-meteo.com/v1/forecast",
                         {**COMUM, "latitude": lat, "longitude": lon, "hourly": ATM, "wind_speed_unit": "ms"})
    except Exception as e:
        falhas.append(f"atm: {e}")
    out["falhas"] = falhas
    if "mar" not in out and "atm" not in out:
        print("nada coletado:", falhas); sys.exit(1)
    pasta = RAIZ / "data" / agora.strftime("%Y/%m"); pasta.mkdir(parents=True, exist_ok=True)
    arq = pasta / (agora.strftime("%Y-%m-%dT%H%MZ") + ".json.gz")
    with gzip.GzipFile(arq, "wb", compresslevel=9, mtime=0) as f:
        f.write(json.dumps(out, separators=(",", ":"), ensure_ascii=False).encode())
    print("ok", arq.relative_to(RAIZ), arq.stat().st_size, "bytes", "falhas:", falhas or "nenhuma")

if __name__ == "__main__":
    main()
