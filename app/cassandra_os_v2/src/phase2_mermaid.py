"""
FASE 2 — Generador SVG de Diagramas Mermaid (100% offline, Python puro)
"""
import re
from pathlib import Path

ASSETS_DIR = Path('/home/claude/cassandra/assets/mermaid_cache')
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

COLORS = {
    'rect':    {'fill': '#EBF4FF', 'stroke': '#2B6CB0', 'text': '#1A365D'},
    'diamond': {'fill': '#FFFBEB', 'stroke': '#B7791F', 'text': '#744210'},
    'rounded': {'fill': '#F0FFF4', 'stroke': '#276749', 'text': '#1C4532'},
}
EDGE_COLOR = '#4A5568'
HEADER_COLOR = '#2B6CB0'

def clean_code(raw):
    return '\n'.join(re.sub(r'^>+\s?', '', l) for l in raw.split('\n')).strip()

def parse_mermaid(code):
    code = clean_code(code)
    nodes, edges, direction = {}, [], 'TD'
    for line in code.split('\n'):
        line = line.strip()
        if not line or line.startswith('%%'): continue
        m = re.match(r'^(flowchart|graph)\s+(TD|LR|TB|RL|BT)', line)
        if m: direction = m.group(2); continue
        for nid, label in re.findall(r'([A-Za-z_]\w*)\[([^\]]+)\]', line):
            nodes.setdefault(nid, {'label': label, 'shape': 'rect'})
        for nid, label in re.findall(r'([A-Za-z_]\w*)\{([^\}]+)\}', line):
            nodes.setdefault(nid, {'label': label, 'shape': 'diamond'})
        for nid, label in re.findall(r'([A-Za-z_]\w*)\(([^\)]+)\)', line):
            nodes.setdefault(nid, {'label': label, 'shape': 'rounded'})
        for src, arr, lbl, dst in re.findall(r'([A-Za-z_]\w*)\s*(-->|---)\|?([^|]*)\|?\s*([A-Za-z_]\w*)', line):
            nodes.setdefault(src, {'label': src, 'shape': 'rect'})
            nodes.setdefault(dst, {'label': dst, 'shape': 'rect'})
            edges.append({'from': src, 'to': dst, 'label': lbl.strip()})
    return nodes, edges, direction

def layout(nodes, edges, direction):
    if not nodes: return {}
    in_deg = {n: 0 for n in nodes}
    succ = {n: [] for n in nodes}
    for e in edges:
        if e['from'] in nodes and e['to'] in nodes:
            in_deg[e['to']] = in_deg.get(e['to'], 0) + 1
            succ[e['from']].append(e['to'])
    roots = [n for n, d in in_deg.items() if d == 0] or [list(nodes.keys())[0]]
    levels = {}
    q = [(r, 0) for r in roots]
    visited = set()
    while q:
        node, lv = q.pop(0)
        if node in visited: continue
        visited.add(node); levels[node] = max(levels.get(node, 0), lv)
        for s in succ.get(node, []): q.append((s, lv + 1))
    for n in nodes:
        if n not in levels: levels[n] = 0
    by_lv = {}
    for n, lv in levels.items(): by_lv.setdefault(lv, []).append(n)
    NW, NH, HG, VG = 160, 50, 40, 70
    pos = {}
    if direction in ('TD', 'TB'):
        for lv, nl in sorted(by_lv.items()):
            total = len(nl) * NW + (len(nl)-1) * HG
            sx = max(20, 400 - total//2)
            for i, n in enumerate(nl):
                pos[n] = (sx + i*(NW+HG), 60 + lv*(NH+VG))
    else:
        for lv, nl in sorted(by_lv.items()):
            total = len(nl) * NH + (len(nl)-1) * (VG//2)
            sy = max(20, 250 - total//2)
            for i, n in enumerate(nl):
                pos[n] = (60 + lv*(NW+HG), sy + i*(NH+VG//2))
    return pos

def wrap(text, mx=18):
    words = text.split(); lines, cur = [], ''
    for w in words:
        if len(cur)+len(w)+1 > mx and cur: lines.append(cur.strip()); cur = w
        else: cur += (' ' if cur else '') + w
    if cur: lines.append(cur.strip())
    return lines or ['']

def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

def node_svg(nid, node, x, y, NW=160, NH=50):
    shape = node.get('shape','rect'); label = node.get('label', nid)
    c = COLORS.get(shape, COLORS['rect'])
    cx, cy = x+NW//2, y+NH//2
    lines = wrap(label)
    lh = 15; tsy = cy - (len(lines)-1)*lh//2
    texts = '\n'.join(
        f'<text x="{cx}" y="{tsy+i*lh}" text-anchor="middle" dominant-baseline="middle" '
        f'font-family="Georgia,serif" font-size="11" fill="{c["text"]}">{esc(l)}</text>'
        for i,l in enumerate(lines))
    if shape == 'diamond':
        pts = f"{cx},{y} {x+NW},{cy} {cx},{y+NH} {x},{cy}"
        sh = f'<polygon points="{pts}" fill="{c["fill"]}" stroke="{c["stroke"]}" stroke-width="1.5"/>'
    elif shape == 'rounded':
        sh = f'<rect x="{x}" y="{y}" width="{NW}" height="{NH}" rx="25" fill="{c["fill"]}" stroke="{c["stroke"]}" stroke-width="1.5"/>'
    else:
        sh = f'<rect x="{x}" y="{y}" width="{NW}" height="{NH}" rx="5" fill="{c["fill"]}" stroke="{c["stroke"]}" stroke-width="1.5"/>'
    return f'<g>{sh}{texts}</g>'

def edge_svg(sp, dp, label, NW=160, NH=50):
    sx=sp[0]+NW//2; sy=sp[1]+NH; dx=dp[0]+NW//2; dy=dp[1]
    my=(sy+dy)//2
    path=f"M {sx} {sy} C {sx} {my}, {dx} {my}, {dx} {dy}"
    lsvg=''
    if label:
        lx,ly=(sx+dx)//2,(sy+dy)//2
        lsvg=(f'<rect x="{lx-28}" y="{ly-8}" width="56" height="16" rx="3" fill="white" stroke="#E2E8F0" stroke-width="1"/>'
              f'<text x="{lx}" y="{ly+4}" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#2D3748">{esc(label)}</text>')
    return (f'<path d="{path}" fill="none" stroke="{EDGE_COLOR}" stroke-width="1.5" marker-end="url(#arr)"/>{lsvg}')

def mermaid_to_svg(diagram_id, raw_code, title=''):
    nodes, edges, direction = parse_mermaid(raw_code)
    if not nodes:
        clean = clean_code(raw_code)
        lines = [l for l in clean.split('\n') if l.strip()][:12]
        h = max(160, len(lines)*20+80); w=700
        ls='\n'.join(f'<text x="20" y="{60+i*20}" font-family="monospace" font-size="11" fill="#2D3748">{esc(l)}</text>' for i,l in enumerate(lines))
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" rx="8" fill="#F7FAFC" stroke="#CBD5E0" stroke-width="1.5"/><rect width="{w}" height="38" rx="8" fill="{HEADER_COLOR}"/><rect y="30" width="{w}" height="8" fill="{HEADER_COLOR}"/><text x="16" y="23" font-family="sans-serif" font-size="13" font-weight="bold" fill="white">📊 {esc(diagram_id)}</text>{ls}</svg>'

    NW, NH = 160, 50
    pos = layout(nodes, edges, direction)
    max_x = max((x for x,y in pos.values()), default=0) + NW + 40
    max_y = max((y for x,y in pos.values()), default=0) + NH + 60
    max_x, max_y = max(max_x, 400), max(max_y, 200)

    edges_s = ''.join(edge_svg(pos[e['from']], pos[e['to']], e['label'], NW, NH)
                      for e in edges if e['from'] in pos and e['to'] in pos)
    nodes_s = ''.join(node_svg(n, nd, pos[n][0], pos[n][1], NW, NH)
                      for n, nd in nodes.items() if n in pos)
    hdr_text = esc(title or diagram_id)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{max_x}" height="{max_y}" viewBox="0 0 {max_x} {max_y}">
  <defs>
    <marker id="arr" markerWidth="10" markerHeight="7" refX="10" refY="3.5" orient="auto">
      <polygon points="0 0,10 3.5,0 7" fill="{EDGE_COLOR}"/>
    </marker>
  </defs>
  <rect width="{max_x}" height="{max_y}" rx="8" fill="#FAFBFC" stroke="#E2E8F0" stroke-width="1.5"/>
  <rect width="{max_x}" height="38" rx="8" fill="{HEADER_COLOR}"/>
  <rect y="30" width="{max_x}" height="8" fill="{HEADER_COLOR}"/>
  <text x="16" y="23" font-family="sans-serif" font-size="13" font-weight="bold" fill="white">📊 {hdr_text}</text>
  {edges_s}{nodes_s}
</svg>'''

def render_all_diagrams(mermaid_diagrams):
    results = {}
    print(f"\n🎨 Generando {len(mermaid_diagrams)} diagramas SVG (offline)...")
    for i, d in enumerate(mermaid_diagrams, 1):
        print(f"  [{i}] {d.id}...", end=' ')
        svg = mermaid_to_svg(d.id, d.raw)
        results[d.id] = svg
        (ASSETS_DIR / f"{d.id}.svg").write_text(svg, encoding='utf-8')
        print(f"OK")
    print(f"✅ {len(results)} diagramas generados")
    return results

if __name__ == '__main__':
    import sys; sys.path.insert(0, '/home/claude/cassandra/src')
    from phase1_parser import CassandraParser
    parser = CassandraParser('/mnt/user-data/uploads/PC-14_1_Navegación_Terrestre_sin_Instrumentos.md')
    doc = parser.parse()
    results = render_all_diagrams(doc.mermaid_diagrams)
    for f in ASSETS_DIR.glob('*.svg'):
        print(f"  {f.name}: {f.stat().st_size} bytes")
