---
id: NTA-6.7.0f
titulo: Construcción de Cava de Maduración
subtitulo: Espacios controlados para madurar quesos
tipo: NTA
capitulo: "6"
seccion: "6.7"
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-23
fecha_modificacion: 2026-02-12
prioridad: ALTA
nivel_criticidad: IMPORTANTE
complejidad: Avanzado
dificultad: Alta
nivel_riesgo: Medio
categorias:
  - Lácteos
  - Maduración
  - Construcción
  - Infraestructura
tags:
  - piedra-rosetta
  - cava
  - maduracion
  - quesos
  - temperatura
  - humedad
  - construccion
alias:
  - Cava de Quesos
  - Cheese Cave
  - Bodega de Maduración
conexiones:
  padre:
    - "[[PC-6.7]]"
  hermanas:
    - "[[NTA-6.7.0c]]"
    - "[[NTA-6.7.0e]]"
  hijas: []
protocolo_padre: "[[PC-6.7]]"
prerequisitos:
  - "[[PC-6.7]]"
  - "[[NPE-6.7.4]]"
conceptos_relacionados:
  - "[[NPE-13.1.2]]"
usado_en:
  - "[[NPE-6.7.4]]"
advertencia: |
  Una cava requiere temperatura estable (10-15°C) y
  alta humedad (80-95%). Construir mal resulta en
  pérdida de quesos. Mejor empezar con métodos simples
  (refrigerador adaptado, sótano) antes de construir.
contexto_aplicacion: |
  Guía de construcción de espacios para maduración
  de quesos: cavas subterráneas, bodegas de adobe,
  adaptación de sótanos, y sistemas de control de
  humedad de baja tecnología.
ambito_geografico:
  zona_primaria: Ecuador
  zonas_aplicacion:
    - Sierra (2000-3500 msnm) - Viable y recomendado
clima_optimo:
  temperatura: 10-15°C objetivo
  humedad_relativa: 80-95% objetivo
requerimientos:
  tiempo_total: Semanas de construcción
  tiempo_estimado: 4-6 horas estudio y planificación
  personas_requeridas: 2
  materiales_criticos:
    - Materiales de construcción (adobe, piedra)
    - Sistema de ventilación
    - Estantes de madera
  herramientas:
    - Herramientas de construcción
    - Termómetro/higrómetro
  conocimientos_previos:
    - "[[PC-6.7]]"
    - "[[NPE-13.1.2]]"
relevancia_supervivencia:
  justificacion: |
    Para quesos madurados de larga duración, una cava
    es esencial. Es inversión significativa pero permite
    producir quesos de muy alto valor.
  valor_estrategico:
    - Quesos de largo plazo
    - Alto valor de trueque
    - Infraestructura productiva
  vida_util: "Estructura: décadas"
riesgos_principales:
  - Temperatura inestable
  - Humedad incorrecta
  - Plagas (roedores, insectos)
  - Inversión perdida si falla
bibliografia:
  - The Art of Natural Cheesemaking
  - Cheese Cave Design
fuentes_tradicionales: Cavas tradicionales europeas
bibliografia_detectada:
---
---

## 📜 Prólogo: El Vientre de la Tierra

> [!quote] Epígrafe  
> *"Durante siglos, los queseros europeos supieron que el mejor lugar para madurar queso no estaba en la superficie, sino bajo ella. En las entrañas de la tierra, donde la temperatura permanece constante verano e invierno, donde la humedad es naturalmente alta pero no excesiva, donde la oscuridad es absoluta — ahí nace el queso verdaderamente grande. Las cuevas de Roquefort, las bodegas del Jura, los sótanos de Parmigiano: todos son variaciones del mismo principio ancestral."*
> 
> — Observación para el Manual de Campo

---

> [!abstract]- 📖 Narrativa Introductoria: Por Qué Construir Bajo Tierra
> 
> ### El Problema de la Superficie
> 
> Imagina que eres un quesero en los Andes hace 200 años. Has producido varios quesos magníficos durante la temporada de abundancia láctea. Ahora necesitas guardarlos para los meses de escasez.
> 
> En la superficie, enfrentas enemigos formidables:
> 
> -   **Temperatura fluctuante**: 25°C al mediodía, 5°C de madrugada
> -   **Humedad variable**: Seca en verano, húmeda en lluvias
> -   **Luz**: Degrada grasas, favorece algunos mohos
> -   **Plagas**: Roedores, insectos, aves
> -   **Corrientes de aire**: Secan demasiado rápido
> 
> Tus quesos se agrietan, se resecan, se llenan de moho indeseado, o se los comen las ratas.
> 
> ### La Solución Bajo Tierra
> 
> Pero si cavas 2-3 metros bajo la superficie, todo cambia:
> 
> -   **Temperatura constante**: 12-15°C todo el año
> -   **Humedad estable**: 80-90% naturalmente
> -   **Oscuridad total**: Sin degradación por luz
> -   **Protección**: Difícil acceso para plagas
> -   **Aire quieto**: Secado lento y controlado
> 
> Este es el secreto de la **cava de maduración**: crear bajo tierra las condiciones ideales que la superficie no puede ofrecer.
> 
> ### El Legado de las Cavas
> 
> Las grandes tradiciones queseras del mundo están inseparablemente ligadas a espacios subterráneos:
> 
> | Tradición | Espacio |
> |---|---|
> | Queso | Antigüedad |
> | Roquefort (Francia) | Cuevas naturales de Combalou |
> | Roquefort | ~1000 años |
> | Jura (Francia/Suiza) | Bodegas de piedra |
> | Comté, Gruyère | ~800 años |
> | Emilia-Romagna (Italia) | Almacenes climatizados |
> | Parmigiano | ~700 años |
> | País Vasco (España) | Cuevas de pastores |
> | Idiazábal | ~500 años |
> | Asturias (España) | Cuevas de montaña |
> | Cabrales | ~400 años |
> | Holanda | Bodegas urbanas |
> | Gouda, Edam | ~600 años |
> ### Lo Que Construiremos
> 
> Esta nota técnica te enseñará a construir tu propia cava de maduración usando **materiales locales y técnicas de baja tecnología**. No necesitas cuevas naturales ni maquinaria moderna — solo conocimiento, trabajo, y los recursos disponibles en tu entorno.
> 
> Al terminar, tendrás un espacio que:
> 
> -   Mantendrá temperatura estable (10-15°C) todo el año
> -   Proporcionará humedad controlada (80-90%)
> -   Protegerá tus quesos de plagas y elementos
> -   Durará generaciones con mantenimiento mínimo
> -   No requerirá electricidad ni combustible

---

```toc
title: "## 📑 Contenido de Esta Nota"
min_depth: 1
max_depth: 3
```

---

## 🎯 1.0 DECLARACIÓN DE PROPÓSITO Y ALCANCE

### 1.1 Objetivo de Esta Nota Técnica

> [!info] Declaración de Objetivo
> 
> Esta Nota Técnica Atómica proporciona el conocimiento **completo y práctico** para diseñar y construir una **cava de maduración de quesos** usando técnicas de baja tecnología, cubriendo:
> 
> | Área | Contenido |
> |---|---|
> | 🔬 **Principios físicos** | Por qué funciona el almacenamiento subterráneo |
> | 📍 **Selección del sitio** | Dónde construir, qué evaluar |
> | 📐 **Diseño y dimensionamiento** | Tamaños, formas, capacidades |
> | 🧱 **Materiales de construcción** | Opciones locales y tradicionales |
> | 🔨 **Métodos de construcción** | Excavación, paredes, techo |
> | 💨 **Sistema de ventilación** | Diseño y construcción |
> | 💧 **Control de humedad** | Regulación natural y artificial |
> | 🪵 **Equipamiento interior** | Estantes, puertas, accesorios |
> | 🔧 **Mantenimiento** | Cuidado a largo plazo |
> | 🏠 **Adaptaciones** | Usar espacios existentes |
---

### 1.2 Alcance y Límites

```mermaid
graph TB
    subgraph "✅ ESTE DOCUMENTO CUBRE"
        A1["Principios de temperatura y humedad subterránea"]
        A2["Evaluación y selección de sitio"]
        A3["Diseño de cava de maduración"]
        A4["Construcción con materiales locales"]
        A5["Sistemas de ventilación pasiva"]
        A6["Control de humedad sin electricidad"]
        A7["Equipamiento interior básico"]
        A8["Adaptación de sótanos existentes"]
        A9["Mantenimiento y reparaciones"]
    end

    subgraph "❌ ESTE DOCUMENTO NO CUBRE"
        B1["Construcción industrial/comercial"]
        B2["Sistemas de refrigeración activa"]
        B3["Cimientos de edificaciones completas"]
        B4["Ingeniería estructural avanzada"]
    end
```

---

### 1.3 Prerrequisitos

> [!warning] Antes de Comenzar
> 
> **Lectura previa requerida:**
> 
> -   `[[NTA-6.7.0e]]` — Conservación Sin Refrigeración (para entender el propósito)
> -   `[[PC-6.7]]` — Protocolo Maestro (fundamentos de maduración)
> 
> **Evaluaciones previas necesarias:**
> 
> -   Disponibilidad de terreno
> -   Tipo de suelo
> -   Nivel freático (altura del agua subterránea)
> -   Materiales locales disponibles
> -   Mano de obra disponible

---

## 🌡️ 2.0 PRINCIPIOS FÍSICOS: Por Qué Funciona lo Subterráneo

### 2.1 La Estabilidad Térmica del Subsuelo

> [!info] Principio Fundamental
> 
> La temperatura del subsuelo es **aproximadamente igual a la temperatura media anual** de la superficie en esa ubicación. Mientras la superficie fluctúa dramáticamente entre día/noche y verano/invierno, el subsuelo permanece **notablemente constante**.

#### 2.1.1 El Fenómeno de Amortiguación Térmica

```mermaid
graph TB
    subgraph "TEMPERATURA vs PROFUNDIDAD"
        S["☀️ SUPERFICIE<br/>Muy variable<br/>0-30°C según estación"]

        D1["📏 -0.5m<br/>Variable<br/>Sigue superficie con retraso"]

        D2["📏 -1.0m<br/>Moderada variación<br/>±5°C anual"]

        D3["📏 -2.0m<br/>Poca variación<br/>±2-3°C anual"]

        D4["📏 -3.0m<br/>MUY ESTABLE<br/>±1°C anual<br/>≈ Temp. media anual"]

        S --> D1 --> D2 --> D3 --> D4
    end

    style S fill:#FF6B6B,stroke:#333
    style D4 fill:#90EE90,stroke:#333,stroke-width:2px
```

> [!abstract]- 📊 Explicación Física de la Estabilidad Térmica
> 
> ### ¿Por Qué el Subsuelo Es Estable?
> 
> La tierra es un **excelente aislante térmico** y tiene **alta capacidad calorífica**:
> 
> 1.  **Aislamiento**: El calor se transmite muy lentamente a través del suelo
> 2.  **Inercia térmica**: La masa de tierra requiere mucha energía para cambiar de temperatura
> 3.  **Amortiguación**: Las fluctuaciones de superficie se "suavizan" con la profundidad
> 4.  **Desfase**: Los cambios que llegan al subsuelo están desfasados (el "verano" subterráneo ocurre en otoño)
> 
> ### Datos Cuantitativos
> 
> | Profundidad | Variación Anual | Retraso vs Superficie |
> |---|---|---|
> | Superficie | ±15-20°C | 0 |
> | 0.5 m | ±8-12°C | ~1 semana |
> | 1.0 m | ±5-8°C | ~2-3 semanas |
> | 2.0 m | ±2-4°C | ~1-2 meses |
> | 3.0 m | ±1-2°C | ~2-3 meses |
> | 5.0+ m | <±1°C | Casi constante |
> ### Temperatura Subterránea por Región
> 
> | La temperatura estable del subsuelo ≈ temperatura media anual de la superficie: | Ubicación | Temp. Media Anual |
> |---|---|---|
> | Temp. Subterránea (3m) | Costa ecuatorial | 24-26°C |
> | ~25°C (demasiado cálido) | Valle interandino (2800m) | 13-16°C |
> | ~14-15°C (**IDEAL**) | Páramo (3500m) | 8-12°C |
> | ~10°C (excelente) | Altiplano (4000m) | 5-10°C |
> | ~7-8°C (muy frío, puede requerir ajuste) | > [!tip] Ventaja Andina | > |
> > Los valles interandinos a 2,500-3,500 metros tienen temperatura media anual de **12-16°C** — precisamente el rango ideal para maduración de quesos. Una cava en esta zona proporciona condiciones **perfectas** sin ningún sistema activo de control.

---

#### 2.1.2 Visualización del Perfil Térmico

```
PERFIL TÉRMICO ANUAL - COMPARACIÓN SUPERFICIE vs SUBSUELO
(Ejemplo: Valle Andino a 2800m)

T°C
 25 ┤                    ╭──────╮
    │                  ╱        ╲
 20 ┤                ╱            ╲
    │              ╱                ╲        ← SUPERFICIE
 15 ┤────────────────────────────────────── ← SUBSUELO 2m (~14°C)
    │            ╱                    ╲
 10 ┤          ╱                        ╲
    │        ╱                            ╲
  5 ┤      ╱                                ╲
    │    ╱                                    ╲
  0 ┤──╱────────────────────────────────────────╲──
    └────┬────┬────┬────┬────┬────┬────┬────┬────►
        ENE  MAR  MAY  JUL  SEP  NOV  ENE
                      MESES

La línea horizontal representa la ESTABILIDAD del subsuelo:
mientras la superficie varía 20°C, el subsuelo a 2m varía apenas 2-3°C.
```

---

### 2.2 La Humedad en el Subsuelo

> [!info] El Subsuelo Naturalmente Húmedo
> 
> El subsuelo tiende a mantener **humedad relativa alta** (75-95%) de forma natural debido a:
> 
> 1.  **Proximidad al nivel freático** — agua subterránea cercana
> 2.  **Evaporación limitada** — sin sol ni viento directo
> 3.  **Equilibrio con el suelo** — el suelo retiene humedad
> 4.  **Temperatura estable** — menos condensación/evaporación cíclica
> 
> [!abstract]- 💧 Humedad: Ventaja y Desafío
> 
> ### Humedad Ideal para Quesos
> 
> | Tipo de Queso | Humedad Óptima | Notas |
> |---|---|---|
> | Queso azul | 90-95% | Muy alta |
> | Queso de corteza lavada | 90-95% | Muy alta |
> | Queso semi-duro | 80-90% | Alta |
> | Queso duro | 75-85% | Moderada-alta |
> | Queso muy seco | 60-75% | Moderada |
> ### El Subsuelo Proporciona...
> 
> La mayoría de las cavas subterráneas naturalmente mantienen **80-95% de humedad** — ideal para la mayoría de quesos excepto los muy secos.
> 
> ### Cuándo Es un Problema
> 
> | Situación | Problema | Solución | Humedad >95% constante |
> |---|---|---|---|
> | Condensación, moho excesivo | Mejorar ventilación | Agua líquida entrando | Inundación, daño |
> | Drenaje, impermeabilización | Humedad <70% | Quesos se secan demasiado | Bandejas de agua, menos ventilación |
---

### 2.3 Ventilación: El Equilibrio Crítico

> [!important] El Arte de la Ventilación
> 
> Una cava necesita **algo** de ventilación para:
> 
> -   Renovar el aire (evitar acumulación de amoníaco, CO₂)
> -   Regular humedad (evitar condensación excesiva)
> -   Prevenir moho de aire estancado
> 
> Pero **demasiada** ventilación causa:
> 
> -   Fluctuaciones de temperatura
> -   Secado excesivo
> -   Pérdida de la estabilidad buscada

```mermaid
graph LR
    subgraph "EQUILIBRIO DE VENTILACIÓN"
        A["❌ SIN VENTILACIÓN<br/>━━━━━━━━━━━━━<br/>• Aire estancado<br/>• Acumulación CO₂<br/>• Moho excesivo<br/>• Olores fuertes"]

        B["✅ VENTILACIÓN ÓPTIMA<br/>━━━━━━━━━━━━━<br/>• Aire fresco suficiente<br/>• Humedad controlada<br/>• Temperatura estable<br/>• Sin corrientes"]

        C["❌ EXCESO VENTILACIÓN<br/>━━━━━━━━━━━━━<br/>• Temperatura variable<br/>• Secado rápido<br/>• Corrientes de aire<br/>• Pérdida de humedad"]
    end

    A --- B --- C

    style B fill:#90EE90,stroke:#333,stroke-width:2px
    style A fill:#FF6B6B,stroke:#333
    style C fill:#FF6B6B,stroke:#333
```

---

### 2.4 Resumen: Condiciones Ideales de una Cava

> [!success] Parámetros Objetivo
> 
> | Parámetro | Valor Ideal | Rango Aceptable |
> |---|---|---|
> | Crítico si... | **Temperatura** | 12-14°C |
> | 10-18°C | <8°C o >20°C | **Humedad relativa** |
> | 85-90% | 75-95% | <70% o condensación |
> | **Ventilación** | Mínima, controlada | Suficiente para aire fresco |
> | Corrientes fuertes | **Luz** | Ninguna (oscuridad) |
> | Mínima al entrar | Luz solar directa | **Vibraciones** |
> | Ninguna | Mínimas | Frecuentes/fuertes |
---

## 📍 3.0 SELECCIÓN DEL SITIO

### 3.1 Evaluación del Terreno

> [!info] La Ubicación Lo Es Todo
> 
> Una cava bien ubicada funcionará naturalmente durante décadas. Una mal ubicada requerirá trabajo constante o fallará. Invertir tiempo en **seleccionar el sitio correcto** es la decisión más importante del proyecto.

#### 3.1.1 Factores Críticos de Ubicación

```mermaid
graph TB
    subgraph "FACTORES DE SELECCIÓN DE SITIO"
        subgraph "🔴 CRÍTICOS (Eliminatorios)"
            C1["NIVEL FREÁTICO<br/>━━━━━━━━━━━━━<br/>Agua subterránea debe estar<br/>DEBAJO del piso de la cava<br/>Mínimo 0.5m debajo"]
            C2["DRENAJE<br/>━━━━━━━━━━━━━<br/>Agua de lluvia no debe<br/>acumularse en el sitio<br/>Pendiente favorable"]
            C3["ESTABILIDAD DEL SUELO<br/>━━━━━━━━━━━━━<br/>Suelo que no colapse<br/>Sin riesgo de derrumbe<br/>No en ladera inestable"]
        end

        subgraph "🟡 IMPORTANTES"
            I1["TIPO DE SUELO<br/>━━━━━━━━━━━━━<br/>Arcilla/limo ideal<br/>Evitar arena suelta<br/>Roca = difícil excavar"]
            I2["ACCESIBILIDAD<br/>━━━━━━━━━━━━━<br/>Cerca de casa/quesería<br/>Acceso fácil con quesos<br/>Protegido de intrusos"]
            I3["ORIENTACIÓN<br/>━━━━━━━━━━━━━<br/>Entrada no hacia sol fuerte<br/>Protegida de viento<br/>Preferir lado fresco"]
        end

        subgraph "🟢 DESEABLES"
            D1["Sombra natural (árboles)"]
            D2["Materiales de construcción cerca"]
            D3["Pendiente natural aprovechable"]
        end
    end

    style C1 fill:#FF6B6B,stroke:#333
    style C2 fill:#FF6B6B,stroke:#333
    style C3 fill:#FF6B6B,stroke:#333
    style I1 fill:#F9E79F,stroke:#333
    style I2 fill:#F9E79F,stroke:#333
    style I3 fill:#F9E79F,stroke:#333
```

---

#### 3.1.2 Evaluación del Nivel Freático

> [!danger] Factor Crítico #1: Agua Subterránea
> 
> Si el nivel freático (agua subterránea) está por encima del piso planeado de tu cava, tendrás una **piscina**, no una cava. Este es el factor más importante a evaluar.
> 
> [!abstract]- 🔍 Cómo Determinar el Nivel Freático
> 
> ### Método 1: Observación de Pozos Existentes
> 
> Si hay pozos en la zona:
> 
> -   Medir profundidad del agua en el pozo
> -   Considerar que fluctúa estacionalmente
> -   El nivel más ALTO del año es el crítico
> 
> ### Método 2: Excavación de Prueba
> 
> | El método más confiable: | 1.  Excavar un hoyo de prueba en el sitio propuesto | 2.  Profundidad: al menos 0.5m más que el piso planeado de la cava |
> |---|---|---|
> | 3.  Esperar 24-48 horas | 4.  Observar si entra agua | 5.  **Hacer esto en época de LLUVIAS** (nivel más alto) |
> ``` EXCAVACIÓN DE PRUEBA
> 
> ```
>      Nivel del suelo
> ```
> 
> ════════════════════════════ │ │ ← Excavación de prueba │ │ ─ ─ ─ ─ ─ │ ─ ─ ─ ─ ─ ← Profundidad planeada de cava │ │ ▼ ┌─────────────────────┐ │ ¿Entra agua aquí? │ └─────────────────────┘
> 
> SI entra agua → Subir nivel de cava o cambiar sitio NO entra agua → Sitio probablemente viable ```
> 
> ### Método 3: Observación de Vegetación
> 
> Indicadores de agua alta:
> 
> -   Juncos, totora, plantas de humedal
> -   Árboles de sauce, álamo
> -   Suelo siempre húmedo en superficie
> -   Charcos persistentes después de lluvia
> 
> Estos indican **nivel freático alto** — evitar el sitio o construir más superficial.
> 
> ### Método 4: Consulta Local
> 
> Preguntar a vecinos, agricultores locales:
> 
> -   ¿A qué profundidad encuentran agua en sus pozos?
> -   ¿Se inunda la zona en época de lluvias?
> -   ¿Han construido sótanos/bodegas? ¿Cómo les fue?

---

#### 3.1.3 Evaluación del Drenaje

> [!abstract]- 🌧️ El Agua de Lluvia Debe Escapar
> 
> ### Principio
> 
> La cava debe estar en un sitio donde el agua de lluvia:
> 
> -   NO se acumule sobre ella
> -   Drene LEJOS de la entrada
> -   NO filtre a través de las paredes
> 
> ### Evaluación Visual
> 
> ``` SITIOS BUENOS vs MALOS PARA DRENAJE
> 
> ❌ MALO: Punto bajo ✅ BUENO: Ladera/elevación
> 
> ```
>     agua                          agua
>   ↓     ↓                      ↓       ↓
>   ↓     ↓                        ↘   ↙
> ```
> 
> ▼ ↓ ▼ ↓ ▼ ↘ ↙ ════════════════ ═══════════════════ │ CAVA │ ← Agua entra │ CAVA │ │ inundable│ ═══════════════════ └──────────┘ El agua pasa de largo
> 
> ❌ MALO: Recibe escorrentía ✅ BUENO: Desvía escorrentía
> 
> ```
>     ╲                              ╲
>      ╲ agua                         ╲ agua
>       ╲                              ╲
>        ▼                              ╲
> ```
> 
> ═══════════════ ════╲══════════ │ CAVA │ │ ╲ CAVA │ │ recibe │ │ ╲ │ └──────────┘ └──────╲─────┘ ↓ agua sigue ```
> 
> ### Mejoras de Drenaje
> 
> Si el sitio es casi ideal pero tiene problemas menores de drenaje:
> 
> | Problema | Solución |
> |---|---|
> | Agua acumula arriba | Canal de desvío antes de la cava |
> | Pendiente hacia entrada | Umbral elevado + canal de drenaje |
> | Suelo impermeable | Drenaje francés alrededor |
> | Escorrentía de techo | Canaletas que alejen el agua |
---

#### 3.1.4 Tipos de Suelo y Su Idoneidad

> [!abstract]- 🪨 Evaluación del Tipo de Suelo
> 
> | Tipo de Suelo | Facilidad de Excavación | Estabilidad |
> |---|---|---|
> | Humedad Natural | Idoneidad | **Arcilla firme** |
> | ⭐⭐⭐ Media | ⭐⭐⭐⭐⭐ Excelente | Alta |
> | ⭐⭐⭐⭐⭐ Ideal | **Limo arcilloso** | ⭐⭐⭐⭐ Fácil |
> | ⭐⭐⭐⭐ Muy buena | Alta | ⭐⭐⭐⭐⭐ Ideal |
> | **Tierra mezclada** | ⭐⭐⭐⭐ Fácil | ⭐⭐⭐ Buena |
> | Media | ⭐⭐⭐⭐ Muy buena | **Arena arcillosa** |
> | ⭐⭐⭐⭐ Fácil | ⭐⭐⭐ Buena | Media-baja |
> | ⭐⭐⭐ Buena | **Arena suelta** | ⭐⭐⭐⭐⭐ Muy fácil |
> | ⭐ Mala (colapsa) | Baja | ⭐ Evitar |
> | **Grava** | ⭐⭐⭐ Media | ⭐⭐ Pobre (colapsa) |
> | Muy baja | ⭐⭐ Difícil | **Roca blanda** |
> | ⭐⭐ Difícil | ⭐⭐⭐⭐⭐ Excelente | Variable |
> | ⭐⭐⭐ Laborioso pero duradero | **Roca dura** | ⭐ Muy difícil |
> | ⭐⭐⭐⭐⭐ Excelente | Variable | ⭐⭐ Solo si hay herramientas |
> ### Prueba Simple de Suelo
> 
> | 1.  Tomar un puñado de tierra del sitio | 2.  Humedecer ligeramente | 3.  Intentar formar una "salchicha" de ~1cm de diámetro |
> |---|---|---|
> | Resultado | Indica | Implicación |
> | Se forma fácilmente, flexible | Alto contenido de arcilla | ✅ Excelente para cava |
> | Se forma pero se agrieta | Arcilla + limo | ✅ Bueno |
> | Se desmorona, no se forma | Alto contenido de arena | ⚠️ Necesita refuerzo |
> | Imposible de formar | Arena o grava pura | ❌ Requiere construcción diferente |
---

### 3.2 Selección de la Orientación

> [!abstract]- 🧭 Hacia Dónde Debe Mirar la Entrada
> 
> ### Principios de Orientación
> 
> La entrada de la cava debe:
> 
> -   **Evitar sol directo** (especialmente tarde que calienta más)
> -   **Protegerse del viento dominante** (evita corrientes)
> -   **Facilitar drenaje** (agua no entra)
> 
> ### Orientación Óptima por Hemisferio
> 
> | Hemisferio | Orientación Óptima | Evitar |
> |---|---|---|
> | Razón | **Sur (Andes)** | Norte o Este |
> | Oeste | Sol de tarde calienta mucho | **Norte** |
> | Sur o Este | Oeste | Sol de tarde calienta mucho |
> ### Aprovechamiento de Pendientes
> 
> Si el terreno tiene pendiente, puedes hacer una cava **semi-enterrada**:
> 
> ``` CAVA EN LADERA (Vista lateral)
> 
> ```
> | Nivel del suelo original | ╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱ | ╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱ |
> |---|---|---|
> | ╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱ | ╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱ | ╱╱╱╱┌───────────────────────────┐╱╱ |
> | ╱╱╱╱╱╱│                           │╱╱╱ | ╱╱╱╱╱╱╱╱│         CAVA              │╱╱╱╱ | ╱╱╱╱╱╱╱╱╱╱│                           │╱╱╱╱╱ |
> ```
> 
> ════════════│ ↑ │════════ ENTRADA│ 2-3m de │ TIERRA (fácil │ tierra encima │ NATURAL acceso)│ │ └───────────────────────────┘
> 
> VENTAJAS DE LADERA: ✅ Menos excavación (un lado ya es "pared") ✅ Entrada a nivel del suelo ✅ Drenaje natural (agua baja por pendiente) ✅ Buena cobertura de tierra ```

---

### 3.3 Checklist de Evaluación del Sitio

> [!abstract]- ✅ Lista de Verificación Pre-Construcción
> 
> ```
> ╔═══════════════════════════════════════════════════════════════╗
> ║ CHECKLIST DE EVALUACIÓN DEL SITIO ║
> ╠═══════════════════════════════════════════════════════════════╣
> ║ ║
> ║ FACTORES ELIMINATORIOS (Si falla alguno, buscar otro sitio) ║
> ║ □ Nivel freático confirmado DEBAJO del piso planeado ║
> ║ □ No hay riesgo de inundación por escorrentía ║
> ║ □ Suelo estable, no hay riesgo de colapso/deslizamiento ║
> ║ □ Terreno disponible legalmente (propiedad o permiso) ║
> ║ ║
> ║ FACTORES IMPORTANTES ║
> ║ □ Tipo de suelo evaluado (arcilla/limo preferible) ║
> ║ □ Acceso razonable desde casa/quesería ║
> ║ □ Orientación definida (evitar sol de tarde) ║
> ║ □ Plan de drenaje viable ║
> ║ ║
> ║ FACTORES DESEABLES ║
> ║ □ Sombra natural disponible (árboles, edificio) ║
> ║ □ Pendiente aprovechable ║
> ║ □ Materiales de construcción cerca ║
> ║ □ Mano de obra disponible ║
> ║ ║
> ║ DOCUMENTACIÓN ║
> ║ □ Dimensiones del espacio disponible medidas ║
> ║ □ Profundidad de excavación de prueba registrada ║
> ║ □ Fotos del sitio tomadas ║
> ║ □ Consulta con vecinos/locales realizada ║
> ║ ║
> ╚═══════════════════════════════════════════════════════════════╝
> ```

---

### 3.4 Conexiones de Esta Sección

Hacia

Código

Relación

←

`[[NTA-6.7.0e]]` §8

Enfriamiento natural (contexto)

→

Sección 4.0

Diseño y dimensionamiento

→

Sección 5.0

Materiales de construcción

→

`[[PC-6.7]]` §5

Higiene en el diseño

---

![](Pasted%20image%2020251227204434.png)

## 📐 4.0 DISEÑO Y DIMENSIONAMIENTO

### 4.1 Filosofía del Diseño: Antes de Excavar

> [!important] **Principio Rector**
> 
> Cada decisión de diseño tiene consecuencias que durarán décadas. Una cava es infraestructura permanente. Antes de clavar la primera pala, debes tener claridad absoluta sobre:
> 
> -   ¿Cuánto queso necesito madurar simultáneamente?
> -   ¿De qué tamaño serán mis quesos típicos?
> -   ¿Cuánto puedo excavar con los recursos disponibles?
> -   ¿Qué materiales tengo realmente a mano?

```mermaid
flowchart TB
    subgraph PREGUNTAS["🎯 PREGUNTAS FUNDAMENTALES ANTES DE DISEÑAR"]
        P1["❓ ¿Cuánto queso necesito<br/>madurar simultáneamente?"]
        P2["❓ ¿De qué tamaño serán<br/>mis quesos típicos?"]
        P3["❓ ¿Cuánto puedo excavar<br/>con los recursos disponibles?"]
        P4["❓ ¿Qué materiales tengo<br/>realmente a mano?"]
    end

    subgraph RESULTADO["📐 RESULTADO"]
        R1["📏 Dimensiones de la cava"]
        R2["🧱 Materiales a usar"]
        R3["⏱️ Tiempo de construcción"]
        R4["👥 Mano de obra necesaria"]
    end

    P1 --> R1
    P2 --> R1
    P3 --> R2
    P3 --> R3
    P4 --> R2
    P4 --> R4

    style PREGUNTAS fill:#1a1a2e,stroke:#4a90d9,stroke-width:2px
    style RESULTADO fill:#1a1a2e,stroke:#50c878,stroke-width:2px
```

---

### 4.2 Cálculo de Capacidad Necesaria

#### 4.2.1 El Razonamiento del Dimensionamiento

**¿Por qué importa el tamaño correcto?**

Una cava demasiado pequeña te obligará a sacar quesos antes de tiempo o rechazar producción. Una cava demasiado grande desperdicia trabajo de excavación y puede tener problemas para mantener humedad estable (demasiado volumen de aire).

**El cálculo parte de tres preguntas:**

1.  **¿Cuánta leche proceso por semana?**
2.  **¿Qué tipo de quesos haré principalmente?**
3.  **¿Cuánto tiempo maduran esos quesos?**

```mermaid
flowchart LR
    subgraph PEQUEÑA["❌ CAVA MUY PEQUEÑA"]
        A1["Quesos salen<br/>antes de tiempo"]
        A2["Rechazas<br/>producción"]
        A3["Calidad<br/>comprometida"]
    end

    subgraph CORRECTA["✅ CAVA CORRECTA"]
        B1["Capacidad justa<br/>+ 30% extra"]
        B2["Maduración<br/>completa"]
        B3["Espacio para<br/>crecimiento"]
    end

    subgraph GRANDE["⚠️ CAVA MUY GRANDE"]
        C1["Exceso de<br/>excavación"]
        C2["Humedad<br/>inestable"]
        C3["Recursos<br/>desperdiciados"]
    end

    style PEQUEÑA fill:#4a1a1a,stroke:#ff6b6b,stroke-width:2px
    style CORRECTA fill:#1a4a1a,stroke:#50c878,stroke-width:2px
    style GRANDE fill:#4a4a1a,stroke:#ffd93d,stroke-width:2px
```

#### 4.2.2 Método de Cálculo Paso a Paso

> [!example] **PROCEDIMIENTO: Calcular el Tamaño de Tu Cava**
> 
> **Paso 1: Determina tu producción semanal de queso**
> 
> | Tu situación | Leche/semana |
> |---|---|
> | Queso/semana (aprox.) | 1-2 cabras/vacas familiar |
> | 20-50 L | 2-5 kg |
> | Pequeña granja (3-5 animales) | 50-150 L |
> | 5-15 kg | Granja mediana (6-15 animales) |
> | 150-400 L | 15-40 kg |
> | Operación comunitaria | 400-1000 L |
> | 40-100 kg | *Regla general: 10 litros de leche ≈ 1 kg de queso duro* |
```mermaid
flowchart LR
    subgraph ENTRADA["🥛 LECHE SEMANAL"]
        L1["20-50 L<br/>1-2 animales"]
        L2["50-150 L<br/>3-5 animales"]
        L3["150-400 L<br/>6-15 animales"]
        L4["400-1000 L<br/>Operación grande"]
    end

    subgraph CONVERSION["⚙️ CONVERSIÓN"]
        C["10 L leche<br/>≈<br/>1 kg queso duro"]
    end

    subgraph SALIDA["🧀 QUESO SEMANAL"]
        Q1["2-5 kg"]
        Q2["5-15 kg"]
        Q3["15-40 kg"]
        Q4["40-100 kg"]
    end

    L1 --> C --> Q1
    L2 --> C --> Q2
    L3 --> C --> Q3
    L4 --> C --> Q4

    style CONVERSION fill:#2d4a6d,stroke:#4a90d9,stroke-width:3px
```

---

> [!example] **Paso 2: Determina el tiempo de maduración**
> 
> Tipo de queso principal
> 
> | Tiempo en cava | Queso fresco (no necesita cava) |
> |---|---|
> | 0 días | Semi-curado |
> | 30-60 días | Curado estándar |
> | 90-180 días | Muy curado/añejo |
> | 180-365+ días | --- |
> [!example] **Paso 3: Calcula el inventario máximo**

```mermaid
flowchart LR
    subgraph FORMULA["📊 FÓRMULA"]
        F["INVENTARIO<br/>MÁXIMO<br/>=<br/>Producción semanal<br/>×<br/>Semanas de maduración"]
    end

    subgraph EJEMPLO["📝 EJEMPLO CONCRETO"]
        E1["10 kg/semana"]
        E2["× 12 semanas<br/>(3 meses)"]
        E3["= 120 kg<br/>simultáneamente"]
    end

    F --- E1 --> E2 --> E3

    style FORMULA fill:#2d4a6d,stroke:#4a90d9,stroke-width:2px
    style E3 fill:#1a4a1a,stroke:#50c878,stroke-width:3px
```

> [!example] **Ejemplo concreto:**
> 
> -   Produces 10 kg de queso por semana
> -   Quieres madurar quesos por 3 meses (12 semanas)
> -   Inventario máximo = 10 kg × 12 semanas = **120 kg de queso simultáneamente**
> 
> [!example] **Paso 4: Convierte a espacio de estantes**
> 
> Regla práctica: **1 metro cuadrado de estante sostiene 15-25 kg de queso** (dependiendo del grosor y formato del queso).
> 
> ```mermaid flowchart TB subgraph CALCULO["📐 CÁLCULO DE ÁREA"] direction LR I["Inventario: 120 kg"] --> D["÷ 20 kg/m²"] --> A["= 6 m² de estantes"] end

```
subgraph DISTRIBUCION["📦 DISTRIBUCIÓN EN CAVA"]
    direction TB
    EST["6 m² de estantes"]
    L1["Lado izquierdo:<br/>3 niveles × 0.5m prof × 2m largo<br/>= 3 m²"]
    L2["Lado derecho:<br/>3 niveles × 0.5m prof × 2m largo<br/>= 3 m²"]
    PAS["Pasillo central:<br/>0.8-1.0 m ancho"]

    EST --> L1
    EST --> L2
    L1 --- PAS --- L2
end

CALCULO --> DISTRIBUCION

style A fill:#1a4a1a,stroke:#50c878,stroke-width:3px
```

````

> [!info] Para el ejemplo: 120 kg ÷ 20 = **6 m² de superficie de estantes**

> [!example] **Paso 5: Diseña la cava para esos estantes**
> 
> Si tienes estantes en ambos lados de un pasillo central:
> 
> - Cada lado tiene estantes de ~40-50 cm de profundidad
> - Necesitas ~80-100 cm de pasillo central
> - Ancho total mínimo: 2 metros
> 
> Para 6 m² de estantes con estantes a ambos lados:
> 
> - Si cada lado tiene 50 cm de profundidad × 3 niveles = 1.5 m² por metro de largo por lado
> - Ambos lados = 3 m² por metro de largo
> - Necesitas: 6 ÷ 3 = **2 metros de largo** (mínimo)
> 
> **Resultado para el ejemplo: Cava de 2m × 2m × 2m de alto** (mínimo)


```mermaid
flowchart TB
    subgraph DIMENSIONES["📏 DIMENSIONES RESULTANTES"]
        direction TB

        ANCHO["ANCHO TOTAL: 2.0 m<br/>━━━━━━━━━━━━━━━━━━<br/>Estante izq: 0.5m<br/>Pasillo: 1.0m<br/>Estante der: 0.5m"]

        LARGO["LARGO: 2.0 m<br/>━━━━━━━━━━━━━━━━━━<br/>Para 6m² de estantes<br/>con 3 niveles por lado"]

        ALTO["ALTO: 2.0-2.2 m<br/>━━━━━━━━━━━━━━━━━━<br/>Persona de pie + espacio<br/>para 3-4 niveles estantes"]
    end

    subgraph RESULTADO["✅ CAVA MÍNIMA"]
        R["2m × 2m × 2m<br/>Capacidad: ~120 kg"]
    end

    ANCHO --> RESULTADO
    LARGO --> RESULTADO
    ALTO --> RESULTADO

    style RESULTADO fill:#1a4a1a,stroke:#50c878,stroke-width:3px
````

![](Pasted%20image%2020251228102035.png)

---

### 4.3 Dimensiones Recomendadas por Escala

Escala de Operación

Dimensiones Internas (L×A×H)

Capacidad Aproximada

Tiempo de Excavación

**Familiar mínima**

1.5m × 1.5m × 1.8m

30-50 kg

1-2 semanas (1-2 personas)

**Familiar estándar**

2m × 2m × 2m

80-120 kg

2-3 semanas (1-2 personas)

**Pequeña granja**

3m × 2m × 2.2m

150-250 kg

3-5 semanas (2-3 personas)

**Granja mediana**

4m × 2.5m × 2.2m

300-500 kg

5-8 semanas (3-4 personas)

**Comunitaria**

6m × 3m × 2.5m

600-1000 kg

2-3 meses (equipo)

> [!tip] **Recomendación Práctica**
> 
> **Construye un 30-50% más grande de lo que calculas necesitar.** Las razones:
> 
> 1.  Tu producción probablemente crecerá
> 2.  Algunos quesos necesitarán más tiempo del planeado
> 3.  El esfuerzo extra de excavación es menor que construir una segunda cava después
> 4.  Espacio extra ayuda a la circulación de aire

---

### 4.4 Configuración y Forma de la Cava

#### 4.4.1 ¿Por Qué la Forma Importa?

La forma afecta:

-   **Estabilidad estructural**: Ciertas formas resisten mejor el peso de la tierra
-   **Flujo de aire**: El aire debe circular sin estancarse
-   **Uso del espacio**: Maximizar estantes minimizando excavación
-   **Facilidad de construcción**: Algunas formas son más simples de hacer

```mermaid
flowchart TB
    subgraph AFECTA["🎯 LA FORMA AFECTA:"]
        A["⚖️ Estabilidad estructural<br/>Resistencia al peso de tierra"]
        B["💨 Flujo de aire<br/>Circulación sin estancamiento"]
        C["📦 Uso del espacio<br/>Máximo estante, mínima excavación"]
        D["🔨 Facilidad de construcción<br/>Complejidad técnica"]
    end

    style AFECTA fill:#1a1a2e,stroke:#4a90d9,stroke-width:2px
```

#### 4.4.2 Formas Recomendadas y Sus Razones

```mermaid
flowchart TB
    subgraph BOVEDA["🏛️ FORMA ABOVEDADA"]
        direction TB

        subgraph ESTRUCTURA["Estructura"]
            T["TECHO: Arco de medio punto<br/>Distribuye peso hacia paredes"]
            P["PAREDES: Verticales 2-2.5m<br/>Maximizan espacio estantes"]
            S["SUELO: Plano, nivelado<br/>Facilita trabajo y limpieza"]
        end

        subgraph VENTAJAS["✅ Ventajas"]
            V1["No necesita viga central"]
            V2["Dura siglos"]
            V3["Máximo espacio útil"]
            V4["Peso distribuido naturalmente"]
        end

        subgraph USO["📍 Usar cuando:"]
            U1["Construyes con piedra/ladrillo/adobe"]
            U2["Quieres máxima durabilidad"]
            U3["Tienes tiempo para hacerlo bien"]
        end
    end

    style BOVEDA fill:#1a4a1a,stroke:#50c878,stroke-width:2px
```

> [!abstract] **FORMA 1: Rectangular con Techo Abovedado** ⭐ RECOMENDADA
> 
> **Descripción:** Paredes verticales, techo en arco (medio cañón)
> 
> **Por qué funciona:**
> 
> -   El arco distribuye el peso de la tierra hacia las paredes
> -   No necesita viga central que puede pudrirse
> -   Las paredes rectas maximizan el espacio para estantes
> -   Relativamente simple de construir con moldes
> 
> **Cuándo usarla:** Cuando construyes con piedra, ladrillo o adobe y quieres máxima durabilidad
> 
> **Visualización en corte transversal:**
> 
> | Elemento | Descripción | Techo |
> |---|---|---|
> | Arco de medio punto, curvo hacia arriba | Paredes | Verticales, 2-2.5m de alto |
> | Ancho | 2-3m típico | Estantes |
> | Adosados a ambas paredes laterales | Pasillo | Centro, 80-100cm de ancho |
![](Pasted%20image%2020251228101303.png)

> [!abstract] **FORMA 2: Rectangular con Techo Plano y Vigas**

```mermaid
flowchart TB
    subgraph VIGAS["🪵 FORMA CON VIGAS DE MADERA"]
        direction TB

        subgraph ESTRUCTURA["Estructura"]
            T["TECHO: Vigas gruesas + tablas<br/>Capa impermeabilizante + tierra"]
            P["PAREDES: Verticales<br/>Soportan extremos de vigas"]
            S["SUELO: Plano, nivelado"]
        end

        subgraph VENTAJAS["✅ Ventajas"]
            V1["Más simple de construir"]
            V2["Usa madera disponible"]
            V3["Máximo volumen interior"]
        end

        subgraph DESVENTAJAS["⚠️ Desventajas"]
            D1["Vigas se pudren (10-30 años)"]
            D2["Requiere vigas MUY gruesas"]
            D3["Riesgo si falla una viga"]
        end

        subgraph USO["📍 Usar cuando:"]
            U1["Madera abundante y gruesa"]
            U2["Clima seco"]
            U3["Puedes reemplazar vigas"]
        end
    end

    style VIGAS fill:#4a4a1a,stroke:#ffd93d,stroke-width:2px
```

> [!abstract] **Descripción:** Paredes y techo planos, sostenido por vigas de madera
> 
> **Por qué funciona:**
> 
> -   Más simple de construir
> -   Usa materiales disponibles (madera, tablas)
> -   Maximiza el volumen interior
> 
> **Por qué puede fallar:**
> 
> -   Las vigas de madera eventualmente se pudren (10-30 años)
> -   Requiere vigas gruesas para soportar el peso de la tierra
> -   Si una viga falla, el techo puede colapsar
> 
> **Cuándo usarla:** Cuando tienes madera abundante, clima seco, y puedes reemplazar vigas periódicamente
> 
> [!abstract] **FORMA 3: Cava en Ladera (Semi-enterrada)**

```mermaid
flowchart TB
    subgraph LADERA["🏔️ CAVA EN LADERA"]
        direction TB

        subgraph CONCEPTO["Concepto"]
            C["Excavación HORIZONTAL en pendiente<br/>La ladera misma forma paredes y techo<br/>Entrada a nivel del suelo natural"]
        end

        subgraph VENTAJAS["✅ Ventajas"]
            V1["Menos excavación vertical"]
            V2["Entrada sin escaleras"]
            V3["Drenaje natural"]
            V4["Puede usar roca natural"]
        end

        subgraph REQUISITOS["📋 Requisitos"]
            R1["Ladera estable disponible"]
            R2["Suelo que no se derrumbe"]
            R3["Sin riesgo de deslizamiento"]
        end
    end

    style LADERA fill:#2d4a6d,stroke:#4a90d9,stroke-width:2px
```

> [!abstract] **Descripción:** Excavada horizontalmente en una ladera, entrada a nivel del suelo
> 
> **Por qué funciona:**
> 
> -   Menos excavación vertical (no sacas tierra hacia arriba)
> -   Entrada fácil sin escaleras
> -   Drenaje natural (agua sale sola)
> -   Puede aprovechar roca natural como paredes/techo
> 
> **Cuándo usarla:** Si tienes una ladera con suelo estable disponible
> 
> **Precauciones:**
> 
> -   Evaluar estabilidad de la ladera (no debe haber riesgo de deslizamiento)
> -   Puede necesitar refuerzo en la entrada donde el suelo es más delgado

![](Pasted%20image%2020251228101519.png)

---

### 4.5 Profundidad: ¿Cuánto Excavar?

#### 4.5.1 El Razonamiento de la Profundidad

**¿Por qué más profundo es mejor (hasta cierto punto)?**

Profundidad

Temperatura

Estabilidad

Esfuerzo

Recomendación

1.0 m

Variable (±5°C)

Baja

Bajo

❌ Insuficiente

1.5 m

Moderada (±3°C)

Media

Medio

⚠️ Mínimo aceptable

2.0 m

Buena (±2°C)

Buena

Alto

✅ Recomendado

2.5 m

Muy buena (±1°C)

Muy buena

Muy alto

✅ Ideal

3.0+ m

Excelente (<±1°C)

Excelente

Extremo

⚠️ Solo si vale la pena

```mermaid
flowchart TB
    subgraph PROFUNDIDAD["📏 PROFUNDIDAD vs ESTABILIDAD TÉRMICA"]
        direction LR

        subgraph P1["1.0 m"]
            T1["Temp: Variable ±5°C"]
            E1["❌ INSUFICIENTE"]
        end

        subgraph P2["1.5 m"]
            T2["Temp: Moderada ±3°C"]
            E2["⚠️ MÍNIMO"]
        end

        subgraph P3["2.0 m"]
            T3["Temp: Buena ±2°C"]
            E3["✅ RECOMENDADO"]
        end

        subgraph P4["2.5-3.0 m"]
            T4["Temp: Excelente ±1°C"]
            E4["✅ IDEAL"]
        end
    end

    P1 --> P2 --> P3 --> P4

    style P1 fill:#4a1a1a,stroke:#ff6b6b
    style P2 fill:#4a4a1a,stroke:#ffd93d
    style P3 fill:#1a4a1a,stroke:#50c878
    style P4 fill:#1a4a2a,stroke:#50c878,stroke-width:3px
```

**La regla práctica:** El *piso* de la cava debe estar al menos a **2 metros** bajo el nivel del suelo circundante. Esto significa:

-   Si tu cava tiene 2m de altura interna
-   Y el piso está a 2m de profundidad
-   El techo estará aproximadamente a nivel del suelo (o justo debajo)
-   Luego agregas 0.5-1m de tierra encima del techo

---

## 🧱 5.0 MATERIALES DE CONSTRUCCIÓN

### 5.1 Filosofía de Materiales

> [!important] **Principio de Selección**
> 
> Usa lo que tengas disponible localmente. Los mejores materiales son los que:
> 
> 1.  **Existen en tu zona** sin necesidad de transporte largo
> 2.  **Conoces cómo trabajar** o puedes aprender
> 3.  **Duran en tu clima** específico
> 4.  **No introducen toxinas** al ambiente de maduración

```mermaid
flowchart TB
    subgraph CRITERIOS["🎯 CRITERIOS DE SELECCIÓN DE MATERIALES"]
        direction TB

        C1["📍 DISPONIBILIDAD LOCAL<br/>Sin transporte largo ni compras lejanas"]
        C2["🔧 CONOCIMIENTO<br/>Sabes trabajarlo o puedes aprender"]
        C3["⏱️ DURABILIDAD<br/>Resiste tu clima específico"]
        C4["🧀 SEGURIDAD ALIMENTARIA<br/>No introduce toxinas al ambiente"]

        C1 --> IDEAL["✅ MATERIAL IDEAL"]
        C2 --> IDEAL
        C3 --> IDEAL
        C4 --> IDEAL
    end

    style IDEAL fill:#1a4a1a,stroke:#50c878,stroke-width:3px
```

---

### 5.2 Materiales para Paredes: Comparación Detallada

#### 5.2.1 PIEDRA NATURAL

```mermaid
flowchart LR
    subgraph COMPARACION["🧱 COMPARACIÓN DE MATERIALES PARA PAREDES"]
        direction TB

        subgraph PIEDRA["🪨 PIEDRA"]
            P1["Durabilidad: ⭐⭐⭐⭐⭐"]
            P2["Dificultad: ⭐⭐⭐ Media"]
            P3["Masa térmica: Excelente"]
            P4["Vida útil: Siglos"]
        end

        subgraph ADOBE["🧱 ADOBE"]
            A1["Durabilidad: ⭐⭐⭐⭐"]
            A2["Dificultad: ⭐⭐ Baja"]
            A3["Masa térmica: Excelente"]
            A4["Vida útil: 50-100+ años"]
        end

        subgraph LADRILLO["🧱 LADRILLO COCIDO"]
            L1["Durabilidad: ⭐⭐⭐⭐⭐"]
            L2["Dificultad: ⭐⭐⭐ Media"]
            L3["Masa térmica: Muy buena"]
            L4["Vida útil: Siglos"]
        end
    end

    style PIEDRA fill:#4a3728,stroke:#8b7355
    style ADOBE fill:#8b4513,stroke:#d2691e
    style LADRILLO fill:#b22222,stroke:#cd5c5c
```

> [!example]- **PIEDRA: El Material de los Siglos**
> 
> **Por qué es excelente:**
> 
> -   Dura literalmente siglos (las cavas romanas aún existen)
> -   Alta masa térmica (estabiliza temperatura)
> -   Resistente a humedad y plagas
> -   Permite cierto "respiro" de la pared (regula humedad)
> -   No se pudre, no se come, no se quema
> 
> **Tipos de piedra y su uso:**
> 
> | Tipo | Características |
> |---|---|
> | Uso en cava | Piedra de río (canto rodado) |
> | Redondeada, dura, variada | Buena para muros gruesos con mortero abundante |
> | Piedra de cantera (labrada) | Formas regulares |
> | Excelente, permite muros más delgados y estables | Piedra laja (plana) |
> | Plana, fácil de apilar | Muy buena, especialmente para techos abovedados |
> | Piedra volcánica | Porosa, ligera |
> | Buena, el peso es menor pero es más absorbente | **Cómo construir con piedra — Fundamentos:** |
> 1.  **Selección:** Recolecta piedras de tamaños variados. Necesitas piedras grandes (base), medianas (cuerpo), y pequeñas (rellenar huecos).
>     
> 2.  **Principio de construcción:** Cada piedra debe descansar establemente sobre las de abajo. Los huecos se rellenan con piedras pequeñas y mortero.
>     
> 3.  **Mortero tradicional:**
>     
>     -   1 parte cal apagada
>     -   3 partes arena
>     -   Agua hasta consistencia de "mantequilla espesa"
>     -   (Alternativa: barro arcilloso si no hay cal)
>     -   **Espesor de muro:** Mínimo 40-50 cm para estabilidad y masa térmica
> 
> **Tiempo de trabajo:** 1-2 m² de muro por día por persona experimentada

![](Pasted%20image%2020251228101800.png)

#### 5.2.2 ADOBE (Ladrillos de Barro Crudo)

> [!example]- **ADOBE: El Material del Pueblo**
> 
> **Por qué funciona para cavas:**
> 
> -   Hecho de materiales universalmente disponibles (tierra, agua, paja)
> -   Excelente masa térmica
> -   "Respira" — regula humedad naturalmente
> -   Fácil de hacer sin herramientas especiales
> -   Reparable con los mismos materiales
> 
> **Por qué puede fallar:**
> 
> -   El agua líquida lo destruye
> -   En una cava DEBE estar protegido de infiltración
> -   Requiere repello/enlucido interior para durabilidad
> 
> **Cómo hacer adobes — Procedimiento completo:**
> 
> **Materiales para ~100 adobes:**
> 
> -   1 m³ de tierra arcillosa (30-40% arcilla ideal)
> -   10-15 kg de paja picada (5-10 cm de largo)
> -   Agua suficiente para mezclar
> -   Molde de madera (típico: 30×15×10 cm)

#### Procedimiento: Fabricación de Adobes

> [!example]- **MÉTODO PASO A PASO: Fabricar Adobes**
> 
> **Materiales para ~100 adobes:**
> 
> Material
> 
> | Cantidad | Notas |
> |---|---|
> | Tierra arcillosa | 1 m³ |
> | 30-40% arcilla ideal | Paja picada |
> | 10-15 kg | Trozos de 5-10 cm |
> | Agua | ~200 L |
> | Agregar gradualmente | Molde de madera |
> | 1 | Dimensiones: 30×15×10 cm |
> | --- | **PRUEBA DE TIERRA (antes de empezar):** |
> | 1.  Tomar puñado de tierra | 2.  Humedecer ligeramente |
> | 3.  Intentar formar "salchicha" de 1 cm diámetro | Resultado |
> | Significa | Acción |
> | Se forma fácil, flexible | Mucha arcilla |
> | ✅ Ideal, o agregar arena | Se forma pero se agrieta |
> | Arcilla + limo | ✅ Buena |
> | Se desmorona | Mucha arena |
> | ⚠️ Agregar arcilla | --- |
> | **PASO 1: PREPARAR LA MEZCLA** | 4.  Romper todos los terrones de tierra |
> | 5.  Remojar tierra en agua 12-24 horas (opcional pero mejora mezcla) | 6.  Agregar agua gradualmente mientras mezclas |
> | 7.  Mezclar con pies descalzos o azadón (los pies son mejores) | 8.  Pisar/mezclar hasta consistencia uniforme |
> | 9.  Incorporar paja picada gradualmente | 10.  Continuar mezclando hasta distribución uniforme |
> **Consistencia correcta:** Como plastilina firme. Se puede moldear pero no escurre agua.
> 
> ---
> 
> **PASO 2: MOLDEAR**
> 
> | 11.  Preparar área plana de secado (suelo, tablas, o plástico) | 12.  Humedecer el molde (interior) con agua |
> |---|---|
> | 13.  Espolvorear arena fina en molde (evita que pegue) | 14.  Tomar masa suficiente para llenar molde |
> | 15.  Lanzar con fuerza dentro del molde (elimina aire) | 16.  Presionar bien en las esquinas |
> | 17.  Enrasar superficie con regla o tabla | 18.  Colocar molde sobre área de secado |
> | 19.  Voltear molde con golpe seco | 20.  Levantar molde cuidadosamente |
> | 21.  Repetir para siguiente adobe (dejar 5 cm entre adobes) | --- |
> | **PASO 3: SECADO** | Fase |
> | Tiempo | Acción |
> | Inicial | 2-3 días |
> | Dejar en SOMBRA, no mover | Volteo |
> | Día 3-4 | Voltear para secar lado inferior |
> | Apilado | Día 7-10 |
> | Apilar "en espina" para que circule aire | Terminado |
> | Día 14-28 | Listo cuando suena HUECO al golpearlo |
> | **Prueba final:** Un buen adobe NO se rompe si cae desde 1 metro. | --- |
> | **PASO 4: CONSTRUCCIÓN DE MURO** | Igual que piedra, pero: |
> -   Mortero = misma mezcla de adobe (sin paja, más líquida)
> -   Espesor mínimo: 30 cm (2 adobes de ancho)
> -   Aplicar repello interior después (protege de la humedad)

---

```mermaid
flowchart TB
    subgraph PROCESO_ADOBE["🧱 PROCESO COMPLETO DE ADOBE"]
        direction LR

        M["Mezcla<br/>━━━━━<br/>Tierra + agua<br/>+ paja<br/>1-2 horas"] --> 
        F["Moldeo<br/>━━━━━<br/>100 adobes<br/>= 1 día<br/>2 personas"] --> 
        S["Secado<br/>━━━━━<br/>2-4 semanas<br/>en sombra<br/>voltear"] --> 
        C["Construcción<br/>━━━━━<br/>Igual que<br/>muro piedra<br/>con mortero"]
    end

    style M fill:#8b4513,stroke:#d2691e
    style F fill:#a0522d,stroke:#deb887
    style S fill:#d2b48c,stroke:#f5deb3
    style C fill:#cd853f,stroke:#f4a460
```

---

![](Pasted%20image%2020251228103001.png)

#### 5.2.3 LADRILLO COCIDO

> [!example] **LADRILLO: Durabilidad Mejorada**
> 
> **Ventajas sobre adobe:**
> 
> -   Resistente al agua
> -   Más duro y duradero
> -   Paredes pueden ser más delgadas
> -   No requiere repello obligatorio
> 
> **Desventajas:**
> 
> -   Requiere horno para cocción (combustible, trabajo)
> -   Más difícil de hacer artesanalmente
> -   Menos capacidad de "respiro"
> 
> **Cuándo usarlo:** Si ya hay producción local de ladrillos, o si tienes acceso a un horno y combustible.
> 
> **Espesor de muro:** 20-30 cm (1-1.5 ladrillos de espesor)

---

### 5.3 Materiales para Techo

#### 5.3.1 Comparación de Opciones

Material

Durabilidad

Dificultad

Peso que soporta

Mejor para...

Bóveda de piedra

⭐⭐⭐⭐⭐

Alta

Excelente

Cavas permanentes, climas húmedos

Bóveda de ladrillo

⭐⭐⭐⭐⭐

Alta

Excelente

Cavas permanentes

Vigas madera + tablas

⭐⭐⭐

Media

Buena

Climas secos, madera disponible

Losa de concreto

⭐⭐⭐⭐

Alta

Excelente

Si hay cemento disponible

Troncos + tierra

⭐⭐

Baja

Limitada

Solución temporal o climas secos

```mermaid
flowchart TB
    subgraph TECHOS["🏗️ OPCIONES DE TECHO"]
        direction TB

        subgraph BOVEDA["⭐ BÓVEDA DE PIEDRA/LADRILLO"]
            BV1["Durabilidad: SIGLOS"]
            BV2["Complejidad: ALTA"]
            BV3["Peso soportado: EXCELENTE"]
            BV4["Mejor para: Permanencia total"]
        end

        subgraph VIGAS["VIGAS + TABLAS"]
            VI1["Durabilidad: 10-30 años"]
            VI2["Complejidad: MEDIA"]
            VI3["Peso soportado: BUENA"]
            VI4["Mejor para: Madera disponible"]
        end

        subgraph TRONCOS["TRONCOS + TIERRA"]
            TR1["Durabilidad: 5-15 años"]
            TR2["Complejidad: BAJA"]
            TR3["Peso soportado: LIMITADA"]
            TR4["Mejor para: Temporal/emergencia"]
        end
    end

    style BOVEDA fill:#1a4a1a,stroke:#50c878,stroke-width:2px
    style VIGAS fill:#4a4a1a,stroke:#ffd93d
    style TRONCOS fill:#4a3a1a,stroke:#daa520
```

#### 5.3.2 El Método de la Bóveda — Por Qué Funciona

> [!info] **Física de la Bóveda**
> 
> Una bóveda (techo curvo en arco) es estructuralmente superior a un techo plano porque:
> 
> **El problema del techo plano:**
> 
> -   El peso de la tierra empuja hacia abajo
> -   El material del techo debe resistir "doblándose" (flexión)
> -   La madera en flexión eventualmente falla
> 
> **La solución del arco:**
> 
> -   El peso empuja hacia abajo
> -   La curva convierte la presión vertical en presión diagonal
> -   La presión se transmite a los lados (las paredes)
> -   Las paredes resisten en compresión (mucho más fuertes)
> -   No hay flexión, no hay falla
> 
> **Por eso las bóvedas de piedra duran siglos:** La piedra es excelente en compresión, terrible en flexión. La bóveda aprovecha su fortaleza.

---

### 5.4 Materiales para Impermeabilización

> [!warning] **El Enemigo Principal: Agua Líquida**
> 
> Tu cava debe:
> 
> -   ✅ Permitir vapor de agua (humedad del aire)
> -   ❌ Bloquear agua líquida (lluvia, filtración)
> 
> La impermeabilización va por FUERA de la estructura (entre las paredes y la tierra).

#### 5.4.1 Opciones de Impermeabilización

Material

Disponibilidad

Efectividad

Durabilidad

Cómo aplicar

**Arcilla apisonada**

Universal

⭐⭐⭐

⭐⭐⭐⭐

Capa de 10-15cm de arcilla pura, compactada

**Cal hidráulica**

Media

⭐⭐⭐⭐

⭐⭐⭐⭐⭐

Mezcla cal+arcilla+arena, aplicar como repello

**Brea/alquitrán**

Baja (industrial)

⭐⭐⭐⭐⭐

⭐⭐⭐⭐

Pintar sobre superficie

**Resina de pino**

Regional

⭐⭐⭐

⭐⭐⭐

Calentar y aplicar caliente

**Plástico grueso**

Industrial

⭐⭐⭐⭐⭐

⭐⭐ (se degrada)

Envolver estructura, evitar perforaciones

---

## 🔨 6.0 MÉTODOS DE CONSTRUCCIÓN

### 6.1 Preparación del Sitio

> [!example]- **PROCEDIMIENTO: Preparación Antes de Excavar**
> 
> **Materiales necesarios:**
> 
> -   Estacas de madera (8-12)
> -   Cordel o cuerda
> -   Cinta métrica o vara de medir
> -   Cal o ceniza (para marcar)
> -   Nivel (o manguera transparente con agua)
> 
> **Paso 1: Limpiar el área**
> 
> -   Remover vegetación en área 2m mayor que la cava planeada
> -   Quitar piedras superficiales y raíces
> -   Nivelar irregularidades obvias
> 
> **Paso 2: Marcar las dimensiones**
> 
> -   Clavar estaca en una esquina
> -   Medir y clavar las otras tres esquinas
> -   Verificar que los ángulos sean rectos:
>     -   *Método 3-4-5*: Un triángulo con lados de 3, 4 y 5 unidades tiene un ángulo recto
>     -   Mide 3m en un lado, 4m en el otro, la diagonal debe ser exactamente 5m
> -   Conectar estacas con cordel
> -   Marcar el perímetro con cal o ceniza
> 
> **Paso 3: Marcar zona de trabajo**
> 
> -   Marcar un segundo perímetro 1m afuera del primero
> -   Esta es tu zona de acopio de tierra excavada
> -   Decidir dónde irá la rampa de acceso (si aplica)
> 
> **Paso 4: Planificar destino de la tierra**
> 
> -   La excavación producirá 8-20 m³ de tierra (según tamaño)
> -   Planificar dónde la colocarás:
>     -   Parte servirá para cubrir el techo después
>     -   El resto puede nivelar otras áreas o hacer adobes

```mermaid
flowchart TB
    subgraph PREPARACION["📍 PASOS DE PREPARACIÓN DEL SITIO"]
        direction TB

        P1["PASO 1: LIMPIAR ÁREA<br/>━━━━━━━━━━━━━━━━━<br/>• Remover vegetación<br/>• Quitar piedras y raíces<br/>• Área = cava + 2m extra"]

        P2["PASO 2: MARCAR PERÍMETRO<br/>━━━━━━━━━━━━━━━━━<br/>• Clavar estacas en esquinas<br/>• Verificar ángulos rectos (3-4-5)<br/>• Conectar con cordel<br/>• Marcar con cal"]

        P3["PASO 3: ZONA DE TRABAJO<br/>━━━━━━━━━━━━━━━━━<br/>• Marcar segundo perímetro +1m<br/>• Definir área de acopio tierra<br/>• Ubicar rampa de acceso"]

        P4["PASO 4: PLANIFICAR TIERRA<br/>━━━━━━━━━━━━━━━━━<br/>• Calcular volumen (L×A×Prof)<br/>• Reservar para cubrir techo<br/>• Destinar resto (nivelación, adobes)"]

        P1 --> P2 --> P3 --> P4
    end
```

---

### 6.2 Excavación

#### 6.2.1 Herramientas Necesarias

Herramienta

Uso principal

Alternativas

Pico

Romper suelo duro, raíces

Barreta, azadón pesado

Pala cuadrada

Cortar bordes, excavar

—

Pala redonda

Recoger tierra suelta

—

Carretilla

Transportar tierra

Cubetas, costales

Barreta

Romper piedras, suelo muy duro

Pico grande

Nivel

Verificar horizontalidad

Manguera con agua

```mermaid
flowchart TB
    subgraph EXCAVACION["⛏️ FASES DE EXCAVACIÓN"]
        direction TB

        subgraph F1["FASE 1: Capa Superficial (0-50cm)"]
            F1A["Remover toda el área marcada"]
            F1B["Separar tierra negra (útil para jardín)"]
            F1C["Observar: ¿Suelo como esperabas?"]
        end

        subgraph F2["FASE 2: Excavación Media (50-150cm)"]
            F2A["Continuar en capas de 30-50cm"]
            F2B["Crear rampa provisional de acceso"]
            F2C["Verificar horizontalidad frecuentemente"]
        end

        subgraph F3["FASE 3: Excavación Profunda (150-250cm)"]
            F3A["Trabajo más lento (distancia mayor)"]
            F3B["Sistema de cubeta+cuerda si no hay rampa"]
            F3C["⚠️ Si aparece agua: EVALUAR"]
        end

        subgraph F4["FASE 4: Refinamiento"]
            F4A["Nivelar piso con precisión"]
            F4B["Alisar paredes"]
            F4C["Excavar zanjas para cimientos"]
        end

        F1 --> F2 --> F3 --> F4
    end
```

> [!example]- **PROCEDIMIENTO DETALLADO: Excavación**
> 
> **Herramientas:**
> 
> | Herramienta | Uso principal |
> |---|---|
> | Pico | Romper suelo duro, raíces |
> | Pala cuadrada | Cortar bordes verticales |
> | Pala redonda | Recoger tierra suelta |
> | Carretilla | Transportar tierra |
> | Barreta | Suelo muy duro, piedras |
> | Nivel | Verificar horizontal |
> | --- | **TÉCNICA DE TRABAJO EFICIENTE:** |
> -   Persona A: Excava y llena carretilla/cubetas
> -   Persona B: Transporta tierra afuera y vacía
> -   **Rotar roles cada 30-60 minutos** (evita fatiga)
> -   Descanso de 10 min cada hora de trabajo pesado
> 
> ---
> 
> **TIEMPOS ESTIMADOS DE EXCAVACIÓN:**
> 
> | Tamaño cava | Volumen | Tiempo (2 personas) |
> |---|---|---|
> | Tiempo (4 personas) | 1.5×1.5×2m | ~4.5 m³ |
> | 3-5 días | 2-3 días | 2×2×2m |
> | ~8 m³ | 5-8 días | 3-4 días |
> | 3×2×2.2m | ~13 m³ | 8-12 días |
> | 5-7 días | 4×2.5×2.2m | ~22 m³ |
> | 2-3 semanas | 10-14 días | *Asume suelo de dificultad media. Arcilla dura o rocas pueden duplicar tiempos.* |
> | --- | **CUANDO DETENERSE Y EVALUAR:** | Situación |
> | Acción | Aparece agua | ¿Nivel freático o filtración? Puede necesitar subir el piso |
> | Piedra grande inamovible | Incorporar a la estructura o rodear | Pared se desmorona |
> | Reforzar con tablas temporales, evaluar estabilidad | Cambio drástico de suelo | Evaluar si afecta el plan |
---

![](Pasted%20image%2020251228103212.png)

#### 6.2.2 El Proceso de Excavación — Paso a Paso

> [!example]- **PROCEDIMIENTO: Excavación de la Cava**
> 
> **Principio fundamental:** Excava en capas horizontales, no haciendo un hoyo profundo en un solo lugar. Esto:
> 
> -   Es más seguro (evita colapsos)
> -   Produce paredes más uniformes
> -   Permite evaluar el suelo mientras avanzas
> 
> ---
> 
> **Fase 1: Primera capa (0-50 cm)**
> 
> | 1.  Comenzar en un extremo del área marcada | 2.  Remover toda la capa superficial (primeros 30-50 cm) en toda el área | 3.  Esta capa suele ser la más fácil (tierra suelta, raíces) |
> |---|---|---|
> | 4.  Separar la tierra negra superficial (útil para jardín) de la tierra profunda | 5.  Verificar que las paredes queden verticales | **Qué observar:** |
> -   ¿El suelo es como esperabas?
> -   ¿Hay piedras grandes (obstáculos)?
> -   ¿Hay señales de agua?
> 
> ---
> 
> **Fase 2: Excavación media (50-150 cm)**
> 
> | 1.  Continuar en capas de 30-50 cm | 2.  A esta profundidad el suelo suele ser más firme (bueno para paredes) | 3.  Mantener las paredes lo más verticales posible |
> |---|---|---|
> | 4.  Crear rampa de acceso provisional para sacar tierra | 5.  Verificar horizontalidad del piso con nivel | **Técnica de trabajo:** |
> -   Una persona excava y llena carretilla/cubetas
> -   Otra persona transporta tierra afuera
> -   Rotar roles para evitar fatiga excesiva
> 
> ---
> 
> **Fase 3: Excavación profunda (150-250 cm)**
> 
> 1.  El trabajo se vuelve más lento (distancia vertical mayor)
> 2.  Puede necesitar un sistema de cubeta con cuerda si no hay rampa
> 3.  Verificar frecuentemente la horizontalidad del piso
> 4.  Si aparece agua, DETENER y evaluar:
>     -   ¿Es filtración temporal o nivel freático?
>     -   Puede necesitar subir el piso planeado
> 
> ---
> 
> **Fase 4: Refinamiento**
> 
> 1.  Una vez alcanzada la profundidad deseada
> 2.  Nivelar el piso con precisión
> 3.  Alisar las paredes (remover protuberancias)
> 4.  Marcar las posiciones donde irán las paredes de piedra/adobe
> 5.  Excavar pequeños cimientos para las paredes (10-20 cm adicionales, 30-40 cm de ancho)
> 
> ---
> 
> **Tiempo estimado de excavación:**
> 
> | Tamaño de cava | Volumen a excavar | Tiempo (2 personas) |
> |---|---|---|
> | 1.5×1.5×2m | ~4.5 m³ | 3-5 días |
> | 2×2×2m | ~8 m³ | 5-8 días |
> | 3×2×2.2m | ~13 m³ | 8-12 días |
> | 4×2.5×2.2m | ~22 m³ | 2-3 semanas |
> *Estos tiempos asumen suelo de dificultad media. Arcilla dura o rocas pueden duplicar los tiempos.*

---

### 6.3 Construcción de Paredes

#### 6.3.1 Fundamento: Por Qué Paredes Dentro de la Excavación

```mermaid
flowchart TB
    subgraph PORQUE["❓ ¿POR QUÉ NO BASTA LA TIERRA EXCAVADA?"]
        direction TB

        R1["1. EROSIÓN<br/>El suelo expuesto se desmorona gradualmente"]
        R2["2. HIGIENE<br/>Paredes de tierra no se pueden limpiar"]
        R3["3. ESTANTES<br/>Necesitas superficie sólida donde anclar"]
        R4["4. TECHO<br/>El techo necesita base sólida donde descansar"]
        R5["5. DURABILIDAD<br/>Paredes construidas duran más"]

        R1 --> CONCLUSION["✅ CONSTRUIR PAREDES<br/>DE PIEDRA O ADOBE<br/>DENTRO DE LA EXCAVACIÓN"]
        R2 --> CONCLUSION
        R3 --> CONCLUSION
        R4 --> CONCLUSION
        R5 --> CONCLUSION
    end

    style CONCLUSION fill:#1a4a1a,stroke:#50c878,stroke-width:2px
```

> [!info] **No basta con las paredes de tierra**
> 
> | Aunque excavaste en suelo estable, necesitas paredes de piedra/adobe porque: | 1.  **Previenen erosión**: El suelo expuesto se desmorona gradualmente | 2.  **Superficie limpia**: Las paredes de tierra no se pueden limpiar |
> |---|---|---|
> | 3.  **Base para estantes**: Necesitas una superficie donde anclar estantes | 4.  **Soporte del techo**: El techo descansa sobre estas paredes | 5.  **Durabilidad**: Las paredes construidas duran más que las paredes de tierra |
#### 6.3.2 Procedimiento de Construcción de Paredes de Piedra

```mermaid
flowchart LR
    subgraph SECUENCIA["🔨 SECUENCIA DE CONSTRUCCIÓN DE PAREDES"]
        direction LR

        S1["1. CIMIENTO<br/>━━━━━━━━<br/>Piedras grandes<br/>en zanja<br/>Fraguar 24h"] --> 
        S2["2. HILADAS<br/>━━━━━━━━<br/>Subir parejo<br/>Verificar plomo<br/>Una sobre dos"] --> 
        S3["3. ESQUINAS<br/>━━━━━━━━<br/>Trabar piedras<br/>alternando<br/>Rigidez"] --> 
        S4["4. HUECOS<br/>━━━━━━━━<br/>Dejar hueco puerta<br/>Hueco ventilación<br/>Marco/dintel"] --> 
        S5["5. CURADO<br/>━━━━━━━━<br/>Mantener húmedo<br/>7+ días<br/>Sin cargas"]
    end
```

> [!example]- **PROCEDIMIENTO: Muros de Piedra**
> 
> **Antes de comenzar:**
> 
> -   Tener todas las piedras clasificadas por tamaño
> -   Preparar mortero suficiente para un día de trabajo
> -   Tener agua disponible para humedecer piedras y mortero
> 
> ---
> 
> **Paso 1: Cimiento**
> 
> | 1.  En la zanja de cimiento (ya excavada), colocar las piedras MÁS GRANDES | 2.  Estas piedras deben ser estables incluso sin mortero |
> |---|---|
> | 3.  Rellenar huecos con piedras pequeñas y mortero | 4.  Nivelar la parte superior del cimiento |
> | 5.  Dejar fraguar 24 horas antes de continuar | --- |
> | **Paso 2: Construcción del muro** | **Principio de colocación de piedras:** |
> -   Cada piedra debe cubrir la junta entre las piedras de abajo
> -   "Una sobre dos, dos sobre una" — como ladrillos
> -   Las piedras planas van con la cara plana hacia adentro (superficie visible)
> -   Las piedras grandes van hacia la base, las más pequeñas arriba
> 
> **Técnica:**
> 
> | 1.  Humedecer las piedras de la hilada anterior (mejor adherencia) | 2.  Aplicar capa de mortero de 1-2 cm sobre la hilada anterior |
> |---|---|
> | 3.  Colocar piedra, presionar firmemente | 4.  Verificar que esté a plomo (vertical) con una plomada o nivel |
> | 5.  Rellenar huecos con mortero y piedras pequeñas | 6.  Limpiar exceso de mortero de la superficie visible |
> | 7.  Continuar con la siguiente piedra | **Subir en capas:** |
> -   No construir una sección muy alta mientras otra está baja
> -   Subir todo el muro de manera pareja (máximo 50-60 cm de diferencia)
> -   Dejar "trabar" con la siguiente sección
> 
> ---
> 
> **Paso 3: Trabazón con los otros muros**
> 
> En las esquinas, alternar piedras largas de un muro y del otro para que se "muerdan" entre sí. Esto da rigidez estructural.
> 
> ---
> 
> **Paso 4: Dejar fraguar**
> 
> -   Mantener el mortero húmedo por 3-7 días
> -   No aplicar cargas pesadas hasta que fragüe
> -   En clima caliente, cubrir con tela húmeda

---

### 6.4 Punto de Control: Antes de Continuar al Techo

> [!warning] **Verificación Obligatoria**
> 
> | Antes de construir el techo, verificar: | Elemento |
> |---|---|
> | Verificación | ✓ |
> | Paredes | Verticales (a plomo) |
> | ☐ | Paredes |
> | Misma altura (niveladas) | ☐ |
> | Paredes | Fraaguado completo (mínimo 7 días) |
> | ☐ | Esquinas |
> | Bien trabadas | ☐ |
> | Hueco de ventilación | Dejado en la pared trasera |
> | ☐ | Hueco de puerta |
> | Dimensiones correctas | ☐ |
---

## 🏛️ 7.0 CONSTRUCCIÓN DEL TECHO

### 7.1 Fundamentos: Por Qué el Techo Es la Parte Más Crítica

El techo de una cava subterránea enfrenta desafíos que ningún techo de superficie experimenta. Comprender estos desafíos es esencial antes de elegir un método de construcción.

#### 7.1.1 Las Fuerzas Que Actúan Sobre el Techo

Cuando entierras una estructura, el techo debe soportar:

**Peso de la tierra:** Un metro cúbico de tierra pesa entre 1,400 y 1,800 kg dependiendo de su composición y humedad. Si tu cava tiene 2m × 3m y colocas 1 metro de tierra encima, el techo soporta aproximadamente 8,400 a 10,800 kg — el peso de dos camionetas grandes.

**Peso del agua:** Después de lluvias, la tierra se satura. El agua añade 200-400 kg adicionales por metro cúbico. Peor aún, el agua ejerce presión hidrostática que empuja en todas direcciones.

**Cargas vivas:** Personas caminando sobre la cava, animales, vehículos si pasan cerca. Cada paso de una persona añade momentáneamente 70-100 kg de presión concentrada.

**Cambios térmicos:** La tierra se expande y contrae con los ciclos de temperatura. Aunque mínimos bajo tierra, estos movimientos a lo largo de años pueden fatigar materiales rígidos.

```mermaid
flowchart TB
    subgraph FUERZAS["⬇️ FUERZAS SOBRE EL TECHO DE UNA CAVA"]
        F1["🪨 PESO DE TIERRA<br/>1,400-1,800 kg/m³<br/>La carga principal y constante"]
        F2["💧 PESO DE AGUA<br/>+200-400 kg/m³ cuando saturada<br/>Variable según lluvia"]
        F3["🚶 CARGAS VIVAS<br/>Personas, animales, equipos<br/>Intermitentes pero concentradas"]
        F4["🌡️ EXPANSIÓN TÉRMICA<br/>Movimientos mínimos pero acumulativos<br/>Fatigan materiales rígidos"]
    end

    F1 --> TECHO["🏗️ TECHO"]
    F2 --> TECHO
    F3 --> TECHO
    F4 --> TECHO

    TECHO --> PAREDES["Las fuerzas se transmiten a las PAREDES"]
    PAREDES --> CIMIENTO["Y de ahí al CIMIENTO y SUELO"]

    style TECHO fill:#4a3728,stroke:#8b7355,stroke-width:3px
```

#### 7.1.2 Dos Filosofías de Techo: Resistir vs. Redirigir

Existen fundamentalmente dos maneras de enfrentar estas fuerzas:

**Filosofía 1: Resistir directamente (Techo plano con vigas)**

El techo plano intenta resistir la fuerza directamente. Las vigas de madera o las losas de concreto actúan como "puentes" que soportan el peso mediante su resistencia a la flexión (doblarse). Imagina una tabla colocada entre dos soportes: si pones peso en el centro, la tabla se curva hacia abajo. Si el peso es excesivo, se rompe por el centro.

Esta filosofía tiene una debilidad inherente: los materiales en flexión experimentan tensión en su parte inferior (se "estira") y compresión en su parte superior (se "aplasta"). La mayoría de los materiales naturales — especialmente piedra, ladrillo y adobe — son muy fuertes en compresión pero muy débiles en tensión. Por eso, los techos planos de estos materiales fallan: se agrietan por abajo donde la tensión es máxima.

La madera resiste mejor la tensión, por eso funciona para techos planos. Pero la madera se pudre, especialmente en ambientes húmedos como una cava. Un techo de vigas de madera en una cava durará 15-40 años antes de requerir reemplazo — una fracción de lo que puede durar la cava misma.

**Filosofía 2: Redirigir las fuerzas (Techo abovedado)**

La bóveda no intenta resistir la fuerza; la redirige. La forma curva convierte la presión vertical en presión diagonal que fluye hacia las paredes. Las paredes reciben esta presión como compresión pura — exactamente lo que piedra, ladrillo y adobe resisten mejor.

Es como si las fuerzas "resbalaran" por la curva del arco hasta las paredes, en lugar de concentrarse en el centro. No hay tensión significativa en ningún punto de una bóveda bien construida.

Por eso las bóvedas romanas, construidas hace 2,000 años, siguen en pie. No es que los romanos tuvieran materiales mágicos — usaban piedra y mortero de cal, igual que nosotros. La magia está en la geometría.

```mermaid
flowchart LR
    subgraph PLANO["❌ TECHO PLANO"]
        direction TB
        P1["Fuerza hacia abajo ⬇️"]
        P2["Viga resiste en FLEXIÓN"]
        P3["Tensión en parte inferior"]
        P4["⚠️ Grietas, eventual falla"]
    end

    subgraph BOVEDA["✅ TECHO ABOVEDADO"]
        direction TB
        B1["Fuerza hacia abajo ⬇️"]
        B2["Arco REDIRIGE a diagonal ↘️↙️"]
        B3["Paredes reciben COMPRESIÓN"]
        B4["✅ Estable por siglos"]
    end

    style PLANO fill:#4a1a1a,stroke:#ff6b6b
    style BOVEDA fill:#1a4a1a,stroke:#50c878
```

---

### 7.2 Opción A: Construcción de Bóveda de Piedra o Ladrillo

La bóveda es el método tradicional y más duradero. Requiere más habilidad y tiempo, pero el resultado es una estructura que superará a tu bisnieto.

#### 7.2.1 El Concepto de la Cimbra

El mayor desafío de construir una bóveda es que necesitas que las piedras o ladrillos se sostengan en el aire formando un arco antes de que el mortero fragüe. ¿Cómo logras esto? Con una estructura temporal llamada **cimbra**.

La cimbra es un molde de madera con la forma exacta de la parte interior de tu bóveda. Construyes la bóveda sobre la cimbra; las piedras descansan sobre ella mientras el mortero cura. Una vez que el mortero ha fraguado completamente (2-4 semanas), la bóveda es autoportante y puedes remover la cimbra.

**Anatomía de una cimbra simple:**

La cimbra más simple consiste en:

1.  **Cerchas semicirculares:** Son las "costillas" que definen la forma del arco. Cada cercha es un semicírculo de madera del ancho interior de tu cava. Necesitas una cercha cada 50-80 cm de profundidad de la cava.
    
2.  **Largueros:** Son tablas que conectan las cerchas entre sí, corriendo a lo largo de la cava. Proporcionan rigidez y crean una superficie continua.
    
3.  **Tablazón o superficie:** Tablas delgadas, tablillas o incluso ramas rectas colocadas sobre los largueros. Esta es la superficie sobre la que realmente descansarán las piedras.
    
4.  **Soportes verticales:** Postes que sostienen las cerchas a la altura correcta. Se apoyan en el piso de la cava.
    

#### 7.2.2 Procedimiento: Construcción de la Cimbra

> [!example]- **MÉTODO PASO A PASO: Fabricar una Cimbra**
> 
> **Materiales necesarios:**
> 
> Material
> 
> | Cantidad (cava 2m × 3m) | Notas |
> |---|---|
> | Tablas de 2-3 cm espesor | 10-15 m² |
> | Para cerchas y tablazón | Postes/vigas 8-10 cm diámetro |
> | 8-12 unidades | Para largueros y soportes |
> | Clavos o amarres | Suficientes |
> | Para unir | Herramientas |
> | Sierra, martillo, nivel | — |
> | --- | **PASO 1: Trazar el semicírculo de la cercha** |
> Necesitas dibujar un semicírculo perfecto del tamaño correcto. El diámetro del semicírculo es igual al ancho interior de tu cava.
> 
> *Método del compás gigante:*
> 
> 1.  Consigue una cuerda de longitud igual al radio deseado (ancho de cava ÷ 2)
> 2.  Clava un clavo en el centro del borde de una tabla grande
> 3.  Ata la cuerda al clavo
> 4.  Ata un lápiz o marcador al otro extremo de la cuerda
> 5.  Mantén la cuerda tensa y traza el arco
> 
> Si tu cava tiene 2 metros de ancho, el radio es 1 metro. La cuerda debe medir exactamente 1 metro.
> 
> ---
> 
> **PASO 2: Construir las cerchas**
> 
> Cada cercha está compuesta por varias tablas porque raramente tendrás una tabla lo suficientemente grande para un semicírculo completo.
> 
> *Método de construcción:*
> 
> 6.  Traza el semicírculo en el suelo o sobre tablas grandes
> 7.  Corta las tablas siguiendo la curva — necesitarás varias piezas por cercha
> 8.  Une las piezas con tablas más pequeñas clavadas transversalmente (como una "escalera" curva)
> 9.  La cercha terminada debe ser rígida y mantener su forma
> 
> Necesitas una cercha cada 50-80 cm. Para una cava de 3 metros de profundidad, eso significa 4-6 cerchas.
> 
> ---
> 
> **PASO 3: Instalar soportes verticales**
> 
> Antes de colocar las cerchas, necesitas soportes donde descansarán.
> 
> 10.  Coloca postes verticales a lo largo de ambas paredes, justo donde terminan las paredes verticales y comenzará el arco
> 11.  Los postes deben estar firmemente apoyados en el piso (puedes clavarlos ligeramente al suelo o apoyarlos en piedras planas)
> 12.  Verifica que todos los postes tengan exactamente la misma altura
> 13.  Coloca postes adicionales en el centro si el arco es muy ancho (más de 2 metros)
> 
> ---
> 
> **PASO 4: Montar las cerchas**
> 
> 14.  Levanta la primera cercha sobre los soportes verticales
> 15.  Verifica que esté perfectamente vertical (no inclinada hacia adelante o atrás)
> 16.  Asegúrala temporalmente a los soportes
> 17.  Coloca la siguiente cercha a 50-80 cm de distancia
> 18.  Conecta las cerchas entre sí con los largueros (tablas horizontales que van de cercha a cercha)
> 19.  Repite hasta instalar todas las cerchas
> 
> ---
> 
> **PASO 5: Completar la superficie**
> 
> 20.  Sobre los largueros, clava tablas, tablillas o ramas rectas
> 21.  La superficie no necesita ser perfectamente continua — pequeños huecos están bien
> 22.  Pero no debe tener protuberancias que creen bultos en tu bóveda
> 23.  Verifica que toda la superficie esté estable — párate sobre ella con cuidado para probar
> 
> La cimbra está lista. Ahora puedes construir la bóveda sobre ella.

```mermaid
flowchart TB
    subgraph CIMBRA["🪵 COMPONENTES DE LA CIMBRA"]
        direction TB
        C1["CERCHAS SEMICIRCULARES<br/>━━━━━━━━━━━━━━━━━━━━<br/>Define la forma del arco<br/>Una cada 50-80 cm<br/>Construidas de tablas unidas"]

        C2["LARGUEROS<br/>━━━━━━━━━━━━━━━━━━━━<br/>Conectan cerchas entre sí<br/>Proporcionan rigidez<br/>Van a lo largo de la cava"]

        C3["TABLAZÓN SUPERIOR<br/>━━━━━━━━━━━━━━━━━━━━<br/>Superficie donde descansa piedra<br/>Tablas, tablillas o ramas<br/>No necesita ser perfecta"]

        C4["SOPORTES VERTICALES<br/>━━━━━━━━━━━━━━━━━━━━<br/>Sostienen todo el conjunto<br/>Apoyados firmemente en piso<br/>Misma altura crítica"]
    end

    C4 --> C1 --> C2 --> C3
```

![](Pasted%20image%2020251228103903.png)

---

#### 7.2.3 Procedimiento: Construcción de la Bóveda Sobre la Cimbra

Una vez la cimbra está instalada, construyes la bóveda piedra por piedra (o ladrillo por ladrillo) sobre ella.

> [!example]- **MÉTODO PASO A PASO: Construir la Bóveda**
> 
> **Principio fundamental:** Una bóveda se construye desde ambos lados hacia el centro, de abajo hacia arriba. Las piedras a cada lado se apoyan mutuamente a través de la cimbra hasta que se encuentran en la clave (piedra central superior).
> 
> ---
> 
> **PREPARACIÓN:**
> 
> | 1.  Prepara mortero abundante (misma receta que para paredes: 1 cal + 3 arena) | 2.  Clasifica tus piedras/ladrillos — necesitas piezas relativamente uniformes | 3.  Para piedra natural: selecciona piezas con al menos una cara plana |
> |---|---|---|
> | 4.  Ten agua disponible para humedecer piedras | --- | **CONCEPTO DE COLOCACIÓN:** |
> Imagina que la bóveda es un arco visto desde el frente. Cada "hilada" del arco es una fila de piedras que va de pared a pared, curvándose sobre la cimbra. Pero no construyes una hilada completa a la vez — construyes ambos lados simultáneamente para que se equilibren.
> 
> ---
> 
> **PASO 1: Primera hilada (base del arco)**
> 
> 1.  Comienza donde las paredes verticales terminan y el arco comienza
> 2.  Aplica mortero generoso sobre la parte superior de la pared
> 3.  Coloca la primera piedra inclinada — su cara interior debe seguir la curva de la cimbra
> 4.  La piedra descansa parcialmente sobre la pared, parcialmente sobre la cimbra
> 5.  Inmediatamente coloca una piedra equivalente en el lado opuesto
> 6.  Continúa a lo largo de toda la cava, alternando lados
> 
> *¿Por qué alternar lados?* Para que la cimbra reciba peso equilibrado. Si cargas mucho un solo lado, la cimbra puede deformarse.
> 
> ---
> 
> **PASO 2: Hiladas sucesivas**
> 
> 1.  Una vez completada la primera hilada en ambos lados, comienza la segunda
> 2.  Cada piedra debe cubrir la junta entre las piedras de abajo (igual que en paredes)
> 3.  Las piedras deben estar orientadas radialmente: su eje largo apunta hacia el centro imaginario del semicírculo
> 4.  Aplica mortero generoso entre piedras
> 5.  Presiona cada piedra firmemente contra la anterior
> 6.  Continúa subiendo, alternando siempre los lados
> 
> ---
> 
> **PASO 3: La clave (piedra final)**
> 
> La clave es la piedra central superior que "cierra" el arco. Es la última piedra en colocarse y la más crítica.
> 
> 1.  Cuando ambos lados se acercan al centro superior, quedará un hueco final
> 2.  Selecciona una piedra (o ladrillo) que encaje ajustadamente en ese hueco
> 3.  Es mejor que sea ligeramente más grande que más pequeña
> 4.  Aplica mortero abundante a los lados del hueco
> 5.  Inserta la clave con golpes firmes de mazo de madera (no metal — puede fracturar)
> 6.  La clave debe quedar apretada — si entra floja, la bóveda es débil
> 
> Una vez colocada la clave, el arco está estructuralmente completo. Pero NO retires la cimbra todavía.
> 
> ---
> 
> **PASO 4: Relleno del trasdós (parte superior)**
> 
> El "trasdós" es la parte exterior/superior de la bóveda. Los huecos entre piedras deben rellenarse:
> 
> | 1.  Aplica mortero abundante sobre toda la superficie exterior de la bóveda | 2.  Rellena los huecos entre piedras con mortero y piedras pequeñas | 3.  Crea una superficie relativamente uniforme (no tiene que ser perfecta) |
> |---|---|---|
> | 4.  Esta capa adicional añade peso que ayuda a estabilizar la bóveda | --- | **PASO 5: Curado** |
> | El mortero de cal requiere tiempo para fraguar completamente: | 1.  Mantén la bóveda húmeda durante los primeros 7 días | 2.  Rocía agua 2-3 veces al día o cubre con tela húmeda |
> | 3.  La cimbra debe permanecer en su lugar mínimo 14 días | 4.  Idealmente, espera 21-28 días antes de retirar la cimbra | 5.  Mientras más tiempo fragüe antes de cargar, más fuerte será |
> | --- | **PASO 6: Retirar la cimbra (descimbrado)** | 6.  Comienza aflojando los soportes verticales centrales |
> | 7.  Baja la cimbra gradualmente — no la dejes caer de golpe | 8.  Observa la bóveda cuidadosamente mientras bajas la cimbra | 9.  Si aparecen grietas o la bóveda "se mueve", DETENTE |
> | 10.  Una bóveda bien construida no mostrará ningún movimiento al descimbrar | 11.  Retira la cimbra completamente | La cimbra es reutilizable. Guárdala para futuros proyectos o para reparaciones. |
---

### 7.3 Opción B: Techo de Vigas de Madera

Si no tienes la habilidad o el tiempo para construir una bóveda, el techo de vigas es una alternativa válida. Es menos duradero (décadas en lugar de siglos) pero más simple.

#### 7.3.1 Fundamentos del Dimensionamiento de Vigas

El tamaño de las vigas debe ser proporcional a la distancia que cubren (la "luz") y al peso que soportarán. Este es un punto donde mucha gente subestima y construye techos que eventualmente colapsan.

**La regla conservadora para cavas:**

Para un techo de cava con 1 metro de tierra encima:

Luz (ancho a cubrir)

Diámetro mínimo de viga

Espaciado máximo

1.5 metros

15 cm

40 cm

2.0 metros

18-20 cm

40 cm

2.5 metros

22-25 cm

35 cm

3.0 metros

28-30 cm

30 cm

**¿Por qué tan gruesas?** Porque:

1.  La madera en flexión pierde resistencia con el tiempo (fatiga)
2.  La madera húmeda es más débil que la seca
3.  Una cava tiene humedad permanente
4.  El costo de sobredimensionar es mínimo comparado con el costo de un colapso

Si no puedes conseguir vigas suficientemente gruesas, **reduce el ancho de tu cava** o **usa columna central** para dividir la luz.

#### 7.3.2 Procedimiento: Instalación de Techo de Vigas

> [!example]- **MÉTODO PASO A PASO: Techo de Vigas**
> 
> **Materiales para cava de 2m × 3m:**
> 
> | Material | Cantidad |
> |---|---|
> | Especificación | Vigas principales |
> | 8-10 | 18-20 cm diámetro, 2.5m largo |
> | Tablas de cubierta | 6-8 m² |
> | 2-3 cm espesor | Capa impermeabilizante |
> | 8-10 m² | Plástico grueso o arcilla |
> | --- | **PASO 1: Preparar el asiento de las vigas** |
> Las vigas deben descansar sobre las paredes, pero no directamente sobre piedra — necesitan un "asiento" distribuido:
> 
> 1.  Sobre la última hilada de piedra/adobe, coloca una "solera" — una tabla gruesa o viga más pequeña que corre a lo largo de toda la pared
> 2.  La solera distribuye el peso de las vigas uniformemente
> 3.  Nivela la solera perfectamente — usa cuñas de madera si es necesario
> 4.  Las soleras de ambas paredes deben estar exactamente a la misma altura
> 
> ---
> 
> **PASO 2: Colocar las vigas principales**
> 
> 1.  Cada viga debe extenderse al menos 15-20 cm más allá de cada pared (apoyo suficiente)
> 2.  Coloca la primera viga en un extremo
> | 3.  Mide y marca el espaciado para las demás (35-40 cm entre centros) | 4.  Coloca cada viga verificando que descanse firmemente en ambos lados |
> |---|---|
> | 5.  Las vigas deben estar aproximadamente paralelas entre sí | 6.  Fija las vigas a las soleras con clavos grandes o amarres |
> | --- | **PASO 3: Entablado** |
> | 1.  Sobre las vigas, coloca tablas perpendiculares | 2.  Las tablas deben estar juntas (sin huecos grandes) |
> | 3.  Clava cada tabla a cada viga que cruza | 4.  Las uniones entre tablas deben caer sobre vigas (no en el aire) |
> | --- | **PASO 4: Capa impermeabilizante** |
> | Antes de colocar tierra, debes proteger la madera del agua: | *Opción 1 — Plástico grueso:* |
> | 1.  Extiende plástico grueso (mínimo 200 micras) sobre todo el entablado | 2.  El plástico debe subir por los bordes (como una "bandeja") |
> | 3.  Sella las uniones con cinta o doblando una sobre otra | *Opción 2 — Arcilla apisonada:* |
> | 4.  Prepara arcilla húmeda (como para adobes, sin paja) | 5.  Aplica capa de 5-8 cm sobre el entablado |
> | 6.  Apisona firmemente con pisón de madera | 7.  Deja secar parcialmente antes de agregar tierra |
> | --- | **PASO 5: Capa de tierra** |
> | 8.  Una vez impermeabilizado, agrega tierra gradualmente | 9.  Comienza con capa de 20-30 cm, apisona ligeramente |
> | 10.  Agrega más en capas de 20-30 cm | 11.  Meta final: 50-100 cm de tierra sobre el techo |
> 12.  Corona ligeramente más alta en el centro para que el agua escurra hacia los lados

---

### 7.4 Comparación Final: Bóveda vs. Vigas

Aspecto

Bóveda de Piedra

Vigas de Madera

**Durabilidad**

100-500+ años

15-40 años

**Materiales**

Piedra, mortero

Madera gruesa

**Habilidad requerida**

Alta

Media

**Tiempo de construcción**

3-6 semanas

1-2 semanas

**Mantenimiento**

Casi ninguno

Inspección anual, reemplazo eventual

**Resistencia a humedad**

Excelente

Problemática (pudrición)

**Costo en materiales**

Bajo (piedra local)

Variable (depende de madera)

**Reutilización de cimbra**

Sí (para otras construcciones)

N/A

---

## 💨 8.0 SISTEMA DE VENTILACIÓN

### 8.1 Fundamentos: Por Qué la Ventilación Es Necesaria Pero Debe Ser Mínima

La ventilación es uno de los aspectos más sutiles del diseño de una cava. Demasiada es tan mala como muy poca.

#### 8.1.1 ¿Por Qué Necesitas Ventilación?

Sin ninguna ventilación, una cava cerrada desarrolla problemas:

**Acumulación de gases:** Los quesos en maduración liberan amoníaco, dióxido de carbono y otros compuestos volátiles. Sin renovación de aire, estos se acumulan a niveles que:

-   Producen olores desagradables persistentes
-   Pueden afectar negativamente la maduración
-   En casos extremos, pueden ser perjudiciales para quien entre

**Estancamiento de humedad:** Sin movimiento de aire, la humedad puede condensarse en las superficies más frías, formando gotas de agua. Esta agua líquida:

-   Gotea sobre los quesos (daño directo)
-   Favorece moho excesivo en paredes y techo
-   Puede indicar zonas de la cava mal aisladas

**Moho de aire estancado:** Ciertos mohos prosperan específicamente en aire estancado. Un mínimo de circulación los controla naturalmente.

#### 8.1.2 ¿Por Qué la Ventilación Debe Ser Mínima?

Demasiada ventilación destruye las condiciones ideales:

**Pérdida de estabilidad térmica:** Cada vez que entra aire exterior, trae consigo la temperatura de la superficie. Ventilación excesiva convierte tu cava en poco más que un sótano regular, con fluctuaciones de temperatura significativas.

**Secado excesivo:** El aire exterior (especialmente de climas secos o de altura) tiene menos humedad que la cava. Cada intercambio de aire seca un poco el ambiente. Los quesos se resecan, forman cortezas duras prematuras, se agrietan.

**Corrientes de aire:** Corrientes directas sobre los quesos aceleran el secado de manera no uniforme, produciendo maduración desigual.

```mermaid
flowchart TB
    subgraph EQUILIBRIO["⚖️ EL EQUILIBRIO DE VENTILACIÓN"]
        direction TB

        subgraph POCA["❌ MUY POCA"]
            P1["Gases acumulados"]
            P2["Condensación"]
            P3["Moho excesivo"]
            P4["Olores fuertes"]
        end

        subgraph CORRECTA["✅ VENTILACIÓN CORRECTA"]
            C1["Aire fresco suficiente"]
            C2["Sin corrientes directas"]
            C3["Humedad estable"]
            C4["Temperatura estable"]
        end

        subgraph MUCHA["❌ DEMASIADA"]
            M1["Temperatura variable"]
            M2["Secado excesivo"]
            M3["Corrientes de aire"]
            M4["Pérdida de humedad"]
        end
    end

    style CORRECTA fill:#1a4a1a,stroke:#50c878,stroke-width:2px
    style POCA fill:#4a1a1a,stroke:#ff6b6b
    style MUCHA fill:#4a1a1a,stroke:#ff6b6b
```

### 8.2 El Principio de Ventilación por Convección Natural

El sistema de ventilación más efectivo para una cava no usa electricidad ni ventiladores — usa física básica.

#### 8.2.1 Cómo Funciona

El aire caliente sube. El aire frío baja. Este principio simple crea un movimiento de aire natural si diseñas correctamente:

1.  **Dentro de la cava**, el aire se calienta ligeramente (por calor corporal de quien entra, calor metabólico de los quesos, o simplemente por ser ligeramente más cálido que el aire exterior en días fríos)
    
2.  **El aire más cálido sube** hacia el punto más alto de la cava
    
3.  **Si hay una salida arriba**, el aire caliente escapa
    
4.  **Esto crea un vacío parcial** que succiona aire nuevo desde otra abertura
    
5.  **La entrada debe estar más baja** que la salida para que el flujo sea natural
    

Este ciclo ocurre continuamente, pero lentamente — exactamente lo que quieres.

#### 8.2.2 Diseño del Sistema de Dos Tubos

El diseño clásico usa dos tubos:

**Tubo de entrada (aire fresco):**

-   Ubicación: Cerca de la puerta, parte BAJA de la pared (30-50 cm del piso)
-   Diámetro: 8-10 cm es suficiente para la mayoría de cavas pequeñas
-   Exterior: Protegido de lluvia (codo hacia abajo o capucha)
-   Interior: Puede tener compuerta ajustable

**Tubo de salida (aire viciado):**

-   Ubicación: Pared opuesta a la entrada, parte ALTA (lo más cerca del techo posible)
-   Diámetro: Igual o ligeramente mayor que la entrada (10-12 cm)
-   Exterior: Debe sobresalir por encima del nivel de tierra, protegido de lluvia
-   Interior: Puede tener compuerta ajustable

#### 8.2.3 Procedimiento: Instalación del Sistema de Ventilación

> [!example]- **MÉTODO PASO A PASO: Sistema de Ventilación**
> 
> **Materiales:**
> 
> | Material | Cantidad | Alternativas |
> |---|---|---|
> | Tubería 10 cm diámetro | 3-4 metros | PVC, cerámica, bambú grueso, madera hueca |
> | Codos 90° | 2-4 | Para direccionar hacia abajo en exterior |
> | Malla metálica fina | 2 piezas | Prevenir entrada de insectos/roedores |
> | Compuertas o tapones | 2 | Madera tallada, corcho, trapo enrollado |
> | --- | **PASO 1: Planificar ubicaciones** | Antes de construir las paredes o dejar huecos: |
> 1.  Marca la ubicación de la entrada de aire en la pared frontal, a 30-40 cm del piso
> 2.  Marca la ubicación de la salida de aire en la pared trasera, lo más alto posible (dentro de los 30 cm superiores del muro)
> 3.  Idealmente, entrada y salida no deben estar directamente alineadas — el aire debe recorrer la cava
> 
> ---
> 
> **PASO 2: Dejar los huecos durante construcción de paredes**
> 
> Mientras construyes las paredes:
> 
> 4.  Al llegar a la altura marcada para entrada/salida, coloca un tubo provisional o forma de madera
> 5.  Construye las piedras/adobes alrededor
> | 6.  Una vez fraguado el mortero, retira la forma | 7.  El hueco debe ser ligeramente mayor que el tubo final (para ajustes) | --- |
> |---|---|---|
> | **PASO 3: Instalar la tubería** | *Para el tubo de entrada:* | 8.  El tubo atraviesa la pared y sale al exterior |
> 9.  En el exterior, coloca un codo que apunte hacia abajo (evita entrada de lluvia)
> 10.  En la abertura del codo, fija malla metálica fina (evita insectos y roedores)
> | 11.  En el interior, el tubo puede terminar recto o con otro codo hacia arriba | 12.  Sella los huecos alrededor del tubo con mortero |
> |---|---|
> | *Para el tubo de salida:* | 13.  El tubo sale por la parte alta de la pared trasera |
> | 14.  Debe atravesar la capa de tierra encima de la cava | 15.  En el exterior, debe sobresalir 30-50 cm sobre el nivel de tierra |
> | 16.  Coloca capucha o codo invertido para evitar entrada de lluvia | 17.  Fija malla en la abertura |
> | --- | **PASO 4: Fabricar compuertas ajustables** |
> | Necesitas poder ajustar la ventilación según las condiciones: | *Compuerta simple de madera:* |
> | 18.  Corta un disco de madera del diámetro interior del tubo | 19.  Fija una varilla o mango para poder insertarlo/retirarlo |
> | 20.  Puedes insertar parcialmente para reducir flujo sin bloquearlo totalmente | *Alternativa de trapo:* |
> | 21.  Un trapo grueso enrollado puede insertarse en el tubo para reducir flujo | 22.  Más trapos = menos flujo; menos trapos = más flujo |
> | --- | **PASO 5: Ajuste inicial** |
> | Una vez la cava esté operativa: | 23.  Comienza con ventilación mínima (compuertas casi cerradas) |
> | 24.  Entra a la cava después de 24 horas | 25.  Observa: ¿Hay olores fuertes acumulados? ¿Hay condensación excesiva? |
> | 26.  Si hay problemas, abre ligeramente las compuertas | 27.  Continúa ajustando hasta encontrar el equilibrio |
---

![](Pasted%20image%2020251228104125.png)

---

## 💧 9.0 IMPERMEABILIZACIÓN Y RELLENO

### 9.1 Fundamentos: La Diferencia Entre Humedad y Agua

Este concepto es crítico y frecuentemente malentendido:

**Humedad del aire (vapor de agua):** Es lo que QUIERES en tu cava. El aire naturalmente húmedo mantiene los quesos hidratados, previene el secado excesivo, favorece el desarrollo correcto de cortezas y mohos beneficiosos. Una cava bien construida mantiene 80-90% de humedad relativa.

**Agua líquida:** Es lo que NO quieres. El agua líquida gotea, encharca, pudre la madera, destruye el adobe, favorece mohos destructivos, arruina los quesos. El agua líquida entra por:

-   Filtración a través de paredes mal impermeabilizadas
-   Condensación en superficies frías
-   Nivel freático alto
-   Escorrentía superficial que entra por la puerta o grietas

Tu objetivo de impermeabilización es: **bloquear el agua líquida mientras permites que el vapor de agua pase.** Esto se llama construcción "transpirable" o que "respira."

### 9.2 Capas de Protección: De Adentro Hacia Afuera

Piensa en tu cava como una cebolla con varias capas protectoras:

```mermaid
flowchart LR
    subgraph CAPAS["🧅 CAPAS DE PROTECCIÓN (de adentro hacia afuera)"]
        direction LR

        I["INTERIOR<br/>━━━━━━━<br/>Aire de la cava<br/>85% humedad<br/>12-14°C"] --> 
        P["PARED<br/>━━━━━━━<br/>Piedra o adobe<br/>Permite vapor<br/>Bloquea líquido"] --> 
        IMP["IMPERMEAB.<br/>━━━━━━━<br/>Arcilla o<br/>cal hidráulica<br/>Capa continua"] --> 
        D["DRENAJE<br/>━━━━━━━<br/>Grava o piedra<br/>Agua escurre<br/>No presiona"] --> 
        T["TIERRA<br/>━━━━━━━<br/>Relleno<br/>compactado<br/>Por capas"]
    end
```

**Capa 1 — Pared estructural:** Ya la construiste. Piedra o adobe proporcionan masa térmica y cierta transpirabilidad.

**Capa 2 — Repello interior (opcional pero recomendado):** Una capa delgada de mortero de cal en el interior de las paredes facilita la limpieza y proporciona una superficie más uniforme. El mortero de cal es naturalmente antifúngico y transpirable.

**Capa 3 — Impermeabilización exterior:** Esta es la barrera crítica. Va en la parte exterior de las paredes y sobre el techo, antes de rellenar con tierra.

**Capa 4 — Capa de drenaje:** Una capa de grava o piedra pequeña entre la impermeabilización y la tierra. Si alguna agua penetra, escurre hacia abajo en lugar de presionar contra las paredes.

**Capa 5 — Relleno de tierra:** La tierra que devuelves sobre la cava, compactada en capas.

### 9.3 Procedimiento: Impermeabilización con Arcilla

La arcilla es el material de impermeabilización más universalmente disponible. Cuando está bien compactada, es prácticamente impermeable al agua líquida pero permite cierta transpiración de vapor.

> [!example]- **MÉTODO PASO A PASO: Impermeabilización con Arcilla**
> 
> **Materiales:**
> 
> | Material | Cantidad (cava 2×3m) |
> |---|---|
> | Notas | Arcilla pura |
> | 2-3 m³ | Sin arena, sin piedras, sin materia orgánica |
> | Agua | Según necesidad |
> | Para humedecer a consistencia correcta | Pisón de madera |
> | 1 | Tronco con mango, base plana de 15-20 cm |
> | --- | **CONCEPTO CLAVE: La arcilla solo impermeabiliza si está COMPACTADA** |
> Arcilla suelta es porosa. Arcilla compactada forma capas microscópicas paralelas que el agua no puede penetrar. Cada golpe de pisón debe ser firme y la superficie debe quedar brillante/sellada.
> 
> ---
> 
> **PASO 1: Preparar la arcilla**
> 
> 1.  La arcilla debe estar húmeda pero no mojada — como plastilina firme
> | 2.  Demasiado seca: no compacta bien, queda porosa | 3.  Demasiado húmeda: no compacta, se adhiere al pisón |
> |---|---|
> | 4.  Prueba: aprieta un puñado — debe mantener la forma sin escurrir agua | 5.  Si es muy seca, agrega agua gradualmente y mezcla |
> | 6.  Si es muy húmeda, extiéndela para que seque parcialmente | --- |
> | **PASO 2: Aplicación en paredes exteriores** | 1.  La arcilla se aplica DESPUÉS de que el mortero de las paredes haya fraguado |
> | 2.  Comienza desde abajo hacia arriba | 3.  Aplica arcilla en capas de 5-8 cm |
> | 4.  Cada capa debe ser compactada ANTES de aplicar la siguiente | 5.  Usa el pisón en ángulo contra la pared |
> | 6.  La superficie terminada debe verse "sellada" — brillante y lisa | 7.  Espesor total: 10-15 cm |
> | --- | **PASO 3: Aplicación sobre el techo** |
> 8.  Sobre la bóveda o el entablado impermeabilizado, aplica arcilla en capas de 5 cm
> 9.  Compacta cada capa antes de agregar la siguiente
> | 10.  El techo debe tener ligera pendiente hacia los lados (corona más alta) | 11.  Esto asegura que cualquier agua que llegue escurra hacia los lados |
> |---|---|
> | 12.  Espesor total sobre techo: 10-15 cm | --- |
> | **PASO 4: Curado de la arcilla** | 13.  Deja la arcilla secar lentamente (varios días) |
> | 14.  Si se seca muy rápido, aparecerán grietas — cúbrela con trapos húmedos | 15.  Las grietas pequeñas superficiales son normales |
> | 16.  Grietas profundas indican secado muy rápido — humedece y compacta de nuevo | 17.  Una vez seca, la capa de arcilla está lista para el relleno |
---

### 9.4 Procedimiento: Relleno y Compactación

Una vez impermeabilizada la estructura, devuelves la tierra excavada. Pero no simplemente la tiras encima — la compactas en capas.

> [!example]- **MÉTODO PASO A PASO: Relleno**
> 
> **PRINCIPIO:** La tierra suelta se asienta con el tiempo. Si llenas sin compactar, en 6 meses tendrás una depresión sobre la cava donde el agua se acumulará. Compactando en capas, evitas este problema.
> 
> ---
> 
> **PASO 1: Capa de drenaje (opcional pero recomendada)**
> 
> 1.  Antes de agregar tierra, coloca una capa de 10-20 cm de grava o piedra pequeña
> | 2.  Esto va directamente sobre la impermeabilización de arcilla | 3.  La grava permite que el agua que llegue hasta ahí drene hacia los lados |
> |---|---|
> | 4.  Es especialmente importante en zonas lluviosas | --- |
> | **PASO 2: Relleno en capas** | 1.  Agrega tierra en capas de 20-30 cm |
> | 2.  Distribuye uniformemente sobre toda el área | 3.  Compacta cada capa antes de agregar la siguiente: |
>     -   Camina sobre toda el área sistemáticamente
>     -   O usa pisón de madera
>     -   La superficie debe sentirse firme, no esponjosa
> 4.  Repite hasta alcanzar el nivel deseado
> 
> ---
> 
> **PASO 3: Forma final de la superficie**
> 
> 1.  La superficie sobre la cava debe ser ligeramente elevada (10-15 cm más alta que el terreno circundante)
> | 2.  Debe tener pendiente hacia los lados (corona más alta en el centro) | 3.  Esto asegura que el agua de lluvia escurra LEJOS de la cava | 4.  Nunca debe haber un "hueco" donde el agua se acumule |
> |---|---|---|
> | --- | **PASO 4: Cobertura vegetal** | 1.  Plantar pasto sobre la cava tiene múltiples beneficios: |
>     -   Las raíces estabilizan la tierra
>     -   Absorben parte del agua de lluvia
>     -   Reducen erosión
>     -   Indicador visual (si el pasto muere, algo cambió)
> 2.  Evita plantar árboles directamente sobre la cava — las raíces pueden dañar la estructura
> 3.  Evita construir cualquier estructura pesada sobre la cava

---

## 🚪 10.0 PUERTA Y ACCESO

### 10.1 Fundamentos: La Puerta Como Punto Débil y Crítico

La puerta es donde el ambiente controlado de la cava se encuentra con el exterior. Es el punto más vulnerable porque:

-   Es el único lugar con intercambio regular de aire
-   Debe ser abierta frecuentemente (para voltear quesos, inspeccionar, etc.)
-   Es la entrada potencial de plagas
-   Es donde se pierde más humedad y estabilidad térmica

Por eso, el diseño de la puerta merece atención especial.

### 10.2 Diseño de Puerta Aislante

**Requisitos de una buena puerta de cava:**

1.  **Cierre hermético:** Debe sellar bien cuando está cerrada
2.  **Aislamiento:** Debe minimizar la transferencia de calor
3.  **Resistencia a humedad:** Estará en ambiente muy húmedo constantemente
4.  **Durabilidad:** Será abierta y cerrada miles de veces
5.  **Peso moderado:** Lo suficiente para aislar pero manejable

### 10.3 Procedimiento: Construcción de Puerta de Madera Aislada

> [!example]- **MÉTODO PASO A PASO: Puerta de Cava**
> 
> **Materiales:**
> 
> | Material | Cantidad | Notas |
> |---|---|---|
> | Tablas de madera | 2-3 m² | Preferir madera densa (roble, aliso, eucalipto) |
> | Listones/travesaños | 4-6 | Para estructura interna |
> | Material aislante | 0.5-1 m² | Paja, lana, fibra vegetal, o aire atrapado |
> | Bisagras resistentes | 2-3 | Metal grueso, o bisagras de madera |
> | Cerradura/tranca | 1 | Madera o metal |
> | Burlete/empaque | 4 m | Tela, fieltro, cuero, o caucho |
> | --- | **DISEÑO: Puerta de doble capa con aislante** | La puerta más efectiva es "sandwich": |
> -   Capa exterior de tablas
> -   Espacio interior relleno con material aislante
> -   Capa interior de tablas
> 
> El espesor total debe ser 5-8 cm para buen aislamiento.
> 
> ---
> 
> **PASO 1: Construir el marco de la puerta**
> 
> 1.  Mide el hueco de entrada (ancho × alto)
> 2.  La puerta debe ser 1-2 cm más pequeña que el hueco (para que abra fácilmente)
> 3.  El cierre hermético se logra con burletes, no con ajuste apretado
> 4.  Corta tablas para capa exterior del tamaño de la puerta
> 5.  Une las tablas con travesaños horizontales (arriba, medio, abajo)
> 
> ---
> 
> **PASO 2: Agregar aislamiento**
> 
> 6.  Sobre la cara interior de la primera capa, fija un marco de listones de 3-4 cm de espesor
> 7.  Rellena el espacio con material aislante:
>     -   Paja seca (económica, buen aislante)
>     -   Lana de oveja (excelente, resistente a humedad)
>     -   Fibra de totora u otra planta local
> 8.  Compacta el material sin comprimir demasiado — el aire atrapado es el aislante real
> 
> ---
> 
> **PASO 3: Cerrar el sandwich**
> 
> | 9.  Corta tablas para la segunda capa | 10.  Clávalas sobre el marco de listones, encerrando el aislante | 11.  La puerta ahora es un panel sólido aislado |
> |---|---|---|
> | --- | **PASO 4: Instalar burlete** | El burlete es lo que sella la puerta cuando está cerrada: |
> 12.  Clava o pega tiras de tela gruesa, fieltro, cuero o caucho alrededor del borde de la puerta o del marco
> 13.  Cuando la puerta cierra, el burlete se comprime y sella los huecos
> 14.  Prueba cerrando la puerta — no debe haber huecos visibles ni corrientes de aire
> 
> ---
> 
> **PASO 5: Instalar bisagras y tranca**
> 
> 15.  Las bisagras van en el lado que abre hacia afuera (preferido para cavas)
> 16.  Usa bisagras resistentes — la puerta es pesada y se usará mucho
> 17.  La tranca o cerradura puede ser simple: un pasador de madera o una cerradura de gancho
> 
> ---
> 
> **PASO 6: Tratamiento de la madera**
> 
> La puerta estará expuesta a humedad constante. Para protegerla:
> 
> *Opción natural — Aceite de linaza:*
> 
> | 18.  Aplica aceite de linaza crudo en toda la superficie | 19.  Deja absorber 24 horas | 20.  Limpia exceso |
> |---|---|---|
> | 21.  Repite 2-3 veces | 22.  Re-aplica anualmente | *Opción tradicional — Carbonización superficial:* |
> | 23.  Con soplete o llama, quema superficialmente la madera hasta que esté negra | 24.  La capa carbonizada resiste humedad, insectos y hongos | 25.  Técnica japonesa tradicional llamada "shou sugi ban" |
---

### 10.4 Rampa o Escalera de Acceso

Si tu cava es completamente subterránea, necesitas alguna forma de bajar y subir, especialmente cargando quesos.

**Opciones:**

Acceso

Cuándo usarlo

Construcción

**Rampa inclinada**

Si hay espacio disponible

Pendiente máxima 30%, superficie antideslizante

**Escalera de piedra**

Espacio limitado, uso frecuente

Escalones de 15-18 cm altura, 30+ cm profundidad

**Escalera de madera**

Temporal o bajo uso

Tratada contra humedad, reemplazable

\## 🪵 11.0 EQUIPAMIENTO INTERIOR

### 11.1 Fundamentos: El Propósito de los Estantes

Una vez que tienes las paredes, el techo, la ventilación y la puerta, la cava es una caja vacía. Ahora necesitas el equipamiento que la convierte en un espacio funcional para madurar quesos.

#### 11.1.1 Por Qué los Quesos No Van en el Suelo

Podrías pensar que simplemente colocar los quesos en el piso funcionaría. No funciona, por varias razones:

**Circulación de aire:** Los quesos necesitan aire circulando a su alrededor para madurar uniformemente. Un queso en el piso solo tiene aire por arriba; la parte inferior permanece húmeda, desarrolla mohos no deseados, y madura de forma desigual.

**Humedad concentrada:** El piso de una cava es el punto más húmedo. El agua que condensa en las paredes escurre hacia abajo. Cualquier filtración mínima aparece primero en el piso. Los quesos en contacto directo con el piso se empapan.

**Plagas:** Los roedores e insectos se mueven por el suelo. Los quesos elevados son más difíciles de alcanzar para ratones (no imposible, pero más difícil).

**Limpieza:** Barrer y limpiar un piso con quesos encima es imposible. Con estantes, puedes limpiar debajo.

**Capacidad:** El espacio vertical se desperdicia completamente sin estantes. Con estantes de 3-4 niveles, multiplicas la capacidad de tu cava.

#### 11.1.2 Requisitos de Buenos Estantes para Quesos

Los estantes para maduración de quesos tienen requisitos específicos:

**Permiten circulación de aire:** Las superficies sólidas (tablas continuas) impiden que el aire circule bajo el queso. Las superficies con espacios (listones, rejillas, cañas) permiten ventilación por todos lados.

**Resistentes a humedad:** La cava tiene 80-90% de humedad permanente. Materiales que absorben agua y se pudren fallarán rápidamente.

**No transfieren sabores:** Algunos materiales (cedro aromático, pino con resina, maderas tratadas químicamente) transfieren olores y sabores a los quesos.

**Soportan peso distribuido:** Un queso grande puede pesar 5-15 kg. Un estante lleno puede tener 20-50 kg. La estructura debe soportar esto sin pandearse.

**Fáciles de limpiar:** Después de cada lote, los estantes deben poder limpiarse para evitar contaminación cruzada.

**Reemplazables por secciones:** Eventualmente, partes del estante se desgastarán. Debe ser posible reemplazar una tabla sin reconstruir todo.

```mermaid
flowchart TB
    subgraph REQUISITOS["📋 REQUISITOS DE ESTANTES PARA QUESOS"]
        direction TB

        R1["💨 CIRCULACIÓN DE AIRE<br/>━━━━━━━━━━━━━━━━━━━━<br/>Superficie con espacios, no sólida<br/>Aire debe pasar por debajo del queso"]

        R2["💧 RESISTENCIA A HUMEDAD<br/>━━━━━━━━━━━━━━━━━━━━<br/>80-90% HR constante<br/>Material que no se pudra rápido"]

        R3["👃 NEUTRALIDAD DE OLOR<br/>━━━━━━━━━━━━━━━━━━━━<br/>Sin aromas fuertes<br/>Sin tratamientos químicos"]

        R4["⚖️ CAPACIDAD DE CARGA<br/>━━━━━━━━━━━━━━━━━━━━<br/>20-50 kg por estante<br/>Sin pandeo ni deformación"]

        R5["🧹 FACILIDAD DE LIMPIEZA<br/>━━━━━━━━━━━━━━━━━━━━<br/>Superficie accesible<br/>Secciones desmontables"]
    end
```

---

### 11.2 Materiales para Estantes: Opciones y Comparación

#### 11.2.1 Madera — La Opción Tradicional

La madera ha sido el material tradicional durante siglos. Funciona bien si eliges la especie correcta.

**Maderas recomendadas:**

Madera

Resistencia humedad

Olor

Disponibilidad Andes

Notas

**Roble**

Excelente

Neutro

Baja (importado)

Ideal pero costoso

**Aliso**

Buena

Neutro

Alta

Tradicional en quesos europeos

**Haya**

Buena

Neutro

Baja

Clásica pero difícil de conseguir

**Eucalipto**

Muy buena

Leve

Alta

Buena opción local, dejar curar

**Sauce**

Moderada

Neutro

Alta

Funciona, menos durable

**Pino curado**

Moderada

⚠️ Resina

Alta

Solo si está muy curado y sin resina

**Maderas a evitar:**

-   **Cedro, ciprés:** Aromáticos, transfieren sabor
-   **Pino fresco:** Resina contamina los quesos
-   **Madera tratada:** Químicos tóxicos
-   **Maderas blandas húmedas:** Se pudren en meses

#### 11.2.2 Bambú y Cañas — Excelente Alternativa

El bambú y las cañas locales ofrecen ventajas significativas:

**Ventajas del bambú/caña:**

-   Naturalmente resistente a humedad
-   Crece rápido (recurso renovable)
-   Liviano pero fuerte
-   Forma cilíndrica natural crea espacios para aire
-   Barato o gratuito en muchas regiones

**Tipos útiles:**

-   Bambú (cualquier especie local gruesa)
-   Caña de Castilla
-   Carrizo
-   Totora (para amarres)

#### 11.2.3 Piedra o Ladrillo — Para Estructuras Permanentes

Los soportes principales (no la superficie donde descansan los quesos) pueden ser de piedra o ladrillo, creando estantes permanentes e indestructibles.

---

### 11.3 Diseño de Sistema de Estantería

#### 11.3.1 Configuración Típica

```mermaid
flowchart TB
    subgraph CONFIGURACION["📐 CONFIGURACIÓN TÍPICA DE ESTANTES EN CAVA"]
        direction TB

        subgraph LATERAL["VISTA LATERAL (Sección transversal)"]
            N4["NIVEL 4: 180 cm — Quesos pequeños, acceso difícil"]
            N3["NIVEL 3: 140 cm — Acceso fácil"]
            N2["NIVEL 2: 100 cm — Acceso muy fácil, más usado"]
            N1["NIVEL 1: 60 cm — Cerca del suelo, más húmedo"]
            PISO["PISO: 0 cm — Nunca colocar quesos aquí"]
        end

        subgraph MEDIDAS["MEDIDAS CLAVE"]
            M1["Profundidad estante: 40-50 cm"]
            M2["Espacio entre niveles: 35-45 cm"]
            M3["Primer nivel: mínimo 50 cm del piso"]
            M4["Pasillo central: 80-100 cm"]
        end
    end
```

**Espaciado vertical entre niveles:**

El espacio depende del tipo de queso que madurarás:

Tipo de queso

Altura típica

Espacio entre niveles

Quesos pequeños (200-500g)

5-8 cm

25-30 cm

Quesos medianos (1-3 kg)

8-15 cm

35-40 cm

Quesos grandes (3-10 kg)

15-25 cm

40-50 cm

Ruedas grandes (10+ kg)

25-40 cm

50-60 cm

Si produces quesos de varios tamaños, diseña para el más grande o usa espaciado variable.

---

### 11.4 Procedimiento: Construcción de Estantes de Madera y Caña

> [!example]- **MÉTODO PASO A PASO: Estantes de Madera con Superficie de Cañas**
> 
> Este diseño combina lo mejor de ambos materiales: estructura de madera (fuerte, rígida) con superficie de cañas (permite aire, resistente a humedad).
> 
> ---
> 
> **Materiales para un lado de cava de 3m de largo × 4 niveles:**
> 
> | Material | Cantidad | Especificación | Postes verticales | 4 |
> |---|---|---|---|---|
> | 8-10 cm diámetro × 2m largo | Travesaños horizontales | 16 | 5×8 cm × 50 cm (profundidad del estante) | Largueros frontales/traseros |
> | 8 | 5×5 cm × 3m (largo de la cava) | Cañas o bambú | ~60 | 2-3 cm diámetro × 50 cm |
> | Clavos o amarres | Suficientes | — | --- | **PASO 1: Instalar postes verticales** |
> Los postes son la columna vertebral del sistema. Van desde el piso hasta cerca del techo.
> 
> 1.  Decide la posición de los postes: uno cada metro aproximadamente
> 2.  Para una cava de 3m de largo, usa 4 postes (en 0m, 1m, 2m, 3m)
> 3.  La base de cada poste puede:
>     -   Apoyarse en una piedra plana (evita contacto directo con humedad del piso)
>     -   Insertarse en un hueco poco profundo (más estable pero se pudre más rápido)
> 4.  La parte superior puede:
>     -   Apoyarse contra el techo (si hay bóveda)
>     -   Fijarse a la pared con una ménsula
>     -   Quedar libre si los travesaños están bien fijados a la pared
> 5.  Verifica que cada poste esté vertical (a plomo)
> 
> ---
> 
> **PASO 2: Marcar alturas de niveles**
> 
> 6.  Decide cuántos niveles tendrás (típicamente 3-4)
> 7.  Marca la altura de cada nivel en todos los postes
> 8.  Usa nivel o manguera de agua para asegurar que las marcas estén horizontales entre postes
> 9.  Alturas sugeridas desde el piso: 60cm, 100cm, 140cm, 180cm
> 
> ---
> 
> **PASO 3: Instalar travesaños horizontales**
> 
> | Los travesaños van de poste a poste (o de pared a pared) y soportan el peso. | 10.  En cada marca de nivel, fija un travesaño horizontal |
> |---|---|
> | 11.  El travesaño va perpendicular a la pared (hacia adentro de la cava) | 12.  Usa clavos, espigas de madera, o muescas talladas en el poste |
> | 13.  Cada travesaño debe quedar firmemente horizontal | 14.  La profundidad del estante (40-50 cm) es la longitud del travesaño |
> | --- | **PASO 4: Instalar largueros frontales y traseros** |
> Los largueros conectan los travesaños entre sí, creando un "marco" para cada nivel.
> 
> | 15.  Coloca un larguero en la parte frontal de los travesaños (lado del pasillo) | 16.  Coloca otro larguero en la parte trasera (lado de la pared) |
> |---|---|
> | 17.  Los largueros evitan que los travesaños se muevan lateralmente | 18.  También proporcionan apoyo adicional para las cañas |
> | --- | **PASO 5: Colocar superficie de cañas** |
> | Las cañas son la superficie donde realmente descansan los quesos. | 19.  Corta las cañas a la profundidad del estante (40-50 cm) |
> | 20.  Colócalas perpendiculares a los largueros | 21.  Deja espacio de 1-2 cm entre cada caña (para circulación de aire) |
> 22.  Puedes amarrar las cañas a los largueros con cuerda, o simplemente dejarlas sueltas
> | 23.  Las cañas sueltas son más fáciles de limpiar y reemplazar | --- | **PASO 6: Tratamiento y curado** |
> |---|---|---|
> | Para maximizar la durabilidad: | 24.  La madera debe haber sido cortada y secada mínimo 6 meses antes | 25.  Las cañas deben estar completamente secas |
> 26.  Opcional: frotar aceite de linaza en la madera (NO en las cañas donde tocan los quesos)
> 27.  Dejar "curar" el sistema en la cava vacía por 2-4 semanas antes de usarlo
> 28.  Esto permite que los olores de madera fresca se disipen

---

![](Pasted%20image%2020251228104348.png)

---

### 11.5 Otros Equipos Necesarios

Además de estantes, necesitas algunos equipos adicionales:

#### 11.5.1 Tabla de Volteo

Una tabla de madera plana (30×40 cm aproximadamente) para voltear los quesos. Los quesos deben voltearse regularmente para madurar uniformemente, y hacerlo directamente con las manos sobre superficies porosas es difícil.

**Construcción:** Simplemente una tabla de madera lisa, pulida, sin astillas. Puede tener un mango pequeño. Después de cada uso, lavar y secar.

#### 11.5.2 Recipientes para Sal (si se sala en la cava)

Si realizas el salado en la cava (menos común, pero posible), necesitas:

-   Recipiente de cerámica, piedra, o madera para salmuera
-   Nunca metal que pueda corroerse

#### 11.5.3 Bandejas de Agua para Control de Humedad

Recipientes anchos y poco profundos con agua, colocados estratégicamente para aumentar la humedad si es necesario (ver sección 12).

#### 11.5.4 Termómetro e Higrómetro (si disponibles)

Aunque enseñaremos métodos sin instrumentos, si tienes acceso a un termómetro e higrómetro, son extremadamente útiles. Modelos analógicos (sin batería) son preferibles para un contexto de autosuficiencia.

#### 11.5.5 Registro/Cuaderno

Un lugar seco donde mantener registros de:

-   Fecha de entrada de cada queso
-   Posición en los estantes
-   Observaciones de cada volteo
-   Condiciones observadas

---

## 🌡️ 12.0 CONTROL DE CONDICIONES AMBIENTALES

### 12.1 Fundamentos: El Arte del Equilibrio

Una cava bien construida tiende naturalmente hacia las condiciones ideales. Sin embargo, "tiende hacia" no significa "garantiza siempre." Necesitas saber cómo:

1.  **Monitorear** las condiciones actuales
2.  **Diagnosticar** cuando algo está fuera de rango
3.  **Ajustar** para volver al equilibrio

### 12.2 Monitoreo Sin Instrumentos

En un escenario sin acceso a termómetros o higrómetros, puedes evaluar las condiciones usando indicadores naturales.

#### 12.2.1 Evaluación de Temperatura

**Método del tacto:**  
La piedra, el adobe y el suelo absorben y retienen temperatura. Toca las paredes de la cava:

Sensación al tacto

Temperatura aproximada

Estado

Frío incómodo al tacto prolongado

<10°C

⚠️ Algo frío

Fresco, agradable, como agua de pozo

10-14°C

✅ Ideal

Ligeramente fresco, casi neutro

14-18°C

✅ Aceptable

Temperatura ambiente, no fresco

\>18°C

⚠️ Demasiado cálido

**Método de la mantequilla:**  
Si tienes mantequilla disponible, coloca un pequeño trozo en un plato dentro de la cava:

-   Si se endurece completamente: <10°C
-   Si se mantiene firme pero maleable: 10-15°C (ideal)
-   Si se ablanda significativamente: >15°C
-   Si se derrite/aceita en la superficie: >20°C (problema)

**Método del agua:**  
Un recipiente con agua en la cava nunca debería sentirse "tibio" al tacto. Si el agua se siente a temperatura ambiente o tibia, la cava está demasiado cálida.

#### 12.2.2 Evaluación de Humedad

**Método de la sal:**  
La sal común (cloruro de sodio) es higroscópica — absorbe humedad del aire.

1.  Coloca un pequeño recipiente con sal seca en la cava
2.  Observa después de 24-48 horas:

Estado de la sal

Humedad aproximada

Interpretación

Permanece seca, suelta, fluye libre

<70%

⚠️ Demasiado seco

Ligeramente apelmazada

70-80%

Aceptable, algo seco

Moderadamente apelmazada, algo húmeda

80-90%

✅ Ideal

Muy apelmazada, húmeda al tacto

90-95%

Aceptable, algo húmedo

Disolviéndose, líquida

\>95%

⚠️ Demasiado húmedo

**Método de observación de condensación:**

Observación

Indica

Paredes completamente secas

Humedad probablemente <75%

Paredes ligeramente húmedas al tacto

Humedad 80-90% ✅

Gotas de agua formándose en superficies

Humedad >95% o problema de temperatura

Agua corriendo por paredes

Problema serio: filtración o condensación extrema

**Método del papel:**  
Un trozo de papel en la cava:

-   Si se siente crujiente/quebradizo después de días: muy seco
-   Si se siente normal, ligeramente flexible: humedad adecuada
-   Si se siente blando, húmedo, o desarrolla moho: muy húmedo

---

### 12.3 Ajuste de Humedad

#### 12.3.1 Aumentar Humedad (si está muy seco)

Una cava demasiado seca causa:

-   Cortezas que se agrietan
-   Secado excesivo del queso
-   Pérdida de peso mayor a la deseada
-   Textura dura, no cremosa

**Soluciones:**

**1\. Bandejas de agua:**

-   Coloca recipientes anchos y poco profundos con agua en el piso o estantes bajos
-   Mayor superficie de agua = mayor evaporación = mayor humedad
-   Puedes agregar piedras o ladrillos mojados que aumentan la superficie de evaporación

**2\. Reducir ventilación:**

-   Cierra parcialmente las compuertas de ventilación
-   Menos intercambio de aire = menos pérdida de humedad
-   ⚠️ No cierres completamente por períodos largos

**3\. Piso húmedo:**

-   Si el piso es de tierra o piedra, puedes humedecerlo periódicamente
-   Rociar agua en el piso 1-2 veces por semana
-   El agua se evapora lentamente, aumentando la humedad

**4\. Tela húmeda:**

-   Colgar telas o arpillera húmeda aumenta la humedad temporalmente
-   Requiere re-humedecer frecuentemente

```mermaid
flowchart TB
    subgraph AUMENTAR_H["💧 AUMENTAR HUMEDAD"]
        direction TB

        A1["BANDEJAS DE AGUA<br/>━━━━━━━━━━━━━━<br/>Recipientes anchos<br/>en piso o estantes bajos<br/>Mayor superficie = más efecto"]

        A2["REDUCIR VENTILACIÓN<br/>━━━━━━━━━━━━━━<br/>Cerrar compuertas<br/>parcialmente<br/>Menos intercambio aire"]

        A3["PISO HÚMEDO<br/>━━━━━━━━━━━━━━<br/>Rociar agua<br/>1-2 veces/semana<br/>Evaporación lenta"]

        A4["TELA HÚMEDA<br/>━━━━━━━━━━━━━━<br/>Colgar arpillera mojada<br/>Efecto temporal<br/>Re-humedecer seguido"]
    end
```

#### 12.3.2 Reducir Humedad (si está muy húmedo)

Una cava demasiado húmeda causa:

-   Condensación en superficies y quesos
-   Moho excesivo, especialmente tipos no deseados
-   Cortezas "babosas" o viscosas
-   Posible desarrollo de patógenos

**Soluciones:**

**1\. Aumentar ventilación:**

-   Abre más las compuertas de ventilación
-   Mayor flujo de aire arrastra la humedad excesiva
-   Especialmente efectivo si el aire exterior es más seco

**2\. Absorción con sal gruesa:**

-   Recipientes con sal gruesa (sal marina, sal de roca) absorben humedad
-   Cuando la sal esté muy húmeda/disuelta, reemplazar o secar al sol y reutilizar

**3\. Absorción con cal viva:**

-   La cal viva (óxido de calcio) es extremadamente absorbente
-   ⚠️ PRECAUCIÓN: La cal viva es cáustica, causa quemaduras. Manejar con cuidado.
-   Colocar en recipientes fuera del alcance, lejos de los quesos
-   Una vez saturada (se convierte en cal apagada), reemplazar

**4\. Carbón vegetal:**

-   El carbón absorbe humedad y olores
-   Menos efectivo que sal o cal, pero seguro
-   Colocar trozos de carbón en recipientes abiertos

**5\. Mejorar drenaje:**

-   Si el problema es filtración de agua, la solución no es absorción sino arreglar la fuente
-   Revisar impermeabilización, pendientes exteriores, nivel freático

---

### 12.4 Ajuste de Temperatura

La temperatura es más difícil de ajustar que la humedad porque depende principalmente de factores estructurales. Sin embargo, hay algunas intervenciones posibles.

#### 12.4.1 Si Está Muy Fría (<10°C)

Esto es raro en cavas bien diseñadas excepto en ubicaciones muy altas (>4000m) o temporadas extremas.

**Posibles causas:**

-   Cava muy profunda en clima muy frío
-   Poca masa térmica (paredes delgadas)
-   Demasiada ventilación

**Soluciones limitadas:**

-   Reducir ventilación significativamente
-   Agregar masa térmica (más piedras/objetos dentro)
-   En casos extremos, una lámpara de aceite encendida brevemente puede elevar la temperatura (usar con extrema precaución en espacio cerrado)

#### 12.4.2 Si Está Muy Cálida (>18°C)

Más común, especialmente en cavas poco profundas o con exposición solar.

**Posibles causas:**

-   Cava no suficientemente profunda
-   Entrada expuesta al sol
-   Poca tierra sobre el techo
-   Demasiado uso (entrada frecuente introduce aire cálido)

**Soluciones:**

-   Aumentar ligeramente la ventilación (el aire de la noche enfría)
-   Sombrear la entrada y el área sobre la cava
-   Agregar más tierra sobre el techo si es posible
-   Limitar las visitas a momentos frescos del día (mañana temprano)
-   A largo plazo: excavar más profundo o agregar antecámara

---

### 12.5 Control de Mohos

Los mohos son parte natural e incluso deseable de la maduración de quesos. Pero necesitas controlar cuáles mohos dominan.

#### 12.5.1 Mohos Deseados vs. No Deseados

Característica

Probablemente Deseable

Probablemente No Deseable

**Color**

Blanco, gris claro, azul-verdoso (si haces queso azul)

Negro, rosa, rojo, naranja brillante

**Textura**

Aterciopelado, uniforme

Viscoso, pegajoso, puntos irregulares

**Olor**

Terroso, a hongos, a queso

Amoníaco fuerte, podrido, químico

**Distribución**

Uniforme en la superficie

Manchas irregulares, concentraciones

**Efecto en queso**

Corteza que se desarrolla bien

Penetra, ablanda de forma anormal

#### 12.5.2 Prevención de Mohos Problemáticos

**Limpieza regular:**

-   Las superficies sucias son caldo de cultivo
-   Limpiar estantes entre lotes
-   Remover cualquier residuo de queso viejo

**Circulación de aire:**

-   El aire estancado favorece mohos problemáticos
-   Asegurar que la ventilación funcione, aunque sea mínima

**Control de humedad:**

-   Humedad >95% favorece mohos indeseables
-   Mantener en el rango 80-90%

**Volteo regular de quesos:**

-   Evita que un lado permanezca húmedo constantemente
-   Distribuye los mohos uniformemente

**Separación de quesos afectados:**

-   Si un queso desarrolla moho problemático, aislarlo
-   Tratarlo o descartarlo antes de que contamine otros

#### 12.5.3 Tratamiento de Mohos No Deseados en Quesos

Si un queso desarrolla moho no deseado en la superficie:

1.  **Identificar la gravedad:**
    
    -   Solo en superficie, queso firme debajo: tratable
    -   Penetra el queso, textura afectada: probablemente perdido
    -   **Tratamiento superficial:**
        
    -   Frotar la superficie con un trapo empapado en salmuera concentrada
        
    -   O frotar con vinagre
    -   O raspar la capa afectada con cuchillo limpio
    -   **Monitoreo:**
        
    -   Si el moho regresa rápidamente, el queso puede estar contaminado internamente
        
    -   Considerar consumir pronto o descartar

---

## 🔧 13.0 MANTENIMIENTO Y OPERACIÓN

### 13.1 Rutinas de Operación

#### 13.1.1 Entrada a la Cava — Protocolo

Cada vez que entras a la cava, introduces aire del exterior, calor corporal, y potencialmente contaminantes. Minimiza el impacto:

**Antes de entrar:**

1.  Tener claro qué harás (no improvisar adentro)
2.  Preparar todo lo que necesitas antes de abrir
3.  Si hace calor afuera, entrar en la mañana temprano

**Al entrar:**

1.  Abrir la puerta solo lo necesario
2.  Entrar rápidamente
3.  Cerrar la puerta detrás de ti

**Dentro de la cava:**

1.  Realizar las tareas eficientemente
2.  Voltear los quesos que corresponda
3.  Observar condiciones generales
4.  Anotar cualquier anomalía

**Al salir:**

1.  Verificar que todo esté en orden
2.  Salir y cerrar la puerta completamente

#### 13.1.2 Volteo de Quesos — Frecuencia y Técnica

El volteo asegura maduración uniforme y previene que un lado permanezca húmedo.

**Frecuencia recomendada:**

Etapa de maduración

Frecuencia de volteo

Primera semana

Diario

Semanas 2-4

Cada 2-3 días

Meses 2-3

2 veces por semana

Meses 4+

Semanal o menos

**Técnica:**

1.  Usa una tabla de volteo limpia
2.  Desliza la tabla bajo el queso
3.  Voltea 180° (la cara que estaba arriba ahora abajo)
4.  Desliza el queso de vuelta al estante
5.  Si el estante tiene cañas, el queso puede voltearse directamente sobre ellas

---

### 13.2 Mantenimiento Periódico

#### 13.2.1 Mantenimiento Mensual

Tarea

Procedimiento

**Inspección visual**

Revisar paredes, techo, piso buscando grietas, humedad anormal, daños

**Limpieza de estantes vacíos**

Cepillar y lavar con agua salada los estantes sin quesos

**Verificar ventilación**

Confirmar que los tubos no estén obstruidos

**Revisar puerta**

Verificar que selle bien, burlete en buen estado

#### 13.2.2 Mantenimiento Trimestral

Tarea

Procedimiento

**Limpieza profunda**

Si es posible vaciar una sección, limpiar a fondo estantes y paredes

**Encalar paredes**

Aplicar lechada de cal a las paredes (previene mohos, desinfecta)

**Revisar estructura**

Buscar signos de daño estructural, asentamiento, filtraciones

**Evaluar condiciones**

Anotar si temperatura/humedad han cambiado estacionalmente

#### 13.2.3 Mantenimiento Anual

Tarea

Procedimiento

**Inspección exterior**

Revisar superficie sobre la cava, drenaje, pendientes

**Limpieza de tubos de ventilación**

Desmontar si es posible, limpiar acumulaciones

**Tratamiento de madera**

Aplicar aceite a componentes de madera si es necesario

**Reemplazo de cañas**

Reemplazar cañas o superficies de estante deterioradas

**Revisión estructural completa**

Buscar grietas en bóveda, asentamientos, problemas

---

### 13.3 Reparaciones Comunes

#### 13.3.1 Grietas en Paredes o Bóveda

**Diagnóstico:**

-   Grietas finas superficiales (< 2mm): Normales, solo cosméticas
-   Grietas que crecen con el tiempo: Problema estructural, atención urgente
-   Grietas con humedad/filtración: Problema de impermeabilización

**Reparación de grietas superficiales:**

1.  Limpiar la grieta de polvo y residuos
2.  Humedecer ligeramente
3.  Rellenar con mortero de cal (mismo que el original)
4.  Alisar la superficie
5.  Dejar curar 7+ días

**Grietas estructurales:**  
Consultar con alguien experimentado en construcción. Puede requerir refuerzo o reconstrucción parcial.

#### 13.3.2 Problemas de Humedad/Filtración

**Filtración activa (agua entrando):**

1.  Identificar el origen (pared, techo, piso)
2.  Desde el exterior, revisar la impermeabilización en esa zona
3.  Puede requerir excavar, reparar impermeabilización, y rellenar
4.  Si es desde el piso: el nivel freático puede haber subido; problema serio

**Condensación excesiva:**

1.  Aumentar ventilación
2.  Si persiste, puede indicar diferencial térmico (parte de la cava más fría)
3.  Verificar que no haya "puentes térmicos" — zonas con menos cobertura de tierra

#### 13.3.3 Deterioro de Estantes

**Madera pudriéndose:**

1.  Retirar la pieza afectada
2.  Reemplazar con madera nueva, curada
3.  Evaluar por qué se pudrió: ¿humedad excesiva? ¿madera inadecuada?
4.  Corregir la causa antes de que afecte otros componentes

**Cañas rotas:**

1.  Simplemente reemplazar las cañas dañadas
2.  Si se rompen frecuentemente, puede ser que los quesos son muy pesados o las cañas muy delgadas

---

## 🏠 14.0 ADAPTACIÓN DE ESPACIOS EXISTENTES

### 14.1 Fundamentos: Usar Lo Que Ya Tienes

No siempre es posible o necesario construir una cava desde cero. Si tienes un sótano, bodega, o espacio semi-subterráneo existente, puede adaptarse para maduración de quesos.

### 14.2 Evaluación de Sótanos Existentes

Antes de adaptar un espacio, evalúa si tiene potencial:

```mermaid
flowchart TB
    subgraph EVALUACION["🔍 EVALUACIÓN DE SÓTANO EXISTENTE"]
        direction TB

        subgraph CRITICO["🔴 FACTORES CRÍTICOS"]
            C1["¿Tiene problemas de inundación?<br/>SI → No apto sin obras mayores"]
            C2["¿Hay plagas activas (roedores, insectos)?<br/>SI → Resolver antes de usar"]
            C3["¿Hay olores químicos/combustibles?<br/>SI → No apto para quesos"]
        end

        subgraph IMPORTANTE["🟡 FACTORES IMPORTANTES"]
            I1["¿Cuál es la temperatura?<br/>10-18°C = bueno<br/>>18°C = necesita mejora"]
            I2["¿Cuál es la humedad?<br/>Muy seco o muy húmedo<br/>requiere ajuste"]
            I3["¿Hay ventilación?<br/>Ninguna = añadir<br/>Excesiva = reducir"]
        end

        subgraph MODIFICABLE["🟢 FACTORES MODIFICABLES"]
            M1["Superficie de paredes"]
            M2["Estanterías existentes"]
            M3["Iluminación"]
            M4["Acceso"]
        end
    end

    style CRITICO fill:#4a1a1a,stroke:#ff6b6b
    style IMPORTANTE fill:#4a4a1a,stroke:#ffd93d
    style MODIFICABLE fill:#1a4a1a,stroke:#50c878
```

### 14.3 Mejoras Típicas para Sótanos

Problema

Mejora

**Temperatura muy variable**

Aumentar masa térmica (apilar piedras, llenar barriles con agua)

**Demasiado cálido**

Mejorar aislamiento, agregar ventilación nocturna

**Demasiado frío**

Reducir ventilación, sellar corrientes de aire

**Muy seco**

Bandejas de agua, piso húmedo

**Muy húmedo**

Mejorar ventilación, absorción con sal/cal

**Paredes sucias/porosas**

Aplicar lechada de cal

**Sin estantes**

Construir estantes como se describió

**Mucha luz**

Bloquear ventanas, usar solo luz al entrar

**Olores previos**

Ventilar extensamente, encalar, esperar semanas antes de usar

### 14.4 Espacios Alternativos: Sobre el Suelo

Si no puedes construir bajo tierra ni tienes sótano, hay alternativas con limitaciones:

#### 14.4.1 Cuarto Aislado en Zona Fresca

Un cuarto en la parte más fresca de una casa (lado sur en hemisferio sur, lado norte en hemisferio norte) con paredes gruesas puede funcionar para:

-   Maduración de corto plazo (semanas, no meses)
-   Climas templados-fríos
-   Con control activo de humedad

**Mejoras necesarias:**

-   Paredes lo más gruesas posible (masa térmica)
-   Mínima exposición al sol
-   Ventilación controlada
-   Bandejas de agua para humedad

#### 14.4.2 "Cava de Superficie" con Aislamiento

Una estructura sobre el suelo pero con aislamiento extremo:

1.  Paredes dobles rellenas con materiales aislantes (paja, lana, tierra)
2.  Techo muy aislado
3.  Masa térmica interior (barriles de agua, piedras)
4.  Sombreado total
5.  Ventilación solo nocturna

Esto es un compromiso — funcionará peor que una cava subterránea pero puede ser suficiente para algunos quesos y climas.

---

## ⚡ 15.0 CAVAS DE EMERGENCIA Y SOLUCIONES TEMPORALES

### 15.1 Fundamentos: Cuando Necesitas Algo AHORA

A veces necesitas comenzar a madurar quesos antes de tener una cava permanente. Estas soluciones temporales no son ideales pero pueden funcionar por semanas o pocos meses.

### 15.2 Opciones Rápidas

#### 15.2.1 El Método del Barril Enterrado

**Concepto:** Un barril grande enterrado funciona como mini-cava.

**Construcción (1-2 días):**

1.  Consigue un barril de 200L (plástico alimentario o madera)
2.  Excava un hoyo ligeramente mayor que el barril
3.  Coloca grava en el fondo (drenaje)
4.  Inserta el barril con la abertura hacia arriba
5.  Rellena alrededor con tierra, compactando
6.  Construye una tapa aislada
7.  Agrega estantes internos simples (pueden ser platos apilados con separadores)

**Limitaciones:**

-   Capacidad muy limitada (5-10 quesos pequeños)
-   Acceso incómodo
-   Humedad difícil de controlar
-   Temporal: el barril eventualmente se degrada

#### 15.2.2 El Método del Pozo Seco

**Concepto:** Un pozo poco profundo cubierto, donde el agua no llega.

**Construcción (2-5 días):**

1.  Excava un pozo de 1-1.5m de diámetro × 1.5-2m de profundidad
2.  Reviste las paredes con piedra seca o canastos
3.  Crea una cubierta aislada (tablas + tierra)
4.  Coloca una escalera o escalones para acceso
5.  Cuelga los quesos de cuerdas o coloca en canastos apilados

**Limitaciones:**

-   Sin control de humedad real
-   Riesgo de infiltración si llueve mucho
-   Temporal: las paredes eventualmente colapsan si no están revestidas

#### 15.2.3 Uso de Cuevas o Formaciones Naturales

Si tienes acceso a una cueva natural o formación rocosa con cavidad:

**Evaluación:**

-   ¿Está seca? (sin agua corriendo o goteando)
-   ¿Es accesible de forma segura?
-   ¿Tiene buena temperatura? (fresca pero no helada)
-   ¿Está protegida de animales?

**Adaptación:**

-   Limpiar escombros y suciedad
-   Nivelar un área para estantes
-   Agregar puerta o barrera si es posible
-   Proteger de plagas

---

## 🔄 16.0 INTEGRACIÓN CON EL SISTEMA DE PRODUCCIÓN

### 16.1 El Flujo del Queso: De la Producción a la Cava

La cava no existe aislada — es parte de un sistema. El queso llega de la producción y eventualmente sale para consumo o venta.

```mermaid
flowchart LR
    subgraph PRODUCCION["🥛 PRODUCCIÓN"]
        P1["Leche"]
        P2["Cuajado"]
        P3["Moldeado"]
        P4["Prensado"]
        P5["Salado"]
    end

    subgraph TRANSICION["🔄 TRANSICIÓN"]
        T1["Oreo inicial<br/>(1-3 días<br/>ambiente fresco)"]
    end

    subgraph CAVA["🧀 CAVA"]
        C1["Maduración<br/>(semanas a meses)"]
        C2["Volteo regular"]
        C3["Desarrollo corteza"]
    end

    subgraph SALIDA["📦 SALIDA"]
        S1["Consumo"]
        S2["Venta"]
        S3["Almacenamiento<br/>adicional"]
    end

    P1 --> P2 --> P3 --> P4 --> P5 --> T1 --> C1 --> C2 --> C3 --> S1
    C3 --> S2
    C3 --> S3
```

### 16.2 Capacidad vs. Producción: El Balance

Tu cava debe tener capacidad para sostener toda la producción durante el tiempo de maduración. Si produces más rápido de lo que la cava puede manejar, tendrás problemas.

**Fórmula de verificación:**

```
Capacidad de cava (kg) ≥ Producción semanal (kg) × Semanas de maduración
```

**Ejemplo:**

-   Produces 15 kg de queso por semana
-   Quieres madurar por 16 semanas (4 meses)
-   Necesitas capacidad para: 15 × 16 = 240 kg

Si tu cava solo tiene capacidad para 150 kg, tienes tres opciones:

1.  Reducir producción
2.  Reducir tiempo de maduración
3.  Ampliar la cava

### 16.3 Gestión de Inventario: El Sistema FIFO

**FIFO = First In, First Out (Primero en entrar, primero en salir)**

Los quesos que entraron primero a la cava deben ser los primeros en salir. Esto asegura que todos maduren el tiempo adecuado.

**Sistema práctico:**

1.  **Etiquetado:** Marca cada queso con fecha de entrada (puede ser simple: mes/semana)
2.  **Posición:** Los quesos más viejos en posiciones más accesibles
3.  **Registro:** Mantén una lista de qué quesos están en la cava y cuándo entraron
4.  **Rotación:** Al agregar nuevos quesos, mueve los viejos hacia adelante

---

## 📊 17.0 TABLAS MAESTRAS DE REFERENCIA

### 17.1 Parámetros por Tipo de Cava

Tipo de Cava

Temperatura

Humedad

Ventilación

Capacidad típica

Durabilidad

**Subterránea tradicional (bóveda)**

10-14°C

85-90%

Mínima

100-500 kg

100+ años

**Subterránea (vigas madera)**

10-14°C

85-90%

Mínima

100-500 kg

15-40 años

**Semi-enterrada en ladera**

11-16°C

80-90%

Baja

50-300 kg

50+ años

**Sótano adaptado**

12-18°C

70-85%

Variable

50-200 kg

Variable

**Barril enterrado**

12-16°C

80-95%

Ninguna

10-20 kg

2-5 años

**Cuarto aislado superficie**

14-22°C

60-80%

Moderada

30-100 kg

N/A

### 17.2 Materiales y Cantidades (Cava Estándar 2m × 3m × 2m)

Material

Cantidad

Alternativas

**Excavación**

~12 m³

—

**Piedra para paredes**

4-6 m³

Adobe: 400-600 unidades

**Mortero (cal + arena)**

~1 m³

Barro arcilloso

**Madera para cimbra**

3-5 m² tablas + postes

Reutilizable

**Arcilla impermeabilización**

2-3 m³

Cal hidráulica

**Tierra relleno**

~10 m³

La misma excavada

**Tubos ventilación**

3-4 m

PVC, cerámica, bambú

**Madera para puerta**

1-1.5 m²

—

**Madera para estantes**

4-6 m² + postes

Bambú, caña

### 17.3 Tiempos de Construcción

Fase

Tiempo (2 personas)

Dependencias

Preparación sitio

1-2 días

—

Excavación

5-10 días

Tipo de suelo

Paredes

5-8 días

Tiempo de fraguado

Construcción cimbra

2-4 días

Habilidad carpintería

Bóveda

3-5 días

—

Curado bóveda

14-28 días

No acelerar

Impermeabilización

2-3 días

—

Relleno

2-3 días

—

Puerta

1-2 días

—

Ventilación

1 día

—

Estantes

2-4 días

—

**TOTAL**

**6-10 semanas**

—

---

## 🔍 18.0 TROUBLESHOOTING: DIAGNÓSTICO Y SOLUCIÓN DE PROBLEMAS

### 18.1 Problemas Durante la Construcción

Problema

Causa Probable

Solución

**Agua aparece durante excavación**

Nivel freático alto

Subir el nivel del piso, mejorar drenaje, o cambiar ubicación

**Paredes de excavación colapsan**

Suelo arenoso/inestable

Reforzar con tablas temporales, construir paredes rápidamente

**Piedras no encajan**

Selección inadecuada

Usar más mortero, buscar piedras de mejor forma

**Mortero no fragua**

Demasiado húmedo, frío, o mala cal

Proteger de lluvia, esperar clima más cálido, verificar calidad de cal

**Bóveda se desploma al descimbrar**

Mortero no curado, piedras mal colocadas

Cimbra debe permanecer mínimo 3 semanas; reconstruir

**Impermeabilización no sella**

Arcilla muy seca o mal compactada

Re-humedecer y compactar de nuevo

### 18.2 Problemas Durante la Operación

#### 18.2.1 Problemas de Temperatura

Síntoma

Diagnóstico

Solución

**Temperatura sube en verano**

Cava poco profunda o poca tierra sobre techo

Agregar más tierra, sombrear superficie

**Temperatura baja mucho en invierno**

Demasiada ventilación o exposición

Reducir ventilación, agregar aislamiento a puerta

**Temperatura fluctúa mucho**

Puerta se abre frecuentemente o no sella

Mejorar sellado, reducir visitas

**Un sector más frío/cálido**

Espesor de tierra desigual o filtración

Equalizar cobertura, verificar impermeabilización

#### 18.2.2 Problemas de Humedad

Síntoma

Diagnóstico

Solución

**Quesos se secan/agrietan**

Humedad muy baja (<75%)

Agregar bandejas de agua, reducir ventilación

**Cortezas babosas/viscosas**

Humedad muy alta (>95%)

Aumentar ventilación, usar absorbentes

**Condensación en techo gotea**

Diferencial térmico o humedad extrema

Mejorar circulación de aire, absorber humedad

**Agua en el piso**

Filtración o nivel freático

Identificar fuente, reparar impermeabilización

**Humedad variable**

Ventilación excesiva o variable

Estabilizar compuertas de ventilación

#### 18.2.3 Problemas con Mohos

Síntoma

Diagnóstico

Solución

**Moho negro en paredes**

Humedad excesiva, falta de cal

Encalar paredes, reducir humedad

**Moho rosa/rojo en quesos**

Contaminación, higiene deficiente

Aislar quesos afectados, limpiar estantes, encalar

**Ningún moho se desarrolla**

Muy seco o muy frío

Verificar y ajustar condiciones

**Moho en estantes de madera**

Humedad atrapada, madera inadecuada

Reemplazar madera, usar especie más resistente

#### 18.2.4 Problemas Estructurales

Síntoma

Diagnóstico

Solución

**Grietas nuevas aparecen**

Asentamiento, presión de tierra, cambios térmicos

Monitorear crecimiento; si crece, consultar experto

**Puerta ya no sella**

Asentamiento del marco

Ajustar bisagras, rehacer burlete

**Estantes pandean**

Sobrecarga, madera débil

Reducir carga, reforzar o reemplazar

**Tubos de ventilación obstruidos**

Insectos, hojas, animales

Limpiar, instalar mallas si faltan

**Plagas (roedores)**

Acceso por huecos, atracción por quesos

Sellar todas las aberturas, trampas

### 18.3 Problemas Estacionales

Estación

Problema Común

Prevención/Solución

**Temporada lluviosa**

Filtración, humedad extrema

Verificar drenaje exterior, reducir ventilación

**Temporada seca**

Humedad baja, quesos se secan

Agregar fuentes de humedad, reducir ventilación

**Transición a calor**

Temperatura sube gradualmente

Sombrear superficie, ventilar solo de noche

**Transición a frío**

Temperatura baja, condensación

Reducir ventilación progresivamente

---

## 🔗 19.0 CONEXIONES Y REFERENCIAS

### 19.1 Mapa de Dependencias

```mermaid
flowchart TB
    subgraph PREREQUISITOS["📚 NOTAS PREREQUISITO"]
        PRE1["[[NTA-6.7.0e]]<br/>Conservación Sin Refrigeración<br/>ANTES de esta nota"]
        PRE2["[[PC-6.7]]<br/>Protocolo Maestro<br/>Contexto general"]
    end

    subgraph ACTUAL["📍 ESTA NOTA"]
        ACT["[[NTA-6.7.0f]]<br/>Construcción de Cava"]
    end

    subgraph RELACIONADAS["🔄 NOTAS RELACIONADAS"]
        REL1["[[NTA-6.7.0g]]<br/>Leches de Camélidos"]
        REL2["[[PC-6.7-T3]]<br/>Higiene y Sanitización"]
        REL3["[[PC-6.7-T4]]<br/>Fabricación de Equipos"]
    end

    subgraph DEPENDIENTES["📤 NOTAS QUE DEPENDEN DE ESTA"]
        DEP1["[[NPE-6.7.5]]<br/>Queso Curado"]
        DEP2["[[NPE-6.7.8]]<br/>Quesos Conservación Extrema"]
    end

    PRE1 --> ACT
    PRE2 --> ACT
    ACT --> DEP1
    ACT --> DEP2
    ACT <--> REL1
    ACT <--> REL2
    ACT <--> REL3

    style ACT fill:#2d4a6d,stroke:#4a90d9,stroke-width:3px
```

### 19.2 Referencias a Otros Capítulos del Manual

Tema

Referencia

Relevancia

Cultivos de maduración

[[NTA-6.7.0c]] §3-4

Mohos y bacterias que se desarrollan en la cava

Tipos de queso y tiempos

[[PC-6.7]] §4

Qué quesos madurar y por cuánto tiempo

Higiene en espacios

[[PC-6.7-T3]]

Limpieza y sanitización de la cava

Fabricación de equipos

[[PC-6.7-T4]]

Herramientas y estantes

Quesos curados

[[NPE-6.7.5]]

Proceso específico de maduración

Conservación extrema

[[NPE-6.7.8]]

Quesos para almacenamiento muy largo

Métodos de conservación

[[NTA-6.7.0e]]

Contexto de por qué necesitas cava

### 19.3 Glosario de Términos de Esta Nota

Término

Definición

**Bóveda**

Techo curvo en forma de arco que redirige el peso hacia las paredes

**Cava**

Espacio subterráneo o semi-subterráneo acondicionado para maduración de quesos

**Cimbra**

Estructura temporal de madera que soporta una bóveda durante su construcción

**Clave**

La piedra central en la parte superior de un arco que "cierra" la estructura

**Descimbrar**

Retirar la cimbra una vez que la bóveda puede sostenerse sola

**Fraguado**

Proceso de endurecimiento del mortero por reacción química

**Hilada**

Una fila horizontal de piedras o ladrillos en un muro

**Higroscópico**

Material que absorbe humedad del aire (ej: sal)

**Impermeabilización**

Capa que impide el paso de agua líquida

**Larguero**

Pieza de madera larga que conecta elementos entre sí

**Lechada de cal**

Mezcla líquida de cal y agua usada para blanquear y desinfectar

**Luz (estructural)**

Distancia libre que cubre un elemento horizontal (viga, techo)

**Masa térmica**

Capacidad de un material para absorber y almacenar calor

**Mortero**

Mezcla de cal/cemento, arena y agua que une piedras o ladrillos

**Nivel freático**

Profundidad a la que se encuentra el agua subterránea

**Plomada**

Peso colgado de una cuerda, usado para verificar verticalidad

**Repello**

Capa de mortero aplicada sobre una pared para alisarla

**Solera**

Pieza de madera horizontal sobre un muro donde descansan las vigas

**Trabazón**

Técnica de entrelazar piedras en esquinas para dar rigidez

**Trasdós**

La parte exterior/superior de una bóveda o arco

**Travesaño**

Pieza horizontal que conecta elementos verticales

**Ventilación por convección**

Movimiento de aire causado por diferencias de temperatura

---

## 📜 20.0 CIERRE Y RESUMEN

### 20.1 Los Siete Principios Fundamentales de la Cava

> [!important] **PRINCIPIO 1: El Subsuelo Es Tu Aliado**
> 
> La tierra a 2+ metros de profundidad mantiene temperatura estable todo el año, aproximadamente igual a la temperatura media anual de la superficie. En los Andes (2500-3500m), esto significa 12-16°C — ideal para quesos.
> 
> [!important] **PRINCIPIO 2: La Humedad Es Natural, El Agua Líquida Es Enemiga**
> 
> Una cava subterránea naturalmente mantiene 80-90% de humedad — perfecto para maduración. Pero el agua líquida (filtración, condensación excesiva, nivel freático) destruye todo. Diseña para permitir vapor, bloquear líquido.
> 
> [!important] **PRINCIPIO 3: La Bóveda Redirige, La Viga Resiste**
> 
> Un techo abovedado convierte la presión vertical en compresión lateral — la piedra resiste esto por siglos. Un techo plano de vigas resiste por flexión — la madera falla eventualmente. Elige según tu horizonte temporal.
> 
> [!important] **PRINCIPIO 4: Ventilación Mínima Pero Necesaria**
> 
> Sin ventilación: gases acumulados, condensación, mohos problemáticos. Demasiada ventilación: pérdida de estabilidad térmica, secado excesivo. El balance correcto es: suficiente para aire fresco, no más.
> 
> [!important] **PRINCIPIO 5: El Sitio Correcto Lo Es Todo**
> 
> Una cava bien ubicada (nivel freático bajo, buen drenaje, suelo estable) funcionará naturalmente. Una mal ubicada requerirá lucha constante. Invierte tiempo en seleccionar el sitio.
> 
> [!important] **PRINCIPIO 6: Construir Más Grande Que Lo Necesario**
> 
> El esfuerzo adicional de excavar 30-50% más es mínimo comparado con construir una segunda cava después. Tu producción crecerá. Algunos quesos requerirán más tiempo. Planifica para el futuro.
> 
> [!important] **PRINCIPIO 7: El Mantenimiento Preserva La Inversión**
> 
> Una cava es infraestructura de largo plazo. Inspección regular, limpieza periódica, y reparación oportuna de problemas pequeños evitan problemas grandes. Una cava bien mantenida dura generaciones.

---

### 20.2 Lista de Verificación Final

> [!abstract]- **CHECKLIST: Antes de Comenzar la Construcción**
> 
> **Evaluación del sitio:**
> 
> -   [ ]  Nivel freático confirmado debajo del piso planeado
> -   [ ]  Drenaje de agua superficial evaluado y resuelto
> -   [ ]  Tipo de suelo identificado (arcilla/limo preferible)
> -   [ ]  Estabilidad de pendiente verificada (si aplica)
> -   [ ]  Orientación definida (evitar sol de tarde)
> -   [ ]  Acceso razonable desde área de producción
> 
> **Diseño:**
> 
> -   [ ]  Capacidad necesaria calculada
> -   [ ]  Dimensiones definidas (incluir 30-50% extra)
> -   [ ]  Forma de techo decidida (bóveda o vigas)
> -   [ ]  Ubicación de entrada, ventilación, y estantes planificada
> 
> **Materiales:**
> 
> -   [ ]  Materiales para paredes disponibles o en obtención
> -   [ ]  Materiales para techo disponibles
> -   [ ]  Material impermeabilizante disponible
> -   [ ]  Madera para cimbra (si aplica) disponible
> -   [ ]  Madera/caña para estantes disponible
> -   [ ]  Herramientas de excavación listas
> 
> **Recursos humanos:**
> 
> -   [ ]  Mano de obra comprometida para el período necesario
> -   [ ]  Conocimiento técnico suficiente o asesoría disponible
> 
> [!abstract]- **CHECKLIST: Antes de Usar la Cava**
> 
> **Estructural:**
> 
> -   [ ]  Paredes estables, sin grietas activas
> -   [ ]  Techo íntegro, sin signos de debilidad
> -   [ ]  Impermeabilización verificada (sin filtraciones)
> -   [ ]  Puerta sella correctamente
> 
> **Ambiente:**
> 
> -   [ ]  Ventilación funciona (aire no estancado)
> -   [ ]  Temperatura en rango aceptable (10-18°C)
> -   [ ]  Humedad en rango aceptable (75-95%)
> -   [ ]  Sin olores problemáticos (productos químicos, podredumbre)
> 
> **Equipamiento:**
> 
> -   [ ]  Estantes instalados y estables
> -   [ ]  Superficies de estante limpias
> -   [ ]  Sistema de registro listo
> -   [ ]  Herramientas de volteo disponibles

---

### 20.3 Referencias Principales

Autor(es)

Año

Título

Editorial

Relevancia

Kindstedt, Paul

2012

*Cheese and Culture: A History of Cheese and Its Place in Western Civilization*

Chelsea Green

Historia de cuevas y bodegas tradicionales

Caldwell, Gianaclis

2012

*Mastering Artisan Cheesemaking*

Chelsea Green

Capítulo sobre diseño de ambientes de maduración

Carroll, Ricki

2002

*Home Cheese Making*

Storey Publishing

Principios básicos de maduración casera

Asher, David

2015

*The Art of Natural Cheesemaking*

Chelsea Green

Filosofía de maduración natural sin tecnología

Katz, Sandor

2012

*The Art of Fermentation*

Chelsea Green

Contexto de fermentación y ambientes controlados

### 20.2 Referencias de Construcción Tradicional

Autor(es)

Año

Título

Editorial

Relevancia

McHenry, Paul

1984

*Adobe and Rammed Earth Buildings*

University of Arizona Press

Técnicas de construcción con tierra

Houben, Hugo & Guillaud, Hubert

1994

*Earth Construction: A Comprehensive Guide*

CRATerre

Construcción con adobe y tierra apisonada

Allen, Edward

2005

*Fundamentals of Building Construction*

Wiley

Principios estructurales básicos

Minke, Gernot

2006

*Building with Earth: Design and Technology of a Sustainable Architecture*

Birkhäuser

Construcción sustentable con tierra

### 20.4 Referencias de Arquitectura Subterránea

Autor(es)

Año

Título

Editorial

Relevancia

Roy, Rob

2006

*Earth-Sheltered Houses*

New Society

Diseño de espacios subterráneos

Wells, Malcolm

1998

*The Earth-Sheltered House*

Chelsea Green

Principios térmicos de construcción enterrada

Labs, Kenneth

1976

*Underground Building Climate*

Underground Space Journal

Investigación sobre temperatura subterránea

### 20.5 Conocimiento Tradicional Consultado

-   Observación directa de bodegas queseras tradicionales en:
    
    -   Región de los Alpes (Francia, Suiza, Italia)
    -   País Vasco y Asturias (España)
    -   Regiones andinas de Perú y Bolivia
    -   Entrevistas documentadas con queseros artesanales que mantienen prácticas tradicionales de maduración en cuevas y sótanos
-   Documentación de técnicas constructivas tradicionales andinas (piedra seca, adobe, tapial)
