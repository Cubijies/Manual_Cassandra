# MODELO DE DATOS — CASSANDRA OS

## 1. Objetivo

Este documento define las entidades lógicas que componen Cassandra OS.

El modelo debe permitir representar el conocimiento documental sin perder:

* identidad;
* origen;
* ubicación;
* categoría;
* contexto;
* relaciones;
* trazabilidad.

---

# 2. Entidad DOCUMENTO

Un documento representa una unidad física o lógica del corpus.

Campos conceptuales:

```text
document_id
title
path
category
extension
content
size
modified_at
hash
metadata
```

---

# 3. Identificador

Cada documento debe disponer de un identificador estable.

Ejemplo conceptual:

```text
DOC-000001
```

El identificador no debe depender exclusivamente del título.

---

# 4. Categoría

Una categoría representa una clasificación del corpus.

Ejemplos actuales:

```text
AP
Assets
Documentos_varios
Indices
Kir
Notas Atómicas
NPE
NTA
NTAGs
NTR
Prompts
Protocolos
Reportes
```

La categoría debe conservar la relación con la ubicación original.

---

# 5. MÓDULO

Un módulo representa un conjunto coherente de documentos relacionados con una determinada función, tema o componente del sistema.

Conceptualmente:

```text
Módulo
 ├── identificación
 ├── descripción
 ├── documentos
 ├── relaciones
 ├── estado
 └── metadatos
```

---

# 6. FUENTE

Una fuente representa el origen documental de una afirmación o información.

Puede ser:

* documento;
* capítulo;
* protocolo;
* nota;
* índice;
* archivo externo incorporado al corpus.

La fuente debe conservarse siempre que una respuesta dependa de ella.

---

# 7. FRAGMENTO

Un fragmento representa una parte recuperable de un documento.

Campos conceptuales:

```text
chunk_id
document_id
text
start
end
heading
position
```

Un fragmento debe mantener referencia al documento padre.

---

# 8. RELACIÓN

Una relación conecta dos entidades.

Ejemplos:

```text
DOCUMENTO → pertenece_a → MÓDULO
DOCUMENTO → relacionado_con → DOCUMENTO
NOTA → desarrolla → CONCEPTO
PROTOCOLO → complementa → PROTOCOLO
ÍNDICE → referencia → DOCUMENTO
```

Las relaciones deben poder almacenarse independientemente del texto original.

---

# 9. ÍNDICE

Un índice es una estructura derivada que facilita la recuperación.

Tipos posibles:

```text
Índice documental
Índice textual
Índice semántico
Índice de categorías
Índice de relaciones
Índice de metadatos
```

Los índices pueden reconstruirse.

El corpus original no.

---

# 10. PROMPT

Un prompt representa una instrucción reutilizable para un sistema de IA.

Debe poder contener:

```text
prompt_id
title
purpose
content
category
source
version
```

Los prompts son conocimiento operativo, pero no deben confundirse con documentos fuente de contenido factual.

---

# 11. PROTOCOLO

Un protocolo representa un procedimiento estructurado.

Puede contener:

```text
protocol_id
title
purpose
scope
steps
requirements
warnings
sources
```

Los protocolos deben conservar su relación con los documentos originales.

---

# 12. REPORTE

Un reporte representa un resultado derivado de un proceso de análisis.

Debe distinguirse entre:

```text
FUENTE
```

y:

```text
RESULTADO DERIVADO
```

Un reporte nunca debe sobrescribir la fuente que lo originó.

---

# 13. NOTA ATÓMICA

Una nota atómica representa una unidad conceptual relativamente independiente.

Puede contener:

```text
note_id
title
concept
content
references
relations
tags
```

Una nota atómica puede relacionarse con múltiples documentos.

---

# 14. METADATOS

Los metadatos describen una entidad sin constituir necesariamente su contenido principal.

Ejemplos:

```text
created_at
modified_at
author
category
tags
source
version
status
hash
```

---

# 15. ESTADOS

Los documentos o módulos pueden tener estados como:

```text
nuevo
procesado
indexado
revisado
validado
obsoleto
pendiente
```

Los estados deben ser explícitos.

---

# 16. Integridad

Una entidad derivada nunca debe sustituir silenciosamente a la entidad fuente.

La relación correcta es:

```text
FUENTE
  ↓
PROCESAMIENTO
  ↓
ENTIDAD DERIVADA
```

Ejemplo:

```text
Documento Markdown
       ↓
Extracción
       ↓
Chunks
       ↓
Embeddings
       ↓
Índice semántico
```

---

# 17. Pregunta-respuesta

Cuando Cassandra responda una pregunta, la estructura lógica debe ser:

```text
QUESTION
   ↓
RETRIEVAL
   ↓
EVIDENCE
   ↓
ANSWER
   ↓
SOURCES
```

La evidencia debe estar separada conceptualmente de la respuesta generada.

---

# 18. Ausencia de evidencia

El modelo debe permitir representar:

```text
NOT_FOUND
```

cuando no exista información suficiente.

También:

```text
AMBIGUOUS
```

cuando existan varias interpretaciones.

Y:

```text
CONFLICTING
```

cuando existan fuentes contradictorias.

---

# 19. Versionamiento

Los cambios importantes deben conservar:

```text
version
modified_at
source
change_type
```

cuando sea necesario.

La modificación de la aplicación no debe modificar retroactivamente el significado de las fuentes históricas.

---

# 20. Principio general

El modelo de datos debe permitir responder:

> ¿Qué es esta información, de dónde proviene, dónde está almacenada, con qué está relacionada y cómo fue utilizada?

Si el sistema no puede responder estas preguntas, la estructura de datos está incompleta.
