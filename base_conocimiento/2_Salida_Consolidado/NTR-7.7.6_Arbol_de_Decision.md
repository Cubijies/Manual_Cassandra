---
id: NTR-7.7.6
titulo: Árbol de Decisión — ¿Se come o no se come?
subtitulo: "Un camino. Tres preguntas. Una respuesta que salva vidas."
tipo: Nota Técnica de Referencia
estado: Validado
version: 4.2-Piedra_Rosetta
fecha_creacion: 2026-06-07
fecha_modificacion: 2026-06-07
autor: Proyecto Cassandra
capa: 3
capitulo: 7
jerarquia: Derivado
padre: "PC-7.7 Control Sanitario Pre-Mortem y Post-Mortem"
tags:
  - arbol de decision
  - flujo sanitario
  - checklist
  - bolsillo
categorias:
  - Faenamiento y Carnicería
  - Referencia Rápida
alias:
  - Árbol Sanitario
  - Decisión de Consumo
tema_principal: Árbol de decisión visual, binario y secuencial para determinar si una canal animal es apta para consumo humano, apta condicional o debe decomisarse
temas_secundarios:
  - Versión para analfabeto funcional (iconos)
  - Lámina de bolsillo para fijar en la mesa de inspección
nivel: Operativo
criticidad: Alta
complejidad: Baja
dificultad: Baja
tiempo_lectura: 2 minutos
tiempo_ejecucion: 30-60 segundos por decisión
contexto: Post-colapso sistémico — cualquier persona debe poder determinar la aptitud de una canal sin conocimiento veterinario previo
objetivo: Proporcionar un flujo de decisión claro, binario y visual que cualquier miembro de la comunidad pueda seguir para determinar si una canal es apta para consumo
aplicacion: Adjuntar a la mesa de inspección. Usar en cada animal faenado. No saltar pasos.
requisitos_previos:
  - Haber completado la inspección antemortem y post-mortem (ganglios, vísceras, pruebas)
herramientas: Ninguna (es una lámina de referencia)
conocimientos_previos:
  - Saber las respuestas a las preguntas del árbol (vienen de la inspección física del animal)
salidas_esperadas:
  - Decisión clara e inequívoca: APTO / APTO CONDICIONAL / DECOMISO
indicadores_exito:
  - Toda persona que faeena un animal puede determinar su aptitud siguiendo el árbol
  - No hay ambigüedad en la decisión final
errores_comunes:
  - Saltar pasos por prisa
  - Decidir "a ojo" sin seguir el flujo
  - Confundir "apto condicional" con "apto" (la carne condicional requiere cocción inmediata)
riesgos:
  - Decisión incorrecta por no seguir el árbol paso a paso
mitigaciones:
  - El árbol está diseñado para ser seguido secuencialmente. NO se puede llegar a APTO sin pasar por todas las preguntas
adaptaciones_regionales:
  - El árbol es universal para Ecuador. Las adaptaciones regionales están en las fichas que cada paso referencia
ecuador:
  costa: true
  sierra: true
  amazonia: true
  galapagos: true
conexiones:
  padre: "PC-7.7 Control Sanitario Pre-Mortem y Post-Mortem"
  relacionados:
    - "NTR-7.7.1 Checklist de Inspección Antemortem"
    - "NTR-7.7.2 Tabla de Decisión Decomiso Parcial vs. Total"
    - "NTR-7.7.3 Atlas Visual de Parasitosis"
    - "NPE-7.7.4 Triquinoscopia de Guerrilla"
    - "NPE-7.7.5 Prueba de Cocción para Sospecha de Deterioro"
salidas_editoriales:
  cartillas:
    - Lámina de Bolsillo — Árbol de Decisión Sanitario
  posters:
    - Póster para Mesa de Inspección — ¿Se come o no se come?
indice_tematico:
  animales: true
  salud: true
  carne: true
notas_revision:
  - 2026-06-07: Versión inicial como nodo derivado extraído de PC-7.7 §7.6
auditoria:
  completitud: 100%
  coherencia: Validado
  redundancia: Baja — es el único flujo de decisión consolidado del proyecto
  calidad: Alta
  observaciones: "Nodo derivado por Criterio 2 (Reutilización: sirve como lámina independiente para cualquier faenador, incluso sin leer el protocolo completo)."
---

> [!quote] 🌳 LAS TRES PREGUNTAS
> *"Tres preguntas separan la comida del veneno:*
> *1. ¿El animal estaba sano en pie?*
> *2. ¿Las vísceras están sanas?*
> *3. ¿La carne huele bien al cocerse?*
> *Tres 'sí' y puedes comer. Un 'no' y entierras.*
> *No hay una cuarta pregunta."*

# 🌳 NTR-7.7.6: ÁRBOL DE DECISIÓN — ¿SE COME O NO SE COME?

---

> [!abstract] 🧭 NAVEGACIÓN INTERNA
> - [[#1.0 VERSIÓN VISUAL COMPLETA (Mermaid)]]
> - [[#2.0 VERSIÓN TEXTUAL PASO A PASO]]
> - [[#3.0 LÁMINA DE BOLSILLO — VERSIÓN COMPACTA PARA IMPRIMIR]]
> - [[#4.0 VERSIÓN PARA ANALFABETO FUNCIONAL — ICONOS]]
> - [[#📜 CIERRE DOCTRINAL]]

---

> [!abstract] 🔗 CONEXIONES DEL PROYECTO
>
> **📁 Capítulo padre:**
> [[Capítulo 7 Faenamiento y Aprovechamiento Animal]]
>
> **⬆️ Protocolo padre:**
> [[Plan de Supervivencia Final copia/Protocolos/PC-7.7 Control Sanitario Pre-Mortem y Post-Mortem]]
>
> **📚 Apoyo técnico:**
> - [[NTR-7.7.1 Checklist de Inspección Antemortem]] — Las respuestas a la Pregunta 1 vienen de aquí
> - [[NTR-7.7.2 Tabla de Decisión Decomiso Parcial vs. Total]] — Las respuestas a la Pregunta 2 vienen de aquí
> - [[NTR-7.7.3 Atlas Visual de Parasitosis]] — Consulta si no estás seguro de lo que ves
> - [[NPE-7.7.5 Prueba de Cocción para Sospecha de Deterioro]] — Ejecuta esto en la Pregunta 3

---

## 1.0 VERSIÓN VISUAL COMPLETA

> [!note] 🌳 ÁRBOL DE DECISIÓN SANITARIO
>
> ```mermaid
> flowchart TD
>     INICIO["🐖 ANIMAL FAENADO"] --> PREG1{"PREGUNTA 1:<br/>ANTEMORTEM<br/>¿El animal estaba sano<br/>en pie?"}
>     
>     PREG1 -->|"SÍ"| PREG2{"PREGUNTA 2:<br/>POST-MORTEM<br/>Órganos y ganglios<br/>¿Todo normal?"}
>     PREG1 -->|"NO<br/>Fiebre / Ictericia /<br/>Neurológico /<br/>Postración"| FIN_DT["🚫 DECOMISO TOTAL<br/>Entierro o quema<br/>No consumir NADA"]
>     
>     PREG2 -->|"SÍ: Vísceras y<br/>ganglios normales"| PREG3{"PREGUNTA 3:<br/>PRUEBA DE COCCIÓN<br/>¿Olor normal?"}
>     PREG2 -->|"NO: Un órgano<br/>afectado"| PREG2B{"¿Lesión localizada<br/>en UN SOLO órgano<br/>extirpable?"}
>     PREG2 -->|"NO: Múltiples<br/>órganos o ganglios<br/>en cadenas distintas"| FIN_DT
>     
>     PREG2B -->|"SÍ: Ej: hígado con<br/>fasciola, un ganglio<br/>aumentado"| EXTIRPAR["🔪 EXTIRPAR ÓRGANO<br/>+ 5 cm alrededor<br/>Revisar el resto"]
>     PREG2B -->|"NO: Lesión<br/>diseminada"| FIN_DT
>     
>     EXTIRPAR --> PREG3
>     
>     PREG3 -->|"Normal"| FIN_APTO["✅ APTO<br/>Consumo normal"]
>     PREG3 -->|"Agrio (fermentado)"| FIN_COND["⚠️ APTO CONDICIONAL<br/>Cocción inmediata<br/>No conservar<br/>Consumir en 24 h"]
>     PREG3 -->|"Dulzón / Azufre /<br/>Amoníaco / Medicina"| FIN_DT
> ```
>
> **Nota:** En la versión impresa, colorear:
> - ✅ Verde: APTO
> - ⚠️ Amarillo: APTO CONDICIONAL
> - 🚫 Rojo: DECOMISO TOTAL

---

## 2.0 VERSIÓN TEXTUAL PASO A PASO

> [!note] 📋 INSTRUCCIONES SECUENCIALES
>
> **PASO 1 — ANTEMORTEM: ¿El animal estaba sano en pie?**
>
> Responde SÍ solo si TODAS estas condiciones se cumplen:
> - [ ] Mucosa ocular rosada (no pálida, no amarilla)
> - [ ] Sin fiebre detectable (Gamma: oreja e ijar no están candentes)
> - [ ] Respiración normal (sin esfuerzo, sin boca abierta)
> - [ ] Marcha normal (sin cojera, sin tambaleo)
> - [ ] Sin secreción nasal purulenta o sanguinolenta
> - [ ] Sin signos neurológicos (movimientos circulares, ataxia, parálisis)
> - [ ] Sin postración (se levanta y camina)
>
> > [!danger] 🔴 Si cualquier respuesta es NO → DECOMISO TOTAL. No pasar al paso 2.
>
> **PASO 2 — POST-MORTEM: Órganos y ganglios ¿todo normal?**
>
> Responde SÍ solo si TODAS estas condiciones se cumplen:
> - [ ] Lengua: sin quistes, sin nódulos, sin abscesos
> - [ ] Corazón: sin petequias, sin quistes, pericardio normal
> - [ ] Pulmones: rosados, sin nódulos, sin adherencias, sin abscesos
> - [ ] Hígado: marrón, sin fasciola, sin abscesos, sin quistes, sin color amarillo
> - [ ] Riñones: marrón oscuro, cápsula se desprende, sin quistes
> - [ ] Bazo: tamaño normal, color rojo oscuro (NO negro, NO aumentado)
> - [ ] Ganglios submaxilar, preescapular, prefemoral, ilíaco, renal: normales (gris rosáceo, firmes, sin puntos blancos, sin pus)
>
> **Si algún órgano está afectado:**
> - ¿Es UN SOLO órgano con lesión localizada extirpable?
>   - SÍ → Extirpar órgano + 5 cm alrededor. Continuar al Paso 3.
>   - NO (múltiples órganos o lesión diseminada) → DECOMISO TOTAL.
>
> **PASO 3 — PRUEBA DE COCCIÓN: ¿Olor normal?**
>
> Toma 20 g de la carne más sospechosa. Fríela sin sal ni condimentos. Huele el vapor inmediatamente.
>
> - **Olor a carne cocida normal** → ✅ APTO
> - **Olor agrio (masa fermentada)** → ⚠️ APTO CONDICIONAL: Cocer inmediatamente. No conservar. Consumir en 24 h.
> - **Olor dulzón** → 🚫 DECOMISO TOTAL (toxemia, endotoxinas termoestables)
> - **Olor a azufre (huevo podrido)** → 🚫 DECOMISO TOTAL (Clostridium, botulismo potencial)
> - **Olor amoniacal (orina)** → 🚫 DECOMISO TOTAL (putrefacción avanzada)
> - **Olor a medicina, alquitrán, farmacéutico** → 🚫 DECOMISO TOTAL (residuos de medicamentos)

---

## 3.0 LÁMINA DE BOLSILLO — VERSIÓN COMPACTA PARA IMPRIMIR

> [!example] 📄 LÁMINA DE BOLSILLO (RECORTAR Y PEGAR EN LA MESA DE INSPECCIÓN)
>
> ```
> ╔══════════════════════════════════════════════════════╗
> ║    🌳 ¿SE COME O NO SE COME? — ÁRBOL DE DECISIÓN    ║
> ║              Proyecto Cassandra — NTR-7.7.6          ║
> ╠══════════════════════════════════════════════════════╣
> ║                                                      ║
> ║  🐖 ¿ANIMAL SANO EN PIE?                             ║
> ║  ┌──SÍ─────────────────┐  ┌──NO───────────────────┐ ║
> ║  │  Continúa           │  │  🔴 DECOMISO TOTAL    │ ║
> ║  └─────────────────────┘  └───────────────────────┘ ║
> ║                                                      ║
> ║  ¿VÍSCERAS Y GANGLIOS NORMALES?                      ║
> ║  ┌──SÍ─────────────────┐  ┌──NO ─────────────────┐  ║
> ║  │  Prueba de cocción  │  │  ¿Un solo órgano?    │  ║
> ║  └─────────────────────┘  │  ┌──SÍ──┐ ┌──NO──┐  │  ║
> ║                           │  │Extirp│ │ 🚫DT │  │  ║
> ║                           │  └──────┘ └──────┘  │  ║
> ║                           └──────────────────────┘  ║
> ║                                                      ║
> ║  🔥 PRUEBA DE COCCIÓN (oler el vapor):              ║
> ║  ┌──Normal──────┐ ┌──Agrio──────┐ ┌──Dulzón────┐  ║
> ║  │ ✅ APTO      │ │ ⚠️ Cocción  │ │ 🚫 Azufre  │  ║
> ║  │              │ │   inmediata │ │ 🚫 Amonio  │  ║
> ║  │              │ │   Consumir  │ │ 🚫 Medicina│  ║
> ║  │              │ │   en 24 h   │ │ 🚫 TOTAL   │  ║
> ║  └──────────────┘ └─────────────┘ └─────────────┘  ║
> ║                                                      ║
> ║  ⚠️ REGLA DE ORO: Si dudas → DECOMISA esa parte.    ║
> ║  Un decomiso innecesario duele menos que una muerte. ║
> ╚══════════════════════════════════════════════════════╝
> ```

---

## 4.0 VERSIÓN PARA ANALFABETO FUNCIONAL — ICONOS

> [!warning] 🖼️ LÁMINA ICONOGRÁFICA (Para comunidades sin lectoescritura)
>
> ```
> ┌─────────────────────────────────────────────────────┐
> │  🐖 ❓  (Animal en pie — pregunta)                   │
> │                                                     │
> │  ¿🐖😊?  →  Continúa                                │
> │  ¿🐖😵?  →  🚫 NO COMER. Enterrar.                  │
> │   (sano)     (enfermo: ojos amarillos,               │
> │               tirado, tambaleándose)                 │
> │                                                     │
> │  🔪 ❓  (Faenamiento — pregunta)                     │
> │                                                     │
> │  ¿🫀🫁🍖😊?  →  Prueba de cocción                  │
> │   (corazón, pulmón, hígado sanos)                    │
> │                                                     │
> │  ¿🫀😵? (un órgano malo) → Cortar ese órgano        │
> │  ¿🫀🫁🍖😵? (varios malos) → 🚫 NO COMER           │
> │                                                     │
> │  🔥 ❓  (Cocción — pregunta)                         │
> │                                                     │
> │  ¿👃😊?  →  ✅ COMER                                │
> │  ¿👃🤢? (huele agrio) → Cocer MUY BIEN.            │
> │  ¿👃☠️? (huele dulce/azufre) → 🚫 NO COMER         │
> │                                                     │
> │  ⚠️ DUDAS → NO COMER. Enterrar.                     │
> └─────────────────────────────────────────────────────┘
> ```

---

> [!quote] 📜 CIERRE DOCTRINAL
> *"El árbol no tiene hojas. Solo tres preguntas, una tras otra, sin atajos.*
>
> *La prisa es el peor enemigo del inspector. El hambre nubla. El miedo apura. Pero el árbol te detiene y te obliga a responder cada pregunta antes de pasar a la siguiente.*
>
> *Pégalo en tu mesa. Que se manche de sangre. Que se arrugue con la humedad. Que las moscas caminen sobre él. Pero que esté siempre ahí, en el lugar donde tomas la decisión.*
>
> *Porque cuando estés cansado, cuando hayas faenado tres animales y quieras acabar rápido, el árbol te recordará que la pregunta tres aún no la has respondido."*
> — Arquitecto Principal, Proyecto Cassandra

---

> [!abstract] 🖼️ ÍNDICE DE IMÁGENES OPERATIVAS
> | ID | Sección | Tema | Criticidad | Razón |
> |:--:|:-------:|:----:|:----------:|:------|
> | IMG-NTR-7.7.6-1 | §3.0 | Lámina de bolsillo impresa fijada a una mesa de inspección — contexto real | 🟡 Alta | El lector necesita ver la disposición práctica de la lámina en el entorno de trabajo |
> | IMG-NTR-7.7.6-2 | §4.0 | Lámina iconográfica para analfabetos — en una comunidad rural | 🟡 Alta | Ilustrar cómo se explica el árbol a personas que no leen |

> [!info] 📊 ESTADO DEL DOCUMENTO
> | Campo | Valor |
> |:------|:------|
> | **ID** | NTR-7.7.6 |
> | **Versión** | 4.2-Piedra_Rosetta |
> | **Parte** | Única |
> | **Nodo derivado de** | PC-7.7 §7.6 |
> | **Criterio de extracción** | Criterio 2 (Reutilización: lámina independiente para cualquier faenador) |
> | **Apto para impresión de campo** | ✅ Confirmado. La sección §3.0 es imprimible directamente como lámina de bolsillo |
> | **Secciones completadas** | 4/4 (100%) |