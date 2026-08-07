---

id: NPE-KIR-05.3
titulo: Tratamiento de Fracturas
subtitulo: Inmovilización de huesos rotos en emergencia
tipo: Nota de Procedimiento Especializado
capitulo: KIR
seccion: KIR-05
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-01-21
prioridad: ALTA
nivel_criticidad: IMPORTANTE
complejidad: Intermedio
dificultad: Media
nivel_riesgo: Medio
categorias:
  - Emergencia Inmediata
  - Primeros Auxilios
  - Trauma
  - Fracturas
tags:
  - piedra-rosetta
  - fracturas
  - inmovilizacion
  - ferulas
  - huesos
  - trauma
alias:
  - Fracture Treatment
  - Bone Fractures
  - Férulas de Emergencia
conexiones:
  padre:
    - "[[KIR-05]]"
  hermanas:
    - "[[NPE-KIR-05.1]]"
    - "[[NPE-KIR-05.2]]"
    - "[[NPE-KIR-05.4]]"
    - "[[NPE-KIR-05.5]]"
  hijas: []
protocolo_padre: "[[KIR-05]]"
prerequisitos: []
conceptos_relacionados:
  - "[[NPE-10.2.3]]"
usado_en:
  - "[[KIR-05]]"
advertencia: |
  ╔══════════════════════════════════════════════════════════════════╗
  ║  🦴 REGLAS DE INMOVILIZACIÓN:                                   ║
  ║  • Inmovilizar articulación ARRIBA y ABAJO de la fractura      ║
  ║  • NO intentar "acomodar" el hueso                              ║
  ║  • Verificar pulso, sensibilidad y movimiento ANTES y DESPUÉS   ║
  ║  • Fracturas abiertas: Cubrir herida, NO empujar hueso adentro ║
  ║                                                                  ║
  ║  ⚠️ SOSPECHA DE LESIÓN ESPINAL: NO MOVER                       ║
  ╚══════════════════════════════════════════════════════════════════╝
contexto_aplicacion: |
  Procedimiento para estabilizar fracturas de extremidades con
  materiales improvisados. Incluye identificación de fracturas,
  construcción de férulas con palos/cartón/ropa, y técnicas
  de vendaje de inmovilización.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion: []
clima_optimo: {}
requerimientos:
  tiempo_total: ""
  tiempo_estimado: 15-30 minutos
  personas_requeridas: 1
  materiales_criticos:
    - Material rígido para férula
    - Vendas o tela para sujetar
    - Acolchado (tela, hojas)
  herramientas: []
  conocimientos_previos: []
relevancia_supervivencia:
  justificacion: |
    Una fractura mal manejada puede causar daño a nervios y vasos,
    convertir fractura cerrada en abierta, o causar síndrome
    compartimental. La inmovilización correcta previene complicaciones.
  valor_estrategico:
    - Prevención de daño adicional
    - Control del dolor
    - Permitir transporte seguro
  vida_util: Permanente (conocimiento)
riesgos_principales:
  - Férula muy apretada (compromiso vascular)
  - No inmovilizar articulaciones adyacentes
  - Mover fractura espinal
  - Infección en fracturas abiertas
bibliografia:
  - Wilderness First Responder (NOLS)
  - Manual de Fracturas (AO Foundation)
fuentes_tradicionales: ""

bibliografia_detectada:
---
# 🦴 NPE-KIR-05.3: TRATAMIENTO DE FRACTURAS
## Inmovilización y Manejo de Huesos Rotos

> [!quote]- 📜 LA VOZ DEL SOBREVIENTE
> *"El hueso roto grita dolor, pero el movimiento lo hace gritar más. Tu trabajo no es arreglarlo - es darle paz, inmovilizarlo, y dejar que el cuerpo haga su magia de sanación. Una buena férula es un abrazo firme que dice: 'Quédate quieto, yo te cuido.'"*
> — Médico rural de los Andes

> [!summary]- 📑 Contenido de Esta Nota
> ```toc
> min_depth: 1
> max_depth: 3
> ```

---

## 🔴 PRINCIPIO FUNDAMENTAL

> [!danger]- ⚠️ REGLA DE ORO DE LAS FRACTURAS
> **NUNCA INTENTES "ACOMODAR" UN HUESO**
>
> - ❌ NO tires de la extremidad para "enderezarla"
> - ❌ NO intentes meter el hueso que sale por la piel
> - ❌ NO muevas al paciente innecesariamente
>
> **TU ÚNICO OBJETIVO:**
>
> - ✅ INMOVILIZAR en la posición que encontraste
> - ✅ PROTEGER de más daño
> - ✅ CONTROLAR sangrado si hay herida abierta

---

## 🎯 IDENTIFICACIÓN DE FRACTURAS

### Señales de Fractura

> [!tip]- 🔍 CÓMO RECONOCER UNA FRACTURA
>
> **Signo**	**Descripción**	**Certeza**
> **Deformidad**	Forma anormal, ángulo extraño	⭐⭐⭐⭐⭐
> **Hueso visible**	Sale por la piel (fractura abierta)	⭐⭐⭐⭐⭐
> **Crepitación**	Sonido/sensación de "crujido"	⭐⭐⭐⭐⭐
> **Dolor intenso**	Especialmente al tocar o mover	⭐⭐⭐⭐
> **Hinchazón**	Rápida, en la zona del trauma	⭐⭐⭐⭐
> **Moretón**	Aparece en minutos/horas	⭐⭐⭐
> **Incapacidad de mover**	No puede usar la extremidad	⭐⭐⭐
> **Acortamiento**	Extremidad parece más corta	⭐⭐⭐⭐
>
> **REGLA PRÁCTICA:** Si parece roto, trátalo como roto.

### Tipos de Fracturas

> [!code]- TIPOS DE FRACTURAS
> TIPOS DE FRACTURAS
> ═══════════════════════════════════════════════════════════════
>
> FRACTURA CERRADA (Simple)          FRACTURA ABIERTA (Compuesta)
> ═════════════════════              ═══════════════════════════
>
>     Piel intacta                       Hueso sale por la piel
>          │                                    │
>          ▼                                    ▼
>     ┌─────────┐                         ┌─────────┐
>     │  ~~~~   │ ← Piel                  │ ~~//~~ │ ← Herida abierta
>     │    │    │                         │   /│   │
>     │   ╱│    │ ← Hueso roto            │  / │   │ ← Hueso visible
>     │  ╱ │    │   bajo la piel          │ /  │   │
>     │    │    │                         │    │   │
>     └─────────┘                         └─────────┘
>
>     Gravedad: 🟡                        Gravedad: 🔴
>
>     - Menos riesgo infección            - ALTO riesgo infección
>     - Puede esperar horas               - Emergencia urgente
>     - Inmovilizar y vigilar             - Cubrir + Inmovilizar
>
> ═══════════════════════════════════════════════════════════════

---

## 📋 PROCEDIMIENTO DE INMOVILIZACIÓN

### Paso 1: Evaluación Inicial

> [!warning]- 🔍 ANTES DE TOCAR
> 1. **Calma al paciente** - El pánico aumenta el dolor
> 2. **Evalúa la escena** - ¿Hay más peligros?
> 3. **Pregunta qué pasó** - Mecanismo de lesión
> 4. **Observa sin tocar** primero:
>    - ¿Hay deformidad visible?
>    - ¿Hay herida abierta?
>    - ¿Hay sangrado?
> 5. **Revisa circulación** ANTES de inmovilizar:
>    - Pulso más allá de la lesión
>    - Color de los dedos
>    - Sensibilidad (¿siente si lo tocas?)

### Paso 2: Control de Sangrado (Si hay herida)

> [!danger]- 🩸 FRACTURA ABIERTA - PRIORIDAD SANGRADO
> **Si el hueso está expuesto:**
> 1. **Controla sangrado** con presión directa ALREDEDOR del hueso
> 2. **NO presiones** directamente sobre el hueso expuesto
> 3. **Cubre** el hueso con tela húmeda y limpia
> 4. **Luego** procede a inmovilizar
>
> → Ver [[NPE-KIR-05.1 Control de Hemorragias]]

### Paso 3: Preparar Materiales para Férula

> [!abstract]- 🧰 MATERIALES PARA FÉRULAS IMPROVISADAS
> **En Ecuador y países vecinos:**
>
> **Material**	**Dónde encontrar**	**Calidad**
> **Bambú/Guadúa**	Costa, Amazonía, valles	⭐⭐⭐⭐⭐
> **Ramas rectas**	Cualquier bosque	⭐⭐⭐⭐⭐
> **Caña de azúcar**	Costa, valles cálidos	⭐⭐⭐⭐
> **Tallo de plátano seco**	Todo el trópico	⭐⭐⭐
> **Cartón grueso**	Zonas urbanas/semiurbanas	⭐⭐⭐⭐
> **Revistas enrolladas**	Zonas urbanas	⭐⭐⭐
> **Tablas de madera**	Construcciones	⭐⭐⭐⭐⭐
> **Corteza de balsa**	Costa, Amazonía	⭐⭐⭐
> **Paraguas cerrado**	Emergencia urbana	⭐⭐⭐
>
> **Para ATAR:**
>
> **Material**	**Disponibilidad**	**Notas**
> Tiras de tela	Alta	Camisetas, sábanas
> Cordón de zapatos	Media	Atar extremos
> Cinturón	Media	Para extremidades grandes
> Fibra de plátano	Alta (trópico)	Muy resistente
> Enredaderas flexibles	Alta (selva)	Cuidado con irritantes
> Cabuya/pita	Media	Tradicional andino
>
> **Para ACOLCHAR:**
>
> **Material**	**Disponibilidad**
> Ropa extra	Alta
> Hojas grandes	Alta (trópico)
> Musgo	Media (bosques húmedos)
> Hierba seca	Media (páramo)
> Periódico arrugado	Media (urbano)

### Paso 4: Técnica de Inmovilización

> [!danger]- 🔧 REGLA FUNDAMENTAL
> **INMOVILIZA LA ARTICULACIÓN DE ARRIBA Y LA DE ABAJO**
>
> ```text
> PRINCIPIO DE INMOVILIZACIÓN
> ═══════════════════════════════════════════════════
>
>        ARTICULACIÓN SUPERIOR
>                ║
>                ║ ← Férula debe pasar aquí
>          ══════╬══════
>                ║
>               ╱║     ← FRACTURA
>              ╱ ║
>                ║
>          ══════╬══════
>                ║ ← Férula debe pasar aquí
>                ║
>        ARTICULACIÓN INFERIOR
>
> Ejemplo: Fractura de antebrazo → Inmovilizar CODO y MUÑECA
>
> Ejemplo: Fractura de muslo → Inmovilizar CADERA y RODILLA
> ═══════════════════════════════════════════════════
> ```

### Paso 5: Colocación de la Férula

> [!note]- 📋 PROCEDIMIENTO PASO A PASO
> ```text
> COLOCACIÓN DE FÉRULA
> ═══════════════════════════════════════════════════════════════
>
> 1.  ACOLCHA primero
>     ┌────────────────────────┐
>     │ ░░░░░░░░░░░░░░░░░░░░░░ │ ← Tela, ropa, hojas
>     │ ░░░ ACOLCHADO ░░░░     │
>     │ ░░░░░░░░░░░░░░░░░░░░░░ │
>     └────────────────────────┘
>
> 2.  COLOCA el material rígido a los lados
>     ┌────────────────────────┐
>     │ ║░░░░░░░░░░░░░░░░░░░║ │
>     │ ║░░░ EXTREMIDAD ░░░║ │ ← Palos/férulas
>     │ ║░░░░░░░░░░░░░░░░░░░║ │   a ambos lados
>     └────────────────────────┘
>
> 3.  ATA en mínimo 3-4 puntos
>     ┌────────────────────────┐
>     │ ║═══════════════════║ │ ← ARRIBA de fractura
>     │ ║         ║         │
>     │ ║  ╳╳╳   ║         │ ← NUNCA sobre fractura
>     │ ║         ║         │
>     │ ║═══════════════════║ │ ← ABAJO de fractura
>     │ ║═══════════════════║ │ ← Otro punto de fijación
>     └────────────────────────┘
>
> 4.  VERIFICA circulación después de atar
>
> ═══════════════════════════════════════════════════════════════
> ```
>
> **IMPORTANTE:**
>
> - NO ates sobre el punto de fractura
> - Deja dedos visibles para verificar circulación
> - El paciente debe poder mover los dedos

### Paso 6: Verificación Post-Inmovilización

> [!warning]- ✅ SIEMPRE VERIFICA "PMS"
> **Cada 15-30 minutos revisa:**
>
> **Verificar**	**Cómo**	**Normal**	**Alarma**
> **P**ulso	Siente pulso más allá de férula	Presente	Ausente
> **M**ovimiento	¿Puede mover dedos?	Sí	No puede
> **S**ensibilidad	¿Siente si tocas dedos?	Sí	Adormecido
>
> **SI HAY PROBLEMAS:**
>
> - Afloja las ataduras inmediatamente
> - Reposiciona la férula
> - Vuelve a verificar

---

## 🦴 INMOVILIZACIONES ESPECÍFICAS

### Fractura de Brazo/Antebrazo

> [!tip]- 💪 FÉRULA PARA BRAZO
> ```text
> FÉRULA DE ANTEBRAZO CON CABESTRILLO
> ═══════════════════════════════════════════════════
>
> 1.  Férula desde codo hasta más allá de muñeca
>
>     ┌─────────────────────┐
>     │  ════╪════════════  │
>     │     CODO    MUÑECA  │
>     └─────────────────────┘
>
> 2.  Cabestrillo con tela triangular
>
>          ╱╲
>         ╱  ╲
>        ╱    ╲
>       ╱ BRAZO╲
>      ╱   ═══  ╲
>     ╱    │     ╲
>    ╱─────┴──────╲ ← Tela triangular
>   │              │   o camisa atada
>   └──────────────┘
>          │
>          ▼
>   Atar detrás del cuello
>
> 3.  Fijar al cuerpo con otra tela
>
>     ┌─────────────────┐
>     │    ╱╲          │
>     │   ╱  ╲         │
>     │══╱════╲════════│ ← Tela alrededor
>     │ ╱ ARM ╲        │   del torso
>     │╱       ╲       │
>     └─────────────────┘
>
> ═══════════════════════════════════════════════════
> ```

### Fractura de Pierna/Muslo

> [!danger]- 🦵 FÉRULA PARA PIERNA
> ```text
> FÉRULA DE PIERNA COMPLETA
> ═══════════════════════════════════════════════════
>
> Necesitas: 2 palos largos (del tobillo a la axila/cadera)
>
>     VISTA FRONTAL           VISTA LATERAL
>
>          │                       │
>    ┌─────┼─────┐           ┌─────┼─────┐
>    │     │     │           │     │     │
>    ║═════╪═════║           │     │     │
> PALO→║     │     ║←PALO     ║═════╪═════║
>    ║     │     ║           │     │     │
>    ║═════╪═════║           ║═════╪═════║
>    ║     │     ║           │     │     │
>    ║═════╪═════║           ║═════╪═════║
>    ║     │     ║           │     │     │
>    ║═════╪═════║           ║═════╪═════║
>    ║    ╱ ╲    ║           ║    ╱ ╲    ║
>    ║   ╱   ╲   ║           ║   ╱   ╲   ║
>    └──╱─────╲──┘           └──╱─────╲──┘
>        PIES                     PIE FIJO
>
> PUNTOS DE ATADURA:
> 1. Tobillo
> 2. Debajo de rodilla
> 3. Encima de rodilla
> 4. Muslo medio
> 5. Cadera/pelvis
>
> ⚠️ Para fractura de FÉMUR: Palo externo debe llegar hasta la AXILA
>
> ═══════════════════════════════════════════════════
> ```

### Fractura de Clavícula

> [!note]- 🦴 INMOVILIZACIÓN DE CLAVÍCULA
> ```text
> VENDAJE EN "8" PARA CLAVÍCULA
> ═══════════════════════════════════════════════════
>
> Vista posterior (espalda)
>
>          ┌───────────┐
>          │   CABEZA  │
>          └─────┬─────┘
>                │
>     ╲          │          ╱
>      ╲    ═════╪═════    ╱
>       ╲   ║         ║   ╱
>        ╲══║ ESPALDA ║══╱
>         ╲ ║         ║ ╱
>          ╲║═════════║╱
>           ╲         ╱
>            ╲       ╱
>             ╲     ╱
>              ╲   ╱
>               ╲ ╱
>                ╳  ← Cruce en espalda
>               ╱ ╲
>
> TÉCNICA:
> 1. Enrolla tela alrededor de un hombro
> 2. Cruza por la espalda
> 3. Enrolla alrededor del otro hombro
> 4. Cruza de nuevo por espalda
> 5. Repite formando "8"
> 6. Ata al frente o espalda
>
> OBJETIVO: Jalar hombros hacia atrás
>
> ═══════════════════════════════════════════════════
> ```

### Fractura de Costillas

> [!warning]- 🫁 COSTILLAS ROTAS
> **⚠️ LAS COSTILLAS NO SE INMOVILIZAN CON FÉRULA**
>
> **Procedimiento:**
> 1. **NO vendajes apretado** el tórax (dificulta respiración)
> 2. **Posición cómoda** - Generalmente semisentado
> 3. **Brazo del lado afectado** en cabestrillo
> 4. **Almohada/ropa** contra el lado lesionado para apoyo
> 5. **Respiración controlada** - Evitar respiraciones muy profundas
>
> **🚨 EMERGENCIA si:**
>
> - Dificultad respiratoria severa
> - Labios azulados
> - Costillas "flotantes" (se mueven al respirar)
> - Enfisema subcutáneo (burbujas bajo la piel)

### Sospecha de Fractura de Columna

> [!danger]- 🚨 POSIBLE LESIÓN DE COLUMNA
> **SOSPECHA SI:**
>
> - Caída de altura
> - Accidente vehicular
> - Golpe fuerte en espalda/cuello
> - Dolor en columna
> - Hormigueo/debilidad en extremidades
> - Incapacidad de mover brazos o piernas
>
> **PROCEDIMIENTO:**
>
> ```text
> INMOVILIZACIÓN ESPINAL
> ═══════════════════════════════════════════════════
>
> ⚠️ NO MUEVAS AL PACIENTE A MENOS QUE:
>   - Haya peligro inmediato (fuego, agua subiendo)
>   - Necesite RCP
>
> SI DEBE MOVERSE:
>
> 1.  MÍNIMO 3 personas (ideal 4-5)
>
> 2.  Una persona SIEMPRE sujeta la cabeza
>
>          ┌───────────┐
>     ════╪═══════════╪════ ← Manos en cabeza
>          │   ☺       │      mantienen alineada
>          └─────┬─────┘
>                │
>         ════╪══╪══╪════ ← Otras personas
>                │          en hombros, cadera
>         ════╪══╪══╪════   y piernas
>                │
>               ╱ ╲
>
> 3.  Movimiento EN BLOQUE
>     "A la cuenta de 3... 1, 2, 3"
>     Todos giran/mueven al mismo tiempo
>
> 4.  Mantener cabeza-cuello-espalda ALINEADOS
>
> ═══════════════════════════════════════════════════
> ```

---

## ⚠️ COMPLICACIONES Y SEÑALES DE ALARMA

> [!danger]- 🚨 BUSCA AYUDA URGENTE SI:
>
> **Señal**	**Posible Causa**	**Acción**
> Dedos azules/fríos	Circulación comprometida	Aflojar férula INMEDIATO
> Pérdida de sensibilidad	Daño nervioso	Reposicionar
> Sangrado que no para	Arteria dañada	[[NPE-KIR-05.1 Control de Hemorragias]]
> Fiebre (horas después)	Infección (fractura abierta)	Limpieza urgente
> Deformidad que aumenta	Desplazamiento	NO manipular, estabilizar
> Dolor que aumenta mucho	Síndrome compartimental	Aflojar TODO, emergencia

### Síndrome Compartimental

> [!warning]- 💀 EMERGENCIA: SÍNDROME COMPARTIMENTAL
> **Ocurre cuando la hinchazón dentro de un músculo corta la circulación**
>
> **Señales (las "5 P"):**
> 1. **P**ain (Dolor) - Severo, desproporcionado, aumenta al estirar dedos
> 2. **P**alidez - Extremidad pálida
> 3. **P**arestesia - Hormigueo, adormecimiento
> 4. **P**ulso - Débil o ausente
> 5. **P**arálisis - No puede mover
>
> **ACCIÓN:**
>
> - Afloja TODA vendaje y férula
> - Eleva la extremidad al nivel del corazón (no más alto)
> - Emergencia médica real - Puede perder la extremidad

---

## 📚 DOCUMENTOS RELACIONADOS

> [!abstract]- 🔗 NAVEGACIÓN
> **Documento padre:**
> - [[KIR-05 Primeros Auxilios Vitales (ABCDE)]]
>
> **Procedimientos relacionados:**
> - [[NPE-KIR-05.1 Control de Hemorragias]]
> - [[NPE-KIR-05.5 Heridas y Vendajes Improvisados]]
>
> **Referencias técnicas:**
> - [[NTA-KIR-05.1 Signos Vitales sin Equipo]]
> - [[NTR-KIR-05.2 Botiquín Mínimo de Supervivencia]]

---

## 🔗 NAVEGACIÓN

⬅️ Anterior

🏠 Índice

➡️ Siguiente

[[NPE-KIR-05.2 RCP Básica sin Equipo]]

[[../📚 ÍNDICE MAESTRO 1]]

[[NPE-KIR-05.4 Tratamiento de Quemaduras]]

---

```text
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
NPE-KIR-05.3 | Tratamiento de Fracturas | Proyecto Cassandra
Versión 3.0-Piedra_Rosetta | Estado: CRÍTICO
PRACTICAR INMOVILIZACIONES CON MATERIALES DISPONIBLES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```
