"""Reproduce homepage chart data and SVGs from the checked-in source snapshots."""
import csv
import hashlib
import json
from html import escape
from pathlib import Path

try:
    from .poverty_chart import poverty_svg
except ImportError:
    from poverty_chart import poverty_svg

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / 'data/sources'
OUT = ROOT / 'src/assets/data'
ACCESS_DATE = '2026-12-12'


def world_series(filename, column, last_year):
    with (SOURCES / filename).open(newline='') as handle:
        return [{'year': int(row['Year']), 'value': float(row[column])}
                for row in csv.DictReader(handle)
                if row['Entity'] == 'World' and row[column] and int(row['Year']) <= last_year]


def temperature_series():
    with (SOURCES / 'gistemp.csv').open(newline='') as handle:
        next(handle)
        return [{'year': int(row['Year']), 'value': float(row['J-D'])}
                for row in csv.DictReader(handle)
                if row['J-D'] != '***' and int(row['Year']) <= 2025]


def svg(chart):
    if chart['id'].startswith('poverty'):
        return poverty_svg(chart)
    points = chart['points']
    first, last = points[0]['year'], points[-1]['year']
    low, high = chart['limits']
    x = lambda year: 49 + (year - first) / (last - first) * 322
    y = lambda value: 215 - (value - low) / (high - low) * 180
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260" role="img" aria-labelledby="title desc"><title id="title">{escape(chart["title"])}</title><desc id="desc">{escape(chart["summary"])}</desc>',
             '<rect width="400" height="260" fill="white"/>',
             '<g font-family="Arial,sans-serif" font-size="13" fill="#526472">',
             f'<text x="49" y="17">{escape(chart["axis_label"])}</text>']
    for tick in chart['ticks']:
        label = f'{tick:g}' + ('%' if chart['unit'] == '%' else '')
        lines += [f'<path d="M49 {y(tick):.2f}H371" stroke="#d4dfe3" stroke-width="1"/>',
                  f'<text x="40" y="{y(tick)+4:.2f}" text-anchor="end">{label}</text>']
    for year in chart['year_ticks']:
        anchor = 'start' if year == first else 'end' if year == last else 'middle'
        lines.append(f'<text x="{x(year):.2f}" y="244" text-anchor="{anchor}">{year}</text>')
    lines.append('</g>')
    for a, b in zip(points, points[1:]):
        dashed = ' stroke-dasharray="4 4"' if b['year'] - a['year'] > 1 else ''
        lines.append(f'<path d="M{x(a["year"]):.3f} {y(a["value"]):.3f}L{x(b["year"]):.3f} {y(b["value"]):.3f}" fill="none" stroke="{chart["color"]}" stroke-width="2.5"{dashed}/>')
    for p in points:
        lines.append(f'<circle cx="{x(p["year"]):.3f}" cy="{y(p["value"]):.3f}" r="2" fill="{chart["color"]}"><title>{p["year"]}: {p["value"]}</title></circle>')
    lines.append('</svg>')
    return '\n'.join(lines)


def prepare():
    charts = [
        {'id': 'poverty', 'title': 'Global poverty', 'subtitle': 'Below $3 a day (2021 PPP)',
         'unit': '%', 'axis_label': 'Share of world population (%)', 'limits': [0, 50], 'ticks': [0, 10, 20, 30, 40, 50], 'year_ticks': [1990, 2000, 2010, 2022], 'color': '#087f79',
         'points': world_series('poverty.csv', 'Share of population in poverty ($3 a day)', 2024),
         'source_label': 'World Bank PIP · via Our World in Data',
         'source_url': 'https://ourworldindata.org/grapher/share-of-population-in-extreme-poverty',
         'original_url': 'https://pip.worldbank.org/',
         'version': 'PIP 20260922_2021; OWID update 2026-09-22',
         'note': 'Modern survey-based global estimates, 1990–2024. The $3 threshold uses 2021 purchasing power parity. National surveys measure income or consumption; harmonization and estimation introduce uncertainty. 2024 is the latest year with sufficient survey coverage in this release. Excludes the 2025–2026 nowcasts. Global aggregates align surveys to common years using statistical estimation; they are not a census or same-year survey of every country.',
         'citation': 'World Bank Poverty and Inequality Platform (2026), with major processing by Our World in Data. Share of population in poverty ($3 a day).',
         'license': 'CC BY 4.0; World Bank dataset terms apply.',
         'license_url': 'https://datacatalog.worldbank.org/public-licenses'},
        {'id': 'inequality', 'title': 'Global inequality', 'subtitle': 'Distribution of pre-tax income',
         'unit': 'Gini', 'axis_label': 'Gini coefficient (0–1)', 'limits': [0, 1], 'ticks': [0, .25, .5, .75, 1], 'year_ticks': [1820, 1900, 1960, 2024], 'color': '#062b4f',
         'points': world_series('inequality.csv', 'Gini coefficient (before tax)', 2024),
         'source_label': 'World Inequality Database · via Our World in Data',
         'source_url': 'https://ourworldindata.org/grapher/gini-coefficient-wid',
         'original_url': 'https://wid.world/',
         'version': 'OWID/WID dataset version 2026-06-18',
         'note': 'Global pre-tax income Gini, not an average of country Ginis. Higher values mean greater inequality. Pensions are included in income. Historical estimates have uneven coverage; dashed lines connect nonconsecutive source years and are not additional observations. Uncertainty intervals are not shown.',
         'citation': 'World Inequality Database (WID.world) (2026), with major processing by Our World in Data. Gini coefficient (before tax).',
         'license': 'CC BY 4.0, as recorded in OWID source metadata.',
         'license_url': 'https://api.ourworldindata.org/v1/indicators/1290172.metadata.json'},
        {'id': 'temperature', 'title': 'Global temperature rise', 'subtitle': 'Relative to the 1951–1980 mean',
         'unit': '°C', 'axis_label': 'Temperature anomaly (°C)', 'limits': [-.5, 1.5], 'ticks': [-.5, 0, .5, 1, 1.5], 'year_ticks': [1880, 1930, 1980, 2025], 'color': '#a34b2f',
         'points': temperature_series(),
         'source_label': 'NASA GISS · GISTEMP v4',
         'source_url': 'https://data.giss.nasa.gov/gistemp/',
         'original_url': 'https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv',
         'version': 'GISTEMP v4 snapshot accessed 2026-12-12',
         'note': 'Annual land–ocean temperature anomaly relative to the 1951–1980 mean, not a pre-industrial baseline. Complete calendar years only; incomplete 2026 is excluded. Estimates may be revised. Uncertainty intervals are not shown.',
         'citation': 'GISTEMP Team (2026), GISS Surface Temperature Analysis, version 4, NASA GISS. Lenssen et al. (2024), A GISTEMPv4 observational uncertainty ensemble, doi:10.1029/2023JD040179.',
         'paper_url': 'https://doi.org/10.1029/2023JD040179',
         'license': 'NASA scientific data; credit NASA GISS/GISTEMP. No endorsement implied.',
         'license_url': 'https://data.giss.nasa.gov/gistemp/'}
    ]
    charts.insert(1, {
        'id': 'poverty-historical', 'title': 'Historical reconstruction',
        'subtitle': 'Unable to afford basic needs; locally priced baskets',
        'unit': '%', 'axis_label': 'Share of world population (%)', 'limits': [0, 100],
        'ticks': [], 'year_ticks': [], 'color': '#168ac2',
        'points': world_series('poverty-historical-share.csv', 'Cost of Basic Needs - Share of population in poverty (Estimated)', 2018),
        'source_label': 'Michalis Moatsos (2021) · via Our World in Data',
        'source_url': 'https://ourworldindata.org/grapher/share-of-population-living-in-extreme-poverty-lines-cbn',
        'original_url': 'https://doi.org/10.1787/3d96efc5-en',
        'version': 'Moatsos 2021; OWID snapshot downloaded 2026-12-13',
        'note': 'Historical reconstruction, 1820–2018, using the cost-of-basic-needs approach. Country- and year-specific baskets cover basic nutrition, shelter and other needs at local prices. This is not a fixed international-dollar line and has no common PPP-dollar threshold with the modern series. The source uses historical reconstruction and imputation; these are not direct household-survey observations. All annual estimates are supplied by the source; no values are extrapolated or filled by this site.',
        'citation': 'Moatsos, M. (2021), Global extreme poverty: Present and past since 1820, in How Was Life? Volume II, OECD; processed by Our World in Data.',
        'license': 'Our World in Data attribution; original source terms apply.',
        'license_url': 'https://ourworldindata.org/grapher/share-of-population-living-in-extreme-poverty-lines-cbn',
    })
    OUT.mkdir(parents=True, exist_ok=True)
    for chart in charts:
        points = chart['points']
        assert points and len({p['year'] for p in points}) == len(points)
        assert points == sorted(points, key=lambda p: p['year'])
        assert all(chart['limits'][0] <= p['value'] <= chart['limits'][1] for p in points)
        first, last = points[0], points[-1]
        chart['range'] = f'{first["year"]}–{last["year"]}'
        precision = 3 if chart['id'] == 'inequality' else 2 if chart['id'] == 'temperature' else 1
        format_value = lambda v: f'{v:.{precision}f}' + ('%' if chart['unit'] == '%' else '°C' if chart['unit'] == '°C' else '')
        chart['first_value'] = format_value(first['value'])
        chart['last_value'] = format_value(last['value'])
        chart['summary'] = f'{chart["subtitle"]}: {chart["first_value"]} in {first["year"]}, {chart["last_value"]} in {last["year"]}.'
        chart['accessed'] = '2026-12-13' if chart['id'] == 'poverty-historical' else ACCESS_DATE
        chart['csv'] = f'/assets/data/{chart["id"]}.csv'
        chart['image'] = f'/assets/data/{chart["id"]}.svg'
        with (OUT / f'{chart["id"]}.csv').open('w', newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=['year', 'value'])
            writer.writeheader(); writer.writerows(points)
        (OUT / f'{chart["id"]}.svg').write_text(svg(chart))
        if chart['id'] == 'poverty':
            (OUT / 'poverty-mobile.svg').write_text(poverty_svg(chart, compact=True))
    (ROOT / 'src/data/charts.json').write_text(json.dumps(charts, indent=2, ensure_ascii=False) + '\n')
    notes = ['Iota Insights — homepage data sources',
             'Accessed: 2026-12-12 (America/Chicago). OWID response metadata may report 2026-12-13 in UTC.',
             'Charts are generated from frozen source snapshots; no browser-time requests or live updates.',
             'Transformation: select the World entity for poverty/inequality; select J-D for NASA temperature. Filter to the stated time windows, keep original numeric values, and draw unsmoothed lines. Display labels are rounded. No missing-year values are inserted.',
             'SVG charts and source subsets can be reproduced with: .venv/bin/python scripts/prepare_charts.py', '']
    for chart in charts:
        notes.extend([chart['title'] + ' (' + chart['range'] + ')', chart['citation'],
                      chart['source_url'], 'Original provider: ' + chart['original_url'],
                      'Version: ' + chart['version'], chart['note'],
                      'Reuse: ' + chart['license'], chart['license_url'], ''])
    (OUT / 'sources.txt').write_text('\n'.join(notes))
    manifest = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(SOURCES.iterdir()) if p.is_file()}
    (ROOT / 'data/source-checksums.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print('Prepared:', ', '.join(f'{c["id"]} ({len(c["points"])} points)' for c in charts))


if __name__ == '__main__':
    prepare()
