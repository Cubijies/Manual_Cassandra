---
id: KIR-04
titulo: Alimentación de Emergencia
subtitulo: Obtención de alimentos en las primeras 72 horas
tipo: Kit de Intervención Rápida
capitulo: KIR
seccion: KIR-04
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-05-29
prioridad: MEDIA
nivel_criticidad: IMPORTANTE
complejidad: Intermedio
dificultad: Media
nivel_riesgo: Alto
categorias:
  - Emergencia Inmediata
  - Alimentacion
  - Recoleccion
  - Supervivencia Basica
tags:
  - piedra-rosetta
  - kit-intervencion-rapida
  - alimentacion
  - emergencia
  - recoleccion
  - insectos
  - plantas-comestibles
  - caza
  - bioacumulacion
  - cesio-137
  - yodo-131
  - estroncio-90
  - pelado-radical
  - racionamiento
  - despensa-sellada
  - bloqueo-tiroideo-alimentario
alias:
  - Comida de Emergencia
  - Emergency Food
  - Alimentacion de Supervivencia
conexiones:
  padre: []
  hermanas:
    - KIR-00
    - KIR-01
    - KIR-02
    - KIR-03
    - KIR-05
  hijas:
    - NPE-KIR-04.4
    - NTA-KIR-04.3
    - NPE-KIR-04.5
    - NPE-KIR-04.6
    - NPE-KIR-04.7
    - NPE-KIR-04.8
    - NTA-KIR-04.4
    - NTA-KIR-04.5
    - NTA-KIR-04.6
    - NTA-KIR-04.7
    - NTR-KIR-04.1
    - NTR-KIR-04.2
    - NTR-KIR-04.3
protocolo_padre: ""
prerequisitos:
  - KIR-00
  - KIR-01
conceptos_relacionados:
  - PC-14.4
  - PC-14.5
  - NTA-KIR-00.3
  - CON-92
usado_en:
  - PC-16.0
advertencia: |
  ALIMENTACION: ULTIMA PRIORIDAD EN EMERGENCIA
  El cuerpo humano puede sobrevivir 3 SEMANAS sin comida.
  Priorizar SIEMPRE: Seguridad -> Refugio -> Agua -> LUEGO Comida
  ADVERTENCIAS CRITICAS:
  - NUNCA comer plantas sin identificacion positiva 100%
  - La busqueda de comida gasta calorias - calcular si vale
  - En emergencias cortas (<72h), el ayuno es seguro
  - El agua es SIEMPRE mas importante que la comida
contexto_aplicacion: |
  Protocolo para las primeras 72 horas cuando no hay acceso a
  alimentos preparados. Cubre: racionar reservas existentes,
  fuentes de alta seguridad (insectos), y principios basicos
  de recoleccion. Para tecnicas avanzadas, ver Cap. 14.
ambito_geografico:
  zona_primaria: Ecuador
  zonas_aplicacion:
    - Costa ecuatoriana
    - Sierra ecuatoriana
    - Amazonia ecuatoriana
  clima_optimo: {}
relevancia_supervivencia:
  justificacion: |
    Aunque la comida es la ultima prioridad en emergencias cortas,
    en situaciones prolongadas se vuelve critica. Ecuador tiene
    abundantes recursos alimenticios silvestres para quien sabe
    identificarlos.
  valor_estrategico:
    - Extension de reservas alimenticias
    - Independencia de suministros externos
    - Moral del grupo
  tiempo_implementacion: 2-4 horas
  vida_util: Por evento
requerimientos:
  materiales_principales: []
  insumos_criticos: []
  herramientas:
    - Recipiente para recoleccion
    - Cuchillo util
  conocimientos_previos:
    - Identificacion basica de plantas deseable
  tiempo_estimado: 2-4 horas
riesgos_principales:
  - Intoxicacion por plantas mal identificadas
  - Gastar mas calorias buscando que las obtenidas
  - Enfermedades por alimentos mal preparados
  - Distraccion de prioridades mas urgentes
bibliografia:
  - Plantas Comestibles de Ecuador
  - Survival Nutrition Wilderness Medicine
fuentes_tradicionales: Conocimiento alimentario de comunidades indigenas
bibliografia_detectada: []
---
---
# 🍽️ KIR-04: ALIMENTACIÓN DE EMERGENCIA

## Forrajeo, Raciones y Prioridades Nutricionales

> [!quote]- 📜 LA VOZ DEL SOBREVIVIENTE
>
> *"Puedes vivir semanas sin comer. No pierdas energía buscando comida si no tienes agua o refugio. Pero cuando busques comida, la naturaleza provee más de lo que crees. Solo necesitas saber mirar."*  
> — Conocimiento de pueblos originarios

> [!summary]- 📑 Contenido de Esta Nota
>
> ````text
> toc
> min_depth: 1
> max_depth: 3
> ````

> [!danger]- 🔴 ANTES DE BUSCAR COMIDA
>
> **⚠️ RECUERDA LA REGLA DE LOS TRES**
>
> **Prioridad**	**Tiempo límite**	**Urgencia**
> **Aire**	3 minutos sin AIRE	🔴 Primero
> **Refugio**	3 horas sin REFUGIO (clima extremo)	🔴 Segundo
> **Agua**	3 días sin AGUA	🔴 Tercero
> **Comida**	3 semanas sin COMIDA	🟡 Cuarto
>
> La comida es la **ÚLTIMA** prioridad, no la primera.
>
> -   → Si no tienes agua segura, buscar comida te deshidratará más.
> -   → Si no tienes refugio en clima frío, buscar comida te enfriará más.


> [!danger] INVERSIÓN TOTAL DE LA DOCTRINA EN ESCENARIO NUCLEAR
> Este KIR está escrito para emergencias **térmicas/de aislamiento** (sismo, pérdida en monte, colapso urbano sin contaminación). En escenario **post-fallout las reglas se invierten completamente** y aplicar este manual tal cual **es una sentencia de muerte lenta**.
> 
> | Regla bushcraft (este KIR) | Regla nuclear (RSAF) |
> |---|---|
> | "Las plantas silvestres son tu primera fuente" | **Las plantas silvestres son las MÁS contaminadas** (hojas atrapan fallout) |
> | "Los insectos son proteína segura" | **Los insectos bioacumulan cesio/estroncio** del suelo |
> | "Pesca con anzuelo improvisado" | **Pescado de río contaminado = veneno** (sedimento concentra isótopos) |
> | "Caza pequeños mamíferos" | **Ratones/conejos comieron hierba radiactiva** = filtros del fallout |
> | "Huevos de aves silvestres" | **Aves de corral expuestas concentran yodo-131 en cáscara/yema** |
> | "Bebes agua de coco directamente" | **El coco quedó expuesto al fallout** — pelar exterior, NO beber agua si abierto pre-evento |
> | "Yuca cocida es segura" | **La raíz absorbió cesio del suelo** semanas después |
> 
> **Pregunta de cateo antes de buscar UN SOLO bocado afuera:**
> - ¿Hubo destello/hongo/ceniza/colapso radial?
>   - **NO →** sigue este KIR-04 normal.
>   - **SÍ →** salta a la sección **"FASE NUCLEAR: ALIMENTACIÓN BAJO FALLOUT"** más abajo. NO comas nada del exterior hasta haberla leído.
---
## 🧭 MAPA DE ESTE DOCUMENTO

> [!info]-
>
> ````text
> KIR-04: ALIMENTACIÓN DE EMERGENCIA
> ═══════════════════════════════════════════════════════════
>
> ┌─────────────────────────────────────────────────────────┐
> │                                                         │
> │  1. EVALUACIÓN     →  ¿Realmente necesito buscar       │
> │     INICIAL           comida ahora?                    │
> │                                                         │
> │  2. FUENTES        →  ¿Qué opciones tengo?             │
> │     DISPONIBLES       Plantas, animales, insectos      │
> │                                                         │
> │  3. REGLAS DE      →  ¿Cómo sé si algo es seguro?      │
> │     SEGURIDAD         Test de comestibilidad           │
> │                                                         │
> │  4. OBTENCIÓN      →  Técnicas de recolección,         │
> │                       trampas, pesca                    │
> │                                                         │
> │  5. PREPARACIÓN    →  Cocinar, conservar               │
> │                                                         │
> └─────────────────────────────────────────────────────────┘
> ````

## 📊 EVALUACIÓN INICIAL

> [!info]-
>
> ````text
> ¿NECESITO BUSCAR COMIDA AHORA?
> ÁRBOL DE DECISIÓN - ALIMENTACIÓN:
> ═══════════════════════════════════════════════════════════
>
> ¿Tengo agua segura para varios días?
>     │
>     ├── NO → PRIORIZA AGUA primero
>     │         (la comida puede esperar)
>     │
>     └── SÍ → ¿Tengo refugio y fuego?
>                 │
>                 ├── NO → Resolver primero
>                 │
>                 └── SÍ → ¿Tengo comida almacenada?
>                             │
>                             ├── SÍ → RACIONAR
>                             │        (no buscar más aún)
>                             │
>                             └── NO → ¿Cuánto tiempo sin comer?
>                                         │
>                                         ├── < 24 horas → Puedo esperar
>                                         │                 (buscar con calma)
>                                         │
>                                         ├── 24-72 horas → Buscar activamente
>                                         │                  pero conservar energía
>                                         │
>                                         └── > 72 horas → Prioridad alta
>                                                           (reducir actividad,
>                                                            buscar eficientemente)
>
> ═══════════════════════════════════════════════════════════
> ````


> [!warning] ANCLAJE PSICOLÓGICO — EL HAMBRE DEL DÍA 5
> Hasta el día 3 sin comer, tu cuerpo y mente funcionan bien. **Entre el día 5 y el 7 viene el quiebre ético**: empezarás a justificar comer lo prohibido ("una mordida no me hará nada", "el niño ya no aguanta", "mejor radiación que hambre").
> 
> **Es trampa neurológica del ayuno. Combátela así:**
> 
> 1. **Racionar VISIBLEMENTE.** Pon en una mesa lo que toca a cada uno HOY. Verlo calma más que pensarlo.
> 2. **3 comidas pequeñas > 1 comida grande.** El cerebro detecta "comer", no "cuánto". Una cucharada de arroz a las 7, 13 y 19 h pesa más anímicamente que una taza al mediodía.
> 3. **Bebe agua tibia con sal** antes de comer (engaña al estómago).
> 4. **Decisión del grupo en frío, NO en hambre:** TODA decisión sobre "qué vamos a permitirnos comer del exterior" se toma a las 9 a.m. después de la única ración, NUNCA a las 6 p.m. cuando el hambre habla.
> 5. **Mantra del racionamiento:** *"Hoy como poco para mañana comer algo. Dejar de racionar es dejar de planear es morir."*
> 6. **Regla del niño:** si hay menores, ellos comen primero **pero no más del 60% de su ración normal**. Sobrealimentarlos vacía la despensa y los condena igual al día 30.

## 🌿 FUENTES DE ALIMENTO

> [!info]- **Categorías por Facilidad y Riesgo**
>
> ````text
> FUENTES DE ALIMENTO - COMPARATIVA:
> ═══════════════════════════════════════════════════════════
>
> FUENTE          FACILIDAD   RIESGO    CALORÍAS   DISPONIBILIDAD
> ───────────────────────────────────────────────────────────────
> Plantas/Frutas  ⭐⭐⭐⭐    🟡 Medio   Bajo-Medio  Variable estacional
> Insectos        ⭐⭐⭐⭐    🟢 Bajo    Alto        Casi siempre
> Huevos          ⭐⭐⭐      🟢 Bajo    Alto        Estacional
> Moluscos        ⭐⭐⭐      🟡 Medio   Alto        Costa/ríos
> Pesca           ⭐⭐        🟢 Bajo    Alto        Si hay agua
> Trampas         ⭐⭐        🟢 Bajo    Alto        Variable
> Caza activa     ⭐          🟡 Medio   Alto        Difícil sin equipo
>
> RECOMENDACIÓN DE PRIORIDAD:
>   1. Plantas/frutas que CONOCES (seguras)
>   2. Insectos (abundantes, nutritivos)
>   3. Huevos y moluscos (si disponibles)
>   4. Pesca (si tienes agua y método)
>   5. Trampas (requieren tiempo y materiales)
>
> ═══════════════════════════════════════════════════════════
> ````


> [!info] INDICADOR ANALÓGICO DE BIOACUMULACIÓN (sin laboratorio)
> No tienes contador Geiger para alimentos. Sí tienes lógica de cadena trófica:
> 
> **Regla de los 4 ejes — un alimento es MÁS peligroso si:**
> 1. 📏 **Mayor superficie / volumen:** hoja > fruto > raíz. Brócoli > papa.
> 2. 📍 **Más cerca del suelo y sin techo:** hongo > planta de huerta > fruta de árbol alto.
> 3. 🍖 **Más arriba en la cadena trófica:** carnívoro > herbívoro > insecto > planta.
> 4. ⏱️ **Más tiempo expuesto post-evento:** alimento cosechado pre-evento = casi siempre seguro; alimento que creció DESPUÉS = depende del bioma y semanas transcurridas.
> 
> **Test rápido de campo (4 preguntas):**
> - [ ] ¿Estaba este alimento **bajo techo cerrado** durante el evento?
> - [ ] ¿Es un **vegetal de fruto o raíz** (no hoja, no hongo)?
> - [ ] ¿Está **más bajo en la cadena** que carne de animal expuesto?
> - [ ] ¿Lo voy a **pelar profundamente** antes de comer?
> 
> **Si tienes ≥3 sí → riesgo aceptable. Si tienes ≤2 sí → descartar o último recurso.**

## 🌱 PLANTAS SILVESTRES SEGURAS

> [!success]- **REGLA DE ORO**
>
> Si no estás 100% seguro de qué es, **NO LO COMAS**.
>
> Una intoxicación te hará perder más líquidos (vómito, diarrea) que las calorías que ganarías.

### Plantas Universalmente Seguras

> [!info]-
>
> ````text
> PLANTAS SEGURAS EN TODA LA REGIÓN:
> ═══════════════════════════════════════════════════════════
>
> ⭐ PLÁTANO/BANANO (Musa spp.)
>    Partes comestibles:
>    • Fruta (obvia)
>    • Flor (cocinar)
>    • Corazón del tallo (cocinar)
>    Disponible: Todo Ecuador, todo el año
>
> ⭐ COCO (Cocos nucifera)
>    Partes comestibles:
>    • Agua interior (directo)
>    • Pulpa (directo o cocida)
>    Disponible: Costa
>
> ⭐ PAPAYA (Carica papaya)
>    Partes comestibles:
>    • Fruta madura (directo)
>    • Fruta verde (cocinar)
>    Disponible: Costa, valles
>
> ⭐ YUCA/MANDIOCA (Manihot esculenta)
>    ⚠️ SIEMPRE COCINAR (cruda es tóxica)
>    Partes comestibles:
>    • Raíz (hervir hasta suave)
>    • Hojas jóvenes (hervir 2 veces, cambiar agua)
>    Disponible: Costa, Amazonía, valles
>
> ⭐ PALMITO (Varias palmas)
>    Partes comestibles:
>    • Corazón de la palma (directo o cocido)
>    ⚠️ Mata la palma al extraerlo
>    Disponible: Costa, Amazonía
>
> ⭐ CHONTA/PEJIBAYE (Bactris gasipaes)
>    Partes comestibles:
>    • Fruto (SIEMPRE cocinar 3+ horas)
>    Disponible: Amazonía, Costa norte
>
> ═══════════════════════════════════════════════════════════
> ````

### Por Bioma

> [!info]-
>
> ````text
> COSTA:
> ───────
> Seguras: Coco, mango, plátano, papaya, almendro de playa,
>          tamarindo, zapote, ciruela de playa
>
> SIERRA:
> ───────
> Seguras: Mora silvestre, mortiño (arándano andino),
>          taxo/tumbo, capulí, uvilla, mashua (cocida),
>          oca (cocida), melloco (cocido)
>
> AMAZONÍA:
> ─────────
> Seguras: Chonta (cocida), palmito, plátano, papaya,
>          ungurahua (fruto de palma), morete, aguaje
>          ⚠️ Muchas plantas amazónicas son tóxicas
>          ⚠️ Si no la conoces, NO LA COMAS
> ````

→ Ver [[NPE-KIR-04.1 Plantas Comestibles de Emergencia - Ecuador]]
→ Ver [[NTA-KIR-04.2 Plantas Venenosas Comunes en Ecuador]]

## 🐛 INSECTOS COMESTIBLES

> [!success]- **LOS INSECTOS SON PROTEÍNA PURA**
>
> 100g de grillos = 21g de proteína (más que carne de res)
>
> Son abundantes, fáciles de atrapar, y seguros si se cocinan.
>
> ````text
> INSECTOS SEGUROS PARA COMER:
> ═══════════════════════════════════════════════════════════
>
> ✅ SEGUROS (cocinar siempre):
>
> GRILLOS Y SALTAMONTES:
>   • Abundantes en toda la región
>   • Quitar patas y antenas antes de comer
>   • Asar en fuego o hervir
>   • Sabor: Similar a nuez
>
> LARVAS DE ESCARABAJO (chontacuros):
>   • En troncos podridos, especialmente palmas
>   • Comunes en Amazonía (chontacuro/mayón)
>   • Asar en brocheta
>   • Alto contenido graso, muy nutritivas
>
> HORMIGAS (especialmente culonas):
>   • Abundantes en Amazonía
>   • Tostar ligeramente
>   • Sabor: Ácido, similar a limón
>
> TERMITAS:
>   • En montículos o madera podrida
>   • Se pueden comer crudas (emergencia)
>   • Mejor tostadas
>   • Sabor: Suave, nutritivas
>
> LARVAS DE AVISPA (sin aguijón):
>   • En panales abandonados
>   • Asar o hervir
>   • ⚠️ Cuidado con avispas adultas
>
> ❌ EVITAR:
>
>   • Insectos de colores brillantes (pueden ser tóxicos)
>   • Insectos peludos o con espinas
>   • Insectos que huelen mal
>   • Garrapatas, chinches, moscas
>   • Cualquier insecto que no reconozcas
>
> ═══════════════════════════════════════════════════════════
> ````

## 🧪 TEST DE COMESTIBILIDAD UNIVERSAL

> [!danger]- **ÚLTIMO RECURSO - SOLO SI NO HAY OTRA OPCIÓN**
>
> Este test toma 24 horas y no es 100% seguro. Úsalo solo cuando:
>
> 1.  No tienes NINGUNA planta conocida
> 2.  Estás en riesgo real de inanición
> 3.  No hay otra opción
>
> ````text
> TEST DE COMESTIBILIDAD UNIVERSAL:
> ═══════════════════════════════════════════════════════════
>
> ⚠️ ADVERTENCIA: Este test NO detecta todas las toxinas.
>    Algunas plantas matan incluso en pequeñas cantidades.
>    SOLO usar en extrema necesidad.
>
> PASO 1: SEPARAR LA PLANTA (2 horas)
> ─────────────────────────────────────
> • Separa hojas, tallos, raíces, flores, semillas
> • Prueba solo UNA parte a la vez
> • Cada parte puede tener toxicidad diferente
>
> PASO 2: PRUEBA DE CONTACTO (8 horas)
> ─────────────────────────────────────
> • Frota la parte de la planta en tu muñeca
> • Espera 15 minutos
> • Si hay irritación, enrojecimiento, ardor → NO COMER
> • Si no hay reacción, continuar
>
> PASO 3: PRUEBA DE LABIO (15 minutos)
> ─────────────────────────────────────
> • Toca la parte de la planta con tu labio exterior
> • Espera 15 minutos
> • Si hay hormigueo, ardor, adormecimiento → NO COMER
> • Si no hay reacción, continuar
>
> PASO 4: PRUEBA DE LENGUA (15 minutos)
> ─────────────────────────────────────
> • Coloca pequeño trozo en la punta de la lengua
> • NO tragues
> • Espera 15 minutos
> • Si hay sabor muy amargo, jabonoso, ardiente → ESCUPIR
> • Si no hay reacción, continuar
>
> PASO 5: MASTICAR SIN TRAGAR (15 minutos)
> ─────────────────────────────────────
> • Mastica un pequeño bocado
> • NO tragues, solo mastica
> • Espera 15 minutos
> • Si hay sabor muy desagradable o reacción → ESCUPIR
> • Si no hay reacción, continuar
>
> PASO 6: TRAGAR PEQUEÑA CANTIDAD (8 horas)
> ─────────────────────────────────────
> • Traga solo una pequeña cantidad (cucharadita)
> • ESPERA 8 HORAS sin comer nada más
> • Si hay náusea, dolor, vómito, diarrea → INDUCIR VÓMITO
> • Si no hay reacción → Probablemente seguro
>
> PASO 7: COMER CANTIDAD MAYOR (24 horas)
> ─────────────────────────────────────
> • Come un puñado
> • Espera 24 horas observando síntomas
> • Si no hay problemas → Probablemente seguro para comer
>
> TIEMPO TOTAL: ~24 horas por CADA PARTE de CADA planta
>
> ═══════════════════════════════════════════════════════════
> ````

## 🎣 OBTENCIÓN DE PROTEÍNA ANIMAL

### Trampas Simples

> [!info]-
>
> ````text
> TRAMPAS BÁSICAS:
> ═══════════════════════════════════════════════════════════
>
> TRAMPA DE LAZO (para conejos, cuyes silvestres):
>
>     ┌─────────────────┐
>     │     árbol       │
>     │       │         │
>     │       │ cuerda  │
>     │       │         │
>     │      ○○○○       │  ← lazo en sendero de animal
>     │   ════════════  │     (el animal pasa, se ajusta)
>     │     sendero     │
>     └─────────────────┘
>
>   • Colocar en senderos visibles de animales
>   • El lazo debe quedar a la altura de la cabeza del animal
>   • Necesitas cuerda resistente o fibra vegetal
>
> TRAMPA DE CAÍDA (para roedores):
>
>     piedra pesada
>          ██
>          ██╲
>          ██ ╲
>          ██  ╲───── palito de soporte
>          ██   │
>     ════════════════
>     │    cebo     │
>     └─────────────┘
>
>   • La piedra cae cuando el animal toca el cebo
>   • Usar cebo atractivo (frutas, semillas)
>   • Revisar 2 veces al día
> ````

→ Ver [[NPE-KIR-04.2 Trampas Simples para Animales Pequeños]]

### Pesca de Emergencia

> [!info]-
>
> ````text
> PESCA SIN EQUIPO:
> ═══════════════════════════════════════════════════════════
>
> ANZUELO IMPROVISADO:
>   • Espina de árbol doblada
>   • Alfiler/imperdible
>   • Alambre doblado
>   • Hueso pequeño afilado
>
>   Forma:
>        ╱
>       │
>       │
>       ╲_____●  ← punta afilada hacia arriba
>
> LÍNEA:
>   • Hilo de ropa deshilachado
>   • Fibra vegetal trenzada
>   • Cordón de zapato
>
> CEBO:
>   • Lombrices (excavar en tierra húmeda)
>   • Insectos
>   • Tripas de otro pescado
>   • Bayas brillantes
>
> TÉCNICA DE MANO (aguas poco profundas):
>   • Buscar peces bajo rocas en ríos
>   • Mover mano lentamente debajo
>   • Agarrar rápido hacia las branquias
>
> TRAMPA DE PECES (más eficiente):
>
>     ────▶ corriente ────▶
>
>     ╔═══════════════════════╗
>     ║                       ║
>     ║     ╲       ╱         ║
>     ║      ╲     ╱          ║
>     ║       ╲   ╱           ║
>     ║        ╲ ╱            ║
>     ║         ▼             ║  ← entrada en V
>     ║      (peces           ║     los peces entran
>     ║       atrapados)      ║     pero no pueden salir
>     ║                       ║
>     ╚═══════════════════════╝
>
>   Construir con piedras en agua poco profunda
> ````

→ Ver [[NPE-KIR-04.3 Pesca de Emergencia sin Equipo]]

## 🍳 PREPARACIÓN BÁSICA

> [!info]-
>
> ````text
> REGLAS DE PREPARACIÓN:
> ═══════════════════════════════════════════════════════════
>
> SIEMPRE COCINAR:
>   ✅ Cualquier carne/pescado
>   ✅ Yuca (SIEMPRE - es tóxica cruda)
>   ✅ Huevos (prevenir salmonela)
>   ✅ Insectos (matar parásitos)
>   ✅ Moluscos (pueden tener toxinas)
>
> SE PUEDE COMER CRUDO:
>   ✅ Frutas maduras conocidas
>   ✅ Algunas hojas (si estás seguro)
>   ✅ Agua de coco
>   ✅ Termitas (en emergencia)
>
> MÉTODOS DE COCCIÓN SIN OLLAS:
>
> ASAR EN BRASA:
>   • Poner directamente sobre brasas
>   • Dar vuelta regularmente
>   • Para carne, pescado, tubérculos
>
> ASAR EN PALO:
>   • Ensartar en palo verde (no seco)
>   • Colocar sobre fuego
>   • Para carne, pescado, insectos
>
> HERVIR CON PIEDRAS CALIENTES:
>   • Calentar piedras en fuego
>   • Transferir a recipiente con agua
>   • El agua hierve alrededor de las piedras
>   • Para hacer sopas, cocinar raíces
>
> ENTERRAR EN BRASAS:
>   • Envolver alimento en hojas grandes
>   • Enterrar bajo brasas
>   • Dejar 30-60 minutos
>   • Para tubérculos, pescado entero
>
> ═══════════════════════════════════════════════════════════
> ````

## ⚠️ SEÑALES DE ALERTA

> [!danger]-
>
> ````text
> SÍNTOMAS DE INTOXICACIÓN ALIMENTARIA:
> ═══════════════════════════════════════════════════════════
>
> SI APARECEN DESPUÉS DE COMER ALGO NUEVO:
>   • Náuseas
>   • Vómito
>   • Dolor abdominal
>   • Diarrea
>   • Mareo
>   • Visión borrosa
>   • Hormigueo en boca/labios
>   • Dificultad para respirar
>
> ACCIÓN INMEDIATA:
>   1. DEJAR DE COMER ese alimento
>   2. Si fue hace menos de 1 hora: INDUCIR VÓMITO
>      (meter dedos en la garganta)
>   3. Beber MUCHA AGUA (diluir toxina)
>   4. Descansar
>   5. NO comer nada más por 24 horas
>   6. Si los síntomas son severos → Emergencia médica
>
> ⚠️ ALGUNAS TOXINAS NO TIENEN ANTÍDOTO
>    La prevención es la única protección
>
> ═══════════════════════════════════════════════════════════
> ````


## 🔴 FASE NUCLEAR: ALIMENTACIÓN BAJO FALLOUT

> [!danger] PRINCIPIO RECTOR — BIOACUMULACIÓN
> **Los isótopos radiactivos no se distribuyen uniformemente. Se CONCENTRAN subiendo por la cadena alimentaria:**
> 
> ```
>   Fallout cae al pasto (concentración 1×)
>          ↓
>   Vaca/cuy/conejo come pasto 30 días (concentración 10–30×)
>          ↓
>   Tú comes la vaca/cuy/conejo (concentración 100–300×)
>          ↓
>   Tu hueso/tiroides acumula isótopos décadas
> ```
> 
> **Regla de oro nuclear:** *"Mientras más arriba en la cadena, más concentrado. Mientras más pequeño y más vegetal, mejor."*
> 
> **JERARQUÍA INVERSA DE ALIMENTOS POST-DETONACIÓN:**

### N.1 Jerarquía de Alimentos Seguros (orden de prioridad)

> [!info] DE MÁS SEGURO A MÁS LETAL — PRIMERAS 6 SEMANAS
> | Categoría | Seguridad | Razón |
> |---|---|---|
> | 🟢🟢 **Enlatados sellados pre-evento** (atún, sardina, fréjol, choclo, sopas) | Excelente | Lata sella contra fallout |
> | 🟢🟢 **Alimentos secos en empaque sellado** (arroz, fideos, lentejas, harinas, azúcar, sal) | Excelente | Si la bolsa está intacta |
> | 🟢 **Alimentos en frasco de vidrio sellado** (mermeladas, encurtidos, miel) | Muy bueno | Solo limpiar el frasco por fuera |
> | 🟢 **Lácteos en polvo / UHT sellados** | Bueno | Calcio compite con estroncio-90 → ¡extra valioso! |
> | 🟢 **Aceite, vinagre, sal, especias selladas** | Bueno | Larga duración, calorías densas |
> | 🟡 **Frutas/verduras peladas profundamente** | Aceptable | Pelar 0,5 cm mínimo, descartar exterior |
> | 🟡 **Raíces y tubérculos cocidos** (papa, yuca, camote) profundamente pelados | Aceptable | Pelar grueso, hervir y descartar agua |
> | 🟡 **Granos sin cáscara cocidos** (arroz pelado, harina cernida) | Aceptable | Cernir y lavar con agua segura |
> | 🔴 **Hojas verdes silvestres / vegetales de hoja** | Peligroso | Mayor superficie = máximo fallout |
> | 🔴 **Hongos silvestres** | Peligroso | Hongos son **hiperconcentradores de cesio** (hasta 1000×) |
> | 🔴 **Pescado de río/lago** | Peligroso | Sedimento radiactivo acumulado |
> | 🔴 **Insectos silvestres post-evento** | Peligroso | Comieron suelo contaminado |
> | ⚫ **Carne de animal expuesto** (cuy, conejo, gallina silvestre) | Letal a mediano plazo | Bioacumulación máxima |
> | ⚫ **Leche fresca de vaca/cabra post-evento** | LETAL | Concentra yodo-131 en glándulas (cáncer tiroides en niños) |
> | ⚫ **Mariscos de zona impactada** | Letal | Filtran agua = filtran fallout |
> | ⚫ **Huesos, vísceras, médula** | Letal | Estroncio se acumula en hueso, cesio en hígado/riñón |

### N.2 Pelado Radical y Descarte Externo

> [!warning] PROTOCOLO DE PELADO ANTI-FALLOUT
> Si solo tienes alimentos expuestos, **el pelado profundo reduce 70–90% de la contaminación superficial**:
> 
> 1. **Lavar PRIMERO** con agua segura (no la de fuente contaminada).
> 2. **Pelar al menos 0,5 cm** de toda la superficie (más que un pelado normal de cocina).
> 3. **Descartar:**
>    - Toda la cáscara
>    - El primer milímetro de pulpa adherido a la cáscara
>    - Tallos y hojas exteriores
>    - Sépalos, brotes, cualquier zona de "atrape"
> 4. **Hervir** el alimento pelado, **descartar el agua de cocción** (concentra isótopos lixiviados).
> 5. **Quitarse los guantes/tela de manos** que usaste para pelar y descartarlos en zona sucia.
> 6. **Las cáscaras descartadas son residuo radiactivo** → enterrar a 50 cm, lejos del refugio y de fuentes de agua.
> 
> | Alimento | Espesor de pelado mínimo |
> |---|---|
> | Naranja, mandarina, limón | Toda la cáscara + el blanco interior |
> | Papa, camote, yuca, oca | 5 mm mínimo |
> | Manzana, pera, durazno | 3 mm + descartar zona del pedúnculo |
> | Banana, plátano | Cáscara entera, NO comer cerca de la punta |
> | Repollo, lechuga | **Descartar las 3 primeras capas completas** |
> | Coliflor, brócoli | **No comer.** La estructura ramificada atrapa fallout imposible de lavar |
> | Cebolla, ajo | 2 capas externas |
> | Tomate, pimiento | Pelar piel + descartar cerca del pedúnculo |

### N.3 Calcio, Potasio y Yodo — Los Bloqueadores Nutricionales

> [!tip] NUTRIENTES QUE COMPITEN CON ISÓTOPOS (defensa interna)
> El cuerpo "confunde" isótopos radiactivos con minerales similares. Si saturas el cuerpo de los minerales correctos, **menos isótopo se incorpora**:
> 
> | Isótopo | Mineral que compite | Fuente alimentaria segura |
> |---|---|---|
> | **Yodo-131** (cáncer de tiroides) | **Yodo estable** | Sal yodada, yoduro de potasio (KI), alga seca en paquete |
> | **Estroncio-90** (cáncer de hueso) | **Calcio** | Leche en polvo, sardina enlatada con espina, sésamo |
> | **Cesio-137** (cáncer múltiple) | **Potasio** | Sal "light" (KCl), plátano enlatado, fréjol enlatado |
> 
> **Acciones prácticas:**
> - **Saturar de yodo en las primeras 24 h** post-detonación (proteger tiroides). Sin KI farmacéutico, **disolver 4 gotas de yodo povidona al 10% en medio vaso de agua, beber** (adulto, dosis única emergencia). Niños mitad. Embarazadas y con tiroides enferma → consultar tabla específica en [[NTA-KIR-00.4]].
> - **Comer sardina enlatada CON espina** los primeros días: máximo calcio biodisponible.
> - **Sustituir sal de mesa por sal "light"** (mezcla NaCl + KCl) si está disponible: extra potasio.
> - **Pectina de manzana** (mermeladas, gelatinas comerciales) **se une al cesio en intestino** y lo elimina. 2 cucharadas/día ayuda.

### N.4 Compresión Geográfica — Riesgo Alimentario por Cuenca Ecuatoriana

> [!warning] COSTA (cuencas Guayas, Esmeraldas, Jubones)
> - 🔴 **Mariscos y pescado de manglar:** los esteros concentran fallout marino. **CERO consumo 6 meses mínimo.**
> - 🔴 **Plátano y banano de plantación expuesta:** la hoja del banano es enorme → máximo captador. Quitar TODO el racimo si quedó al aire. Solo comer fruta de planta que estaba bajo techo o sin hojas tras el evento (poco probable).
> - 🟡 **Cocos:** si la cáscara externa estaba en el árbol expuesto, la fibra atrapó fallout. **No abrir con la fibra puesta cerca de la pulpa.** Pelar externamente, lavar el casco con agua segura, abrir con guantes.
> - 🟢 **Pesca de mar abierto (alta mar, >50 km costa)** después de 4 semanas: dilución oceánica reduce riesgo.

> [!warning] SIERRA (cuencas Pastaza alto, Paute, Mira)
> - 🔴 **Cuyes, gallinas, conejos de patio:** pastorearon hierba contaminada. **Sacrificar y enterrar (no comer).** Es duro, pero salva vidas.
> - 🔴 **Leche fresca:** la vaca/cabra es **filtro biológico de yodo-131**. En 24–48 h la leche fresca es la principal causa de cáncer de tiroides infantil post-detonación (lección Chernóbil). **CERO leche fresca 60 días.**
> - 🔴 **Hongos del bosque andino, mortiño silvestre, mora silvestre:** hiperconcentradores. NO recolectar.
> - 🟡 **Papa, oca, melloco, mashua de altura cosechados pre-evento y almacenados bajo techo:** seguros. **Pelar grueso.**
> - 🟢 **Granos almacenados** (cebada, quinua, trigo) en silo cerrado: seguros.

> [!warning] AMAZONÍA (cuencas Napo, Pastaza bajo, Aguarico)
> - 🔴 **Pesca de río y bagres:** los ríos amazónicos concentran sedimentos por años. Bagre y peces de fondo son los peores. **No consumir 12 meses mínimo.**
> - 🔴 **Chontacuros, hormigas culonas, larvas:** insectos del suelo selvático = máxima bioacumulación.
> - 🔴 **Frutos silvestres del dosel** (ungurahua, morete, aguaje): expuestos al fallout aéreo durante meses.
> - 🟡 **Yuca de chacra cubierta por dosel denso:** menor exposición, pero pelar grueso y descartar agua.
> - 🟡 **Plátano verde de planta bajo dosel:** mejor que el de plantación abierta.
> - 🟢 **Reservas de la comunidad (farina, chicha de yuca seca, ahumados pre-evento):** seguros.

### N.5 Insectos y Pequeños Animales — Revisión Crítica

> [!danger] LO QUE ESTE KIR DICE QUE COMAS, EN ESCENARIO NUCLEAR NO COMAS
> | Fuente original del KIR | Veredicto nuclear |
> |---|---|
> | 🐛 Grillos, saltamontes | ⚫ Comieron pasto contaminado, viven en superficie del suelo |
> | 🐛 Chontacuros / larvas de palma | ⚫ El interior del tronco caído absorbió fallout de la lluvia |
> | 🐛 Hormigas culonas | ⚫ Hormigueros son **embudos de concentración** de partículas |
> | 🐛 Termitas | 🔴 Menos malo (vida subterránea), aún así evitar 60 días |
> | 🐛 Larvas de avispa | ⚫ Las adultas trajeron polen contaminado |
> | 🐌 Caracoles, babosas | ⚫ Mucílago atrapa todo, comieron hojas contaminadas |
> | 🐭 Roedores pequeños | ⚫ Bioacumuladores rápidos |
> | 🐦 Aves silvestres (huevos) | ⚫ Yema concentra yodo-131 |
> | 🐟 Pesca de río con anzuelo | ⚫ Sedimento radiactivo en intestino y branquias |
> 
> **Único caso aceptable después de 6+ semanas:** insecto/animal que vivió en **espacio cerrado** (bodega, granero, sótano de tu refugio) y se alimentó de tus reservas selladas. Si una rata vivió 2 meses en tu despensa cerrada comiendo arroz embolsado, **es más segura que cualquier pollo del patio**.

### N.6 La Conserva Casera Post-Evento

> [!tip] PROLONGAR EL ALIMENTO SEGURO
> Tu reserva sellada se acabará. Aprende a preservar lo que rescates:
> 
> - 🧂 **Salazón:** sal abundante seca carne magra en 3–5 días al sol filtrado. **Solo carne pre-evento** o pesca de mar abierto post-mes 2.
> - ☀️ **Deshidratación:** rebanadas finas al sol bajo malla. El sol no descontamina, pero conserva lo ya seguro.
> - 🍯 **Confitado en azúcar:** azúcar + fruta sellada pre-evento dura meses.
> - 🥒 **Encurtido en vinagre:** vinagre + sal preserva verduras peladas profundamente. El medio ácido NO elimina radiación, solo bacterias.
> - 🔥 **Ahumado en frío:** carne segura sobre humo de leña limpia 8 h. Conserva semanas. (Ojo con el humo discreto — ver KIR-03).
> 
> **NUNCA fermentar (chicha, yogur casero, masa madre) con ingredientes expuestos:** la fermentación NO descontamina y puede multiplicar bacterias en alimentos comprometidos.

## 📋 CHECKLIST DE ALIMENTACIÓN

> [!info]-
>
> ````text
> CHECKLIST - ALIMENTACIÓN DE EMERGENCIA:
> ═══════════════════════════════════════════════════════════
>
> ANTES DE BUSCAR COMIDA:
> □ ¿Tengo agua segura? (si no, priorizar agua)
> □ ¿Tengo refugio? (si no, priorizar refugio)
> □ ¿Cuánto tiempo llevo sin comer?
> □ ¿Cuánta energía me queda?
>
> AL BUSCAR:
> □ ¿Reconozco esta planta/animal con 100% certeza?
>   ☐ Sí → Proceder
>   ☐ No → NO COMER (o usar test si es urgente)
>
> □ ¿Hay señales de que otros animales lo comen?
>   (Esto NO garantiza seguridad para humanos)
>
> □ ¿Tiene colores brillantes de advertencia?
>   ☐ Sí → EVITAR
>   ☐ No → Posiblemente seguro
>
> AL PREPARAR:
> □ ¿Requiere cocción? (la mayoría sí)
> □ ¿Tengo forma de cocinar?
> □ ¿Está completamente cocido?
>
> AL COMER:
> □ Empezar con cantidades PEQUEÑAS
> □ Esperar 1-2 horas antes de comer más
> □ Observar cualquier síntoma
>
> ═══════════════════════════════════════════════════════════
> ````


### Inventario Pre-Evento de Alimentos Sellados

> [!check] AUDITORÍA DE DESPENSA EN PRIMEROS 30 MINUTOS
> ```
> ═══════════════════════════════════════════════════════════
> AUDITORÍA ALIMENTARIA — FECHA: __/__/____  HORA: __:__
> ═══════════════════════════════════════════════════════════
> CATEGORÍA                       CANTIDAD   CALORÍAS/U  TOTAL
> ───────────────────────────────────────────────────────────
> Atún/sardina/conserva pescado   ___ latas    150          ___
> Fréjol/lenteja/garbanzo lata    ___ latas    300          ___
> Sopas/cremas enlatadas          ___ latas    200          ___
> Choclo/maíz/arvejas lata        ___ latas    150          ___
> Arroz sellado (bolsa intacta)   ___ kg       3500/kg      ___
> Fideos sellados                 ___ kg       3700/kg      ___
> Lentejas/fréjol seco sellado    ___ kg       3400/kg      ___
> Harina (trigo, maíz, yuca)      ___ kg       3500/kg      ___
> Azúcar / panela sellada         ___ kg       3900/kg      ___
> Aceite vegetal                  ___ L        8000/L       ___
> Leche en polvo / UHT            ___ kg       4900/kg      ___
> Miel / mermelada frasco         ___ frasco   1000         ___
> Galletas selladas               ___ paq      500/paq      ___
> Café / té / cacao polvo         ___ kg       —            ___
> Sal yodada (¡crítica!)          ___ kg       —            ___
> Frutos secos / nueces sellados  ___ kg       6000/kg      ___
> ───────────────────────────────────────────────────────────
> TOTAL CALORÍAS ESTIMADAS:                              ___
> 
> CONSUMO DIARIO MÍNIMO (1500 kcal/persona):
>   Personas: ____   ×  1500 =  ____ kcal/día
> 
> DÍAS QUE AGUANTAMOS = Total kcal / kcal por día  =  ____ días
> ═══════════════════════════════════════════════════════════
> ```

### Bitácora Diaria de Racionamiento

> [!check] REGISTRO DIARIO (copiar a lápiz cada noche)
> ```
> ═══════════════════════════════════════════════════════════
> RACIONAMIENTO DÍA: ____  FECHA: __/__/____
> ═══════════════════════════════════════════════════════════
> PERSONAS PRESENTES: ____  RACIÓN OBJETIVO: ____ kcal/p
> 
> ─────── ENTREGA POR PERSONA ───────
> Nombre        Desayuno    Almuerzo    Cena    Total kcal
> __________    ________    ________    ____    __________
> __________    ________    ________    ____    __________
> __________    ________    ________    ____    __________
> __________    ________    ________    ____    __________
> 
> ─────── INVENTARIO RESTANTE ───────
> Calorías totales restantes:  ________ kcal
> Días restantes a ración actual: ____ días
> 
> ─────── ESTADO DEL GRUPO ───────
> Pérdida de peso visible:    [ ]No  [ ]Sí en quién: ______
> Mareos al levantarse:        [ ]No  [ ]Sí en quién: ______
> Apatía / irritabilidad:      [ ]No  [ ]Sí en quién: ______
> Niños con fatiga atípica:    [ ]No  [ ]Sí en quién: ______
> 
> ─────── DECISIÓN PARA MAÑANA ───────
> [ ] Mantener ración actual
> [ ] Reducir ración 20% (estirar inventario)
> [ ] Aumentar ración (poco probable)
> [ ] Salida de recolección programada hora ___:___
>     Tarea: ________________  Responsable: __________
> ═══════════════════════════════════════════════════════════
> ```


## 📚 DOCUMENTOS HIJOS A CREAR (RAMA NUCLEAR DE ALIMENTACIÓN)

> [!info] EXTENSIÓN DEL ÁRBOL DEL KIR-04
> | Tipo | ID | Título | Prioridad |
> |---|---|---|---|
> | NPE | [[NPE-KIR-04.5]] | Pelado Radical Anti-Fallout — Por Tipo de Alimento | 🔴🔴 |
> | NPE | [[NPE-KIR-04.6]] | Salazón, Deshidratado y Ahumado de Reservas Seguras | 🔴 |
> | NPE | [[NPE-KIR-04.7]] | Bloqueo Tiroideo Alimentario sin KI Farmacéutico | 🔴🔴 |
> | NPE | [[NPE-KIR-04.8]] | Auditoría de Despensa en 30 minutos | 🟡 |
> | NTA | [[NTA-KIR-04.4]] | Bioacumulación de Cesio, Estroncio y Yodo en Cadena Alimentaria | 🔴 |
> | NTA | [[NTA-KIR-04.5]] | Calcio, Potasio, Yodo y Pectina como Bloqueadores Internos | 🔴 |
> | NTA | [[NTA-KIR-04.6]] | Por qué la Leche Fresca Post-Detonación es Letal (lección Chernóbil) | 🔴🔴 |
> | NTA | [[NTA-KIR-04.7]] | Hongos como Hiperconcentradores de Cesio | 🟡 |
> | NTR | [[NTR-KIR-04.1]] | Tabla Calórica de Alimentos Sellados Comunes Ecuador | 🟡 |
> | NTR | [[NTR-KIR-04.2]] | Tabla de Pelado Mínimo Anti-Fallout | 🔴 |
> | NTR | [[NTR-KIR-04.3]] | Calendario de Cuarentena Alimentaria por Cuenca EC | 🟡 |

## 🔗 Navegación

**⬅️ Anterior**	**🏠 Índice**	**➡️ Siguiente**
[[KIR-03 Fuego - Encendido y Mantenimiento de Emergencia]]	[[../📚 ÍNDICE MAESTRO 1]]	[[KIR-05 Primeros Auxilios Vitales (ABCDE)]]

> [!info]-
>
> ````text
> ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> KIR-04 | Alimentación de Emergencia | Proyecto Cassandra
> Si no lo conoces con certeza, NO LO COMAS.
> ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> ````