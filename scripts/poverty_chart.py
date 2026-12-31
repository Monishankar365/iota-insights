"""Original area-chart rendering of the verified annual poverty observations."""
from html import escape


def poverty_svg(chart, compact=False):
    historical = chart['id'] == 'poverty-historical'
    width, height = (1600, 440) if historical else (600, 460) if compact else (1200, 440)
    left, right, top, bottom = 12, width-12, 20, height-60 if historical else height
    points = chart['points']
    first, last = points[0]['year'], points[-1]['year']
    x = lambda year: left+(year-first)/(last-first)*(right-left)
    y = lambda value: bottom-value/chart['limits'][1]*(bottom-top)
    line = ' '.join(f'{x(p["year"]):.2f},{y(p["value"]):.2f}' for p in points)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
           f'<title id="title">{escape(chart["title"])}: {first}–{last}</title>',
           f'<desc id="desc">{escape(chart["summary"])} {escape(chart["note"])} Axes omitted; positions are linear from zero to {chart["limits"][1]} percent.</desc>',
           '<defs><linearGradient id="poverty-fill" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#71c7ec" stop-opacity=".5"/><stop offset="100%" stop-color="#71c7ec" stop-opacity="0"/></linearGradient></defs>',
           f'<rect width="{width}" height="{height}" fill="white"/>',
           f'<polygon points="{left},{bottom} {line} {right},{bottom}" fill="url(#poverty-fill)"/>',
           f'<polyline points="{line}" fill="none" stroke="#168ac2" stroke-width="2.5" stroke-linejoin="round"/>']
    selected = {first, last} | {p['year'] for p in points if p['year'] % 10 == 0}
    for p in points:
        if p['year'] not in selected: continue
        px,py=x(p['year']),y(p['value'])
        anchor='start' if p['year']==first else 'end' if p['year']==last else 'start'
        label_x = px - 12 if p['year'] == last else px + 12
        # Stagger labels to keep adjacent decades and the final year distinct.
        below = (historical and p['year'] != last and (p['year']//10) % 2 == 1) or (not historical and p['year'] == 2020)
        value_y, year_y = (py+30, py+51) if below else (py-34, py-12)
        out += [f'<circle cx="{px:.2f}" cy="{py:.2f}" r="6" fill="white" stroke="#168ac2" stroke-width="2"/>',
                f'<text x="{label_x:.2f}" y="{value_y:.2f}" text-anchor="{anchor}" font-family="Arial,sans-serif" font-size="22" font-weight="700" fill="#062b4f" stroke="white" stroke-width="3" paint-order="stroke">{p["value"]:.1f}%</text>',
                f'<text x="{label_x:.2f}" y="{year_y:.2f}" text-anchor="{anchor}" font-family="Arial,sans-serif" font-size="18" fill="#526472">{p["year"]}</text>']
    return '\n'.join(out+['</svg>'])
