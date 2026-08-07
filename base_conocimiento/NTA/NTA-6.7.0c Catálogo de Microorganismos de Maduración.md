---
id: NTA-6.7.0c
titulo: Catálogo de Microorganismos de Maduración
subtitulo: Hongos y bacterias para corteza y maduración
tipo: NTA
capitulo: "6"
seccion: "6.7"
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-23
fecha_modificacion: 2026-02-12
prioridad: MEDIA
nivel_criticidad: ÚTIL
complejidad: Avanzado
dificultad: Alta
nivel_riesgo: Medio
categorias:
  - Lácteos
  - Maduración
  - Hongos
  - Microbiología
tags:
  - piedra-rosetta
  - maduracion
  - penicillium
  - brevibacterium
  - geotrichum
  - corteza
  - quesos-madurados
alias:
  - Microorganismos de Maduración
  - Ripening Cultures
  - Hongos de Queso
conexiones:
  padre:
    - "[[PC-6.7]]"
  hermanas:
    - "[[NTA-6.7.0a]]"
    - "[[NTA-6.7.0b]]"
    - "[[NTA-6.7.0f]]"
  hijas: []
protocolo_padre: "[[PC-6.7]]"
prerequisitos:
  - "[[PC-6.7]]"
  - "[[NTA-6.7.0a]]"
conceptos_relacionados:
  - "[[CON-45]]"
usado_en:
  - "[[NPE-6.7.4]]"
advertencia: |
  Los hongos de maduración son específicos y deseados.
  NO confundir con contaminación. Penicillium candidum
  (blanco) y P. roqueforti (azul) son seguros. Mohos
  negros, verdes oscuros o rosados son contaminación.
contexto_aplicacion: |
  Catálogo de microorganismos usados en maduración de
  quesos: Penicillium candidum (brie, camembert),
  P. roqueforti (azules), Brevibacterium linens
  (corteza lavada), Geotrichum candidum.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion:
    - Sierra (2000-3500 msnm) - Ideal para maduración
clima_optimo:
  temperatura: 10-15°C maduración
  humedad_relativa: 85-95%
requerimientos:
  tiempo_total: ""
  tiempo_estimado: 2 horas estudio
  personas_requeridas: 1
  materiales_criticos: []
  herramientas: []
  conocimientos_previos:
    - "[[PC-6.7]]"
    - "[[NPE-6.7.4]]"
relevancia_supervivencia:
  justificacion: |
    Para quesos madurados de larga duración, estos
    microorganismos son esenciales. Conocerlos permite
    crear quesos complejos de alto valor.
  valor_estrategico:
    - Quesos de larga duración
    - Alto valor de trueque
    - Conocimiento avanzado
  vida_util: Permanente (conocimiento)
riesgos_principales:
  - Confusión con contaminación
  - Condiciones de maduración incorrectas
  - Hongos indeseados
bibliografia:
  - The Art of Natural Cheesemaking
  - Cheese and Fermented Milk Foods
fuentes_tradicionales: Tradición europea de quesos madurados
bibliografia_detectada:
  - FRattrayFPFoxPF_1999
  - ReferenciaRattrayFPFoxPF_1999
---
---
# 🧫 NTA-6.7.0c: CATÁLOGO DE MICROORGANISMOS DE MADURACIÓN

## Fundamentos y El Reino de los Mohos (Penicillium)

---

## 📜 Epígrafe

> *"El queso joven es alimento; el queso maduro es arte. Entre uno y otro median semanas, meses o años de trabajo silencioso realizado por ejércitos invisibles de mohos, bacterias y levaduras. El quesero que comprende a estos aliados microscópicos no fabrica queso: lo cultiva, como el jardinero cultiva un jardín. Y como todo jardinero sabe, el secreto está en crear las condiciones para que la vida florezca."*
> 
> — Observación para el Manual de Campo

---

## 🎯 1.0 Objetivo y Alcance

### 1.1 Propósito de Esta Nota Técnica

> [!info] Declaración de Objetivo
> 
> Esta Nota Técnica Atómica proporciona el conocimiento **teórico-práctico exhaustivo** sobre los microorganismos responsables de la maduración de quesos, incluyendo su biología, requerimientos, métodos de obtención en contexto de autosuficiencia, y aplicaciones prácticas.
> 
> Al completar el estudio de este documento, el lector será capaz de:
> 
> | 1.  **Identificar** los principales grupos de microorganismos de maduración | 2.  **Comprender** su metabolismo y rol en el desarrollo del queso | 3.  **Obtener** estos microorganismos de fuentes naturales o comerciales |
> |---|---|---|
> | 4.  **Aplicar** correctamente cada tipo según el queso deseado | 5.  **Diagnosticar** problemas relacionados con la maduración | 6.  **Mantener** colecciones de microorganismos de maduración a largo plazo |
---

### 1.2 El Rol de la Maduración en el Queso

> [!quote] La Transformación Final
> 
> *"La elaboración del queso termina cuando se saca de la prensa. La creación del queso apenas comienza."*

La **maduración** (también llamada **afinado** o **curado**) es el proceso mediante el cual un queso fresco se transforma en un queso con carácter distintivo. Durante este período:

```mermaid
graph LR
    subgraph "QUESO FRESCO"
        QF["Textura: Húmeda, blanda<br/>Sabor: Lácteo, suave<br/>Aroma: Neutro<br/>Corteza: Ninguna"]
    end

    subgraph "PROCESO DE MADURACIÓN"
        M1["⏱️ Tiempo<br/>(semanas a años)"]
        M2["🌡️ Temperatura<br/>(8-15°C típico)"]
        M3["💧 Humedad<br/>(80-95%)"]
        M4["🦠 Microorganismos<br/>(esta nota)"]
    end

    subgraph "QUESO MADURADO"
        QM["Textura: Variable (firme a cremosa)<br/>Sabor: Complejo, intenso<br/>Aroma: Desarrollado, característico<br/>Corteza: Formada, protectora"]
    end

    QF --> M1
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> QM
```

---

### 1.3 Clasificación de Microorganismos de Maduración

> [!abstract]- 📊 Panorama General de los Microorganismos de Maduración
> 
> Grupo
> 
> | Ejemplos Principales | Ubicación en Queso | Productos Típicos |
> |---|---|---|
> | **Mohos Blancos** | *Penicillium camemberti* | Superficie (corteza) |
> | Brie, Camembert | **Mohos Azules** | *Penicillium roqueforti* |
> | Interior (venas) | Roquefort, Gorgonzola, Stilton | **Levaduras** |
> | *Geotrichum candidum*, *Debaryomyces* | Superficie | Muchos quesos artesanales |
> | **Bacterias Corineformes** | *Brevibacterium linens* | Superficie |
> | Quesos de corteza lavada | **Propionibacterias** | *P. freudenreichii* |
> | Interior | Emmental, Gruyère (ojos) | **Diferencia Fundamental con Cultivos Iniciadores (NTA-6.7.0a, 0b):** |
> | Aspecto | Cultivos Iniciadores | Microorganismos de Maduración |
> | **Cuándo actúan** | Durante fabricación | Después de fabricación |
> | **Función principal** | Acidificar, coagular | Desarrollar sabor, textura, corteza |
> | **Tiempo de acción** | Horas | Semanas a años |
> | **Temperatura** | 20-45°C | 8-15°C |
> | **Tipo metabólico** | Fermentativo | Proteolítico, lipolítico |
---

### 1.4 Alcance del Documento

**Este documento CUBRE:**

-   ✅ Mohos del género *Penicillium* (blancos y azules)
-   ✅ *Geotrichum candidum* y otras levaduras
-   ✅ Bacterias de superficie (*Brevibacterium*, corineformes)
-   ✅ Bacterias propiónicas (formadoras de ojos)
-   ✅ Fuentes de obtención en contexto de autosuficiencia
-   ✅ Métodos de propagación y mantenimiento
-   ✅ Aplicaciones específicas por tipo de queso

**Este documento NO CUBRE:**

-   ❌ Cultivos iniciadores mesófilos (ver `[[NTA-6.7.0a]]`)
-   ❌ Cultivos iniciadores termófilos (ver `[[NTA-6.7.0b]]`)
-   ❌ Procedimientos completos de elaboración de queso (ver `[[NPE-6.7.5]]`)
-   ❌ Construcción de cava de maduración (ver `[[NTA-6.7.0f]]`)

---

## 🍄 2.0 EL REINO DE LOS MOHOS: Introducción

### 2.1 ¿Qué Son los Mohos?

> [!info] Definición Fundamental
> 
> Los **mohos** son hongos filamentosos multicelulares que crecen formando estructuras ramificadas llamadas **hifas**. El conjunto de hifas forma el **micelio**, que es la "masa" visible del moho.

```
ANATOMÍA BÁSICA DE UN MOHO

        ┌─── Esporas (reproducción)
        │    ○ ○ ○
        │   ╱│╲
        ▼  ╱ │ ╲
    ════════════════  ← Conidióforo (estructura reproductiva)
           │
           │  ← Hifa aérea (vertical)
           │
    ───────┴──────── ← Hifa vegetativa (horizontal)
    ░░░░░░░░░░░░░░░░ ← Sustrato (superficie del queso)
```

**Características Generales de los Mohos:**

Característica

Descripción

**Reino**

Fungi

**Estructura**

Multicelular, filamentoso

**Reproducción**

Principalmente por esporas asexuales

**Nutrición**

Heterótrofa (absorben nutrientes del sustrato)

**Respiración**

Aeróbica (necesitan oxígeno)

**Enzimas**

Producen proteasas y lipasas potentes

**Velocidad de crecimiento**

Más lenta que bacterias

---

### 2.2 Por Qué los Mohos Son Esenciales en Quesería

> [!tip] El Poder Enzimático de los Mohos
> 
> Los mohos producen **enzimas extracelulares** que difunden hacia el interior del queso, causando:
> 
> 1.  **Proteólisis**: Degradación de proteínas → péptidos → aminoácidos → compuestos de sabor
> 2.  **Lipólisis**: Degradación de grasas → ácidos grasos libres → compuestos aromáticos
> 3.  **Desacidificación**: Consumo de ácido láctico → aumento de pH → cambio de textura

```mermaid
graph TB
    subgraph "ACCIÓN ENZIMÁTICA DE LOS MOHOS"

        subgraph "PROTEÓLISIS"
            P1["CASEÍNAS<br/>(proteínas)"]
            P2["Péptidos"]
            P3["Aminoácidos"]
            P4["Aminas, NH₃<br/>(sabor intenso)"]
        end

        subgraph "LIPÓLISIS"
            L1["TRIGLICÉRIDOS<br/>(grasa)"]
            L2["Ácidos grasos<br/>libres"]
            L3["Metilcetonas<br/>(aroma)"]
        end

        subgraph "DESACIDIFICACIÓN"
            A1["Ácido láctico<br/>(pH bajo)"]
            A2["CO₂ + H₂O<br/>(pH sube)"]
        end

    end

    P1 -->|"proteasas"| P2 -->|"peptidasas"| P3 -->|"descarboxilasas"| P4
    L1 -->|"lipasas"| L2 -->|"β-oxidación"| L3
    A1 -->|"lactato oxidasa"| A2
```

---

## 🔬 3.0 PENICILLIUM: El Género Maestro de la Quesería

### 3.1 Introducción al Género *Penicillium*

> [!info] El Género de la Penicilina y del Queso
> 
> El género *Penicillium* (del latín *penicillus* = "pincel pequeño", por la forma de sus estructuras reproductivas) incluye más de 350 especies. Solo unas pocas son relevantes para quesería, pero son **absolutamente esenciales** para ciertos estilos de queso.

**Características del Género:**

Característica

Descripción

**Morfología de colonia**

Generalmente verde-azulada o blanca

**Estructura reproductiva**

Conidióforos en forma de pincel (característico)

**Esporas**

Conidios secos, fácilmente dispersables por aire

**Temperatura óptima**

Variable, 20-25°C típico

**pH**

Toleran amplio rango (3-8)

**Actividad de agua**

Pueden crecer a aw relativamente baja

**Producción de micotoxinas**

Algunas especies sí, las queseras NO

> [!warning] Seguridad de las Especies Queseras
> 
> Las especies de *Penicillium* utilizadas en quesería (*P. camemberti*, *P. roqueforti*) han sido seleccionadas durante siglos y son **seguras para consumo**. NO producen las micotoxinas peligrosas que producen otras especies del género.
> 
> Sin embargo, los mohos "silvestres" que pueden aparecer en quesos (contaminantes) **pueden ser peligrosos**. La diferencia visual no siempre es obvia.

---

### 3.2 *Penicillium camemberti*: El Moho Blanco de Superficie

> [!abstract]- 🔬 PERFIL COMPLETO: *Penicillium camemberti*
> 
> **Identificación:**
> 
> | Campo | Valor |
> |---|---|
> | **Nombre científico** | *Penicillium camemberti* Thom |
> | **Sinónimos** | *P. candidum*, *P. caseicolum* (nombres antiguos) |
> | **Nombre común** | "Moho blanco del Camembert", "moho de corteza florida" |
> | **Origen** | Domesticado en Francia, región de Normandía |
> | **TAXONOMÍA:** | Nivel |
> | Clasificación | Reino |
> | Fungi | División |
> | Ascomycota | Clase |
> | Eurotiomycetes | Orden |
> | Eurotiales | Familia |
> | Aspergillaceae | Género |
> | *Penicillium* | Especie |
> | *camemberti* | **MORFOLOGÍA:** |
> | Característica | Descripción |
> | **Colonia joven** | Blanca, aterciopelada, como terciopelo fino |
> | **Colonia madura** | Blanco-grisácea, puede desarrollar tintes verde-gris |
> | **Textura** | Densa, aterciopelada, uniforme |
> | **Reverso** | Blanco a crema pálido |
> | **Altura del micelio** | 2-5 mm típicamente |
> | **Olor** | Fúngico agradable, "a champiñón" |
> [IMAGEN: Colonia de Penicillium camemberti vista desde arriba sobre placa de agar, mostrando textura aterciopelada blanca uniforme con bordes regulares. Iluminación lateral para resaltar textura. Escala visible.]
> 
> ---
> 
> **CONDICIONES DE CRECIMIENTO:**
> 
> | Parámetro | Óptimo |
> |---|---|
> | Rango | Límites |
> | **Temperatura** | 20-22°C |
> | 10-30°C | No crece <5°C ni >35°C |
> | **Humedad relativa** | 95% |
> | 85-98% | Requiere alta humedad |
> | **pH superficie** | 5.5-6.5 |
> | 4.5-8.0 | Amplia tolerancia |
> | **Oxígeno** | Aerobio obligado |
> | — | Necesita O₂ |
> | **Luz** | Indiferente |
> | — | Crece con/sin luz |
> | **NaCl** | 0-3% |
> | 0-8% | Tolerante a sal moderada |
> | --- | **VELOCIDAD DE CRECIMIENTO:** |
> | Día | Estado en superficie de queso (12°C, 95% HR) |
> | 1-3 | Invisible (germinación de esporas) |
> | 4-6 | Primeros puntos blancos visibles |
> | 7-10 | Parches blancos que se expanden |
> | 11-14 | Cobertura casi completa |
> | 15-21 | Corteza blanca densa y uniforme |
> | \>21 | Puede tornarse grisácea si no se detiene |
> | --- | **METABOLISMO Y EFECTOS EN EL QUESO:** |
> | Actividad | Efecto |
> | Resultado Sensorial | **Consumo de ácido láctico** |
> | pH sube de 4.6 a 6.5-7.0 | Sabor menos ácido |
> | **Proteólisis** | Degradación de caseínas desde exterior |
> | Textura cremosa bajo corteza | **Producción de NH₃** |
> | Aumento adicional de pH | Aroma amoniacal si excesivo |
> | **Lipólisis** | Liberación de ácidos grasos |
> | Aroma fúngico, "a champiñón" | **Producción de metilcetonas** |
> | Compuestos aromáticos | Notas características |
> ``` PROGRESIÓN DE TEXTURA EN QUESO TIPO CAMEMBERT
> 
> Día 1 (fresco): [FIRME UNIFORME EN TODO EL QUESO] ████████████████████████████
> 
> Día 14: [corteza] [cremoso] [firme] [cremoso] [corteza] ██░░░░░░████████████░░░░░░██
> 
> Día 21: [corteza] [cremoso---------------cremoso] [corteza] ██░░░░░░░░░░░░░░░░░░░░░░░░██
> 
> Día 30+ (maduro): [corteza] [líquido----------------líquido] [corteza] ██~~~~~~~~~~~~~~~~~~~~~~~~██
> 
> █ = corteza con moho ░ = pasta cremosa (proteólisis) ~ = pasta casi líquida (proteólisis avanzada) ```
> 
> ---
> 
> **PRODUCTOS DONDE SE USA:**
> 
> | Queso | País | Características |
> |---|---|---|
> | **Camembert** | Francia | Disco de 250g, corteza florida blanca |
> | **Brie** | Francia | Disco grande y plano, similar a Camembert |
> | **Coulommiers** | Francia | Intermedio entre Camembert y Brie |
> | **Saint-Marcellin** | Francia | Pequeño, muy cremoso |
> | **Robiola** | Italia | Pequeño, a veces con corteza blanca |
> | **Quesos artesanales** | Mundial | Cualquier queso de corteza florida |
---

### 3.3 *Penicillium roqueforti*: El Moho Azul Interior

> [!abstract]- 🔬 PERFIL COMPLETO: *Penicillium roqueforti*
> 
> **Identificación:**
> 
> | Campo | Valor | **Nombre científico** |
> |---|---|---|
> | *Penicillium roqueforti* Thom | **Nombre común** | "Moho azul", "moho del Roquefort" |
> | **Origen** | Cuevas naturales de Roquefort-sur-Soulzon, Francia | --- |
> | **MORFOLOGÍA:** | Característica | Descripción |
> | **Colonia joven** | Verde-azulada desde el inicio | **Colonia madura** |
> | Verde oscuro a azul-verdoso intenso | **Textura** | Granulosa, polvorosa (esporas abundantes) |
> | **Reverso** | Incoloro a marrón pálido | **Esporas** |
> | Verde-azuladas, muy abundantes | **Olor** | Intenso, picante, característico |
> [IMAGEN: Corte transversal de queso azul tipo Roquefort mostrando vetas verde-azuladas de Penicillium roqueforti distribuidas por el interior. La pasta es blanca-cremosa con las venas de moho claramente visibles. Iluminación que resalte el contraste.]
> 
> ---
> 
> **CONDICIONES DE CRECIMIENTO:**
> 
> | Parámetro | Óptimo | Rango | Notas | **Temperatura** |
> |---|---|---|---|---|
> | 20-25°C | 5-35°C | Crece bien a temperaturas de cava (10-12°C) | **Humedad** | 95% |
> | 85-98% | Alta humedad necesaria | **Oxígeno** | **CRÍTICO** | — |
> | Aerobio obligado, necesita canales de aire | **pH** | 5.5-6.0 | 4.0-7.0 | Tolerante a acidez |
> | **NaCl** | 2-4% | 0-10% | Muy tolerante a sal | **Ambiente** |
> | Microaerófilo | — | Crece en interior si hay O₂ | --- | **DIFERENCIA CRÍTICA CON P. CAMEMBERTI:** |
> | Aspecto | *P. camemberti* | *P. roqueforti* | **Ubicación** | SUPERFICIE |
> | INTERIOR | **Color** | Blanco | Verde-azul | **Cómo llega O₂** |
> | Aire ambiente | Perforaciones (pinchado) | **Textura colonia** | Aterciopelada | Polvorosa |
> | **Intensidad aromática** | Moderada | MUY ALTA | **Productos típicos** | Brie, Camembert |
> | Roquefort, Gorgonzola, Stilton | --- | **EL PINCHADO: Clave para Quesos Azules** | > [!warning] Sin Oxígeno No Hay Azul | > |
> > *P. roqueforti* es **aerobio obligado**: no puede crecer sin oxígeno. El interior del queso es anaeróbico. Por lo tanto, para que el moho crezca dentro del queso, **debe perforarse** para crear canales de aire.
> 
> ``` TÉCNICA DE PINCHADO PARA QUESOS AZULES
> 
> ```
> | Vista lateral                Vista superior (patrón de pinchado) | ══════════════              ●   ●   ●   ●   ● | │ ○   ○   ○ │               ●   ●   ●   ●   ● |
> |---|---|---|
> | │     ○     │               ●   ●   ●   ●   ● | │ ○   ○   ○ │               ●   ●   ●   ●   ● | │     ○     │               ●   ●   ●   ●   ● |
> | ══════════════ | ○ = perforación (aguja de acero inoxidable) | Espaciado típico: 2-3 cm entre perforaciones |
> | Profundidad: atravesar completamente o casi | Momento: 2-4 semanas después de fabricación | Frecuencia: puede repetirse si desarrollo insuficiente |
> ```
> 
> ```
> 
> ---
> 
> **METABOLISMO Y EFECTOS:**
> 
> | Actividad | Resultado |
> |---|---|
> | **Lipólisis intensa** | Ácidos grasos libres → sabor picante |
> | **Producción de metilcetonas** | 2-heptanona, 2-nonanona → aroma "azul" característico |
> | **Proteólisis** | Textura cremosa en zonas cercanas a venas |
> | **Producción de ácidos grasos volátiles** | Intensidad aromática |
> | > [!tip] El Sabor "Picante" de los Quesos Azules | > |
> | > El sabor intenso y "picante" de los quesos azules se debe principalmente a: | > |
> | > -   **Ácidos grasos libres** (especialmente cadena corta) | > -   **Metilcetonas** (producidas por β-oxidación de ácidos grasos) |
> > -   El balance entre estos determina el perfil: más ácidos grasos = más "jabonoso"; más metilcetonas = más "azul/fúngico"
> 
> ---
> 
> **PRODUCTOS DONDE SE USA:**
> 
> | Queso | País | Características |
> |---|---|---|
> | **Roquefort** | Francia | Leche de oveja, cuevas naturales, DOP |
> | **Gorgonzola** | Italia | Leche de vaca, cremoso o firme |
> | **Stilton** | Inglaterra | Leche de vaca, cilíndrico |
> | **Cabrales** | España | Mezcla de leches, muy intenso |
> | **Danish Blue** | Dinamarca | Leche de vaca, producción industrial |
> | **Queso azul artesanal** | Mundial | Cualquier queso con venas azules |
---

### 3.4 Comparación Directa: *P. camemberti* vs *P. roqueforti*

> [!abstract]- 📊 Tabla Comparativa de los Dos Penicillium Queseros
> 
> | Característica | *P. camemberti* | *P. roqueforti* |
> |---|---|---|
> | **Color** | Blanco (grisáceo al madurar) | Verde-azul |
> | **Ubicación en queso** | Superficie externa | Interior |
> | **Tipo de corteza** | "Florida" (florecida) | No forma corteza |
> | **Acceso al oxígeno** | Directo (ambiente) | Requiere pinchado |
> | **Textura de colonia** | Aterciopelada, densa | Polvorosa, granular |
> | **Velocidad crecimiento** | Moderada | Moderada-rápida |
> | **Intensidad proteólisis** | Moderada-alta | Moderada |
> | **Intensidad lipólisis** | Moderada | MUY ALTA |
> | **Sabor conferido** | Fúngico, champiñón | Picante, intenso |
> | **Temperatura óptima** | 20-22°C | 20-25°C |
> | **Tolerancia a sal** | Moderada (0-8%) | Alta (0-10%) |
> | **Producción de esporas** | Moderada | MUY ALTA |
> | **Dispersión de esporas** | Media | Alta (cuidado contaminación) |
> | **Queso emblemático** | Camembert | Roquefort |
> | **Disponibilidad comercial** | Alta | Alta |
> | **Aislamiento de fuente natural** | Posible | Posible |
### 3.5 Otros *Penicillium* de Interés en Quesería

> [!abstract]- 🔬 Especies Secundarias del Género Penicillium
> 
> Además de las dos especies principales, existen otras que pueden encontrarse en quesos o usarse intencionalmente:
> 
> ---
> 
> **PENICILLIUM NALGIOVENSE**
> 
> | Campo | Valor |
> |---|---|
> | **Uso principal** | Embutidos curados (salami, etc.) |
> | **En quesería** | Ocasionalmente en cortezas de quesos duros |
> | **Color** | Blanco-grisáceo |
> | **Característica** | Forma cortezas más secas y compactas |
> | **Relevancia** | Baja para quesería artesanal |
> | --- | **PENICILLIUM COMMUNE** |
> | Campo | Valor |
> | **Naturaleza** | Contaminante común, NO deseable |
> | **Color** | Verde-grisáceo, similar a P. roqueforti |
> | **Problema** | Puede producir micotoxinas (ácido ciclopiazónico) |
> | **Distinción** | Difícil de distinguir visualmente |
> | **Acción** | Si aparece espontáneamente: precaución |
> | > [!danger] Mohos Contaminantes vs Mohos Deseados | > |
> > En un escenario de autosuficiencia, pueden aparecer mohos "silvestres" en los quesos. La regla general:
> > 
> | > -   **Moho que USTED inoculó intencionalmente** → Generalmente seguro | > -   **Moho que apareció espontáneamente** → Tratar con precaución |
> |---|---|
> | > -   **Moho de color inusual (negro, naranja brillante, rosa)** → Descartar | > -   **Moho con olor desagradable (químico, a amoníaco intenso)** → Descartar |
> | --- | **PENICILLIUM GLAUCUM** (histórico) |
> | Campo | Valor |
> | **Relevancia histórica** | Nombre antiguo usado para varios Penicillium azules |
> | **Actualmente** | No es una especie válida; era un grupo de especies |
> | **En textos antiguos** | Puede encontrarse este nombre en recetas históricas |
> | **Interpretación** | Generalmente se refiere a P. roqueforti |
---

### 3.6 Fuentes de Obtención de *Penicillium* para Autosuficiencia

> [!warning] SECCIÓN CRÍTICA PARA ESCENARIO POST-COLAPSO
> 
> Cuando los cultivos comerciales liofilizados se agoten, será necesario obtener estos mohos de fuentes alternativas. Esta sección detalla métodos de obtención y propagación autosuficiente.

#### 3.6.1 Fuentes Comerciales (Pre-Colapso / Stockeo)

> [!abstract]- 🛒 Proveedores y Formatos Comerciales
> 
> **FORMATOS DISPONIBLES:**
> 
> | Formato | Descripción | Vida Útil |
> |---|---|---|
> | Stockeo | **Liofilizado (polvo)** | Esporas secas en polvo |
> | 1-2 años (congelado: más) | ⭐⭐⭐⭐⭐ Ideal | **Líquido concentrado** |
> | Suspensión de esporas | 3-6 meses refrigerado | ⭐⭐⭐ Aceptable |
> | **En sal** | Esporas mezcladas con sal | 6-12 meses |
> | ⭐⭐⭐⭐ Bueno | **PROVEEDORES INTERNACIONALES:** | Proveedor |
> | País | Productos | Envío a Ecuador |
> | **Danisco/Chr. Hansen** | Dinamarca | Todos los cultivos |
> | Via distribuidores | **Biena** | España |
> | Amplia gama | Posible | **The Cheesemaker** |
> | USA | Pequeñas cantidades | Sí |
> | **Moorlands Cheesemakers** | UK | Cultivos artesanales |
> | Posible | **Fromagex** | Canadá |
> | Amplia gama | Posible | **RECOMENDACIÓN DE STOCKEO:** |
> | > [!tip] Estrategia de Stockeo de Mohos | > | > Para máxima resiliencia, stockear: |
> | > | > -   5-10 sobres de *P. camemberti* liofilizado | > -   5-10 sobres de *P. roqueforti* liofilizado |
> | > -   Almacenar en **congelador** (vida útil: 3-5 años) | > -   Rotar stock: usar el más antiguo, reponer | > -   **Aprender a propagar ANTES del colapso** |
#### 3.6.2 Fuentes Naturales: Aislamiento desde Quesos Comerciales

> [!abstract]- 🧀 PROTOCOLO: Aislamiento de Mohos desde Queso Comercial
> 
> **Código:** AIS-NTA-6.7.0c-001
> 
> **Principio:** Los quesos comerciales de calidad contienen mohos vivos que pueden aislarse y propagarse.
> 
> ---
> 
> **PARA *P. camemberti*:**
> 
> **Fuente:** Camembert o Brie de calidad, con corteza blanca viva
> 
> **Selección del queso:**
> 
> -   Corteza blanca, aterciopelada, uniforme
> -   No grisácea ni agrietada
> -   El queso debe estar fresco (no pasado)
> -   Evitar quesos muy procesados (corteza puede estar muerta)
> 
> **Procedimiento:**
> 
> 1.  **Preparar medio de cultivo:**
>     -   Opción A: Leche pasteurizada + agar (2%)
>     -   Opción B: Papa-dextrosa-agar (PDA) si disponible
>     -   Opción C: Solo leche pasteurizada en frasco
> 2.  **Tomar muestra:**
>     -   Con cuchillo limpio/flameado, cortar pequeño trozo de corteza (0.5cm²)
>     -   El trozo debe incluir el micelio blanco visible
> 3.  **Inocular:**
>     -   Colocar el trozo sobre/en el medio de cultivo
>     -   Tapar sin sellar completamente (necesita O₂)
> 4.  **Incubar:**
>     -   Temperatura: 20-25°C
>     -   Humedad: alta (tapar parcialmente)
>     -   Tiempo: 5-10 días
> 5.  **Evaluar crecimiento:**
>     -   ✅ Éxito: Micelio blanco se expande desde el trozo
>     -   ❌ Fallo: No hay crecimiento, o moho de otro color
> 6.  **Subcultivar:**
>     -   Una vez hay crecimiento abundante, transferir a nuevo medio
>     -   Repetir 2-3 veces para "purificar"
> 
> ---
> 
> **PARA *P. roqueforti*:**
> 
> **Fuente:** Roquefort, Gorgonzola, Stilton, o cualquier queso azul de calidad
> 
> **Selección del queso:**
> 
> -   Venas azul-verdosas intensas y visibles
> -   El queso debe estar en su punto (no muy viejo ni muy joven)
> -   Las venas deben verse "activas" (color intenso)
> 
> **Procedimiento:**
> 
> 1.  **Tomar muestra:**
>     -   Con instrumento estéril, extraer pequeña porción de las VENAS azules
>     -   Incluir principalmente el moho azul, no solo pasta blanca
> 2.  **Preparar suspensión de esporas:**
>     -   Colocar muestra en pequeña cantidad de agua estéril (10mL)
>     -   Agitar/macerar suavemente
>     -   Las esporas se suspenderán en el agua
> 3.  **Inocular:**
>     -   Unas gotas de la suspensión sobre medio de cultivo
>     -   O directamente el trozo sólido
> 4.  **Incubar:**
>     -   20-25°C, 7-14 días
>     -   Debería verse crecimiento verde-azulado
> 5.  **Verificar:**
>     -   Color verde-azul característico
>     -   Textura polvorosa (muchas esporas)
>     -   Olor característico (no desagradable)
> 
> ---
> 
> **DIAGRAMA DEL PROCESO:**
> 
> ``` AISLAMIENTO DE MOHOS DESDE QUESO COMERCIAL
> 
> QUESO FUENTE CULTIVO MADRE ┌─────────┐ ┌─────────┐ │ ▓▓▓▓▓▓▓ │ Corteza/venas │ ░░░░░░░ │ Micelio puro │ ░░░░░░░ │ ──────────────► │ ░░░░░░░ │ propagable │ ░░░░░░░ │ Transferir │ ░░░░░░░ │ └─────────┘ pequeña porción └─────────┘ │ │ │ │ ▼ ▼ ┌─────────┐ ┌─────────┐ │INCUBACIÓN │PROPAGACIÓN│ │20-25°C │ │sucesiva │ │7-14 días│ │ │ └─────────┘ └─────────┘ ```
> 
> [IMAGEN: Secuencia fotográfica de 4 pasos mostrando el proceso de aislamiento de Penicillium desde queso comercial: 1) Queso Camembert con corteza blanca, 2) Extracción de pequeña muestra de corteza con cuchillo estéril, 3) Colocación en placa con medio de cultivo, 4) Crecimiento del micelio blanco después de 10 días. Formato de manual técnico con flechas de progresión.]

#### 3.6.3 Propagación y Mantenimiento de Cultivos de Mohos

> [!abstract]- 🔄 PROTOCOLO: Propagación de Mohos en Medio de Baja Tecnología
> 
> **Código:** PROP-NTA-6.7.0c-001
> 
> **Objetivo:** Mantener una colección viva de mohos queseros sin equipamiento de laboratorio.
> 
> ---
> 
> **MEDIO DE CULTIVO CASERO #1: Agar de Leche**
> 
> | Ingrediente | Cantidad | Función |
> |---|---|---|
> | Leche entera | 200 mL | Nutrientes |
> | Agar-agar en polvo | 4 g (2%) | Gelificante |
> | Agua | 100 mL | Para disolver agar |
> | **Preparación:** | 1.  Disolver agar en agua, calentar hasta ebullición | 2.  Añadir leche fría, mezclar |
> | 3.  Verter en frascos pequeños (2-3 cm de profundidad) | 4.  Tapar con papel/tela (no hermético) | 5.  Esterilizar: hervir los frascos 20 min en baño maría |
> | 6.  Enfriar hasta solidificar | 7.  Usar dentro de 1 semana (refrigerar mientras) | --- |
> | **MEDIO DE CULTIVO CASERO #2: Pan Humedecido (Emergencia)** | Material | Preparación |
> | Pan blanco | Cortar en cubos de 2cm | Agua |
> | Humedecer ligeramente | Recipiente | Frasco con tapa suelta |
> > [!warning] El medio de pan es menos selectivo y puede contaminarse con otros mohos. Usar solo como último recurso.
> 
> ---
> 
> **CICLO DE PROPAGACIÓN:**
> 
> ``` CICLO DE MANTENIMIENTO DE MOHOS
> 
> ```
>    ┌──────────────────────────────────────────┐
>    │                                          │
>    ▼                                          │
> ```
> 
> ┌───────┐ ┌───────┐ ┌───────┐ ┌──────┴┐ │CULTIVO│───►│CRECI- │───►│COSECHA│───►│NUEVO │ │MADRE │ │MIENTO │ │ESPORAS│ │CULTIVO│ │ │ │7-14 d │ │ │ │ │ └───────┘ └───────┘ └───────┘ └───────┘ │ ▼ ┌──────────┐ │ALMACENA- │ │MIENTO │ │(respaldo)│ └──────────┘
> 
> Frecuencia: cada 2-4 semanas Respaldo: mantener siempre 2-3 cultivos paralelos ```
> 
> ---
> 
> **ALMACENAMIENTO DE ESPORAS:**
> 
> Método
> 
> | Procedimiento | Vida Útil |
> |---|---|
> | Complejidad | **Refrigeración** |
> | Cultivo en agar a 4°C | 2-3 meses |
> | ⭐ Fácil | **Esporas secas** |
> | Raspar esporas, secar, guardar en frasco | 6-12 meses |
> | ⭐⭐ Media | **Congelación** |
> | Suspensión de esporas en glicerol 10%, congelar | 1-3 años |
> | ⭐⭐⭐ Difícil | **Liofilización** |
> | Requiere equipo especial | 5-10 años |
> | ⭐⭐⭐⭐⭐ Lab | **MÉTODO RECOMENDADO PARA AUTOSUFICIENCIA: Esporas Secas** |
> | 8.  Dejar que el cultivo madure completamente (abundantes esporas) | 9.  Con espátula/cuchillo estéril, raspar las esporas (polvo) |
> | 10.  Colocar en papel limpio, dejar secar 24-48h en lugar fresco y seco | 11.  Transferir a frasco pequeño de vidrio, hermético |
> | 12.  Añadir pequeña cantidad de arroz crudo (absorbe humedad) | 13.  Etiquetar: especie, fecha, fuente |
> | 14.  Almacenar en lugar fresco, oscuro, seco | 15.  Para reactivar: suspender en agua estéril, inocular medio fresco |
---

## 🍞 4.0 GEOTRICHUM CANDIDUM: La Levadura-Moho

### 4.1 Naturaleza Única de *Geotrichum*

> [!info] Un Organismo en la Frontera
> 
> *Geotrichum candidum* es un hongo peculiar que comparte características de **mohos** y **levaduras**. Taxonómicamente es un hongo filamentoso, pero puede crecer también en forma de levadura. En quesería, es uno de los microorganismos más importantes y subestimados.

```mermaid
graph TB
    subgraph "POSICIÓN TAXONÓMICA DE GEOTRICHUM"
        R["🍄 Reino FUNGI"]
        R --> D["División Ascomycota"]
        D --> C["Clase Saccharomycetes"]
        C --> O["Orden Saccharomycetales"]
        O --> F["Familia Dipodascaceae"]
        F --> G["Género Geotrichum"]
        G --> E["Especie G. candidum"]
    end

    subgraph "CARACTERÍSTICAS DUALES"
        M["Crece como MOHO<br/>(hifas filamentosas)"]
        L["Crece como LEVADURA<br/>(células individuales)"]
        E --> M
        E --> L
    end
```

---

### 4.2 Perfil Completo de *Geotrichum candidum*

> [!abstract]- 🔬 PERFIL COMPLETO: *Geotrichum candidum*
> 
> **Identificación:**
> 
> | Campo | Valor |
> |---|---|
> | **Nombre científico** | *Geotrichum candidum* Link |
> | **Sinónimos** | *Galactomyces candidus* (teleomorfo) |
> | **Nombres comunes** | "Geotricum", "levadura del queso" |
> | **Hábitat natural** | Suelo, leche cruda, vegetales, ambiente de quesería |
> | --- | **MORFOLOGÍA:** |
> | Característica | Descripción |
> | **Colonia en agar** | Blanca a crema, plana, mate o ligeramente brillante |
> | **Textura** | Yesosa, cerosa, o ligeramente vellosa |
> | **Bordes** | Irregulares, con extensiones filamentosas |
> | **Hifas** | Septadas, se fragmentan en artroconidios |
> | **Artroconidios** | Células rectangulares formadas por fragmentación de hifas |
> | **Olor** | Levemente fúngico, agradable |
> [IMAGEN: Colonia de Geotrichum candidum en placa de agar, mostrando apariencia blanca-cremosa con textura yesosa y bordes irregulares. Comparar con colonia de Penicillium camemberti al lado para mostrar diferencia de textura (G. candidum más plana y mate vs P. camemberti aterciopelada).]
> 
> ---
> 
> **CONDICIONES DE CRECIMIENTO:**
> 
> | Parámetro | Óptimo | Rango |
> |---|---|---|
> | Notas | **Temperatura** | 25°C |
> | 10-35°C | Crece bien a T° de cava | **pH** |
> | 5.0-6.0 | 3.0-8.0 | Muy amplio rango |
> | **Humedad** | 95% | 85-99% |
> | Alta humedad | **NaCl** | 0-2% |
> | 0-5% | Moderada tolerancia | **Oxígeno** |
> | Aerobio | — | Superficie del queso |
> | **Aw mínima** | 0.90 | — |
> | Requiere alta actividad de agua | --- | **VELOCIDAD DE CRECIMIENTO:** |
> *G. candidum* crece **MÁS RÁPIDO** que *Penicillium*, lo cual es clave para su función:
> 
> | Organismo | Tiempo para cobertura visible |
> |---|---|
> | En condiciones de cava (12°C) | *G. candidum* |
> | 2-4 días | 4-7 días |
> | *P. camemberti* | 5-8 días |
> | 8-14 días | *Brevibacterium* |
> | 7-14 días | 14-21 días |
> | --- | **FUNCIONES EN EL QUESO:** |
> | > [!tip] El "Preparador del Terreno" | > |
> > *G. candidum* se llama a menudo el "preparador del terreno" porque sus acciones **facilitan** el crecimiento posterior de otros microorganismos.
> 
> | Función | Mecanismo | Beneficio |
> |---|---|---|
> | **Desacidificación de superficie** | Metaboliza ácido láctico | Sube pH de 4.6 a 5.5-6.0 |
> | **Preparar para *P. camemberti*** | El pH elevado favorece al Penicillium | Mejor desarrollo de corteza florida |
> | **Preparar para bacterias** | Crea pH favorable para corineformes | Esencial para corteza lavada |
> | **Lipólisis moderada** | Libera ácidos grasos | Precursores de aroma |
> | **Proteólisis superficial** | Degrada caseínas en superficie | Textura más cremosa |
> | **Estabilizar superficie** | Forma capa protectora | Evita grietas, resecamiento |
> ``` SUCESIÓN MICROBIANA EN SUPERFICIE DE QUESO
> 
> pH: 4.6 5.0 5.5 6.0+ │ │ │ │ Día 0 ▼ │ │ │ ════════════│═══════════│═══════════│════ G. candidum empieza │ │ │ │ │ Día 3-5 ▼ │ │ ════════════════════════│═══════════│════ G. candidum dominante │ │ pH sube │ │ │ │ Día 7-10 ▼ │ ════════════════════════════════════│════ P. camemberti empieza │ (favorecido por pH más alto) │ │ Día 14+ ▼ ════════════════════════════════════════ P. camemberti domina G. candidum reducido (competencia) Corteza florida blanca establecida ```
> 
> ---
> 
> **PRODUCTOS DONDE SE USA:**
> 
> | Queso/Estilo | Rol de *G. candidum* |
> |---|---|
> | **Camembert, Brie** | Preparador, junto con *P. camemberti* |
> | **Saint-Nectaire** | Componente importante de corteza |
> | **Reblochon** | Corteza característica |
> | **Quesos de corteza lavada** | Preparador esencial antes de bacterias |
> | **Quesos de cabra franceses** | Corteza arrugada característica |
> | **Muchos quesos artesanales** | Colonizador natural si hay leche cruda |
> | --- | **CARACTERÍSTICAS SENSORIALES QUE APORTA:** |
> | Característica | Descripción |
> | **Textura superficial** | Ligeramente rugosa, "piel de sapo" en algunos quesos |
> | **Aroma** | Levemente fúngico, a "cueva", terroso |
> | **Sabor** | Contribuye a complejidad, notas terrosas |
> | **Apariencia** | Puede verse como capa blanca-crema antes del Penicillium |
> | **Corteza final** | Ayuda a formar corteza uniforme, sin grietas |
---

### 4.3 *Geotrichum candidum*: El Puente hacia las Cortezas Lavadas

> [!info] Conexión Crítica
> 
> Sin *G. candidum*, los quesos de corteza lavada serían **casi imposibles** de producir. Las bacterias de superficie como *Brevibacterium linens* requieren pH >5.5 para crecer bien. *G. candidum* crea estas condiciones.

```mermaid
graph LR
    subgraph "SIN G. CANDIDUM"
        A1["Queso fresco<br/>pH 4.6"] --> B1["Brevibacterium<br/>NO crece bien<br/>(pH muy bajo)"]
        B1 --> C1["❌ Corteza lavada<br/>FALLIDA"]
    end

    subgraph "CON G. CANDIDUM"
        A2["Queso fresco<br/>pH 4.6"] --> B2["G. candidum<br/>coloniza<br/>sube pH a 5.5-6.0"]
        B2 --> C2["Brevibacterium<br/>coloniza sobre<br/>G. candidum"]
        C2 --> D2["✅ Corteza lavada<br/>EXITOSA"]
    end
```

---

### 4.4 Formas de *Geotrichum*: "Levure" vs "Moisissure"

> [!abstract]- 📊 Variedades Comerciales de *G. candidum*
> 
> En la industria quesera, *G. candidum* se comercializa en dos formas principales:
> 
> Tipo
> 
> | Nombre Comercial | Apariencia en Queso | Uso Principal |
> |---|---|---|
> | **Forma levaduriforme** | GEO (varios números) | Lisa, cremosa, brillante |
> | Quesos de corteza lavada | **Forma filamentosa** | GEO "moisissure" |
> | Rugosa, mate, "cerebriforme" | Quesos de cabra, tipo arrugado | **FORMA LEVADURIFORME ("Lisa"):** |
> -   Crece más como levadura
> -   Superficie del queso queda lisa
> -   Apariencia brillante o semi-brillante
> -   Ideal bajo corteza lavada
> -   Ideal bajo *P. camemberti*
> 
> **FORMA FILAMENTOSA ("Arrugada"):**
> 
> -   Crece más como moho
> -   Superficie desarrolla arrugas/pliegues
> -   Apariencia característica "cerebriforme"
> -   Típica de quesos de cabra franceses (Crottin, Valençay)
> -   La corteza arrugada es una característica deseada
> 
> [IMAGEN: Dos quesos de cabra lado a lado. Izquierda: queso con superficie lisa, brillante (forma levaduriforme de G. candidum). Derecha: queso con superficie arrugada, mate, con pliegues característicos (forma filamentosa de G. candidum). Ambos quesos pequeños, cilíndricos, típicos de estilo francés.]
> 
> ---
> 
> **SELECCIÓN SEGÚN OBJETIVO:**
> 
> | Queso Objetivo | Forma de G. candidum |
> |---|---|
> | Camembert, Brie | Levaduriforme (lisa) o ninguna |
> | Corteza lavada (Époisses, etc.) | Levaduriforme (lisa) |
> | Crottin, Valençay | Filamentosa (arrugada) |
> | Queso de cabra artesanal andino | Cualquiera según preferencia |
---

## 🍺 5.0 OTRAS LEVADURAS EN QUESERÍA

### 5.1 Panorama de Levaduras Queseras

> [!info] El Rol Subestimado de las Levaduras
> 
> Además de *Geotrichum*, otras levaduras "verdaderas" participan en la maduración del queso. A menudo pasan desapercibidas pero contribuyen significativamente al desarrollo del sabor y la preparación de la superficie.
> 
> [!abstract]- 🔬 Levaduras Comunes en Quesería
> 
> **DEBARYOMYCES HANSENII**
> 
> | Campo | Valor | **Nombre común** | "Levadura del queso" | **Hábitat** |
> |---|---|---|---|---|
> | Salmueras, superficies de queso, ambiente de cava | **Tolerancia a sal** | MUY ALTA (hasta 24% NaCl) | **Color de colonia** | Crema a beige |
> | **Función principal** | Desacidificación, tolerancia a sal | **Productos** | Casi todos los quesos de corteza | **Características:** |
> -   Extremadamente tolerante a sal (puede crecer en salmuera concentrada)
> -   Desacidifica superficie consumiendo ácido láctico
> -   Produce compuestos aromáticos (alcoholes, ésteres)
> -   Frecuentemente co-existe con *G. candidum*
> -   Difícil de obtener como cultivo puro; generalmente se establece naturalmente
> 
> ---
> 
> **KLUYVEROMYCES LACTIS / K. MARXIANUS**
> 
> Campo
> 
> | Valor | **Nombre común** | "Levadura de la lactosa" | **Característica especial** |
> |---|---|---|---|
> | Fermenta LACTOSA directamente | **Hábitat** | Leche, suero, productos lácteos | **Uso en quesería** |
> | Contribuye a aromas, desacidificación | **Otros usos** | Producción de enzimas industriales | **Características:** |
> -   Una de las pocas levaduras que fermenta lactosa
> -   Produce etanol y compuestos aromáticos
> -   Presente naturalmente en leche cruda
> -   Importante en quesos de leche cruda
> 
> ---
> 
> **YARROWIA LIPOLYTICA**
> 
> | Campo | Valor |
> |---|---|
> | **Característica especial** | Altamente lipolítica |
> | **Función** | Degradación de grasas |
> | **Presencia** | Quesos grasos, superficies de queso |
> | **Beneficio** | Desarrollo de sabor |
> | **Riesgo** | Exceso puede causar rancidez |
> | --- | **CANDIDA** spp. (varias especies) |
> | Campo | Valor |
> | **Especies comunes** | *C. zeylanoides*, *C. intermedia*, *C. rugosa* |
> | **Presencia** | Superficies de queso, ambientes de cava |
> | **Función** | Variable, contribuyen a flora nativa |
> | **Nota** | NO confundir con *C. albicans* (patógena humana) |
> | > [!warning] Candida en Quesería | > |
> > Las especies de *Candida* que aparecen en queso son **diferentes** de *Candida albicans*, que causa infecciones en humanos. Las Candida queseras son generalmente seguras, pero si aparecen espontáneamente, verificar que no hay olores o apariencias anómalas.

---

### 5.2 Tabla Comparativa de Levaduras

> [!abstract]- 📊 Comparación de Levaduras Queseras
> 
> Levadura
> 
> | Desacidifica | Tolera Sal | Lipólisis |
> |---|---|---|
> | Proteólisis | Importancia | *G. candidum* |
> | ✅✅✅ | ✅ | ✅✅ |
> | ✅✅ | ⭐⭐⭐⭐⭐ Crítica | *D. hansenii* |
> | ✅✅ | ✅✅✅ | ✅ |
> | ✅ | ⭐⭐⭐⭐ Muy alta | *K. lactis* |
> | ✅✅ | ✅ | ✅ |
> | ✅ | ⭐⭐⭐ Alta | *Y. lipolytica* |
> | ✅ | ✅ | ✅✅✅ |
> | ✅ | ⭐⭐ Moderada | *Candida* spp. |
> | ✅ | Variable | Variable |
> | Variable | ⭐⭐ Moderada | **Para Autosuficiencia:** |
> | Prioridad | Organismo | Razón |
> | 1 | *G. candidum* | Imprescindible para muchos estilos |
> | 2 | *D. hansenii* | Aparece naturalmente en ambiente de quesería |
> | 3 | Otras levaduras | Generalmente colonización espontánea |
---

### 5.3 Obtención de Levaduras para Autosuficiencia

> [!abstract]- 🔧 Fuentes de *Geotrichum* y Otras Levaduras
> 
> **FUENTES DE *G. CANDIDUM*:**
> 
> Fuente
> 
> | Método de Obtención | Viabilidad |
> |---|---|
> | **Cultivos comerciales** | Compra directa (liofilizado o líquido) |
> | ⭐⭐⭐⭐⭐ Mejor | **Queso de corteza arrugada** |
> | Aislar de superficie de queso de cabra francés | ⭐⭐⭐⭐ Muy buena |
> | **Queso Camembert** | A veces presente bajo *P. camemberti* |
> | ⭐⭐⭐ Buena | **Leche cruda** |
> | Está naturalmente presente, se enriquece al fermentar | ⭐⭐⭐⭐ Buena |
> | **Ambiente de quesería** | Si ya has hecho quesos, el ambiente lo tendrá |
> | ⭐⭐⭐⭐ Buena | **PARA *D. HANSENII*:** |
> | Fuente | Método |
> | **Salmuera de quesería** | Después de usar salmuera varias veces, está colonizada |
> | **Superficie de queso salado** | Aislar de quesos salados en cava |
> | **Ambiente de cava** | Coloniza naturalmente si la cava está "activa" |
> | > [!tip] La Cava como Ecosistema | > |
> > Una vez que una cava de maduración se ha usado durante varios meses, desarrolla un **ecosistema propio** de levaduras y bacterias. Los nuevos quesos se benefician de esta microbiota residente. Por eso las cavas antiguas son tan valoradas: tienen una flora microbiana compleja y balanceada que es imposible de replicar artificialmente.
> 
> ---
> 
> **PROTOCOLO BÁSICO DE AISLAMIENTO DE LEVADURAS:**
> 
> 1.  **Fuente:** Superficie de queso con colonización visible (blanca-crema)
>     
> 2.  **Tomar muestra:** Raspado superficial con instrumento estéril
>     
> 3.  **Suspender:** En agua estéril (10 mL)
>     
> 4.  **Sembrar:** En agar de leche o agar de extracto de malta
>     
> 5.  **Incubar:** 25°C, 3-7 días
>     
> 6.  **Identificar:** Colonias redondas, brillantes, cremosas (vs mohos que son filamentosos)
>     
> 7.  **Subcultivar:** Seleccionar colonias de levadura, transferir a nuevo medio
>     
> 
> > [!warning] Dificultad de Identificación
> > 
> > Sin microscopio y técnicas de laboratorio, es difícil identificar con certeza qué especie de levadura has aislado. Sin embargo, si la fuente es un queso de buena calidad, las levaduras probablemente serán beneficiosas.

## 🧪 6.0 BACTERIAS DE SUPERFICIE: Los Arquitectos de las Cortezas Lavadas

### 6.1 Introducción a las Cortezas Lavadas

> [!quote] El Arte del Lavado
> 
> *"Los quesos de corteza lavada representan la cumbre de la complejidad microbiana en quesería. Su aroma penetrante —que puede ir desde 'pies sudados' hasta 'carne curada'— es el resultado de una orquesta de bacterias trabajando sobre la superficie del queso, alimentadas por el ritual del lavado."*

Los quesos de corteza lavada (*washed-rind cheeses* o *smear-ripened cheeses*) incluyen algunos de los quesos más aromáticos y complejos del mundo:

Queso

País

Características

**Époisses**

Francia

"El rey de los quesos" según Brillat-Savarin

**Munster**

Francia/Alemania

Aroma intenso, pasta suave

**Taleggio**

Italia

Corteza rosada-naranja

**Limburger**

Bélgica/Alemania

Extremadamente aromático

**Reblochon**

Francia

Corteza lavada suave

**Pont-l'Évêque**

Francia

Corteza dorada-naranja

> [!info] ¿Qué es el "Lavado"?
> 
> El **lavado** consiste en frotar periódicamente la superficie del queso con una solución salina (salmuera), a veces enriquecida con:
> 
> -   Alcohol (vino, cerveza, sidra, aguardiente)
> -   Cultivos bacterianos
> -   Colorantes naturales (achiote para color naranja)
> 
> Este lavado:
> 
> 1.  Mantiene la superficie húmeda
> 2.  Distribuye microorganismos por toda la superficie
> 3.  Controla el crecimiento de mohos no deseados
> 4.  Alimenta a las bacterias de superficie

---

### 6.2 *Brevibacterium linens*: La Bacteria Naranja

> [!abstract]- 🔬 PERFIL COMPLETO: *Brevibacterium linens*
> 
> **Identificación:**
> 
> | Campo | Valor |
> |---|---|
> | **Nombre científico** | *Brevibacterium linens* (Wolff) Breed |
> | **Nombres comunes** | "Bacteria naranja", "bacteria del lavado" |
> | **Grupo** | Bacterias corineformes |
> | **Característica distintiva** | Produce pigmentos naranja-rojizos |
> | --- | **TAXONOMÍA:** |
> | Nivel | Clasificación |
> | Reino | Bacteria |
> | Filo | Actinobacteria |
> | Clase | Actinobacteria |
> | Orden | Micrococcales |
> | Familia | Brevibacteriaceae |
> | Género | *Brevibacterium* |
> | Especie | *linens* |
> | --- | **MORFOLOGÍA:** |
> | Característica | Descripción |
> | **Forma** | Bacilos cortos, a veces cocoides |
> | **Tamaño** | 0.6-1.0 × 1.5-4.0 μm |
> | **Agrupación** | Individual, pares, o agrupaciones irregulares |
> | **Gram** | Positivas (pero pueden decolorarse) |
> | **Movilidad** | No móviles |
> | **Esporas** | No forman esporas |
> | **Color de colonia** | Naranja a rojo-naranja (pigmento) |
> [IMAGEN: Placa de Petri con colonias de Brevibacterium linens mostrando el característico color naranja-rojizo. Las colonias son pequeñas, redondas, convexas, con bordes lisos. Incluir regla para escala.]
> 
> ---
> 
> **CONDICIONES DE CRECIMIENTO:**
> 
> | Parámetro | Óptimo |
> |---|---|
> | Rango | Notas |
> | **Temperatura** | 20-25°C |
> | 10-35°C | Crece a T° de cava |
> | **pH** | 6.5-7.5 |
> | 5.5-9.5 | **NO crece bien a pH <5.5** |
> | **NaCl** | 4-8% |
> | 0-15% | MUY halotolerante |
> | **Oxígeno** | Aerobio obligado |
> | — | Solo superficie |
> | **Humedad** | 95%+ |
> | 90-99% | Requiere alta humedad |
> | > [!warning] Requisito de pH Elevado | > |
> > *B. linens* **NO puede colonizar** un queso fresco directamente (pH ~4.6). Necesita que primero las levaduras (*G. candidum*, *D. hansenii*) eleven el pH a >5.5. Por eso la sucesión microbiana es crítica.
> 
> ---
> 
> **METABOLISMO Y PRODUCTOS:**
> 
> | Actividad | Producto |
> |---|---|
> | Efecto Sensorial | **Proteólisis intensa** |
> | Aminoácidos libres | Sabor intenso, umami |
> | **Producción de sulfurados** | Metanotiol, dimetil sulfuro |
> | Aroma a "pies", "ajo", "col" | **Producción de pigmentos** |
> | Carotenoides | Color naranja-rojizo |
> | **Producción de aminas** | Putrescina, cadaverina |
> | Aroma intenso (desagradable en exceso) | **Lipólisis** |
> | Ácidos grasos libres | Contribuye a complejidad |
> | --- | **EL OLOR CARACTERÍSTICO:** |
> | > [!tip] ¿Por Qué Huelen Tan Fuerte? | > |
> > El aroma característico de los quesos de corteza lavada —frecuentemente comparado con "pies sudados", "calcetines", o "vestuarios"— se debe a los **compuestos azufrados volátiles**, especialmente el **metanotiol (CH₃SH)**.
> > 
> > *B. linens* produce metanotiol a partir del aminoácido **metionina**:
> > 
> > `METIONINA (aminoácido azufrado) ↓ [metionina γ-liasa] METANOTIOL (CH₃SH) + α-cetobutirato + NH₃ ↓ AROMA INTENSO "SULFUROSO"`
> | > | > El mismo compuesto está presente en: |
> |---|---|
> | > | > -   Sudor humano (bacterias de la piel son similares) |
> | > -   Ajo, cebolla | > -   Algunos vegetales fermentados |
> | --- | **PRODUCCIÓN DE PIGMENTO:** |
> El color naranja-rojizo de las cortezas lavadas proviene de **pigmentos carotenoides** producidos por *B. linens*:
> 
> | Pigmento | Color |
> |---|---|
> | Notas | **Isorenierateno** |
> | Naranja-rojo | Principal en *B. linens* |
> | **β-caroteno** | Naranja |
> | Menor cantidad | **Otros carotenoides** |
> | Variable | Depende de cepa |
> | > [!info] Color Natural vs Añadido | > |
> > Algunos quesos comerciales usan **achiote (annatto)** para intensificar el color naranja. En producción artesanal, el color puede ser más pálido pero es completamente natural.
> 
> ---
> 
> **ROL EN EL QUESO:**
> 
> `mermaid graph TB subgraph "DESARROLLO DE CORTEZA LAVADA" A["Queso fresco<br/>pH 4.6"] --> B["Levaduras colonizan<br/>(G. candidum, D. hansenii)<br/>pH sube a 5.5-6.0"] B --> C["B. linens coloniza<br/>sobre capa de levaduras"] C --> D["Lavados periódicos<br/>distribuyen bacterias"] D --> E["Corteza naranja<br/>aroma desarrollado"] end`
> 
> ---
> 
> **DATO CURIOSO: La Conexión con el Olor Corporal**
> 
> > [!quote] Primos Bacterianos
> > 
> > *Brevibacterium linens* está estrechamente relacionado con bacterias que habitan la piel humana, particularmente entre los dedos de los pies. Esto explica la similitud de olor entre quesos de corteza lavada y "pies sudados". No es coincidencia: son primos microbianos produciendo los mismos compuestos químicos.

---

### 6.3 Otras Bacterias Corineformes

> [!abstract]- 🔬 Complejo de Bacterias de Superficie
> 
> *B. linens* raramente actúa sola. La corteza lavada típica contiene un **complejo de bacterias corineformes**:
> 
> ---
> 
> **CORYNEBACTERIUM** spp.
> 
> | Característica | Descripción |
> |---|---|
> | **Especies comunes** | *C. casei*, *C. variabile* |
> | **Morfología** | Bacilos cortos, "forma de clava" |
> | **Pigmentación** | Variable, amarillo a naranja |
> | **Función** | Contribuye a proteólisis y aroma |
> | **Importancia** | ⭐⭐⭐ Alta |
> | --- | **ARTHROBACTER** spp. |
> | Característica | Descripción |
> | **Especies comunes** | *A. nicotianae*, *A. arilaitensis* |
> | **Morfología peculiar** | Cambia de bacilo a coco durante crecimiento |
> | **Pigmentación** | Amarillo-crema |
> | **Función** | Proteólisis, contribuye a flora |
> | **Importancia** | ⭐⭐ Moderada |
> | --- | **MICROBACTERIUM** spp. |
> | Característica | Descripción |
> | **Especies** | *M. gubbeenense* (descubierto en queso Gubbeen) |
> | **Pigmentación** | Amarillo |
> | **Función** | Parte del complejo de superficie |
> | **Importancia** | ⭐⭐ Moderada |
> | --- | **MICROCOCCUS** spp. |
> | Característica | Descripción |
> | **Morfología** | Cocos en racimos |
> | **Pigmentación** | Amarillo a naranja |
> | **Hábitat** | Piel humana, ambiente |
> | **Función** | Colonizador oportunista, contribuye a flora |
> | **Importancia** | ⭐ Baja-moderada |
> | --- | **STAPHYLOCOCCUS** spp. (no patógenos) |
> | Característica | Descripción |
> | **Especies** | *S. equorum*, *S. xylosus*, *S. saprophyticus* |
> | **Morfología** | Cocos en racimos |
> | **Pigmentación** | Blanco a amarillo |
> | **Función** | Lipolíticos, contribuyen a aroma |
> | **Nota** | NO confundir con *S. aureus* (patógeno) |
> | > [!warning] Staphylococcus en Queso | > |
> > Los Staphylococcus presentes en quesos artesanales son **especies no patógenas** como *S. equorum*. Sin embargo, *S. aureus* (patógeno) puede crecer en queso si hay contaminación. La diferencia crítica:
> | > | > Especie | > | > Patogenicidad | > |
> |---|---|---|---|---|
> | > Fuente | > | > *S. equorum* | > | > No patógeno |
> | > | > Ambiente de quesería | > | > *S. xylosus* | > |
> | > No patógeno | > | > Piel, ambiente | > | > *S. aureus* |
> | > | > **PATÓGENO** | > | > Piel humana infectada, mastitis | > |
> > **Prevención:** Higiene estricta, no manipular queso con heridas, verificar salud de animales lecheros.

---

### 6.4 Tabla Comparativa de Bacterias de Superficie

> [!abstract]- 📊 Comparación de Bacterias Corineformes
> 
> | Bacteria | Color |
> |---|---|
> | Proteólisis | Lipólisis |
> | Compuestos S | Halotolerancia |
> | Importancia | *B. linens* |
> | Naranja-rojo | ✅✅✅ |
> | ✅✅ | ✅✅✅ |
> | ✅✅✅ | ⭐⭐⭐⭐⭐ |
> | *Corynebacterium* | Amarillo-naranja |
> | ✅✅ | ✅ |
> | ✅✅ | ✅✅ |
> | ⭐⭐⭐⭐ | *Arthrobacter* |
> | Amarillo | ✅✅ |
> | ✅ | ✅ |
> | ✅✅ | ⭐⭐⭐ |
> | *Microbacterium* | Amarillo |
> | ✅ | ✅ |
> | ✅ | ✅✅ |
> | ⭐⭐ | *Micrococcus* |
> | Amarillo | ✅ |
> | ✅ | ✅ |
> | ✅ | ⭐⭐ |
> | *Staphylococcus* (NP) | Blanco-amarillo |
> | ✅ | ✅✅ |
> | ✅ | ✅✅ |
> | ⭐⭐ | **Leyenda:** NP = No Patógeno |
---

### 6.5 Fuentes de Bacterias de Superficie para Autosuficiencia

> [!abstract]- 🔧 Obtención de Bacterias Corineformes
> 
> **FUENTES COMERCIALES (Stockeo Pre-Colapso):**
> 
> Producto
> 
> | Contenido | Formato | Vida Útil | **"Bacteria Linens"** |
> |---|---|---|---|
> | *B. linens* puro o mezcla | Liofilizado | 1-2 años (congelado: más) | **"Cultura de Surface"** |
> | Mezcla de corineformes | Liofilizado | Similar | **"Smear Ripening Culture"** |
> | Mezcla completa | Líquido/liofilizado | Variable | --- |
> | **FUENTES NATURALES:** | Fuente | Método | Viabilidad |
> | **Queso de corteza lavada** | Raspar superficie naranja, suspender | ⭐⭐⭐⭐⭐ Excelente | **Salmuera de quesos** |
> | Después de lavar varios quesos, la salmuera está colonizada | ⭐⭐⭐⭐ Muy buena | **Ambiente de cava** | Las paredes/estantes de cava activa tienen la flora |
> | ⭐⭐⭐ Buena | **Corteza de queso anterior** | Usar pedazo de corteza en salmuera de lavado | ⭐⭐⭐⭐⭐ Tradicional |
> | --- | **PROTOCOLO TRADICIONAL: "Seeding the Brine"** | > [!tip] El Método Ancestral | > |
> > Los queseros tradicionales no compraban cultivos de *B. linens*. Usaban el método del "sembrado de salmuera":
> 
> ``` MÉTODO TRADICIONAL DE TRANSFERENCIA DE FLORA
> 
> 1.  QUESO MAESTRO Un queso ya madurado con buena corteza ┌─────────────┐ │ ▓▓▓▓▓▓▓▓▓▓▓ │ ← Corteza naranja activa │ ░░░░░░░░░░░ │ │ ░░░░░░░░░░░ │ └─────────────┘ │ │ Frotar corteza en salmuera ▼
> 2.  SALMUERA "SEMBRADA" ┌─────────────┐ │ ≈≈≈≈≈≈≈≈≈≈≈ │ Salmuera ahora contiene │ ≈≈≈≈≈≈≈≈≈≈≈ │ bacterias y levaduras │ ≈≈≈≈≈≈≈≈≈≈≈ │ └─────────────┘ │ │ Usar para lavar nuevos quesos ▼
> 3.  QUESOS NUEVOS ┌─────────────┐ │ ░░░░░░░░░░░ │ Queso fresco recibe │ ░░░░░░░░░░░ │ la flora de la salmuera │ ░░░░░░░░░░░ │ └─────────────┘ │ │ Después de madurar ▼
> 4.  NUEVO QUESO MAESTRO Puede usarse para sembrar más salmuera (ciclo continuo) ```
> 
> ---
> 
> **PREPARACIÓN DE SALMUERA DE LAVADO:**
> 
> | Ingrediente | Cantidad |
> |---|---|
> | Notas | Agua |
> | 1 litro | Hervida y enfriada |
> | Sal | 30-50 g (3-5%) |
> | No yodada | Cultivo o fuente |
> | Variable | Ver opciones arriba |
> | **Opciones de enriquecimiento (tradicionales):** | Adición |
> | Cantidad | Efecto |
> | Vino blanco | 50-100 mL/L |
> | Sabor, inhibe algunos contaminantes | Cerveza |
> | 50-100 mL/L | Levaduras adicionales, sabor |
> | Sidra | 50-100 mL/L |
> | Tradicional en algunas regiones | Aguardiente |
> | 20-30 mL/L | Control de contaminantes |
---

### 6.6 El Proceso de Lavado

> [!abstract]- 📋 PROTOCOLO: Lavado de Quesos de Corteza
> 
> **Código:** LAV-NTA-6.7.0c-001
> 
> **Frecuencia de lavado:**
> 
> | Etapa | Frecuencia | Objetivo |
> |---|---|---|
> | Semana 1-2 | Cada 1-2 días | Establecer flora, inhibir mohos |
> | Semana 3-4 | Cada 2-3 días | Mantener humedad, distribuir bacterias |
> | Semana 5+ | 2 veces/semana | Desarrollo de corteza, color |
> | Maduración final | 1 vez/semana o menos | Mantenimiento |
> | --- | **PROCEDIMIENTO:** | 1.  **Preparar solución de lavado:** |
>     -   Salmuera 3-5% + cultivo (si es primer lavado)
>     -   O salmuera "sembrada" ya en uso
> 2.  **Condiciones del ambiente:**
>     -   Trabajar en área limpia
>     -   Temperatura: ~15°C
>     -   Humedad del queso: superficialmente seco antes de lavar
> 3.  **Aplicar la solución:**
>     -   Con trapo/esponja limpia, humedecer en salmuera
>     -   Frotar TODA la superficie del queso
>     -   Movimientos suaves pero firmes
>     -   Voltear y repetir en todas las caras
> 4.  **Después del lavado:**
>     -   Colocar queso en estante limpio
>     -   Dejar secar ligeramente antes de devolver a cava
>     -   La superficie debe quedar húmeda pero no goteando
> 5.  **Cuidado de la salmuera:**
>     -   Mantener refrigerada entre usos
>     -   Añadir sal si se diluye
>     -   Descartar si desarrolla olores anómalos
>     -   Vida útil: semanas a meses si se cuida bien
> 
> ---
> 
> **SEÑALES DE ÉXITO:**
> 
> | Día | Apariencia Esperada |
> |---|---|
> | 3-5 | Superficie ligeramente húmeda, puede verse levadura blanca |
> | 7-10 | Inicio de color amarillento, tacto ligeramente pegajoso |
> | 14-21 | Color naranja-rosado desarrollándose, aroma perceptible |
> | 30+ | Corteza naranja uniforme, aroma característico intenso |
> [IMAGEN: Secuencia de 4 fotos mostrando el desarrollo de corteza lavada: Día 1 (queso blanco fresco), Día 10 (inicio de coloración amarilla), Día 21 (color naranja claro, textura pegajosa), Día 45 (corteza naranja intensa, aspecto característico de Époisses). Cada foto etiquetada con día y características visibles.]

---

## 🧀 7.0 PROPIONIBACTERIAS: Arquitectas de los Ojos

### 7.1 Introducción: El Misterio de los Agujeros

> [!quote] Los Ojos del Queso
> 
> *"Los agujeros en el queso suizo no son defectos ni accidentes: son el resultado de una fermentación secundaria precisa, ejecutada por bacterias que convierten el ácido láctico en ácido propiónico y dióxido de carbono. Cada burbuja de gas que queda atrapada en la pasta elástica del queso se convierte en un 'ojo'. El tamaño, número y distribución de estos ojos son indicadores de la habilidad del quesero."*

```mermaid
graph LR
    subgraph "FERMENTACIÓN PROPIÓNICA"
        A["ÁCIDO LÁCTICO<br/>(producido por BAL)"] --> B["PROPIONIBACTERIAS<br/>(fermentación secundaria)"]
        B --> C["ÁCIDO PROPIÓNICO<br/>(sabor dulce-nuez)"]
        B --> D["CO₂ (gas)<br/>(forma ojos)"]
        B --> E["ÁCIDO ACÉTICO<br/>(menor cantidad)"]
    end
```

---

### 7.2 *Propionibacterium freudenreichii*: La Formadora de Ojos

> [!abstract]- 🔬 PERFIL COMPLETO: *Propionibacterium freudenreichii*
> 
> **Identificación:**
> 
> | Campo | Valor |
> |---|---|
> | **Nombre científico** | *Propionibacterium freudenreichii* (van Niel) |
> | **Subespecies** | subsp. *freudenreichii*, subsp. *shermanii* |
> | **Nombre común** | "Bacteria propiónica", "PAB" (Propionic Acid Bacteria) |
> | **Característica distintiva** | Produce ojos (agujeros) en queso |
> | --- | **TAXONOMÍA:** |
> | Nivel | Clasificación |
> | Reino | Bacteria |
> | Filo | Actinobacteria |
> | Clase | Actinobacteria |
> | Orden | Propionibacteriales |
> | Familia | Propionibacteriaceae |
> | Género | *Propionibacterium* |
> | Especie | *freudenreichii* |
> | --- | **MORFOLOGÍA:** |
> | Característica | Descripción |
> | **Forma** | Bacilos cortos, pleomórficos (forma variable) |
> | **Tamaño** | 0.5-0.8 × 1-5 μm |
> | **Agrupación** | Individual, pares, cadenas cortas, "letras chinas" |
> | **Gram** | Positivas |
> | **Movilidad** | No móviles |
> | **Esporas** | No forman esporas |
> | **Anaerobias** | Anaerobias a aerotolerantes |
> | --- | **CONDICIONES DE CRECIMIENTO:** |
> | Parámetro | Óptimo |
> | Rango | Notas |
> | **Temperatura** | 30°C |
> | 15-40°C | Fase cálida necesaria |
> | **pH** | 6.5-7.0 |
> | 5.5-7.5 | Sensible a pH bajo |
> | **NaCl** | 0-2% |
> | 0-4% | Sensible a sal alta |
> | **Oxígeno** | Anaerobio/microaerófilo |
> | — | Interior del queso |
> | **Tiempo de generación** | ~5-6 horas |
> | — | Crecimiento lento |
> | > [!warning] La "Fase Cálida" (Warm Room) | > |
> > Para que las propionibacterias produzcan ojos, el queso debe pasar por una **fase cálida** (20-24°C) durante 3-6 semanas. Durante este tiempo, las bacterias fermentan activamente y producen CO₂. Esta es una etapa crítica y distintiva de los quesos tipo suizo.
> 
> ---
> 
> **METABOLISMO:**
> 
> ``` FERMENTACIÓN PROPIÓNICA
> 
> 3 LACTATO ────────────────────► 2 PROPIONATO + 1 ACETATO + 1 CO₂ + H₂O (C₃H₆O₃) (C₃H₆O₂) (C₂H₄O₂) (gas)
> 
> Balance: 3 C₃H₆O₃ → 2 C₂H₅COOH + CH₃COOH + CO₂ + H₂O ↓ ↓ ↓ ↓ Sustrato Sabor dulce Acidez OJOS (de BAL) característico menor (agujeros) ```
> 
> **Productos de la fermentación:**
> 
> Producto
> 
> | Cantidad Relativa | Efecto en Queso |
> |---|---|
> | **Ácido propiónico** | 2 moles |
> | Sabor dulce, a nuez | **Ácido acético** |
> | 1 mol | Contribuye a acidez |
> | **CO₂** | 1 mol |
> | **Forma los ojos** | **Diacetilo** |
> | Trazas | Aroma |
> | --- | **FORMACIÓN DE OJOS - MECANISMO:** |
> ``` FORMACIÓN DE OJOS EN QUESO TIPO SUIZO
> 
> 1.  PRODUCCIÓN DE CO₂ Las propionibacterias fermentan lactato y producen CO₂ en todo el interior del queso
>     
> 2.  SATURACIÓN DEL GAS El CO₂ se disuelve en la fase acuosa del queso hasta saturación
>     
> 3.  NUCLEACIÓN En puntos débiles de la pasta (pequeñas cavidades, uniones de cuajada) el gas empieza a acumularse
>     
> 4.  CRECIMIENTO DE BURBUJA ┌─────┐ ╱ ╲ ░░░░░░░░░░░░░░│ CO₂ │░░░░░░░░░░░░░░ ░░░░░░░░░░░░░░│ (gas) │░░░░░░░░░░░░░░ ░░░░░░░░░░░░░░╲ ╱░░░░░░░░░░░░░░ └─────┘ La burbuja crece mientras se produce más gas y la pasta elástica se estira
>     
> 5.  ESTABILIZACIÓN Cuando el queso se enfría, la producción de gas se detiene y los ojos quedan fijos
>     
> 
> ░ = pasta del queso ```
> 
> ---
> 
> **CARACTERÍSTICAS DE LOS OJOS:**
> 
> | Factor | Efecto en Ojos | Más fermentación |
> |---|---|---|
> | Ojos más grandes y numerosos | Pasta más elástica | Ojos más redondos |
> | Pasta menos elástica | Ojos irregulares o grietas | Temperatura más alta |
> | Fermentación más rápida, más ojos | Sal más alta | Inhibe bacterias, menos ojos |
> | Tipo de Queso | Tamaño de Ojos | Descripción |
> | **Emmental** | Grandes (1-3 cm) | "Ojos de cereza" clásicos |
> | **Gruyère** | Pequeños (5-10 mm) | Pocos ojos, dispersos |
> | **Jarlsberg** | Medianos-grandes | Similar a Emmental |
> | **Maasdam** | Grandes | Estilo holandés |
> [IMAGEN: Corte transversal de queso Emmental mostrando los característicos ojos grandes y redondos distribuidos por toda la pasta amarilla. Los ojos deben ser brillantes en el interior (indican buena formación). Incluir un ojo en primer plano mostrando la superficie lisa e interior brillante.]
> 
> ---
> 
> **PRODUCTOS DONDE SE USA:**
> 
> | Queso | País | Características |
> |---|---|---|
> | **Emmental** | Suiza | Ojos grandes, sabor dulce-nuez |
> | **Gruyère** | Suiza | Pocos ojos pequeños, sabor complejo |
> | **Comté** | Francia | Similar a Gruyère |
> | **Appenzeller** | Suiza | Ojos pequeños |
> | **Jarlsberg** | Noruega | Inspirado en Emmental |
> | **Maasdam** | Holanda | Ojos grandes, sabor suave |
---

### 7.3 El Proceso de la "Fase Cálida"

> [!abstract]- 📋 La Fase Cálida: Requisito para Ojos
> 
> **SECUENCIA DE MADURACIÓN PARA QUESO TIPO SUIZO:**
> 
> ``` LÍNEA DE TIEMPO DE MADURACIÓN
> 
> ──────────────────────────────────────────────────────────────────► TIEMPO
> 
> │ SALADO │ FASE FRÍA │ FASE CÁLIDA │ MADURACIÓN │ │ 1-3 d │ 7-14 días │ 3-6 semanas │ 3-12 meses │ │ │ │ │ │ │ │ 10-14°C │ 20-24°C │ 10-15°C │ │ │ 85% HR │ 80-85% HR │ 85-90% HR │ │ │ │ │ │ │ │ Corteza inicia │ OJOS SE FORMAN │ Sabor madura │ │ │ BAL continúan │ PAB muy activas │ PAB lentas │ │ │ │ Queso se hincha │ Ojos estables │ └────────┴────────────────┴───────────────────┴────────────────┘
> 
> PAB = Propionibacterias BAL = Bacterias ácido-lácticas HR = Humedad relativa ```
> 
> ---
> 
> **SEÑALES DURANTE LA FASE CÁLIDA:**
> 
> Señal
> 
> | Significado | Acción |
> |---|---|
> | Queso se "hincha" ligeramente | Producción de CO₂ activa |
> | Normal, esperado | Superficie convexa |
> | Ojos formándose | Continuar |
> | Grietas en superficie | Demasiada presión de gas o pasta poco elástica |
> | Reducir temperatura o acortar fase | Sin hinchazón después de 2 semanas |
> | Propionibacterias inactivas | Verificar temperatura, cultivo |
> | > [!warning] El Riesgo del "Blowing" | > |
> > Si la fermentación propiónica es excesiva o si hay contaminantes (como *Clostridium*), el queso puede "explotar" (blowing) — hincharse demasiado, agrietarse, o desarrollar texturas esponjosas no deseadas. Control:
> > 
> > -   No extender la fase cálida más de lo necesario
> > -   Mantener sal adecuada (inhibe parcialmente)
> > -   Usar cultivos de calidad
> > -   Enfriamiento oportuno

---

### 7.4 Fuentes de Propionibacterias

> [!abstract]- 🔧 Obtención de Propionibacterias para Autosuficiencia
> 
> **FUENTES COMERCIALES:**
> 
> Producto
> 
> | Descripción | Formato | **PAB (Propionic Acid Bacteria)** | *P. freudenreichii* |
> |---|---|---|---|
> | Liofilizado, para adición directa | **Cultivos para queso suizo** | Mezcla de termófilos + PAB | Liofilizado o congelado |
> | **Proveedores:** Los mismos que para otros cultivos (Chr. Hansen, Danisco, etc.) | --- | **FUENTES NATURALES:** | Fuente |
> | Viabilidad | Notas | **Queso Emmental** | ⭐⭐⭐ Difícil |
> Las PAB están en interior, no superficie; el queso está muy maduro; las bacterias pueden estar inactivas
> 
> **Leche cruda**
> 
> ⭐⭐ Muy difícil
> 
> | Presente en muy baja cantidad | **Propagación desde cultivo comercial** | ⭐⭐⭐⭐⭐ Mejor opción |
> |---|---|---|
> | Stockear y aprender a propagar | > [!warning] Dificultad de Aislamiento | > |
> > A diferencia de mohos y levaduras (fáciles de aislar de quesos), las propionibacterias son **muy difíciles** de aislar y propagar sin equipamiento de laboratorio:
> | > | > -   Son anaerobias estrictas | > -   Crecen muy lentamente (días a semanas) |
> |---|---|---|
> | > -   Fácilmente contaminadas por otros microorganismos | > -   Requieren medios de cultivo especiales | > |
> > **Recomendación:** Stockear cultivos comerciales liofilizados. Almacenar en congelador para máxima vida útil. Aprender a propagar en medio de lactato.
> 
> ---
> 
> **PROPAGACIÓN DE EMERGENCIA:**
> 
> Si tienes un cultivo comercial, puedes propagarlo:
> 
> | 1.  **Medio:** Leche descremada hervida + 0.5% de lactato de sodio/calcio | 2.  **Inocular:** Con pequeña cantidad de cultivo | 3.  **Incubar:** 30°C, en recipiente cerrado (anaerobiosis) |
> |---|---|---|
> | 4.  **Tiempo:** 3-7 días | 5.  **Indicador de éxito:** Olor ligeramente ácido-dulce, gas producido | 6.  **Usar:** Como inóculo para siguiente lote |
> **Nota:** Este método es menos fiable que con BAL o mohos. Las propionibacterias son más delicadas.

## 📊 8.0 TABLAS RESUMEN MAESTRAS

### 8.1 Tabla Maestra de Todos los Microorganismos de Maduración

> [!abstract]- 📊 TABLA MAESTRA: Microorganismos de Maduración
> 
> | Organismo | Tipo | Ubicación |
> |---|---|---|
> | T° Óptima | pH Óptimo | Función Principal |
> | Quesos Típicos | *P. camemberti* | Moho |
> | Superficie | 20-22°C | 5.5-6.5 |
> | Corteza florida blanca | Camembert, Brie | *P. roqueforti* |
> | Moho | Interior | 20-25°C |
> | 5.5-6.0 | Venas azules | Roquefort, Gorgonzola |
> | *G. candidum* | Levadura-moho | Superficie |
> | 25°C | 5.0-6.0 | Preparador, desacidifica |
> | Muchos artesanales | *D. hansenii* | Levadura |
> | Superficie | 25°C | 5.0-6.0 |
> | Desacidifica, halotolerante | Quesos salados | *B. linens* |
> | Bacteria | Superficie | 20-25°C |
> | 6.5-7.5 | Corteza naranja, aroma | Époisses, Munster |
> | *Corynebacterium* spp. | Bacteria | Superficie |
> | 20-25°C | 6.0-7.0 | Flora de superficie |
> | Cortezas lavadas | *P. freudenreichii* | Bacteria |
> | Interior | 30°C | 6.5-7.0 |
> | Ojos, sabor dulce | Emmental, Gruyère | --- |
> | **CARACTERÍSTICAS COMPARADAS:** | Organismo | Proteólisis |
> | Lipólisis | Produce Gas | Tolera Sal |
> | Velocidad | *P. camemberti* | ✅✅✅ |
> | ✅✅ | ❌ | ✅ |
> | Media | *P. roqueforti* | ✅✅ |
> | ✅✅✅ | ❌ | ✅✅ |
> | Media | *G. candidum* | ✅✅ |
> | ✅✅ | ❌ | ✅ |
> | Rápida | *D. hansenii* | ✅ |
> | ✅ | ❌ | ✅✅✅ |
> | Media | *B. linens* | ✅✅✅ |
> | ✅✅ | ❌ | ✅✅✅ |
> | Lenta | *P. freudenreichii* | ✅ |
> | ✅ | ✅✅✅ | ✅ |
> | Muy lenta | --- | **COMPUESTOS AROMÁTICOS PRODUCIDOS:** |
> | Organismo | Compuestos Principales | Descriptor Sensorial |
> | *P. camemberti* | Metilcetonas, 1-octen-3-ol | Champiñón, fúngico |
> | *P. roqueforti* | Metilcetonas (2-heptanona), ác. grasos | Picante, intenso, "azul" |
> | *G. candidum* | Alcoholes, ésteres | Terroso, levadura |
> | *D. hansenii* | Alcoholes, ésteres | Suave, levadura |
> | *B. linens* | Metanotiol, sulfuros | "Pies", ajo, intenso |
> | *P. freudenreichii* | Ác. propiónico, diacetilo | Dulce, nuez, mantequilla |
---

### 8.2 Matriz de Compatibilidad entre Microorganismos

> [!abstract]- 🔗 Interacciones entre Microorganismos de Maduración
> 
> ``` MATRIZ DE INTERACCIONES
> 
> ```
>                P.cam  P.roq  G.can  D.han  B.lin  P.fre
>                ─────  ─────  ─────  ─────  ─────  ─────
> ```
> 
> P. camemberti ● ○ + + ○ ○ P. roqueforti ○ ● + + ○ ○ G. candidum + + ● + ++ ○ D. hansenii + + + ● + ○ B. linens ○ ○ ++ + ● ○ P. freudenreichii ○ ○ ○ ○ ○ ●
> 
> Leyenda: ● = Mismo organismo ++ = Sinergia fuerte (se benefician mutuamente) + = Compatible (pueden coexistir) ○ = Neutro/no interactúan (diferentes nichos) - = Competencia (raramente usados juntos) ```
> 
> **INTERACCIONES CLAVE:**
> 
> | Interacción | Descripción | **G. candidum → B. linens** |
> |---|---|---|
> | CRÍTICA. G. candidum sube pH, permitiendo B. linens | **G. candidum → P. camemberti** | G. candidum prepara superficie para Penicillium |
> | **D. hansenii + G. candidum** | Trabajan juntos desacidificando superficie | **P. camemberti ↔ P. roqueforti** |
> | Raramente usados juntos; P. roqueforti es interno | **P. freudenreichii + termófilos** | PAB necesita lactato de fermentación primaria |
---

### 8.3 Tabla de Condiciones Ambientales por Organismo

> [!abstract]- 🌡️ Requerimientos Ambientales Detallados
> 
> | Organismo | T° Mín |
> |---|---|
> | T° Ópt | T° Máx |
> | pH Mín | pH Ópt |
> | pH Máx | aw Mín |
> | NaCl Máx | *P. camemberti* |
> | 5°C | 20-22°C |
> | 35°C | 4.5 |
> | 5.5-6.5 | 8.0 |
> | 0.85 | 8% |
> | *P. roqueforti* | 5°C |
> | 20-25°C | 35°C |
> | 4.0 | 5.5-6.0 |
> | 7.0 | 0.83 |
> | 10% | *G. candidum* |
> | 10°C | 25°C |
> | 35°C | 3.0 |
> | 5.0-6.0 | 8.0 |
> | 0.90 | 5% |
> | *D. hansenii* | 5°C |
> | 25°C | 35°C |
> | 3.0 | 5.0-6.0 |
> | 8.0 | 0.83 |
> | 24% | *B. linens* |
> | 10°C | 20-25°C |
> | 35°C | 5.5 |
> | 6.5-7.5 | 9.5 |
> | 0.92 | 15% |
> | *P. freudenreichii* | 15°C |
> | 30°C | 40°C |
> | 5.5 | 6.5-7.0 |
> | 7.5 | 0.96 |
> | 4% | **HUMEDAD RELATIVA REQUERIDA:** |
> | Organismo | HR Mínima |
> | HR Óptima | Notas |
> | *P. camemberti* | 85% |
> | 95% | Alta humedad crítica |
> | *P. roqueforti* | 85% |
> | 95% | Interior mantiene humedad |
> | *G. candidum* | 85% |
> | 95% | Sensible a desecación |
> | *D. hansenii* | 80% |
> | 90-95% | Más tolerante |
> | *B. linens* | 90% |
> | 95%+ | Muy alta humedad necesaria |
> | *P. freudenreichii* | N/A |
> | N/A | Interior del queso |
> | --- | **REQUERIMIENTOS DE OXÍGENO:** |
> | Organismo | Tipo |
> | Ubicación Natural | Implicación |
> | *P. camemberti* | Aerobio obligado |
> | Superficie | Solo crece en exterior |
> | *P. roqueforti* | Aerobio obligado |
> | Interior perforado | Necesita pinchado |
> | *G. candidum* | Aerobio |
> | Superficie | Solo superficie |
> | *D. hansenii* | Aerobio facultativo |
> | Superficie | Principalmente superficie |
> | *B. linens* | Aerobio obligado |
> | Superficie | Solo superficie |
> | *P. freudenreichii* | Anaerobio/microaerófilo |
> | Interior | Crece dentro del queso |
---

## 🧀 9.0 APLICACIONES POR TIPO DE QUESO

### 9.1 Mapa de Selección de Microorganismos

```mermaid
graph TB
    subgraph "¿QUÉ TIPO DE QUESO QUIERO HACER?"
        START["🧀 INICIO"] --> Q1{"¿Quiero corteza<br/>desarrollada?"}

        Q1 -->|"Sí"| Q2{"¿Qué tipo<br/>de corteza?"}
        Q1 -->|"No"| FRESCO["QUESO FRESCO<br/>Solo BAL, sin maduración"]

        Q2 -->|"Blanca florida"| FLORIDA["CORTEZA FLORIDA<br/>P. camemberti<br/>± G. candidum"]
        Q2 -->|"Naranja/lavada"| LAVADA["CORTEZA LAVADA<br/>G. candidum +<br/>B. linens"]
        Q2 -->|"Natural seca"| NATURAL["CORTEZA NATURAL<br/>Flora ambiente<br/>o ninguna añadida"]

        Q1 -->|"Quiero ojos"| OJOS{"¿Tamaño<br/>de ojos?"}
        OJOS -->|"Grandes"| EMMENTAL["TIPO EMMENTAL<br/>Termófilos +<br/>P. freudenreichii"]
        OJOS -->|"Pequeños/pocos"| GRUYERE["TIPO GRUYÈRE<br/>Termófilos +<br/>menos PAB"]

        Q1 -->|"Quiero vetas azules"| AZUL["QUESO AZUL<br/>P. roqueforti<br/>+ pinchado"]
    end
```

---

### 9.2 Fichas de Aplicación por Estilo de Queso

> [!abstract]- 🧀 FICHA: Quesos de Corteza Florida (Camembert/Brie)
> 
> **CATEGORÍA:** Pasta blanda, corteza florida blanca
> 
> **EJEMPLOS:** Camembert, Brie, Coulommiers, Saint-Marcellin
> 
> ---
> 
> **MICROORGANISMOS REQUERIDOS:**
> 
> | Organismo | Esencial | Cantidad |
> |---|---|---|
> | Momento de Adición | BAL mesófilos | ✅ |
> | Normal | En leche | *G. candidum* |
> | Opcional | 0.5-1 dosis | En leche o superficie |
> | *P. camemberti* | ✅ | Según fabricante |
> | En leche o superficie | --- | **SECUENCIA DE MADURACIÓN:** |
> ``` DÍA 0 DÍA 1-3 DÍA 4-7 DÍA 8-14 DÍA 15-30+ ─────────────────────────────────────────────────────────────►
> 
> Fabricación Salado Inicio Cobertura Maduración y moldeo Secado moho completa Cremosidad superficial blanco P.camemberti desarrolla
> 
> T°: 12-14°C HR: 90-95% T°: 4-8°C (cava) (final) ```
> 
> ---
> 
> **CONDICIONES DE CAVA:**
> 
> | Parámetro | Valor | Notas |
> |---|---|---|
> | Temperatura | 10-14°C | Más frío = más lento |
> | Humedad | 90-95% | Crítico para moho |
> | Ventilación | Suave | Evitar corrientes fuertes |
> | Volteo | Diario primeros 7-10 días, luego alterno | Desarrollo uniforme |
> | --- | **SEÑALES DE ÉXITO:** | Día |
> | Apariencia Esperada | 5-7 | Primeros puntos blancos de moho |
> | 10-12 | Parches blancos expandiéndose | 14-16 |
> | Cobertura casi completa | 21+ | Corteza blanca densa, pasta cremosificándose |
> [IMAGEN: Corte transversal de Camembert en diferentes etapas de maduración: Día 7 (pasta firme, corteza incipiente), Día 21 (línea cremosa bajo corteza), Día 35 (casi completamente cremoso). Formato de comparación lado a lado.]

---

> [!abstract]- 🧀 FICHA: Quesos de Corteza Lavada
> 
> **CATEGORÍA:** Pasta semi-blanda a blanda, corteza lavada naranja
> 
> **EJEMPLOS:** Époisses, Munster, Taleggio, Reblochon, Limburger
> 
> ---
> 
> **MICROORGANISMOS REQUERIDOS:**
> 
> | Organismo | Esencial |
> |---|---|
> | Cantidad | Momento |
> | BAL mesófilos | ✅ |
> | Normal | En leche |
> | *G. candidum* | ✅ |
> | 1 dosis | En leche o superficie día 1 |
> | *D. hansenii* | Recomendado |
> | Viene con flora natural | Salmuera |
> | *B. linens* | ✅ |
> | En salmuera de lavado | Durante lavados |
> | --- | **SECUENCIA DE MADURACIÓN:** |
> ``` SEMANA 1 SEMANA 2 SEMANA 3 SEMANA 4+ ──────────────────────────────────────────────────►
> 
> Levaduras Inicio Color Corteza colonizan bacterias naranja completa pH sube (B. linens) desarrolla Aroma intenso
> 
> LAVADOS: Cada 1-2 días → Cada 2-3 días → 2x/semana
> 
> T°: 12-15°C HR: 95%+ ```
> 
> ---
> 
> **PROTOCOLO DE LAVADO:**
> 
> Semana
> 
> | Frecuencia | Solución | 1 |
> |---|---|---|
> | Cada día o alterno | Salmuera 3% + cultivo | 2-3 |
> | Cada 2 días | Salmuera 3-5% | 4+ |
> | 2 veces/semana | Salmuera 3-5% ± alcohol | --- |
> | **SEÑALES DE ÉXITO:** | Semana | Apariencia |
> | 1 | Superficie húmeda, posible capa blanca (levaduras) | 2 |
> | Inicio coloración amarillenta, pegajoso | 3 | Color naranja-rosado, aroma perceptible |
> | 4+ | Naranja intenso, aroma fuerte característico | **SEÑALES DE PROBLEMA:** |
> | Problema | Causa | Solución |
> | Moho azul/verde | Contaminación por Penicillium | Lavar más frecuente, verificar sal |
> | Sin color después de 3 semanas | pH muy bajo, faltan bacterias | Verificar pH, refortificar salmuera |
> | Superficie seca, agrietada | Humedad insuficiente | Aumentar HR, lavar más |
---

> [!abstract]- 🧀 FICHA: Quesos Azules
> 
> **CATEGORÍA:** Pasta semi-blanda a firme, vetas azul-verdosas internas
> 
> **EJEMPLOS:** Roquefort, Gorgonzola, Stilton, Cabrales, Danish Blue
> 
> ---
> 
> **MICROORGANISMOS REQUERIDOS:**
> 
> | Organismo | Esencial | Cantidad |
> |---|---|---|
> | Momento | BAL (mesófilos o termófilos) | ✅ |
> | Normal | En leche | *P. roqueforti* |
> | ✅ | Según fabricante | En leche |
> | Corteza: variable | Opcional | — |
> | — | --- | **EL PINCHADO - OPERACIÓN CRÍTICA:** |
> ``` TÉCNICA DE PINCHADO
> 
> ```
> | VISTA SUPERIOR              VISTA LATERAL | ●   ●   ●   ●   ●          ══════════════════ | ●   ●   ●   ●            │ ←── perforaciones |
> |---|---|---|
> | ●   ●   ●   ●   ●          │     atraviesan | ●   ●   ●   ●            │     todo o casi | ●   ●   ●   ●   ●          ══════════════════ |
> | Espaciado: 2-3 cm | Herramienta: Agujas de acero inoxidable, | brochetas, o herramienta específica |
> | Profundidad: Atravesar completamente (ambos lados) | MOMENTO: 2-4 semanas después de fabricación | (cuando el queso está firme pero aún húmedo) |
> ```
> 
> ```
> 
> ---
> 
> **SECUENCIA DE MADURACIÓN:**
> 
> | Etapa | Tiempo |
> |---|---|
> | Temperatura | Acción |
> | Pre-pinchado | 2-4 semanas |
> | 10-12°C | Desarrollo inicial, corteza |
> | Pinchado | Día único |
> | — | Perforar todo el queso |
> | Desarrollo azul | 2-4 semanas |
> | 10-12°C, HR 95% | Venas se desarrollan |
> | Maduración | 2-6+ meses |
> | 4-8°C | Intensificación sabor |
> | --- | **CONTROL DEL DESARROLLO AZUL:** |
> | Más desarrollo azul | Menos desarrollo azul |
> | Más perforaciones | Menos perforaciones |
> | Humedad más alta | Humedad más baja |
> | Temperatura más alta | Temperatura más baja |
> | Más tiempo antes de envolver | Envolver antes |
> | > [!tip] Control por Envoltura | > |
> > Para **detener** el desarrollo del moho azul cuando ha alcanzado el nivel deseado, envolver el queso en papel aluminio. Esto corta el oxígeno y el moho deja de crecer (pero no muere).
> 
> [IMAGEN: Secuencia de desarrollo de queso azul: 1) Queso antes de pinchar (blanco uniforme), 2) Queso recién pinchado mostrando los agujeros, 3) Queso 2 semanas post-pinchado con vetas azules comenzando, 4) Queso maduro con veteado azul completo. Cada imagen etiquetada.]

---

> [!abstract]- 🧀 FICHA: Quesos Tipo Suizo (con Ojos)
> 
> **CATEGORÍA:** Pasta dura a semi-dura, ojos internos
> 
> **EJEMPLOS:** Emmental, Gruyère, Comté, Jarlsberg, Appenzeller
> 
> ---
> 
> **MICROORGANISMOS REQUERIDOS:**
> 
> | Organismo | Esencial |
> |---|---|
> | Tipo | Momento |
> | BAL termófilos | ✅ |
> | *S. thermophilus* + *L. helveticus* | En leche |
> | *P. freudenreichii* | ✅ |
> | PAB | En leche |
> | Corteza: natural o lavada | Opcional |
> | — | Durante maduración |
> | --- | **LA FASE CÁLIDA - OPERACIÓN CRÍTICA:** |
> | Fase | Duración |
> | Temperatura | HR |
> | Propósito | Salado |
> | 1-3 días | 12-14°C |
> | — | Absorción de sal |
> | Frío inicial | 1-2 semanas |
> | 10-14°C | 85% |
> | Inicio corteza | **CÁLIDA** |
> | **3-6 semanas** | **20-24°C** |
> | **80-85%** | **FORMACIÓN DE OJOS** |
> | Fría final | 3-12+ meses |
> | 10-15°C | 85-90% |
> | Maduración sabor | --- |
> | **SEÑALES DURANTE FASE CÁLIDA:** | Señal |
> | Interpretación | Acción |
> | Queso se hincha ligeramente | ✅ Ojos formándose |
> | Continuar | Superficie convexa |
> | ✅ Producción activa CO₂ | Normal |
> | Pequeñas grietas superficie | ⚠️ Demasiada presión |
> | Considerar enfriar antes | Hinchazón excesiva |
> | ⚠️ Fermentación descontrolada | Enfriar, verificar contaminación |
> | Sin cambio después 3 semanas | ❌ PAB inactivas |
> | Verificar T°, cultivo | --- |
> | **FACTORES QUE AFECTAN TAMAÑO DE OJOS:** | Factor |
> | Ojos más grandes | Ojos más pequeños |
> | Temperatura fase cálida | Más alta (24°C) |
> | Más baja (20°C) | Duración fase cálida |
> | Más larga | Más corta |
> | Cantidad de PAB | Más |
> | Menos | Elasticidad de pasta |
> | Más elástica | Menos elástica |
> | Sal | Menos sal |
> | Más sal | Humedad del queso |
> | Más húmedo | Más seco |
---

## 🔧 10.0 TROUBLESHOOTING DE MADURACIÓN

### 10.1 Matriz de Diagnóstico General

> [!abstract]- 📋 Problemas Comunes y Soluciones
> 
> **PROBLEMAS DE CORTEZA FLORIDA (P. camemberti):**
> 
> | Problema | Causa Probable | Solución |
> |---|---|---|
> | Moho no aparece | T° muy baja, HR baja, sin inóculo | Verificar condiciones, reinocular superficie |
> | Moho gris en vez de blanco | Esporulación excesiva, queso viejo | Normal en madurez avanzada; si temprano: T° muy alta |
> | Moho solo en parches | Distribución desigual, corrientes de aire | Voltear más frecuente, verificar ventilación |
> | Manchas verdes/azules | Contaminación por P. roqueforti u otro | Separar de quesos azules, mejorar higiene |
> | Corteza se despega | Secado excesivo bajo corteza | Humedad más alta, madurar menos |
> | Aroma a amoníaco fuerte | Proteólisis excesiva, sobre-maduración | Consumir antes, refrigerar más frío |
> | --- | **PROBLEMAS DE CORTEZA LAVADA (B. linens):** | Problema |
> | Causa Probable | Solución | Sin color naranja |
> | pH muy bajo, sin bacterias | Verificar pH >5.5, reinocular salmuera | Moho verde/azul domina |
> | Lavados insuficientes, HR baja | Lavar más frecuente, sal en salmuera | Corteza negra/muy oscura |
> | Bacterias contaminantes | Descartar, mejorar higiene | Olor muy desagradable (no típico) |
> | Contaminación, putrefacción | Evaluar; descartar si dudoso | Superficie seca, agrietada |
> | HR baja, lavados escasos | Aumentar HR, lavar más | Viscosidad excesiva |
> | Normal para algunos; si extremo: verificar | Reducir HR ligeramente | --- |
> | **PROBLEMAS DE QUESOS AZULES (P. roqueforti):** | Problema | Causa Probable |
> | Solución | Sin desarrollo azul | Sin pinchado, sin O₂, sin cultivo |
> | Pinchar, verificar inoculación | Azul solo en agujeros | Normal; el moho crece donde hay aire |
> | Pinchar más si quiere más vetas | Azul en superficie también | Esporas se dispersaron |
> | Normal, o cepillar superficie | Sabor amargo excesivo | Proteólisis excesiva |
> | Madurar menos tiempo, T° más baja | Textura esponjosa no deseada | Posible contaminación con gas-productores |
> | Verificar; puede ser Clostridium | Moho rosa/rojo | Contaminación |
> | Descartar zona afectada o todo | --- | **PROBLEMAS DE OJOS (P. freudenreichii):** |
> | Problema | Causa Probable | Solución |
> | Sin ojos | PAB muertas, T° muy baja, sal muy alta | Verificar cultivo, fase cálida, sal |
> | Ojos muy pequeños | Fase cálida corta o fría | Extender, aumentar T° |
> | Ojos muy grandes/irregulares | Fermentación excesiva | Acortar fase cálida |
> | Grietas en vez de ojos | Pasta no elástica, gas excesivo | Trabajar pasta más, verificar proceso |
> | "Ojos ciegos" (sin brillo) | Fermentación butírica (Clostridium) | Problema serio; verificar leche, higiene |
> | Hinchazón tardía (ya en frío) | Fermentación secundaria no deseada | Posible contaminación; verificar |
---

### 10.2 Árbol de Decisión: ¿Descartar o Continuar?

> [!abstract]- 🌳 Guía de Decisión para Problemas de Maduración
> 
> ``` ÁRBOL DE DECISIÓN: ¿ES SEGURO MI QUESO?
> 
> ┌─────────────────────────────────────────────────────────────┐ │ EVALUACIÓN INICIAL │ └─────────────────────────────────────────────────────────────┘ │ ▼ ┌───────────────────────────────┐ │ ¿Hay moho NEGRO, ROSA, │ │ NARANJA BRILLANTE no típico? │ └───────────────────────────────┘ │ │ SÍ NO │ │ ▼ ▼ ┌─────────────┐ ┌─────────────────────────┐ │ ⚠️ DESCARTAR │ │ ¿Olor a putrefacción, │ │ Riesgo de │ │ químico, muy anómalo? │ │ micotoxinas │ └─────────────────────────┘ └─────────────┘ │ │ SÍ NO │ │ ▼ ▼ ┌─────────────┐ ┌──────────────┐ │ ⚠️ DESCARTAR │ │ ¿Textura │ │ Posible │ │ esponjosa no │ │ patógeno │ │ intencional? │ └─────────────┘ └──────────────┘ │ │ SÍ NO │ │ ▼ ▼ ┌──────────┐ ┌──────────┐ │⚠️EVALUAR │ │ ✅ PROB. │ │Puede ser │ │ SEGURO │ │Clostridium│ │ Continuar│ │o exceso │ │maduración│ │de gas │ │ │ └──────────┘ └──────────┘ ```
> 
> ---
> 
> **REGLAS GENERALES DE SEGURIDAD:**
> 
> | Situación | Acción |
> |---|---|
> | Moho que YO inoculé, aspecto normal | ✅ Seguro |
> | Moho superficial inesperado en queso duro | Cortar 2-3 cm alrededor, resto puede ser OK |
> | Moho inesperado en queso blando | ⚠️ Descartar todo (las hifas penetran) |
> | Cualquier moho negro | ⚠️ Descartar (posible *Aspergillus niger* u otros) |
> | Moho rosa/rojo | ⚠️ Descartar |
> | Olor a amoníaco fuerte | Evaluar: puede ser sobre-maduración normal o problema |
> | Textura viscosa en queso no lavado | ⚠️ Evaluar cuidadosamente |
## 📦 11.0 STOCKEO Y PRESERVACIÓN A LARGO PLAZO

### 11.1 Estrategia de Stockeo Pre-Colapso

> [!warning] SECCIÓN CRÍTICA PARA SUPERVIVENCIA
> 
> Los cultivos comerciales liofilizados son **finitos**. Una vez agotados, la capacidad de producir ciertos estilos de queso dependerá enteramente de:
> 
> 1.  Haber aprendido a propagar ANTES del colapso
> 2.  Haber establecido fuentes naturales renovables
> 3.  Haber almacenado correctamente para máxima vida útil

#### 11.1.1 Inventario Recomendado de Stockeo

> [!abstract]- 📋 Lista de Stockeo de Microorganismos de Maduración
> 
> **PRIORIDAD CRÍTICA (Stockear Primero):**
> 
> | Organismo | Cantidad Mínima |
> |---|---|
> | Cantidad Ideal | Formato Preferido |
> | Vida Útil Estimada | *P. camemberti* |
> | 5 sobres | 15-20 sobres |
> | Liofilizado | 2 años (5+ congelado) |
> | *P. roqueforti* | 5 sobres |
> | 15-20 sobres | Liofilizado |
> | 2 años (5+ congelado) | *G. candidum* |
> | 5 sobres | 10-15 sobres |
> | Liofilizado | 2 años (5+ congelado) |
> | *B. linens* / mezcla superficie | 5 sobres |
> | 10-15 sobres | Liofilizado |
> | 1-2 años (3+ congelado) | **PRIORIDAD ALTA:** |
> | Organismo | Cantidad |
> | Notas | *P. freudenreichii* (PAB) |
> | 10 sobres | Difícil de propagar, stockear más |
> | Mezcla "Swiss culture" | 5-10 sobres |
> | Incluye termófilos + PAB | Cultivo de corteza lavada completo |
> | 5-10 sobres | Mezcla comercial |
> | **PRIORIDAD COMPLEMENTARIA:** | Item |
> | Cantidad | Uso |
> | Agar-agar en polvo | 500g - 1kg |
> | Medios de cultivo | Glicerina/glicerol |
> | 500mL | Crioprotector |
> | Frascos pequeños estériles | 50-100 unidades |
> | Almacenamiento | Papel de aluminio |
> | Varios rollos | Protección, anaerobiosis |
> | --- | **ESTIMACIÓN DE DURACIÓN DEL STOCK:** |
> | Asumiendo producción de 2-4 quesos por semana: | Stock |
> | Duración Estimada (sin propagación) | Con Propagación |
> | Mínimo (5 sobres cada) | 6-12 meses |
> | 2-5 años | Ideal (15-20 sobres cada) |
> | 2-3 años | 5-10+ años |
> | > [!tip] La Propagación es la Clave | > |
> > El stock comercial es para **iniciar** colecciones propagables. El objetivo es establecer cultivos que se auto-perpetúen, reduciendo la dependencia del stock finito.

---

### 11.2 Métodos de Preservación por Tipo de Organismo

> [!abstract]- 🧊 Preservación de Mohos (*Penicillium*, *Geotrichum*)
> 
> **MÉTODO 1: REFRIGERACIÓN EN AGAR (Corto plazo)**
> 
> Parámetro
> 
> | Valor | Medio |
> |---|---|
> | Agar de leche, PDA, o agar de malta | Temperatura |
> | 4°C (refrigerador) | Vida útil |
> | 2-4 meses | Mantenimiento |
> | Subcultivar cada 2-3 meses | **Procedimiento:** |
> | 1.  Cultivar moho en tubo o frasco con agar inclinado | 2.  Dejar desarrollar completamente (abundantes esporas) |
> | 3.  Tapar bien (pero no hermético) | 4.  Almacenar en refrigerador |
> | 5.  Subcultivar antes de que envejezca demasiado | --- |
> | **MÉTODO 2: ESPORAS SECAS (Medio plazo)** | Parámetro |
> | Valor | Formato |
> | Esporas secas en frasco | Temperatura |
> | Ambiente fresco o refrigerado | Vida útil |
> | 6-18 meses | Complejidad |
> | ⭐⭐ Media | **Procedimiento:** |
> ``` RECOLECCIÓN Y SECADO DE ESPORAS
> 
> 6.  CULTIVO MADURO ┌─────────────┐ │ ░░░░░░░░░░░ │ ← Superficie cubierta de esporas │ ░░░░░░░░░░░ │ (aspecto polvoriento) │ ▓▓▓▓▓▓▓▓▓▓▓ │ ← Agar └─────────────┘ │ │ Raspar con espátula/cuchillo estéril ▼
> 7.  ESPORAS EN PAPEL ┌─────────────────────┐ │ · ·· · · │ ← Esporas sobre papel limpio │ · · · · ·· │ (papel de filtro ideal) └─────────────────────┘ │ │ Secar 24-48h en lugar fresco, seco, oscuro ▼
> 8.  ALMACENAMIENTO ┌───────┐ │ ::::: │ ← Frasco pequeño de vidrio │ ::::: │ con esporas secas │ ▒▒▒▒▒ │ ← Granos de arroz crudo │ ▒▒▒▒▒ │ (absorben humedad) └───────┘
> 
> Etiquetar: Especie, fecha, fuente Almacenar: Fresco, oscuro, seco ```
> 
> ---
> 
> **MÉTODO 3: CONGELACIÓN CON CRIOPROTECTOR (Largo plazo)**
> 
> Parámetro
> 
> | Valor | Medio |
> |---|---|
> | Suspensión de esporas en glicerol 10-15% | Temperatura |
> | \-18°C a -20°C (congelador doméstico) | Vida útil |
> | 2-5 años | Complejidad |
> | ⭐⭐⭐ Media-Alta | **Procedimiento:** |
> | 9.  Preparar glicerol 10%: 10mL glicerol + 90mL agua destilada, esterilizar | 10.  Raspar esporas de cultivo maduro |
> | 11.  Suspender en solución de glicerol (1-2mL por tubo) | 12.  Distribuir en tubos o frascos pequeños |
> | 13.  Congelar rápidamente | 14.  Almacenar en parte más fría del congelador |
> | **Reactivación:** | 15.  Descongelar lentamente (refrigerador, 2-4 horas) |
> | 16.  Inocular medio fresco con unas gotas | 17.  Incubar a temperatura óptima |
> | 18.  Primera generación puede ser débil; subcultivar 1-2 veces | --- |
> | **COMPARACIÓN DE MÉTODOS PARA MOHOS:** | Método |
> | Vida Útil | Complejidad |
> | Tasa Supervivencia | Recomendación |
> | Refrigeración | 2-4 meses |
> | ⭐ Fácil | 95%+ |
> | Uso rutinario | Esporas secas |
> | 6-18 meses | ⭐⭐ Media |
> | 70-90% | Respaldo medio plazo |
> | Congelación | 2-5 años |
> | ⭐⭐⭐ Media | 50-80% |
> | Respaldo largo plazo | Liofilización |
> | 5-10+ años | ⭐⭐⭐⭐⭐ Lab |
> | 80-95% | Solo comercial |
---

> [!abstract]- 🧊 Preservación de Levaduras (*G. candidum*, *D. hansenii*)
> 
> Las levaduras son generalmente **más fáciles** de preservar que las bacterias, pero más sensibles que los mohos.
> 
> **MÉTODO PREFERIDO: CONGELACIÓN**
> 
> | Parámetro | Valor | Medio |
> |---|---|---|
> | Cultivo en caldo + glicerol 10% | Temperatura | \-18°C |
> | Vida útil | 1-3 años | Tasa supervivencia |
> | 60-85% | **Procedimiento:** | 1.  Cultivar levadura en leche estéril o caldo de extracto de malta |
> | 2.  Incubar hasta turbidez densa (alta concentración celular) | 3.  Mezclar 1:1 con glicerol 20% (resultado final: 10% glicerol) | 4.  Distribuir en alícuotas pequeñas (1-2mL) |
> | 5.  Congelar rápidamente | --- | **MÉTODO ALTERNATIVO: SECADO EN SAL** |
> | Para *D. hansenii* (halotolerante): | 6.  Cultivar en medio líquido | 7.  Mezclar con sal fina (proporción 1:5 cultivo:sal) |
> | 8.  Secar a temperatura ambiente (2-3 días) | 9.  Almacenar en frasco hermético | 10.  Vida útil: 6-12 meses |
> > [!tip] La ventaja de *D. hansenii* es su extrema tolerancia a la sal, lo que facilita su preservación por este método simple.

---

> [!abstract]- 🧊 Preservación de Bacterias de Superficie (*B. linens*, corineformes)
> 
> Las bacterias son generalmente **más difíciles** de preservar que mohos y levaduras.
> 
> **MÉTODO PREFERIDO: CONGELACIÓN**
> 
> Parámetro
> 
> | Valor | Medio |
> |---|---|
> | Caldo nutritivo + glicerol 15% | Temperatura |
> | \-18°C o más frío | Vida útil |
> | 1-2 años | Tasa supervivencia |
> | 40-70% | --- |
> | **MÉTODO ALTERNATIVO: SALMUERA ACTIVA** | En lugar de preservar cultivo puro, mantener una **salmuera de lavado activa**: |
> ``` SISTEMA DE SALMUERA PERPETUA
> 
> ┌─────────────────────┐ │ │ │ SALMUERA MADRE │ ← Contiene flora completa de lavado │ (refrigerada) │ (levaduras + bacterias) │ │ └──────────┬──────────┘ │ ┌───────┴───────┐ │ │ ▼ ▼ LAVAR REFRESCAR QUESOS con salmuera nueva (uso) y corteza de queso bueno (cada mes)
> 
> Mientras se use regularmente, la flora se mantiene viva. Si no se usa por >1 mes, puede debilitarse. ```
> 
> **Ventaja:** No requiere técnicas de laboratorio  
> **Desventaja:** Necesita uso continuo; no es almacenamiento "estático"

---

> [!abstract]- 🧊 Preservación de Propionibacterias (*P. freudenreichii*)
> 
> | > [!warning] Las Más Difíciles de Preservar | > | > Las propionibacterias son: |
> |---|---|---|
> | > | > -   Anaerobias (sensibles al oxígeno) | > -   De crecimiento muy lento |
> | > -   Fácilmente contaminadas | > -   Requieren medios especiales | > |
> | > **Recomendación principal:** Stockear abundante cultivo comercial liofilizado. La propagación casera es posible pero difícil. | **MÉTODO: CONGELACIÓN (si se intenta)** | Parámetro |
> | Valor | Medio | Caldo de lactato + glicerol 15% |
> | Condiciones | Anaerobiosis estricta | Temperatura |
> | \-18°C o más frío | Vida útil | 1-2 años |
> | Tasa supervivencia | 30-60% (variable) | **Preparación de caldo de lactato:** |
> | 1.  Leche descremada: 100mL | 2.  Lactato de sodio o calcio: 1-2g | 3.  Extracto de levadura: 0.5g (si disponible) |
> | 4.  Esterilizar (hervir 20 min) | 5.  Enfriar en recipiente cerrado (anaerobiosis) | **Incubación:** |
> -   Inocular con cultivo comercial
> -   Tapar herméticamente (mínimo O₂)
> -   30°C, 5-7 días
> -   Señal de crecimiento: ligera turbidez, olor dulce-ácido
> 
> ---
> 
> **ALTERNATIVA PRÁCTICA:**
> 
> Dado lo difícil de las PAB, considerar:
> 
> -   Stockear 20-30 sobres de cultivo comercial
> -   Almacenar en congelador (-18°C o más frío)
> -   Vida útil del liofilizado: 5+ años congelado
> -   Esto puede durar décadas si se usa con moderación

---

### 11.3 Rotación y Gestión del Stock

> [!abstract]- 🔄 Sistema de Gestión de Inventario
> 
> **PRINCIPIO FIFO:** First In, First Out (Primero que entra, primero que sale)
> 
> 
> ``` SISTEMA DE ROTACIÓN DE STOCK
> 
> STOCK NUEVO STOCK EN USO (más reciente) (más antiguo) │ │ ▼ ▼ ┌─────────┬─────────┬─────────┬─────────┐ │ Lote 4 │ Lote 3 │ Lote 2 │ Lote 1 │ ◄─── USAR ESTE │ 2025 │ 2024 │ 2023 │ 2022 │ PRIMERO └─────────┴─────────┴─────────┴─────────┘ │ ▼ USAR │ ▼ ¿Queda poco de Lote 1? │ SÍ ──────┴────── NO │ │ ▼ ▼ REPONER Continuar (si posible) usando ```
> 
> ---
> 
> **REGISTRO DE INVENTARIO:**
> 
> | Campo | Ejemplo |
> |---|---|
> | Organismo | *P. camemberti* |
> | Proveedor | Fromagex |
> | Lote # | FC-2024-003 |
> | Fecha compra | 2024-01-15 |
> | Fecha caducidad (fabricante) | 2026-01-15 |
> | Ubicación | Congelador, caja A |
> | Cantidad inicial | 10 sobres |
> | Cantidad actual | 7 sobres |
> | Notas | Probado 2024-03: funciona bien |
> | --- | **VERIFICACIÓN PERIÓDICA:** |
> | Frecuencia | Acción |
> | Cada 6 meses | Revisar inventario, verificar fechas |
> | Anualmente | Probar viabilidad de lotes más antiguos |
> | Al usar | Registrar cantidad usada |
> | Al comprar | Registrar nuevo lote, rotar posición |
---

## 🧬 12.0 CREACIÓN DE COLECCIÓN DE MICROORGANISMOS

### 12.1 El Concepto de "Banco Genético" Casero

> [!quote] Preservar la Diversidad Microbiana
> 
> *"En un escenario de colapso, tu colección de microorganismos es tan valiosa como tu semillero. Así como guardas semillas de variedades importantes, debes guardar cultivos de microorganismos esenciales. Cada sobre de cultivo liofilizado, cada frasco de esporas, cada cepa que logres propagar es un recurso irremplazable."*

```mermaid
graph TB
    subgraph "🏦 BANCO DE MICROORGANISMOS CASERO"

        subgraph "NIVEL 1: Stock Comercial"
            S1["📦 Liofilizados<br/>(congelador)"]
            S2["📦 Respaldo sellado<br/>(no abrir hasta necesario)"]
        end

        subgraph "NIVEL 2: Cultivos Activos"
            C1["🧫 Cultivos de trabajo<br/>(refrigerador, uso mensual)"]
            C2["🧫 Cultivos respaldo<br/>(refrigerador, respaldo)"]
        end

        subgraph "NIVEL 3: Preservación"
            P1["❄️ Congelados<br/>(largo plazo)"]
            P2["🏜️ Esporas secas<br/>(medio plazo)"]
        end

        subgraph "NIVEL 4: Fuentes Vivas"
            F1["🧀 Queso madre<br/>(corteza activa)"]
            F2["🧂 Salmuera activa<br/>(flora de lavado)"]
            F3["🌿 Fuentes naturales<br/>(plantas, ambiente)"]
        end

    end

    S1 --> C1
    S2 -.->|"emergencia"| C1
    C1 --> P1
    C1 --> P2
    C2 --> P1
    F1 --> C1
    F2 --> C1
```

---

### 12.2 Establecimiento de la Colección

> [!abstract]- 📋 PROTOCOLO: Establecer Colección de Microorganismos
> 
> **Código:** COL-NTA-6.7.0c-001
> 
> **FASE 1: ADQUISICIÓN (Pre-Colapso)**
> 
> | Prioridad | Organismo |
> |---|---|
> | Acción | 1 |
> | *P. camemberti* | Comprar 15-20 sobres, almacenar congelado |
> | 1 | *P. roqueforti* |
> | Comprar 15-20 sobres, almacenar congelado | 1 |
> | *G. candidum* | Comprar 10-15 sobres, almacenar congelado |
> | 2 | *B. linens* / mezcla |
> | Comprar 10-15 sobres | 2 |
> | PAB (*P. freudenreichii*) | Comprar 20-30 sobres (difícil propagar) |
> | 3 | Cultivos especiales |
> | Según estilos de queso deseados | --- |
> | **FASE 2: ACTIVACIÓN Y PROPAGACIÓN** | Para cada organismo: |
> | 1.  **Activar UN sobre** del stock comercial | 2.  **Propagar** en medio apropiado |
> | 3.  **Verificar viabilidad** (crece correctamente) | 4.  **Crear respaldos:** |
>     -   2-3 tubos en refrigerador (uso)
>     -   3-5 alícuotas congeladas (respaldo)
>     -   Esporas secas si es moho (respaldo adicional)
> | 5.  **Documentar** todo el proceso | --- | **FASE 3: ESTABLECER FUENTES RENOVABLES** |
> |---|---|---|
> | Organismo | Fuente Renovable | Método |
> | *P. camemberti* | Corteza de Camembert propio | Raspar, propagar |
> | *P. roqueforti* | Venas de queso azul propio | Extraer, propagar |
> | *G. candidum* | Superficie de quesos propios | Raspar, propagar |
> | *B. linens* | Salmuera de lavado activa | Mantener en uso |
> | Flora mixta | Ambiente de cava establecida | Auto-perpetuante |
> | --- | **FASE 4: DOCUMENTACIÓN** | Para cada cepa en la colección: |
> ``` FICHA DE CEPA
> 
> ┌─────────────────────────────────────────────────────┐ │ CÓDIGO: PC-001 │ │ ORGANISMO: Penicillium camemberti │ │ ORIGEN: Cultivo comercial (Fromagex, lote XXX) │ │ FECHA AISLAMIENTO: 2024-03-15 │ │ VERIFICADO: Sí - produce corteza blanca correcta │ │ │ │ UBICACIONES DE STOCK: │ │ - Congelador A, caja 2, posición 3 (5 tubos) │ │ - Refrigerador, estante 2 (2 tubos activos) │ │ - Esporas secas, frasco E-PC-001 │ │ │ │ ÚLTIMO SUBCULTIVO: 2024-05-20 │ │ PRÓXIMO SUBCULTIVO: 2024-07-20 │ │ │ │ NOTAS: Buena esporulación, color blanco puro │ └─────────────────────────────────────────────────────┘ ```

---

### 12.3 Mantenimiento a Largo Plazo

> [!abstract]- 🔄 Calendario de Mantenimiento de Colección
> 
> **RUTINA MENSUAL:**
> 
> Semana
> 
> | Acción | 1 |
> |---|---|
> | Verificar cultivos activos (refrigerador) | 2 |
> | Subcultivar si necesario (>2 meses antigüedad) | 3 |
> | Verificar aspecto de stock congelado | 4 |
> | Actualizar registros | --- |
> | **RUTINA TRIMESTRAL:** | Acción |
> | Inventario completo de stock | Descongelar y probar una alícuota de cada cepa |
> | Renovar cultivos activos de respaldo | Preparar nuevas alícuotas congeladas si stock bajo |
> | --- | **RUTINA ANUAL:** |
> | Acción | Evaluación completa de viabilidad |
> | Renovar esporas secas | Considerar adquisición de nuevos lotes comerciales (si disponible) |
> | Revisar y actualizar documentación | --- |
> | **SEÑALES DE ALERTA:** | Señal |
> | Significado | Acción |
> | Cultivo no crece al subcultivar | Cepa muerta o muy débil |
> | Usar respaldo, investigar causa | Cambio de color/aspecto |
> | Posible contaminación o mutación | Verificar pureza, usar respaldo |
> | Pérdida de características | Degeneración |
> | Volver a cepa más antigua | Stock bajo (< 3 alícuotas) |
> | Riesgo de perder cepa | Propagar y crear más respaldos |
---

### 12.4 Escenario de Pérdida Total: Recuperación

> [!abstract]- 🆘 Protocolo de Emergencia: Pérdida de Colección
> 
> | Si se pierde toda la colección (desastre, fallo de congelador, etc.): | **PASO 1: EVALUAR RECURSOS RESTANTES** | Recurso | Acción | ¿Queda algún sobre comercial? |
> |---|---|---|---|---|
> | Usar para reiniciar | ¿Hay quesos propios maduros? | Aislar microorganismos | ¿Hay quesos comerciales disponibles? | Usar como fuente |
> | ¿Otros productores en la comunidad? | Intercambiar cultivos | --- | **PASO 2: PRIORIZAR RECUPERACIÓN** | Prioridad |
> | Organismo | Fuente Alternativa Más Probable | 1 | *G. candidum* | Quesos propios, leche cruda |
> | 2 | *P. camemberti* | Camembert/Brie comercial | 3 | *P. roqueforti* |
> | Cualquier queso azul comercial | 4 | *B. linens* | Queso de corteza lavada, salmuera vieja | 5 |
> | PAB | Muy difícil; queso suizo (baja viabilidad) | --- | **PASO 3: AISLAMIENTO DE EMERGENCIA** | Ver protocolos de aislamiento en secciones 3.6, 4.4, 6.5. |
> | --- | **PASO 4: FUENTES NATURALES EXTREMAS** | Si no hay quesos comerciales disponibles: | Organismo | Fuente Natural |
> | Viabilidad | *G. candidum* | Leche cruda fermentada, suelo | ⭐⭐⭐ Media | *Penicillium* spp. |
> | Pan mohoso, frutas mohosas | ⭐⭐ Baja (no será la especie exacta) | Levaduras | Frutas fermentadas, kéfir | ⭐⭐⭐ Media |
> | Bacterias superficie | Difícil sin fuente láctea | ⭐ Muy baja | > [!warning] Riesgo de Fuentes Silvestres | > |
> > Los mohos aislados de fuentes no lácteas (pan, frutas) probablemente NO serán *P. camemberti* o *P. roqueforti* exactamente. Pueden funcionar para producir quesos con corteza/vetas, pero:
> > 
> > -   El resultado será diferente
> > -   Existe riesgo (bajo) de especies productoras de micotoxinas
> > -   Solo usar como último recurso

---

## 📚 13.0 CONEXIONES Y REFERENCIAS

### 13.1 Mapa de Conexiones del Documento

```mermaid
graph TB
    subgraph "📍 POSICIÓN EN LA ESTRUCTURA DEL CAPÍTULO 6-B"
        PC["📖 PC-6.7<br/>Protocolo Maestro<br/>Principios de la Leche"]

        NTA_A["📄 NTA-6.7.0a<br/>Cultivos Mesófilos"]

        NTA_B["📄 NTA-6.7.0b<br/>Cultivos Termófilos"]

        NTA_C["📄 NTA-6.7.0c<br/>Microorganismos de<br/>Maduración<br/>(ESTE DOCUMENTO)"]

        NTA_D["📄 NTA-6.7.0d<br/>Coagulantes y Cuajos"]

        PCT1["⚙️ PC-6.7-T1<br/>Cultivos Madre"]

        NPE5["📋 NPE-6.7.5<br/>Queso Curado"]

        NTA_F["📄 NTA-6.7.0f<br/>Cava de Maduración"]
    end

    PC --> NTA_A
    PC --> NTA_B
    PC --> NTA_C
    PC --> NTA_D

    NTA_A -.->|"fermentación<br/>primaria"| NTA_C
    NTA_B -.->|"fermentación<br/>primaria"| NTA_C
    NTA_C -->|"aplicación"| NPE5
    NTA_C -->|"requiere"| NTA_F
    NTA_C -.->|"propagación"| PCT1
```

---

### 13.2 Tabla de Enlaces Internos

> [!abstract]- 🔗 Referencias Cruzadas Completas
> 
> **DOCUMENTOS PADRE:**
> 
> | Código | Título | Relación |
> |---|---|---|
> | `[[PC-6.7]]` | Principios de la Leche y Ecosistema Microbiano | Protocolo maestro que contiene esta NTA |
> | `[[PC-6.7]]` §3.6 | Sección de Microorganismos de Maduración | Base teórica expandida aquí |
> | --- | **DOCUMENTOS HERMANOS:** | Código |
> | Título | Relación | `[[NTA-6.7.0a]]` |
> | Catálogo de Cultivos Mesófilos | Fermentación primaria, precede maduración | `[[NTA-6.7.0b]]` |
> | Catálogo de Cultivos Termófilos | Fermentación primaria, precede maduración | `[[NTA-6.7.0d]]` |
> | Coagulantes y Cuajos | Complemento para fabricación de queso | `[[NTA-6.7.0e]]` |
> | Conservación Sin Refrigeración | Métodos post-maduración | `[[NTA-6.7.0f]]` |
> | Construcción de Cava de Maduración | Infraestructura necesaria | --- |
> | **DOCUMENTOS QUE USAN ESTA NTA:** | Código | Título |
> | Cómo Usa Esta NTA | `[[NPE-6.7.4]]` | Producción de Queso Fresco |
> | Referencia si se desea madurar | `[[NPE-6.7.5]]` | Producción de Queso Curado |
> | **Aplicación principal** de esta NTA | `[[PC-6.7-T1]]` | Cultivos Madre |
> | Técnicas de propagación aplicables | --- | **CONCEPTOS BASE:** |
> | Código | Título | Relevancia |
> | `[[CON-12]]` | Principios de Fermentación | Base conceptual |
> | `[[CON-13]]` | Bacterias Ácido-Lácticas | Precursores a maduración |
---

### 13.3 Referencias Bibliográficas

> [!abstract]- 📚 Bibliografía Específica de Esta Nota
> 
> **TEXTOS FUNDAMENTALES:**
> 
> 1.  Donnelly, C.W. (Ed.). (2014). *Cheese and Microbes*. ASM Press.
>     -   Capítulos sobre microbiota de maduración
>     -   Estudios de diversidad microbiana en quesos artesanales
> 2.  Fox, P.F., Guinee, T.P., Cogan, T.M., & McSweeney, P.L.H. (2017). *Fundamentals of Cheese Science* (2nd ed.). Springer.
>     -   Capítulo 12: Microbiology of Cheese Ripening
>     -   Capítulo 13: Biochemistry of Cheese Ripening
> 3.  Beresford, T.P., Fitzsimons, N.A., Brennan, N.L., & Cogan, T.M. (2001). Recent advances in cheese microbiology. *International Dairy Journal*, 11(4-7), 259-274.
> 
> ---
> 
> **MOHOS Y LEVADURAS:**
> 
> 4.  Frisvad, J.C., & Samson, R.A. (2004). Polyphasic taxonomy of *Penicillium* subgenus *Penicillium*. *Studies in Mycology*, 49, 1-174.
>     
> 5.  Boutrou, R., & Guéguen, M. (2005). Interests in *Geotrichum candidum* for cheese technology. *International Journal of Food Microbiology*, 102(1), 1-20.
>     
> 6.  Leclercq-Perlat, M.N., Oumer, A., Bergère, J.L., Spinnler, H.E., & Corrieu, G. (1999). Growth of *Debaryomyces hansenii* on a bacterial surface-ripened soft cheese. *Journal of Dairy Research*, 66(2), 271-281.
>     
> 
> ---
> 
> **BACTERIAS DE SUPERFICIE:**
> 
> 7.  Brennan, N.M., Ward, A.C., Beresford, T.P., Fox, P.F., Goodfellow, M., & Cogan, T.M. (2002). Biodiversity of the bacterial flora on the surface of a smear cheese. *Applied and Environmental Microbiology*, 68(2), 820-830.
>     
> 8.  Rattray, F.P., & Fox, P.F. (1999). Aspects of enzymology and biochemical properties of *Brevibacterium linens* relevant to cheese ripening. *Journal of Dairy Science*, 82(5), 891-909.
>     
> 
> ---
> 
> **PROPIONIBACTERIAS:**
> 
> 9.  Thierry, A., Maillard, M.B., & Yvon, M. (2002). Conversion of L-leucine to isovaleric acid by *Propionibacterium freudenreichii* TL 34 and ITGP23. *Applied and Environmental Microbiology*, 68(2), 608-615.
>     
> 10.  Fröhlich-Wyder, M.T., & Bachmann, H.P. (2004). Cheeses with propionic acid fermentation. In *Cheese: Chemistry, Physics and Microbiology* (3rd ed., Vol. 2, pp. 141-156). Elsevier.
>     
> 
> ---
> 
> **RECURSOS PRÁCTICOS:**
> 
> 11.  Caldwell, G. (2012). *Mastering Artisan Cheesemaking*. Chelsea Green Publishing.
>     -   Capítulos sobre cultivos y maduración
>     -   Enfoque práctico para pequeña escala
> 12.  Kindstedt, P.S. (2012). *Cheese and Culture: A History of Cheese and its Place in Western Civilization*. Chelsea Green Publishing.
>     -   Contexto histórico de estilos de queso
> 13.  Carroll, R. (2002). *Home Cheese Making* (3rd ed.). Storey Publishing.
>     -   Introducción accesible a técnicas básicas

---

## 📑 14.0 CIERRE DEL DOCUMENTO

### 14.1 Resumen Ejecutivo

> [!info] Síntesis de Contenidos
> 
> Esta Nota Técnica Atómica ha cubierto exhaustivamente los **microorganismos de maduración** esenciales para la producción de quesos artesanales en un escenario de autosuficiencia:
> 
> | Sección | Contenido Principal |
> |---|---|
> | **Mohos** | *P. camemberti* (corteza blanca), *P. roqueforti* (venas azules) |
> | **Levaduras** | *G. candidum* (preparador), *D. hansenii* (halotolerante) |
> | **Bacterias de superficie** | *B. linens* y corineformes (corteza lavada) |
> | **Propionibacterias** | *P. freudenreichii* (ojos de queso suizo) |
> | **Aplicaciones** | Fichas por tipo de queso |
> | **Troubleshooting** | Matriz de diagnóstico y soluciones |
> | **Preservación** | Métodos de stockeo y colección |
---

### 14.2 Puntos Críticos para Memorizar

> [!warning] LO QUE NO DEBES OLVIDAR
> 
> 1.  **Sin *G. candidum*, no hay corteza lavada** — es el "preparador del terreno" que sube el pH
>     
> 2.  **Sin pinchado, no hay queso azul** — *P. roqueforti* necesita oxígeno
>     
> 3.  **Sin fase cálida, no hay ojos** — las propionibacterias necesitan 20-24°C para producir CO₂
>     
> 4.  **El pH es la llave** — cada microorganismo tiene su rango de pH
>     
> 5.  **Stockear ANTES del colapso** — los cultivos comerciales son finitos
>     
> 6.  **Aprender a propagar ANTES** — la práctica antes de la necesidad
>     

---

### 14.3 Verificación de Completitud

> [!success] ✅ Checklist de Contenido Cubierto
> 
> -   [x]  Definición y clasificación de microorganismos de maduración
> -   [x]  *Penicillium camemberti*: perfil completo, aplicaciones
> -   [x]  *Penicillium roqueforti*: perfil completo, técnica de pinchado
> -   [x]  *Geotrichum candidum*: rol crítico, formas, obtención
> -   [x]  Otras levaduras queseras
> -   [x]  *Brevibacterium linens*: perfil, compuestos aromáticos
> -   [x]  Bacterias corineformes del complejo de superficie
> -   [x]  *Propionibacterium freudenreichii*: formación de ojos, fase cálida
> -   [x]  Tablas resumen maestras
> -   [x]  Fichas de aplicación por tipo de queso
> -   [x]  Troubleshooting completo
> -   [x]  Stockeo y preservación a largo plazo
> -   [x]  Creación de colección de microorganismos
> -   [x]  Referencias bibliográficas

---

### 14.4 Declaración de Cierre

> [!quote] Reflexión Final
> 
> *"Los microorganismos de maduración son los verdaderos artistas del queso. El quesero prepara el lienzo —la cuajada—, pero son los mohos, levaduras y bacterias quienes pintan la obra final durante semanas, meses o años de paciente trabajo. Comprender a estos aliados invisibles es la diferencia entre fabricar queso y crear queso."*
> 
> *"En un mundo post-colapso, tu colección de microorganismos será uno de tus recursos más preciados. Cuídala como cuidas tus semillas, tu agua, tu conocimiento. Porque sin estos pequeños organismos, el arte del queso madurado se perdería para siempre*
