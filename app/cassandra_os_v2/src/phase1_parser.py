"""
FASE 1 — Parser y Limpiador de Notas Obsidian (Proyecto Cassandra)
Transforma un .md de Obsidian en una estructura Python limpia lista para editorial.
"""

import re
import json
import yaml
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class MermaidDiagram:
    id: str
    raw: str
    context: str  # El callout tipo que lo contenía
    placeholder: str  # Lo que reemplaza en el texto


@dataclass
class ImagePrompt:
    id: str
    section: str
    reason: str
    prompt: str
    criticality: str  # 🔴 Vital / 🟡 Alta
    placeholder: str


@dataclass
class CalloutBlock:
    type: str       # danger, warning, note, tip, quote, abstract, example, info
    title: str
    content: str
    raw: str


@dataclass
class ParsedDocument:
    yaml_meta: dict
    title: str
    subtitle: str
    epigraph: str
    sections: list   # Lista de dicts con {heading, level, content_blocks}
    mermaid_diagrams: list
    image_prompts: list
    wikilinks: list
    stats: dict


class CassandraParser:
    """Parser especializado para notas Obsidian del Proyecto Cassandra."""

    CALLOUT_PATTERN = re.compile(
        r'((?:^>.*\n?)+)',
        re.MULTILINE
    )

    MERMAID_IN_CALLOUT = re.compile(
        r'```mermaid\n(.*?)```',
        re.DOTALL
    )

    MERMAID_RAW = re.compile(
        r'```mermaid\n(.*?)```',
        re.DOTALL
    )

    WIKILINK = re.compile(r'\[\[([^\]]+)\]\]')

    IMG_PROMPT_PATTERN = re.compile(
        r'\[!example\].*?🖼️\s*(IMG-\d+)[^\n]*\n(.*?)(?=\n> \[!|\n##|\Z)',
        re.DOTALL
    )

    def __init__(self, filepath: str):
        self.filepath = Path(filepath)
        self.raw = self.filepath.read_text(encoding='utf-8')
        self._mermaid_counter = 0
        self._img_counter = 0

    def parse(self) -> ParsedDocument:
        text = self.raw

        # --- YAML: manejar el doble bloque --- de Cassandra ---
        yaml_meta = self._extract_yaml(text)
        body = self._strip_yaml(text)

        # Extraer diagramas Mermaid y reemplazar con placeholders
        body, mermaid_diagrams = self._extract_mermaid(body)

        # Extraer prompts de imagen
        image_prompts = self._extract_image_prompts(body)

        # Extraer wikilinks (para registro, no eliminar)
        wikilinks = self._extract_wikilinks(body)

        # Extraer epígrafe (primer [!quote])
        epigraph, body = self._extract_epigraph(body)

        # Parsear secciones con sus bloques
        sections = self._parse_sections(body)

        # Metadata derivada
        title = yaml_meta.get('titulo', self._extract_title_from_body(body))
        subtitle = yaml_meta.get('subtitulo', '')

        stats = {
            'total_chars': len(self.raw),
            'mermaid_diagrams': len(mermaid_diagrams),
            'image_prompts': len(image_prompts),
            'wikilinks': len(wikilinks),
            'sections': len(sections),
        }

        return ParsedDocument(
            yaml_meta=yaml_meta,
            title=title,
            subtitle=subtitle,
            epigraph=epigraph,
            sections=sections,
            mermaid_diagrams=mermaid_diagrams,
            image_prompts=image_prompts,
            wikilinks=wikilinks,
            stats=stats
        )

    def _extract_yaml(self, text: str) -> dict:
        """Extrae el YAML frontal, maneja el doble --- de Cassandra."""
        # Buscar el primer bloque ---...---
        match = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
        if not match:
            return {}
        try:
            return yaml.safe_load(match.group(1)) or {}
        except yaml.YAMLError:
            # Si falla, intentar extraer campos clave manualmente
            meta = {}
            for line in match.group(1).split('\n'):
                if ':' in line and not line.startswith(' '):
                    k, _, v = line.partition(':')
                    meta[k.strip()] = v.strip().strip('"')
            return meta

    def _strip_yaml(self, text: str) -> str:
        """Elimina todos los bloques YAML frontales (incluyendo el doble ---)."""
        # Eliminar primer bloque YAML
        text = re.sub(r'^---\n.*?\n---\n', '', text, count=1, flags=re.DOTALL)
        # Eliminar segundo --- suelto si existe (el bug del doble YAML)
        text = re.sub(r'^---\n', '', text, count=1)
        return text.strip()

    def _extract_mermaid(self, text: str):
        """Extrae diagramas Mermaid, los reemplaza con placeholders."""
        diagrams = []

        def replacer(match):
            self._mermaid_counter += 1
            diagram_id = f"MERMAID_{self._mermaid_counter:02d}"
            raw_mermaid = match.group(1).strip()

            # Detectar el contexto: ¿está dentro de un callout?
            context = 'standalone'
            start = match.start()
            preceding = text[max(0, start-200):start]
            if '> [!note]' in preceding or '> [!info]' in preceding:
                context = 'callout_note'
            elif '> [!abstract]' in preceding:
                context = 'callout_abstract'

            placeholder = f"{{{{MERMAID:{diagram_id}}}}}"
            diagrams.append(MermaidDiagram(
                id=diagram_id,
                raw=raw_mermaid,
                context=context,
                placeholder=placeholder
            ))
            return placeholder

        new_text = re.sub(r'```mermaid\n(.*?)```', replacer, text, flags=re.DOTALL)
        return new_text, diagrams

    def _extract_image_prompts(self, text: str) -> list:
        """Extrae todos los bloques [!example] con prompts de imagen."""
        prompts = []
        # Patrón flexible para bloques de imagen en callouts
        pattern = re.compile(
            r'\[!example\][^\n]*?🖼️\s*(IMG-\d+)[^\n]*\n'
            r'((?:>.*\n?)*)',
            re.MULTILINE
        )
        for match in pattern.finditer(text):
            img_id = match.group(1)
            block_content = match.group(2)
            # Limpiar prefijos >
            content = re.sub(r'^>\s?', '', block_content, flags=re.MULTILINE).strip()

            reason = ''
            prompt = ''
            criticality = '🟡 Alta'

            for line in content.split('\n'):
                if line.startswith('**Razón operativa:**'):
                    reason = line.replace('**Razón operativa:**', '').strip()
                elif line.startswith('**Prompt Midjourney / DALL-E:**'):
                    prompt = line.replace('**Prompt Midjourney / DALL-E:**', '').strip()
                elif line.startswith('**Criticidad:**'):
                    criticality = line.replace('**Criticidad:**', '').strip()
                elif prompt and not line.startswith('**'):
                    prompt += ' ' + line.strip()

            prompts.append(ImagePrompt(
                id=img_id,
                section='',
                reason=reason,
                prompt=prompt.strip('"').strip(),
                criticality=criticality,
                placeholder=f"{{{{IMAGE:{img_id}}}}}"
            ))
        return prompts

    def _extract_wikilinks(self, text: str) -> list:
        return list(set(self.WIKILINK.findall(text)))

    def _extract_epigraph(self, text: str):
        """Extrae el primer bloque [!quote] como epígrafe del capítulo."""
        pattern = re.compile(
            r'(> \[!quote\][^\n]*\n(?:>.*\n?)*)',
            re.MULTILINE
        )
        match = pattern.search(text)
        if match:
            raw_quote = match.group(1)
            # Limpiar para extraer solo el texto
            lines = [re.sub(r'^>\s?', '', l) for l in raw_quote.split('\n')]
            epigraph = '\n'.join(l for l in lines if l and not l.startswith('[!quote]')).strip()
            # Remover del texto principal
            text = text[:match.start()] + text[match.end():]
            return epigraph, text
        return '', text

    def _extract_title_from_body(self, text: str) -> str:
        match = re.search(r'^#\s+(.+)$', text, re.MULTILINE)
        return match.group(1).strip() if match else 'Sin título'

    def _parse_sections(self, text: str) -> list:
        """
        Divide el documento en secciones por headings H2/H3.
        Cada sección tiene: heading, level, content_blocks (lista de callouts y párrafos)
        """
        sections = []
        # Split por headings
        heading_pattern = re.compile(r'^(#{1,4})\s+(.+)$', re.MULTILINE)
        boundaries = [(m.start(), m.group(1), m.group(2))
                      for m in heading_pattern.finditer(text)]

        if not boundaries:
            sections.append({
                'heading': '',
                'level': 0,
                'raw_content': text,
                'content_blocks': self._parse_content_blocks(text)
            })
            return sections

        # Agregar el contenido antes del primer heading
        if boundaries[0][0] > 0:
            intro = text[:boundaries[0][0]].strip()
            if intro:
                sections.append({
                    'heading': 'Introducción',
                    'level': 0,
                    'raw_content': intro,
                    'content_blocks': self._parse_content_blocks(intro)
                })

        for i, (start, hashes, heading_text) in enumerate(boundaries):
            end = boundaries[i+1][0] if i+1 < len(boundaries) else len(text)
            # El contenido empieza después del heading
            heading_line_end = text.index('\n', start) + 1
            content = text[heading_line_end:end].strip()

            sections.append({
                'heading': heading_text.strip(),
                'level': len(hashes),
                'raw_content': content,
                'content_blocks': self._parse_content_blocks(content)
            })

        return sections

    def _parse_content_blocks(self, text: str) -> list:
        """
        Divide el contenido en bloques: callouts, párrafos, tablas, código, placeholders.
        """
        blocks = []
        lines = text.split('\n')
        current_block = []
        current_type = 'paragraph'

        i = 0
        while i < len(lines):
            line = lines[i]

            # Detectar inicio de callout
            callout_match = re.match(r'^>\s*\[!(\w+)\](.*)$', line)
            if callout_match:
                # Guardar bloque anterior
                if current_block:
                    content = '\n'.join(current_block).strip()
                    if content:
                        blocks.append({'type': current_type, 'content': content})
                    current_block = []

                callout_type = callout_match.group(1).lower()
                callout_title = callout_match.group(2).strip()
                callout_lines = [line]
                i += 1
                while i < len(lines) and (lines[i].startswith('>') or lines[i] == ''):
                    if lines[i] == '' and i+1 < len(lines) and not lines[i+1].startswith('>'):
                        break
                    callout_lines.append(lines[i])
                    i += 1

                raw_callout = '\n'.join(callout_lines)
                # Extraer contenido limpio del callout
                clean_lines = []
                for cl in callout_lines[1:]:
                    clean_lines.append(re.sub(r'^>\s?', '', cl))
                clean_content = '\n'.join(clean_lines).strip()

                blocks.append({
                    'type': 'callout',
                    'callout_type': callout_type,
                    'title': callout_title,
                    'content': clean_content,
                    'raw': raw_callout
                })
                current_type = 'paragraph'
                continue

            # Detectar tablas
            elif line.startswith('|'):
                if current_type != 'table':
                    if current_block:
                        content = '\n'.join(current_block).strip()
                        if content:
                            blocks.append({'type': current_type, 'content': content})
                    current_block = [line]
                    current_type = 'table'
                else:
                    current_block.append(line)

            # Detectar bloques de código
            elif line.startswith('```'):
                if current_block:
                    content = '\n'.join(current_block).strip()
                    if content:
                        blocks.append({'type': current_type, 'content': content})
                code_lines = [line]
                i += 1
                while i < len(lines) and not lines[i].startswith('```'):
                    code_lines.append(lines[i])
                    i += 1
                if i < len(lines):
                    code_lines.append(lines[i])
                blocks.append({'type': 'code', 'content': '\n'.join(code_lines)})
                current_block = []
                current_type = 'paragraph'

            # Detectar placeholders Mermaid/Imagen
            elif '{{MERMAID:' in line or '{{IMAGE:' in line:
                if current_block:
                    content = '\n'.join(current_block).strip()
                    if content:
                        blocks.append({'type': current_type, 'content': content})
                    current_block = []
                ptype = 'mermaid_placeholder' if '{{MERMAID:' in line else 'image_placeholder'
                blocks.append({'type': ptype, 'content': line.strip()})
                current_type = 'paragraph'

            # Párrafo normal
            else:
                if current_type == 'table' and not line.startswith('|'):
                    content = '\n'.join(current_block).strip()
                    if content:
                        blocks.append({'type': 'table', 'content': content})
                    current_block = [line]
                    current_type = 'paragraph'
                else:
                    current_block.append(line)

            i += 1

        # Guardar último bloque
        if current_block:
            content = '\n'.join(current_block).strip()
            if content:
                blocks.append({'type': current_type, 'content': content})

        return blocks


if __name__ == '__main__':
    parser = CassandraParser('/mnt/user-data/uploads/PC-14_1_Navegación_Terrestre_sin_Instrumentos.md')
    doc = parser.parse()
    print(f"✅ Documento parseado: {doc.title}")
    print(f"   Secciones: {doc.stats['sections']}")
    print(f"   Diagramas Mermaid: {doc.stats['mermaid_diagrams']}")
    print(f"   Prompts de imagen: {doc.stats['image_prompts']}")
    print(f"   Wikilinks: {doc.stats['wikilinks']}")
    print(f"   Epígrafe: {doc.epigraph[:80]}..." if doc.epigraph else "   Sin epígrafe")

    # Exportar estructura para verificación
    output = {
        'title': doc.title,
        'subtitle': doc.subtitle,
        'stats': doc.stats,
        'epigraph': doc.epigraph,
        'mermaid_diagrams': [{'id': d.id, 'raw_preview': d.raw[:80]} for d in doc.mermaid_diagrams],
        'image_prompts': [{'id': p.id, 'criticality': p.criticality, 'reason': p.reason} for p in doc.image_prompts],
        'section_headings': [{'heading': s['heading'], 'level': s['level'], 'blocks': len(s['content_blocks'])} for s in doc.sections],
    }
    Path('/home/claude/cassandra/output/parse_report.json').write_text(
        json.dumps(output, ensure_ascii=False, indent=2), encoding='utf-8'
    )
    print("\n📄 Reporte exportado: parse_report.json")
