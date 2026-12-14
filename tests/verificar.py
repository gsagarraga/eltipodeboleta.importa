"""Comparar el CSV con los indicadores de las dos versiones. Python 3."""
import csv
from decimal import Decimal
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
provinces = {'Córdoba':'cordoba', 'Santa Fe':'santafe', 'Neuquén':'neuquen', 'Entre Ríos':'entrerios'}
metrics = dict(zip('vbe vbl vne vnl vcp vcb part'.split(), [
    'blank_vote_executive_pct', 'blank_vote_legislative_pct',
    'null_vote_executive_pct', 'null_vote_legislative_pct',
    'crossover_vote_between_parties_idx', 'crossover_vote_with_blank_idx', 'turnout_pct'
]))
with (root/'tfg-boletas-datos.csv').open(encoding='utf-8-sig', newline='') as f:
    rows = list(csv.DictReader(f))
for name in ('index.html', 'index-en.html'):
    page = (root/name).read_text(encoding='utf-8')
    years = json.loads(re.search(r'const YEARS = (\[.*?\])', page)[1])
    keys = {(r['province_es'], int(r['year'])) for r in rows}
    if len(rows) != 24 or len(keys) != 24 or keys != {(p,y) for p in provinces for y in years}:
        raise ValueError('Revisar provincias, años o registros duplicados')
    data = page.split('const DATA =', 1)[1]
    for metric, field in metrics.items():
        block = re.search(r'\b'+metric+r':\s*\{.*?values:\s*\{([^}]+)', data, re.S)[1]
        for r in rows:
            prov = provinces[r['province_es']]
            series = re.search(r'\b'+prov+r':\s*\[([^\]]+)\]', block)[1].split(',')
            if len(series) != len(years) or Decimal(series[years.index(int(r['year']))]) != Decimal(r[field]):
                raise ValueError((name, prov, r['year'], field))
    print(name, len(rows)*len(metrics), 'valores coincidentes')
