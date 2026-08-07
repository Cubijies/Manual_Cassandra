---
id: NPE-2.5.1
titulo: Filtración con Arena y Grava (Filtro Biosand)
subtitulo: Construcción y operación de filtro biológico de arena
tipo: Nota de Procedimiento Especializado
capitulo: "2"
seccion: "2.5"
version: 1.0-Piedra_Rosetta
estado: Pendiente
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-01-27
prioridad: CRÍTICA
nivel_criticidad: VITAL
complejidad: Intermedio
dificultad: Media
nivel_riesgo: Medio
categorias:
  - Potabilización
  - Filtración
  - Construcción
  - Baja Tecnología
tags:
  - piedra-rosetta
  - filtro-biosand
  - filtracion
  - arena
  - grava
  - potabilizacion
  - construccion
alias:
  - Biosand Filter
  - Filtro de Arena Lento
  - BSF
  - Slow Sand Filter
conexiones:
  padre:
    - "[[PC-2.5]]"
  hermanas:
    - "[[NPE-2.5.2]]"
    - "[[NPE-2.5.3]]"
    - "[[NPE-2.5.4]]"
    - "[[NPE-2.5.5]]"
    - "[[NPE-2.5.6]]"
    - "[[NPE-2.5.7]]"
  hijas: []
protocolo_padre: "[[PC-2.5]]"
prerequisitos: []
conceptos_relacionados:
  - "[[CON-66]]"
usado_en:
  - "[[PC-2.5]]"
  - "[[PC-11.2]]"
advertencia: |
  El filtro biosand requiere 2-3 semanas para desarrollar la
  capa biológica activa (schmutzdecke). Durante este período,
  la efectividad es reducida. COMBINAR con desinfección para
  máxima seguridad.
contexto_aplicacion: |
  Construcción paso a paso de un filtro biosand casero usando
  recipiente de concreto, plástico o metal, capas graduadas de
  grava y arena, y sistema de difusión. Elimina 90-99% de
  patógenos cuando está maduro.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion: []
clima_optimo: {}
requerimientos:
  tiempo_total: 1-2 días construcción + 2-3 semanas maduración
  tiempo_estimado: 8-16 horas construcción
  personas_requeridas: 1
  materiales_criticos:
    - Recipiente (60-80 litros mínimo)
    - Arena fina lavada
    - Grava graduada
    - Tubo de salida
  herramientas:
    - Herramientas básicas
    - Tamices para clasificar arena
  conocimientos_previos: []
relevancia_supervivencia:
  justificacion: |
    El filtro biosand es un sistema permanente que purifica
    agua continuamente sin necesidad de combustible o químicos.
    Una vez construido, dura años con mantenimiento mínimo.
  valor_estrategico:
    - Sistema permanente de purificación
    - Sin necesidad de combustible
    - Sin necesidad de químicos
    - Alta efectividad cuando maduro
  vida_util: 5-10 años con mantenimiento
riesgos_principales:
  - Uso antes de maduración
  - Arena incorrecta (muy fina o gruesa)
  - Contaminación del recipiente
  - Flujo demasiado rápido
bibliografia:
  - CAWST - Biosand Filter Manual
  - WHO - Household Water Treatment
fuentes_tradicionales: ""
bibliografia_detectada:
---

# 🏺 NPE-2.5.1: FILTRACIÓN CON ARENA Y GRAVA (FILTRO BIOSAND)

## La Máquina Viviente que Purifica el Agua

> [!quote]- 📜 VOZ DEL CONSTRUCTOR  
> *"El agua que entra turbia y sale clara no es magia — es biología trabajando para ti. Dentro de ese recipiente de arena vive un ejército invisible de microorganismos buenos que se comen a los malos. Tu trabajo es construirles una buena casa y mantenerla húmeda. Si los cuidas, ellos cuidarán tu agua por décadas."*  
> — Principio de los constructores de filtros biosand, CAWST Calgary

---

> [!summary]- 📑 Contenido de Esta Nota
> ```toc
> min_depth: 1
> max_depth: 3
> ```


---

## 📌 RESUMEN RÁPIDO

> [!info]- ⚡ EN 30 SEGUNDOS
> **¿Qué es?** Un filtro de arena que usa microorganismos benéficos para eliminar patógenos del agua
> **¿Para qué?** Remover 90-99% de bacterias, 99% de protozoos, 85%+ de turbidez
> **¿Cuánto toma?** 4-8 horas construcción + 2-3 semanas maduración
> **¿Qué necesito?** Contenedor grande, arena fina, grava, tubo de salida
> **¿Cuánta agua produce?** 40-100 litros/día para una familia
> **⚠️ CRÍTICO:** NO usar sin madurar (2-3 semanas) y NUNCA dejar secar

---

## ⚠️ ANTES DE EMPEZAR

### Advertencias Críticas

> [!danger]- 🔴 LEE ESTO PRIMERO
> 
> **1. EL FILTRO NUEVO NO ESTÁ ACTIVO**
> - La magia del biosand está en la BIOCAPA (schmutzdecke)
> - Esta capa toma 2-3 semanas en formarse
> - Un filtro nuevo filtra MECÁNICAMENTE pero no BIOLÓGICAMENTE
> - SIEMPRE desinfectar agua de filtro nuevo
> 
> **2. LA ARENA NUNCA DEBE SECARSE**
> - Mantener siempre 5-10 cm de agua SOBRE la arena
> - Si se seca, los microorganismos mueren
> - Si mueren, hay que reiniciar maduración (2-3 semanas perdidas)
> 
> **3. NUNCA USAR CLORO DENTRO DEL FILTRO**
> - El cloro mata la biocapa
> - Solo clorar DESPUÉS de filtrar, no antes ni dentro
> 
> **4. NO FILTRA TODO**
> - No elimina químicos disueltos (pesticidas, metales)
> - Virus solo 70-90% (hervir o clorar después)
> - No mejora el sabor significativamente (usar carbón para eso)
> 
> **5. REQUIERE USO REGULAR**
> - Alimentar con agua al menos 1 vez al día
> - Si no se usa por >2 días, biocapa se debilita
> - Filtro abandonado = filtro muerto

### Prerrequisitos

> [!warning]- ✅ VERIFICA QUE TIENES:
> 
> **Conocimientos:**
> - [ ]  Has leído el [[PC-2.5 Potabilización de Agua - Métodos Múltiples]]
> - [ ]  Entiendes el concepto de múltiples barreras
> - [ ]  Sabes cómo evaluar agua visualmente [[NTA-2.5.1 Patógenos y Enfermedades del Agua]]
> - [ ]  Tienes plan para desinfección post-filtración
> 
> **Materiales (verificar disponibilidad):**
> - [ ]  Contenedor principal (ver opciones abajo)
> - [ ]  Arena (cantidad según contenedor)
> - [ ]  Grava de varios tamaños
> - [ ]  Tubo o manguera para salida
> - [ ]  Herramientas básicas
> 
> **Condiciones:**
> - [ ]  Espacio protegido de sol directo para el filtro
> - [ ]  Fuente de agua para alimentar diariamente
> - [ ]  Tiempo para supervisar maduración 2-3 semanas
> - [ ]  Otra fuente de agua segura mientras madura

### Alternativas por Nivel de Recursos

> [!tip]- 📊 TABLA DE ALTERNATIVAS POR NIVEL DE RECURSOS
> 
> Componente | 🔵 ALFA (Ideal) | 🟡 BETA (Limitado) | 🔴 GAMMA (Primitivo)
> :--- | :--- | :--- | :---
> **Contenedor** | Tanque plástico alimentario 200L con tapa | Bidón plástico reciclado 60-100L | Tinaja de barro, barril de madera, canoa excavada
> **Arena fina** | Arena de sílice comercial 0.15-0.35mm | Arena de río tamizada y lavada | Arena de cualquier origen, lavada 10+ veces
> **Arena gruesa** | Arena clasificada 0.5-1mm | Arena de río tamizada | Arena de río sin tamizar (lavada)
> **Grava fina** | Grava comercial 2-6mm | Piedritas de río seleccionadas | Piedras pequeñas machacadas
> **Grava gruesa** | Grava comercial 6-12mm | Piedras de río | Fragmentos de ladrillo/teja
> **Tubo de salida** | PVC sanitario 1/2"-3/4" | Manguera plástica | Bambú hueco, carrizo
> **Difusor de entrada** | Plato plástico perforado | Tapa de olla agujereada | Piedra plana, hojas grandes
> **Tamices** | Mallas comerciales calibradas | Mosquiteros, tela metálica | Tela tejida, canastas de mimbre

---

## 🧠 1.0 FUNDAMENTO CIENTÍFICO — POR QUÉ FUNCIONA

### 1.1 El Filtro Biosand No Es Solo Arena

> [!abstract]- 🔬 LA CIENCIA DETRÁS DEL BIOSAND
> 
> **TRES MECANISMOS DE PURIFICACIÓN:**
> El filtro biosand elimina contaminantes mediante tres procesos que trabajan simultáneamente:
> 
> ```text
> MECANISMOS DE PURIFICACIÓN EN FILTRO BIOSAND
> ════════════════════════════════════════════════════════════════
> 
> 1️⃣ FILTRACIÓN MECÁNICA (Físico) ─────────────────────────────────
> 
>     Agua con            Espacios entre           Partículas
>     partículas          granos de arena          atrapadas
>          │                    │                      │
>          ▼                    ▼                      ▼
>     ┌────────┐          ┌────────┐             ┌────────┐
>     │ ○ • ○  │          │        │             │ • ○    │
>     │• ○ • ○ │   ───►   │░░░ ░░░░│   ───►      │   •    │
>     │ ○ ○ •  │          │░░░░░░░░│             │  ○ •   │
>     └────────┘          └────────┘             └────────┘
> 
>     Partículas más grandes que los espacios
>     entre granos quedan FÍSICAMENTE atrapadas.
> 
>     Efectivo contra: huevos de parásitos, quistes,
>     bacterias grandes, sedimentos.
> 
> ════════════════════════════════════════════════════════════════
> 
> 2️⃣ ADSORCIÓN (Químico-Físico) ─────────────────────────────────
> 
>     Microorganismo          Superficie del           Microorganismo
>     en agua                 grano de arena           adherido
>          │                       │                        │
>          ▼                       ▼                        ▼
>     ┌────────┐             ┌─────────────┐          ┌────────┐
>     │   🦠   │             │  ┌───────┐  │          │        │
>     │   ~    │   ───►     │  │░░░░░░░│  │  ───►    │  🦠────│
>     │   ~    │             │  │░░░░░░░│  │          │        │
>     └────────┘             │  └───────┘  │          └────────┘
>                            └─────────────┘
> 
>     Los microorganismos se PEGAN a la superficie
>     de los granos de arena por fuerzas electrostáticas.
> 
>     Efectivo contra: bacterias, algunos virus,
>     materia orgánica disuelta.
> 
> ════════════════════════════════════════════════════════════════
> 
> 3️⃣ PREDACIÓN BIOLÓGICA (Biológico) — EL MÁS IMPORTANTE
> ─────────────────────────────────────────────────────────
> 
>     Agua con                SCHMUTZDECKE              Agua más
>     patógenos              (capa biológica)           limpia
>          │                       │                        │
>          ▼                       ▼                        ▼
>     ┌────────┐             ╔═══════════════╗          ┌────────┐
>     │ 🦠🦠🦠 │             ║ 🔵 come 🦠    ║          │        │
>     │ 🦠🦠🦠 │   ───►     ║ 🟢 come 🦠    ║  ───►    │   ~    │
>     │ 🦠🦠🦠 │             ║ 🟣 come 🦠    ║          │   ~    │
>     └────────┘             ╚═══════════════╝          └────────┘
> 
>     Microorganismos BENÉFICOS que viven en la capa
>     superior de arena DEVORAN a los patógenos.
> 
>     🔵 = Bacteriófagos (comen bacterias)
>     🟢 = Protozoos benéficos (comen bacterias y virus)
>     🟣 = Bacterias benéficas (compiten con patógenas)
> 
>     Efectivo contra: TODOS los patógenos biológicos
>     (bacterias, virus, protozoos)
> ```
> 
> **LA SCHMUTZDECKE — EL CORAZÓN DEL FILTRO:**
> La palabra viene del alemán: *Schmutz* (suciedad) + *Decke* (capa). Es la "capa de suciedad" que se forma en la superficie de la arena, pero esta "suciedad" es en realidad un ecosistema viviente:
> 
> ```text
> ESTRUCTURA DE LA SCHMUTZDECKE
> 
>     Agua estancada (5-10 cm)
>     ═══════════════════════════════
>                  │
>                  ▼
>     ┌─────────────────────────────────────────────┐
>     │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │ ← ZONA 1
>     │ ░░░ SCHMUTZDECKE (0.5-2 cm) ░░░░░░░░░░░░░░░ │   Capa biológica
>     │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │   activa
>     ├─────────────────────────────────────────────┤
>     │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │ ← ZONA 2
>     │ ▓▓▓ ZONA BIOLÓGICA PROFUNDA (5-10 cm) ▓▓▓▓ │   Actividad
>     │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │   decreciente
>     ├─────────────────────────────────────────────┤
>     │ ████████████████████████████████████████████ │ ← ZONA 3
>     │ █████ ARENA DE FILTRACIÓN (~40 cm) ████████ │   Filtración
>     │ ████████████████████████████████████████████ │   mecánica +
>     │ ████████████████████████████████████████████ │   adsorción
>     └─────────────────────────────────────────────┘
> 
> COMPOSICIÓN DE LA SCHMUTZDECKE:
> 
> • Algas (producen oxígeno, base de la cadena alimenticia)
> • Bacterias nitrificantes (procesan nitrógeno)
> • Protozoos ciliados y flagelados (depredadores de bacterias)
> • Rotíferos (pequeños animales que comen partículas)
> • Bacteriófagos (virus que matan bacterias patógenas)
> • Hongos y actinomicetos (descomponen materia orgánica)
> ```
> 
> **FORMACIÓN DE LA SCHMUTZDECKE (Maduración):**
> 
> | Día | Qué sucede | Eficiencia aproximada |
> | :--- | :--- | :--- |
> | 0-3 | Colonización inicial por bacterias | 50-60% |
> | 4-7 | Crecimiento de algas, más bacterias | 60-70% |
> | 8-14 | Aparecen protozoos depredadores | 70-85% |
> | 15-21 | Ecosistema estabilizado | 85-95% |
> | 21+ | Schmutzdecke madura | 90-99% |
> 
> **FACTORES QUE MATAN LA SCHMUTZDECKE:**
> 
> | Factor | Por qué mata | Tiempo de recuperación |
> | :--- | :--- | :--- |
> | Secado | Los organismos necesitan agua | 2-3 semanas (reinicio total) |
> | Cloro | Desinfectante mata todo | 2-3 semanas |
> | Jabón/detergente | Destruye membranas celulares | 2-3 semanas |
> | Agua muy caliente (>40°C) | Mata organismos | 1-2 semanas |
> | Falta de uso (>1 semana) | Sin alimento, mueren de hambre | 3-7 días |
> | Congelamiento | Rompe células | Variable |

---

### 1.2 Efectividad del Filtro Biosand

> [!success]- 📊 TASAS DE ELIMINACIÓN DOCUMENTADAS
> 
> **EFICIENCIA POR TIPO DE CONTAMINANTE:**
> Datos basados en estudios de campo y laboratorio (CAWST, Duke University, WHO):
> 
> | Contaminante | Eliminación (filtro maduro) | Notas |
> | :--- | :---: | :--- |
> | **Bacterias** | | |
> | E. coli | 94-99% | Indicador estándar |
> | Salmonella | 90-99% | Similar a E. coli |
> | Vibrio cholerae | 90-99% | Crítico en epidemias |
> | Campylobacter | 90-95% | Común en agua rural |
> | **Protozoos** | | |
> | Giardia lamblia | 99%+ | Quistes grandes, fácil filtrar |
> | Cryptosporidium | 99%+ | Resistente a cloro, filtro ideal |
> | Entamoeba | 99%+ | Quistes atrapados |
> | **Virus** | | |
> | Rotavirus | 70-90% | Pequeños, escapan parcialmente |
> | Hepatitis A | 70-90% | Requiere desinfección adicional |
> | Norovirus | 60-80% | Los más pequeños |
> | **Helmintos** | | |
> | Huevos de Ascaris | 99.9%+ | Muy grandes, filtración total |
> | Huevos de Taenia | 99.9%+ | Atrapados completamente |
> | **Turbidez** | 85-95% | Variable según carga |
> | **Hierro** | 50-90% | Oxidación + filtración |
> 
> **COMPARACIÓN CON OTROS MÉTODOS:**
> 
> ```text
> EFECTIVIDAD COMPARATIVA
> 
>                Bacterias   Virus   Protozoos   Químicos
>                ─────────   ─────   ─────────   ────────
> 
> Biosand       ████████░   ███░░   █████████   ░░░░░░░░
>               95%         75%     99%         10%
> 
> Hervido       █████████   █████████   █████████   ░░░░░░░░
>               100%        100%       100%        0%
> 
> SODIS         ████████░   ████████░   ███████░░   ░░░░░░░░
>               95%         95%        85%         5%
> 
> Cloración     █████████   █████████   █████░░░░   ░░░░░░░░
>               99%         99%        60%         0%
> 
> Carbón        ████░░░░░   ██░░░░░░░   ████░░░░░   ████████░
>               50%         20%        50%         85%
> 
> ════════════════════════════════════════════════════════
> 
> COMBINACIÓN ÓPTIMA: Biosand + Hervido/Cloración
> 
> Biosand       ████████░   ███░░       █████████
>               ↓          ↓            ↓
> Hervido       █████████   █████████   █████████   =
>               ─────────   ─────────   ─────────
> RESULTADO     █████████   █████████   █████████
>               99.9%       99.9%       99.9%
> ```
> 
> **VENTAJAS ÚNICAS DEL BIOSAND:**
> 
> 1. **Contra Cryptosporidium**: Es el ÚNICO método doméstico efectivo. Crypto resiste cloro y SODIS.
> 2. **Sin consumibles**: No requiere cloro, botellas, ni combustible constante.
> 3. **Mejora con el tiempo**: Mientras más se usa, mejor funciona (hasta estabilizarse).
> 4. **Larga vida**: Bien mantenido, puede durar 10-20 años.
> 5. **Alto volumen**: Procesa 40-100 L/día, suficiente para familia grande.

---

## 🛠️ 2.0 MATERIALES Y HERRAMIENTAS

### 2.1 El Contenedor Principal

> [!note]- 📦 OPCIONES DE CONTENEDOR
> 
> **OPCIÓN A: TANQUE PLÁSTICO ALIMENTARIO (200L) — IDEAL**
> 
> ```text
> TANQUE PLÁSTICO 200L
> 
>       ┌─────────────────────────┐
>       │         ████████        │ ← Tapa removible
>       ├─────────────────────────┤
>       │                         │
>       │     Diámetro: ~60 cm    │ ← Paredes gruesas
>       │                         │    (3-5 mm)
>       │     Altura: ~90 cm      │
>       │                         │
>       │                         │
>       │                         │
>       │    ┌─────────────────   │
>       │    │ SALIDA     ●───────┼─── Tubo 3/4"
>       │    └─────────────────   │    a 8 cm del fondo
>       │                         │
>       └─────────────────────────┘
> 
> VENTAJAS:
> ✓ Capacidad grande (40-60 L filtrado/día)
> ✓ Duradero (10+ años)
> ✓ Fácil de limpiar
> ✓ Tapa hermética
> ✓ Estable
> 
> DESVENTAJAS:
> ✗ Costoso si hay que comprar
> ✗ Pesado cuando lleno
> ✗ Puede ser difícil de conseguir
> 
> DÓNDE CONSEGUIR:
> • Empresas de plásticos/envases
> • Ferreterías grandes
> • Recicladoras (tanques usados de alimentos)
> • ⚠️ NUNCA usar tanques de químicos
> ```
> 
> **TABLA COMPARATIVA:**
> 
> | Característica | Tanque 200L | Bidón 60-100L | Balde 20L | Tinaja |
> | :--- | :---: | :---: | :---: | :---: |
> | Capacidad filtrado/día | 40-60 L | 20-30 L | 10-15 L | 25-40 L |
> | Personas que sirve | 8-12 | 4-6 | 1-3 | 5-8 |
> | Durabilidad | 10+ años | 5-10 años | 2-5 años | 5-15 años |
> | Costo | $$$ | $$ | $ | $$ |
> | Facilidad construcción | Media | Media | Fácil | Difícil |
> | Disponibilidad Ecuador | Media | Alta | Muy alta | Media |

---

### 2.2 La Arena — El Alma del Filtro

> [!warning]- 🏖️ SELECCIÓN Y PREPARACIÓN DE ARENA
> 
> **TIPOS DE ARENA NECESARIOS:**
> El filtro biosand requiere DOS tipos de arena:
> 
> ```text
> ESPECIFICACIONES DE ARENA
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ ARENA FINA (Capa principal de filtración)                       │
> │ ─────────────────────────────────────────                       │
> │                                                                 │
> │ Tamaño de grano: 0.15 - 0.35 mm                                 │
> │                                                                 │
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░                                 │
> │ Granos finos, como sal de mesa fina                             │
> │                                                                 │
> │ Cantidad necesaria:                                             │
> │ • Tanque 200L: ~100-120 kg                                      │
> │ • Bidón 60L: ~40-50 kg                                          │
> │ • Balde 20L: ~15-20 kg                                          │
> │                                                                 │
> │ Profundidad en filtro: 40-50 cm                                 │
> │                                                                 │
> ├─────────────────────────────────────────────────────────────────┤
> │                                                                 │
> │ ARENA GRUESA / ARENA DE SOPORTE                                 │
> │ ─────────────────────────────────────                           │
> │                                                                 │
> │ Tamaño de grano: 0.5 - 1.0 mm                                   │
> │                                                                 │
> │ ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒                                 │
> │ Granos visibles, como azúcar gruesa                             │
> │                                                                 │
> │ Cantidad necesaria:                                             │
> │ • Tanque 200L: ~20-30 kg                                        │
> │ • Bidón 60L: ~10-15 kg                                          │
> │ • Balde 20L: ~5-8 kg                                            │
> │                                                                 │
> │ Profundidad en filtro: 5-10 cm                                  │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
> 
> **FUENTES DE ARENA EN ECUADOR:**
> 
> | Fuente | Ubicación típica | Calidad | Preparación necesaria |
> | :--- | :--- | :--- | :--- |
> | **Río de montaña** | Sierra, estribaciones | Buena | Tamizar, lavar mucho |
> | **Quebrada** | Todo el país | Variable | Tamizar, lavar, seleccionar |
> | **Cantera comercial** | Cerca de ciudades | Muy buena | Lavar, a veces tamizar |
> | **Playa de río** | Costa, Amazonía | Buena | Tamizar, lavar |
> | **Ferretería** | Ciudades | Excelente | Solo lavar |
> | **Playa de mar** | Costa | Mala (sal) | NO recomendada |
> 
> **⚠️ ARENAS A EVITAR:**
> - Arena de mar (sal residual)
> - Arena con mucha arcilla (se compacta)
> - Arena de zonas contaminadas
> - Arena con mucha materia orgánica (hojas, raíces)
> 
> ---
> 
> **PROCEDIMIENTO DE TAMIZADO:**
> 
> ```text
> SISTEMA DE TAMIZADO
> 
>     Arena sin clasificar
>            │
>            ▼
> 
> ┌─────────────────────────┐
> │ TAMIZ 1 (Malla 2mm)    │ ──► Grava y piedras (descartar o
> │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓    │     usar como grava gruesa)
> └───────────┬─────────────┘
>             │ Pasa
>             ▼
> ┌─────────────────────────┐
> │ TAMIZ 2 (Malla 1mm)    │ ──► Arena gruesa 1-2mm
> │ ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒    │     (separar para capa soporte)
> └───────────┬─────────────┘
>             │ Pasa
>             ▼
> ┌─────────────────────────┐
> │ TAMIZ 3 (Malla 0.5mm)  │ ──► Arena media 0.5-1mm
> │ ░░░░░░░░░░░░░░░░░░░    │     (usar como soporte)
> └───────────┬─────────────┘
>             │ Pasa
>             ▼
> Arena fina <0.5mm (capa principal de filtración)
> ```
> 
> **TIEMPO ESTIMADO DE PREPARACIÓN DE ARENA:**
> 
> | Actividad | Tiempo (para 100 kg) |
> | :--- | :---: |
> | Recolección | 1-2 horas |
> | Tamizado | 2-3 horas |
> | Lavado | 3-5 horas |
> | Secado (opcional) | 1-2 días |
> | **TOTAL** | **6-10 horas + secado** |
> 
> **💡 CONSEJO:** Prepara la arena con anticipación. Puedes almacenarla húmeda o seca hasta que construyas el filtro.

---

### 2.3 La Grava — Capas de Soporte y Drenaje

> [!note]- 🪨 SELECCIÓN Y PREPARACIÓN DE GRAVA
> 
> **FUNCIÓN DE LA GRAVA:**
> La grava cumple dos funciones críticas:
> 1. **Soporte**: Evita que la arena fina caiga al fondo y tape la salida
> 2. **Drenaje**: Permite que el agua fluya hacia el tubo de salida
> 
> **ESPECIFICACIONES DE GRAVA:**
> 
> | Capa | Tamaño | Cantidad (Tanque 200L) | Cantidad (Bidón 60L) |
> | :--- | :--- | :---: | :---: |
> | Piedras drenaje | 12-20 mm | 10-15 kg | 4-6 kg |
> | Grava gruesa | 6-12 mm | 8-12 kg | 3-5 kg |
> | Grava fina | 2-6 mm | 8-12 kg | 3-5 kg |
> 
> **FUENTES DE GRAVA EN ECUADOR:**
> 
> | Fuente | Calidad | Preparación |
> | :--- | :--- | :--- |
> | Río/quebrada | Buena | Lavar, clasificar por tamaño |
> | Cantera | Muy buena | Solo lavar |
> | Ferretería | Excelente | Lavar ligeramente |
> | Ladrillo/teja rota | Aceptable | Romper, lavar bien |
> 
> **PREPARACIÓN DE GRAVA:**
> 1. **Clasificar por tamaño** (a mano o con tamices grandes)
> 2. **Lavar** (igual que arena, pero más fácil — menos lavados)
> 3. **Verificar** que no haya materia orgánica
> 
> **⚠️ GRAVA A EVITAR:**
> - Caliza muy blanda (se deshace)
> - Piedras con mucho hierro oxidado
> - Material con contaminantes químicos

---

### 2.4 El Sistema de Salida

> [!note]- 🚿 TUBO DE SALIDA Y DIFUSOR
> 
> **TUBO DE SALIDA:**
> 
> ```text
> CONFIGURACIÓN DEL TUBO DE SALIDA
> 
> VISTA LATERAL DEL FILTRO:
> 
> ┌────────────────────────────────────────┐
> │                                        │
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░          │ ← Arena
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░          │
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░          │
> │ ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒          │ ← Grava
> │ ● ● ● ● ● ● ● ● ● ● ●                  │ ← Piedras
> │ ● ● ●┌─────────────┐● ● ● ●            │
> │ ● ● ●│ ════════════╪════════════┼──► SALIDA
> │      └─────────────┘                    │
> └────────────────────────────────────────┘
>        │
>        │ Tubo con ranuras
>        │ o perforaciones
>        │
> ┌────────┴────────┐
> │ DETALLE DEL     │
> │ TUBO DENTRO     │
> │                 │
> │ ════╪═══╪═══    │ ← Ranuras permiten
> │     │   │       │ entrada de agua
> │ ════╪═══╪═══    │ pero no grava
> │                 │
> └─────────────────┘
> ```
> 
> **OPCIONES DE MATERIAL:**
> 
> | Material | Ventajas | Desventajas | Disponibilidad |
> | :--- | :--- | :--- | :--- |
> | **PVC 3/4"** | Duradero, fácil de trabajar | Requiere herramientas | Alta |
> | **PVC 1/2"** | Más económico | Menor flujo | Alta |
> | **Manguera plástica** | Flexible, fácil instalar | Menos durable, puede aplastar | Alta |
> | **Bambú** | Natural, gratis | Se pudre eventualmente | Media |
> | **Carrizo** | Natural, gratis | Frágil, corta vida | Alta (sierra) |

---

### 2.5 Lista Completa de Materiales

> [!tip]- 📋 LISTA DE COMPRAS/RECOLECCIÓN
> 
> **PARA FILTRO EN TANQUE 200L (Familia 8-12 personas):**
> 
> ```text
> ╔════════════════════════════════════════════════════════════════════════════╗
> ║ LISTA DE MATERIALES — FILTRO BIOSAND 200L                                  ║
> ╠════════════════════════════════════════════════════════════════════════════╣
> ║                                                                            ║
> ║ CONTENEDOR Y ACCESORIOS                                                    ║
> ║ ────────────────────────                                                   ║
> ║ [ ] Tanque plástico 200L con tapa                      1 unidad            ║
> ║ [ ] Tubo PVC 3/4" o 1/2"                              1 metro              ║
> ║ [ ] Codo PVC 3/4" o 1/2"                              2 unidades           ║
> ║ [ ] Adaptador/conector para tanque                     1 unidad            ║
> ║ [ ] Teflón o sellador de roscas                        1 rollo             ║
> ║ [ ] Plato plástico para difusor (D: 25-30cm)          1 unidad             ║
> ║                                                                            ║
> ║ ARENA                                                                      ║
> ║ ─────                                                                      ║
> ║ [ ] Arena fina (0.15-0.35 mm) — LAVADA               100-120 kg            ║
> ║ [ ] Arena gruesa (0.5-1.0 mm) — LAVADA                20-30 kg             ║
> ║                                                                            ║
> ║ GRAVA                                                                      ║
> ║ ─────                                                                      ║
> ║ [ ] Grava fina (2-6 mm) — LAVADA                      8-12 kg              ║
> ║ [ ] Grava gruesa (6-12 mm) — LAVADA                   8-12 kg              ║
> ║ [ ] Piedras de drenaje (12-20 mm) — LAVADAS          10-15 kg              ║
> ║                                                                            ║
> ║ HERRAMIENTAS                                                               ║
> ║ ────────────                                                               ║
> ║ [ ] Sierra para PVC (o serrucho fino)                  1                   ║
> ║ [ ] Taladro con broca de 20-25mm (o clavo grande + martillo) 1            ║
> ║ [ ] Cinta métrica                                      1                   ║
> ║ [ ] Marcador permanente                                1                   ║
> ║ [ ] Cubetas/baldes para lavar arena                   3-4                  ║
> ║ [ ] Tamices (ver sección 2.2)                         3 tamaños            ║
> ║ [ ] Guantes de trabajo                                1 par                ║
> ║                                                                            ║
> ║ PARA OPERACIÓN                                                            ║
> ║ ──────────────                                                            ║
> ║ [ ] Recipiente para verter agua (5-10L)               1                   ║
> ║ [ ] Recipiente para recibir agua filtrada             1                   ║
> ║ [ ] Cronómetro o reloj                                1                   ║
> ║ [ ] Recipiente medidor (1 litro)                      1                   ║
> ║                                                                            ║
> ╚════════════════════════════════════════════════════════════════════════════╝
> ```

---

## 📐 3.0 CONSTRUCCIÓN PASO A PASO

### 3.1 Diagrama General del Filtro Terminado

```text
              FILTRO BIOSAND — DIAGRAMA COMPLETO

                        Tapa (removible)
                    ╔═══════════════════════╗
                    ║                       ║
          ─────────►║   DIFUSOR ENTRADA     ║ ← Plato perforado
                    ║     (flotante)        ║
                    ╠═══════════════════════╣
                    ║ ~~~~~~~~~~~~~~~~~~~~~~║ ← Nivel de agua
                    ║ ~~~~~~~ 5-10 cm ~~~~~║    estancada
                    ║ ~~~~~~~~~~~~~~~~~~~~~~║
    ┌───────────────╫───────────────────────╫───────────────────┐
    │               ║                       ║                   │
    │ ESPACIO       ║░░░░░░░░░░░░░░░░░░░░░░░║    "Schmutzdecke" │
    │ DE AGUA       ║░ ARENA FINA (40-50cm) ░║    (capa biológica)│
    │               ║░░░░░░░░░░░░░░░░░░░░░░░║    se forma aquí  │
    │               ║░░░░░░░░░░░░░░░░░░░░░░░║                   │
    │               ║░░░░░░░░░░░░░░░░░░░░░░░║                   │
    │               ╠═══════════════════════╣                   │
    │               ║▒▒▒ ARENA GRUESA ▒▒▒▒▒▒║ 5 cm              │
    │               ╠═══════════════════════╣                   │
    │               ║▓▓▓ GRAVA FINA ▓▓▓▓▓▓▓▓║ 5 cm              │
    │               ╠═══════════════════════╣                   │
    │               ║███ GRAVA GRUESA ██████║ 5 cm              │
    │               ╠═══════════════════════╣                   │
    │    Altura     ║●  ● PIEDRAS ●  ●  ●  ●║ 5 cm              │
    │    total:     ║ ●  ● DRENAJE ●  ●  ● ║                   │
    │    80-90 cm   ║●═══════════════════●═╬══════════════════►│
    │               ║     TUBO SALIDA      ║      │             │
    │               ╚══════════════════════╝      │             │
    │                                              │             │
    │                                    Tubo 3/4" │             │
    │                                    con ranuras             │
    │                                              │             │
    │                                              ▼             │
    │                                    ┌─────────────┐         │
    │                                    │  Recipiente │         │
    │                                    │   receptor  │         │
    │                                    └─────────────┘         │
    └─────────────────────────────────────────────────────────────┘

                          BASE ESTABLE
                    (ladrillos, piedras, madera)

    FLUJO DEL AGUA:

    1. Agua entra por arriba, atraviesa difusor
    2. Pasa lentamente por arena fina (filtración biológica)
    3. Cruza capas de soporte (evita arrastre de arena)
    4. Sale por tubo perforado entre piedras de drenaje
```

---

### 3.2 Fase 1: Preparación del Contenedor

> [!abstract]- 🔧 PROCEDIMIENTO FASE 1: CONTENEDOR
> 
> **TIEMPO ESTIMADO:** 30-60 minutos
> 
> **Paso 1.1: Limpiar el contenedor**
> 
> ```text
> LIMPIEZA DEL CONTENEDOR
> 
> 1. Si es reciclado, identificar uso anterior:
>    ✓ Apto: alimentos, agua, bebidas
>    ✗ NO apto: químicos, combustibles, pinturas
> 
> 2. Lavar interior con agua y jabón
> 
> 3. Enjuagar abundantemente (mínimo 3 veces)
> 
> 4. Si olores persisten:
>    • Llenar con agua + bicarbonato
>    • Dejar 24 horas
>    • Enjuagar
> 
> 5. Dejar secar al sol (UV ayuda a desinfectar)
> ```
> 
> **Paso 1.2: Marcar posición del tubo de salida**
> 
> ```text
> UBICACIÓN DEL ORIFICIO DE SALIDA
> 
> Vista lateral del contenedor:
> 
>     ┌──────────────────────────────┐
>     │                              │
>     │                              │
>     │                              │
>     │                              │
>     │                              │
>     │                              │
>     │                              │
>     │                              │
>     │      ● ←── AQUÍ              │ 8-10 cm desde
>     │                              │ el fondo
>     └──────────────────────────────┘
>            ▲
>            │
>     Base del contenedor
> 
> IMPORTANTE:
> • Medir desde el INTERIOR del fondo
> • Marcar con marcador permanente
> • Verificar que el área esté libre de refuerzos/nervaduras
> ```
> 
> **Paso 1.3: Instalar tubo de salida**
> 
> ```text
> MÉTODO 1: CON ADAPTADOR ROSCADO (mejor)
> 
> EXTERIOR │ INTERIOR
>          │
>  ┌────┐ │ ┌────────────────────────
>  │Tuerca │ │ Adaptador ═══════════ Tubo con
>  │externa│ │ roscado ═══════════ ranuras
>  └────┘ │ └────────────────────────
>          │
>    ─────┼───── Pared del tanque
>         │
> 
> 6. Roscar adaptador en orificio
> 7. Poner empaque o teflón
> 8. Ajustar tuerca externa
> 9. Conectar tubo interior
> ```

---

## 📋 4.0 PUESTA EN MARCHA Y MADURACIÓN

### 4.1 El Período de Maduración — Por Qué Es Crítico

> [!danger]- 🔴 CONCEPTO FUNDAMENTAL: LA SCHMUTZDECKE
> 
> Un filtro biosand NUEVO no es efectivo. Necesita desarrollar una capa biológica viva llamada **Schmutzdecke** (del alemán: "capa de suciedad").
> 
> **¿Qué es la Schmutzdecke?**
> - Comunidad de microorganismos benéficos
> - Vive en los primeros 1-2 cm de arena
> - Se alimenta de los patógenos del agua
> - Es la "magia" que hace funcionar el filtro
> 
> **Sin Schmutzdecke madura:**
> - Remoción de bacterias: ~30-50%
> - Remoción de parásitos: ~70-80%
> 
> **Con Schmutzdecke madura:**
> - Remoción de bacterias: ~90-99%
> - Remoción de parásitos: ~99%+

---

### 4.2 Procedimiento de Puesta en Marcha

> [!note]- 🔧 PROTOCOLO: Puesta en Marcha del Filtro Nuevo
> 
> **DÍA 0: INSTALACIÓN INICIAL**
> 
> | Hora | Acción | Verificación |
> | :--- | :--- | :--- |
> | 0:00 | Destapar tubo de salida | Agua debe empezar a fluir |
> | 0:15 | Medir flujo inicial | Anotar: \_\_\_ L/min |
> | 0:30 | Dejar que se estabilice el nivel | Agua 5 cm sobre arena |
> | 1:00 | Verificar que no hay fugas | Inspeccionar todo el contenedor |
> 
> **DÍAS 1-21: PERÍODO DE MADURACIÓN**
> 
> ```text
> PROTOCOLO DE ALIMENTACIÓN DURANTE MADURACIÓN
> 
> ╔═════════════════════════════════════════════════════════╗
> ║ REGLA DE ORO: Alimentar el filtro TODOS LOS DÍAS       ║
> ║                                                         ║
> ║ La schmutzdecke necesita:                               ║
> ║ • Agua fluyendo (trae oxígeno)                         ║
> ║ • Nutrientes (vienen con el agua cruda)                ║
> ║ • Tiempo (mínimo 21 días)                              ║
> ╚═════════════════════════════════════════════════════════╝
> 
> CANTIDAD DIARIA DE ALIMENTACIÓN:
> 
> Tamaño filtro │ Agua diaria mínima │ Ideal
> ──────────────┼────────────────────┼─────────
> Pequeño (20L) │ 5-10 L             │ 10-15 L
> Mediano (60L) │ 10-20 L            │ 20-40 L
> Grande (100L+)│ 20-40 L            │ 40-80 L
> 
> HORARIO RECOMENDADO:
> • Mañana: Una alimentación
> • Tarde: Segunda alimentación (si es posible)
> • Mínimo: UNA vez al día, sin falta
> ```
> 
> **DURANTE LA MADURACIÓN — QUÉ HACER CON EL AGUA:**
> 
> | Días | Calidad del Agua de Salida | Uso Permitido |
> | :--- | :--- | :--- |
> | 1-7 | Turbia ocasionalmente, microbiología dudosa | Riego, lavado, animales (hervir primero para humanos) |
> | 8-14 | Más clara, microbiología mejorando | Cocinar (hervir), lavado |
> | 15-21 | Clara, microbiología buena | Beber SOLO si se desinfecta después |
> | 21+ | Clara, microbiología excelente | Beber con desinfección (hervido/cloro/SODIS) |
> 
> ⚠️ **IMPORTANTE:** Incluso con filtro maduro, SIEMPRE desinfectar antes de consumir.

---

## 📋 5.0 OPERACIÓN DIARIA

### 5.1 Rutina de Operación

> [!note]- 📅 PROTOCOLO DE OPERACIÓN DIARIA
> 
> **RUTINA DIARIA MÍNIMA:**
> 
> ```text
> OPERACIÓN DIARIA DEL FILTRO BIOSAND
> 
> ┌──────────────────────────────────────────────────────────┐
> │ MAÑANA (Alimentación principal)                         │
> │                                                          │
> │ □ Verificar nivel de agua sobre arena (debe ser 5 cm)   │
> │ □ Preparar agua cruda del día                           │
> │ □ Verter lentamente sobre el difusor                    │
> │ □ Observar flujo de salida                              │
> │ □ Recolectar agua filtrada                              │
> │ □ DESINFECTAR el agua recolectada                       │
> │ □ Almacenar en recipiente limpio                        │
> │                                                          │
> │ TARDE (si es necesario más agua)                        │
> │                                                          │
> │ □ Repetir alimentación                                  │
> │ □ Verificar que el nivel no baje demasiado              │
> │                                                          │
> │ CADA 3 DÍAS                                             │
> │                                                          │
> │ □ Medir flujo (debe ser 0.2-0.6 L/min)                  │
> │ □ Verificar aspecto de la superficie                    │
> │ □ Anotar en registro                                    │
> └──────────────────────────────────────────────────────────┘
> ```

---

### 5.2 Medición del Flujo

> [!note]- 📏 CÓMO MEDIR EL FLUJO
> 
> **MÉTODO DE MEDICIÓN:**
> 
> ```text
> MEDICIÓN DEL FLUJO DEL FILTRO
> 
> MATERIALES:
> • Recipiente de volumen conocido (1 litro ideal)
> • Reloj o cronómetro
> • Registro para anotar
> 
> PROCEDIMIENTO:
> 
> 1. Alimentar el filtro hasta nivel normal
> 
> 2. Esperar a que el flujo se estabilice (2-3 minutos)
> 
> 3. Colocar recipiente bajo la salida
>    ┌─────────────────┐
>    │                 │
>    │ FILTRO          │
>    │                 │
>    └────────●────────┘
>             │
>             ▼
>    ┌──────────┐
>    │ 1 LITRO  │ ← Iniciar cronómetro
>    │          │ cuando empieza a llenar
>    └──────────┘
> 
> 4. Medir tiempo para llenar 1 litro
> 
> 5. Calcular flujo:
>    Flujo (L/min) = 60 ÷ segundos para llenar 1L
> 
> EJEMPLO:
> Si tarda 120 segundos en llenar 1 litro:
> Flujo = 60 ÷ 120 = 0.5 L/min ✓
> ```
> 
> **INTERPRETACIÓN DEL FLUJO:**
> 
> | Flujo (L/min) | Estado | Acción |
> | :--- | :--- | :--- |
> | > 1.0 | 🔴 Muy rápido | Filtro nuevo o dañado — no usar sin desinfección adicional |
> | 0.6 - 1.0 | 🟡 Rápido | Normal primeras semanas — monitorear |
> | 0.4 - 0.6 | 🟢 Óptimo | Filtro funcionando bien |
> | 0.2 - 0.4 | 🟢 Bueno | Filtro maduro y funcionando |
> | 0.1 - 0.2 | 🟡 Lento | Considerar limpieza pronto |
> | < 0.1 | 🔴 Muy lento | Limpieza necesaria ahora |

---

## 📋 6.0 MANTENIMIENTO DEL FILTRO

### 6.1 Mantenimiento Rutinario

> [!note]- 🔧 CALENDARIO DE MANTENIMIENTO
> 
> **MANTENIMIENTO DIARIO:**
> 
> | Tarea | Tiempo | Verificación |
> | :--- | :---: | :--- |
> | Verificar nivel de agua | 1 min | ≥5 cm sobre arena |
> | Alimentar el filtro | 10-20 min | Agua cruda fresca |
> | Observar flujo de salida | 2 min | Debe fluir constante |
> | Verificar que no hay fugas | 1 min | Sin goteos en uniones |
> | Inspeccionar difusor | 1 min | En posición correcta |
> 
> **MANTENIMIENTO SEMANAL:**
> 
> | Tarea | Tiempo | Procedimiento |
> | :--- | :---: | :--- |
> | Medir flujo | 5 min | Ver sección 5.2 |
> | Inspeccionar superficie de arena | 5 min | Buscar canales, huecos |
> | Limpiar exterior del contenedor | 10 min | Agua y trapo |
> | Verificar tubo de salida | 5 min | Sin obstrucciones |
> | Registrar en bitácora | 5 min | Flujo, observaciones |

---

### 6.2 Limpieza de la Superficie (Técnica Crítica)

> [!warning]- 🔴 LA TÉCNICA DE LIMPIEZA DETERMINA SI EL FILTRO SIGUE FUNCIONANDO
> 
> Una limpieza incorrecta puede:
> - Destruir la schmutzdecke (semanas para recuperar)
> - Mezclar las capas de arena (filtro dañado permanentemente)
> - Introducir contaminación
> 
> **Sigue las instrucciones EXACTAMENTE.**

> [!note]- 🔧 PROCEDIMIENTO: Limpieza Correcta de Superficie
> 
> **CUÁNDO LIMPIAR:**
> 
> ```text
> INDICADORES DE NECESIDAD DE LIMPIEZA
> 
> ✅ LIMPIAR CUANDO:
> • Flujo < 0.2 L/min (muy lento)
> • El agua tarda más de 1 hora en bajar 10 cm
> • Capa visible de sedimento grueso en superficie
> 
> ❌ NO LIMPIAR SI:
> • Flujo está entre 0.2-0.6 L/min (normal)
> • Solo quieres "mantener limpio" (innecesario)
> • Han pasado menos de 2-3 semanas desde última limpieza
> 
> ⚠️ Limpiar demasiado frecuente DAÑA el filtro porque no permite
> que la schmutzdecke madure
> ```
> 
> **MÉTODO DE LIMPIEZA "SWIRL AND DUMP" (Revolver y Decantar):**
> 
> ```text
> TÉCNICA SWIRL AND DUMP
> 
> PASO 1: Bajar el nivel de agua
> 
> ┌─────────────────────────────────┐
> │                                 │
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   │ ← Nivel normal
> │ ═══════════════════════════     │
> │ █████████████████████████████   │
> │ █████████████████████████████   │
> └─────────────────────────────────┘
>         │
>         ▼ Dejar que baje naturalmente
>           (NO drenar completamente)
> ┌─────────────────────────────────┐
> │                                 │
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   │ ← Agua a 2-3 cm
> │ ═══════════════════════════     │ sobre arena
> │ █████████████████████████████   │
> └─────────────────────────────────┘
> 
> ⚠️ NUNCA dejar que el agua baje debajo de la arena
> ```
> 
> **PASO 2: Revolver suavemente la superficie**
> 
> ```text
> ┌─────────────────────────────────┐
> │                                 │
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   │
> │ ┌─────────┐                     │
> │ │ MANO    │ ← Mano limpia o     │
> │ │ (limpia)│ palo suave          │
> │ └────┬────┘                     │
> │      │                          │
> │ ═══════↺↺↺↺↺↺═════════════     │ ← Revolver solo
> │ █████████████████████████████   │ 2-3 cm superiores
> │ █████████████████████████████   │
> └─────────────────────────────────┘
> 
> TÉCNICA:
> • Movimientos circulares suaves
> • Solo afectar los 2-3 cm superiores
> • NO hundir la mano/palo profundamente
> • Duración: 20-30 segundos
> 
> El objetivo es suspender el sedimento acumulado
> en la superficie, NO remover arena
> ```

---

## 📋 7.0 TROUBLESHOOTING COMPLETO

> [!abstract]- 🔧 TABLA MAESTRA DE TROUBLESHOOTING
> 
> | SÍNTOMA | CAUSA PROBABLE | VERIFICACIÓN | SOLUCIÓN | URGENCIA |
> | :--- | :--- | :--- | :--- | :---: |
> | **Flujo <0.1 L/min** | Superficie muy taponada | Inspeccionar capa superficial | Limpieza swirl-dump | 🔴 Alta |
> | **Flujo 0.1-0.2 L/min** | Acumulación normal | Medir semanalmente | Programar limpieza | 🟡 Media |
> | **Flujo >1.0 L/min** | Canales, arena gruesa | Verter agua y observar | Revolver superficie, añadir arena fina | 🔴 Alta |
> | **Agua turbia constante** | Arena mal lavada | Comparar entrada/salida | Reemplazar arena, lavar mejor | 🟠 Alta |
> | **Agua turbia esporádica** | Alimentación violenta | Observar al alimentar | Usar difusor, verter lento | 🟡 Media |
> | **Olor a sulfuro** | Anoxia | Verificar frecuencia alimentación | Alimentar más seguido | 🔴 Alta |
> | **Olor a tierra** | Normal | — | Ninguna (es normal) | 🟢 Baja |
> | **Nivel baja rápido** | Fuga | Inspección visual | Sellar grietas | 🔴 Alta |
> 
> **CÓDIGO DE URGENCIA:**
> - 🟢 Baja: Resolver en próximo mantenimiento programado
> - 🟡 Media: Resolver esta semana
> - 🟠 Alta: Resolver en 1-2 días
> - 🔴 Crítica: Resolver HOY, no usar agua sin desinfección extra

---

## 📋 8.0 VERIFICACIÓN FINAL Y CIERRE

### 8.1 Checklist de Construcción Completa

> [!success]- ✅ CHECKLIST FINAL — Verificar Antes de Usar
> 
> ```text
> ╔══════════════════════════════════════════════════════════════════════╗
> ║                                                                      ║
> ║ CHECKLIST DE VERIFICACIÓN — FILTRO BIOSAND                          ║
> ║                                                                      ║
> ╠══════════════════════════════════════════════════════════════════════╣
> ║                                                                      ║
> ║ CONSTRUCCIÓN:                                                       ║
> ║ [ ] Contenedor limpio y sin fugas                                   ║
> ║ [ ] Tubo de salida instalado a 5-7 cm del fondo                     ║
> ║ [ ] Tubo de salida sellado correctamente                            ║
> ║ [ ] Malla en el tubo de salida                                      ║
> ║                                                                      ║
> ║ CAPAS (de abajo hacia arriba):                                      ║
> ║ [ ] Grava gruesa: 5 cm (10-20 mm)                                   ║
> ║ [ ] Grava fina: 5 cm (5-10 mm)                                      ║
> ║ [ ] Arena gruesa: 5 cm (1-2 mm)                                     ║
> ║ [ ] Arena fina: 45-50 cm (0.15-0.5 mm)                              ║
> ║ [ ] Capas separadas, no mezcladas                                   ║
> ║                                                                      ║
> ║ MATERIALES:                                                         ║
> ║ [ ] Arena lavada hasta que agua salió clara                         ║
> ║ [ ] Grava lavada y limpia                                           ║
> ║ [ ] Sin materia orgánica visible                                    ║
> ║                                                                      ║
> ║ AGUA:                                                               ║
> ║ [ ] Nivel de agua 5 cm sobre arena                                  ║
> ║ [ ] Difusor instalado                                               ║
> ║ [ ] Espacio libre arriba: 10-15 cm                                  ║
> ║                                                                      ║
> ║ FUNCIONAMIENTO:                                                     ║
> ║ [ ] Flujo inicial medido: ______ L/min                              ║
> ║ [ ] Sin fugas visibles                                              ║
> ║ [ ] Agua de salida razonablemente clara                             ║
> ║                                                                      ║
> ║ MADURACIÓN:                                                         ║
> ║ [ ] Fecha de inicio de maduración: ___/___/______                   ║
> ║ [ ] Plan de alimentación diaria establecido                         ║
> ║ [ ] Método de desinfección decidido                                 ║
> ║ [ ] Fecha estimada de maduración: ___/___/______ (21 días)          ║
> ║                                                                      ║
> ╠══════════════════════════════════════════════════════════════════════╣
> ║                                                                      ║
> ║ FILTRO APROBADO: [ ] SÍ [ ] NO (corregir problemas primero)         ║
> ║                                                                      ║
> ║ Fecha: ___/___/______                                                ║
> ║ Verificado por: ____________________________                         ║
> ║                                                                      ║
> ╚══════════════════════════════════════════════════════════════════════╝
> ```

---

### 8.3 Resumen de Datos Clave

> [!tip]- 📊 DATOS DE REFERENCIA RÁPIDA
> 
> **DIMENSIONES ESTÁNDAR:**
> 
> | Componente | Especificación |
> | :--- | :--- |
> | Altura total interna | 75-85 cm |
> | Diámetro interno | 30-40 cm |
> | Grava gruesa | 5 cm (10-20 mm) |
> | Grava fina | 5 cm (5-10 mm) |
> | Arena gruesa | 5 cm (1-2 mm) |
> | Arena fina | 45-50 cm (0.15-0.5 mm) |
> | Agua sobre arena | 5 cm (permanente) |
> | Espacio libre | 10-15 cm |
> | Tubo de salida | 5-7 cm del fondo |
> 
> **PARÁMETROS OPERACIONALES:**
> 
> | Parámetro | Valor Óptimo | Rango Aceptable |
> | :--- | :--- | :--- |
> | Flujo | 0.4 L/min | 0.2-0.6 L/min |
> | Alimentación diaria | 20-40 L | Mínimo 10 L |
> | Período maduración | 21 días | 14-28 días |
> | Limpieza superficie | Mensual | Cuando flujo <0.2 |
> | Vida útil | 10+ años | Con mantenimiento |
> 
> **EFICIENCIA DE REMOCIÓN (con schmutzdecke madura):**
> 
> | Contaminante | Remoción |
> | :--- | :---: |
> | Turbidez | 95%+ |
> | Bacterias | 90-99% |
> | Protozoos (Giardia, Crypto) | 99%+ |
> | Virus | 70-90% |
> | Helmintos | 99%+ |
> | Hierro | 90%+ |
> 
> ⚠️ **SIEMPRE desinfectar después de filtrar**

---

## 📚 DOCUMENTOS RELACIONADOS

> [!abstract]- 🔗 NAVEGACIÓN
> 
> **📂 Documento padre:**
> - [[PC-2.5 Potabilización de Agua - Métodos Múltiples]]
> 
> **📄 Procedimientos relacionados:**
> - [[NPE-2.5.2 Filtración con Cerámica (Filtro de Vela)]]
> - [[NPE-2.5.3 Desinfección Solar (SODIS)]]
> - [[NPE-2.5.4 Hervido Eficiente con Estufa Rocket]]
> - [[NPE-2.5.5 Cloración con Hipoclorito Casero]]
> - [[NPE-2.5.7 Carbón Activado - Producción y Uso en Filtración]]
> - [[NPE-2.5.8 Sedimentación y Floculación Natural]]
> 
> **📚 Notas técnicas de apoyo:**
> - [[NTA-2.5.1 Indicadores de Calidad de Agua (Visual, Olfativo, Biológico)]]
> - [[NTA-2.5.7 Ciencia del Filtro Biosand - La Schmutzdecke]]
> - [[NTR-2.5.4 Flujos Óptimos de Filtro Biosand - Diagnóstico]]

---

## 🔗 NAVEGACIÓN

> [!info]- 🧭 DIRECCIÓN
> 
> | ⬅️ Anterior | 🏠 Protocolo Padre | ➡️ Siguiente |
> | :--- | :--- | :--- |
> | [[PC-2.5 Potabilización de Agua]] | [[PC-2.5 Potabilización de Agua]] | [[NPE-2.5.2 Filtración con Cerámica]] |

---

> [!note]- 📄 METADATOS DEL DOCUMENTO
> 
> ```text
> ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> NPE-2.5.1 | Filtración con Arena y Grava (Filtro Biosand) | Proyecto Cassandra
> Versión 1.0-Piedra_Rosetta | Estado: COMPLETO
> 
>                     ╔═══════════════════════════════════════════╗
>                     ║                                           ║
>                     ║   🏺 FILTRO BIOSAND = PRIMERA BARRERA    ║
>                     ║                                           ║
>                     ║   Remueve lo que puedes ver.             ║
>                     ║   Remueve mucho de lo que NO puedes ver. ║
>                     ║   Pero SIEMPRE desinfecta después.       ║
>                     ║                                           ║
>                     ╚═══════════════════════════════════════════╝
> 
> CONSTRUIR - MADURAR - MANTENER - NUNCA DEJAR SECAR
> ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> ```