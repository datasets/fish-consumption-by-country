#!/usr/bin/env python3
"""Build data/fish-per-person.csv from FAOSTAT's food balance sheets (FAO, CC BY 4.0).

Two series, never joined: the current one (2010 on, revised by FAO about once a year) and the old
one (1961-2013, final, made with an older method). A default run downloads the current series and
keeps the old rows already in the file; `--full` downloads both. Standard library plus curl only.
Pass `--zip-dir DIR` to read fbs.zip and fbsh.zip from a folder instead of downloading.
"""
import csv, io, subprocess, sys, tempfile, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'data/fish-per-person.csv'
UA = 'DataHub (datahub.io)'
BASE = 'https://bulks-faostat.fao.org/production/'
SOURCES = {'2010 onwards': ('fbs.zip', 'FoodBalanceSheets_E_All_Data_(Normalized)'),
           '1961 to 2013': ('fbsh.zip', 'FoodBalanceSheetsHistoric_E_All_Data_(Normalized)')}
ITEMS = {
    '2960': 'all_fish_kg',
    '2761': 'freshwater_fish_kg',
    '2762': 'bottom_living_sea_fish_kg',
    '2763': 'open_water_sea_fish_kg',
    '2764': 'other_sea_fish_kg',
    '2765': 'crustaceans_kg',
    '2766': 'squid_and_octopus_kg',
    '2767': 'other_shellfish_kg',
    '2769': 'other_aquatic_animals_kg'}
FIELDS = ['year', 'area', 'area_code', 'area_type', 'series', *ITEMS.values()]
NAMES = {
    'Bolivia (Plurinational State of)': 'Bolivia', 'China, Hong Kong SAR': 'Hong Kong', 'China, Macao SAR': 'Macao',
    'China, Taiwan Province of': 'Taiwan', 'China, mainland': 'China', 'China': 'China with Hong Kong, Macao and Taiwan',
    "Democratic People's Republic of Korea": 'North Korea', 'Republic of Korea': 'South Korea',
    'Iran (Islamic Republic of)': 'Iran', "Lao People's Democratic Republic": 'Laos',
    'Micronesia (Federated States of)': 'Micronesia (country)', 'Micronesia': 'Micronesia (region)', 'Naoero': 'Nauru',
    'Netherlands (Kingdom of the)': 'Netherlands', 'Republic of Moldova': 'Moldova', 'Russian Federation': 'Russia',
    'Syrian Arab Republic': 'Syria', 'United Kingdom of Great Britain and Northern Ireland': 'United Kingdom',
    'United Republic of Tanzania': 'Tanzania', 'United States of America': 'United States',
    'Venezuela (Bolivarian Republic of)': 'Venezuela', 'Viet Nam': 'Vietnam', 'Türkiye': 'Turkey',
    "Côte d'Ivoire": "Cote d'Ivoire", 'Congo': 'Congo (Brazzaville)', 'USSR': 'Soviet Union', 'Yugoslav SFR': 'Yugoslavia',
}


def read(series, folder):
    zname, inner = SOURCES[series]
    path = Path(folder) / zname
    if not path.exists():
        url = BASE + inner + '.zip'
        subprocess.run(['curl', '-sSfg', '--retry', '4', '-m', '1200', '-A', UA, '-o', str(path), url], check=True)
    rows, tonnes = {}, {}
    with zipfile.ZipFile(path) as z, z.open(inner + '.csv') as f:
        r = csv.DictReader(io.TextIOWrapper(f, 'utf-8-sig'))
        need = {'Area Code', 'Area Code (M49)', 'Area', 'Item Code', 'Element Code', 'Year', 'Unit', 'Value'}
        assert need <= set(r.fieldnames), r.fieldnames
        for row in r:
            if row['Element Code'] == '5142' and row['Item Code'] == '2960' and row['Value'] and int(row['Area Code']) < 5000:
                tonnes[row['Area Code'], int(row['Year'])] = float(row['Value'])     # fish for food, thousand tonnes
            if row['Element Code'] != '645' or row['Item Code'] not in ITEMS or not row['Value']:
                continue
            assert row['Unit'] == 'kg/cap', row
            code, area = int(row['Area Code']), row['Area']
            kind = 'group' if code >= 5000 or code == 351 else 'country'
            k = (int(row['Year']), NAMES.get(area, area), row['Area Code (M49)'].strip("'"), kind, series)
            item = ITEMS[row['Item Code']]
            assert item not in rows.setdefault(k, {}), (k, item)
            v = float(row['Value'])
            assert 0 <= v < 700, (k, item, v)
            rows[k][item] = f'{v:.2f}'
    # FAO repeats the last real year's fish tonnage until new data comes. Leave those years out.
    for year in sorted({y for _, y in tonnes}, reverse=True):
        pairs = [(t, tonnes.get((a, year - 1))) for (a, y), t in tonnes.items() if y == year and t > 20]
        if sum(t == before for t, before in pairs) < 0.9 * len(pairs):
            break
        print('left out: fish figures for', year, 'repeat', year - 1)
        rows = {k: v for k, v in rows.items() if k[0] != year}
    return rows


def main():
    folder = sys.argv[sys.argv.index('--zip-dir') + 1] if '--zip-dir' in sys.argv else tempfile.mkdtemp()
    rows = read('2010 onwards', folder)
    if '--full' in sys.argv or not OUT.exists():
        old = read('1961 to 2013', folder)
    else:
        with open(OUT, newline='') as f:
            old = {(int(r['year']), *(r[k] for k in FIELDS[1:5])): {k: r[k] for k in ITEMS.values() if r[k]}
                   for r in csv.DictReader(f) if r['series'] == '1961 to 2013'}
    assert len(old) > 9000, len(old)
    rows.update(old)
    rows = {k: v for k, v in rows.items() if 'all_fish_kg' in v}
    cols = list(ITEMS.values())
    for k, v in rows.items():                       # the kinds add up to the total
        assert abs(sum(float(v.get(i, 0)) for i in cols[1:]) - float(v['all_fish_kg'])) < 0.6, (k, v)
    names = {(k[0], k[1], k[4]) for k in rows}
    assert len(names) == len(rows), 'duplicate area names'
    with open(OUT, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(FIELDS)
        for k in sorted(rows, key=lambda k: (k[4] != '2010 onwards', k[3], k[1], k[0])):
            w.writerow([*k, *(rows[k].get(i, '') for i in ITEMS.values())])
    print(len(rows), 'rows,', max(k[0] for k in rows), 'latest')


main()
