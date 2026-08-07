"""
FASE 3b — Generador de Narrativas con IA (Claude API)
Analiza cada sección del protocolo y genera una introducción narrativa
en la voz del Manual Cassandra: estoica, didáctica, sin relleno.

Uso: python3 phase3b_narratives.py <ruta_md>
"""

import sys
import json
import time
import re
from pathlib import Path

sys.path.insert(0, '/home/claude/cassandra/src')
from phase1_parser import CassandraParser, ParsedDocument


CASSANDRA_SYSTEM_PROMPT = """Eres el Arquitecto Principal del Manual de Campo Cassandra: un manual de resiliencia civil y supervivencia post-colapso diseñado para Ecuador (Costa, Sierra y Amazonía).

Tu voz tiene estas características absolutas:
1. TONO SACERDOTAL/ESTOICO: Hablas como un mentor veterano. Calmas el pánico antes de instruir. No predicas, guías.
2. CERO RELLENO: Cada frase tiene una razón de existir. Si no aporta, no va.
3. CIENCIA DE GUERRILLA: Explicas el "por qué" físico o biológico antes del "cómo". Quien entiende el principio puede improvisar la técnica.
4. EMPATÍA TÁCTICA: Los errores se tratan con compasión ("Si fallas, respira. La tierra sigue girando."), nunca con condena.
5. GEOGRAFÍA ESPECÍFICA: Ecuador tiene tres mundos: Costa (humedad, salinidad, tsunamis), Sierra (altitud, páramo, ceniza volcánica), Amazonía (aislamiento, depredadores, podredumbre de materiales).

MISIÓN ACTUAL: Generas la introducción narrativa para una sección específica de un protocolo técnico.
Esta introducción va ANTES del protocolo. Su función es:
- Anclar psicológicamente al lector (¿por qué esto importa ahora mismo?)
- Explicar el principio científico o natural que hace funcionar la técnica
- Anticipar el escenario emocional (miedo, confusión, fatiga) que el lector enfrentará
- Prepararlo mentalmente para ejecutar lo que viene

La introducción debe tener entre 80 y 180 palabras. Prosa pura, sin listas, sin bullets, sin headers. Un solo bloque que fluye."""


def generate_narrative(section_heading: str, section_content_preview: str,
                       chapter_title: str, chapter_context: str = '') -> str:
    """
    Genera la narrativa introductoria para una sección usando Claude API.
    """
    import urllib.request
    import urllib.error

    user_prompt = f"""Capítulo: {chapter_title}
Contexto del capítulo: {chapter_context[:300] if chapter_context else 'Manual de navegación y orientación sin instrumentos'}

Sección a introducir: {section_heading}

Contenido técnico de la sección (resumen para contexto):
{section_content_preview[:600]}

Escribe la introducción narrativa para esta sección. Recuerda: voz estoica, ciencia de guerrilla, entre 80-180 palabras, prosa pura."""

    payload = json.dumps({
        "model": "claude-sonnet-4-20250514",
        "max_tokens": 1000,
        "system": CASSANDRA_SYSTEM_PROMPT,
        "messages": [{"role": "user", "content": user_prompt}]
    }).encode('utf-8')

    req = urllib.request.Request(
        'https://api.anthropic.com/v1/messages',
        data=payload,
        headers={
            'Content-Type': 'application/json',
            'anthropic-version': '2023-06-01',
        },
        method='POST'
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            data = json.loads(response.read().decode('utf-8'))
            if data.get('content') and data['content'][0].get('type') == 'text':
                return data['content'][0]['text'].strip()
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8')
        print(f"    ⚠️ API error {e.code}: {body[:200]}")
    except Exception as e:
        print(f"    ⚠️ Error: {e}")

    return ''


def extract_section_preview(blocks: list) -> str:
    """Extrae un preview de texto de los bloques de una sección."""
    texts = []
    for block in blocks[:6]:  # Primeros 6 bloques
        btype = block.get('type', '')
        content = block.get('content', '')
        if btype in ('paragraph', 'callout') and content:
            # Limpiar markdown
            clean = re.sub(r'\*+', '', content)
            clean = re.sub(r'#+\s', '', clean)
            clean = re.sub(r'\[\[([^\]]+)\]\]', r'\1', clean)
            texts.append(clean[:200])
    return ' '.join(texts)[:600]


def generate_all_narratives(doc: ParsedDocument,
                            target_levels: list = None,
                            delay: float = 1.0,
                            cache_path: str = None) -> dict:
    """
    Genera narrativas para todas las secciones del documento.

    target_levels: niveles de heading a procesar (default: [2, 3])
    delay: segundos entre llamadas API (rate limiting amigable)
    cache_path: archivo JSON para cachear resultados (evita regenerar)
    """
    if target_levels is None:
        target_levels = [2, 3]

    # Cargar caché si existe
    narratives = {}
    cache = Path(cache_path) if cache_path else None
    if cache and cache.exists():
        narratives = json.loads(cache.read_text(encoding='utf-8'))
        print(f"  📦 Caché cargado: {len(narratives)} narrativas previas")

    # Filtrar secciones que necesitan narrativa
    sections_to_process = [
        s for s in doc.sections
        if s['level'] in target_levels
        and s['heading']
        and s['heading'] not in narratives
        and len(s['content_blocks']) > 0
    ]

    total = len(sections_to_process)
    print(f"  🤖 Generando {total} narrativas con IA...")

    for i, section in enumerate(sections_to_process, 1):
        heading = section['heading']
        preview = extract_section_preview(section['content_blocks'])

        print(f"  [{i}/{total}] {heading[:55]}...", end=' ', flush=True)

        narrative = generate_narrative(
            section_heading=heading,
            section_content_preview=preview,
            chapter_title=doc.title,
        )

        if narrative:
            narratives[heading] = narrative
            print(f"✅ ({len(narrative.split())} palabras)")
        else:
            print("⚠️ Sin respuesta, saltando")

        # Guardar caché después de cada llamada exitosa
        if cache and narrative:
            cache.write_text(json.dumps(narratives, ensure_ascii=False, indent=2))

        # Rate limiting
        if i < total:
            time.sleep(delay)

    return narratives


if __name__ == '__main__':
    md_path = sys.argv[1] if len(sys.argv) > 1 else \
        '/mnt/user-data/uploads/PC-14_1_Navegación_Terrestre_sin_Instrumentos.md'

    print("=" * 60)
    print("GENERADOR DE NARRATIVAS — Proyecto Cassandra")
    print("=" * 60)

    parser = CassandraParser(md_path)
    doc = parser.parse()
    print(f"\n📖 Documento: {doc.title}")
    print(f"   Secciones elegibles: {sum(1 for s in doc.sections if s['level'] in [2,3])}")

    chapter_id = doc.yaml_meta.get('id', Path(md_path).stem)
    cache_file = f'/home/claude/cassandra/output/{chapter_id}_narratives.json'

    # Generar solo las primeras 3 secciones como demo
    demo_sections = [s for s in doc.sections if s['level'] in [2, 3]][:3]

    print(f"\n🧪 Modo demo: procesando {len(demo_sections)} secciones")
    narratives = {}

    for i, section in enumerate(demo_sections, 1):
        heading = section['heading']
        preview = extract_section_preview(section['content_blocks'])
        print(f"\n[{i}] {heading[:60]}")
        narrative = generate_narrative(
            section_heading=heading,
            section_content_preview=preview,
            chapter_title=doc.title,
        )
        if narrative:
            narratives[heading] = narrative
            print(f"Preview: {narrative[:150]}...")
        else:
            print("Sin respuesta de API")
        if i < len(demo_sections):
            time.sleep(1)

    # Guardar narrativas generadas
    out_path = Path(cache_file)
    out_path.write_text(json.dumps(narratives, ensure_ascii=False, indent=2))
    print(f"\n✅ Narrativas guardadas: {out_path}")
    print(f"   Total generadas: {len(narratives)}")
