---
id: NPE-KIR-05.5
titulo: Heridas y Vendajes Improvisados
subtitulo: Limpieza y cobertura de heridas sin equipo médico
tipo: Nota de Procedimiento Especializado
capitulo: KIR
seccion: KIR-05
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-01-27
prioridad: ALTA
nivel_criticidad: IMPORTANTE
complejidad: Básico
dificultad: Baja
nivel_riesgo: Medio
categorias:
  - Emergencia Inmediata
  - Primeros Auxilios
  - Heridas
  - Vendajes
tags:
  - piedra-rosetta
  - heridas
  - vendajes
  - curaciones
  - improvisado
  - infeccion
alias:
  - Wound Care
  - Improvised Bandages
  - Curación de Heridas
conexiones:
  padre:
    - "[[KIR-05]]"
  hermanas:
    - "[[NPE-KIR-05.1]]"
    - "[[NPE-KIR-05.2]]"
    - "[[NPE-KIR-05.3]]"
    - "[[NPE-KIR-05.4]]"
  hijas: []
protocolo_padre: "[[KIR-05]]"
prerequisitos: []
conceptos_relacionados:
  - "[[NPE-11.6.2]]"
usado_en:
  - "[[KIR-05]]"
advertencia: |
  La infección es el mayor riesgo en heridas en entornos de
  supervivencia. Limpiar exhaustivamente es más importante
  que cerrar la herida. Las heridas sucias NUNCA deben cerrarse.
contexto_aplicacion: |
  Procedimiento para limpieza, evaluación y cobertura de heridas
  cuando no hay acceso a materiales médicos estándar. Incluye
  técnicas de irrigación, vendajes improvisados con ropa,
  y signos de infección a vigilar.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion: []
clima_optimo: {}
requerimientos:
  tiempo_total: ""
  tiempo_estimado: 15-30 minutos
  personas_requeridas: 1
  materiales_criticos:
    - Agua limpia (idealmente hervida)
    - Tela limpia para vendaje
  herramientas: []
  conocimientos_previos: []
relevancia_supervivencia:
  justificacion: |
    En ausencia de antibióticos, la prevención de infección
    mediante limpieza adecuada es crítica. Una infección no
    tratada puede ser fatal en entornos sin atención médica.
  valor_estrategico:
    - Prevención de infección
    - Promoción de cicatrización
    - Protección de la herida
  vida_util: Permanente (conocimiento)
riesgos_principales:
  - Infección por limpieza inadecuada
  - Vendaje muy apretado
  - Cerrar herida sucia
  - No reconocer signos de infección
bibliografia:
  - Wilderness Medicine (Auerbach)
  - WHO Wound Care Guidelines
fuentes_tradicionales: ""
bibliografia_detectada:
  - HaoQetal_2015
---
# 🩹 NPE-KIR-05.5: HERIDAS Y VENDAJES IMPROVISADOS

## Curar y Proteger — Con lo que Tengas

> [!quote]- 📜 LA VOZ DEL SOBREVIVIENTE
> *"Una herida pequeña ignorada se convierte en una infección. Una infección ignorada se convierte en una tumba. Limpia, cubre, vigila. Es la diferencia entre cicatriz e historia, o silencio eterno."*
> — Curandero rural

> [!summary]- 📑 Contenido de Esta Nota
> ```toc
> min_depth: 1
> max_depth: 3
> ```

---

## 🎯 CLASIFICACIÓN DE HERIDAS

> [!tip]- 🔍 IDENTIFICA EL TIPO DE HERIDA
>
> **Tipo**	**Descripción**	**Riesgo Principal**	**Tratamiento**
> **Abrasión**	Raspadura superficial	Infección leve	Limpia, dejar al aire
> **Corte limpio**	Borde recto, sangra	Sangrado	Limpia, cerrar, vendar
> **Laceración**	Bordes irregulares	Infección, sangrado	Limpia profundo, vigilar
> **Punzante**	Profunda, entrada pequeña	Tétanos, infección interna	NO cerrar, vigilar mucho
> **Avulsión**	Tejido arrancado	Sangrado masivo	Control sangrado primero
> **Amputación**	Pérdida de parte	Shock, sangrado	Torniquete, conservar parte

### Evaluación Rápida de Gravedad

> [!code]- EVALUACIÓN DE HERIDAS - ÁRBOL DE DECISIÓN
> EVALUACIÓN DE HERIDAS - ÁRBOL DE DECISIÓN
> ═══════════════════════════════════════════════════════════════
>
>     ¿SANGRA ABUNDANTEMENTE?
>            │
>      ┌─────┴─────┐
>      ▼           ▼
>     SÍ          NO
>      │           │
>      ▼           ▼
>  CONTROL DE   ¿VES HUESO, TENDÓN
>  HEMORRAGIA   O GRASA AMARILLA?
>  → NPE-05.1        │
>                 ┌──┴──┐
>                 ▼     ▼
>                SÍ    NO
>                 │     │
>                 ▼     ▼
>             HERIDA   ¿HERIDA MÁS
>             GRAVE    GRANDE QUE
>             Limpiar  5 CM?
>             NO cerrar    │
>             Vigilar   ┌──┴──┐
>                       ▼     ▼
>                      SÍ    NO
>                       │     │
>                       ▼     ▼
>                  NECESITA  HERIDA
>                  SUTURA    MENOR
>                  IMPROV.   Limpiar
>                            Cubrir
>
> ═══════════════════════════════════════════════════════════════

---

## 📋 PROCEDIMIENTO: LIMPIEZA DE HERIDAS

### Paso 1: Preparación

> [!warning]- ✋ ANTES DE TOCAR LA HERIDA
> 1. **Lávate las manos** con agua y jabón (o ceniza y agua)
> 2. **Prepara materiales**: agua limpia, tela limpia, recipiente
> 3. **Explica** al herido lo que vas a hacer
> 4. **Posiciona** para que la herida drene (parte más baja)

### Paso 2: Irrigación

> [!danger]- 💧 LAVAR LA HERIDA ES LO MÁS IMPORTANTE
> **La limpieza previene el 80% de las infecciones**
>
> ```text
> TÉCNICA DE IRRIGACIÓN
> ═══════════════════════════════════════════════════
>
> ┌─────────────────┐
> │    RECIPIENTE   │
> │   CON AGUA      │
> │    LIMPIA       │ ← Hervida o potabilizada
> └────────┬────────┘
>          │
>          ▼
>     PRESIÓN ← Desde altura o botella
>          │      apretada
>          ▼
> ╔═══════════════╗
> ║    HERIDA     ║ ← El agua ARRASTRA
> ║   ↓↓↓↓↓↓↓     ║   la suciedad
> ╚═══════════════╝
>          │
>          ▼
> ─────────────────── Deja escurrir
>                     NO frotes
>
> CANTIDAD:
> Mínimo 500ml para herida pequeña
> 1-2 litros para herida grande
> ═══════════════════════════════════════════════════
> ```
>
> **Agua aceptable (en orden de preferencia):**
> 1. Agua hervida y enfriada
> 2. Agua potabilizada
> 3. Agua de botella sellada
> 4. Agua de lluvia recién recogida
> 5. Agua corriente limpia (río claro, manantial)
> 6. ⚠️ Agua del grifo (si no hay opción)

### Paso 3: Limpieza de Bordes

> [!note]- 🧹 LIMPIAR ALREDEDOR DE LA HERIDA
> 1. **Con tela húmeda**, limpia la piel ALREDEDOR (no dentro)
> 2. **Usa jabón** si está disponible, en la piel circundante
> 3. **Retira** tierra, astillas visibles con pinzas o tela
> 4. **NO introduzcas** dedos ni objetos en heridas profundas

### Paso 4: Inspección

> [!warning]- 👁️ BUSCA SEÑALES DE ALARMA
> **MIRA DENTRO DE LA HERIDA:**
>
> **Si ves...**	**Significa**	**Acción**
> Suciedad residual	Necesita más irrigación	Vuelve a lavar
> Grasa amarilla	Herida profunda	NO cierres, vigila
> Tendón (blanco, fibroso)	Riesgo de daño funcional	Inmoviliza, vigila
> Hueso	Herida muy grave	Limpia, cubre, NO cierres
> Bordes que no juntan	Necesita aproximación	Sutura o tiras adhesivas
> Objeto extraño profundo	No puedes sacarlo	Déjalo, estabiliza

---

## 🩹 VENDAJES IMPROVISADOS

### Materiales Disponibles en Supervivencia

> [!abstract]- 🧰 QUÉ PUEDES USAR
> **Para CUBRIR la herida (apósito):**
>
> **Material**	**Efectividad**	**Disponibilidad Ecuador**
> Gasa/venda	⭐⭐⭐⭐⭐	Botiquín
> Camiseta algodón	⭐⭐⭐⭐	Muy común
> Toalla sanitaria nueva	⭐⭐⭐⭐⭐	Común
> Pañal desechable limpio	⭐⭐⭐⭐	Común
> Musgo sphagnum seco	⭐⭐⭐⭐	Sierra, páramo
> Hojas de plátano	⭐⭐⭐	Costa, Amazonía
> Hojas de llantén	⭐⭐⭐⭐	Todo el país
>
> **Para SUJETAR el apósito (venda):**
>
> **Material**	**Uso**	**Notas**
> Tiras de sábana	Vendaje espiral	Rasgar en tiras de 5-8 cm
> Cinturón	Sujeción firme	Extremidades
> Cordones zapato	Atar vendaje	No apretar mucho
> Pañuelo/bandana	Cabestrillo, cabeza	Muy versátil
> Fibra de plátano	Atadura natural	Costa/Amazonía
> Liana flexible	Atadura temporal	Selva

### Técnicas de Vendaje Básico

> [!tip]- 🔄 VENDAJE EN ESPIRAL
> **Para brazos y piernas:**
>
> ```text
> VENDAJE ESPIRAL
> ═══════════════════════════════════════════════════
>
> Empezar DEBAJO de la herida
>     │
>     ▼
> ┌──────────────┐
> │ ░░░░░░░░░░   │ ← Primera vuelta: ancla
> ├──────────────┤
> │ ╱╱╱╱╱╱╱╱╱╱   │ ← Segunda vuelta:
> ├──────────────┤    cubre 50% de anterior
> │ ░░░░░░░░░░   │
> ├──────────────┤ Dirección:
> │ ╱╱╱╱╱╱╱╱╱╱   │ ↑ Hacia el corazón
> ├──────────────┤
> │ ░░░░░░░░░░   │ ← Última vuelta: ancla
> └──────────────┘
>
> Cada vuelta cubre la mitad de la anterior
> Terminar ENCIMA de la herida
> ═══════════════════════════════════════════════════
> ```

> [!tip]- 🎀 VENDAJE EN OCHO
> **Para codos, rodillas, tobillos:**
>
> ```text
> VENDAJE EN OCHO (Articulaciones)
> ═══════════════════════════════════════════════════
>
>     ARRIBA
>        │
>  ┌─────┴─────┐
>  │    ╲  ╱   │    Forma de 8:
>  │     ╲╱    │    Cruza sobre la
>  │─────╳─────│ ← articulación
>  │     ╱╲    │
>  │    ╱  ╲   │    Permite
>  └─────┬─────┘    movimiento
>        │          limitado
>     ABAJO
>
> Alternando arriba-abajo de la articulación
> ═══════════════════════════════════════════════════
> ```

> [!tip]- 🔺 VENDAJE TRIANGULAR
> **Para cabeza, cabestrillo, manos:**
>
> ```text
> CABESTRILLO CON PAÑUELO/TELA TRIANGULAR
> ═══════════════════════════════════════════════════
>
>          Nudo detrás
>          del cuello
>              ↓
>        ╔════╤════╗
>        ║    │    ║
>        ║   ┌┴┐   ║
>        ║   │▓│   ║ ← Brazo herido
>        ╚═══╧═╧═══╝     dentro del
>              │          triángulo
>              └── Nudo en codo
>
> VENDAJE DE CABEZA:
>
>     ╱╲
>    ╱  ╲    Punto del triángulo
>   ╱    ╲   hacia atrás
>  ╱  ☺   ╲
> ╱________╲
>    │  │
>    └──┘ Atar en frente o nuca
>
> ═══════════════════════════════════════════════════
> ```

---

## 🧵 CIERRE DE HERIDAS IMPROVISADO

> [!danger]- ⚠️ CUÁNDO NO CERRAR UNA HERIDA
> **NO CIERRES heridas que:**
>
> - ❌ Tienen más de 6-8 horas (riesgo de infección atrapada)
> - ❌ Están muy sucias (aún después de limpiar)
> - ❌ Son punzantes/profundas (necesitan drenar)
> - ❌ Son mordeduras (humanas o animales)
> - ❌ Muestran signos de infección
> - ❌ Tienen tejido muerto visible
>
> **Estas heridas deben sanar "de adentro hacia afuera" (segunda intención)**

### Técnica: Tiras Adhesivas Improvisadas

> [!note]- 📎 CIERRE CON TIRAS (Butterfly)
> **Para cortes limpios menores de 5 cm:**
>
> ```text
> TIRAS ADHESIVAS IMPROVISADAS
> ═══════════════════════════════════════════════════
>
> MATERIALES:
> • Cinta adhesiva (masking, ducto, médica)
> • O tiras de tela con resina/savia pegajosa
>
> TÉCNICA:
>
> 1.  Prepara tiras de ~5cm largo, 1cm ancho
>
> 2.  Acerca los bordes de la herida
>     ─────╲ ╱─────
>           ╲ ╱
>            ╲╱ ← Bordes unidos
>
> 3.  Coloca tiras PERPENDICULARES a la herida
>
>     ═══════════════
>     │░░░│   Espacio entre
>     │░░░│   tiras: 3-5mm
>     │░░░│
>     ═══════════════
>         ↑ Herida debajo
>
> 4.  NO cubras toda la herida (debe drenar)
>
> ═══════════════════════════════════════════════════
> ```

### Técnica: Puntos Improvisados

> [!warning]- 🪡 SUTURA IMPROVISADA (SOLO emergencias extremas)
> **Solo cuando:**
>
> - La herida sangra mucho y no cierra con tiras
> - Estás a días de ayuda médica
> - La herida es limpia y reciente (<6 horas)
>
> ```text
> MATERIALES PARA SUTURA IMPROVISADA
> ═══════════════════════════════════════════════════
>
> AGUJA:
> • Aguja de coser (esterilizada al fuego)
> • Espina grande (limpia y resistente)
> • Anzuelo pequeño (sin barbilla)
>
> HILO:
> • Hilo de coser resistente
> • Pelo de caballo limpio
> • Fibra de plátano fina
> • Tendón de animal (pescado)
>
> ESTERILIZAR:
> • Hervir aguja e hilo 10 minutos
> • O pasar aguja por llama hasta rojo
>
> ═══════════════════════════════════════════════════
> ```
>
> **Técnica básica:**
>
> ```text
> PUNTO SIMPLE INTERRUMPIDO
> ═══════════════════════════════════════════════════
>
> 1.  Entra 3-5mm del borde
>
>     ──────────
>          ↓ Aguja entra aquí
>     ═══╪══════ Borde de herida
>        │
>        ╪═══════ Otro borde
>        ↑ Aguja sale aquí
>     ──────────
>
> 2.  Sale a misma distancia del otro lado
>
> 3.  Haz nudo simple (no muy apretado)
>
>      ┌─⊗─┐    ⊗ = Nudo
>      │   │
>     ═══╪═══╪═══ Herida cerrada
>
> 4.  Deja espacio entre puntos (5-10mm)
>
>     ⊗   ⊗   ⊗
>     ═══════════════
>
> IMPORTANTE:
> La herida debe poder drenar
> No cierres herméticamente
>
> ═══════════════════════════════════════════════════
> ```

---

## 🍯 ANTISÉPTICOS NATURALES

> [!tip]- 🌿 ALTERNATIVAS NATURALES (Ecuador)
> **Para aplicar sobre heridas limpias:**
>
> **Antiséptico**	**Preparación**	**Efectividad**	**Disponibilidad**
> **Miel pura**	Aplicar directamente	⭐⭐⭐⭐⭐	Todo el país
> **Savia de sangre de drago**	Aplicar gotas	⭐⭐⭐⭐⭐	Amazonía, Costa
> **Llantén**	Hojas machacadas	⭐⭐⭐⭐	Todo el país
> **Caléndula**	Infusión o machacada	⭐⭐⭐⭐	Sierra
> **Matico**	Hojas hervidas/machacadas	⭐⭐⭐⭐	Todo el país
> **Aloe vera**	Gel interior	⭐⭐⭐	Costa, valles
> **Ceniza limpia**	Pasta con agua (limpieza)	⭐⭐⭐	Donde hay fuego
> **Agua salada**	1 cucharada sal/litro	⭐⭐⭐	Donde hay sal

> [!danger]- ❌ NUNCA USES EN HERIDAS
> - ❌ Tierra o barro
> - ❌ Telarañas (mito peligroso)
> - ❌ Heces de animales
> - ❌ Orina
> - ❌ Gasolina/kerosene
> - ❌ Alcohol puro sobre herida abierta (daña tejido)

→ **Ver más:** [[NTA-KIR-05.3 Medicinas Naturales de Emergencia]]

---

## ⚠️ SEÑALES DE INFECCIÓN

> [!danger]- 🚨 VIGILAR DURANTE DÍAS SIGUIENTES
> **Revisa la herida cada 12-24 horas. Busca:**
>
> **Señal**	**Descripción**	**Gravedad**
> **Enrojecimiento creciente**	Zona roja se expande	🟡 Alerta
> **Hinchazón aumentando**	Más inflamada cada día	🟡 Alerta
> **Calor local**	Zona caliente al tacto	🟡 Alerta
> **Pus amarillo/verde**	Secreción espesa con olor	🔴 Infección
> **Fiebre**	Temperatura corporal alta	🔴 Infección
> **Líneas rojas**	Rayas rojas hacia el corazón	🔴 SEPSIS - GRAVE
> **Mal olor**	Olor a podrido	🔴 Tejido muerto
> **Ganglios inflamados**	Bultos dolorosos en ingle/axila	🔴 Infección avanzada

> [!code]- LÍNEAS ROJAS = EMERGENCIA
> LÍNEAS ROJAS = EMERGENCIA
> ═══════════════════════════════════════════════════
>
>     ♥ Corazón
>     │
>     │
>     │ ← Línea roja visible
>     │    bajo la piel
>     │
> ┌────┴────┐
> │ HERIDA │
> │ ████ │
> └─────────┘
>
> ESTO ES SEPTICEMIA (infección en sangre)
> LA PERSONA PUEDE MORIR EN HORAS
>
> ACCIÓN: Buscar antibióticos o ayuda URGENTE
>
> ═══════════════════════════════════════════════════
> ```

### Si Hay Infección

> [!warning]- 🔧 TRATAMIENTO DE HERIDA INFECTADA
> 1. **ABRE la herida** (quita suturas/tiras si las hay)
> 2. **Drena el pus** presionando suavemente desde los lados
> 3. **Lava abundantemente** con agua limpia tibia
> 4. **Aplica antiséptico** natural (miel, matico)
> 5. **NO CIERRES** - deja que drene
> 6. **Cubre** con apósito limpio flojo
> 7. **Cambia** el apósito cada 12 horas
> 8. **Busca antibióticos** si es posible
> 9. **Vigila** señales de empeoramiento

---

## 📚 DOCUMENTOS RELACIONADOS

> [!abstract]- 🔗 NAVEGACIÓN
> **Documento padre:**
> - [[KIR-05 Primeros Auxilios Vitales (ABCDE)]]
>
> **Procedimientos relacionados:**
> - [[NPE-KIR-05.1 Control de Hemorragias]]
> - [[NPE-KIR-05.4 Tratamiento de Quemaduras]]
>
> **Referencias técnicas:**
> - [[NTA-KIR-05.3 Medicinas Naturales de Emergencia]]
> - [[NTR-KIR-05.2 Botiquín Mínimo de Supervivencia]]

---

## 🔗 NAVEGACIÓN

⬅️ Anterior

🏠 Índice

➡️ Siguiente

[[NPE-KIR-05.4 Tratamiento de Quemaduras]]

[[../📚 ÍNDICE MAESTRO 1]]

[[NTA-KIR-05.1 Signos Vitales sin Equipo]]

---

```text
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
NPE-KIR-05.5 | Heridas y Vendajes Improvisados | Proyecto Cassandra
Versión 3.0-Piedra_Rosetta | Estado: ACTIVO
PRACTICAR TÉCNICAS DE VENDAJE CON MATERIALES DISPONIBLES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```
