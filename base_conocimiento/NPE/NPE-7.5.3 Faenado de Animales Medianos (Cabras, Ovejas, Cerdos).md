---
id: NPE-7.5.3
titulo: Faenado de Animales Medianos (Cabras, Ovejas, Cerdos)
subtitulo: Procedimiento general para animales de 20-100 kg
tipo: NPE
capitulo: "7"
seccion: 7.5.3
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-24
fecha_modificacion: 2026-02-12
prioridad: ALTA
nivel_criticidad: VITAL
complejidad: Avanzado
dificultad: Alta
nivel_riesgo: Alto
categorias:
  - Producción Animal
  - Faenado
  - Animales Medianos
  - Procesamiento de Carne
tags:
  - piedra-rosetta
  - faenado-cabras
  - faenado-ovejas
  - faenado-cerdos
  - despiece
  - eviscerado
alias:
  - Faenado de Cabras
  - Faenado de Ovejas
  - Procesamiento Animales Medianos
  - Medium Animal Slaughter
conexiones:
  padre:
    - "[[PC-7.5]]"
  hermanas:
    - "[[NPE-7.5.1]]"
    - "[[NPE-7.5.2]]"
    - "[[NPE-7.5.4]]"
    - "[[NPE-7.5.5]]"
  hijas: []
protocolo_padre: "[[PC-7.5]]"
prerequisitos:
  - "[[PC-7.5]]"
  - "[[NPE-7.5.1]]"
  - "[[NPE-7.5.2]]"
conceptos_relacionados:
  - "[[CON-52]]"
  - "[[CON-53]]"
  - "[[CON-54]]"
usado_en:
  - "[[NPE-7.6.2]]"
  - "[[NPE-6.2.3]]"
  - "[[NPE-6.5.1]]"
advertencia: |
  Requiere sistema de izado para manejo seguro.
  Cerdos requieren escaldado/chamuscado en lugar de
  desollado. El ayuno pre-sacrificio (12-24h) facilita
  el eviscerado. Requiere más de una persona.
con o_aplicacion: |
  Procedimiento para sacrificio y faenado de animales
  medianos. Cubre principios comunes con variaciones
  específicas por especie. Base para protocolos
  detallados de bovinos y porcinos.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion:
    - Costa (0-500 msnm)
    - Sierra (2000-3500 msnm)
    - Amazonía (200-1000 msnm)
clima_optimo:
  temperatura: 10-15°C ideal
  humedad_relativa: ""
requerimientos:
  tiempo_total: 2-4 horas por animal
  tiempo_estimado: 3 horas
  personas_requeridas: 2
  materiales_criticos:
    - Sistema de izado
    - Cuchillos especializados
    - Agua abundante
    - Área de trabajo amplia
  herramientas:
    - Pistola de perno cautivo o mazo
    - Cuchillos de carnicero
    - Sierra de huesos
    - Ganchos y poleas
  conocimientos_previos:
    - "[[PC-7.5]]"
    - "[[NPE-7.5.1]]"
relevancia_supervivencia:
  justificacion: |
    Los animales medianos proporcionan cantidades
    significativas de carne para conservación.
    Su procesamiento requiere habilidades y
    equipamiento específico.
  valor_estrategico:
    - Mayor volumen de carne
    - Cueros y pieles valiosos
    - Grasa para múltiples usos
  vida_util: Permanente (conocimiento)
riesgos_principales:
  - Lesiones por peso del animal
  - Contaminación por vísceras
  - Deterioro por temperatura
bibliografia:
  - Basic Butchering of Livestock & Game
  - FAO Slaughter Guidelines
fuentes_tradicionales: Tradición de matarife rural
bibliografia_detectada:
---
---
# 🐐🐑🐷 NPE-7.5.3: Faenado de Animales Medianos

## _Cabras, Ovejas y Cerdos: Procedimiento Completo para Animales de 20-100 kg_

---

> [!quote] **Voz del Instructor**
> 
> _"Faenar un animal mediano no es simplemente escalar lo que aprendiste con pollos y pavos. Es un trabajo completamente diferente que requiere fuerza, conocimiento anatómico, y sobre todo, respeto por la vida que estás tomando. Un cerdo de 80 kilos puede alimentar a una familia durante un mes entero si lo procesas bien. Desperdiciarlo por ignorancia o descuido es un pecado contra la supervivencia. Aquí no hay supermercado que te rescate. Lo que hagas con este animal determinará si tu gente come o pasa hambre."_
> 
> — **Manual de Supervivencia Post-Guerra, Volumen II**

---

## 📑 Índice de Navegación

> [!tip]- **🗺️ Navegación Rápida del Documento** _(Click para expandir)_
> 
> **PARTE 1 - Fundamentos y Preparación**
> 
> - [[#1. Resumen Rápido (30 Segundos)]]
> - [[#2. Advertencias Críticas]]
> - [[#3. Las Tres Especies Diferencias Fundamentales]]
> - [[#4. Anatomía Comparada]]
> - [[#5. Prerrequisitos y Equipamiento]]
> 
> **PARTE 2 - Preparación y Sacrificio**
> 
> - [[#6. Fase 1 Preparación Pre-Sacrificio]]
> - [[#7. Fase 2 Aturdimiento]]
> - [[#8. Fase 3 Sacrificio y Desangrado]]
> 
> **PARTE 3 - Procesamiento del Cuerpo**
> 
> - [[#9. Fase 4A Desollado (Cabras y Ovejas)]]
> - [[#10. Fase 4B Escaldado y Pelado (Cerdos)]]
> - [[#11. Fase 5 Eviscerado]]
> 
> **PARTE 4 - Despiece y Subproductos**
> 
> - [[#12. Fase 6 División de la Canal]]
> - [[#13. Fase 7 Despiece Básico]]
> - [[#14. Aprovechamiento de Subproductos]]
> 
> **PARTE 5 - Troubleshooting, Casos Prácticos y Anexos**
> 
> - [[#15. Troubleshooting Completo]]
> - [[#16. Casos Prácticos]]
> - [[#17. Métricas de Éxito]]
> - [[#18. Principios Transmisibles]]
> - [[#19. Anexos y Tablas de Referencia]]
> - [[#20. Metadatos del Protocolo]]

---

## 1. Resumen Rápido (30 Segundos)

> [!abstract] **⚡ RESUMEN EJECUTIVO**
> 
> |Aspecto|Detalle|
> |---|---|
> |**¿Qué es?**|Procedimiento para sacrificar y procesar cabras, ovejas y cerdos|
> |**¿Por qué importa?**|Un animal = 15-60 kg de carne + cuero + grasa + vísceras|
> |**¿Cuánto toma?**|2-4 horas por animal (promedio 3 horas)|
> |**¿Cuántas personas?**|MÍNIMO 2 personas (3 recomendado)|
> |**Diferencia clave**|Cabras/ovejas se DESOLLAN, cerdos se ESCALDAN|
> |**Lo más crítico**|Aturdimiento efectivo + izado seguro + no romper vísceras|
> |**Error fatal**|Animal mal aturdido = peligro + sufrimiento + mala carne|

---

## 2. Advertencias Críticas

> [!danger] **☠️ PELIGROS QUE PUEDEN CAUSAR MUERTE O LESIÓN GRAVE**
> 
> ### ⚡ ANIMAL MAL ATURDIDO
> 
> Un animal de 50-100 kg que recupera consciencia durante el proceso puede:
> 
> - Patear con fuerza suficiente para fracturar huesos
> - Morder (especialmente cerdos)
> - Derribarte y caer encima
> - Causar que sueltes el cuchillo hacia ti
> 
> **NUNCA** procedas al desangrado si hay CUALQUIER duda sobre el aturdimiento.
> 
> ---
> 
> ### 🏋️ LESIONES POR PESO
> 
> - Una cabra de 40 kg que cae puede fracturar un pie
> - Un cerdo de 80 kg puede aplastarte si falla el izado
> - Levantar repetidamente piezas pesadas causa lesiones de espalda
> 
> **SIEMPRE** usa sistema de izado mecánico. NUNCA dependas solo de fuerza humana.
> 
> ---
> 
> ### 🔪 CORTES GRAVES
> 
> Los cuchillos de carnicero son EXTREMADAMENTE afilados:
> 
> - Un corte profundo en antebrazo puede seccionar tendones
> - Un corte en muslo puede alcanzar la arteria femoral
> - La fatiga aumenta los accidentes
> 
> **REGLA ABSOLUTA:** Corta ALEJÁNDOTE de tu cuerpo, NUNCA hacia ti.

> [!warning] **⚠️ RIESGOS IMPORTANTES**
> 
> |Riesgo|Consecuencia|Prevención|
> |---|---|---|
> |Sistema de izado falla|Animal cae, lesiones|Probar con peso antes, usar respaldo|
> |Vísceras rotas|15-60 kg de carne contaminada|Cortes superficiales, ir lento|
> |Trabajo en calor >25°C|Carne se descompone en horas|Faenar en madrugada o noche|
> |Un solo operador|Imposible manejar peso, alto riesgo|SIEMPRE mínimo 2 personas|
> |Cuchillos sin filo|Mayor fuerza = mayor riesgo de accidente|Afilar constantemente|
> |Fatiga extrema|Errores, accidentes, descuidos|Descansos programados, rotar tareas|

> [!danger] **🦠 CONTAMINACIÓN Y ENFERMEDADES**
> 
> Los animales medianos tienen vísceras GRANDES con mucho contenido:
> 
> |Órgano|Contenido|Consecuencia si Rompes|
> |---|---|---|
> |**Rumen (cabra/oveja)**|5-15 litros de material vegetal fermentado|Olor terrible, contaminación masiva|
> |**Intestinos**|3-8 kg de materia fecal|Contaminación bacteriana severa|
> |**Vejiga**|0.5-2 litros de orina|Olor, sabor desagradable|
> |**Vesícula biliar**|50-150 ml de bilis|Amargura extrema en carne|
> 
> **Una ruptura = posible pérdida de todo el animal**

---

## 3. Las Tres Especies: Diferencias Fundamentales

> [!info] **🐐🐑🐷 POR QUÉ IMPORTAN LAS DIFERENCIAS**
> 
> Aunque el proceso general es similar, cada especie tiene características que requieren técnicas específicas:

### 3.1 Tabla Comparativa General

|Característica|🐐 CABRA|🐑 OVEJA|🐷 CERDO|
|---|---|---|---|
|**Peso típico adulto**|25-50 kg|30-60 kg|50-120 kg|
|**Peso faenado óptimo**|20-35 kg|25-45 kg|70-100 kg|
|**Tipo digestivo**|Rumiante (4 estómagos)|Rumiante (4 estómagos)|Monogástrico (1 estómago)|
|**Cobertura corporal**|Pelo corto|Lana densa|Cerdas (pelos gruesos)|
|**Procesamiento piel**|DESOLLAR|DESOLLAR|ESCALDAR + RASURAR|
|**Grasa corporal**|Escasa, en cavidad|Moderada, subcutánea|ABUNDANTE, en todo el cuerpo|
|**Dificultad desollado**|Media|Media-Alta (lana)|N/A (no se desolla)|
|**Rendimiento canal**|45-52%|42-50%|72-80%|
|**Cuero aprovechable**|Sí (fino)|Sí (con lana)|No (se consume)|
|**Olor característico**|Fuerte (macho cabrío)|Moderado (lanolina)|Bajo|
|**Temperatura escaldado**|N/A|N/A|60-65°C|

### 3.2 Diagrama de Decisión por Especie


```mermaid
flowchart TD
    A[🐾 Animal a Faenar] --> B{¿Qué especie?}
    
    B -->|🐐 Cabra| C[RUMIANTE]
    B -->|🐑 Oveja| C
    B -->|🐷 Cerdo| D[MONOGÁSTRICO]
    
    C --> E{Sistema digestivo}
    E --> F[4 estómagos<br>Rumen muy grande]
    F --> G[⚠️ CUIDADO:<br>Rumen tiene 5-15L<br>de material]
    G --> H[Proceso: DESOLLAR]
    H --> I[Producto: Cuero limpio<br>+ canal sin piel]
    
    D --> J{Sistema digestivo}
    J --> K[1 estómago<br>Menor volumen]
    K --> L[✓ Menor riesgo<br>de contaminación<br>por estómago]
    L --> M[Proceso: ESCALDAR]
    M --> N[Producto: Canal con piel<br>Cuero comestible]
    
    style C fill:#90EE90
    style D fill:#FFB6C1
    style H fill:#87CEEB
    style M fill:#DDA0DD
```

### 3.3 Características Específicas por Especie

> [!note]- **🐐 CABRA: Características Especiales** _(Click para expandir)_
> 
> **Anatomía distintiva:**
> 
> - Cuernos (en muchas razas) - pueden causar lesiones
> - Pezuñas muy duras y afiladas
> - Cuello largo y móvil
> - Piel fina y elástica - desollado más fácil
> 
> **Comportamiento:**
> 
> - Muy ágiles, pueden saltar y escapar
> - Machos cabríos pueden ser agresivos
> - Se estresan fácilmente - afecta calidad de carne
> 
> **Consideraciones de faenado:**
> 
> - El olor a "macho cabrío" está en la grasa subcutánea
> - Machos enteros: retirar glándulas odoríferas inmediatamente
> - Carne magra, poca grasa intramuscular
> - Cuero muy valorado (cabritilla)
> 
> **Rendimiento típico:**
> 
> |Peso vivo|Peso canal|Rendimiento|
> |---|---|---|
> |25 kg|11-13 kg|45-52%|
> |35 kg|16-18 kg|46-52%|
> |45 kg|21-24 kg|47-53%|

> [!note]- **🐑 OVEJA: Características Especiales** _(Click para expandir)_
> 
> **Anatomía distintiva:**
> 
> - Lana densa cubre todo el cuerpo (excepto cara y patas)
> - Cola puede ser larga o corta según raza
> - Grasa depositada en cola y alrededor de riñones
> - Cuernos en algunas razas (principalmente machos)
> 
> **Comportamiento:**
> 
> - Animales gregarios, se estresan solos
> - Generalmente dóciles
> - Pueden patear fuertemente hacia atrás
> 
> **Consideraciones de faenado:**
> 
> - La lana dificulta el desollado
> - Opción: esquilar antes del sacrificio (1-2 semanas antes ideal)
> - Lanolina (grasa de lana) tiene olor característico
> - Grasa de oveja es más "dura" (mayor punto de fusión)
> 
> **Rendimiento típico:**
> 
> |Peso vivo|Peso canal|Rendimiento|
> |---|---|---|
> |30 kg|13-15 kg|43-50%|
> |40 kg|18-20 kg|45-50%|
> |55 kg|25-28 kg|45-51%|
> 
> **Subproducto valioso:** Lana/vellón (si no se esquiló antes)

> [!note]- **🐷 CERDO: Características Especiales** _(Click para expandir)_
> 
> **Anatomía distintiva:**
> 
> - Sin cuernos ni defensas naturales (excepto colmillos en machos)
> - Capa gruesa de grasa subcutánea (tocino)
> - Piel gruesa con cerdas
> - Hocico fuerte y peligroso (pueden morder)
> - Cola corta enrollada
> 
> **Comportamiento:**
> 
> - Inteligentes y pueden ser impredecibles
> - Vocalizaciones fuertes (gritos)
> - Muy fuertes para su tamaño
> - Pueden morder con fuerza considerable
> 
> **Consideraciones de faenado:**
> 
> - NO se desolla - la piel se consume (chicharrón, cuero)
> - Se ESCALDA en agua caliente y se rasura/pela
> - Requiere MUCHA agua caliente (150-200 litros)
> - La grasa es el subproducto más valioso (manteca)
> - Proceso más largo pero mayor rendimiento
> 
> **Rendimiento típico (el más alto):**
> 
> |Peso vivo|Peso canal|Rendimiento|
> |---|---|---|
> |60 kg|45-48 kg|75-80%|
> |80 kg|60-64 kg|75-80%|
> |100 kg|76-82 kg|76-82%|
> 
> **Subproductos valiosos:**
> 
> - Manteca (grasa) - cocina, jabón, velas
> - Cuero/piel - comestible
> - Cerdas - cepillos (histórico)

### 3.4 Flujo de Trabajo Comparativo


```mermaid
flowchart LR
    subgraph "CABRA / OVEJA"
        A1[Aturdimiento] --> B1[Desangrado]
        B1 --> C1[DESOLLADO]
        C1 --> D1[Eviscerado]
        D1 --> E1[División canal]
        E1 --> F1[Canal + Cuero separados]
    end
    
    subgraph "CERDO"
        A2[Aturdimiento] --> B2[Desangrado]
        B2 --> C2[ESCALDADO]
        C2 --> D2[Depilado/Raspado]
        D2 --> E2[Chamuscado]
        E2 --> F2[Eviscerado]
        F2 --> G2[División canal]
        G2 --> H2[Canal con piel]
    end
```

---

## 4. Anatomía Comparada

### 4.1 Anatomía Externa

 

```
╔══════════════════════════════════════════════════════════════════════╗
║            ANATOMÍA EXTERNA: PUNTOS DE REFERENCIA                   ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   🐐 CABRA / 🐑 OVEJA (similar estructura)                          ║
║   ─────────────────────────────────────────                          ║
║                                                                      ║
║            Cuernos (si tiene)                                        ║
║                   │                                                  ║
║              ┌────┴────┐                                            ║
║             ╱  CABEZA   ╲                                           ║
║            │   ●    ●   │ ←── Ojos                                  ║
║             ╲    ▽    ╱                                              ║
║              └───┬────┘                                              ║
║    Zona de ────► │ ◄──── CUELLO (zona de corte                      ║
║    aturdimiento  │        para desangrado)                          ║
║                  │                                                   ║
║         ┌────────┴────────┐                                         ║
║        ╱                   ╲                                        ║
║   ┌───┤    LOMO/ESPALDA    ├───┐                                   ║
║   │   │                    │   │ ←── PALETA                        ║
║   │   │  ┌────────────┐    │   │     (pierna delantera)            ║
║   │   │  │  COSTILLAR │    │   │                                   ║
║   │   │  └────────────┘    │   │                                   ║
║   │   │                    │   │                                   ║
║   │    ╲    PANZA/VIENTRE ╱    │                                   ║
║   │     ╲    (vísceras)  ╱     │                                   ║
║   │      ╲              ╱      │                                   ║
║   │       └──────┬─────┘       │                                   ║
║   │              │             │                                   ║
║   │    ┌─────────┴─────────┐   │                                   ║
║   │    │      PIERNA       │   │ ←── PIERNA TRASERA                ║
║   │    │     (jamón/       │   │     (mayor masa muscular)         ║
║   │    │    pernil)        │   │                                   ║
║   │    └─────────┬─────────┘   │                                   ║
║   │              │             │                                   ║
║   └──────────────┼─────────────┘                                   ║
║               ┌──┴──┐                                               ║
║               │PATAS│ ←── Pezuñas                                  ║
║               └─────┘                                               ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   🐷 CERDO (estructura diferente)                                   ║
║   ────────────────────────────────                                   ║
║                                                                      ║
║              ┌──────────┐                                           ║
║             ╱   CABEZA   ╲                                          ║
║            │  ▭     ▭    │ ←── Orejas grandes                      ║
║            │    ═══      │ ←── Hocico/trompa                       ║
║             ╲           ╱                                           ║
║              └────┬────┘                                            ║
║     Zona de ────► │ ◄──── CUELLO (papada gruesa,                   ║
║     aturdimiento  │        grasa abundante)                         ║
║                   │                                                  ║
║         ┌─────────┴─────────┐                                       ║
║        ╱░░░░░░░░░░░░░░░░░░░░░╲ ←── TOCINO (grasa dorsal)           ║
║   ┌───┤░░░░░░░░░░░░░░░░░░░░░░├───┐                                 ║
║   │   │     LOMO/ESPALDA     │   │                                 ║
║   │   │  ┌────────────────┐  │   │                                 ║
║   │   │  │   COSTILLAS    │  │   │ ←── PALETA                      ║
║   │   │  │   + PANCETA    │  │   │                                 ║
║   │   │  └────────────────┘  │   │                                 ║
║   │    ╲░░░ PANZA/VIENTRE ░░╱    │                                 ║
║   │     ╲░░░░░░░░░░░░░░░░░╱      │                                 ║
║   │      ╲              ╱        │                                 ║
║   │       └─────┬──────┘         │                                 ║
║   │    ┌────────┴────────┐       │                                 ║
║   │    │     JAMÓN/      │       │ ←── Mayor masa muscular        ║
║   │    │     PERNIL      │       │     + capa de grasa             ║
║   │    │                 │       │                                 ║
║   │    └────────┬────────┘       │                                 ║
║   └─────────────┼────────────────┘                                 ║
║              ┌──┴──┐       ╭─╮                                      ║
║              │PATAS│       │~│ ←── Cola (corta, enrollada)         ║
║              └─────┘       ╰─╯                                      ║
║                                                                      ║
║   ░░░ = Zonas con grasa abundante (tocino/manteca)                 ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 4.2 Puntos Críticos para Sacrificio

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              PUNTOS DE ATURDIMIENTO Y DESANGRADO                    ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   ZONA DE ATURDIMIENTO (vista frontal de la cabeza)                 ║
║   ──────────────────────────────────────────────────                 ║
║                                                                      ║
║   🐐 CABRA              🐑 OVEJA             🐷 CERDO               ║
║                                                                      ║
║    Cuerno              Sin cuerno            Oreja                   ║
║      ╲│╱                   │                  ╱│                     ║
║   ┌───┴───┐            ┌───┴───┐          ┌──┴───┐                  ║
║   │ ●   ● │            │ ●   ● │          │▭    ▭│                  ║
║   │       │            │       │          │      │                  ║
║   │   ◆   │            │   ◆   │          │  ◆   │                  ║
║   │       │            │       │          │ ═══  │                  ║
║   │  ▼▼▼  │            │  ▼▼▼  │          │      │                  ║
║   └───────┘            └───────┘          └──────┘                  ║
║                                                                      ║
║   ◆ = PUNTO DE ATURDIMIENTO                                         ║
║                                                                      ║
║   CABRA: Intersección de líneas imaginarias                         ║
║          ojo izq → base cuerno der                                  ║
║          ojo der → base cuerno izq                                  ║
║          (o centro de frente si sin cuernos)                        ║
║                                                                      ║
║   OVEJA: Centro de la frente, ligeramente arriba                   ║
║          de la línea de los ojos                                    ║
║          (más arriba que en cabras)                                 ║
║                                                                      ║
║   CERDO: 2-3 cm ARRIBA de la línea de los ojos                     ║
║          en la línea media del cráneo                               ║
║          (el cráneo es más grueso, golpe más fuerte)               ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   ZONA DE DESANGRADO (vista lateral del cuello)                     ║
║   ──────────────────────────────────────────────                     ║
║                                                                      ║
║          CABEZA                                                      ║
║            │                                                         ║
║            │    ←── Mandíbula                                       ║
║        ┌───┴───┐                                                    ║
║        │       │                                                    ║
║   ═════╪═══════╪═════  ←── ZONA DE CORTE                           ║
║        │▓▓▓▓▓▓▓│            Justo debajo de mandíbula              ║
║        │▓▓▓▓▓▓▓│            Cortar venas yugulares                 ║
║        │       │            y arterias carótidas                    ║
║        │       │                                                    ║
║        └───────┘                                                    ║
║            │                                                         ║
║         CUERPO                                                       ║
║                                                                      ║
║   ▓▓▓ = Zona con vasos sanguíneos principales                      ║
║                                                                      ║
║   PROFUNDIDAD DEL CORTE:                                            ║
║   • Cabra: 4-6 cm                                                   ║
║   • Oveja: 4-6 cm                                                   ║
║   • Cerdo: 5-8 cm (cuello más grueso, más grasa)                   ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 4.3 Anatomía Interna (Cavidad Abdominal)

 

```
╔══════════════════════════════════════════════════════════════════════╗
║                    CAVIDAD ABDOMINAL COMPARADA                      ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   🐐 CABRA / 🐑 OVEJA (RUMIANTES)                                   ║
║   ─────────────────────────────────                                  ║
║                                                                      ║
║        HACIA CABEZA                      HACIA COLA                 ║
║             │                                 │                      ║
║   ┌─────────┴─────────────────────────────────┴─────────┐           ║
║   │                                                      │           ║
║   │   ┌──────────────────────────────────────────────┐  │           ║
║   │   │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  │           ║
║   │   │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  │           ║
║   │   │░░░░░░░░░░░░░ RUMEN ░░░░░░░░░░░░░░░░░░░░░░░░░│  │ ←── RUMEN ║
║   │   │░░░░░░░░░░░ (5-15 litros) ░░░░░░░░░░░░░░░░░░░│  │    ENORME ║
║   │   │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  │           ║
║   │   │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  │           ║
║   │   └──────────────────────────────────────────────┘  │           ║
║   │         │           │           │                    │           ║
║   │    ┌────┴──┐   ┌────┴──┐   ┌────┴──┐                │           ║
║   │    │Retícu│   │Omaso  │   │Abomaso│                │           ║
║   │    │ lo   │   │(libro)│   │(cuajar│ ←── 4 estómagos║           ║
║   │    └──────┘   └───────┘   └───────┘                │           ║
║   │                    │                                │           ║
║   │    ┌───────────────┴────────────────────┐          │           ║
║   │    │▓▓▓▓▓▓▓▓▓ HÍGADO ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│          │           ║
║   │    │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│          │           ║
║   │    └────────────────┬───────────────────┘          │           ║
║   │                ┌────┴────┐                          │           ║
║   │                │VESÍCULA │ ←── ¡NO ROMPER!         │           ║
║   │                └─────────┘                          │           ║
║   │    ┌─────────────────────────────────────┐         │           ║
║   │    │~~~~~~~~ INTESTINOS ~~~~~~~~~~~~~~~~~│         │           ║
║   │    │~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~│         │           ║
║   │    └─────────────────────────────────────┘         │           ║
║   │                                                      │           ║
║   └──────────────────────────────────────────────────────┘           ║
║                                                                      ║
║   ⚠️ EL RUMEN OCUPA ~70% DE LA CAVIDAD ABDOMINAL                   ║
║      Es el órgano más grande y peligroso de romper                  ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   🐷 CERDO (MONOGÁSTRICO)                                           ║
║   ───────────────────────                                            ║
║                                                                      ║
║        HACIA CABEZA                      HACIA COLA                 ║
║             │                                 │                      ║
║   ┌─────────┴─────────────────────────────────┴─────────┐           ║
║   │                                                      │           ║
║   │   ┌──────────────┐                                  │           ║
║   │   │ ESTÓMAGO     │ ←── UN solo estómago            │           ║
║   │   │ (2-4 litros) │     Menor volumen que rumen     │           ║
║   │   └──────┬───────┘                                  │           ║
║   │          │                                          │           ║
║   │   ┌──────┴────────────────────────────────┐        │           ║
║   │   │▓▓▓▓▓▓▓▓▓▓▓ HÍGADO ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│        │           ║
║   │   │▓▓▓▓▓▓▓▓▓ (grande, multilobulado) ▓▓▓▓│        │           ║
║   │   └───────────────┬───────────────────────┘        │           ║
║   │              ┌────┴────┐                            │           ║
║   │              │VESÍCULA │ ←── ¡NO ROMPER!           │           ║
║   │              └─────────┘                            │           ║
║   │   ┌─────────────────────────────────────────┐      │           ║
║   │   │~~~~~~~~ INTESTINOS ~~~~~~~~~~~~~~~~~~~~│      │           ║
║   │   │~~~~~~~~ (más largos que rumiantes) ~~~~│      │           ║
║   │   │~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~│      │           ║
║   │   └─────────────────────────────────────────┘      │           ║
║   │                                                      │           ║
║   │   ┌─────────────────────────────────────────┐      │           ║
║   │   │▒▒▒▒▒▒▒▒ GRASA ABDOMINAL ▒▒▒▒▒▒▒▒▒▒▒▒▒▒│      │ ←── MANTECA║
║   │   │▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒│      │    (valiosa)║
║   │   └─────────────────────────────────────────┘      │           ║
║   │                                                      │           ║
║   └──────────────────────────────────────────────────────┘           ║
║                                                                      ║
║   ✓ Menor riesgo de contaminación masiva por estómago               ║
║   ✓ Pero intestinos muy largos - cuidado igual                      ║
║   ✓ Mucha grasa que aprovechar                                      ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

---

## 5. Prerrequisitos y Equipamiento

### 5.1 Conocimientos Previos Obligatorios

> [!warning] **📚 EXPERIENCIA REQUERIDA ANTES DE INTENTAR ESTO**
> 
> |Documento|Por Qué es Necesario|Nivel Requerido|
> |---|---|---|
> |[[PC-7.5]]|Marco ético y principios generales de faenado|Leído y comprendido|
> |[[NPE-7.5.1]]|Faenado de pollos - práctica básica|Mínimo 5 pollos faenados|
> |[[NPE-7.5.2]]|Faenado de pavos - escala intermedia|Mínimo 2 pavos faenados|
> |[[CON-52]]|Anatomía animal básica|Comprendido|
> |[[CON-53]]|Contaminación cruzada|Comprendido y aplicado|
> |[[CON-54]]|Cadena de frío improvisada|Comprendido|
> 
> **⚠️ NO INTENTES FAENAR UN ANIMAL MEDIANO SIN ESTA EXPERIENCIA**
> 
> Si nunca has faenado nada, comienza con pollos. Luego pavos. Luego considera animales medianos CON un mentor experimentado.

### 5.2 Equipo Esencial (Indispensable)

> [!danger] **🔴 SIN ESTOS ELEMENTOS NO PROCEDAS**

#### Sistema de Izado

 

```
╔══════════════════════════════════════════════════════════════════════╗
║                    SISTEMA DE IZADO BÁSICO                          ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   OPCIÓN A: POLIPASTO/TECLE MANUAL                                  ║
║   ─────────────────────────────────                                  ║
║                                                                      ║
║        ┌────────────────────────────┐                               ║
║        │      VIGA RESISTENTE       │ ←── Mínimo soportar 200 kg   ║
║        │   (madera gruesa, metal)   │                               ║
║        └────────────┬───────────────┘                               ║
║                     │                                                ║
║                ┌────┴────┐                                          ║
║                │ POLIPASTO│ ←── Capacidad mínima 150 kg             ║
║                │  MANUAL  │     Cadena o cable                      ║
║                └────┬────┘                                          ║
║                     │                                                ║
║               ╭─────┴─────╮                                         ║
║               │  GANCHO   │ ←── Gancho gambrel (separador)          ║
║               │  GAMBREL  │     Para patas traseras                 ║
║               ╰───────────╯                                         ║
║                     │                                                ║
║                ┌────┴────┐                                          ║
║                │ ANIMAL  │                                          ║
║                │ COLGADO │                                          ║
║                └─────────┘                                          ║
║                     │                                                ║
║               1.5-2 metros                                           ║
║                     │                                                ║
║               ─────────────                                          ║
║                  SUELO                                               ║
║                                                                      ║
║   ─────────────────────────────────────────────────────────────     ║
║                                                                      ║
║   OPCIÓN B: SISTEMA DE POLEAS SIMPLE                                ║
║   ─────────────────────────────────                                  ║
║                                                                      ║
║        ┌────────────────────────────┐                               ║
║        │         VIGA              │                                ║
║        └──────┬─────────────────────┘                               ║
║               │                                                      ║
║           ┌───┴───┐                                                 ║
║           │POLEA 1│ ←── Polea fija                                 ║
║           └───┬───┘                                                 ║
║               │ ╲                                                    ║
║               │  ╲                                                   ║
║               │   ╲                                                  ║
║           ┌───┴───┐╲                                                ║
║           │POLEA 2│ ╲ ←── Polea móvil                              ║
║           └───┬───┘  ╲                                              ║
║               │       ╲                                              ║
║          ┌────┴────┐   ╲                                            ║
║          │ GAMBREL │    ● ←── Punto de amarre                       ║
║          └────┬────┘      (para fijar cuando está alzado)           ║
║               │                                                      ║
║          ┌────┴────┐                                                ║
║          │ ANIMAL  │                                                ║
║          └─────────┘                                                ║
║                                                                      ║
║   VENTAJA: Con 2 poleas, la fuerza necesaria se reduce a la MITAD  ║
║   Con 3 poleas, a un TERCIO, etc.                                   ║
║                                                                      ║
║   ─────────────────────────────────────────────────────────────     ║
║                                                                      ║
║   OPCIÓN C: IMPROVISACIÓN CON ÁRBOL                                 ║
║   ────────────────────────────────                                   ║
║                                                                      ║
║                    🌳                                                ║
║                   ╱│╲                                                ║
║                  ╱ │ ╲                                               ║
║                 ╱  │  ╲                                              ║
║        ────────╱───┼───╲────────                                    ║
║               ╱    │    ╲                                            ║
║              ▼     │     ▼                                           ║
║                    │                                                 ║
║            ┌───────┴───────┐                                        ║
║            │  RAMA GRUESA  │ ←── Mínimo 15 cm diámetro             ║
║            │   (probada)   │     Probar con peso equivalente       ║
║            └───────┬───────┘                                        ║
║                    │                                                 ║
║               ┌────┴────┐                                           ║
║               │ CUERDA  │ ←── Cuerda gruesa, capacidad 200 kg      ║
║               │ + POLEA │                                           ║
║               └────┬────┘                                           ║
║                    │                                                 ║
║               ┌────┴────┐                                           ║
║               │ GAMBREL │                                           ║
║               └─────────┘                                           ║
║                                                                      ║
║   ⚠️ SIEMPRE probar el sistema con peso ANTES de usar              ║
║      (llenar bidón con agua = peso conocido)                        ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

#### Cuchillos Esenciales

> [!tip] **🔪 KIT MÍNIMO DE CUCHILLOS**
> 
> |Cuchillo|Hoja|Uso Principal|Alternativa|
> |---|---|---|---|
> |**Cuchillo de desangrado**|15-20 cm, punta afilada|Corte de garganta|Cuchillo de cocina largo|
> |**Cuchillo de desollar**|12-15 cm, curvo|Separar piel de carne|Cuchillo corto muy afilado|
> |**Cuchillo de carnicero**|20-25 cm, ancho, rígido|Cortar carne y articulaciones|Machete pequeño|
> |**Cuchillo de eviscerar**|10-15 cm, punta roma|Abrir cavidad sin perforar vísceras|Cuchillo con punta redondeada|
> 
> **CRÍTICO:** Todos deben estar EXTREMADAMENTE afilados. Un cuchillo sin filo es MÁS peligroso.

#### Herramientas de Aturdimiento

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              HERRAMIENTAS DE ATURDIMIENTO                           ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   OPCIÓN PREFERIDA: PISTOLA DE PERNO CAUTIVO                        ║
║   ───────────────────────────────────────────                        ║
║                                                                      ║
║        ┌─────────────────┐                                          ║
║        │    ▓▓▓▓▓▓▓▓▓▓   │                                          ║
║        │   ▓▓▓▓▓▓▓▓▓▓▓▓  │←── Cuerpo de la pistola                 ║
║        │  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │                                          ║
║        │ ▓▓▓▓▓▓▓┌───┐▓▓▓ │                                          ║
║        │ ▓▓▓▓▓▓▓│ ● │▓▓▓ │←── Gatillo                              ║
║        │ ▓▓▓▓▓▓▓└───┘▓▓▓ │                                          ║
║        │  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │                                          ║
║        │   ▓▓▓▓▓▓▓▓▓▓▓▓  │                                          ║
║        │    ▓▓▓▓▓▓▓▓▓▓   │                                          ║
║        └────────┬────────┘                                          ║
║                 │                                                    ║
║                 ▼                                                    ║
║            ┌────────┐                                               ║
║            │ PERNO  │ ←── Perno retráctil                          ║
║            │   ●    │     Sale y vuelve (no penetra)               ║
║            └────────┘     Causa concusión cerebral                  ║
║                                                                      ║
║   VENTAJA: Aturdimiento instantáneo y confiable                     ║
║   DESVENTAJA: Requiere cartuchos (consumible)                       ║
║               Puede no estar disponible post-colapso                ║
║                                                                      ║
║   ─────────────────────────────────────────────────────────────     ║
║                                                                      ║
║   OPCIÓN POST-COLAPSO: MAZO/MAZA                                    ║
║   ──────────────────────────────                                     ║
║                                                                      ║
║            ┌─────────────┐                                          ║
║            │             │                                          ║
║            │   CABEZA    │ ←── Peso: 1.5-3 kg                       ║
║            │   (hierro   │     Superficie plana                     ║
║            │   o piedra) │     NO afilada                           ║
║            │             │                                          ║
║            └──────┬──────┘                                          ║
║                   │                                                  ║
║                   │                                                  ║
║                   │ ←── Mango: 40-60 cm                             ║
║                   │     Madera resistente                           ║
║                   │                                                  ║
║                   │                                                  ║
║            ┌──────┴──────┐                                          ║
║            │    AGARRE   │                                          ║
║            └─────────────┘                                          ║
║                                                                      ║
║   TÉCNICA:                                                          ║
║   • Golpe ÚNICO, FUERTE, PRECISO                                    ║
║   • En el punto exacto de aturdimiento                              ║
║   • El animal debe colapsar INMEDIATAMENTE                          ║
║   • Si no colapsa → repetir INMEDIATAMENTE                          ║
║                                                                      ║
║   ⚠️ Requiere práctica y fuerza                                    ║
║   ⚠️ Error = sufrimiento animal y peligro para operador            ║
║                                                                      ║
║   ─────────────────────────────────────────────────────────────     ║
║                                                                      ║
║   ALTERNATIVA: CORTE DIRECTO (Solo si no hay otra opción)          ║
║   ──────────────────────────────────────────────────────            ║
║                                                                      ║
║   Algunas tradiciones realizan el sacrificio con corte              ║
║   directo sin aturdimiento previo (halal, kosher).                  ║
║                                                                      ║
║   Si se usa este método:                                            ║
║   • El corte debe ser INSTANTÁNEO y PROFUNDO                       ║
║   • Cuchillo EXTREMADAMENTE afilado                                 ║
║   • Cortar yugulares, carótidas, tráquea y esófago                 ║
║   • Inconsciencia en 10-15 segundos si se hace correctamente       ║
║                                                                      ║
║   ⚠️ Requiere habilidad considerable                                ║
║   ⚠️ Mayor riesgo de sufrimiento si se hace mal                    ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 5.3 Materiales Adicionales

> [!success]- **✅ LISTA COMPLETA DE MATERIALES** _(Click para expandir)_
> 
> #### Materiales Críticos
> 
> |Material|Cantidad|Especificación|
> |---|---|---|
> |Agua limpia|100-200 litros|Para lavado y escaldado (cerdo)|
> |Recipientes grandes|3-5|Para vísceras, sangre, carne|
> |Bolsas/lonas|2-3|Para piel/cuero y desechos|
> |Cuerda resistente|10-15 metros|Para atar patas, izado|
> |Ganchos en S|4-6|Para colgar piezas|
> 
> #### Para Cerdos (adicional)
> 
> |Material|Cantidad|Especificación|
> |---|---|---|
> |Agua caliente|150-200 litros|A 60-65°C|
> |Barril/tina grande|1|Para escaldado, capacidad 200+ litros|
> |Raspadores/cuchillas|2-3|Para remover cerdas|
> |Soplete o paja|1|Para chamuscar|
> 
> #### Herramientas Adicionales
> 
> |Herramienta|Uso|
> |---|---|
> |Sierra de huesos|Dividir canal, cortar huesos|
> |Hacha pequeña|Cortar huesos, articulaciones|
> |Chaira/piedra|Mantener filo durante trabajo|
> |Cubetas/baldes|Transportar agua, recoger sangre|
> |Mesa de trabajo|Superficie para despiece|
> |Balanza (si hay)|Pesar piezas|

### 5.4 Equipo de Protección Personal

> [!warning] **🛡️ PROTECCIÓN DEL OPERADOR**
> 
> |Equipo|Propósito|Alternativa Post-Colapso|
> |---|---|---|
> |Delantal impermeable|Proteger ropa de sangre|Plástico grueso, poncho viejo|
> |Botas de goma|Piso resbaloso con sangre|Botas impermeables cualquiera|
> |Guantes resistentes|Proteger manos de cortes|Guantes de cuero grueso|
> |Manga larga ajustada|Proteger brazos|Camisa de manga larga|
> |Cabello recogido|Evitar contaminación|Gorra, pañuelo|

### 5.5 Área de Trabajo

 

```
╔══════════════════════════════════════════════════════════════════════╗
║                    LAYOUT DEL ÁREA DE FAENADO                       ║
║                  (Para Animales Medianos)                            ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║                          ZONA DE IZADO                               ║
║                         ┌───────────┐                               ║
║                         │   VIGA/   │                               ║
║                         │  SOPORTE  │                               ║
║                         └─────┬─────┘                               ║
║                               │                                      ║
║                         ┌─────┴─────┐                               ║
║                         │  POLIPASTO │                               ║
║                         └─────┬─────┘                               ║
║                               │                                      ║
║                          ┌────┴────┐                                ║
║                          │ GANCHO  │ ←── Altura regulable           ║
║                          │ GAMBREL │     1.8-2.2 m del suelo        ║
║                          └────┬────┘                                ║
║                               │                                      ║
║                               ▼                                      ║
║   ┌─────────────────────────────────────────────────────────────┐   ║
║   │                    ZONA DE TRABAJO                          │   ║
║   │                    (piso con drenaje)                       │   ║
║   │                                                             │   ║
║   │   ┌─────────┐                              ┌─────────┐     │   ║
║   │   │  SANGRE │                              │ AGUA    │     │   ║
║   │   │ (balde) │                              │ LIMPIA  │     │   ║
║   │   └─────────┘                              └─────────┘     │   ║
║   │                                                             │   ║
║   │   ┌─────────────────────────────────────────────────┐      │   ║
║   │   │              MESA DE TRABAJO                    │      │   ║
║   │   │         (para despiece y vísceras)              │      │   ║
║   │   │                                                 │      │   ║
║   │   │  🔪 Cuchillos    📋 Recipientes vísceras       │      │   ║
║   │   │                                                 │      │   ║
║   │   └─────────────────────────────────────────────────┘      │   ║
║   │                                                             │   ║
║   │                                                             │   ║
║   │   ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    │   ║
║   │   │  VÍSCERAS   │    │  CARNE      │    │  DESECHOS   │    │   ║
║   │   │ COMESTIBLES │    │  LIMPIA     │    │  (alejado)  │    │   ║
║   │   └─────────────┘    └─────────────┘    └─────────────┘    │   ║
║   │                                                             │   ║
║   └─────────────────────────────────────────────────────────────┘   ║
║                                                                      ║
║   ───────────────────────────────────────────────────────────────   ║
║   SOLO PARA CERDOS (adicional):                                     ║
║   ───────────────────────────────────────────────────────────────   ║
║                                                                      ║
║   ┌─────────────────────────┐     ┌─────────────────────────┐      ║
║   │    BARRIL/TINA DE       │     │      ZONA DE            │      ║
║   │      ESCALDADO          │     │     CHAMUSCADO          │      ║
║   │                         │     │                         │      ║
║   │  ░░░ AGUA 60-65°C ░░░  │     │    🔥 Fuego/soplete      │      ║
║   │  ░░░░░░░░░░░░░░░░░░░░  │     │                         │      ║
║   │                         │     │                         │      ║
║   └─────────────────────────┘     └─────────────────────────┘      ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║   FLUJO DE TRABAJO: Siempre de LIMPIO → SUCIO                       ║
║   El animal se mueve en UNA dirección                               ║
║   Nunca retroceder con manos/herramientas contaminadas              ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 5.6 Checklist Pre-Faenado

> [!success] **✅ VERIFICAR ANTES DE TRAER EL ANIMAL**
> 
> **Equipo de Izado**
> 
> - [ ]  Sistema de izado instalado y probado con peso
> - [ ]  Gancho gambrel listo
> - [ ]  Cuerdas de respaldo disponibles
> - [ ]  Altura de trabajo verificada
> 
> **Herramientas**
> 
> - [ ]  Todos los cuchillos afilados (probar cortando papel)
> - [ ]  Sierra de huesos funcional
> - [ ]  Herramienta de aturdimiento lista
> - [ ]  Chaira/piedra de afilar a mano
> 
> **Materiales**
> 
> - [ ]  Agua limpia disponible (100+ litros)
> - [ ]  Para cerdo: agua caliente (150+ litros a 60-65°C)
> - [ ]  Recipientes limpios para vísceras
> - [ ]  Recipientes para carne
> - [ ]  Recipiente para sangre
> - [ ]  Bolsas/lonas para piel y desechos
> 
> **Área de Trabajo**
> 
> - [ ]  Superficie limpia
> - [ ]  Drenaje funcional o área donde pueda drenar
> - [ ]  Iluminación adecuada
> - [ ]  Sin presencia de animales domésticos o niños
> 
> **Personal**
> 
> - [ ]  Mínimo 2 personas disponibles todo el proceso
> - [ ]  Protección personal puesta
> - [ ]  Roles asignados (quién hace qué)
> - [ ]  Primeros auxilios disponibles
> 
> **Logística**
> 
> - [ ]  Animal en ayuno verificado (12-24 horas)
> - [ ]  Plan de conservación post-faenado definido
> - [ ]  Tiempo suficiente (3-4 horas sin interrupciones)
> - [ ]  Clima apropiado (<25°C, sin lluvia)

---

## 🖼️ Prompts de Imagen - Parte 1

> [!abstract]- 🖼️ **PROMPT DE IMAGEN 1: Comparación de las Tres Especies** _(Click para expandir)_
> 
> **Escena:** Ilustración comparativa mostrando cabra, oveja y cerdo lado a lado, con etiquetas indicando características distintivas relevantes para el faenado.
> 
> **Estilo:** Ilustración técnica tipo enciclopedia veterinaria, fondo neutro, colores naturales
> 
> **Elementos clave:**
> 
> - Cabra a la izquierda (30 kg referencia)
> - Oveja en el centro (40 kg referencia)
> - Cerdo a la derecha (80 kg referencia)
> - Etiquetas: cuernos, lana, cerdas, estructura corporal
> - Silueta humana para escala
> - Indicadores de zonas de grasa en cerdo
> 
> ** o en imagen:** Nombre de cada especie, peso típico, "DESOLLAR" vs "ESCALDAR"
> 
> **Proporción:** 16:9

> [!abstract]- 🖼️ **PROMPT DE IMAGEN 2: Puntos de Aturdimiento** _(Click para expandir)_
> 
> **Escena:** Diagrama técnico mostrando las cabezas de cabra, oveja y cerdo vistas frontalmente, con el punto exacto de aturdimiento marcado claramente.
> 
> **Estilo:** Diagrama médico/veterinario, líneas de referencia, fondo blanco
> 
> **Elementos clave:**
> 
> - Tres cabezas en fila
> - Líneas cruzadas imaginarias (ojo-cuerno)
> - Punto de aturdimiento marcado con círculo rojo
> - Flechas indicando dirección del golpe/perno
> 
> ** o en imagen:** Etiquetas anatómicas, "PUNTO DE ATURDIMIENTO" para cada especie
> 
> **Proporción:** 16:9

> [!abstract]- 🖼️ **PROMPT DE IMAGEN 3: Sistema de Izado** _(Click para expandir)_
> 
> **Escena:** Ilustración técnica mostrando un sistema de izado completo con polipasto, gambrel, y animal suspendido. Incluir dimensiones.
> 
> **Estilo:** Diagrama técnico de ingeniería, líneas limpias, medidas anotadas
> 
> **Elementos clave:**
> 
> - Viga de soporte con medidas
> - Sistema de poleas/polipasto
> - Gancho gambrel
> - Animal suspendido (silueta)
> - Altura del suelo indicada
> - Persona de referencia para escala
> 
> ** o en imagen:** Medidas (altura, capacidad de peso), etiquetas de componentes
> 
> **Proporción:** 4:3
---
## 6. Fase 1: Preparación Pre-Sacrificio

> [!info] **🎯 OBJETIVO DE ESTA FASE**
> 
> Preparar el animal física y fisiológicamente para un sacrificio limpio, humanitario y que produzca carne de máxima calidad. Una preparación deficiente afecta TODO el proceso posterior.

### 6.1 Selección del Animal

> [!tip] **🔍 CRITERIOS DE SELECCIÓN POR ESPECIE**

#### Cabras

|Criterio|Óptimo|Aceptable|Evitar|
|---|---|---|---|
|**Edad (carne)**|6-12 meses|12-24 meses|>3 años (dura)|
|**Peso**|25-40 kg|20-50 kg|<15 kg (poco rendimiento)|
|**Sexo preferido**|Macho castrado, hembra|Macho joven entero|Macho adulto entero (olor)|
|**Condición corporal**|Buena cobertura muscular|Aceptable|Muy flaca o muy gorda|
|**Salud**|Activa, pelaje brillante|Sin signos de enfermedad|Cualquier enfermedad visible|

#### Ovejas

|Criterio|Óptimo|Aceptable|Evitar|
|---|---|---|---|
|**Edad (carne)**|4-12 meses (cordero)|12-24 meses|>3 años (sabor fuerte)|
|**Peso**|30-45 kg|25-60 kg|<20 kg|
|**Sexo preferido**|Macho castrado, hembra|Macho joven|Carnero adulto (olor)|
|**Lana**|Esquilada recientemente|Lana corta|Lana muy larga (dificulta)|
|**Condición**|Buena musculatura|Aceptable|Muy flaca|

#### Cerdos

|Criterio|Óptimo|Aceptable|Evitar|
|---|---|---|---|
|**Edad**|6-8 meses|5-10 meses|>12 meses (grasa excesiva)|
|**Peso**|80-100 kg|60-120 kg|<50 kg (poco rendimiento)|
|**Sexo preferido**|Macho castrado, hembra|Cualquiera|Verraco entero (olor a macho)|
|**Condición**|Buen balance carne/grasa|Aceptable|Extremadamente gordo|
|**Comportamiento**|Tranquilo|Normal|Muy agresivo|

> [!danger] **🚫 NUNCA SACRIFICAR SI:**
> 
> - El animal muestra signos de enfermedad (fiebre, diarrea, letargo)
> - Tiene abscesos, tumores o inflamaciones visibles
> - Ha sido medicado en los últimos 14-30 días (según medicamento)
> - Es hembra en estado avanzado de preñez
> - Es hembra lactando (estrés, calidad de carne)
> - Muestra comportamiento anormal (puede indicar enfermedad neurológica)


```mermaid
flowchart TD
    A[🐾 Animal Candidato] --> B{¿Está sano?}
    B -->|No| C[❌ DESCARTAR<br>No consumir]
    B -->|Sí| D{¿Edad apropiada?}
    D -->|Muy joven| E[⏳ Esperar<br>más crecimiento]
    D -->|Muy viejo| F[⚠️ Proceder pero<br>carne más dura]
    D -->|Óptima| G{¿Peso adecuado?}
    G -->|Bajo| H[⏳ Alimentar más]
    G -->|Alto| I[⚠️ Puede tener<br>exceso de grasa]
    G -->|Óptimo| J{¿Ayuno cumplido?}
    I --> J
    F --> J
    J -->|No| K[🕐 Iniciar ayuno<br>12-24 horas]
    J -->|Sí| L[✅ LISTO PARA<br>SACRIFICIO]
    
    style C fill:#ff6b6b
    style L fill:#51cf66
    style K fill:#ffd43b
```

### 6.2 Período de Ayuno

> [!danger] **🍽️ EL AYUNO ES OBLIGATORIO**
> 
> El ayuno antes del sacrificio NO es opcional. Es crítico por múltiples razones:

|Razón|Sin Ayuno|Con Ayuno Correcto|
|---|---|---|
|**Rumen (cabra/oveja)**|10-15 litros de contenido|3-5 litros, más manejable|
|**Estómago (cerdo)**|3-5 kg de contenido|Casi vacío|
|**Intestinos**|Llenos de heces|Parcialmente vacíos|
|**Riesgo de ruptura**|MUY ALTO|Reducido|
|**Contaminación si rompe**|MASIVA|Limitada|
|**Facilidad de eviscerado**|Muy difícil|Mucho más fácil|
|**Bienestar animal**|Vómito/regurgitación posible|Proceso más limpio|

#### Protocolo de Ayuno por Especie


```mermaid
gantt
    title Cronograma de Ayuno Pre-Sacrificio
    dateFormat YYYY-MM-DD HH:mm
    axisFormat %H:%M
    
    section CABRA/OVEJA
    Última alimentación normal    :done, a1, 2024-01-01 00:00, 2h
    RETIRAR ALIMENTO             :crit, a2, 2024-01-01 02:00, 1h
    Ayuno (solo agua)            :active, a3, 2024-01-01 03:00, 20h
    Retirar agua                 :crit, a4, 2024-01-01 23:00, 1h
    Sin agua                     :a5, 2024-01-02 00:00, 4h
    SACRIFICIO                   :crit, a6, 2024-01-02 04:00, 30m
    
    section CERDO
    Última alimentación          :done, b1, 2024-01-01 06:00, 2h
    RETIRAR ALIMENTO             :crit, b2, 2024-01-01 08:00, 1h
    Ayuno (solo agua)            :active, b3, 2024-01-01 09:00, 14h
    Retirar agua                 :crit, b4, 2024-01-01 23:00, 1h
    Sin agua                     :b5, 2024-01-02 00:00, 4h
    SACRIFICIO                   :crit, b6, 2024-01-02 04:00, 30m
```

> [!note] **📋 INSTRUCCIONES DETALLADAS DE AYUNO**
> 
> **🐐🐑 CABRAS Y OVEJAS (Rumiantes)**
> 
> |Tiempo antes del sacrificio|Acción|
> |---|---|
> |**24-36 horas**|Separar del rebaño, colocar en corral individual|
> |**24 horas**|RETIRAR TODO ALIMENTO (pasto, heno, granos)|
> |**24-4 horas**|Solo agua fresca y limpia disponible|
> |**4 horas**|RETIRAR AGUA|
> |**0 horas**|Verificar, proceder al sacrificio|
> 
> _El rumen tarda más en vaciarse que un estómago simple_
> 
> ---
> 
> **🐷 CERDOS (Monogástricos)**
> 
> |Tiempo antes del sacrificio|Acción|
> |---|---|
> |**24 horas**|Separar de otros cerdos, corral individual|
> |**12-18 horas**|RETIRAR TODO ALIMENTO|
> |**12-6 horas**|Solo agua disponible|
> |**6 horas**|RETIRAR AGUA|
> |**0 horas**|Verificar, proceder al sacrificio|
> 
> _El estómago del cerdo se vacía más rápido_

> [!warning] **⚠️ VERIFICACIÓN DEL AYUNO**
> 
> **Antes de proceder, verificar:**
> 
> |Especie|Señal de Ayuno Correcto|Señal de Ayuno Incompleto|
> |---|---|---|
> |**Cabra/Oveja**|Flanco izquierdo hundido (rumen vacío)|Flanco abultado, ruidos digestivos|
> |**Cerdo**|Abdomen no distendido|Abdomen muy lleno, cerdo incómodo|
> |**Todos**|Animal alerta pero no agitado|Animal inquieto por hambre extrema|
> 
> **Si el ayuno no se cumplió:** Posponer 6-12 horas o proceder con EXTREMO cuidado en eviscerado.

### 6.3 Reducción del Estrés Pre-Sacrificio

> [!info] **😰 EL ESTRÉS ARRUINA LA CARNE**
> 
> Un animal estresado produce carne de menor calidad:
> 
> |Efecto del Estrés|Consecuencia en la Carne|
> |---|---|
> |Adrenalina alta|Carne oscura, sabor metálico|
> |Glucógeno agotado|Carne PSE (pálida, blanda, exudativa) - especialmente en cerdos|
> |Ácido láctico bajo|Carne DFD (oscura, firme, seca)|
> |pH alto post-mortem|Menor vida útil, descomposición rápida|
> |Tensión muscular|Carne más dura|

**Protocolo de Manejo Tranquilo:**

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              MANEJO PARA REDUCIR ESTRÉS                             ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   LO QUE DEBES HACER:                                               ║
║   ───────────────────                                                ║
║   ✓ Mover al animal LENTAMENTE                                      ║
║   ✓ Hablar con voz baja y calmada                                   ║
║   ✓ Permitir que el animal se acostumbre al área nueva              ║
║   ✓ Darle al menos 30-60 minutos de descanso antes del sacrificio   ║
║   ✓ Mantener ambiente tranquilo (sin ruidos fuertes)                ║
║   ✓ Usar presión suave para guiar, no fuerza                        ║
║   ✓ Si es posible, que una persona conocida lo maneje               ║
║                                                                      ║
║   LO QUE NUNCA DEBES HACER:                                         ║
║   ─────────────────────────                                          ║
║   ✗ Perseguir o correr tras el animal                               ║
║   ✗ Gritar o hacer ruidos fuertes                                   ║
║   ✗ Golpear al animal                                               ║
║   ✗ Usar perros agresivos para arrear                               ║
║   ✗ Mezclar animales desconocidos (peleas = estrés)                 ║
║   ✗ Transportar largas distancias justo antes                       ║
║   ✗ Sacrificar frente a otros animales                              ║
║   ✗ Hacer que el animal vea sangre de sacrificios anteriores        ║
║                                                                      ║
║   CONSIDERACIONES POR ESPECIE:                                      ║
║   ────────────────────────────                                       ║
║   🐐 Cabras: Son curiosas, pueden calmarse si les hablas            ║
║              Pueden asustarse fácilmente con ruidos                 ║
║                                                                      ║
║   🐑 Ovejas: Gregarias, se estresan si están solas                  ║
║              Mejor mantener con 1-2 compañeras hasta el final       ║
║              La que se sacrifica primero no debe ser vista          ║
║                                                                      ║
║   🐷 Cerdos: Inteligentes, reconocen situaciones peligrosas         ║
║              Muy sensibles al calor (estresados si >25°C)           ║
║              Mejor sacrificar temprano en la mañana                 ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 6.4 Transporte al Área de Sacrificio

> [!warning] **🚶 MOVIMIENTO DEL ANIMAL**
> 
> El transporte del corral al área de sacrificio es un momento crítico de estrés.

**Principios de Movimiento:**

1. **Distancia mínima:** Idealmente, el área de sacrificio está cerca del corral
2. **Sin prisa:** Permitir que el animal camine a su ritmo
3. **Guía, no arrastre:** Usar presión suave para dirigir
4. **Evitar esquinas cerradas:** El animal se asusta si siente trampa
5. **Un animal a la vez:** Especialmente en el momento final

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              TÉCNICAS DE GUÍA POR ESPECIE                           ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   🐐 CABRA                                                          ║
║   ─────────                                                          ║
║   • Pueden guiarse con un balde de comida (aunque no van a comer)   ║
║   • Si tienen cuernos, se puede guiar SUAVEMENTE por el cuerno      ║
║   • Usar collar y cuerda corta (no arrastrar)                       ║
║   • Una persona adelante guiando, otra atrás evitando que retroceda ║
║                                                                      ║
║         Persona 1                    Persona 2                       ║
║         (guía)                       (apoyo)                         ║
║            │                            │                            ║
║            │    ┌─────────────┐         │                            ║
║            ▼    │   🐐        │         ▼                            ║
║           🧍────│   CABRA     │────────🧍                           ║
║                 └─────────────┘                                      ║
║                       │                                              ║
║                       ▼                                              ║
║              Dirección de movimiento                                 ║
║                                                                      ║
║   ─────────────────────────────────────────────────────────────     ║
║                                                                      ║
║   🐑 OVEJA                                                          ║
║   ───────                                                            ║
║   • Son seguidoras - una oveja líder facilita mucho                 ║
║   • Usar "pasillo" formado por personas o barreras                  ║
║   • NO intentar empujar desde atrás - retroceden                    ║
║   • Mejor: una persona adelante que "llama", otras a los lados      ║
║                                                                      ║
║        Barrera/Persona          Barrera/Persona                      ║
║              │                        │                              ║
║              │    ┌───────────┐       │                              ║
║              │    │   🐑      │       │                              ║
║              ▼    │   OVEJA   │       ▼                              ║
║             ═══   └─────┬─────┘      ═══                            ║
║                         │                                            ║
║                         ▼                                            ║
║                  🧍 Persona llamando                                ║
║                     "ven, ven..."                                    ║
║                                                                      ║
║   ─────────────────────────────────────────────────────────────     ║
║                                                                      ║
║   🐷 CERDO                                                          ║
║   ────────                                                           ║
║   • Son tercos y fuertes - NO intentar forzar                       ║
║   • Responden bien a paneles/tablas para guiar                      ║
║   • Usar un balde en la cabeza (no ven, caminan hacia adelante)     ║
║   • Caminar de espaldas frente al cerdo, guiándolo                  ║
║   • NUNCA tirar de las orejas o cola                                ║
║                                                                      ║
║          ┌─────────────────────────────────────┐                    ║
║          │          Panel/Tabla                │                    ║
║          │  (bloquea vista lateral,            │                    ║
║          │   cerdo camina hacia adelante)      │                    ║
║          └─────────────────────────────────────┘                    ║
║                         │                                            ║
║                    ┌────┴────┐                                      ║
║                    │   🐷    │                                      ║
║                    │  CERDO  │                                      ║
║                    └────┬────┘                                      ║
║                         │                                            ║
║          ┌─────────────────────────────────────┐                    ║
║          │          Panel/Tabla                │                    ║
║          └─────────────────────────────────────┘                    ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 6.5 Inspección Final Pre-Sacrificio

> [!success] **✅ VERIFICACIÓN DE ÚLTIMOS MINUTOS**
> 
> **Justo antes de proceder al aturdimiento:**
> 
> |Verificar|Buscando|Acción si Hay Problema|
> |---|---|---|
> |**Estado general**|Animal alerta, respira normal|Si está muy letárgico → puede estar enfermo|
> |**Respiración**|Normal, sin dificultad|Tos excesiva → posible enfermedad|
> |**Secreciones**|Nariz/ojos limpios|Moco excesivo → enfermedad|
> |**Abdomen**|No excesivamente distendido|Muy hinchado → ayuno incompleto|
> |**Comportamiento**|Alerta pero no agitado|Muy agitado → dar tiempo para calmar|
> |**Área de sacrificio**|Todo listo y preparado|Nada falta → proceder|
> |**Personal**|Todos en posición, roles claros|Confirmar quién hace qué|

---

## 7. Fase 2: Aturdimiento

> [!danger] **⚠️ FASE CRÍTICA PARA BIENESTAR Y SEGURIDAD**
> 
> El aturdimiento correcto es:
> 
> - **Éticamente obligatorio:** Reduce sufrimiento
> - **Legalmente requerido:** En la mayoría de jurisdicciones
> - **Prácticamente necesario:** Animal consciente es peligroso
> - **Calidad de carne:** Aturdimiento correcto = mejor carne

### 7.1 Principios del Aturdimiento

> [!info] **🧠 ¿QUÉ LOGRA EL ATURDIMIENTO?**
> 
> El aturdimiento produce **inconsciencia inmediata** al causar:
> 
> - Concusión cerebral (trauma mecánico)
> - Interrupción de la actividad cerebral
> - Pérdida de sensibilidad al dolor
> - Estado que permite el desangrado sin sufrimiento
> 
> **El animal DEBE estar inconsciente antes del corte de desangrado.**

### 7.2 Método de Perno Cautivo

> [!tip] **🔫 PISTOLA DE PERNO CAUTIVO (Método Preferido)**
> 
> Si tienes acceso a una pistola de perno cautivo, es el método más confiable.

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              USO DE PISTOLA DE PERNO CAUTIVO                        ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   PREPARACIÓN:                                                      ║
║   ────────────                                                       ║
║   1. Verificar que la pistola está cargada (cartucho correcto)      ║
║   2. Verificar que el perno retrae correctamente                    ║
║   3. Conocer el punto de disparo para la especie                    ║
║   4. Tener acceso claro a la cabeza del animal                      ║
║   5. Animal debe estar relativamente quieto                         ║
║                                                                      ║
║   POSICIÓN DE DISPARO:                                              ║
║   ────────────────────                                               ║
║                                                                      ║
║   🐐 CABRA (sin cuernos)      🐐 CABRA (con cuernos)                ║
║                                                                      ║
║        ┌───────┐                    ╲   ╱                           ║
║       ╱ ●   ● ╲                      ╲ ╱                            ║
║      │    ◆    │               ┌──────◆──────┐                      ║
║      │  ▼▼▼▼   │              ╱ ●          ● ╲                      ║
║       ╲       ╱              │                │                      ║
║        └─────┘               │     ▼▼▼▼       │                      ║
║                               ╲              ╱                       ║
║   ◆ = Centro de la frente       └────────────┘                      ║
║       en línea con ojos                                              ║
║                              ◆ = Intersección de líneas             ║
║                                  ojo izq → base cuerno der          ║
║                                  ojo der → base cuerno izq          ║
║                                                                      ║
║   ─────────────────────────────────────────────────────────────     ║
║                                                                      ║
║   🐑 OVEJA                        🐷 CERDO                          ║
║                                                                      ║
║        ┌───────┐                    ┌────────────┐                  ║
║       ╱ ●   ● ╲                    │  ▭      ▭  │                  ║
║      │         │                   │            │                   ║
║      │    ◆    │                   │     ◆      │                   ║
║      │  ▼▼▼▼   │                   │    ═══     │                   ║
║       ╲       ╱                     ╲          ╱                    ║
║        └─────┘                       └────────┘                     ║
║                                                                      ║
║   ◆ = Más arriba que cabra     ◆ = 2-3 cm ARRIBA de línea          ║
║       por lana/cráneo grueso       de ojos, línea media            ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   ÁNGULO DE DISPARO:                                                ║
║   ──────────────────                                                 ║
║                                                                      ║
║   Vista lateral:                                                     ║
║                                                                      ║
║              ┌────────                                               ║
║             ╱        ╲                                               ║
║        ────╱──────────╲────                                         ║
║           │     ◆     │                                              ║
║           │     ↑     │                                              ║
║           │   90°     │ ←── PERPENDICULAR al cráneo                 ║
║           │     │     │     No inclinado                            ║
║            ╲    │    ╱                                               ║
║             ╲   │   ╱                                                ║
║              ╲  │  ╱                                                 ║
║               ╲ │ ╱                                                  ║
║                ╲│╱                                                   ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   PROCEDIMIENTO:                                                    ║
║   ──────────────                                                     ║
║   1. Posicionar la boca de la pistola firmemente contra el cráneo   ║
║   2. Verificar el punto exacto                                      ║
║   3. Mantener presión firme (activa el mecanismo)                   ║
║   4. Disparar                                                       ║
║   5. El animal debe COLAPSAR INMEDIATAMENTE                         ║
║   6. Proceder AL INSTANTE al desangrado                             ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 7.3 Método de Mazo/Maza (Post-Colapso)

> [!warning] **🔨 CUANDO NO HAY PISTOLA DE PERNO**
> 
> En situación post-colapso, probablemente no tendrás acceso a pistola de perno cautivo ni cartuchos. El mazo es la alternativa tradicional.

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              ATURDIMIENTO CON MAZO                                  ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   HERRAMIENTA:                                                      ║
║   ────────────                                                       ║
║                                                                      ║
║        ┌─────────────┐                                              ║
║        │             │                                              ║
║        │   CABEZA    │ ←── Peso: 2-4 kg (más pesado para cerdos)   ║
║        │   (metal    │     Superficie: PLANA, no afilada           ║
║        │   o piedra) │     Material: Hierro, acero, piedra dura    ║
║        │             │                                              ║
║        └──────┬──────┘                                              ║
║               │                                                      ║
║               │                                                      ║
║               │ ←── Mango: 50-70 cm                                 ║
║               │     Material: Madera dura                           ║
║               │     Agarre: Firme, no resbaloso                     ║
║               │                                                      ║
║        ┌──────┴──────┐                                              ║
║        │    AGARRE   │                                              ║
║        └─────────────┘                                              ║
║                                                                      ║
║   ALTERNATIVAS IMPROVISADAS:                                        ║
║   • Martillo de bola grande (si es suficientemente pesado)          ║
║   • Piedra grande atada a un palo                                   ║
║   • Tubo de metal relleno de cemento                                ║
║   • Marro de minería/construcción                                   ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   TÉCNICA DE GOLPE:                                                 ║
║   ─────────────────                                                  ║
║                                                                      ║
║   POSICIÓN DEL OPERADOR:                                            ║
║                                                                      ║
║                    🧍 Operador                                      ║
║                     │                                                ║
║                     │ ←── De pie, ligeramente al lado               ║
║                     │     NO directamente frente al animal          ║
║                     │                                                ║
║              ╭──────┴──────╮                                        ║
║              │     🔨      │                                        ║
║              │    MAZO     │ ←── Ambas manos en el mango           ║
║              │  levantado  │     Brazos extendidos hacia arriba    ║
║              ╰──────┬──────╯                                        ║
║                     │                                                ║
║                     ▼                                                ║
║              ┌─────────────┐                                        ║
║              │    🐑       │ ←── Animal inmóvil                     ║
║              │   CABEZA    │     (alguien lo sostiene)              ║
║              │      ◆      │     ◆ = Punto de golpe                 ║
║              └─────────────┘                                        ║
║                                                                      ║
║   EJECUCIÓN:                                                        ║
║   ──────────                                                         ║
║   1. Una persona SOSTIENE firmemente la cabeza del animal           ║
║      (Por cuernos si tiene, o por mandíbula/cuello)                 ║
║                                                                      ║
║   2. El operador del mazo levanta el mazo con AMBAS MANOS          ║
║      por encima de la cabeza                                        ║
║                                                                      ║
║   3. Apunta al punto exacto (◆) en el cráneo                       ║
║                                                                      ║
║   4. GOLPE ÚNICO: Dejar caer el mazo con toda la fuerza            ║
║      aprovechando la gravedad + fuerza muscular                     ║
║                                                                      ║
║   5. El animal debe COLAPSAR INMEDIATAMENTE                         ║
║      - Piernas se doblan                                            ║
║      - Cae al suelo                                                 ║
║      - Ojos pueden estar abiertos pero sin seguimiento              ║
║                                                                      ║
║   6. Si NO colapsa completamente → SEGUNDO GOLPE INMEDIATO         ║
║                                                                      ║
║   7. Proceder al desangrado EN SEGUNDOS                             ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   ⚠️ ERRORES COMUNES:                                               ║
║   • Golpe demasiado débil (animal no cae)                          ║
║   • Golpe en lugar equivocado (dolor sin inconsciencia)            ║
║   • Múltiples golpes débiles (tortura)                              ║
║   • Dudar y dar tiempo al animal de moverse                        ║
║                                                                      ║
║   ✓ REGLA: UN GOLPE, BIEN DADO, ES SUFICIENTE                      ║
║     Si dudas de tu fuerza/precisión, practica antes                 ║
║     (en un tronco de madera marcado, NO en animales)                ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

#### Fuerza Requerida por Especie

|Especie|Grosor del Cráneo|Peso del Mazo|Fuerza Requerida|
|---|---|---|---|
|🐐 **Cabra joven**|Delgado|2-2.5 kg|Moderada|
|🐐 **Cabra adulta**|Medio|2.5-3 kg|Moderada-Alta|
|🐑 **Cordero**|Delgado|2-2.5 kg|Moderada|
|🐑 **Oveja adulta**|Medio (+ lana)|2.5-3 kg|Alta|
|🐷 **Cerdo joven (50 kg)**|Grueso|3-3.5 kg|Alta|
|🐷 **Cerdo adulto (80+ kg)**|Muy grueso|3.5-4 kg|Muy Alta|

> [!danger] **🐷 CERDOS: PRECAUCIÓN ESPECIAL**
> 
> El cráneo del cerdo es **significativamente más grueso** que el de cabras y ovejas, especialmente en la región frontal.
> 
> - **Requiere golpe MÁS fuerte**
> - **Mazo más pesado**
> - **Punto exacto es crítico** (el cráneo tiene zonas más gruesas)
> - Si falla el primer golpe, el cerdo puede reaccionar violentamente

### 7.4 Inmovilización para el Aturdimiento

> [!tip] **🔒 EL ANIMAL DEBE ESTAR INMÓVIL**
> 
> El aturdimiento requiere precisión. Un animal en movimiento = golpe impreciso = sufrimiento.

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              MÉTODOS DE INMOVILIZACIÓN                              ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   MÉTODO 1: INMOVILIZACIÓN MANUAL (2 personas)                      ║
║   ─────────────────────────────────────────────                      ║
║                                                                      ║
║   🐐 CABRA / 🐑 OVEJA:                                              ║
║                                                                      ║
║        Persona 1                     Persona 2                       ║
║        (Sujeción)                   (Aturdimiento)                  ║
║            │                              │                          ║
║            │    ┌───────────────┐         │                          ║
║            ▼    │               │         ▼                          ║
║           🧍────│   🐑 OVEJA    │        🧍                          ║
║            │    │               │         │                          ║
║            │    └───────────────┘         │                          ║
║            │                              │                          ║
║      Sostiene por:                   Tiene el mazo                   ║
║      • Cuernos (si tiene)            listo para golpear              ║
║      • Mandíbula inferior                                            ║
║      • Detrás de las orejas                                          ║
║      • Abraza el cuello                                              ║
║                                                                      ║
║   Posición: Persona 1 arrodillada o agachada junto al animal        ║
║             Sujeta la CABEZA firmemente hacia arriba                ║
║             Expone el punto de aturdimiento                          ║
║                                                                      ║
║   ─────────────────────────────────────────────────────────────     ║
║                                                                      ║
║   🐷 CERDO (Más difícil - requiere más control):                    ║
║                                                                      ║
║   Opción A: Lazo en hocico                                          ║
║                                                                      ║
║               ┌────────────────┐                                    ║
║              ╱                  ╲                                    ║
║             │   ────○────       │ ←── Lazo de cuerda                ║
║             │      ═══          │     alrededor del hocico          ║
║             │                   │     (detrás de colmillos)         ║
║              ╲                 ╱                                     ║
║               └───────┬────────┘                                    ║
║                       │                                              ║
║                       ▼                                              ║
║                    Tirar hacia abajo                                 ║
║                    para fijar cabeza                                 ║
║                                                                      ║
║   Opción B: Trampa/cajón de aturdimiento                            ║
║                                                                      ║
║        ┌──────────────────────────┐                                 ║
║        │    █████████████████     │                                 ║
║        │    █             █       │ ←── Cajón estrecho              ║
║        │    █   🐷 CERDO  █       │     que limita movimiento       ║
║        │    █             █       │     lateral                     ║
║        │    █████████████████     │                                 ║
║        └──────────────────────────┘                                 ║
║                    │                                                 ║
║                    ▼                                                 ║
║             Acceso a la cabeza                                       ║
║             por el frente                                            ║
║                                                                      ║
║   ─────────────────────────────────────────────────────────────     ║
║                                                                      ║
║   MÉTODO 2: ANIMAL ATADO (alternativa)                              ║
║   ─────────────────────────────────────                              ║
║                                                                      ║
║   Si no hay suficiente personal:                                    ║
║                                                                      ║
║        ┌─────────────────┐                                          ║
║        │     POSTE       │                                          ║
║        │     FIJO        │                                          ║
║        └────────┬────────┘                                          ║
║                 │                                                    ║
║            ═════╪═════ ←── Cuerda corta (50-80 cm)                  ║
║                 │                                                    ║
║        ┌────────┴────────┐                                          ║
║        │    CABEZA       │                                          ║
║        │    ANIMAL       │ ←── Atada al poste a altura baja        ║
║        │       ◆         │     El animal no puede moverse mucho    ║
║        └─────────────────┘                                          ║
║                                                                      ║
║   ⚠️ No ideal pero funciona si estás solo                          ║
║   ⚠️ Asegúrate de que el animal no pueda estrangularse             ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 7.5 Verificación del Aturdimiento Efectivo

> [!danger] **☠️ CRÍTICO: VERIFICAR ANTES DE CONTINUAR**
> 
> **NUNCA** procedas al desangrado si hay CUALQUIER duda sobre el estado de inconsciencia.

**Señales de Aturdimiento Exitoso:**

|Señal|Qué Buscar|✅ Correcto|❌ Incorrecto|
|---|---|---|---|
|**Colapso**|El animal cae inmediatamente|Colapso instantáneo|Se mantiene en pie o se tambalea|
|**Ojos**|Posición y respuesta|Abiertos, fijos, sin seguimiento|Parpadeo, seguimiento visual|
|**Respiración**|Patrón respiratorio|Irregular, jadeo, puede detenerse|Respiración normal rítmica|
|**Tono muscular**|Rigidez del cuerpo|Rigidez inicial, luego relajación|Tensión consciente, resistencia|
|**Piernas**|Movimiento|Patadas reflejas (normales)|Intentos de levantarse|
|**Vocalización**|Sonidos|Ninguna o gruñido inicial|Gritos de dolor continuos|
|**Reflejo corneal**|Tocar el ojo|Sin respuesta|Parpadeo|

> [!warning] **⚡ PROTOCOLO SI EL ATURDIMIENTO FALLA**
> 
>  
> 
> ```
> SI EL ANIMAL NO COLAPSA O MUESTRA SIGNOS DE CONSCIENCIA:
> 
> 1. ACTUAR INMEDIATAMENTE - No esperar
> 2. Aplicar SEGUNDO GOLPE más fuerte
> 3. O proceder al corte de desangrado INMEDIATO
> 4. El objetivo es la inconsciencia, no importa el método
> 5. NUNCA dejar al animal en estado intermedio
> ```


```mermaid
flowchart TD
    A[🔨 Golpe de Aturdimiento] --> B{¿Animal<br>colapsó?}
    B -->|No| C[⚠️ SEGUNDO GOLPE<br>INMEDIATO]
    C --> D{¿Colapsó<br>ahora?}
    D -->|No| E[🔪 CORTE DE<br>DESANGRADO<br>INMEDIATO]
    D -->|Sí| F[Verificar<br>señales]
    B -->|Sí| F
    F --> G{¿Ojos fijos?<br>¿Sin parpadeo?<br>¿Sin vocalización?}
    G -->|Todo Sí| H[✅ PROCEDER<br>AL DESANGRADO<br>INMEDIATAMENTE]
    G -->|Cualquier No| I[⚠️ Aplicar<br>segundo golpe<br>o corte inmediato]
    I --> H
    E --> H
    
    style H fill:#51cf66
    style C fill:#ffd43b
    style E fill:#ff6b6b
```

---

## 8. Fase 3: Sacrificio y Desangrado

> [!info] **🎯 OBJETIVO DE ESTA FASE**
> 
> Completar el sacrificio mediante el desangrado total del animal. Un desangrado correcto:
> 
> - Asegura la muerte
> - Mejora calidad y color de la carne
> - Aumenta vida útil
> - Reduce sabor metálico

### 8.1 Transición Aturdimiento → Desangrado

> [!danger] **⏱️ EL TIEMPO ES CRÍTICO**
> 
> |Tiempo desde aturdimiento|Estado del Animal|Acción|
> |---|---|---|
> |**0-10 segundos**|Inconsciente, óptimo|✅ CORTAR AHORA|
> |**10-30 segundos**|Aún inconsciente|✅ Aceptable|
> |**30-60 segundos**|Puede empezar a recuperar|⚠️ Urgente|
> |**>60 segundos**|Riesgo de recuperación|❌ Verificar/re-aturdir|
> 
> **REGLA:** El corte de desangrado debe realizarse en **menos de 15 segundos** después del aturdimiento.

### 8.2 Técnica de Corte para Desangrado

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              CORTE DE DESANGRADO                                    ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   ANATOMÍA DEL CUELLO (sección transversal):                        ║
║   ─────────────────────────────────────────                          ║
║                                                                      ║
║                    DORSO (nuca)                                      ║
║                        │                                             ║
║                   ┌────┴────┐                                       ║
║                  ╱ VÉRTEBRAS ╲                                       ║
║                 │ (columna)   │ ←── NO CORTAR                       ║
║                  ╲           ╱                                       ║
║               ┌───┴─────────┴───┐                                   ║
║              ╱                   ╲                                   ║
║   ┌─────────┤                     ├─────────┐                       ║
║   │ ┌─────┐ │      ┌───────┐      │ ┌─────┐ │                       ║
║   │ │CARÓ-│ │      │TRÁQUEA│      │ │CARÓ-│ │                       ║
║   │◄│TIDA │ │      │       │      │ │TIDA │►│                       ║
║   │ │ IZQ │ │      └───────┘      │ │ DER │ │ ←── ARTERIAS         ║
║   │ └─────┘ │      ┌───────┐      │ └─────┘ │     (sangre roja,    ║
║   │ ┌─────┐ │      │ESÓFAGO│      │ ┌─────┐ │      a presión)      ║
║   │◄│YUGU-│ │      │       │      │ │YUGU-│►│                       ║
║   │ │LAR  │ │      └───────┘      │ │LAR  │ │ ←── VENAS            ║
║   │ │ IZQ │ │                     │ │ DER │ │     (sangre oscura,  ║
║   │ └─────┘ │                     │ └─────┘ │      menor presión)  ║
║   └─────────┤                     ├─────────┘                       ║
║              ╲                   ╱                                   ║
║               └────────┬────────┘                                   ║
║                        │                                             ║
║                   VENTRAL (garganta)                                ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   OBJETIVO: Cortar las 4 estructuras principales:                   ║
║   • 2 arterias carótidas (sangre arterial)                          ║
║   • 2 venas yugulares (sangre venosa)                               ║
║   • Tráquea y esófago (opcional pero común)                         ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   TÉCNICA DE CORTE:                                                 ║
║   ─────────────────                                                  ║
║                                                                      ║
║   Vista lateral del cuello:                                         ║
║                                                                      ║
║                      CABEZA                                          ║
║                        │                                             ║
║                   ┌────┴────┐                                       ║
║                   │MANDÍBULA│                                       ║
║                   └────┬────┘                                       ║
║   ZONA DE ════════════╪════════════ ←── Justo detrás               ║
║   CORTE               │                 de la mandíbula             ║
║                  ┌────┴────┐                                        ║
║                  │         │                                        ║
║                  │ CUELLO  │                                        ║
║                  │         │                                        ║
║                  └─────────┘                                        ║
║                       │                                              ║
║                    CUERPO                                            ║
║                                                                      ║
║   PROCEDIMIENTO:                                                    ║
║   ──────────────                                                     ║
║                                                                      ║
║   1. Animal en el suelo (o izado con cabeza abajo - ver 8.3)       ║
║                                                                      ║
║   2. Con mano no dominante, sostener la cabeza y extender           ║
║      el cuello (tirar hacia atrás/arriba)                           ║
║                                                                      ║
║   3. Con cuchillo en mano dominante, posicionar el filo             ║
║      en la parte LATERAL del cuello (no frontal)                    ║
║                                                                      ║
║   4. Corte PROFUNDO y TRANSVERSAL en UN SOLO MOVIMIENTO:           ║
║                                                                      ║
║         ┌────────────────────────────┐                              ║
║         │          CUELLO            │                              ║
║         │                            │                              ║
║         │  ←────────════════────────→│ ←── Corte de lado a lado    ║
║         │         PROFUNDO           │     Profundidad: 5-8 cm     ║
║         │                            │                              ║
║         └────────────────────────────┘                              ║
║                                                                      ║
║   5. La sangre debe BROTAR con fuerza (arterial, roja)             ║
║      y fluir continuamente (venosa, oscura)                         ║
║                                                                      ║
║   6. Si el flujo no es abundante → profundizar el corte            ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 8.3 Posiciones para el Desangrado

> [!tip] **📐 DOS OPCIONES DE POSICIÓN**

#### Opción A: Desangrado en el Suelo (Tradicional)



```
╔══════════════════════════════════════════════════════════════════════╗
║              DESANGRADO EN EL SUELO                                 ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   VENTAJAS:                                                         ║
║   • No requiere izado                                               ║
║   • Rápido después del aturdimiento                                 ║
║   • Control inmediato                                               ║
║                                                                      ║
║   DESVENTAJAS:                                                      ║
║   • Menos drenaje gravitacional                                     ║
║   • Debe levantarse después para izar                               ║
║   • Piso se ensucia más                                             ║
║                                                                      ║
║   POSICIÓN:                                                         ║
║   ─────────                                                          ║
║                                                                      ║
║                    🧍 Operador                                      ║
║                     │                                                ║
║                     │ ←── Arrodillado junto a la cabeza             ║
║                     │                                                ║
║              ┌──────┴──────┐                                        ║
║              │   🔪        │                                        ║
║              │  Cuchillo   │                                        ║
║              └──────┬──────┘                                        ║
║                     │                                                ║
║   ┌─────────────────┼─────────────────────────────────────┐         ║
║   │                 ▼                                     │         ║
║   │      ┌─────────────────┐                              │         ║
║   │      │     CABEZA      │ ←── Cabeza extendida        │         ║
║   │      │                 │     hacia el operador       │         ║
║   │      └────────┬────────┘                              │         ║
║   │               │                                       │         ║
║   │      ┌────────┴────────────────────────────────┐     │         ║
║   │      │                                          │     │         ║
║   │      │            🐐 / 🐑 / 🐷                  │     │         ║
║   │      │         CUERPO DEL ANIMAL                │     │         ║
║   │      │          (costado)                       │     │         ║
║   │      │                                          │     │         ║
║   │      └──────────────────────────────────────────┘     │         ║
║   │                                                       │         ║
║   │                     SUELO                             │         ║
║   └───────────────────────────────────────────────────────┘         ║
║                                                                      ║
║        ┌─────────┐                                                  ║
║        │ BALDE   │ ←── Recipiente para sangre                      ║
║        │ SANGRE  │     debajo del cuello                           ║
║        └─────────┘                                                  ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

#### Opción B: Izado Inmediato y Desangrado Colgado (Recomendado)

 
╔══════════════════════════════════════════════════════════════════════╗
║              DESANGRADO EN POSICIÓN IZADA                           ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   VENTAJAS:                                                         ║
║   • Mejor drenaje de sangre (gravedad)                              ║
║   • Área de trabajo más limpia                                      ║
║   • Ya está en posición para fases siguientes                       ║
║                                                                      ║
║   DESVENTAJAS:                                                      ║
║   • Requiere izar rápidamente después del aturdimiento              ║
║   • Necesita sistema de izado preparado                             ║
║   • Más difícil con un solo operador                                ║
║                                                                      ║
║   SECUENCIA:                                                        ║
║   ──────────                                                         ║
║                                                                      ║
║   1. Aturdir                                                        ║
║   2. INMEDIATAMENTE atar patas traseras                             ║
║   3. Izar con sistema de poleas                                     ║
║   4. Realizar corte de desangrado                                   ║
║                                                                      ║
║   POSICIÓN IZADA:                                                   ║
║   ───────────────                                                    ║
║                                                                      ║
║        ┌───────────────────────────────────────────┐                ║
║        │              VIGA/SOPORTE                 │                ║
║        └───────────────────┬───────────────────────┘                ║
║                            │                                         ║
║                       ┌────┴────┐                                   ║
║                       │POLIPASTO│                                   ║
║                       └────┬────┘                                   ║
║                            │                                         ║
║                       ┌────┴────┐                                   ║
║                       │ GAMBREL │ ←── Gancho separador              ║
║                       └────┬────┘     en patas traseras             ║
║                         ╱     ╲                                      ║
║                        ╱       ╲                                     ║
║                    ┌──┴──┐ ┌──┴──┐                                 ║
║                    │PATA │ │PATA │ ←── Patas traseras              ║
║                    │ IZQ │ │ DER │     separadas                    ║
║                    └──┬──┘ └──┬──┘                                 ║
║                       │       │                                      ║
║                    ┌──┴───────┴──┐                                  ║
║                    │             │                                  ║
║                    │   CUERPO    │                                  ║
║                    │             │                                  ║
║                    │    DEL      │ ←── Cuerpo colgando             ║
║                    │             │     cabeza abajo                 ║
║                    │   ANIMAL    │                                  ║
║                    │             │                                  ║
║                    └──────┬──────┘                                  ║
║                           │                                          ║
║                    ┌──────┴──────┐                                  ║
║                    │   CUELLO    │ ←── Zona de corte               ║
║                    └──────┬──────┘     accesible                    ║
║                           │                                          ║
║                    ┌──────┴──────┐                                  ║
║                    │   CABEZA    │ ←── Cabeza hacia                ║
║                    └──────┬──────┘     el suelo                     ║
║                           │                                          ║
║                           ▼                                          ║
║                    ┌───────────┐                                    ║
║                    │  BALDE    │ ←── Sangre drena                  ║
║                    │  SANGRE   │     directamente                   ║
║                    └───────────┘                                    ║
║                                                                      ║
║   ALTURA RECOMENDADA:                                               ║
║   • Cabeza a 30-50 cm del suelo                                     ║
║   • Cuello a altura cómoda para cortar (pecho del operador)        ║
║   • Cuerpo a altura de trabajo para fases siguientes                ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝


### 8.4 Procedimiento de Izado Rápido

> [!warning] **⏱️ EL IZADO DEBE SER RÁPIDO**
> 
> Entre aturdimiento e izado completo: **máximo 30-60 segundos**


```mermaid
flowchart LR
    A[🔨 Aturdimiento] --> B[Animal cae<br>0-2 seg]
    B --> C[Atar patas<br>traseras<br>5-15 seg]
    C --> D[Conectar<br>al gambrel<br>5-10 seg]
    D --> E[Izar<br>10-20 seg]
    E --> F[🔪 Corte de<br>desangrado<br>5-10 seg]
    
    style A fill:#ff6b6b
    style F fill:#51cf66
```

**Técnica de Atado Rápido de Patas:**

 
╔══════════════════════════════════════════════════════════════════════╗
║              ATADO RÁPIDO DE PATAS TRASERAS                         ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   PREPARACIÓN (ANTES del aturdimiento):                             ║
║   • Tener cuerda lista con lazo pre-formado                         ║
║   • Gambrel posicionado y listo para conectar                       ║
║   • Sistema de izado listo para subir                               ║
║                                                                      ║
║   TÉCNICA:                                                          ║
║   ─────────                                                          ║
║                                                                      ║
║   PASO 1: Lazo pre-formado                                          ║
║                                                                      ║
║            ╭─────────────────────╮                                  ║
║           ╱                       ╲                                  ║
║          │      LAZO GRANDE       │ ←── Diámetro ~40-50 cm         ║
║          │    (tipo "soga de      │     Suficiente para ambas      ║
║          │      vaquero")         │     patas                       ║
║           ╲                       ╱                                  ║
║            ╰─────────┬───────────╯                                  ║
║                      │                                               ║
║                      │ ←── Cola de la cuerda                        ║
║                      │     (para tirar y ajustar)                   ║
║                      ▼                                               ║
║                                                                      ║
║   PASO 2: Inmediatamente después del aturdimiento                   ║
║                                                                      ║
║                    Animal en el suelo                                ║
║                                                                      ║
║           ┌──────────────────────────────────────┐                  ║
║           │                                      │                  ║
║           │     CUERPO DEL ANIMAL                │                  ║
║           │                                      │                  ║
║           └────────────────────────────┬─────────┘                  ║
║                                   ┌────┴────┐                       ║
║                                   │  PATAS  │                       ║
║                                   │TRASERAS │                       ║
║                                   │ ═══ ═══ │                       ║
║                                   └────┬────┘                       ║
║                                        │                             ║
║                              ╭─────────┴─────────╮                  ║
║                             ╱    PASAR LAZO      ╲                  ║
║                            │   ALREDEDOR DE       │                 ║
║                            │   AMBAS PATAS        │                 ║
║                             ╲                    ╱                  ║
║                              ╰─────────┬────────╯                   ║
║                                        │                             ║
║                                        ▼                             ║
║                                   TIRAR para                         ║
║                                   ajustar                            ║
║                                                                      ║
║   PASO 3: Conectar al gambrel/gancho                                ║
║                                                                      ║
║                       ┌─────────┐                                   ║
║                       │ GAMBREL │                                   ║
║                       └────┬────┘                                   ║
║                         ╱     ╲                                      ║
║                        ╱       ╲                                     ║
║                    ┌──┴──┐ ┌──┴──┐                                 ║
║                    │PATA │ │PATA │ ←── Cada pata en                ║
║                    │     │ │     │     un gancho                   ║
║                    └─────┘ └─────┘                                 ║
║                                                                      ║
║   PASO 4: IZAR                                                      ║
║                                                                      ║
║   • Una persona opera el polipasto                                  ║
║   • Otra guía el cuerpo para que no golpee nada                    ║
║   • Subir hasta altura de trabajo                                   ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝


### 8.5 Tiempos de Desangrado

> [!info] **⏱️ CUÁNTO TIEMPO DEBE SANGRAR**

|Especie|Peso|Tiempo Mínimo|Tiempo Ideal|Tiempo Máximo|
|---|---|---|---|---|
|🐐 **Cabra pequeña**|20-30 kg|3 minutos|4-5 minutos|8 minutos|
|🐐 **Cabra grande**|30-50 kg|4 minutos|5-6 minutos|10 minutos|
|🐑 **Cordero**|20-35 kg|3 minutos|4-5 minutos|8 minutos|
|🐑 **Oveja adulta**|35-60 kg|4 minutos|5-7 minutos|10 minutos|
|🐷 **Cerdo mediano**|50-70 kg|5 minutos|6-8 minutos|12 minutos|
|🐷 **Cerdo grande**|70-100 kg|6 minutos|8-10 minutos|15 minutos|

> [!tip] **📋 VERIFICACIÓN DE DESANGRADO COMPLETO**
> 
> El desangrado está completo cuando:
> 
> |Señal|Descripción|
> |---|---|
> |**Flujo**|De chorro fuerte → goteo espaciado → gotas ocasionales|
> |**Color sangre**|Cambia de rojo brillante (arterial) a oscuro (residual)|
> |**Volumen**|Cabra/oveja: 2-4 litros|
> |**Movimientos**|Todos los espasmos cesaron|
> |**Ojos**|Completamente vidriosos, sin respuesta|
> |**Cuerpo**|Flácido, sin tensión|

### 8.6 Verificación de Muerte

> [!danger] **☠️ CONFIRMAR MUERTE ANTES DE CONTINUAR**
> 
> **NUNCA** procedas al desollado/escaldado si hay CUALQUIER signo de vida.

**Pruebas de Verificación:**

 
╔══════════════════════════════════════════════════════════════════════╗
║              VERIFICACIÓN DE MUERTE                                 ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   PRUEBA 1: REFLEJO CORNEAL                                         ║
║   ─────────────────────────────                                      ║
║                                                                      ║
║   • Tocar el ojo con un dedo limpio                                 ║
║   • MUERTO: Sin respuesta, ojo abierto e inmóvil                    ║
║   • VIVO: Parpadeo o retracción                                     ║
║                                                                      ║
║   PRUEBA 2: REFLEJO DE PATA                                         ║
║   ─────────────────────────────                                      ║
║                                                                      ║
║   • Pellizcar entre las pezuñas (zona sensible)                     ║
║   • MUERTO: Sin retracción                                          ║
║   • VIVO: Retira la pata                                            ║
║                                                                      ║
║   PRUEBA 3: RESPIRACIÓN                                             ║
║   ─────────────────────────                                          ║
║                                                                      ║
║   • Observar el pecho por 30 segundos                               ║
║   • MUERTO: Sin movimiento respiratorio                             ║
║   • VIVO: Movimiento del tórax                                      ║
║                                                                      ║
║   PRUEBA 4: TONO MUSCULAR                                           ║
║   ────────────────────────                                           ║
║                                                                      ║
║   • Intentar mover una pata                                         ║
║   • MUERTO: Completamente flácido                                   ║
║   • VIVO: Resistencia, tensión                                      ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   ⚠️ NOTA IMPORTANTE:                                               ║
║   Los movimientos reflejos (patadas, temblores) pueden              ║
║   continuar varios minutos después de la muerte. Esto es            ║
║   NORMAL y no indica que el animal esté vivo.                       ║
║                                                                      ║
║   Lo que indica VIDA es:                                            ║
║   • Respuesta COORDINADA al estímulo                                ║
║   • Intento de levantarse                                           ║
║   • Vocalización                                                    ║
║   • Respiración rítmica                                             ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝

### 8.7 Aprovechamiento de la Sangre

> [!note]- **🩸 USOS DE LA SANGRE** _(Click para expandir)_
> 
> La sangre de animales medianos es un recurso valioso:
> 
> |Uso|Preparación|Rendimiento Esperado|
> |---|---|---|
> |**Morcilla/Rellena**|Mezclar con grasa, especias, cebollas; embutir en tripas|2-5 kg producto|
> |**Sangrecita frita**|Coagular, cortar en cubos, freír|Plato directo|
> |**Sangre seca**|Deshidratar para conservar|Proteína de emergencia|
> |**Fertilizante**|Diluir 1:20 con agua|Excelente para plantas|
> |**Alimento animal**|Cocinar y mezclar con salvado|Para cerdos, gallinas|
> 
> **Volumen esperado:**
> 
> |Especie|Peso vivo|Sangre recuperable|
> |---|---|---|
> |Cabra 30 kg|~2-2.5 litros||
> |Oveja 40 kg|~2.5-3 litros||
> |Cerdo 80 kg|~4-5 litros||
> 
> **Conservación:**
> 
> - Sangre fresca: usar dentro de 2-4 horas
> - Con sal (2%): hasta 24 horas refrigerada
> - Cocinada: 2-3 días refrigerada
> - Seca: meses si se mantiene seca

---

## 🖼️ Prompts de Imagen - Parte 2

> [!abstract]- 🖼️ **PROMPT DE IMAGEN 4: Puntos de Aturdimiento Detallados** _(Click para expandir)_
> 
> **Escena:** Diagrama técnico mostrando las tres cabezas (cabra, oveja, cerdo) con líneas guía precisas para localizar el punto de aturdimiento. Incluir líneas imaginarias ojo-cuerno.
> 
> **Estilo:** Diagrama veterinario/anatómico, líneas de construcción visibles, fondo blanco
> 
> **Elementos clave:**
> 
> - Cabra CON cuernos y SIN cuernos (dos variantes)
> - Oveja con indicación de lana
> - Cerdo con hocico prominente
> - Líneas rojas indicando la "X" del punto
> - Ángulo de 90° indicado
> 
> ** o en imagen:** "Línea ojo-cuerno", "PUNTO DE IMPACTO", "90° perpendicular"
> 
> **Proporción:** 16:9

> [!abstract]- 🖼️ **PROMPT DE IMAGEN 5: Técnica de Corte para Desangrado** _(Click para expandir)_
> 
> **Escena:** Diagrama médico mostrando la anatomía del cuello con corte transversal, indicando la posición de yugulares, carótidas, tráquea y esófago. Zona de corte claramente marcada.
> 
> **Estilo:** Ilustración médica/anatómica, colores codificados por estructura
> 
> **Elementos clave:**
> 
> - Corte transversal del cuello
> - Arterias carótidas (rojo)
> - Venas yugulares (azul)
> - Tráquea (celeste)
> - Esófago (beige)
> - Vértebras (blanco)
> - Línea de corte indicada
> 
> ** o en imagen:** Etiquetas anatómicas, "CORTAR AQUÍ", profundidad de corte
> 
> **Proporción:** 1:1

> [!abstract]- 🖼️ **PROMPT DE IMAGEN 6: Posición de Izado para Desangrado** _(Click para expandir)_
> 
> **Escena:** Ilustración técnica mostrando un animal (silueta genérica) correctamente izado por las patas traseras con gambrel, sistema de poleas visible, balde para sangre debajo.
> 
> **Estilo:** Diagrama técnico instructivo, medidas anotadas
> 
> **Elementos clave:**
> 
> - Viga de soporte
> - Sistema de poleas/polipasto
> - Gancho gambrel separando patas
> - Animal colgado cabeza abajo
> - Balde recolector
> - Altura indicada (cabeza a 30-50 cm del suelo)
> - Operador de referencia
> 
> ** o en imagen:** Medidas, etiquetas de componentes, "ZONA DE CORTE"
> 
> **Proporción:** 4:3
---
## 9. Fase 4A: Desollado (Cabras y Ovejas)

> [!info] **🎯 OBJETIVO DEL DESOLLADO**
> 
> Separar completamente la piel del cuerpo sin dañar la carne ni el cuero. Un desollado bien hecho produce:
> 
> - Carne limpia sin pelos ni contaminación
> - Cuero íntegro para curtido posterior
> - Mínimo desperdicio de carne adherida al cuero

> [!warning] **⚠️ DIFERENCIA CRÍTICA CON CERDOS**
> 
> **Cabras y ovejas → DESOLLADO** (se quita la piel)  
> **Cerdos → ESCALDADO** (se mantiene la piel, se quitan las cerdas)
> 
> Si tienes un cerdo, salta a la [[#10. Fase 4B Escaldado y Pelado (Cerdos)]]

### 9.1 Principios del Desollado

> [!tip] **🔪 REGLAS FUNDAMENTALES**
> 
> 1. **El cuchillo corta PIEL, no CARNE** — La piel debe separarse de la carne, no cortar la carne
> 2. **Trabajar del centro hacia afuera** — Empezar por la línea ventral, expandir hacia los lados
> 3. **Usar las manos tanto como el cuchillo** — Muchas veces la piel se separa mejor tirando que cortando
> 4. **Mantener tensión** — Siempre tirar de la piel mientras cortas para que la separación sea clara
> 5. **Filo constante** — Afilar frecuentemente durante el proceso

### 9.2 Cortes Iniciales

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              CORTES INICIALES PARA DESOLLADO                        ║
║                    (Animal Colgado)                                  ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   El animal está colgado de las patas traseras.                     ║
║   Vista FRONTAL (vientre hacia ti)                                  ║
║                                                                      ║
║                    ┌─────────┐                                      ║
║                    │ GAMBREL │                                      ║
║                    └────┬────┘                                      ║
║                      ╱     ╲                                         ║
║               ┌─────┴─┐ ┌─┴─────┐                                  ║
║               │PATA   │ │   PATA│                                  ║
║               │TRAS.  │ │  TRAS.│                                  ║
║               │ IZQ   │ │   DER │                                  ║
║               └───┬───┘ └───┬───┘                                  ║
║         CORTE 3 ──╫─────────╫── CORTE 3                            ║
║     (circular)    ║         ║   (circular)                          ║
║                   ║         ║                                       ║
║              ┌────╫─────────╫────┐                                 ║
║              │    ║ PERINEO ║    │                                 ║
║    CORTE 2 ──╫════╬════╦════╬════╫── CORTE 2                       ║
║  (interno    │    ║    ║    ║    │   (interno                      ║
║   pierna)    │    ║    ║    ║    │    pierna)                      ║
║              │    ║    ║    ║    │                                 ║
║              │    ║    ║    ║    │                                 ║
║              └────╫────╫────╫────┘                                 ║
║                   ║    ║    ║                                       ║
║                   ║    ║    ║                                       ║
║                   ║    ║    ║                                       ║
║              ┌────╫────╫────╫────┐                                 ║
║              │    ║    ║    ║    │                                 ║
║              │    ║ CORTE 1 ║    │                                 ║
║              │    ║ (línea  ║    │                                 ║
║              │    ║ ventral)║    │                                 ║
║              │    ║    ║    ║    │                                 ║
║              │    ║    ║    ║    │                                 ║
║              │    ║    ║    ║    │                                 ║
║              │    ║    ║    ║    │                                 ║
║              └────╫────╫────╫────┘                                 ║
║                   ║    ║    ║                                       ║
║            CORTE 4╫────╫────╫CORTE 4                               ║
║          (pata    ║    ║    ║ (pata                                ║
║          delant.) ║    ▼    ║ delant.)                             ║
║                   ║         ║                                       ║
║              ┌────╫─────────╫────┐                                 ║
║              │    ║ PECHO   ║    │                                 ║
║              │    ║         ║    │                                 ║
║              └────╫─────────╫────┘                                 ║
║                   ║         ║                                       ║
║                   ▼         ▼                                       ║
║              ┌─────────────────┐                                   ║
║              │     CABEZA      │ (ya removida o por remover)       ║
║              └─────────────────┘                                   ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   ORDEN DE CORTES:                                                  ║
║   ────────────────                                                   ║
║   1. CORTE VENTRAL: Desde perineo hasta pecho (línea media)        ║
║   2. CORTES PIERNA TRASERA: Circular + interno de cada pierna      ║
║   3. CORTES CIRCULARES PATAS: Alrededor de cada pata               ║
║   4. CORTES PATA DELANTERA: Similar a trasera                      ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 9.3 Procedimiento Detallado de Desollado

#### Paso 1: Corte Ventral (Línea Media)

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              CORTE VENTRAL - LÍNEA MEDIA                            ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   INICIO: Área del perineo (entre patas traseras)                   ║
║   FIN: Pecho/esternón                                               ║
║                                                                      ║
║   TÉCNICA:                                                          ║
║   ─────────                                                          ║
║                                                                      ║
║   1. Pellizcar la piel entre los dedos para separarla               ║
║      de la carne subyacente                                         ║
║                                                                      ║
║            ┌─────────────────────┐                                  ║
║            │    ╱▓▓▓▓▓▓▓▓╲       │                                  ║
║            │   ╱ ▓ PIEL ▓ ╲      │ ←── Piel levantada              ║
║            │  │  ▓▓▓▓▓▓▓▓  │     │     entre dedos                  ║
║            │  │            │     │                                  ║
║            │   ╲  CARNE   ╱      │ ←── Carne debajo                 ║
║            │    ╲        ╱       │                                  ║
║            └─────────────────────┘                                  ║
║                                                                      ║
║   2. Insertar el cuchillo con el filo hacia ARRIBA                  ║
║      (alejándose de la carne)                                       ║
║                                                                      ║
║            ┌─────────────────────┐                                  ║
║            │    ╱▓▓▓▓▓▓▓▓╲       │                                  ║
║            │   ╱ ▓ PIEL ▓ ╲      │                                  ║
║            │  │  🔪▲       │     │ ←── Filo hacia arriba            ║
║            │  │    │       │     │     cortando PIEL                ║
║            │   ╲   │      ╱      │     no carne                     ║
║            │    ╲  │     ╱       │                                  ║
║            └───────┼─────────────┘                                  ║
║                    │                                                 ║
║                    ▼                                                 ║
║              Dirección del corte                                     ║
║              (hacia el pecho)                                        ║
║                                                                      ║
║   3. Cortar en línea recta siguiendo la línea alba                  ║
║      (línea blanca natural en el centro del vientre)                ║
║                                                                      ║
║   ⚠️ PRECAUCIÓN: NO perforar la cavidad abdominal                  ║
║      Solo estás cortando PIEL, no músculo                           ║
║                                                                      ║
║   PROFUNDIDAD: Solo piel (0.5-1.5 cm según especie/edad)           ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

#### Paso 2: Cortes Circulares y de las Patas

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              CORTES DE LAS PATAS                                    ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   PATAS TRASERAS (donde está colgado el animal):                    ║
║   ─────────────────────────────────────────────                      ║
║                                                                      ║
║   A. CORTE CIRCULAR (alrededor de la pata)                          ║
║                                                                      ║
║              ┌─────────────┐                                        ║
║              │    PATA     │                                        ║
║              │             │                                        ║
║        ══════╪═════════════╪══════  ←── Corte circular              ║
║              │             │           justo ARRIBA del             ║
║              │   CORVEJÓN  │           corvejón (rodilla)           ║
║              │             │                                        ║
║              └─────────────┘                                        ║
║                    │                                                 ║
║                    ▼                                                 ║
║               (hacia pezuña)                                         ║
║                                                                      ║
║   B. CORTE INTERNO DE LA PIERNA                                     ║
║      (conecta el corte circular con el corte ventral)               ║
║                                                                      ║
║              ┌─────────────────────────┐                            ║
║              │                         │                            ║
║              │         MUSLO           │                            ║
║              │                         │                            ║
║              │    ╔═══════════════╗    │                            ║
║              │    ║               ║    │                            ║
║              │    ║  CORTE DESDE  ║    │ ←── Por la cara            ║
║              │    ║  CORVEJÓN     ║    │     interna del            ║
║              │    ║  HASTA        ║    │     muslo                  ║
║              │    ║  PERINEO      ║    │                            ║
║              │    ║               ║    │                            ║
║              │    ╚═══════╦═══════╝    │                            ║
║              │            ║            │                            ║
║              └────────────╫────────────┘                            ║
║                           ║                                          ║
║                           ▼                                          ║
║                      (al corte ventral)                              ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   PATAS DELANTERAS:                                                 ║
║   ─────────────────                                                  ║
║                                                                      ║
║   A. CORTE CIRCULAR (similar, arriba de la rodilla)                 ║
║                                                                      ║
║   B. CORTE INTERNO DEL BRAZO                                        ║
║      (desde la rodilla hasta la axila)                              ║
║                                                                      ║
║              ┌─────────────────────────┐                            ║
║              │                         │                            ║
║              │      PALETA/BRAZO       │                            ║
║              │                         │                            ║
║              │    ╔═══════════════╗    │                            ║
║              │    ║               ║    │                            ║
║              │    ║  CORTE DESDE  ║    │ ←── Por la cara            ║
║              │    ║  RODILLA      ║    │     interna                ║
║              │    ║  HASTA        ║    │                            ║
║              │    ║  AXILA        ║    │                            ║
║              │    ║               ║    │                            ║
║              │    ╚═══════╦═══════╝    │                            ║
║              │            ║            │                            ║
║              └────────────╫────────────┘                            ║
║                           ║                                          ║
║                           ▼                                          ║
║                    (conecta con corte                                ║
║                     ventral en pecho)                                ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

#### Paso 3: Separación de la Piel

> [!tip] **✋ LA TÉCNICA DEL "PUÑO"**
> 
> Una vez hechos los cortes iniciales, la piel se separa mayormente con las manos, no con el cuchillo.

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              TÉCNICA DE SEPARACIÓN CON PUÑO                         ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   La piel de cabras y ovejas se adhiere a la carne por una          ║
║   capa de tejido conectivo fino. Este tejido se rompe más           ║
║   fácilmente con presión que con corte.                             ║
║                                                                      ║
║   TÉCNICA:                                                          ║
║   ─────────                                                          ║
║                                                                      ║
║   1. Con los cortes hechos, identificar donde la piel               ║
║      empieza a separarse                                            ║
║                                                                      ║
║   2. Cerrar el puño y empujar ENTRE la piel y la carne             ║
║                                                                      ║
║              PIEL                                                    ║
║         ▓▓▓▓▓▓▓▓▓▓▓▓▓▓                                              ║
║        ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓                                             ║
║       ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓                                            ║
║       ─────────┬─────────                                            ║
║                │ ←── Zona de separación                              ║
║           ┌────┴────┐                                               ║
║           │   👊    │ ←── Puño cerrado                              ║
║           │  PUÑO   │     empujando                                 ║
║           └────┬────┘                                               ║
║                │                                                     ║
║       ═════════╪═════════                                            ║
║                │                                                     ║
║           CARNE/MÚSCULO                                              ║
║                                                                      ║
║   3. Empujar con movimiento firme pero controlado                   ║
║      La piel se "despega" de la carne                               ║
║                                                                      ║
║   4. Avanzar progresivamente, separando áreas cada vez              ║
║      más grandes                                                     ║
║                                                                      ║
║              PIEL (separándose)                                      ║
║         ▓▓▓▓▓▓▓▓▓▓▓▓▓▓                                              ║
║        ▓▓▓▓▓▓▓▓▓▓▓╱                                                 ║
║       ▓▓▓▓▓▓▓▓▓▓╱                                                   ║
║       ─────────╱                                                     ║
║               ╱                                                      ║
║              ╱  ←── Piel separándose                                ║
║         ┌───╱───┐                                                   ║
║         │  👊   │                                                   ║
║         └───────┘                                                   ║
║                                                                      ║
║       ════════════════                                               ║
║                                                                      ║
║           CARNE LIMPIA                                               ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   CUÁNDO USAR EL CUCHILLO:                                          ║
║   ─────────────────────────                                          ║
║   • Cuando el tejido conectivo es muy fuerte                        ║
║   • En zonas donde hay grasa adherida                               ║
║   • Alrededor de las glándulas mamarias (hembras)                   ║
║   • En el área del cuello y cabeza                                  ║
║   • Siempre cortando HACIA la piel, no hacia la carne              ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

#### Paso 4: Zonas Especiales

> [!warning]- **⚠️ ZONAS QUE REQUIEREN CUIDADO ESPECIAL** _(Click para expandir)_
> 
> **COLA:**
> 
> - Cortar alrededor de la base de la cola
> - La cola puede quedarse con la piel o con el cuerpo (preferencia)
> - Si se deja con el cuerpo, desarticular cortando entre vértebras
> 
> **ZONA GENITAL (machos):**
> 
> - Cortar alrededor del pene/prepucio con cuidado
> - No perforar la uretra (contamina con orina)
> - La piel del escroto se quita con el resto de la piel
> 
> **GLÁNDULAS MAMARIAS (hembras):**
> 
> - Mayor adherencia de grasa
> - Separar con cuchillo, no con puño
> - Evitar perforar los tejidos glandulares
> 
> **CUELLO:**
> 
> - La piel está más adherida
> - Requiere más trabajo con cuchillo
> - Tirar de la piel hacia abajo mientras cortas
> 
> **CABEZA:**
> 
> - Opción A: Cortar la piel alrededor de las orejas, ojos y hocico
> - Opción B: Separar la cabeza primero y despellejar aparte
> - La piel de la cabeza generalmente no se aprovecha (se descarta)

### 9.4 Secuencia Completa de Desollado


```mermaid
flowchart TD
    A[🐐 Animal colgado<br>desangrado] --> B[1. Corte ventral<br>perineo → pecho]
    B --> C[2. Cortes circulares<br>patas traseras]
    C --> D[3. Cortes internos<br>piernas traseras]
    D --> E[4. Separar piel<br>de piernas con puño]
    E --> F[5. Separar piel<br>de flancos y lomo]
    F --> G[6. Cortes circulares<br>patas delanteras]
    G --> H[7. Cortes internos<br>brazos]
    H --> I[8. Separar piel<br>de paletas y pecho]
    I --> J[9. Trabajar<br>zona del cuello]
    J --> K{¿Cabeza<br>incluida?}
    K -->|Sí| L[10. Despellejar<br>cabeza]
    K -->|No| M[10. Cortar piel<br>en base cuello]
    L --> N[✅ Piel removida<br>completamente]
    M --> N
    
    style A fill:#74c0fc
    style N fill:#51cf66
```

### 9.5 Diferencias entre Cabra y Oveja

|Aspecto|🐐 CABRA|🐑 OVEJA|
|---|---|---|
|**Adherencia de piel**|Menor, se separa más fácil|Mayor, especialmente con lana|
|**Grasa subcutánea**|Casi ninguna|Capa variable|
|**Lana/pelo**|Pelo corto|Lana (dificulta visualización)|
|**Tiempo estimado**|15-25 minutos|25-40 minutos|
|**Técnica dominante**|70% puño, 30% cuchillo|50% puño, 50% cuchillo|
|**Preparación recomendada**|Ninguna especial|Esquilar 1-2 semanas antes si es posible|

> [!tip] **🐑 OVEJA CON LANA: CONSEJOS ESPECIALES**
> 
> Si la oveja no fue esquilada:
> 
> 1. **La lana dificulta ver los cortes** — Trabaja más lento, palpa constantemente
> 2. **La lanolina hace todo resbaloso** — Limpia las manos frecuentemente
> 3. **Mayor riesgo de cortar mal** — Usa cuchillo con extrema precaución
> 4. **La lana queda con la piel** — Normal, se puede lavar/procesar después
> 5. **Considera esquilar primero** — 10 minutos de esquilado ahorra 20 de desollado difícil

### 9.6 Resultado Final del Desollado

> [!success] **✅ VERIFICACIÓN DE DESOLLADO CORRECTO**
> 
> |Verificar|Correcto|Incorrecto|
> |---|---|---|
> |**Carne**|Limpia, sin pelos|Pelos adheridos|
> |**Músculo**|Íntegro, sin cortes|Cortes profundos en la carne|
> |**Grasa**|Distribuida naturalmente|Arrancada con la piel|
> |**Cuero**|Íntegro, sin agujeros|Agujeros, desgarros|
> |**Tiempo**|20-40 minutos|>60 minutos|

---

## 10. Fase 4B: Escaldado y Pelado (Cerdos)

> [!danger] **🐷 SOLO PARA CERDOS**
> 
> Este proceso es EXCLUSIVO para cerdos. NO intentes escaldar cabras u ovejas.
> 
> Los cerdos NO se desollan porque:
> 
> - La piel del cerdo es comestible (cuero, chicharrón)
> - La grasa subcutánea (tocino) está adherida a la piel
> - El cuero de cerdo no tiene valor para curtido

### 10.1 Preparación del Agua de Escaldado

> [!warning] **🌡️ TEMPERATURA CRÍTICA**
> 
> |Parámetro|Valor|Consecuencia si se desvía|
> |---|---|---|
> |**Temperatura**|60-65°C|<55°C: cerdas no sueltan / >70°C: piel se cocina|
> |**Volumen**|150-200 litros|Menos: no cubre el cerdo, temperatura baja|
> |**Tiempo inmersión**|3-6 minutos|Menos: cerdas duras / Más: piel cocida|

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              SISTEMA DE ESCALDADO PARA CERDOS                       ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   OPCIÓN A: BARRIL/TINA GRANDE                                      ║
║   ─────────────────────────────                                      ║
║                                                                      ║
║              ┌─────────────────────────────┐                        ║
║             ╱                               ╲                        ║
║            │                                 │                       ║
║            │    ░░░░░░░░░░░░░░░░░░░░░░░     │                       ║
║            │   ░░░░░ AGUA 60-65°C ░░░░░░    │ ←── 150-200 litros   ║
║            │  ░░░░░░░░░░░░░░░░░░░░░░░░░░   │                       ║
║            │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │                       ║
║            │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │                       ║
║            │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │                       ║
║            │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │                       ║
║             ╲                             ╱                         ║
║              └─────────────────────────────┘                        ║
║                           │                                          ║
║                    ┌──────┴──────┐                                  ║
║                    │   FOGÓN     │                                  ║
║                    │  (mantener  │ ←── Fuego BAJO constante        ║
║                    │   caliente) │     para mantener temperatura    ║
║                    └─────────────┘                                  ║
║                                                                      ║
║   Dimensiones mínimas del barril:                                   ║
║   • Diámetro: 80-100 cm                                             ║
║   • Altura: 80-100 cm                                               ║
║   • Capacidad: 200+ litros                                          ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   OPCIÓN B: MESA DE ESCALDADO (sin inmersión completa)              ║
║   ─────────────────────────────────────────────────────              ║
║                                                                      ║
║   Si no tienes un contenedor suficientemente grande:                ║
║                                                                      ║
║   ┌───────────────────────────────────────────────────────┐        ║
║   │                                                       │        ║
║   │    🐷 CERDO EN MESA/SUPERFICIE                       │        ║
║   │                                                       │        ║
║   │    Verter agua caliente sobre secciones              │        ║
║   │    Cubrir con sacos/telas para retener calor         │        ║
║   │    Trabajar por zonas                                 │        ║
║   │                                                       │        ║
║   └───────────────────────────────────────────────────────┘        ║
║              ↑                   ↑                                   ║
║         ┌────┴────┐         ┌────┴────┐                             ║
║         │  AGUA   │         │  AGUA   │                             ║
║         │ CALIENTE│         │ CALIENTE│ ←── Verter repetidamente   ║
║         │  (olla) │         │  (olla) │                             ║
║         └─────────┘         └─────────┘                             ║
║                                                                      ║
║   Este método es más lento pero funciona si no hay barril.          ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 10.2 Proceso de Escaldado

> [!tip] **📋 PROCEDIMIENTO PASO A PASO**


```mermaid
flowchart TD
    A[🐷 Cerdo desangrado] --> B[Verificar temperatura<br>agua: 60-65°C]
    B --> C[Sumergir cerdo<br>en el agua]
    C --> D[Mover/rotar<br>constantemente]
    D --> E{¿3-6 minutos?}
    E -->|No| D
    E -->|Sí| F[Prueba de cerda]
    F --> G{¿Cerda sale<br>fácilmente?}
    G -->|No| H[30-60 seg más]
    H --> F
    G -->|Sí| I[Sacar del agua]
    I --> J[RASPAR<br>INMEDIATAMENTE]
    
    style A fill:#74c0fc
    style J fill:#51cf66
```

**Detalle del Proceso:**

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              ESCALDADO DEL CERDO                                    ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   PASO 1: INMERSIÓN                                                 ║
║   ─────────────────                                                  ║
║                                                                      ║
║   • Bajar el cerdo al agua con cuidado (pesa 50-100 kg)            ║
║   • NECESITAS 2-3 PERSONAS para esto                               ║
║   • Usar ganchos, cuerdas o poleas para controlar                  ║
║                                                                      ║
║              ┌─────────────────────────────┐                        ║
║             ╱░░░░░░░░░░░░░░░░░░░░░░░░░░░░░╲                         ║
║            │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│                        ║
║            │░░░░░░░┌───────────────┐░░░░░░░│                        ║
║            │░░░░░░░│               │░░░░░░░│                        ║
║            │░░░░░░░│   🐷 CERDO   │░░░░░░░│ ←── Completamente     ║
║            │░░░░░░░│               │░░░░░░░│     sumergido         ║
║            │░░░░░░░│               │░░░░░░░│                        ║
║            │░░░░░░░└───────────────┘░░░░░░░│                        ║
║            │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│                        ║
║             ╲░░░░░░░░░░░░░░░░░░░░░░░░░░░░░╱                         ║
║              └─────────────────────────────┘                        ║
║                                                                      ║
║   PASO 2: MOVIMIENTO CONSTANTE                                      ║
║   ─────────────────────────────                                      ║
║                                                                      ║
║   • Rotar el cerdo para que todas las partes se escalden           ║
║   • Usar palos o ganchos para manipular                             ║
║   • Cada 30-60 segundos, girar 90°                                  ║
║   • TIEMPO TOTAL: 3-6 minutos                                       ║
║                                                                      ║
║   PASO 3: PRUEBA DE CERDA                                           ║
║   ───────────────────────                                            ║
║                                                                      ║
║   • Sacar parcialmente una pata                                     ║
║   • Intentar arrancar cerdas con la mano                            ║
║                                                                      ║
║         ┌─────────┐                                                 ║
║         │  PATA   │                                                 ║
║         │         │                                                 ║
║         │ |||||||│ ←── Cerdas (pelos gruesos)                      ║
║         │ |||||||│                                                  ║
║         └─────────┘                                                 ║
║              │                                                       ║
║              ▼                                                       ║
║         ¿Salen fácil al tirar?                                      ║
║                                                                      ║
║         SÍ → ✅ Listo, sacar del agua                               ║
║         NO → ⏳ Más tiempo de escaldado                             ║
║                                                                      ║
║   ⚠️ Si las cerdas se "cocinan" y se ponen blandas/gomosas         ║
║      = demasiado caliente o demasiado tiempo                        ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 10.3 Raspado/Depilado

> [!danger] **⏱️ ACTUAR RÁPIDO**
> 
> El raspado debe hacerse INMEDIATAMENTE después del escaldado. Si la piel se enfría, las cerdas vuelven a adherirse.

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              RASPADO DE CERDAS                                      ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   HERRAMIENTAS:                                                     ║
║   ─────────────                                                      ║
║                                                                      ║
║   ┌───────────────────┐     ┌───────────────────┐                  ║
║   │                   │     │                   │                  ║
║   │   RASPADOR DE     │     │    CUCHILLO       │                  ║
║   │   CAMPANA/COPA    │     │    SIN FILO       │                  ║
║   │                   │     │    (o invertido)  │                  ║
║   │    ┌───────┐      │     │                   │                  ║
║   │   ╱ ▓▓▓▓▓▓▓ ╲     │     │    ═══════════    │                  ║
║   │  │ ▓▓▓▓▓▓▓▓▓ │    │     │        │          │                  ║
║   │  │ ▓▓▓▓▓▓▓▓▓ │    │     │        │          │                  ║
║   │   ╲ ▓▓▓▓▓▓▓ ╱     │     │        │          │                  ║
║   │    └───┬───┘      │     │        │          │                  ║
║   │        │          │     │    ┌───┴───┐      │                  ║
║   │    ┌───┴───┐      │     │    │ MANGO │      │                  ║
║   │    │ MANGO │      │     │    └───────┘      │                  ║
║   │    └───────┘      │     │                   │                  ║
║   └───────────────────┘     └───────────────────┘                  ║
║                                                                      ║
║   Alternativas: Tapa de olla, lata cortada, piedra plana           ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   TÉCNICA DE RASPADO:                                               ║
║   ───────────────────                                                ║
║                                                                      ║
║   1. Colocar cerdo en superficie de trabajo (mesa, suelo limpio)   ║
║                                                                      ║
║   2. Trabajar RÁPIDO, la piel se enfría                            ║
║                                                                      ║
║   3. Movimiento del raspador:                                       ║
║                                                                      ║
║            ┌─────────────────────────────────────┐                  ║
║            │                                     │                  ║
║            │  ──────→  ──────→  ──────→         │ ←── Siempre     ║
║            │  |||||    |||||    |||||           │     en la misma ║
║            │  CERDAS   raspando  PIEL           │     dirección   ║
║            │           hacia     LIMPIA         │                  ║
║            │           afuera                   │                  ║
║            │                                     │                  ║
║            └─────────────────────────────────────┘                  ║
║                                                                      ║
║   4. Verter agua caliente periódicamente para mantener             ║
║      la piel caliente                                               ║
║                                                                      ║
║   5. Trabajar por zonas:                                            ║
║      • Empezar por cabeza y patas (se enfrían más rápido)          ║
║      • Luego lomo y costados                                        ║
║      • Finalmente vientre                                           ║
║                                                                      ║
║   TIEMPO ESTIMADO: 20-40 minutos (depende del tamaño y ayuda)      ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 10.4 Chamuscado

> [!info] **🔥 PASO FINAL PARA LIMPIAR CERDAS RESIDUALES**
> 
> Después del raspado, siempre quedan algunas cerdas cortas o finas. El chamuscado las elimina.

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              CHAMUSCADO DEL CERDO                                   ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   HERRAMIENTAS:                                                     ║
║   ─────────────                                                      ║
║                                                                      ║
║   • Soplete de gas (ideal)                                          ║
║   • Paja/hierba seca encendida (tradicional)                        ║
║   • Papel periódico enrollado y encendido                           ║
║   • Antorcha improvisada                                            ║
║                                                                      ║
║   TÉCNICA:                                                          ║
║   ─────────                                                          ║
║                                                                      ║
║        ┌──────────────────────────────────────────┐                 ║
║        │                                          │                 ║
║        │      🐷 CERDO (ya raspado)              │                 ║
║        │                                          │                 ║
║        │   🔥──────────────────────→              │ ←── Pasar      ║
║        │                                          │     llama       ║
║        │   Movimiento constante,                 │     rápidamente ║
║        │   sin detenerse en un punto             │                 ║
║        │                                          │                 ║
║        └──────────────────────────────────────────┘                 ║
║                                                                      ║
║   • La llama quema las cerdas residuales instantáneamente          ║
║   • NO quemar la piel (solo pasar rápido)                          ║
║   • Olor a pelo quemado es NORMAL                                   ║
║   • La piel puede oscurecerse ligeramente (normal)                  ║
║                                                                      ║
║   DESPUÉS DEL CHAMUSCADO:                                           ║
║   ───────────────────────                                            ║
║   • Raspar suavemente con cuchillo para quitar residuos            ║
║   • Lavar con agua para quitar hollín                               ║
║   • La piel debe quedar LISA y LIMPIA                               ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 10.5 Resultado del Escaldado/Pelado

> [!success] **✅ VERIFICACIÓN DE ESCALDADO CORRECTO**
> 
> |Verificar|Correcto|Incorrecto|
> |---|---|---|
> |**Piel**|Lisa, sin cerdas, color uniforme|Cerdas residuales, manchas|
> |** ura**|Firme pero flexible|Cocida (blanca, gomosa) o cruda (cerdas duras)|
> |**Orejas**|Limpias, sin cerdas|Con cerdas, difíciles de limpiar|
> |**Patas**|Pezuñas pueden removerse fácil|Pezuñas muy adheridas|
> |**Tiempo total**|30-60 minutos|>90 minutos|

> [!warning] **⚠️ REMOCIÓN DE PEZUÑAS**
> 
> Después del escaldado, las pezuñas se ablandan y pueden removerse:
> 
> 1. Torcer la pezuña hacia los lados
> 2. Si está bien escaldada, se desprende fácilmente
> 3. Si no sale, usar cuchillo para cortar ligamentos
> 4. Las pezuñas NO son comestibles pero pueden usarse para gelatina

---

## 11. Fase 5: Eviscerado

> [!danger] **⚠️ FASE DE MAYOR RIESGO DE CONTAMINACIÓN**
> 
> El eviscerado es el momento donde más fácilmente se puede arruinar toda la carne por:
> 
> - Ruptura del rumen/estómago
> - Ruptura de intestinos
> - Ruptura de vesícula biliar
> - Ruptura de vejiga

### 11.1 Principios del Eviscerado

> [!tip] **🎯 REGLAS FUNDAMENTALES**
> 
> 1. **CORTES SUPERFICIALES** — Solo profundizar cuando veas lo que cortas
> 2. **EL CUCHILLO CORTA HACIA AFUERA** — Filo hacia arriba/afuera, nunca hacia las vísceras
> 3. **USA LOS DEDOS COMO GUÍA** — Dos dedos debajo de la piel protegen los órganos
> 4. **NO PRISA** — Mejor lento y limpio que rápido y contaminado
> 5. **GRAVEDAD A TU FAVOR** — El animal colgado hace que las vísceras caigan

### 11.2 Posición para Eviscerado

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              POSICIÓN DE EVISCERADO                                 ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   El animal debe estar COLGADO de las patas traseras               ║
║   a altura cómoda de trabajo.                                       ║
║                                                                      ║
║        ┌───────────────────────────────────────────┐                ║
║        │              VIGA/SOPORTE                 │                ║
║        └───────────────────┬───────────────────────┘                ║
║                            │                                         ║
║                       ┌────┴────┐                                   ║
║                       │ GAMBREL │                                   ║
║                       └────┬────┘                                   ║
║                         ╱     ╲                                      ║
║                    ┌───┴───┐ ┌───┴───┐                             ║
║                    │ PATA  │ │ PATA  │                             ║
║                    │ TRAS. │ │ TRAS. │                             ║
║                    └───┬───┘ └───┬───┘                             ║
║                        │         │                                   ║
║                        └────┬────┘                                  ║
║                             │                                        ║
║                    ┌────────┴────────┐                              ║
║                    │     PELVIS      │ ←── Aquí empezará           ║
║                    │                 │     el corte                 ║
║                    └────────┬────────┘                              ║
║                             │                                        ║
║                    ┌────────┴────────┐                              ║
║                    │                 │                              ║
║                    │    VIENTRE      │ ←── Zona de corte           ║
║                    │   (vísceras     │     principal                ║
║                    │    dentro)      │                              ║
║                    │                 │                              ║
║                    └────────┬────────┘                              ║
║                             │                                        ║
║                    ┌────────┴────────┐                              ║
║                    │     PECHO       │ ←── Hasta el esternón       ║
║                    │                 │                              ║
║                    └────────┬────────┘                              ║
║                             │                                        ║
║                    ┌────────┴────────┐                              ║
║                    │    CUELLO       │                              ║
║                    └────────┬────────┘                              ║
║                             │                                        ║
║                             ▼                                        ║
║                    ┌───────────────┐                                ║
║                    │   CABEZA      │ (o espacio donde estaba)      ║
║                    └───────────────┘                                ║
║                                                                      ║
║   ALTURA IDEAL:                                                     ║
║   • Pelvis a nivel de los ojos del operador                        ║
║   • O vientre a altura del pecho                                    ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 11.3 Secuencia de Eviscerado


```mermaid
flowchart TD
    A[ANIMAL COLGADO] --> B[1-Cortar alrededor del ano]
    B --> C[2-Atar el recto]
    C --> D[3-Corte ventral]
    D --> E{Ruptura?}
    E -->|Si| F[LAVAR YA]
    E -->|No| G[4-Visceras caen]
    F --> G
    G --> H[5-Separar visceras]
    H --> I[6-Visceras comestibles]
    I --> J[7-Organos toracicos]
    J --> K[8-Limpiar cavidad]
    K --> L[CANAL LISTA]
    
    style A fill:#74c0fc
    style L fill:#51cf66
    style F fill:#ff6b6b
```

### 11.4 Paso 1: Preparación del Ano/Recto

> [!danger] **💩 EVITAR CONTAMINACIÓN FECAL**
> 
> El recto conecta los intestinos con el exterior. Si no se maneja correctamente, las heces contaminarán todo.

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              PREPARACIÓN DEL ANO/RECTO                              ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   PASO 1A: CORTE CIRCULAR ALREDEDOR DEL ANO                         ║
║   ──────────────────────────────────────────                         ║
║                                                                      ║
║   Vista posterior del animal:                                        ║
║                                                                      ║
║            ┌─────────────────────────┐                              ║
║            │         COLA            │                              ║
║            │          │              │                              ║
║            │    ┌─────┴─────┐        │                              ║
║            │   ╱             ╲       │                              ║
║            │  │      ●        │      │ ←── ANO                     ║
║            │  │    (ano)      │      │                              ║
║            │   ╲             ╱       │                              ║
║            │    └───────────┘        │                              ║
║            │   ▲             ▲       │                              ║
║            │   │   CORTE     │       │ ←── Corte CIRCULAR          ║
║            │   │  CIRCULAR   │       │     5-8 cm de diámetro      ║
║            │   │             │       │     alrededor del ano       ║
║            └───┴─────────────┴───────┘                              ║
║                                                                      ║
║   TÉCNICA:                                                          ║
║   • Cortar la PIEL en círculo alrededor del ano                    ║
║   • Profundizar gradualmente                                        ║
║   • NO perforar el recto                                            ║
║   • Objetivo: liberar el recto de los tejidos circundantes         ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   PASO 1B: ATAR EL RECTO                                            ║
║   ──────────────────────                                             ║
║                                                                      ║
║   Una vez que el recto está libre de los tejidos:                   ║
║                                                                      ║
║            ┌─────────────┐                                          ║
║            │    RECTO    │                                          ║
║            │   (tubo)    │                                          ║
║            │      │      │                                          ║
║            │  ════╪════  │ ←── Atar con cuerda/hilo               ║
║            │      │      │     FUERTE                               ║
║            │      │      │                                          ║
║            │      ▼      │                                          ║
║            │   (hacia    │                                          ║
║            │ intestinos) │                                          ║
║            └─────────────┘                                          ║
║                                                                      ║
║   PROPÓSITO: Evitar que las heces salgan durante el eviscerado     ║
║                                                                      ║
║   ALTERNATIVA: Si no tienes cuerda, hacer un nudo con el           ║
║                mismo recto (doblar y atar sobre sí mismo)           ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 11.5 Paso 2: Apertura de la Cavidad

> [!warning] **🔪 TÉCNICA DEL CORTE PROTEGIDO**
> 
> Esta es la técnica más importante para evitar perforar las vísceras.

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              APERTURA DE LA CAVIDAD ABDOMINAL                       ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   TÉCNICA DE LOS "DOS DEDOS":                                       ║
║   ─────────────────────────────                                      ║
║                                                                      ║
║   Tus dedos índice y medio actúan como ESCUDO entre el             ║
║   cuchillo y las vísceras.                                          ║
║                                                                      ║
║   POSICIÓN DE LA MANO:                                              ║
║                                                                      ║
║            ┌─────────────────────────────────────┐                  ║
║            │         PARED ABDOMINAL             │                  ║
║            │     (músculo + piel interna)        │                  ║
║            │─────────────────────────────────────│                  ║
║            │                                     │                  ║
║            │     👆👆  ←── DOS DEDOS debajo      │                  ║
║            │      ││      de la pared            │                  ║
║            │      ││      abdominal              │                  ║
║            │      ││                             │                  ║
║            │──────┼┼─────────────────────────────│                  ║
║            │      ││                             │                  ║
║            │      ▼▼  ←── Los dedos SEPARAN     │                  ║
║            │  ~~~~~~~~~~   las vísceras de       │                  ║
║            │  ~ VÍSCERAS   la pared              │                  ║
║            │  ~~~~~~~~~~                         │                  ║
║            │                                     │                  ║
║            └─────────────────────────────────────┘                  ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   POSICIÓN DEL CUCHILLO:                                            ║
║                                                                      ║
║            ┌─────────────────────────────────────┐                  ║
║            │         PARED ABDOMINAL             │                  ║
║            │─────────────────────────────────────│                  ║
║            │        ▲                            │                  ║
║            │        │ ←── Filo hacia ARRIBA     │                  ║
║            │    ════╪════   (hacia afuera,       │                  ║
║            │        │       alejándose de        │                  ║
║            │     🔪 │       las vísceras)        │                  ║
║            │        │                            │                  ║
║            │     👆👆  ←── Dedos protegen       │                  ║
║            │      ││                             │                  ║
║            │──────┼┼─────────────────────────────│                  ║
║            │      ▼▼                             │                  ║
║            │  ~~~~~~~~~~                         │                  ║
║            │  ~ VÍSCERAS (protegidas)            │                  ║
║            │  ~~~~~~~~~~                         │                  ║
║            │                                     │                  ║
║            └─────────────────────────────────────┘                  ║
║                                                                      ║
║   MOVIMIENTO:                                                       ║
║   ───────────                                                        ║
║   • Insertar dedos en pequeña incisión inicial                     ║
║   • Deslizar dedos hacia abajo (hacia el pecho)                    ║
║   • El cuchillo corta ENCIMA de los dedos                          ║
║   • Los dedos van separando las vísceras de la pared               ║
║   • Avanzar lentamente, 5-10 cm a la vez                           ║
║                                                                      ║
║   DIRECCIÓN DEL CORTE:                                              ║
║                                                                      ║
║              PELVIS (arriba, cerca del gambrel)                     ║
║                  │                                                   ║
║                  │  INICIO del corte                                ║
║                  ▼                                                   ║
║              ════╪════                                               ║
║                  │                                                   ║
║                  │  Avanzar hacia abajo                             ║
║                  ▼                                                   ║
║              ════╪════                                               ║
║                  │                                                   ║
║                  ▼                                                   ║
║              ════╪════                                               ║
║                  │                                                   ║
║                  ▼  FIN del corte                                   ║
║                                                                      ║
║              ESTERNÓN (abajo, hacia la cabeza)                      ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 11.6 Paso 3: Extracción de Vísceras

> [!info] **📤 LAS VÍSCERAS CAEN POR GRAVEDAD**
> 
> Con el animal colgado y la cavidad abierta, las vísceras tienden a caer naturalmente.

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              EXTRACCIÓN DE VÍSCERAS                                 ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   PREPARACIÓN:                                                      ║
║   ────────────                                                       ║
║   • Tener recipiente grande debajo del animal                       ║
║   • O lona/plástico limpio en el suelo                              ║
║   • Tener recipiente separado para vísceras comestibles             ║
║                                                                      ║
║              ┌───────────┐                                          ║
║              │  GAMBREL  │                                          ║
║              └─────┬─────┘                                          ║
║                    │                                                 ║
║              ┌─────┴─────┐                                          ║
║              │   PATAS   │                                          ║
║              └─────┬─────┘                                          ║
║                    │                                                 ║
║              ┌─────┴─────┐                                          ║
║              │  PELVIS   │                                          ║
║              ├───────────┤                                          ║
║              │           │                                          ║
║              │  CAVIDAD  │                                          ║
║              │  ABIERTA  │                                          ║
║              │     │     │ ←── Vísceras empiezan                   ║
║              │     │     │     a salir                              ║
║              │     ▼     │                                          ║
║              │  ~~~~~~   │                                          ║
║              │ ~VÍSCERAS~│                                          ║
║              │  ~~~~~~~  │                                          ║
║              ├───────────┤                                          ║
║              │   PECHO   │                                          ║
║              └─────┬─────┘                                          ║
║                    │                                                 ║
║                    ▼                                                 ║
║              ┌───────────┐                                          ║
║              │ RECIPIENTE│ ←── Las vísceras caen aquí              ║
║              │    PARA   │                                          ║
║              │  VÍSCERAS │                                          ║
║              └───────────┘                                          ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   PROCESO:                                                          ║
║   ─────────                                                          ║
║                                                                      ║
║   1. Con la cavidad abierta, las vísceras empiezan a                ║
║      deslizarse hacia afuera                                        ║
║                                                                      ║
║   2. AYUDAR con las manos, tirando SUAVEMENTE                       ║
║                                                                      ║
║   3. Cortar los puntos de adhesión:                                 ║
║      • Mesenterio (membrana que sostiene intestinos)                ║
║      • Ligamentos del hígado                                        ║
║      • Conexión del esófago                                         ║
║                                                                      ║
║   4. El recto (que ataste antes) debe salir CON los intestinos     ║
║                                                                      ║
║   5. TODO el paquete digestivo sale junto:                          ║
║      • Rumen/estómago                                               ║
║      • Intestinos                                                   ║
║      • Hígado + vesícula                                            ║
║      • Bazo                                                         ║
║                                                                      ║
║   ⚠️ CUIDADO ESPECIAL CON RUMIANTES (cabra/oveja):                 ║
║   El rumen es ENORME y PESADO. Pesa 5-15 kg.                        ║
║   Si se rompe, contamina todo con material vegetal fermentado.     ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 11.7 Separación de Vísceras Comestibles

> [!tip] **🍖 VÍSCERAS QUE DEBES GUARDAR**

|Órgano|Ubicación|Tamaño Aproximado|Preparación Necesaria|
|---|---|---|---|
|**HÍGADO**|Adherido al estómago|0.5-1.5 kg|Separar vesícula biliar SIN romperla|
|**CORAZÓN**|Cavidad torácica|200-400 g|Abrir, lavar coágulos|
|**RIÑONES**|Adheridos a espalda (dentro de grasa)|100-200 g c/u|Quitar grasa exterior|
|**PULMONES**|Cavidad torácica|0.5-1 kg|Comestibles en algunos países|
|**LENGUA**|En la cabeza|200-500 g|Hervir, pelar|
|**INTESTINOS**|Paquete digestivo|Variable|Limpiar para embutidos|
|**RUMEN (cabra/oveja)**|Mayor órgano digestivo|2-5 kg|Limpiar exhaustivamente (mondongo/callos)|
|**ESTÓMAGO (cerdo)**|Cavidad abdominal|0.5-1 kg|Limpiar (para embutidos)|

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              SEPARACIÓN DEL HÍGADO Y VESÍCULA                       ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   ⚠️ LA VESÍCULA BILIAR ES EL MAYOR RIESGO                         ║
║                                                                      ║
║   El hígado tiene adherida la vesícula biliar (bolsa verde          ║
║   oscuro llena de bilis). Si se rompe, arruina el hígado           ║
║   y todo lo que toque.                                              ║
║                                                                      ║
║   ANATOMÍA:                                                         ║
║                                                                      ║
║        ┌───────────────────────────────────────┐                    ║
║       ╱▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓╲                   ║
║      │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│ ←── HÍGADO      ║
║      │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│     (grande,    ║
║      │▓▓▓▓▓▓▓▓▓▓▓▓▓┌────────┐▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│     rojo oscuro)║
║      │▓▓▓▓▓▓▓▓▓▓▓▓▓│████████│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│                  ║
║       ╲▓▓▓▓▓▓▓▓▓▓▓▓│████████│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓╱                   ║
║        └───────────┴────┬───┴──────────────────┘                    ║
║                         │                                            ║
║                    ┌────┴────┐                                      ║
║                    │█████████│ ←── VESÍCULA BILIAR                 ║
║                    │█████████│     Verde oscuro                     ║
║                    │█████████│     50-150 ml de bilis               ║
║                    └─────────┘                                      ║
║                                                                      ║
║   TÉCNICA DE SEPARACIÓN:                                            ║
║   ──────────────────────                                             ║
║                                                                      ║
║   1. Identificar la vesícula (verde oscuro)                         ║
║   2. Sujetar el hígado firmemente                                   ║
║   3. Con cuchillo MUY afilado, cortar el hígado                    ║
║      ALREDEDOR de la vesícula, dejando MARGEN de seguridad         ║
║                                                                      ║
║        ┌───────────────────────────────────────┐                    ║
║       ╱▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓╲                   ║
║      │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│                  ║
║      │▓▓▓▓▓▓▓▓▓▓╔════════════════╗▓▓▓▓▓▓▓▓▓▓▓▓▓▓│                  ║
║      │▓▓▓▓▓▓▓▓▓▓║ CORTAR AQUÍ    ║▓▓▓▓▓▓▓▓▓▓▓▓▓▓│                  ║
║      │▓▓▓▓▓▓▓▓▓▓║ (con margen)   ║▓▓▓▓▓▓▓▓▓▓▓▓▓▓│                  ║
║      │▓▓▓▓▓▓▓▓▓▓║  ┌────────┐    ║▓▓▓▓▓▓▓▓▓▓▓▓▓▓│                  ║
║      │▓▓▓▓▓▓▓▓▓▓║  │████████│    ║▓▓▓▓▓▓▓▓▓▓▓▓▓▓│                  ║
║       ╲▓▓▓▓▓▓▓▓▓╚══│████████│════╝▓▓▓▓▓▓▓▓▓▓▓▓▓╱                   ║
║        └───────────┴────┬───┴──────────────────┘                    ║
║                         │                                            ║
║                    ┌────┴────┐                                      ║
║                    │█████████│ ←── DESCARTAR                       ║
║                    │█████████│     esta porción                     ║
║                    └─────────┘                                      ║
║                                                                      ║
║   4. Descartar la vesícula CON un poco de hígado adherido          ║
║   5. El resto del hígado está listo para consumo                    ║
║                                                                      ║
║   ⚠️ SI LA VESÍCULA SE ROMPE:                                       ║
║   • Lavar INMEDIATAMENTE con mucha agua                             ║
║   • La parte del hígado manchada de verde: DESCARTAR                ║
║   • El resto puede salvarse si se lava bien                         ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 11.8 Extracción de Órganos Torácicos (Continuación)

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              ÓRGANOS TORÁCICOS (Continuación)                       ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   OPCIÓN B: Abrir el esternón con sierra                            ║
║   ─────────────────────────────────────                              ║
║                                                                      ║
║   Vista frontal del pecho:                                          ║
║                                                                      ║
║              ┌───────────────────────────┐                          ║
║              │      ╱ COSTILLAS ╲        │                          ║
║              │     ╱             ╲       │                          ║
║              │    ╱               ╲      │                          ║
║              │   │    ┌───────┐    │     │                          ║
║              │   │    │ESTERNÓN│   │     │ ←── Hueso central       ║
║              │   │    │   │   │    │     │     del pecho           ║
║              │   │    │   │   │    │     │                          ║
║              │   │    │ ══╪══ │    │     │ ←── CORTAR AQUÍ         ║
║              │   │    │   │   │    │     │     con sierra           ║
║              │   │    │   │   │    │     │                          ║
║              │   │    │   ▼   │    │     │                          ║
║              │   │    └───────┘    │     │                          ║
║              │    ╲               ╱      │                          ║
║              │     ╲             ╱       │                          ║
║              │      ╲           ╱        │                          ║
║              └───────────────────────────┘                          ║
║                                                                      ║
║   TÉCNICA:                                                          ║
║   • Usar sierra de huesos (manual o eléctrica)                      ║
║   • Cortar el esternón en línea recta desde abajo hacia arriba     ║
║   • Separar las dos mitades del pecho                               ║
║   • Los órganos torácicos quedan expuestos                          ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   EXTRACCIÓN DE CORAZÓN Y PULMONES:                                 ║
║   ────────────────────────────────                                   ║
║                                                                      ║
║   1. Localizar el corazón (centro, entre los pulmones)              ║
║   2. Cortar los vasos sanguíneos principales:                       ║
║      • Aorta (grande, arriba)                                       ║
║      • Vena cava (grande, lateral)                                  ║
║   3. Tirar del corazón hacia afuera                                 ║
║   4. Los pulmones están adheridos a la caja torácica               ║
║   5. Despegar los pulmones de las costillas                        ║
║   6. Cortar la tráquea para liberar todo                            ║
║                                                                      ║
║   RESULTADO:                                                        ║
║   • Corazón: Lavar, abrir, limpiar coágulos → COMESTIBLE           ║
║   • Pulmones: Comestibles en algunas culturas, o descartar         ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 11.9 Riñones y Grasa Perirrenal

> [!tip] **🫘 LOS RIÑONES ESTÁN "ESCONDIDOS"**
> 
> Los riñones NO salen con las vísceras abdominales. Están adheridos a la parte dorsal (espalda) de la cavidad, envueltos en grasa.

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              EXTRACCIÓN DE RIÑONES                                  ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   UBICACIÓN (vista interior de la cavidad vacía):                   ║
║                                                                      ║
║   El animal está colgado, miramos dentro de la cavidad.             ║
║                                                                      ║
║              ┌───────────────────────────────────┐                  ║
║              │          COLUMNA VERTEBRAL        │                  ║
║              │               (dorso)              │                  ║
║              │                                   │                  ║
║              │    ┌─────────┐     ┌─────────┐   │                  ║
║              │   ╱▒▒▒▒▒▒▒▒▒╲   ╱▒▒▒▒▒▒▒▒▒╲  │                  ║
║              │  │▒▒▒▒▒▒▒▒▒▒▒│ │▒▒▒▒▒▒▒▒▒▒▒│ │ ←── GRASA         ║
║              │  │▒▒┌─────┐▒▒│ │▒▒┌─────┐▒▒│ │     PERIRRENAL    ║
║              │  │▒▒│RIÑÓN│▒▒│ │▒▒│RIÑÓN│▒▒│ │                  ║
║              │  │▒▒│ IZQ │▒▒│ │▒▒│ DER │▒▒│ │ ←── RIÑONES       ║
║              │  │▒▒└─────┘▒▒│ │▒▒└─────┘▒▒│ │     dentro de     ║
║              │  │▒▒▒▒▒▒▒▒▒▒▒│ │▒▒▒▒▒▒▒▒▒▒▒│ │     la grasa      ║
║              │   ╲▒▒▒▒▒▒▒▒▒╱   ╲▒▒▒▒▒▒▒▒▒╱  │                  ║
║              │    └─────────┘     └─────────┘   │                  ║
║              │                                   │                  ║
║              │          CAVIDAD VACÍA            │                  ║
║              │                                   │                  ║
║              └───────────────────────────────────┘                  ║
║                                                                      ║
║   TÉCNICA:                                                          ║
║   ─────────                                                          ║
║   1. Localizar las masas de grasa a cada lado de la columna        ║
║   2. Con la mano, separar la grasa de la pared dorsal              ║
║   3. Los riñones están dentro de la grasa                           ║
║   4. Tirar suavemente para desprenderlos                            ║
║   5. Cortar los uréteres (tubitos que van a la vejiga)             ║
║                                                                      ║
║   LA GRASA PERIRRENAL:                                              ║
║   • En ovejas: Abundante, blanca, dura → SEBO para velas/jabón    ║
║   • En cabras: Escasa                                               ║
║   • En cerdos: Abundante → MANTECA de alta calidad                 ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 11.10 Limpieza Final de la Cavidad

> [!success] **🧹 LIMPIEZA POST-EVISCERADO**

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              LIMPIEZA DE LA CANAL                                   ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   VERIFICACIÓN INTERIOR:                                            ║
║   ──────────────────────                                             ║
║                                                                      ║
║   Revisar que NO quede:                                             ║
║   □ Restos de pulmón adheridos a costillas                          ║
║   □ Coágulos de sangre                                              ║
║   □ Fragmentos de hígado o bazo                                     ║
║   □ Grasa excesiva (dejar algo es normal)                           ║
║   □ Membranas sueltas                                               ║
║   □ Manchas de bilis (verdes)                                       ║
║   □ Manchas de contenido intestinal (marrones)                      ║
║                                                                      ║
║   LAVADO:                                                           ║
║   ────────                                                           ║
║                                                                      ║
║   1. ENJUAGUE CON AGUA FRÍA                                         ║
║      • Abundante agua limpia                                        ║
║      • Lavar interior y exterior                                    ║
║      • Remover cualquier residuo visible                            ║
║                                                                      ║
║   2. ENJUAGUE CON VINAGRE (opcional pero recomendado)               ║
║      • 1 taza de vinagre en 10 litros de agua                       ║
║      • Ayuda a reducir bacterias                                    ║
║      • Elimina olores residuales                                    ║
║                                                                      ║
║   3. ENJUAGUE FINAL                                                 ║
║      • Agua limpia                                                  ║
║      • Asegurar que no quede vinagre concentrado                    ║
║                                                                      ║
║   4. ESCURRIDO                                                      ║
║      • Dejar colgada 15-30 minutos                                  ║
║      • Que escurra toda el agua                                     ║
║      • Permite inspección final                                     ║
║                                                                      ║
║   ⚠️ SI HAY CONTAMINACIÓN VISIBLE:                                  ║
║   ────────────────────────────                                       ║
║   • Manchas verdes (bilis): Cortar esa sección de carne            ║
║   • Manchas marrones (heces): Lavar MUCHO, considerar descartar    ║
║   • Olor anormal: Investigar origen, posible enfermedad            ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 11.11 Resultado del Eviscerado Completo

> [!success] **✅ VERIFICACIÓN DE EVISCERADO CORRECTO**
> 
> |Aspecto|✅ Correcto|❌ Incorrecto|
> |---|---|---|
> |**Cavidad**|Limpia, sin órganos|Restos de órganos visibles|
> |**Olor**|Carne fresca, metálico leve|Fecal, putrefacto, amoniacal|
> |**Color interior**|Rosado/rojo brillante|Verdoso, marrón, manchado|
> |**Sangre**|Mínima, coágulos removidos|Coágulos grandes, sangre acumulada|
> |**Grasa**|Blanca/crema (normal)|Amarillenta (edad), verdosa (bilis)|
> |**Tiempo total eviscerado**|20-40 minutos|>60 minutos|

---

## 12. Fase 6: División de la Canal

> [!info] **🎯 OBJETIVO**
> 
> Dividir la canal (cuerpo eviscerado) en mitades o piezas manejables para:
> 
> - Facilitar el enfriado
> - Permitir el transporte
> - Preparar para el despiece detallado

### 12.1 División en Medias Canales

> [!tip] **✂️ CORTE LONGITUDINAL**
> 
> La división más básica es partir la canal por la mitad, siguiendo la columna vertebral.

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              DIVISIÓN EN MEDIAS CANALES                             ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   HERRAMIENTA NECESARIA:                                            ║
║   • Sierra de huesos (manual o eléctrica)                           ║
║   • O hacha de carnicero (más difícil pero funciona)                ║
║                                                                      ║
║   POSICIÓN:                                                         ║
║   Animal colgado, cavidad abierta hacia ti                          ║
║                                                                      ║
║              ┌───────────┐                                          ║
║              │  GAMBREL  │                                          ║
║              └─────┬─────┘                                          ║
║                  ╱   ╲                                               ║
║             ┌───┴─┐ ┌─┴───┐                                        ║
║             │PATA │ │ PATA│                                        ║
║             │TRAS.│ │TRAS.│                                        ║
║             └──┬──┘ └──┬──┘                                        ║
║                │       │                                            ║
║         ┌──────┴───────┴──────┐                                    ║
║         │      PELVIS         │                                    ║
║         │    ═══════════      │ ←── INICIO: Cortar pelvis         ║
║         │         │           │     por el centro                  ║
║         │         │           │                                    ║
║         ├─────────┼───────────┤                                    ║
║         │         │           │                                    ║
║         │    COLUMNA          │                                    ║
║         │   VERTEBRAL         │ ←── CONTINUAR: Siguiendo          ║
║         │         │           │     la columna                     ║
║         │         │           │                                    ║
║         ├─────────┼───────────┤                                    ║
║         │         │           │                                    ║
║         │   COSTILLAS         │                                    ║
║         │    (separar         │                                    ║
║         │    por centro)      │                                    ║
║         │         │           │                                    ║
║         ├─────────┼───────────┤                                    ║
║         │         │           │                                    ║
║         │   CUELLO            │ ←── FIN: Hasta donde              ║
║         │         │           │     llegue el cuello               ║
║         └─────────┼───────────┘                                    ║
║                   │                                                 ║
║                   ▼                                                 ║
║         Línea de corte (sierra)                                     ║
║                                                                      ║
║   ═══════════════════════════════════════════════════════           ║
║                                                                      ║
║   TÉCNICA:                                                          ║
║   ─────────                                                          ║
║                                                                      ║
║   1. EMPEZAR POR LA PELVIS (sínfisis púbica)                       ║
║      • Es cartílago, corta más fácil                               ║
║      • Permite "abrir" la canal como un libro                      ║
║                                                                      ║
║   2. CONTINUAR POR LA COLUMNA                                       ║
║      • Sierra en línea recta                                        ║
║      • Cuidado de no desviarse hacia los lados                     ║
║      • En rumiantes: la columna es más fácil de cortar             ║
║      • En cerdos: la columna es más gruesa/dura                    ║
║                                                                      ║
║   3. SEPARAR LAS COSTILLAS                                          ║
║      • Cortar el esternón si no se hizo antes                      ║
║      • Las costillas se separan siguiendo la línea media           ║
║                                                                      ║
║   RESULTADO:                                                        ║
║   ──────────                                                         ║
║                                                                      ║
║        MEDIA CANAL          MEDIA CANAL                             ║
║         IZQUIERDA            DERECHA                                ║
║                                                                      ║
║         ┌───────┐           ┌───────┐                              ║
║        ╱│       │╲         ╱│       │╲                             ║
║       │ │ PIERNA│ │       │ │ PIERNA│ │                            ║
║       │ ├───────┤ │       │ ├───────┤ │                            ║
║       │ │ LOMO  │ │       │ │ LOMO  │ │                            ║
║       │ ├───────┤ │       │ ├───────┤ │                            ║
║       │ │COSTILLA│ │       │ │COSTILLA│ │                            ║
║       │ ├───────┤ │       │ ├───────┤ │                            ║
║       │ │PALETA │ │       │ │PALETA │ │                            ║
║        ╲│       │╱         ╲│       │╱                             ║
║         └───────┘           └───────┘                              ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 12.2 Decisión: ¿Dividir o No?

> [!note] **🤔 ¿CUÁNDO DIVIDIR?**

|Situación|Recomendación|Razón|
|---|---|---|
|Animal pequeño (<30 kg canal)|Opcional|Manejable entero|
|Animal mediano (30-50 kg canal)|Recomendado dividir|Facilita enfriado y manejo|
|Animal grande (>50 kg canal)|Obligatorio dividir|Imposible manejar entero|
|Conservación por frío|Dividir|Enfría más rápido|
|Consumo inmediato (mismo día)|Puede no dividir|Si se va a trozar de inmediato|
|Transporte|Dividir|Más fácil de cargar|
|Sin ayuda|Dividir|Una persona no mueve 50+ kg|

---

## 13. Fase 7: Despiece Básico

> [!info] **🎯 OBJETIVO DEL DESPIECE**
> 
> Convertir las medias canales en cortes manejables y utilizables:
> 
> - Piezas para consumo inmediato
> - Piezas para conservación (salado, ahumado)
> - Huesos para caldo
> - Grasa para manteca

### 13.1 Cortes Primarios (Igual para las 3 Especies)

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              CORTES PRIMARIOS                                       ║
║            (Media Canal - Vista Lateral)                            ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   Estas son las divisiones BÁSICAS. Cada corte primario             ║
║   puede subdividirse en cortes más pequeños.                        ║
║                                                                      ║
║                                                                      ║
║         ┌───────────────────────────────────────────────┐           ║
║        ╱│                                               │╲          ║
║       │ │    5. PIERNA / JAMÓN / PERNIL                │ │          ║
║       │ │         (30-35% del peso)                    │ │          ║
║       │ │                                              │ │          ║
║       │ ├──────────────────────────────────────────────┤ │          ║
║       │ │                                              │ │          ║
║       │ │    4. LOMO / SOLOMILLO                       │ │          ║
║       │ │         (8-12% del peso)                     │ │          ║
║       │ │                                              │ │          ║
║       │ ├──────────────────────────────────────────────┤ │          ║
║       │ │                                              │ │          ║
║       │ │    3. COSTILLAR / COSTILLAS                  │ │          ║
║       │ │         (15-20% del peso)                    │ │          ║
║       │ │                                              │ │          ║
║       │ ├──────────────────────────────────────────────┤ │          ║
║       │ │                                              │ │          ║
║       │ │    2. PALETA / PALETILLA                     │ │          ║
║       │ │         (20-25% del peso)                    │ │          ║
║       │ │                                              │ │          ║
║       │ ├──────────────────────────────────────────────┤ │          ║
║       │ │                                              │ │          ║
║       │ │    1. CUELLO / PESCUEZO                      │ │          ║
║       │ │         (5-8% del peso)                      │ │          ║
║        ╲│                                               │╱          ║
║         └───────────────────────────────────────────────┘           ║
║                                                                      ║
║         + FALDA / PANZA (parte ventral, variable)                   ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 13.2 Mapa de Cortes por Especie

> [!note]- **🐐 CORTES DE CABRA** _(Click para expandir)_
> 
>  
> 
> ```
> ╔════════════════════════════════════════════════════════════════╗
> ║                    MAPA DE CORTES - CABRA                     ║
> ╠════════════════════════════════════════════════════════════════╣
> ║                                                                ║
> ║                         ┌─────┐                                ║
> ║                         │CABEZA│ → Cabeza (guisos)            ║
> ║                         └──┬──┘                                ║
> ║                            │                                   ║
> ║                      ┌─────┴─────┐                            ║
> ║                      │  PESCUEZO │ → Guisos, caldos           ║
> ║                      └─────┬─────┘                            ║
> ║              ┌─────────────┴─────────────┐                    ║
> ║             ╱                             ╲                    ║
> ║      ┌─────┴─────┐                 ┌──────┴─────┐             ║
> ║      │  PALETA   │                 │   LOMO     │             ║
> ║      │ (asados,  │                 │ (premium,  │             ║
> ║      │  guisos)  │                 │  asado)    │             ║
> ║      └───────────┘                 └────────────┘             ║
> ║              │                           │                     ║
> ║      ┌───────┴───────┐           ┌──────┴──────┐             ║
> ║      │  COSTILLAR    │           │   PIERNA    │             ║
> ║      │ (parrilla,    │           │  (asado,    │             ║
> ║      │  guisos)      │           │  seco)      │             ║
> ║      └───────────────┘           └─────────────┘             ║
> ║              │                                                 ║
> ║      ┌───────┴───────┐                                        ║
> ║      │    FALDA      │ → Guisos, rellenos                    ║
> ║      └───────────────┘                                        ║
> ║                                                                ║
> ║   RENDIMIENTO TÍPICO (cabra 30 kg vivo):                      ║
> ║   • Canal: 14-16 kg (47-53%)                                  ║
> ║   • Piernas: 4-5 kg                                           ║
> ║   • Paletas: 3-4 kg                                           ║
> ║   • Costillar: 2-3 kg                                         ║
> ║   • Lomo: 1-1.5 kg                                            ║
> ║   • Otros: 2-3 kg                                             ║
> ║                                                                ║
> ╚════════════════════════════════════════════════════════════════╝
> ```

> [!note]- **🐑 CORTES DE OVEJA** _(Click para expandir)_
> 
>  
> 
> ```
> ╔════════════════════════════════════════════════════════════════╗
> ║                    MAPA DE CORTES - OVEJA                     ║
> ╠════════════════════════════════════════════════════════════════╣
> ║                                                                ║
> ║                         ┌─────┐                                ║
> ║                         │CABEZA│ → Menos común, caldos        ║
> ║                         └──┬──┘                                ║
> ║                            │                                   ║
> ║                      ┌─────┴─────┐                            ║
> ║                      │  CUELLO   │ → Guisos, estofados        ║
> ║                      └─────┬─────┘                            ║
> ║              ┌─────────────┴─────────────┐                    ║
> ║             ╱                             ╲                    ║
> ║      ┌─────┴─────┐                 ┌──────┴─────┐             ║
> ║      │  PALETA   │                 │   RACK     │             ║
> ║      │ (asado    │                 │  (costillas│             ║
> ║      │  entero)  │                 │  premium)  │             ║
> ║      └───────────┘                 └────────────┘             ║
> ║              │                           │                     ║
> ║      ┌───────┴───────┐           ┌──────┴──────┐             ║
> ║      │   PECHO       │           │   LOMO      │             ║
> ║      │ (guisos)      │           │  SILLA      │             ║
> ║      │               │           │ (premium)   │             ║
> ║      └───────────────┘           └─────────────┘             ║
> ║              │                           │                     ║
> ║      ┌───────┴───────┐           ┌──────┴──────┐             ║
> ║      │    FALDA      │           │   PIERNA    │             ║
> ║      │ (menos valor) │           │  (gigot,    │             ║
> ║      │               │           │  premium)   │             ║
> ║      └───────────────┘           └─────────────┘             ║
> ║                                                                ║
> ║   RENDIMIENTO TÍPICO (oveja 40 kg vivo):                      ║
> ║   • Canal: 18-20 kg (45-50%)                                  ║
> ║   • Piernas: 5-6 kg                                           ║
> ║   • Paletas: 4-5 kg                                           ║
> ║   • Costillar/Rack: 3-4 kg                                    ║
> ║   • Lomo: 1.5-2 kg                                            ║
> ║   • Otros: 3-4 kg                                             ║
> ║                                                                ║
> ╚════════════════════════════════════════════════════════════════╝
> ```

> [!note]- **🐷 CORTES DE CERDO** _(Click para expandir)_
> 
>  
> 
> ```
> ╔════════════════════════════════════════════════════════════════╗
> ║                    MAPA DE CORTES - CERDO                     ║
> ╠════════════════════════════════════════════════════════════════╣
> ║                                                                ║
> ║   El cerdo tiene MAYOR rendimiento y más variedad de cortes   ║
> ║                                                                ║
> ║           ┌─────────┐                                         ║
> ║           │ CABEZA  │ → Queso de cabeza, carnitas            ║
> ║           └────┬────┘                                         ║
> ║                │                                               ║
> ║        ┌───────┴───────┐                                      ║
> ║        │   PAPADA/     │ → Guanciale, tocino                 ║
> ║        │   CACHETE     │                                      ║
> ║        └───────┬───────┘                                      ║
> ║                │                                               ║
> ║ ┌──────────────┴──────────────┐                               ║
> ║ │         PALETA              │ → Boston butt, picnic         ║
> ║ │    (hombro completo)        │   Pulled pork, asados        ║
> ║ └──────────────┬──────────────┘                               ║
> ║                │                                               ║
> ║ ┌──────────────┴──────────────┐                               ║
> ║ │         LOMO                │ → Chuletas, lomo entero      ║
> ║ │  ┌─────────────────────┐    │   Solomillo (el más tierno)  ║
> ║ │  │     TOCINO/BACON    │    │ → Curado, ahumado            ║
> ║ │  │    (grasa dorsal)   │    │                              ║
> ║ │  └─────────────────────┘    │                               ║
> ║ └──────────────┬──────────────┘                               ║
> ║                │                                               ║
> ║ ┌──────────────┴──────────────┐                               ║
> ║ │      COSTILLAR              │ → Baby back ribs              ║
> ║ │  ┌─────────────────────┐    │   Spare ribs                 ║
> ║ │  │      PANCETA        │    │ → Bacon de panceta           ║
> ║ │  │   (panza con grasa) │    │   Chicharrón                 ║
> ║ │  └─────────────────────┘    │                               ║
> ║ └──────────────┬──────────────┘                               ║
> ║                │                                               ║
> ║ ┌──────────────┴──────────────┐                               ║
> ║ │         JAMÓN               │ → Jamón curado (pieza entera)║
> ║ │    (pierna trasera)         │   Pernil fresco              ║
> ║ │                             │   Jamón ahumado              ║
> ║ └─────────────────────────────┘                               ║
> ║                                                                ║
> ║   RENDIMIENTO TÍPICO (cerdo 80 kg vivo):                      ║
> ║   • Canal: 60-64 kg (75-80%)                                  ║
> ║   • Jamones: 14-18 kg                                         ║
> ║   • Paletas: 10-12 kg                                         ║
> ║   • Lomo + tocino: 12-15 kg                                   ║
> ║   • Costillar + panceta: 10-12 kg                             ║
> ║   • Cabeza + otros: 8-10 kg                                   ║
> ║   • Manteca (grasa): 8-15 kg                                  ║
> ║                                                                ║
> ╚════════════════════════════════════════════════════════════════╝
> ```

### 13.3 Técnica de Separación de Cortes

> [!tip] **🔪 PRINCIPIOS DE CORTE**
> 
> 1. **Identificar las articulaciones** — Los cortes se hacen principalmente en articulaciones
> 2. **Seguir la anatomía natural** — Los músculos se separan por sus membranas
> 3. **Cortar perpendicular a la fibra** — Para cortes de cocción rápida
> 4. **Cortar paralelo a la fibra** — Para piezas grandes de cocción lenta

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              SEPARACIÓN DE PIERNA TRASERA                           ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   PASO 1: Localizar la articulación de la cadera                    ║
║                                                                      ║
║         ┌──────────────────────────────┐                            ║
║         │         PELVIS               │                            ║
║         │                              │                            ║
║         │    ●══════════════           │ ←── Articulación          ║
║         │    │                         │     (hueso esférico       ║
║         │    │                         │      en cavidad)          ║
║         │    │                         │                            ║
║         └────┼─────────────────────────┘                            ║
║              │                                                       ║
║         ┌────┴────┐                                                 ║
║         │         │                                                 ║
║         │  PIERNA │                                                 ║
║         │ (JAMÓN) │                                                 ║
║         │         │                                                 ║
║         └─────────┘                                                 ║
║                                                                      ║
║   PASO 2: Cortar alrededor de la articulación                       ║
║                                                                      ║
║   • Cortar los músculos que rodean la articulación                 ║
║   • Llegar hasta el hueso                                           ║
║   • Identificar el "socket" (cavidad) y la "bola" (cabeza femoral) ║
║   • Girar/torcer la pierna para exponer la articulación            ║
║   • Cortar los ligamentos que unen la articulación                 ║
║                                                                      ║
║   PASO 3: Separar                                                   ║
║                                                                      ║
║   • La pierna debe separarse limpiamente                            ║
║   • Si no separa, buscar ligamentos adicionales                     ║
║   • NO usar sierra en la articulación (queda hueso astillado)      ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 13.4 Separación de Paleta/Paletilla

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              SEPARACIÓN DE PALETA                                   ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   La paleta (pata delantera) NO está unida por una articulación     ║
║   ósea al resto del cuerpo. Solo está adherida por músculos.        ║
║                                                                      ║
║   TÉCNICA:                                                          ║
║   ─────────                                                          ║
║                                                                      ║
║         ┌──────────────────────────────────────┐                    ║
║         │                                      │                    ║
║         │         CUERPO/COSTILLAR             │                    ║
║         │                                      │                    ║
║         │  ╔════════════════════════════════╗  │                    ║
║         │  ║        CORTAR AQUÍ             ║  │                    ║
║         │  ║ (entre paleta y costillas)     ║  │                    ║
║         │  ╚════════════════════════════════╝  │                    ║
║         │           │                          │                    ║
║         │    ┌──────┴──────┐                   │                    ║
║         │    │             │                   │                    ║
║         │    │   PALETA    │                   │                    ║
║         │    │             │                   │                    ║
║         │    │             │                   │                    ║
║         │    └─────────────┘                   │                    ║
║         │                                      │                    ║
║         └──────────────────────────────────────┘                    ║
║                                                                      ║
║   PASOS:                                                            ║
║   1. Levantar la paleta para ver el espacio entre ella y costillas ║
║   2. Cortar los músculos que conectan                               ║
║   3. La paleta "cae" separada — NO hay hueso que cortar            ║
║   4. Limpiar los bordes si es necesario                             ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 13.5 Resumen de Despiece Básico


```mermaid
flowchart TD
    A[MEDIA CANAL] --> B[Separar PIERNA<br>por articulación cadera]
    A --> C[Separar PALETA<br>entre músculos]
    A --> D[Lo que queda:<br>COSTILLAR + LOMO + CUELLO]
    
    D --> E[Separar CUELLO<br>cortar entre vértebras]
    D --> F[Separar LOMO<br>a lo largo de columna]
    D --> G[COSTILLAR restante]
    
    G --> H[Separar FALDA<br>parte ventral]
    G --> I[COSTILLAS<br>parte dorsal]
    
    B --> J[🍖 PIERNA<br>30-35% peso]
    C --> K[🍖 PALETA<br>20-25% peso]
    E --> L[🍖 CUELLO<br>5-8% peso]
    F --> M[🍖 LOMO<br>8-12% peso]
    I --> N[🍖 COSTILLAS<br>10-15% peso]
    H --> O[🍖 FALDA<br>5-10% peso]
    
    style A fill:#74c0fc
    style J fill:#51cf66
    style K fill:#51cf66
    style L fill:#51cf66
    style M fill:#51cf66
    style N fill:#51cf66
    style O fill:#51cf66
```

---

## 14. Aprovechamiento de Subproductos

> [!info] **♻️ EN SUPERVIVENCIA, TODO SE APROVECHA**
> 
> Un animal mediano produce mucho más que carne. Cada subproducto tiene valor.

### 14.1 Tabla de Subproductos

|Subproducto|Cantidad Aprox.|Uso Principal|Conservación|
|---|---|---|---|
|**CUERO/PIEL**|3-8 kg|Curtido → ropa, herramientas|Salar y secar|
|**GRASA/MANTECA**|2-15 kg (cerdo)|Cocina, jabón, velas|Derretir y filtrar|
|**SANGRE**|2-5 litros|Morcillas, fertilizante|Usar fresco o coagular|
|**HUESOS**|5-15 kg|Caldo, herramientas, harina|Secar o hervir|
|**VÍSCERAS**|3-8 kg|Alimentación, embutidos|Consumo rápido o procesado|
|**PATAS**|1-3 kg|Gelatina, caldo|Hervir|
|**CABEZA**|2-6 kg|Carne, queso de cabeza|Cocinar fresco|
|**LANA** (oveja)|2-5 kg| iles, aislamiento|Lavar y secar|

### 14.2 Procesamiento de la Grasa

> [!tip]- **🧈 CÓMO HACER MANTECA** _(Click para expandir)_
> 
> **Especialmente importante para CERDO:**
> 
>  
> 
> ```
> ╔════════════════════════════════════════════════════════════════╗
> ║                    OBTENCIÓN DE MANTECA                       ║
> ╠════════════════════════════════════════════════════════════════╣
> ║                                                                ║
> ║   FUENTES DE GRASA EN EL CERDO:                               ║
> ║   • Tocino/lardo (grasa dorsal): Mejor calidad               ║
> ║   • Grasa perirrenal: Segunda mejor                           ║
> ║   • Grasa de la panza: Buena                                  ║
> ║   • Grasa de vísceras: Menor calidad                          ║
> ║                                                                ║
> ║   PROCESO DE RENDERIZADO:                                     ║
> ║   ────────────────────────                                     ║
> ║                                                                ║
> ║   1. Cortar la grasa en cubos pequeños (2-3 cm)              ║
> ║                                                                ║
> ║   2. Colocar en olla grande con un poco de agua               ║
> ║      (el agua evita que se queme al inicio)                   ║
> ║                                                                ║
> ║   3. Calentar a fuego BAJO-MEDIO                              ║
> ║      ⚠️ NUNCA fuego alto — se quema y huele mal              ║
> ║                                                                ║
> ║   4. Revolver ocasionalmente                                  ║
> ║                                                                ║
> ║   5. La grasa se derrite lentamente (1-3 horas)              ║
> ║                                                                ║
> ║   6. Los "chicharrones" flotan y se doran                    ║
> ║                                                                ║
> ║   7. Cuando los chicharrones están dorados:                   ║
> ║      • Retirar del fuego                                      ║
> ║      • Colar a través de tela/manta                          ║
> ║      • Dejar enfriar                                          ║
> ║                                                                ║
> ║   8. La manteca solidifica al enfriar                         ║
> ║      • Color: blanco puro                                     ║
> ║      •  ura: suave, cremosa                                ║
> ║                                                                ║
> ║   CONSERVACIÓN:                                               ║
> ║   • A temperatura ambiente: 1-3 meses                         ║
> ║   • En lugar fresco/oscuro: 6-12 meses                        ║
> ║   • Refrigerada: 1+ año                                       ║
> ║                                                                ║
> ║   RENDIMIENTO:                                                ║
> ║   • 10 kg de grasa cruda → 7-8 kg de manteca                 ║
> ║   • + 1-2 kg de chicharrones                                  ║
> ║                                                                ║
> ╚════════════════════════════════════════════════════════════════╝
> ```

### 14.3 Procesamiento del Cuero

> [!note]- **🥾 CONSERVACIÓN INICIAL DEL CUERO** _(Click para expandir)_
> 
> El curtido completo es un proceso largo. Para conservar el cuero hasta poder curtirlo:
> 
> **MÉTODO DE SALADO:**
> 
> 1. Extender el cuero con el pelo hacia abajo
> 2. Remover toda la carne/grasa adherida (raspar)
> 3. Cubrir completamente con sal gruesa (1-2 kg por cuero)
> 4. Doblar los bordes hacia el centro
> 5. Enrollar con el pelo hacia afuera
> 6. Almacenar en lugar fresco y seco
> 7. Puede conservarse así por meses
> 
> **MÉTODO DE SECADO:**
> 
> 8. Raspar toda la carne/grasa
> 9. Estirar en un marco
> 10. Dejar secar a la sombra (no sol directo)
> 11. El cuero queda rígido
> 12. Se rehidrata antes de curtir
> 
> _El curtido completo se detalla en [[NPE-X.X.X]]_

### 14.4 Uso de Huesos

> [!note]- **🦴 APROVECHAMIENTO DE HUESOS** _(Click para expandir)_
> 
> |Uso|Huesos Preferidos|Proceso|
> |---|---|---|
> |**Caldo nutritivo**|Todos, especialmente articulaciones|Hervir 6-24 horas|
> |**Gelatina**|Patas, cabeza, articulaciones|Hervir hasta extraer colágeno|
> |**Harina de hueso**|Cualquiera|Quemar, moler → fertilizante|
> |**Herramientas**|Huesos largos (fémur, húmero)|Cortar, tallar, pulir|
> |**Agujas/punzones**|Huesos finos|Afilar en punta|
> |**Mangos**|Huesos densos|Perforar, fijar hoja|
> |**Alimento animal**|Huesos molidos|Para gallinas (calcio)|

---

## 🖼️ Prompts de Imagen - Parte 4

> [!abstract]- 🖼️ **PROMPT DE IMAGEN 7: Técnica de Desollado con Puño** _(Click para expandir)_
> 
> **Escena:** Ilustración instructiva mostrando la técnica del puño para separar la piel de la carne. Vista en corte mostrando las capas.
> 
> **Estilo:** Diagrama técnico instructivo, fondo neutro
> 
> **Elementos clave:**
> 
> - Corte transversal mostrando piel, tejido conectivo, carne
> - Mano cerrada en puño separando las capas
> - Flechas indicando dirección del movimiento
> - Resultado: piel separándose limpiamente
> 
> ** o en imagen:** "PIEL", "TEJIDO CONECTIVO", "MÚSCULO", "Dirección de empuje"
> 
> **Proporción:** 16:9

> [!abstract]- 🖼️ **PROMPT DE IMAGEN 8: Técnica de Eviscerado con Dedos** _(Click para expandir)_
> 
> **Escena:** Diagrama mostrando la técnica de los "dos dedos" para abrir la cavidad abdominal sin perforar las vísceras.
> 
> **Estilo:** Ilustración médica/instructiva, corte seccional
> 
> **Elementos clave:**
> 
> - Corte transversal del abdomen
> - Dos dedos debajo de la pared abdominal
> - Cuchillo con filo hacia arriba
> - Vísceras protegidas debajo
> - Línea de corte indicada
> 
> ** o en imagen:** "PARED ABDOMINAL", "DEDOS PROTECTORES", "FILO HACIA ARRIBA", "VÍSCERAS"
> 
> **Proporción:** 4:3

> [!abstract]- 🖼️ **PROMPT DE IMAGEN 9: Mapa de Cortes Primarios** _(Click para expandir)_
> 
> **Escena:** Diagrama de carnicería mostrando los cortes primarios de las tres especies (cabra, oveja, cerdo) lado a lado.
> 
> **Estilo:** Infografía de carnicería, colores diferenciados por corte
> 
> **Elementos clave:**
> 
> - Silueta de cada animal
> - Líneas de corte marcadas
> - Cada pieza con color diferente
> - Nombres de cada corte
> - Porcentajes de peso
> 
> ** o en imagen:** Nombres de cada corte, porcentajes aproximados
> 
> **Proporción:** 16:9
---
## 15. Troubleshooting Completo

> [!danger]- **🔧 PROBLEMAS EN FASE DE ATURDIMIENTO** _(Click para expandir)_
> 
> |Problema|Causa Probable|Solución Inmediata|Prevención|
> |---|---|---|---|
> |Animal no cae con primer golpe|Golpe débil o mal ubicado|SEGUNDO GOLPE INMEDIATO más fuerte|Practicar ubicación, usar mazo adecuado|
> |Animal se mueve antes del golpe|Mala inmovilización|Mejorar sujeción, reintentar|Dos personas: una sujeta, otra golpea|
> |Animal vocaliza después del golpe|Aturdimiento incompleto|Corte de desangrado INMEDIATO|Verificar punto exacto de golpe|
> |Mazo rebota sin efecto|Cráneo muy grueso (cerdo adulto)|Usar mazo más pesado, golpe más fuerte|Conocer requerimientos por especie|
> |Operador no tiene fuerza suficiente|Fatiga o inexperiencia|Otra persona da el golpe|Asignar esta tarea al más fuerte|
> |Animal escapa durante intento|Sujeción inadecuada|Recapturar, calmar, reintentar|Sistema de contención apropiado|

> [!warning]- **🔧 PROBLEMAS EN FASE DE DESANGRADO** _(Click para expandir)_
> 
> |Problema|Causa Probable|Solución Inmediata|Prevención|
> |---|---|---|---|
> |Sangrado mínimo|Corte muy superficial|Profundizar el corte inmediatamente|Corte inicial de 5-8 cm de profundidad|
> |Sangre no brota con fuerza|Carótidas no cortadas|Ampliar corte lateralmente|Corte de lado a lado del cuello|
> |Animal muestra signos de vida|Desangrado incompleto|Esperar más tiempo, verificar|Mínimo 5-7 minutos de desangrado|
> |Coágulo bloquea herida|Sangre coagulando en el corte|Abrir herida con los dedos|Mantener herida abierta|
> |Sangre muy oscura|Animal estresado pre-sacrificio|Normal, continuar proceso|Reducir estrés antes del sacrificio|
> |Demasiada sangre en el suelo|Mal posicionamiento de recipiente|Reposicionar balde|Preparar área antes del sacrificio|

> [!danger]- **🔧 PROBLEMAS EN DESOLLADO (Cabras/Ovejas)** _(Click para expandir)_
> 
> |Problema|Causa Probable|Solución Inmediata|Prevención|
> |---|---|---|---|
> |Piel no se separa fácil|Animal viejo o deshidratado|Usar más cuchillo, menos puño|Seleccionar animales jóvenes|
> |Piel se desgarra|Tirón demasiado brusco|Ir más lento, cambiar técnica|Movimientos graduales|
> |Carne adherida a la piel|Corte muy profundo|Raspar piel después, pérdida menor|Cortar solo piel, no músculo|
> |Grasa excesiva dificulta|Animal muy gordo|Cortar grasa con cuchillo|Normal en animales bien alimentados|
> |Lana dificulta visión (oveja)|Oveja no esquilada|Trabajar por tacto, más lento|Esquilar 1-2 semanas antes|
> |Cuero con agujeros|Cortes accidentales|Cuero aún útil, continuar|Mayor cuidado, cuchillo afilado|
> |Olor fuerte (macho cabrío)|Glándulas odoríferas|Remover glándulas, lavar zona|Castrar machos antes de madurez|

> [!warning]- **🔧 PROBLEMAS EN ESCALDADO (Cerdos)** _(Click para expandir)_
> 
> |Problema|Causa Probable|Solución Inmediata|Prevención|
> |---|---|---|---|
> |Cerdas no sueltan|Agua muy fría (<55°C)|Calentar agua, re-escaldar|Verificar temperatura antes|
> |Piel se cocina/blanquea|Agua muy caliente (>70°C)|Sacar inmediatamente, proceder con cuidado|Termómetro o prueba del codo|
> |Zonas sin escaldar|Cerdo no sumergido completo|Escaldar por partes, verter agua|Contenedor más grande|
> |Agua se enfría rápido|Contenedor pequeño, sin fuego|Mantener fuego bajo constante|150-200 litros, fuego activo|
> |Cerdas vuelven a adherir|Piel se enfrió antes de raspar|Verter agua caliente, raspar rápido|Raspar INMEDIATAMENTE|
> |Raspado deja manchas|Residuos de cerdas quemadas|Raspar más, chamuscar nuevamente|Chamuscado uniforme|
> |Pezuñas no salen|Escaldado insuficiente de patas|Re-escaldar solo las patas|Sumergir patas más tiempo|

> [!danger]- **🔧 PROBLEMAS EN EVISCERADO** _(Click para expandir)_
> 
> |Problema|Causa Probable|Solución Inmediata|Prevención|
> |---|---|---|---|
> |**Intestino perforado**|Corte muy profundo|LAVAR INMEDIATAMENTE con mucha agua|Técnica de dos dedos|
> |**Rumen roto (cabra/oveja)**|Manipulación brusca|Lavar exhaustivamente, evaluar daño|Manejar con extremo cuidado|
> |**Vesícula biliar rota**|Manipulación descuidada|Lavar zona, descartar hígado manchado|Separar con margen de seguridad|
> |**Vejiga rota**|No se vació antes|Lavar zona, olor desaparecerá|Ayuno incluye retiro de agua|
> |Vísceras no salen completas|Adherencias, corte incompleto|Buscar puntos de adhesión, cortar|Conocer anatomía|
> |No encuentro los riñones|Están en la espalda, no salen solos|Buscar en grasa dorsal|Conocer ubicación|
> |Diafragma difícil de cortar|Normal, es músculo grueso|Cortar con cuidado alrededor|Es comestible, no desperdiciar|
> |Olor muy fuerte|Ruptura de víscera o enfermedad|Evaluar origen, lavar o descartar|Inspección pre-sacrificio|

> [!warning]- **🔧 PROBLEMAS EN DESPIECE** _(Click para expandir)_
> 
> |Problema|Causa Probable|Solución Inmediata|Prevención|
> |---|---|---|---|
> |No encuentro la articulación|Falta de conocimiento anatómico|Palpar, buscar movimiento|Estudiar anatomía|
> |Sierra se atasca en hueso|Sierra sin filo o técnica incorrecta|Cambiar ángulo, afilar sierra|Mantener sierra afilada|
> |Cortes irregulares|Cuchillo sin filo|Afilar, continuar|Afilar constantemente|
> |Carne se calienta|Proceso muy lento, clima caliente|Acelerar, mover a sombra|Trabajar en fresco, ser eficiente|
> |Mucho desperdicio de carne|Cortes imprecisos|Raspar huesos, aprovechar recortes|Práctica, mejor técnica|
> |Huesos astillados|Uso de hacha en lugar de sierra|Usar sierra para huesos|Herramientas apropiadas|

---

## 16. Casos Prácticos

> [!example] **📖 CASO 1: Faenado de Cabra en Condiciones Óptimas**
> 
> **Con o:** Comunidad rural de Sierra ecuatoriana (2800 msnm), familia de 6 personas, cabra macho castrado de 32 kg, 10 meses de edad.
> 
> **Equipo disponible:**
> 
> - Sistema de poleas en viga de eucalipto
> - Mazo de 2.5 kg
> - 3 cuchillos de cocina afilados
> - Sierra de carpintero
> - Agua de vertiente abundante
> - Temperatura ambiente: 14°C (ideal)
> 
> **Cronología:**
> 
> |Hora|Fase|Observaciones|
> |---|---|---|
> |Día anterior 16:00|Separación y ayuno iniciado|Corral individual, agua disponible|
> |Día del faenado 06:00|Retiro de agua|4 horas antes|
> |10:00|Preparación de área|Todo listo antes de mover animal|
> |10:15|Transporte al área|Caminando, sin estrés, 50 metros|
> |10:20|Descanso del animal|10 minutos para calmarse|
> |10:30|Inmovilización|Una persona sujeta cuernos|
> |10:31|Aturdimiento|Un golpe certero, colapso inmediato|
> |10:32|Izado rápido|Patas traseras, cabeza abajo|
> |10:33|Corte de desangrado|Sangrado profuso inmediato|
> |10:38|Verificación de muerte|Sin reflejos, continuar|
> |10:40-11:05|Desollado|25 minutos, cuero íntegro|
> |11:05-11:35|Eviscerado|Sin rupturas, vísceras separadas|
> |11:35-11:50|División en medias canales|Sierra funcionó bien|
> |11:50-12:20|Despiece básico|6 piezas principales|
> |12:20-12:40|Lavado y colgado|Enfriando en sombra|
> 
> **Resultados:**
> 
> - **Tiempo total:** 2 horas 10 minutos
> - **Peso canal:** 15.2 kg (47.5% rendimiento)
> - **Vísceras comestibles:** 1.8 kg (hígado, corazón, riñones)
> - **Cuero:** 2.4 kg (salado para curtir después)
> - **Sangre:** 2.1 litros (morcillas)
> - **Personal:** 2 personas + 1 ayudante ocasional
> 
> **Lecciones aprendidas:**
> 
> - El ayuno correcto facilitó enormemente el eviscerado
> - El clima frío permitió trabajar sin prisa
> - Tener todo preparado antes redujo el tiempo total
> - El cuero salió perfecto gracias a la técnica del puño

---

> [!example] **📖 CASO 2: Faenado de Cerdo con Complicaciones**
> 
> **Con o:** Finca en Costa ecuatoriana (200 msnm), cerdo hembra de 75 kg, 7 meses de edad. Temperatura ambiente 28°C (problemático).
> 
> **Complicaciones enfrentadas:**
> 
> **Problema 1: Calor excesivo**
> 
> - **Situación:** 28°C amenazaba descomposición rápida
> - **Solución:** Iniciaron a las 5:00 AM, terminaron antes de 9:00 AM
> - **Resultado:** Carne procesada antes del calor fuerte
> 
> **Problema 2: Escaldado insuficiente**
> 
> - **Situación:** Barril muy pequeño (100L), agua se enfrió
> - **Solución:** Escaldaron por partes, vertiendo agua caliente
> - **Resultado:** Proceso más lento pero exitoso
> 
> **Problema 3: Ruptura parcial de intestino**
> 
> - **Situación:** Corte abdominal perforó intestino delgado
> - **Solución:** Lavado inmediato con 40+ litros de agua, vinagre
> - **Resultado:** Carne salvada, olor mínimo después de cocinar
> 
> **Problema 4: Fatiga del equipo**
> 
> - **Situación:** Solo 2 personas para cerdo de 75 kg
> - **Solución:** Descansos cada 30 minutos, rotación de tareas
> - **Resultado:** Proceso más lento pero completado
> 
> **Resultados finales:**
> 
> - **Tiempo total:** 4.5 horas (mayor al ideal)
> - **Peso canal:** 57 kg (76% rendimiento)
> - **Manteca obtenida:** 9 kg
> - **Pérdidas por contaminación:** ~0.5 kg de carne desechada
> 
> **Lecciones aprendidas:**
> 
> - En clima caliente, iniciar MUY temprano
> - Contenedor de escaldado debe ser suficientemente grande
> - Mínimo 3 personas para cerdos >60 kg
> - Tener plan B para enfriamiento rápido

---

> [!example] **📖 CASO 3: Faenado de Emergencia - Oveja Herida**
> 
> **Con o:** Oveja de 38 kg con pata fracturada por accidente, decisión de sacrificio de emergencia para aprovechar la carne antes de que sufra más.
> 
> **Desafíos:**
> 
> - Sin ayuno previo (rumen lleno)
> - Sin preparación del área
> - Solo 1 persona disponible inicialmente
> - Lana larga (no esquilada)
> 
> **Adaptaciones realizadas:**
> 
> |Desafío|Adaptación|
> |---|---|
> |Sin ayuno|Eviscerado EXTREMADAMENTE cuidadoso, rumen manejado con precaución|
> |Sin área preparada|Improvisación con lona, balde, cuerda a árbol|
> |Solo 1 persona|Aturdimiento con animal atado a poste, proceso más lento|
> |Lana larga|Desollado muy lento (1 hora), daños menores al cuero|
> 
> **Secuencia modificada:**
> 
> 1. Atar oveja a poste firmemente
> 2. Aturdimiento con piedra grande (no había mazo)
> 3. Desangrado en el suelo (sin izado inicial)
> 4. Izado después de desangrado (llegó ayuda)
> 5. Desollado muy lento por la lana
> 6. Eviscerado exitoso a pesar del rumen lleno (cuidado extremo)
> 7. Despiece básico completado
> 
> **Resultados:**
> 
> - **Tiempo total:** 4 horas (el doble de lo normal)
> - **Peso canal:** 16.8 kg (44% - menor por estrés/accidente)
> - **Cuero:** Dañado parcialmente, aún utilizable
> - **Vísceras:** Recuperadas sin contaminación
> 
> **Lecciones aprendidas:**
> 
> - Un sacrificio de emergencia ES posible
> - El conocimiento teórico compensa falta de condiciones ideales
> - El cuidado extremo en eviscerado salvó la carne
> - Mejor un sacrificio imperfecto que desperdicio total

---

## 17. Métricas de Éxito

### 17.1 Tabla de Rendimientos Esperados

> [!success] **📊 RENDIMIENTOS NORMALES POR ESPECIE**

|Especie|Peso Vivo|Peso Canal|Rendimiento|Carne Limpia|
|---|---|---|---|---|
|**Cabra joven**|20-25 kg|9-12 kg|45-48%|7-9 kg|
|**Cabra adulta**|30-45 kg|14-22 kg|47-50%|11-17 kg|
|**Cordero**|25-35 kg|11-16 kg|44-46%|9-13 kg|
|**Oveja adulta**|40-55 kg|18-26 kg|45-48%|14-21 kg|
|**Cerdo mediano**|60-80 kg|45-62 kg|75-78%|35-48 kg|
|**Cerdo grande**|80-100 kg|62-80 kg|78-80%|48-62 kg|

> [!warning] **⚠️ RENDIMIENTO MENOR AL ESPERADO**
> 
> Si tu rendimiento es significativamente menor, puede deberse a:
> 
> |Causa|Pérdida Estimada|Solución|
> |---|---|---|
> |Animal flaco/enfermo|5-10%|Mejor selección pre-sacrificio|
> |Mucha carne en el cuero|2-5%|Mejorar técnica de desollado|
> |Vísceras contaminaron carne|5-20%|Mayor cuidado en eviscerado|
> |Cortes imprecisos/desperdicio|3-8%|Mejor técnica de despiece|
> |Animal estresado|3-5%|Reducir estrés pre-sacrificio|

### 17.2 Checklist de Calidad Final

 

```
╔══════════════════════════════════════════════════════════════════════╗
║              INSPECCIÓN FINAL DE CALIDAD                            ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   ASPECTO EXTERIOR DE LA CANAL                              ✓ / ✗   ║
║   ────────────────────────────────────────────────────────────────  ║
║   □ Sin pelos/cerdas visibles (o piel limpia en cerdo)       [  ]   ║
║   □ Color de carne uniforme (rojo/rosado)                    [  ]   ║
║   □ Sin manchas verdes (bilis)                               [  ]   ║
║   □ Sin manchas marrones (contaminación fecal)               [  ]   ║
║   □ Sin hematomas extensos                                   [  ]   ║
║   □ Grasa de color normal (blanca/crema)                     [  ]   ║
║                                                                      ║
║   CAVIDAD INTERIOR                                          ✓ / ✗   ║
║   ────────────────────────────────────────────────────────────────  ║
║   □ Completamente vacía de órganos                           [  ]   ║
║   □ Sin restos de pulmón en costillas                        [  ]   ║
║   □ Sin coágulos de sangre                                   [  ]   ║
║   □ Riñones removidos (o dejados intencionalmente)           [  ]   ║
║   □ Sin olor anormal                                         [  ]   ║
║                                                                      ║
║   OLOR                                                      ✓ / ✗   ║
║   ────────────────────────────────────────────────────────────────  ║
║   □ Olor a carne fresca (metálico leve, normal)              [  ]   ║
║   □ Sin olor fecal                                           [  ]   ║
║   □ Sin olor a descomposición                                [  ]   ║
║   □ Sin olor amoniacal                                       [  ]   ║
║                                                                      ║
║   VÍSCERAS RECUPERADAS                                      ✓ / ✗   ║
║   ────────────────────────────────────────────────────────────────  ║
║   □ Hígado sin vesícula, color normal                        [  ]   ║
║   □ Corazón limpio, sin coágulos                             [  ]   ║
║   □ Riñones limpios                                          [  ]   ║
║   □ Otras vísceras según uso previsto                        [  ]   ║
║                                                                      ║
║   SUBPRODUCTOS                                              ✓ / ✗   ║
║   ────────────────────────────────────────────────────────────────  ║
║   □ Cuero/piel conservado correctamente                      [  ]   ║
║   □ Sangre recolectada (si se va a usar)                     [  ]   ║
║   □ Grasa separada (especialmente cerdo)                     [  ]   ║
║   □ Huesos separados para caldo                              [  ]   ║
║                                                                      ║
║   TIEMPOS                                                   ✓ / ✗   ║
║   ────────────────────────────────────────────────────────────────  ║
║   □ Proceso completado en tiempo razonable                   [  ]   ║
║   □ Carne enfriándose dentro de ventana segura               [  ]   ║
║                                                                      ║
║   RESULTADO GLOBAL:                                                  ║
║   ────────────────────────────────────────────────────────────────  ║
║   □ Todos ✓                                    = EXCELENTE          ║
║   □ 1-3 ✗ menores                              = BUENO              ║
║   □ 4+ ✗ o cualquier contaminación visible     = REVISAR           ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 17.3 Señales de Alerta Post-Faenado

> [!danger] **🚨 SEÑALES DE QUE ALGO SALIÓ MAL**
> 
> |Señal|Causa Probable|Acción|
> |---|---|---|
> |Olor agrio/podrido inmediato|Animal enfermo o contaminación severa|DESCARTAR - no arriesgar|
> |Carne de color verde/gris|Contaminación bacteriana avanzada|DESCARTAR|
> |Carne viscosa/pegajosa|Bacteria, temperatura muy alta|Si es leve y reciente: cocinar MUY bien inmediatamente|
> |Manchas verdes extensas|Bilis derramada|Cortar y descartar partes afectadas|
> |Ganglios inflamados/abscesos|Animal estaba enfermo|Evaluar extensión, posiblemente descartar todo|
> |Parásitos visibles en vísceras|Infestación parasitaria|Las vísceras se descartan, la carne puede ser segura si se cocina bien|
> |Olor amoniacal fuerte|Descomposición, animal no desangró bien|Evaluar extensión, posiblemente descartar|

---

## 18. Principios Transmisibles

> [!quote] **🧠 SABIDURÍA PARA ENSEÑAR A OTROS**
> 
> Estos principios pueden transmitirse oralmente de generación en generación:

### 18.1 Los Diez Mandamientos del Faenado de Animales Medianos

 

```
╔══════════════════════════════════════════════════════════════════════╗
║        LOS DIEZ MANDAMIENTOS DEL FAENADO                            ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║   I.    "ANIMAL TRANQUILO, CARNE TIERNA"                            ║
║         El estrés arruina la carne. Trata al animal con             ║
║         calma y respeto hasta el último momento.                    ║
║                                                                      ║
║   II.   "UN GOLPE CERTERO VALE MÁS QUE DIEZ DUDOSOS"               ║
║         El aturdimiento debe ser decisivo. La duda causa            ║
║         sufrimiento innecesario.                                    ║
║                                                                      ║
║   III.  "LA SANGRE QUE NO SALE, PUDRE LA CARNE"                    ║
║         El desangrado debe ser completo. Tómate el tiempo           ║
║         necesario antes de continuar.                               ║
║                                                                      ║
║   IV.   "EL CUCHILLO CORTA HACIA AFUERA, NO HACIA DENTRO"          ║
║         Al eviscerar, el filo va hacia ti, alejándose               ║
║         de las vísceras.                                            ║
║                                                                      ║
║   V.    "DOS DEDOS SALVAN SESENTA KILOS DE CARNE"                  ║
║         La técnica de los dedos como guía protege                   ║
║         de perforar los intestinos.                                 ║
║                                                                      ║
║   VI.   "LO VERDE ES VENENO, LO MARRÓN ES RUINA"                   ║
║         La vesícula biliar y el contenido intestinal                ║
║         contaminan todo lo que tocan.                               ║
║                                                                      ║
║   VII.  "EL FRÍO ES TU ALIADO"                                      ║
║         La carne caliente se pudre en horas.                        ║
║         Trabaja rápido, enfría pronto.                              ║
║                                                                      ║
║   VIII. "NADA SE DESPERDICIA"                                       ║
║         Cuero, grasa, huesos, sangre, vísceras:                     ║
║         todo tiene uso en supervivencia.                            ║
║                                                                      ║
║   IX.   "MANOS LIMPIAS, CARNE SEGURA"                              ║
║         La higiene no es lujo, es supervivencia.                    ║
║         Lava antes, durante y después.                              ║
║                                                                      ║
║   X.    "QUIEN SABE FAENAR, NUNCA PASARÁ HAMBRE"                   ║
║         Este conocimiento vale más que oro cuando                   ║
║         no hay tiendas ni refrigeradores.                           ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
```

### 18.2 Refranes para Recordar

> [!note] **📜 FRASES MEMORABLES**
> 
> **Sobre preparación:**
> 
> - _"Animal que no ayunó, intestino que reventó"_
> - _"Cuchillo sin filo, carnicero en peligro"_
> - _"Prepara el área antes de traer la presa"_
> 
> **Sobre el proceso:**
> 
> - _"Un golpe de más es mejor que uno de menos"_
> - _"El que apura el desangrado, tendrá carne amoratada"_
> - _"Dedos por delante, cuchillo por detrás"_
> - _"La vesícula se busca antes de que te encuentre"_
> 
> **Sobre la conservación:**
> 
> - _"Carne que no enfría, bacterias cría"_
> - _"Sol en la carne, gusanos mañana"_
> - _"Lo que la sal no cure, el humo lo asegure"_
> 
> **Sobre el aprovechamiento:**
> 
> - _"Del chancho hasta los andares, y de la cabra los cantares"_
> - _"Hueso que no se hierve, es hueso que no sirve"_
> - _"Grasa que sobra, jabón que falta"_

### 18.3 Secuencia para Enseñar a Novatos

> [!tip] **👨‍🏫 PROGRESIÓN DE APRENDIZAJE**
> 
> |Nivel|Experiencia|Tarea Asignada|
> |---|---|---|
> |**1. Observador**|0 faenados|Mirar todo el proceso, hacer preguntas|
> |**2. Asistente básico**|1-2 observados|Sostener herramientas, preparar área|
> |**3. Asistente activo**|3-5 observados|Ayudar en sujeción, lavar, mover piezas|
> |**4. Aprendiz**|5+ asistencias|Hacer desollado/despiece bajo supervisión|
> |**5. Practicante**|2-3 supervisados|Hacer eviscerado bajo supervisión|
> |**6. Operador**|5+ prácticas|Faenado completo con supervisor presente|
> |**7. Independiente**|10+ exitosos|Faenado solo, puede enseñar a otros|
> |**8. Maestro**|50+ y todas especies|Resuelve problemas, entrena operadores|

---

## 19. Anexos y Tablas de Referencia

### 19.1 Tabla Maestra de Tiempos

> [!info]- **⏱️ TIEMPOS DE REFERENCIA POR ESPECIE Y FASE** _(Click para expandir)_
> 
> |Fase|Cabra 30 kg|Oveja 40 kg|Cerdo 80 kg|
> |---|---|---|---|
> |**Ayuno previo**|18-24 h|18-24 h|12-18 h|
> |**Preparación área**|30-45 min|30-45 min|45-60 min|
> |**Captura y transporte**|5-10 min|5-10 min|10-15 min|
> |**Descanso pre-sacrificio**|15-30 min|15-30 min|15-30 min|
> |**Aturdimiento**|1-2 min|1-2 min|2-3 min|
> |**Izado**|2-5 min|2-5 min|5-10 min|
> |**Desangrado**|5-7 min|5-7 min|8-12 min|
> |**Desollado**|20-30 min|30-45 min|N/A|
> |**Escaldado + depilado**|N/A|N/A|40-60 min|
> |**Eviscerado**|15-25 min|15-25 min|25-35 min|
> |**División canal**|10-15 min|10-15 min|15-20 min|
> |**Despiece básico**|20-30 min|20-30 min|30-45 min|
> |**Limpieza y enfriado**|15-20 min|15-20 min|20-30 min|
> |**TOTAL PROCESO**|**2-2.5 h**|**2.5-3 h**|**3.5-4.5 h**|
> |**TOTAL CON PREPARACIÓN**|**3-3.5 h**|**3.5-4 h**|**4.5-5.5 h**|

### 19.2 Tabla de Temperaturas Críticas

> [!danger]- **🌡️ TEMPERATURAS A MEMORIZAR** _(Click para expandir)_
> 
> |Proceso/Estado|Temperatura|Nota|
> |---|---|---|
> |**Escaldado cerdo - MÍNIMO**|55°C|Cerdas no sueltan|
> |**Escaldado cerdo - ÓPTIMO**|60-65°C|Ideal|
> |**Escaldado cerdo - MÁXIMO**|68°C|Riesgo de cocinar piel|
> |**Escaldado cerdo - PELIGRO**|>70°C|Piel cocida, dañada|
> |**Almacenamiento SEGURO**|<10°C|Bacteria crece lento|
> |**Almacenamiento IDEAL**|2-5°C|Máxima vida útil|
> |**Zona de PELIGRO**|10-60°C|Bacteria se multiplica rápido|
> |**Ambiente para faenar - IDEAL**|10-15°C|Trabajo cómodo, carne segura|
> |**Ambiente CALUROSO**|>25°C|Trabajar rápido, enfriar pronto|
> |**Cocción mínima (segura)**|74°C interno|Mata patógenos|
> |**Cocción recomendada**|80-85°C interno|Seguro y jugoso|

### 19.3 Pesos Aproximados de Órganos

> [!note]- **⚖️ PESO DE VÍSCERAS POR ESPECIE** _(Click para expandir)_
> 
> |Órgano|Cabra 30 kg|Oveja 40 kg|Cerdo 80 kg|
> |---|---|---|---|
> |**Hígado**|400-600 g|500-800 g|1.2-1.8 kg|
> |**Corazón**|150-200 g|200-300 g|350-500 g|
> |**Riñones (par)**|100-150 g|150-200 g|250-400 g|
> |**Pulmones (par)**|300-500 g|400-600 g|700-1000 g|
> |**Bazo**|100-150 g|150-200 g|200-350 g|
> |**Lengua**|150-250 g|200-300 g|300-500 g|
> |**Rumen/Estómago**|2-4 kg (lleno)|3-5 kg (lleno)|1-2 kg (lleno)|
> |**Intestinos**|1.5-2.5 kg|2-3 kg|3-5 kg|
> |**Sangre total**|2-2.5 L|2.5-3.5 L|4-6 L|
> |**Sangre recuperable**|1.5-2 L|2-2.5 L|3-4 L|

### 19.4 Glosario de Términos

> [!note]- **📚 GLOSARIO** _(Click para expandir)_
> 
> |Término|Definición|
> |---|---|
> |**Aturdimiento**|Proceso de causar inconsciencia antes del sacrificio|
> |**Canal**|Cuerpo del animal después de desangrar y eviscerar|
> |**Carótida**|Arteria principal del cuello que lleva sangre al cerebro|
> |**Desollado**|Remoción de la piel del cuerpo|
> |**Diafragma**|Músculo que separa cavidad torácica de abdominal|
> |**Escaldado**|Sumersión en agua caliente para aflojar cerdas (cerdos)|
> |**Eviscerado**|Remoción de órganos internos|
> |**Gambrel**|Gancho especial para colgar animales por las patas traseras|
> |**Media canal**|Mitad longitudinal de la canal|
> |**Mesenterio**|Membrana que sostiene los intestinos|
> |**Mondongo/Callos**|Estómago de rumiante preparado para consumo|
> |**Pernil**|Pierna trasera del cerdo|
> |**Rumen**|Primer y más grande estómago de los rumiantes|
> |**Sebo**|Grasa dura de rumiantes (alrededor de riñones)|
> |**Tocino/Lardo**|Grasa dorsal del cerdo|
> |**Vejiga**|Órgano que almacena orina|
> |**Vesícula biliar**|Bolsa que almacena bilis, adherida al hígado|
> |**Yugular**|Vena principal del cuello|

### 19.5 Checklist Imprimible

> [!success]- **📋 CHECKLIST MAESTRO PARA IMPRIMIR** _(Click para expandir)_
> 
>  
> 
> ```
> ╔══════════════════════════════════════════════════════════════════╗
> ║     CHECKLIST DE FAENADO - ANIMALES MEDIANOS - NPE-7.5.3        ║
> ╠══════════════════════════════════════════════════════════════════╣
> ║                                                                  ║
> ║  ESPECIE: □ Cabra  □ Oveja  □ Cerdo                             ║
> ║  PESO VIVO ESTIMADO: _______ kg                                  ║
> ║  FECHA: _______________                                          ║
> ║  PERSONAS: _______                                               ║
> ║                                                                  ║
> ║  PRE-SACRIFICIO (día anterior)                                   ║
> ║  ─────────────────────────────                                   ║
> ║  □ Animal separado del grupo                                     ║
> ║  □ Alimento retirado (hora: ______)                             ║
> ║  □ Agua disponible hasta 4-6h antes                             ║
> ║  □ Animal inspeccionado (sano)                                   ║
> ║                                                                  ║
> ║  PREPARACIÓN (día del faenado)                                   ║
> ║  ─────────────────────────────                                   ║
> ║  □ Agua retirada (hora: ______)                                 ║
> ║  □ Área de trabajo preparada                                     ║
> ║  □ Sistema de izado probado                                      ║
> ║  □ Cuchillos afilados                                            ║
> ║  □ Recipientes listos                                            ║
> ║  □ Agua abundante disponible                                     ║
> ║  □ (Solo cerdo) Agua caliente lista: _____ litros a _____°C     ║
> ║                                                                  ║
> ║  SACRIFICIO                                                      ║
> ║  ─────────────────────────────                                   ║
> ║  □ Animal transportado sin estrés                                ║
> ║  □ Descanso pre-sacrificio                                       ║
> ║  □ Aturdimiento exitoso (_____ golpe(s))                        ║
> ║  □ Izado completado                                              ║
> ║  □ Desangrado (_____ minutos)                                   ║
> ║  □ Muerte verificada                                             ║
> ║                                                                  ║
> ║  PROCESAMIENTO                                                   ║
> ║  ─────────────────────────────                                   ║
> ║  □ Desollado / □ Escaldado+Depilado                             ║
> ║  □ Cuero/Piel: □ Íntegro  □ Daños menores  □ Dañado            ║
> ║  □ Eviscerado sin rupturas                                       ║
> ║  □ Vísceras comestibles separadas:                               ║
> ║      □ Hígado  □ Corazón  □ Riñones  □ Otros: _______          ║
> ║  □ Canal dividida                                                ║
> ║  □ Despiece básico completado                                    ║
> ║                                                                  ║
> ║  FINALIZACIÓN                                                    ║
> ║  ─────────────────────────────                                   ║
> ║  □ Canal lavada                                                  ║
> ║  □ Carne enfriando                                               ║
> ║  □ Subproductos procesados/conservados                           ║
> ║  □ Área limpiada                                                 ║
> ║  □ Desechos dispuestos apropiadamente                            ║
> ║                                                                  ║
> ║  DATOS FINALES                                                   ║
> ║  ─────────────────────────────                                   ║
> ║  Peso vivo: _______ kg                                           ║
> ║  Peso canal: _______ kg                                          ║
> ║  Rendimiento: _______ %                                          ║
> ║  Hora inicio: _______                                            ║
> ║  Hora fin: _______                                               ║
> ║  Tiempo total: _______ horas                                     ║
> ║                                                                  ║
> ║  OBSERVACIONES:                                                  ║
> ║  ____________________________________________________________   ║
> ║  ____________________________________________________________   ║
> ║  ____________________________________________________________   ║
> ║                                                                  ║
> ║  PROBLEMAS ENCONTRADOS:                                          ║
> ║  ____________________________________________________________   ║
> ║  ____________________________________________________________   ║
> ║                                                                  ║
> ║  EVALUACIÓN: □ Excelente  □ Bueno  □ Aceptable  □ Problemas    ║
> ║                                                                  ║
> ╚══════════════════════════════════════════════════════════════════╝
> ```

---

## 20. Metadatos del Protocolo

> [!abstract] **📊 INFORMACIÓN DEL DOCUMENTO**
> 
> |Campo|Valor|
> |---|---|
> |**ID**|NPE-7.5.3|
> |**Título**|Faenado de Animales Medianos (Cabras, Ovejas, Cerdos)|
> |**Versión**|1.0-Piedra_Rosetta|
> |**Tipo**|Nota de Procedimiento Específico|
> |**Capítulo**|7 - Producción Animal|
> |**Sección**|7.5.3|
> |**Estado**|Completo|
> |**Fecha Creación**|2026-01-24|
> |**Fecha Modificación**|2026-02-15|
> |**Extensión**|~24,500 palabras|
> |**Partes**|5|
> |**Tiempo Lectura**|60-90 minutos|
> |**Tiempo Práctica Inicial**|4-6 horas (primer animal con supervisión)|
> |**Tiempo Dominio**|10-20 animales procesados|

### 20.1 Conexiones del Documento


```mermaid
flowchart TD
    subgraph "Protocolo Padre"
        PC["[[PC-7.5]]<br>Faenado General"]
    end
    
    subgraph "Prerrequisitos"
        PR1["[[NPE-7.5.1]]<br>Faenado Pollos"]
        PR2["[[NPE-7.5.2]]<br>Faenado Pavos"]
        PR3["[[PC-7.1]]<br>Bienestar Animal"]
    end
    
    subgraph "Este Documento"
        NPE["NPE-7.5.3<br>Faenado Animales<br>Medianos"]
    end
    
    subgraph "Notas Hermanas"
        H1["[[NPE-7.5.4]]<br>Faenado Bovinos"]
        H2["[[NPE-7.5.5]]<br>Faenado Animales<br>Silvestres"]
    end
    
    subgraph "Se Usa En"
        US1["[[NPE-6.5.1]]<br>Ahumado"]
        US2["[[NPE-6.5.2]]<br>Salazón"]
        US3["[[NPE-6.2.3]]<br>Embutidos"]
        US4["[[NPE-7.6.2]]<br>Curtido Cueros"]
    end
    
    PC --> NPE
    PR1 --> NPE
    PR2 --> NPE
    PR3 --> NPE
    
    NPE --> H1
    NPE --> H2
    
    NPE --> US1
    NPE --> US2
    NPE --> US3
    NPE --> US4
    
    style NPE fill:#51cf66,stroke:#2f9e44,stroke-width:3px
```

### 20.2 Historial de Versiones

|Versión|Fecha|Cambios|
|---|---|---|
|1.0|2026-01-24|Versión inicial|
|1.0-Piedra_Rosetta|2026-02-15|Formato estandarizado, diagramas ASCII, contenido completo|

---

## 🖼️ Prompts de Imagen - Parte 5

> [!abstract]- 🖼️ **PROMPT DE IMAGEN 10: Los Diez Mandamientos del Faenado** _(Click para expandir)_
> 
> **Escena:** Póster educativo estilo infografía con los 10 mandamientos del faenado, cada uno con un pequeño ícono ilustrativo.
> 
> **Estilo:** Infografía educativa vertical, estilo rústico/manual de campo, colores terrosos
> 
> **Elementos clave:**
> 
> - Título prominente en la parte superior
> - 10 secciones con ícono +  o resumido
> - Íconos representativos de cada mandamiento
> - Borde decorativo tipo pergamino
> - Espacio para colgar/enmarcar
> 
> ** o en imagen:** Los 10 mandamientos resumidos
> 
> **Proporción:** 3:4 (vertical, tipo póster)

> [!abstract]- 🖼️ **PROMPT DE IMAGEN 11: Comparación de Rendimientos** _(Click para expandir)_
> 
> **Escena:** Infografía comparativa mostrando los tres animales (cabra, oveja, cerdo) con sus rendimientos porcentuales en forma visual.
> 
> **Estilo:** Diagrama de barras/gráfico visual, colores diferenciados por especie
> 
> **Elementos clave:**
> 
> - Silueta de cada animal
> - Barra de porcentaje de rendimiento
> - Desglose visual de productos (carne, vísceras, cuero, grasa)
> - Pesos típicos indicados
> 
> ** o en imagen:** Nombres de especies, porcentajes, pesos
> 
> **Proporción:** 16:9

> [!abstract]- 🖼️ **PROMPT DE IMAGEN 12: Flujo de Trabajo Completo** _(Click para expandir)_
> 
> **Escena:** Diagrama de flujo visual mostrando todas las fases del faenado desde la preparación hasta el producto final, con bifurcación para cerdo (escaldado) vs cabra/oveja (desollado).
> 
> **Estilo:** Diagrama de proceso industrial simplificado, íconos claros
> 
> **Elementos clave:**
> 
> - Línea de tiempo horizontal
> - Íconos para cada fase
> - Bifurcación clara para cerdo vs rumiantes
> - Tiempos aproximados indicados
> - Puntos de decisión marcados
> 
> ** o en imagen:** Nombre de cada fase, tiempos
> 
> **Proporción:** 16:9

---

## ✅ FIN DEL DOCUMENTO NPE-7.5.3

> [!success] **📋 DOCUMENTO COMPLETADO**
> 
> **NPE-7.5.3: Faenado de Animales Medianos (Cabras, Ovejas, Cerdos)** ha sido desarrollado en su totalidad.
> 
> **Contenido entregado en 5 partes:**
> 
> - **Parte 1:** YAML, Fundamentos, Comparación de Especies, Anatomía, Prerrequisitos
> - **Parte 2:** Fases 1-3 (Preparación, Aturdimiento, Sacrificio/Desangrado)
> - **Parte 3:** Fases 4-5 (Desollado/Escaldado, Eviscerado)
> - **Parte 4:** Fases 6-7 (División Canal, Despiece), Subproductos
> - **Parte 5:** Troubleshooting, Casos Prácticos, Métricas, Principios, Anexos
> 
> **Extensión total:** ~24,500 palabras
> 
> **Especies cubiertas:**
> 
> - 🐐 Cabras (20-50 kg)
> - 🐑 Ovejas (25-60 kg)
> - 🐷 Cerdos (50-100 kg)
> 
> **Diferenciación clave:** Proceso completo de DESOLLADO para cabras/ovejas y proceso de ESCALDADO para cerdos, ambos detallados paso a paso.

---

> [!quote] **Nota Final del Instructor**
> 
> _"Faenar un animal mediano es una responsabilidad seria. Estás tomando una vida para sostener otras vidas. Hazlo con respeto, hazlo con habilidad, hazlo sin desperdicio. Un animal bien procesado alimenta a muchos; un animal mal procesado es una tragedia doble: sufrimiento desperdiciado y hambre que continúa. Aprende bien, practica con humildad, y cuando domines este arte, enséñalo a otros. Así sobreviven las comunidades."_
