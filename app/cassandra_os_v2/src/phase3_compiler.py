"""
FASE 3 — Motor Editorial Cassandra
Convierte el documento parseado en HTML de libro híbrido:
  - Narrativa introductoria generada por IA antes de cada sección
  - Protocolo limpio y formateado después
  - Diagramas SVG inline
  - Tablas con diseño de libro
  - Callouts con estilos visuales completos
"""

import re
import json
import sys
from pathlib import Path
from jinja2 import Template

sys.path.insert(0, '/home/claude/cassandra/src')

CALLOUT_ICONS = {
    'danger':   ('🔴', 'PELIGRO CRÍTICO'),
    'warning':  ('⚠️', 'ADVERTENCIA'),
    'note':     ('📋', 'NOTA TÉCNICA'),
    'tip':      ('💡', 'CONSEJO OPERATIVO'),
    'quote':    ('📜', 'DOCTRINA'),
    'abstract': ('🧾', 'SÍNTESIS'),
    'info':     ('📊', 'REFERENCIA'),
    'example':  ('🖼️', 'IMAGEN OPERATIVA'),
    'tools':    ('🔧', 'HERRAMIENTAS'),
}

DEGRADACION_PATTERN = re.compile(
    r'(?:Nivel\s+Alfa|NIVEL ALFA)[^\n]*\n(.*?)(?=Nivel\s+Beta|NIVEL BETA)',
    re.DOTALL | re.IGNORECASE
)

def slugify(text: str) -> str:
    """Convierte texto en anchor HTML seguro."""
    text = re.sub(r'[^\w\s-]', '', text.lower())
    return re.sub(r'[-\s]+', '-', text).strip('-')


def markdown_inline(text: str) -> str:
    """Convierte inline markdown a HTML (bold, italic, code, wikilinks)."""
    # Wikilinks → texto limpio (sin enlace en libro)
    text = re.sub(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]', r'<em>\1</em>', text)
    # Bold
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    # Italic
    text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
    text = re.sub(r'_(.+?)_', r'<em>\1</em>', text)
    # Inline code
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    # Escapar < > que no son etiquetas HTML
    return text


def render_callout_block(block: dict) -> str:
    """Renderiza un callout Obsidian con estilo visual de libro."""
    ctype = block.get('callout_type', 'note').lower()
    title_raw = block.get('title', '').strip()
    content = block.get('content', '')

    icon, default_label = CALLOUT_ICONS.get(ctype, ('📌', ctype.upper()))

    # Construir título visible
    if title_raw:
        # Limpiar emojis duplicados del título
        title_clean = re.sub(r'^[\U0001F300-\U0001FFFF\u2600-\u26FF\u2700-\u27BF]\s*', '', title_raw)
        display_title = title_clean or default_label
    else:
        display_title = default_label

    # Renderizar contenido del callout
    content_html = render_prose_content(content)

    return (
        f'<div class="callout callout-{ctype}">'
        f'<div class="callout-header">{icon} {display_title}</div>'
        f'<div class="callout-content">{content_html}</div>'
        f'</div>'
    )


def render_table(content: str) -> str:
    """Convierte tabla Markdown a HTML de libro."""
    lines = [l for l in content.split('\n') if l.strip()]
    if len(lines) < 2:
        return f'<p>{content}</p>'

    html = ['<div class="table-container"><table>']
    header_done = False

    for i, line in enumerate(lines):
        # Línea separadora
        if re.match(r'^\|[\s\-:|]+\|', line):
            continue

        cells = [c.strip() for c in line.split('|') if c.strip() != '']

        if not header_done:
            html.append('<thead><tr>')
            for cell in cells:
                html.append(f'<th>{markdown_inline(cell)}</th>')
            html.append('</tr></thead><tbody>')
            header_done = True
        else:
            html.append('<tr>')
            for cell in cells:
                # Checkboxes
                cell = cell.replace('☐', '<input type="checkbox" disabled>')
                cell = cell.replace('☑', '<input type="checkbox" checked disabled>')
                html.append(f'<td>{markdown_inline(cell)}</td>')
            html.append('</tr>')

    html.append('</tbody></table></div>')
    return '\n'.join(html)


def render_prose_content(text: str) -> str:
    """
    Convierte texto plano/markdown a HTML de prosa.
    Maneja: párrafos, listas, negritas, cursivas, code.
    """
    if not text.strip():
        return ''

    lines = text.split('\n')
    html_parts = []
    i = 0

    while i < len(lines):
        line = lines[i]

        # Lista ordenada
        if re.match(r'^\d+\.\s', line):
            html_parts.append('<ol>')
            while i < len(lines) and re.match(r'^\d+\.\s', lines[i]):
                item = re.sub(r'^\d+\.\s', '', lines[i])
                html_parts.append(f'<li>{markdown_inline(item)}</li>')
                i += 1
            html_parts.append('</ol>')
            continue

        # Lista desordenada
        elif line.strip().startswith(('- ', '* ', '• ')):
            html_parts.append('<ul>')
            while i < len(lines) and lines[i].strip().startswith(('- ', '* ', '• ')):
                item = re.sub(r'^[\s]*[-*•]\s', '', lines[i])
                html_parts.append(f'<li>{markdown_inline(item)}</li>')
                i += 1
            html_parts.append('</ul>')
            continue

        # Párrafo normal
        elif line.strip():
            # Acumular párrafo multi-línea
            para_lines = [line]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(r'^[-*•\d]', lines[i].strip()):
                para_lines.append(lines[i])
                i += 1
            para_text = ' '.join(para_lines)
            html_parts.append(f'<p>{markdown_inline(para_text)}</p>')
            continue

        i += 1

    return '\n'.join(html_parts)


def detect_degradacion(blocks: list) -> dict | None:
    """
    Detecta si una sección tiene bloques Alfa/Beta/Gamma.
    Retorna dict con los tres niveles, o None.
    """
    full_text = ' '.join(b.get('content', '') for b in blocks)
    if not any(kw in full_text for kw in ['Nivel Alfa', 'Nivel Beta', 'Nivel Gamma', 'NIVEL ALFA']):
        return None

    # Buscar en el texto de los callouts
    alfa = beta = gamma = ''
    for block in blocks:
        content = block.get('content', '')
        m_alfa = re.search(r'\*\*Nivel Alfa[^:]*:\*\*\s*(.*?)(?=\*\*Nivel|\Z)', content, re.DOTALL)
        m_beta = re.search(r'\*\*Nivel Beta[^:]*:\*\*\s*(.*?)(?=\*\*Nivel|\Z)', content, re.DOTALL)
        m_gamma = re.search(r'\*\*Nivel Gamma[^:]*:\*\*\s*(.*?)(?=\*\*Nivel|\Z)', content, re.DOTALL)
        if m_alfa: alfa = m_alfa.group(1).strip()
        if m_beta: beta = m_beta.group(1).strip()
        if m_gamma: gamma = m_gamma.group(1).strip()

    if alfa or beta or gamma:
        return {'alfa': alfa, 'beta': beta, 'gamma': gamma}
    return None


def render_degradacion(data: dict) -> str:
    """Renderiza el bloque de Degradación Elegante con estilo especial."""
    def fmt(text): return markdown_inline(text) if text else '<em>No aplicable</em>'
    return f'''<div class="degradacion-block">
  <div class="degradacion-header">⚙️ DEGRADACIÓN ELEGANTE — NIVELES DE TECNOLOGÍA</div>
  <div class="degradacion-levels">
    <div class="nivel nivel-alfa">
      <span class="nivel-label">NIVEL ALFA</span>
      {fmt(data["alfa"])}
    </div>
    <div class="nivel nivel-beta">
      <span class="nivel-label">NIVEL BETA</span>
      {fmt(data["beta"])}
    </div>
    <div class="nivel nivel-gamma">
      <span class="nivel-label">NIVEL GAMMA</span>
      {fmt(data["gamma"])}
    </div>
  </div>
</div>'''


def render_section_blocks(blocks: list, mermaid_svgs: dict) -> str:
    """Renderiza todos los bloques de una sección."""
    html_parts = []

    for block in blocks:
        btype = block.get('type', '')

        if btype == 'callout':
            html_parts.append(render_callout_block(block))

        elif btype == 'table':
            html_parts.append(render_table(block['content']))

        elif btype == 'mermaid_placeholder':
            # Extraer el ID del placeholder {{MERMAID:ID}}
            m = re.search(r'MERMAID:(\w+)', block['content'])
            if m:
                mid = m.group(1)
                if mid in mermaid_svgs:
                    html_parts.append(
                        f'<div class="mermaid-container">{mermaid_svgs[mid]}</div>'
                    )
                else:
                    html_parts.append(
                        f'<div class="image-placeholder"><span class="img-id">{mid}</span>'
                        f'<br>Diagrama pendiente</div>'
                    )

        elif btype == 'image_placeholder':
            m = re.search(r'IMAGE:(\w+-\w+)', block['content'])
            img_id = m.group(1) if m else 'IMG'
            html_parts.append(
                f'<div class="image-placeholder">'
                f'<span class="img-id">{img_id}</span><br>'
                f'Imagen operativa — generar con el prompt en el manifiesto de imágenes'
                f'</div>'
            )

        elif btype == 'code':
            code = block['content'].replace('```', '').strip()
            # Limpiar lenguaje del primer token
            lines = code.split('\n')
            if lines and lines[0].strip() and not lines[0].strip()[0].isspace():
                code = '\n'.join(lines[1:]) if len(lines) > 1 else code
            html_parts.append(f'<pre><code>{code}</code></pre>')

        elif btype == 'paragraph':
            content = block.get('content', '').strip()
            if content:
                html_parts.append(
                    f'<div class="prose">{render_prose_content(content)}</div>'
                )

    return '\n'.join(html_parts)


def build_toc(sections: list) -> list:
    """Construye items para la tabla de contenidos."""
    toc = []
    for section in sections:
        heading = section.get('heading', '')
        level = section.get('level', 0)
        if heading and level in (2, 3):
            toc.append({
                'title': re.sub(r'^\d+\.\d+\s+\w+-[\d.]+\s*—\s*', '', heading),
                'anchor': slugify(heading),
                'level': level
            })
    return toc[:20]  # Máximo 20 items en TOC


def compile_chapter_html(doc, mermaid_svgs: dict, narrative_intros: dict = None) -> str:
    """
    Compila el HTML completo del capítulo.
    narrative_intros: dict {section_heading: texto_narrativo}
    """
    if narrative_intros is None:
        narrative_intros = {}

    body_parts = []
    toc_items = build_toc(doc.sections)

    for section in doc.sections:
        heading = section.get('heading', '')
        level = section.get('level', 0)
        blocks = section.get('content_blocks', [])
        anchor = slugify(heading)

        # Heading
        if heading and level > 0:
            if level == 1:
                # El título principal ya está en la portada
                pass
            elif level == 2:
                # Extraer número de sección si existe
                num_match = re.match(r'^(\d+\.\d+|\d+\.0)', heading)
                num = num_match.group(1) if num_match else ''
                title_clean = heading[len(num):].strip() if num else heading
                body_parts.append(
                    f'<h2 id="{anchor}" class="section-h2">'
                    f'{"<span class=section-number>"+num+"</span>" if num else ""}'
                    f'{markdown_inline(title_clean)}</h2>'
                )
            elif level == 3:
                # Extraer ID de subsección (NTA-14.1.1 etc)
                id_match = re.match(r'^(N[TP][AER]-[\d.]+|N\w+-[\d.]+)\s*—?\s*(.*)', heading)
                if id_match:
                    sub_id = id_match.group(1)
                    sub_title = id_match.group(2)
                    body_parts.append(
                        f'<h3 id="{anchor}" class="section-h3">'
                        f'<span class="subsection-id">{sub_id}</span>'
                        f'{markdown_inline(sub_title)}</h3>'
                    )
                else:
                    body_parts.append(
                        f'<h3 id="{anchor}" class="section-h3">'
                        f'{markdown_inline(heading)}</h3>'
                    )
            else:
                body_parts.append(
                    f'<h4 id="{anchor}" class="section-h4">'
                    f'{markdown_inline(heading)}</h4>'
                )

        # Narrativa introductoria (si existe)
        if heading in narrative_intros and narrative_intros[heading]:
            narr = narrative_intros[heading]
            body_parts.append(
                f'<div class="narrative-intro">'
                f'<span class="narrative-label">Contexto operativo</span>'
                f'{render_prose_content(narr)}</div>'
            )

        # Detectar si la sección tiene Degradación Elegante
        degradacion = detect_degradacion(blocks)

        # Renderizar bloques
        blocks_html = render_section_blocks(blocks, mermaid_svgs)
        if blocks_html.strip():
            body_parts.append(blocks_html)

        # Degradación elegante al final de la sección si se detectó
        if degradacion and level <= 2:
            body_parts.append(render_degradacion(degradacion))

    # Cargar template
    template_path = Path('/home/claude/cassandra/templates/book_template.html')
    template_str = template_path.read_text(encoding='utf-8')
    template = Template(template_str)

    # Renderizar
    chapter_id = doc.yaml_meta.get('id', 'PC-XX')
    html = template.render(
        doc_title=doc.title,
        chapter_id=chapter_id,
        subtitle=doc.subtitle,
        meta=doc.yaml_meta,
        epigraph=doc.epigraph,
        toc_items=toc_items,
        body_html='\n'.join(body_parts),
    )

    return html


if __name__ == '__main__':
    from phase1_parser import CassandraParser
    from phase2_mermaid import render_all_diagrams

    print("=" * 60)
    print("MOTOR EDITORIAL CASSANDRA — Fase 3")
    print("=" * 60)

    # Fase 1: Parsear
    print("\n📖 Fase 1: Parseando documento...")
    parser = CassandraParser('/mnt/user-data/uploads/PC-14_1_Navegación_Terrestre_sin_Instrumentos.md')
    doc = parser.parse()
    print(f"  ✅ {doc.title} — {doc.stats['sections']} secciones")

    # Fase 2: Renderizar Mermaid
    print("\n🎨 Fase 2: Generando diagramas SVG...")
    mermaid_svgs = render_all_diagrams(doc.mermaid_diagrams)

    # Narrativas introductorias (placeholder — serán generadas por IA en fase 3b)
    narrative_intros = {
        '1.0 MAPA ESTRATÉGICO Y NAVEGACIÓN': (
            'Antes de dar el primer paso fuera de cualquier refugio, existe una pregunta '
            'que define la diferencia entre exploración y desaparición: ¿sabes cómo regresar? '
            'Este capítulo no trata de encontrar el norte. Trata de construir la arquitectura '
            'mental que hace que cada movimiento sea reversible. En un escenario post-colapso '
            'ecuatoriano —donde la niebla del páramo puede cerrarse en minutos o el manglar '
            'puede tragarse una ruta visible hace media hora— el extravío comienza mucho antes '
            'de que el grupo se dé cuenta de que está perdido.'
        ),
        '2.0 MATERIALES Y DEGRADACIÓN ELEGANTE (Cero Tecnología)': (
            'El primer instinto al pensar en navegación es buscar la brújula, el GPS, el mapa. '
            'Este protocolo invierte esa lógica. Parte del nivel más austero —el cuerpo humano '
            'y la naturaleza— y sube hacia la tecnología solo cuando está disponible. '
            'No porque los instrumentos modernos sean malos, sino porque enseñar desde lo '
            'primitivo garantiza que el conocimiento sobreviva incluso cuando el equipamiento no.'
        ),
    }

    # Fase 3: Compilar HTML
    print("\n📄 Fase 3: Compilando HTML del libro...")
    html = compile_chapter_html(doc, mermaid_svgs, narrative_intros)

    # Guardar HTML
    output_html = Path('/home/claude/cassandra/output/PC-14.1_libro.html')
    output_html.write_text(html, encoding='utf-8')
    print(f"  ✅ HTML guardado: {output_html} ({len(html)//1024}KB)")

    print("\n✅ Fase 3 completada")
    print(f"   HTML: {output_html}")
