# ARQUITECTURA — CASSANDRA OS

## 1. Propósito

Este documento define la arquitectura técnica y lógica de Cassandra OS.

Su objetivo es proporcionar a desarrolladores humanos y sistemas de inteligencia artificial una descripción inequívoca de cómo deben relacionarse:

* aplicación;
* conocimiento;
* documentos;
* índices;
* procesamiento;
* consulta;
* presentación.

---

# 2. Estructura principal

El repositorio se divide conceptualmente en:

```text
Manual Cassandra/
│
├── app/
│
├── base_conocimiento/
│
├── ARQUITECTURA.md
├── MODELO_DATOS.md
├── INTERFACES.md
├── VISION.md
└── readme.md
```

---

# 3. Capa de aplicación

La carpeta:

```text
app/
```

contiene el software de Cassandra.

La aplicación es responsable de:

* inicialización;
* configuración;
* lectura del corpus;
* indexación;
* búsqueda;
* recuperación;
* navegación;
* presentación;
* procesamiento;
* interacción con modelos de IA cuando corresponda.

La aplicación no debe convertirse en el almacenamiento principal del conocimiento.

---

# 4. Capa de conocimiento

La carpeta:

```text
base_conocimiento/
```

contiene el corpus documental.

Actualmente se organiza en categorías como:

```text
AP/
Assets/
Documentos_varios/
Indices/
Kir/
Notas Atómicas/
NPE/
NTA/
NTAGs/
NTR/
Prompts/
Protocolos/
Reportes/
```

Estas categorías deben tratarse como componentes del corpus y no simplemente como carpetas arbitrarias.

---

# 5. Capa de ingestión

La ingestión es el proceso mediante el cual Cassandra descubre el contenido disponible.

Debe poder:

1. recorrer directorios;
2. identificar archivos;
3. reconocer extensiones;
4. extraer texto;
5. identificar metadatos;
6. generar identificadores;
7. registrar rutas;
8. clasificar documentos;
9. detectar relaciones.

El proceso debe ser reproducible.

---

# 6. Identificación documental

Cada documento debería poseer un identificador interno estable.

Conceptualmente:

```text
DOCUMENTO
    │
    ├── ID
    ├── título
    ├── ruta
    ├── categoría
    ├── extensión
    ├── tamaño
    ├── fecha
    ├── contenido
    └── metadatos
```

El identificador debe permitir diferenciar documentos incluso cuando tengan títulos similares.

---

# 7. Indexación

Cassandra debe mantener índices derivados del corpus.

Los índices pueden incluir:

* índice documental;
* índice por módulo;
* índice por categoría;
* índice por palabras;
* índice semántico;
* índice de relaciones;
* índice de metadatos.

Los índices son derivados.

Por tanto:

```text
Fuente → Documento → Índice
```

y no:

```text
Índice → Fuente
```

El índice nunca debe considerarse superior al documento original.

---

# 8. Recuperación

El motor de recuperación debe poder realizar búsquedas por diferentes criterios.

### Búsqueda textual

Coincidencias exactas o aproximadas.

### Búsqueda semántica

Recuperación por significado.

### Búsqueda estructural

Recuperación por:

* módulo;
* categoría;
* protocolo;
* índice;
* tipo documental.

### Búsqueda híbrida

Combinación de los métodos anteriores.

---

# 9. Contextualización

Una coincidencia no debe considerarse automáticamente una respuesta.

El sistema debe recuperar contexto suficiente.

Conceptualmente:

```text
Consulta
   ↓
Coincidencias
   ↓
Documentos relevantes
   ↓
Fragmentos relevantes
   ↓
Contexto
   ↓
Respuesta
```

La aplicación debe evitar responder únicamente con fragmentos aislados cuando el contexto sea necesario para interpretar correctamente la información.

---

# 10. Trazabilidad

Toda recuperación debe conservar:

```text
document_id
ruta
título
categoría
fragmento
posición
```

Cuando exista procesamiento mediante IA también debería conservarse:

```text
modelo
fecha
consulta
fuentes utilizadas
```

---

# 11. Procesamiento mediante IA

La IA debe operar sobre información recuperada.

La arquitectura recomendada es:

```text
Usuario
   ↓
Consulta
   ↓
Recuperación
   ↓
Selección de evidencia
   ↓
Contexto
   ↓
Modelo IA
   ↓
Respuesta
   ↓
Fuentes
```

No se recomienda:

```text
Usuario
   ↓
Modelo IA
   ↓
Respuesta
```

cuando la consulta requiere información específica del corpus.

---

# 12. Principio RAG

Cassandra puede utilizar una arquitectura de recuperación aumentada por generación.

El flujo conceptual es:

```text
QUERY
  ↓
RETRIEVAL
  ↓
RANKING
  ↓
CONTEXT
  ↓
GENERATION
  ↓
CITATIONS
```

La recuperación debe preceder a la generación.

---

# 13. Integridad del corpus

La aplicación no debe modificar silenciosamente:

```text
base_conocimiento/
```

Las operaciones de procesamiento deberán generar archivos derivados en ubicaciones separadas.

Ejemplos:

```text
data/
index/
cache/
embeddings/
reports/
```

según la implementación concreta.

---

# 14. Actualización

Cuando se incorpore información nueva:

```text
Nuevo documento
       ↓
Detección
       ↓
Extracción
       ↓
Identificación
       ↓
Indexación
       ↓
Disponibilidad para consulta
```

El sistema debe evitar reconstrucciones innecesarias cuando solamente se haya añadido o modificado una pequeña parte del corpus.

---

# 15. Validación

Toda modificación importante debe comprobar:

* que la aplicación inicia;
* que el corpus puede ser leído;
* que los documentos son detectados;
* que las búsquedas funcionan;
* que las rutas son correctas;
* que las fuentes pueden recuperarse;
* que no se destruyeron documentos;
* que los índices son coherentes.

---

# 16. Regla para agentes de IA

Un agente de programación que trabaje sobre Cassandra debe:

1. inspeccionar primero el repositorio;
2. leer esta arquitectura;
3. leer `VISION.md`;
4. leer `MODELO_DATOS.md`;
5. leer `INTERFACES.md`;
6. analizar la aplicación existente;
7. analizar el corpus;
8. identificar funcionalidades existentes;
9. identificar funcionalidades faltantes;
10. proponer cambios;
11. implementar;
12. probar;
13. documentar.

Está prohibido asumir que una funcionalidad existe simplemente porque existe un nombre de archivo relacionado.

---

# 17. Regla de mínima intervención

Cuando una funcionalidad ya funciona, debe conservarse.

Los agentes deben preferir:

```text
extender
```

antes que:

```text
reescribir
```

y:

```text
integrar
```

antes que:

```text
duplicar
```

---

# 18. Estado actual

La aplicación existente constituye una implementación parcial.

No debe interpretarse como la arquitectura definitiva.

El objetivo del desarrollo posterior será transformar la implementación actual en un sistema completo capaz de utilizar progresivamente todo el corpus disponible.
