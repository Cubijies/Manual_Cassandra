# SPEC_CASSANDRA_OS_V2

## 0. Decisión arquitectónica

Cassandra OS v2 no será una continuación parcheada de la app anterior. Será una reconstrucción limpia de la app, reutilizando:

- el contenido Cassandra ya desarrollado;
- las notas KIR consolidadas;
- la lógica operativa de SIRMA;
- las lecciones aprendidas del prototipo anterior.

La versión anterior queda como prototipo de aprendizaje y referencia, no como base final.

---

## 1. Propósito

Cassandra OS es un sistema operativo civil de resiliencia para:

1. responder a crisis inmediatas;
2. consultar conocimiento técnico offline;
3. imprimir tarjetas y fieldbooks;
4. entrenar habilidades;
5. registrar incidentes y decisiones;
6. reconstruir sistemas alimentarios, sanitarios y comunitarios;
7. enseñar a nuevas generaciones;
8. asistir con IA online u offline sin depender de ella.

---

## 2. Principios rectores

### 2.1 Offline primero

La app debe funcionar sin internet.

Debe poder abrir:

- KIR;
- rutas de crisis;
- notas Markdown;
- tarjetas regionales;
- fieldbook;
- tablas críticas.

La IA es opcional. La app no debe depender de IA para ejecutar crisis.

### 2.2 Crisis antes que biblioteca

La pantalla inicial debe priorizar acción inmediata, no lectura académica.

Orden de prioridad:

1. Modo Crisis.
2. KIR.
3. Rutas operativas.
4. Fieldbook.
5. Biblioteca.
6. Entrenamiento.
7. Permacultura.
8. Academia.
9. IA.

### 2.3 Datos separados del código

No hardcodear notas largas dentro de `app.js`.

El contenido vive en:

```text
content/**/*.md
```

Los catálogos viven en:

```text
data/*.json
```

La app solo interpreta datos.

### 2.4 Rutas limpias

Prohibido usar nombres contaminados con Markdown o URLs.

Correcto:

```text
content/kir/KIR-02.md
content/protocols/PC-2.5.md
```

Incorrecto:

```text
KIR-02__[Refugio-Inmediato.md](http://Refugio-Inmediato.md)
```

### 2.5 Doctrina Alfa/Beta/Gamma

Cada protocolo crítico debe poder degradarse:

- Alfa: herramientas modernas o pre-colapso.
- Beta: tecnología rústica.
- Gamma: cuerpo, sentidos, naturaleza, improvisación.

### 2.6 Ecuador estricto

Toda ruta crítica debe contemplar:

- Costa;
- Sierra/Páramo;
- Amazonía.

---

## 3. Estructura de carpetas

```text
cassandra_os_v2/
│
├── index.html
├── styles.css
├── app.js
├── sw.js
├── manifest.webmanifest
├── icon.svg
│
├── data/
│   ├── notes.json
│   ├── situations.json
│   ├── routes.json
│   ├── roles.json
│   ├── biomes.json
│   ├── printpacks.json
│   ├── training.json
│   ├── curriculum.json
│   └── ai_profiles.json
│
├── content/
│   ├── kir/
│   ├── crisis/
│   ├── protocols/
│   ├── fieldbook/
│   ├── reference/
│   ├── permaculture/
│   └── academy/
│
├── tools/
│   ├── build_kir_content.ps1
│   ├── build_notes_manifest.ps1
│   ├── validate_content.ps1
│   └── export_printpacks.ps1
│
└── reports/
    ├── build_report.md
    ├── validation_report.md
    └── missing_content.md
```

---

## 4. Módulos funcionales

### 4.1 Modo Crisis

Pantalla principal con botones grandes:

```text
💧 Agua
🏠 Refugio / Frío
🩸 Heridos
🔥 Fuego
🧭 Perdido
🛡 Amenaza humana
📡 Señalizar
🌊 Desastre
```

Cada botón abre una situación y/o ruta.

### 4.2 KIR

Contiene KIR-00 a KIR-08.

Cada KIR debe tener:

- vista rápida;
- vista completa;
- botón de iniciar ruta si aplica;
- botón imprimir;
- enlaces a protocolos largos.

### 4.3 Rutas operativas estilo SIRMA

Cada ruta debe tener:

- código;
- título;
- tiempo máximo de decisión;
- severidad;
- roles;
- pasos;
- registros mínimos;
- escalamientos;
- condiciones de cierre;
- reporte imprimible.

### 4.4 Biblioteca

Lector Markdown offline.

Funciones:

- búsqueda;
- filtros por tipo;
- filtros por modo;
- favoritos;
- enlaces relacionados.

### 4.5 Fieldbook

Versión compacta para campo:

- modo crisis;
- KIR resumidos;
- tablas críticas;
- tarjetas por bioma.

### 4.6 Impresión

Generador de:

- tarjetas KIR;
- tarjetas regionales;
- rutas de crisis;
- reportes;
- fieldbook;
- tablas críticas.

### 4.7 Entrenamiento

Plan de entrenamiento:

- 30 días;
- 90 días;
- anual;
- simulacros;
- evaluación de habilidades.

### 4.8 Permacultura

Módulo posterior para:

- diagnóstico de sitio;
- agua;
- suelo;
- zonas;
- cultivos;
- animales;
- conservación;
- comunidad.

### 4.9 Academia

Sistema de enseñanza:

- Nivel 0: instinto;
- Nivel 1: sobreviviente;
- Nivel 2: campamento;
- Nivel 3: productor;
- Nivel 4: técnico;
- Nivel 5: instructor.

### 4.10 IA

Dos modos:

1. Online opcional: Groq/Gemini/OpenRouter.
2. Offline futuro: Ollama/llama.cpp + RAG local.

La IA debe:

- recibir contexto de nota/ruta abierta;
- citar fuente Cassandra;
- no inventar;
- preguntar bioma y recursos si faltan;
- responder distinto en modo crisis, instructor, técnico o permacultura.

---

## 5. MVP Cassandra OS v2

La primera versión funcional debe incluir solo:

1. Home con Modo Crisis.
2. KIR-00 a KIR-08.
3. Lector Markdown real.
4. 3 rutas iniciales:
   - Agua segura.
   - Refugio/frío.
   - ABCDE/heridos.
5. Impresión básica.
6. Offline mediante service worker.

No incluir todavía:

- IA;
- permacultura;
- academia completa;
- migración total de 500 notas;
- inventarios complejos.

---

## 6. Rutas iniciales del MVP

### 6.1 ROUTE-KIR-01-WATER

Para sed, agua insegura, fuente dudosa.

### 6.2 ROUTE-KIR-02-SHELTER-COLD

Para frío, viento, humedad, hipotermia, necesidad de refugio.

### 6.3 ROUTE-KIR-05-ABCDE

Para heridas, hemorragia, shock, fracturas, quemaduras.

---

## 7. Criterio de éxito del MVP

La app será aceptable cuando:

1. abra en localhost;
2. funcione offline;
3. muestre contenido real de KIR;
4. permita iniciar una ruta de crisis;
5. bloquee cierre hasta completar pasos críticos;
6. genere reporte imprimible;
7. no dependa de internet;
8. no tenga rutas contaminadas;
9. no use wrappers en lugar de contenido real.

---

## 8. Filosofía de interfaz

La UI debe ser:

- oscura;
- alto contraste;
- botones grandes;
- usable con manos frías o estrés;
- texto claro;
- sin animaciones innecesarias;
- imprimible;
- rápida.

Inspiración: SIRMA para operación. Cassandra para doctrina.

---

## 9. Regla de desarrollo

Cada fase se ejecuta por separado.

No avanzar a la siguiente fase hasta validar la anterior.

Orden:

1. Crear estructura v2.
2. Migrar KIR.
3. Crear datos JSON básicos.
4. Crear app mínima.
5. Crear rutas.
6. Crear impresión.
7. Validar offline.
8. Migrar biblioteca extendida.
9. Añadir IA.
10. Añadir permacultura y academia.
