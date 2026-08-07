---

id: "NPE-6.9.4"
titulo: "Secado Óptimo Pre-Almacenamiento"
subtitulo: "Reducción de humedad en granos para conservación"
tipo: "NPE"
capitulo: "6"
seccion: "6.9"
version: "1.0-Piedra_Rosetta"

estado: "Pendiente"
fecha_creacion: 2025-01-02
fecha_modificacion: 2025-01-02

prioridad: "CRÍTICA"
nivel_criticidad: "VITAL"
complejidad: "Básico"
dificultad: "Media"
nivel_riesgo: "Alto"

categorias:
  - Conservación de Alimentos
  - Granos
  - Secado
  - Pre-Almacenamiento

tags:
  - piedra-rosetta
  - secado
  - granos
  - humedad
  - pre-almacenamiento
  - cosecha
  - preparacion

alias:
  - Secado de Granos
  - Grain Drying
  - Preparación Pre-Almacenamiento

conexiones:
  padre:
    - "[[PC-6.9]]"
  hermanas:
    - "[[NPE-6.9.1]]"
    - "[[NPE-6.9.2]]"
    - "[[NPE-6.9.3]]"
    - "[[NPE-6.9.5]]"
  hijas: []

protocolo_padre: "[[PC-6.9]]"
prerequisitos:
  - "[[PC-6.9]]"
  - "[[PC-6.1]]"
conceptos_relacionados:
  - "[[CON-26]]"
  - "[[PC-4.3]]"
usado_en:
  - "[[NPE-6.9.1]]"
  - "[[NPE-6.9.2]]"
  - "[[NPE-6.9.5]]"

advertencia: |
  Los granos con >14% de humedad desarrollarán hongos.
  Con >12% pueden tener gorgojos. El objetivo es <12%
  para almacenamiento largo. En clima húmedo (Costa,
  Amazonía), el secado es el paso MÁS CRÍTICO.

con o_aplicacion: |
  Procedimientos para secar granos y legumbres hasta
  niveles seguros de humedad antes del almacenamiento.
  Incluye secado solar en eras, uso de lonas, secado
  en capas finas, pruebas de humedad caseras, y
  métodos para clima húmedo.

ambito_geografico:
  zona_primaria: "Universal"
  zonas_aplicacion:
    - Costa (0-500 msnm) - Crítico y difícil
    - Sierra (2000-3500 msnm) - Favorable
    - Amazonía (200-1000 msnm) - Crítico y difícil

clima_optimo:
  temperatura: ">25°C con sol"
  humedad_relativa: "<60% ideal"

requerimientos:
  tiempo_total: "1-7 días según clima"
  tiempo_estimado: "Monitoreo continuo"
  personas_requeridas: 1
  materiales_criticos:
    - Lonas o eras de secado
    - Granos recién cosechados
  herramientas:
    - Rastrillos para voltear
    - Lonas
    - Prueba de mordida o sal
  conocimientos_previos:
    - "[[PC-6.9]]"
    - "[[PC-6.1]]"

relevancia_supervivencia:
  justificacion: |
    El secado adecuado es el factor más importante para
    almacenamiento exitoso. Granos húmedos = pérdida
    garantizada. Este paso no puede omitirse ni hacerse
    a medias.
  valor_estrategico:
    - Paso más crítico del proceso
    - Previene todas las pérdidas por hongos
    - Reduce actividad de insectos
    - Base de almacenamiento exitoso
  vida_util: "Determina toda la vida útil posterior"

riesgos_principales:
  - Secado insuficiente
  - Lluvia durante secado
  - Re-humidificación nocturna
  - Pérdida por aves durante secado

bibliografia:
  - FAO Grain Drying
  - Post-Harvest Handling (IRRI)
fuentes_tradicionales: "Eras de secado tradicionales, secado en trojas"

bibliografia_detectada:
---
---
# 🌾 NPE-6.9.4: Secado Óptimo Pre-Almacenamiento

> _"El grano que entra húmedo al silo, sale convertido en polvo negro y veneno. He visto familias perder cosechas enteras de maíz por no esperar tres días más bajo el sol. El secado no es un paso del proceso — ES el proceso. Todo lo demás que hagas después depende de estos días bajo el sol."_  
> — **Voz de un agricultor de Cotacachi, 45 años guardando semillas**

---

## 📑 Índice de Navegación

> [!info] **Navegación Rápida**
> 
> **PARTE 1 - Fundamentos**
> 
> - [[#1. Resumen en 30 Segundos]]
> - [[#2. Advertencias Críticas]]
> - [[#3. Prerrequisitos y Materiales]]
> - [[#4. Fundamentos del Secado]]
> - [[#5. Pruebas Caseras de Humedad]]
> 
> **PARTE 2 - Procedimientos** _(siguiente respuesta)_
> 
> - [[#6. Método Principal — Secado Solar en Era]]
> - [[#7. Métodos Alternativos por Clima]]
> - [[#8. Secado de Granos Específicos]]
> - [[#9. Protección Durante el Proceso]]
> 
> **PARTE 3 - Resolución de Problemas** _(respuesta posterior)_
> 
> - [[#10. Troubleshooting Completo]]
> - [[#11. Casos Prácticos]]
> - [[#12. Métricas de Éxito]]
> - [[#13. Filosofía del Secado]]
> - [[#14. Anexos y Referencias]]

---

## 1. Resumen en 30 Segundos

> [!success] **Lo Esencial**
> 
> **¿Qué es?** Reducir la humedad de los granos del 20-30% (cosecha) al <12% (almacenamiento seguro).
> 
> **¿Por qué es VITAL?** Granos húmedos = hongos + toxinas + gorgojos = pérdida total + envenenamiento.
> 
> **¿Cómo se hace?** Extender granos en capas finas bajo sol directo, voltear cada 2 horas, proteger de lluvia y rocío, repetir 3-7 días.
> 
> **¿Cómo saber que está listo?** El grano se quiebra limpio al morderlo (no se aplasta), no deja marca en la uña, suena como piedras al agitarlo.
> 
> **¿Qué pasa si fallo?** Pierdes TODO el grano en 2-8 semanas. No hay recuperación posible.

---

## 2. Advertencias Críticas

> [!danger] **⚠️ ADVERTENCIAS DE VIDA O MUERTE**
> 
> ### 🔴 RIESGO DE PÉRDIDA TOTAL
> 
> |Humedad del grano|Resultado en almacenamiento|
> |---|---|
> |>18%|Hongos en 48-72 horas. Pérdida total en 1 semana|
> |14-18%|Hongos en 2-4 semanas. Aflatoxinas cancerígenas|
> |12-14%|Gorgojos activos. Pérdida 30-50% en 3 meses|
> |10-12%|✅ Seguro para almacenamiento prolongado|
> |<10%|⚠️ Ideal pero difícil. Grano puede rajarse|
> 
> ### 🔴 LAS AFLATOXINAS MATAN
> 
> Los hongos _Aspergillus_ producen **aflatoxinas** — toxinas invisibles, inodoras, que:
> 
> - NO se destruyen con cocción
> - Causan cáncer de hígado
> - Dañan riñones permanentemente
> - Son especialmente peligrosas para niños
> 
> **Si el grano tiene moho visible, DESCÁRTALO. No hay forma de salvarlo.**

> [!warning] **⚡ Errores Fatales Comunes**
> 
> |Error|Por qué es fatal|Prevención|
> |---|---|---|
> |Guardar grano "casi seco"|El "casi" significa 15% humedad = hongos garantizados|Usar prueba de mordida SIN EXCEPCIONES|
> |No proteger del rocío nocturno|Una noche de rocío = días de secado perdidos|Cubrir SIEMPRE o meter bajo techo|
> |Capas gruesas "para acabar rápido"|Solo seca la superficie, interior húmedo|Máximo 5-7 cm de espesor|
> |Mezclar lotes con diferente humedad|El lote húmedo contamina al seco|Secar y almacenar por separado|
> |No voltear frecuentemente|Superficie seca, fondo húmedo|Voltear cada 2 horas mínimo|

> [!danger] **🌧️ ALERTA CLIMÁTICA: Costa y Amazonía**
> 
> En zonas con **humedad relativa >70%**:
> 
> - El secado solar convencional **puede ser insuficiente**
> - El grano puede RE-ABSORBER humedad en la noche
> - Necesitarás métodos combinados (solar + fuego indirecto)
> - El proceso puede tomar **el doble o triple** de tiempo
> - Ver sección [[#7. Métodos Alternativos por Clima]]

---

## 3. Prerrequisitos y Materiales

### 3.1 Conocimientos Previos Requeridos


```mermaid
flowchart TD
    subgraph PREREQUISITOS["📚 PREREQUISITOS"]
        PC69["[[PC-6.9]] Almacenamiento<br>de Granos y Legumbres"]
        PC61["[[PC-6.1]] Conservación<br>de Alimentos"]
    end
    
    subgraph ESTA_NOTA["📄 ESTA NOTA"]
        NPE694["NPE-6.9.4<br>Secado Óptimo<br>Pre-Almacenamiento"]
    end
    
    subgraph NOTAS_HERMANAS["👥 NOTAS HERMANAS"]
        NPE691["[[NPE-6.9.1]]<br>Selección de<br>Contenedores"]
        NPE692["[[NPE-6.9.2]]<br>Preparación de<br>Contenedores"]
        NPE693["[[NPE-6.9.3]]<br>Cosecha y<br>Selección"]
        NPE695["[[NPE-6.9.5]]<br>Llenado y<br>Sellado"]
    end
    
    PC69 --> NPE694
    PC61 --> NPE694
    NPE693 -->|"Grano<br>cosechado"| NPE694
    NPE694 -->|"Grano<br>seco"| NPE695
    NPE694 -.->|"Contenedor<br>listo"| NPE691
    NPE694 -.->|"Contenedor<br>preparado"| NPE692
    
    style NPE694 fill:#e8f5e9,stroke:#2e7d32,stroke-width:3px
    style PREREQUISITOS fill:#fff3e0,stroke:#f57c00
    style NOTAS_HERMANAS fill:#e3f2fd,stroke:#1976d2
```

### 3.2 Checklist de Materiales

> [!example] **✅ MATERIALES CRÍTICOS — Sin estos NO puedes empezar**
> 
> |Material|Cantidad mínima|Función|Alternativas|
> |---|---|---|---|
> |🧱 **Superficie de secado**|1 por 50 kg grano|Recibir el sol|Era de cemento, lona, techo, rocas planas|
> |📦 **Granos recién cosechados**|Lo que tengas|El objetivo|—|
> |☀️ **Sol directo**|6+ horas/día|Calor y evaporación|Techo de zinc caliente, fuego indirecto|

> [!example] **🔧 HERRAMIENTAS NECESARIAS**
> 
> |Herramienta|Para qué|Alternativas|
> |---|---|---|
> |🪥 **Rastrillo de madera**|Voltear sin dañar|Palo con tabla, escoba, manos|
> |🛡️ **Lona o plástico**|Cubrir del rocío/lluvia|Hojas grandes, costales abiertos|
> |🪨 **Piedras o ladrillos**|Sujetar lonas|Palos, peso cualquiera|
> |🫙 **Recipiente para prueba de sal**|Test de humedad|Frasco con tapa hermética|
> |🧂 **Sal seca**|Prueba de humedad|—|
> |🦷 **Tus dientes**|Prueba de mordida|—|

> [!tip]- **💡 SUPERFICIES DE SECADO: Opciones y Comparación** _(Click para expandir)_
> 
> |Superficie|Ventajas|Desventajas|Ideal para|
> |---|---|---|---|
> |**Era de cemento**|Retiene calor, fácil voltear, durable|Costosa de construir, fija|Operación permanente, grandes volúmenes|
> |**Lona negra**|Absorbe calor, portátil, barata|Se rompe, retiene humedad debajo|Cantidades medias, temporal|
> |**Lona clara/blanca**|Refleja, no quema el grano|Menos calor, seca más lento|Granos delicados, mucho sol|
> |**Techo de zinc**|Muy caliente, elevado|Difícil acceso, grano rueda|Emergencia, secado rápido|
> |**Rocas planas**|Gratis, retiene calor|Irregular, pequeña superficie|Cantidades pequeñas|
> |**Petates/esteras**|Tradicional, ventila debajo|Se humedecen, limitada vida|Método ancestral|
> |**Piso de tierra apisonada**|Gratis, disponible|Contamina, retiene humedad|Solo emergencia extrema|

### 3.3 Condiciones Ambientales Requeridas

> [!info] **☀️ CONDICIONES IDEALES PARA SECADO**
> 
> |Factor|Ideal|Aceptable|Crítico (difícil)|
> |---|---|---|---|
> |**Temperatura**|>30°C|25-30°C|<25°C|
> |**Humedad relativa**|<50%|50-60%|>70%|
> |**Viento**|Brisa constante|Ocasional|Calma total|
> |**Sol directo**|8+ horas|6-8 horas|<6 horas|
> |**Lluvia**|0% probabilidad|<20%|>50%|


```mermaid
quadrantChart
    title Condiciones de Secado por Zona
    x-axis Baja Humedad --> Alta Humedad
    y-axis Baja Temperatura --> Alta Temperatura
    quadrant-1 "☀️ Costa caliente seca: IDEAL"
    quadrant-2 "⚠️ Costa/Amazonía: MUY DIFÍCIL"
    quadrant-3 "❄️ Sierra alta: DIFÍCIL"
    quadrant-4 "✅ Sierra media: FAVORABLE"
    "Guayaquil seco": [0.3, 0.9]
    "Guayaquil lluvioso": [0.85, 0.9]
    "Quito verano": [0.35, 0.45]
    "Quito invierno": [0.6, 0.35]
    "Amazonía": [0.95, 0.85]
    "Loja": [0.25, 0.55]
    "Manabí seco": [0.2, 0.95]
    "Carchi": [0.5, 0.3]
```

---

## 4. Fundamentos del Secado

### 4.1 ¿Qué es la Humedad del Grano?

> [!note] **📊 ENTENDIENDO LA HUMEDAD**
> 
> La **humedad del grano** es el porcentaje de agua contenida dentro del grano respecto a su peso total.
> 
> **Ejemplo concreto:**
> 
> - 100 kg de maíz con 25% de humedad = 75 kg de grano seco + 25 kg de agua
> - 100 kg de maíz con 12% de humedad = 88 kg de grano seco + 12 kg de agua
> 
> **Por eso el grano "pesa menos" después de secar** — has eliminado agua.
> 
> |Estado del grano|Humedad|Lo que ocurre|
> |---|---|---|
> |Recién cosechado|20-35%|El grano está "vivo", respira, se calienta|
> |Parcialmente seco|15-20%|Hongos empiezan a colonizar|
> |Límite crítico|14%|Frontera entre pérdida y conservación|
> |Seguro|10-12%|Almacenamiento prolongado posible|
> |Muy seco|<10%|Máxima duración pero puede rajarse|

### 4.2 ¿Por Qué la Humedad es el Enemigo?


```mermaid
flowchart TD
    subgraph GRANO_HUMEDO["🌾 GRANO HÚMEDO >14%"]
        H1["Agua disponible<br>en el grano"]
    end
    
    H1 --> F["🍄 HONGOS<br>Aspergillus, Fusarium"]
    H1 --> B["🦠 BACTERIAS<br>Degradación"]
    H1 --> I["🪲 INSECTOS<br>Gorgojos, polillas"]
    H1 --> R["🔥 RESPIRACIÓN<br>El grano 'se calienta'"]
    
    F --> AF["☠️ AFLATOXINAS<br>Toxinas cancerígenas"]
    F --> MO["🟤 MOHO VISIBLE<br>Pérdida total"]
    
    B --> PU["💀 PUDRICIÓN<br>Olor,  ura babosa"]
    
    I --> HU["🕳️ HUEVOS/LARVAS<br>Infestación exponencial"]
    I --> PE["📉 PÉRDIDA DE PESO<br>30-70% del grano"]
    
    R --> CA["🌡️ CALENTAMIENTO<br>Hasta 60°C"]
    CA --> MH["💨 MÁS HUMEDAD<br>Condensación"]
    MH --> F
    
    AF --> EN["🏥 ENFERMEDAD<br>Cáncer, daño hepático"]
    MO --> DE["🗑️ DESCARTE TOTAL"]
    PU --> DE
    PE --> HA["😢 HAMBRE"]
    
    style GRANO_HUMEDO fill:#ffcdd2,stroke:#c62828
    style AF fill:#ff5252,stroke:#d32f2f
    style EN fill:#d50000,stroke:#b71c1c,color:#fff
    style DE fill:#b71c1c,stroke:#7f0000,color:#fff
    style HA fill:#880e4f,stroke:#4a0072,color:#fff
```

> [!warning] **⚡ El Ciclo de la Muerte del Grano Húmedo**
> 
> 1. **Día 1-2:** El grano húmedo RESPIRA (sí, está vivo). Consume oxígeno, libera CO₂ y CALOR.
> 2. **Día 3-5:** El calor genera más humedad por condensación. Temperatura sube a 40-50°C.
> 3. **Día 5-10:** Esporas de hongos germinan. Colonización invisible comienza.
> 4. **Día 10-20:** Aparece moho visible. Aflatoxinas ya están presentes.
> 5. **Día 20+:** Masa compactada, olor a podrido. Todo perdido.
> 
> **Este proceso es IRREVERSIBLE. No hay forma de "recuperar" grano contaminado.**

### 4.3 La Física del Secado

> [!info]- **🔬 CÓMO FUNCIONA EL SECADO** _(Click para expandir)_
> 
> El secado es un proceso de **transferencia de masa y energía**:
> 
> 
> 
> ```
>     ☀️ SOL
>       ↓ Radiación (calor)
>   ┌─────────────────┐
>   │   SUPERFICIE    │ ← Agua se evapora primero aquí
>   │     DEL         │
>   │    GRANO        │    💨 Vapor escapa al aire
>   ├─────────────────┤    ↑
>   │   INTERIOR      │    │ Agua migra lentamente
>   │     DEL         │    │ desde el interior
>   │    GRANO        │    │
>   └─────────────────┘
> ```
> 
> **Tres factores controlan la velocidad:**
> 
> |Factor|Cómo ayuda|Cómo lo aprovechas|
> |---|---|---|
> |**Temperatura**|Más calor = más evaporación|Sol directo, superficies oscuras|
> |**Humedad del aire**|Aire seco "absorbe" más vapor|Secar en días despejados|
> |**Movimiento del aire**|Viento retira vapor y trae aire seco|Voltear, ubicar en lugar abierto|
> 
> **El cuello de botella:**  
> La superficie seca rápido, pero el agua del interior tarda en migrar hacia afuera. Por eso:
> 
> - Capas finas (menos distancia interior→superficie)
> - Volteo frecuente (expone diferentes partes al sol)
> - Paciencia (no se puede apurar sin dañar el grano)

### 4.4 Tiempos de Secado Estimados

> [!example] **⏱️ TIEMPOS DE SECADO POR ZONA Y GRANO**
> 
> |Grano|Sierra seca (2000-3000m)|Sierra húmeda|Costa seca|Costa/Amazonía húmeda|
> |---|---|---|---|---|
> |Maíz en mazorca|5-7 días|8-12 días|3-5 días|7-14 días|
> |Maíz desgranado|3-5 días|5-8 días|2-3 días|5-10 días|
> |Fréjol|3-5 días|5-7 días|2-4 días|5-10 días|
> |Haba|4-6 días|6-9 días|3-4 días|6-12 días|
> |Arveja|2-4 días|4-6 días|2-3 días|4-8 días|
> |Trigo/Cebada|2-4 días|4-6 días|2-3 días|4-8 días|
> |Quinua|2-3 días|3-5 días|1-2 días|3-6 días|
> |Arroz (con cáscara)|4-6 días|6-10 días|3-4 días|6-14 días|
> 
> ⚠️ **Estos son ESTIMADOS con condiciones favorables.** Siempre usa las PRUEBAS DE HUMEDAD, no el calendario.

---

## 5. Pruebas Caseras de Humedad

> [!danger] **🎯 REGLA DE ORO**
> 
> **NUNCA almacenes grano sin hacer al menos DOS pruebas de humedad.**
> 
> Si tienes duda, seca UN DÍA MÁS. Pecar de seco es mejor que pecar de húmedo.

### 5.1 Prueba de Mordida (Principal)

> [!success] **🦷 LA PRUEBA MÁS CONFIABLE — Apréndetela**
> 
> Esta prueba ha funcionado por **miles de años** y sigue siendo la más práctica.
> 
> **Procedimiento:**
> 
> 1. Toma 5-10 granos de DIFERENTES partes del lote (centro, bordes, superficie, fondo)
> 2. Límpialos de polvo
> 3. Coloca UN grano entre tus molares traseros
> 4. Muerde con fuerza moderada (no tritures, presiona)
> 5. Observa el resultado:

 

```
┌─────────────────────────────────────────────────────────────────┐
│                    🦷 INTERPRETACIÓN DE MORDIDA                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   ❌ MUY HÚMEDO (>18%)         ⚠️ HÚMEDO (14-18%)               │
│   ┌─────────────────┐          ┌─────────────────┐              │
│   │  ~~~~~~~~~~~    │          │   ___________   │              │
│   │  ~ Aplasta ~    │          │  /  Se hunde  \ │              │
│   │  ~ como masa ~  │          │ |  pero no se | │              │
│   │  ~~~~~~~~~~~    │          │  \ aplasta   / │              │
│   └─────────────────┘          └─────────────────┘              │
│    ura: Chiclosa             ura: Firme pero              │
│   Marca dental visible         cede, marca leve                 │
│   Acción: SIGUE SECANDO        Acción: SIGUE SECANDO            │
│                                                                  │
│   ✅ LISTO (10-12%)            ⚠️ MUY SECO (<10%)               │
│   ┌─────────────────┐          ┌─────────────────┐              │
│   │      ╱╲         │          │    │ │  │ │     │              │
│   │     ╱  ╲        │          │    │ │  │ │     │              │
│   │    ╱ 💥 ╲       │          │    │ │  │ │     │              │
│   │   CRACK limpio  │          │   Explota en    │              │
│   └─────────────────┘          │   fragmentos    │              │
│    ura: Duro, se            └─────────────────┘              │
│   quiebra en 2-3                ura: Muy frágil              │
│   pedazos limpios              quebradizo                       │
│   Acción: ✅ ALMACENAR         Acción: Listo (cuidado           │
│                                al manipular)                    │
└─────────────────────────────────────────────────────────────────┘
```

> [!tip] **💡 TIPS PARA LA PRUEBA DE MORDIDA**
> 
> - **Usa siempre los mismos dientes** (molares traseros) para comparar
> - **Prueba granos del CENTRO** del montón, no solo los de arriba
> - **Compara con un grano que SABES está seco** (de almacenamiento viejo)
> - **Los granos pequeños** (quinua, amaranto) son difíciles de morder — usa otras pruebas
> - **El fréjol y haba** deben "saltar" cuando los muerdes si están secos

### 5.2 Prueba de la Uña

> [!example] **💅 PRUEBA COMPLEMENTARIA**
> 
> 1. Toma un grano seco (maíz, fréjol, haba)
> 2. Intenta clavar tu uña en el centro del grano
> 3. Observa:
> 
> |Resultado|Significa|Acción|
> |---|---|---|
> |Uña entra fácilmente|Muy húmedo (>16%)|Seguir secando|
> |Uña deja marca pero no penetra|Límite (13-15%)|Secar 1-2 días más|
> |Uña resbala sin marcar|Seco (<12%)|✅ Listo|
> |Grano se raja con la presión|Muy seco (<10%)|Listo|

### 5.3 Prueba de la Sal

> [!success] **🧂 LA PRUEBA MÁS OBJETIVA — Altamente recomendada**
> 
> Esta prueba es casi infalible si se hace correctamente.
> 
> **Materiales:**
> 
> - Frasco de vidrio con tapa hermética (o botella con corcho)
> - Sal de mesa SECA (puedes secarla al sol primero)
> - Granos a probar
> 
> **Procedimiento:**
> 
> 1. Llena el frasco con granos hasta la mitad
> 2. Añade 2 cucharadas de sal seca
> 3. Tapa herméticamente
> 4. Agita vigorosamente por 30 segundos
> 5. Deja reposar 15-20 minutos
> 6. Observa la sal:


```mermaid
flowchart TD
    START["🧂 Después de 20 minutos..."] --> CHECK{"¿Cómo está<br>la sal?"}
    
    CHECK -->|"La sal está<br>APELMAZADA<br>o húmeda"| WET["❌ GRANO HÚMEDO<br>>14% humedad"]
    CHECK -->|"La sal está<br>SUELTA y seca<br>como al inicio"| DRY["✅ GRANO SECO<br><14% humedad"]
    CHECK -->|"La sal tiene<br>grumos pequeños"| MED["⚠️ LÍMITE<br>~14% humedad"]
    
    WET --> ACT1["🔄 SEGUIR SECANDO<br>Mínimo 1-2 días más"]
    MED --> ACT2["🔄 Secar medio día más<br>y repetir prueba"]
    DRY --> ACT3["📦 Proceder a<br>almacenamiento"]
    
    style WET fill:#ffcdd2,stroke:#c62828
    style DRY fill:#c8e6c9,stroke:#2e7d32
    style MED fill:#fff3e0,stroke:#f57c00
```

> [!warning] **⚠️ Precauciones para la Prueba de Sal**
> 
> - La sal DEBE estar completamente seca antes de la prueba
> - El frasco DEBE ser hermético
> - No uses sal yodada si puedes evitarlo (funciona pero es menos precisa)
> - En ambiente muy húmedo (>80% HR), la sal puede absorber humedad del aire — haz la prueba rápido

### 5.4 Prueba del Sonido

> [!example] **🔊 PRUEBA RÁPIDA DE CONFIRMACIÓN**
> 
> 1. Toma un puñado de granos (20-30 granos)
> 2. Déjalos caer desde 30 cm de altura sobre una superficie dura (madera, metal, cemento)
> 3. Escucha el sonido:
> 
> |Sonido|Significa|
> |---|---|
> |"TLIC-TLIC" suave, apagado|Húmedo — sigue secando|
> |"TRAC-TRAC" claro, metálico|Seco — probablemente listo|
> |"CLINK-CLINK" como piedrecitas|Muy seco — definitivamente listo|
> 
> **Para expertos:** Después de años de práctica, podrás distinguir humedad solo por el sonido.

### 5.5 Prueba del Puño (Granos Pequeños)

> [!example] **✊ PARA ARROZ, TRIGO, QUINUA**
> 
> 1. Toma un puñado de granos pequeños
> 2. Aprieta firmemente por 5 segundos
> 3. Abre la mano:
> 
> |Resultado|Significa|
> |---|---|
> |Los granos quedan pegados en una bola|Muy húmedo (>16%)|
> |Los granos se separan lentamente|Húmedo (13-15%)|
> |Los granos se separan inmediatamente|Seco (<13%)|

### 5.6 Tabla Resumen de Pruebas

> [!info] **📋 CUÁNDO USAR CADA PRUEBA**
> 
> |Prueba|Precisión|Mejor para|Limitaciones|
> |---|---|---|---|
> |**Mordida** 🦷|⭐⭐⭐⭐⭐|Maíz, fréjol, haba|Granos muy pequeños|
> |**Sal** 🧂|⭐⭐⭐⭐⭐|Todos los granos|Requiere sal seca|
> |**Uña** 💅|⭐⭐⭐⭐|Granos grandes|Requiere práctica|
> |**Sonido** 🔊|⭐⭐⭐|Confirmación rápida|Subjetivo, requiere experiencia|
> |**Puño** ✊|⭐⭐⭐|Granos pequeños|Menos preciso|
> 
> **RECOMENDACIÓN:** Siempre usa **mínimo 2 pruebas** antes de decidir almacenar.

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO #1** _(Click para expandir)_
> 
> **Escena:** Manos de campesino realizando la prueba de mordida con un grano de maíz, con diagrama de corte transversal mostrando las tres condiciones (húmedo, límite, seco).  
> **Estilo:** Ilustración técnica educativa, colores tierra y dorado.  
> **Elementos clave:**
> 
> - Mano sosteniendo grano cerca de la boca
> - Tres recuadros mostrando granos mordidos: aplastado, deformado, partido limpio
> - Indicadores de porcentaje de humedad
> - Iconos de ❌ ⚠️ ✅  
>     ** o en imagen:** ">18% HÚMEDO", "14% LÍMITE", "<12% SECO"  
>     **Proporción:** 16:9

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO #2** _(Click para expandir)_
> 
> **Escena:** Diagrama del ciclo de degradación del grano húmedo, mostrando la progresión día a día desde grano cosechado hasta pérdida total.  
> **Estilo:** Infografía tipo timeline/proceso degradativo  
> **Elementos clave:**
> 
> - Grano dorado saludable al inicio
> - Termómetro mostrando aumento de temperatura
> - Esporas/hongos pequeños apareciendo
> - Moho verde/negro creciendo
> - Grano negro/podrido al final
> - Calavera indicando toxinas  
>     ** o en imagen:** "Día 1", "Día 5", "Día 10", "Día 20", "PÉRDIDA TOTAL"  
>     **Proporción:** 16:9 panorámico

---
## 6. Método Principal — Secado Solar en Era

### 6.1 Visión General del Proceso


```mermaid
flowchart TD
    subgraph FASE1["☀️ FASE 1: PREPARACIÓN"]
        A1["Elegir ubicación<br>con sol directo"] --> A2["Preparar superficie<br>de secado"]
        A2 --> A3["Limpiar y verificar<br>que esté seca"]
    end
    
    subgraph FASE2["🌾 FASE 2: TENDIDO"]
        B1["Extender granos<br>en capa fina"] --> B2["Máximo 5-7 cm<br>de espesor"]
        B2 --> B3["Marcar zonas<br>por lote/fecha"]
    end
    
    subgraph FASE3["🔄 FASE 3: VOLTEO"]
        C1["Voltear cada<br>2 horas"] --> C2["Mezclar bordes<br>con centro"]
        C2 --> C3["Exponer todas<br>las caras al sol"]
    end
    
    subgraph FASE4["🌙 FASE 4: PROTECCIÓN NOCTURNA"]
        D1["2 horas antes<br>del atardecer"] --> D2["Amontonar en<br>centro de era"]
        D2 --> D3["Cubrir con lona<br>o meter bajo techo"]
    end
    
    subgraph FASE5["✅ FASE 5: PRUEBA Y DECISIÓN"]
        E1["Prueba de mordida<br>+ prueba de sal"] --> E2{"¿Está seco<br><12%?"}
        E2 -->|"No"| F1["Repetir desde<br>FASE 2"]
        E2 -->|"Sí"| F2["Proceder a<br>almacenamiento"]
    end
    
    FASE1 --> FASE2 --> FASE3 --> FASE4 --> FASE5
    F1 --> FASE2
    
    style FASE1 fill:#fff3e0,stroke:#f57c00
    style FASE2 fill:#e8f5e9,stroke:#2e7d32
    style FASE3 fill:#e3f2fd,stroke:#1976d2
    style FASE4 fill:#f3e5f5,stroke:#7b1fa2
    style FASE5 fill:#c8e6c9,stroke:#388e3c
```

### 6.2 FASE 1: Preparación del Área de Secado

> [!example] **📍 PASO 1.1 — Selección del Lugar**
> 
> **Busca un lugar que tenga:**
> 
> |Criterio|Por qué importa|Cómo verificar|
> |---|---|---|
> |☀️ Sol directo 6+ horas|Máxima evaporación|Observar sombras durante el día|
> |💨 Buena ventilación|El viento retira humedad|Sentir brisa constante|
> |🏔️ Ligeramente elevado|Evita encharcamiento|El agua no se acumula ahí|
> |🚫 Lejos de árboles|Sin sombra, sin pájaros|10+ metros de cualquier árbol|
> |🏠 Cerca de refugio|Para emergencia de lluvia|Techo o bodega a menos de 50 metros|
> 
> **Lugares ideales en orden de preferencia:**
> 
> 1. Era de cemento construida para esto
> 2. Techo plano de cemento (terraza)
> 3. Patio de tierra apisonada + lona
> 4. Techo de zinc (cuidado: muy caliente)
> 5. Rocas planas grandes
> 6. Suelo elevado con lona

> [!warning] **⚠️ LUGARES A EVITAR**
> 
> - ❌ Bajo árboles (sombra, pájaros, hojas cayendo)
> - ❌ Cerca de corrales (contaminación, moscas)
> - ❌ Zonas bajas donde se acumula agua
> - ❌ Junto a caminos polvorientos (contaminación)
> - ❌ Donde duermen animales domésticos

> [!example] **📍 PASO 1.2 — Preparación de la Superficie**
> 
> **Si usas ERA DE CEMENTO:**
> 
> 1. Barrer completamente (sin residuos de cosecha anterior)
> 2. Lavar con agua si hay manchas de grasa o moho
> 3. Dejar secar completamente (mínimo 2 horas de sol)
> 4. Verificar que no haya grietas donde se acumule humedad
> 
> **Si usas LONA/PLÁSTICO:**
> 
> 1. Extender sobre superficie plana y limpia
> 2. Fijar esquinas con piedras o estacas
> 3. Verificar que no haya agujeros
> 4. Crear ligera pendiente hacia un lado (para drenar si llueve)
> 5. **Lona negra:** Mejor absorción de calor, secado más rápido
> 6. **Lona clara:** Menos calor, mejor para granos delicados
> 
> **Si usas PISO DE TIERRA:**
> 
> 1. Apisonar bien la tierra
> 2. Barrer hasta que no suelte polvo
> 3. **OBLIGATORIO:** Colocar lona encima (el grano NO debe tocar tierra)

 

```
┌─────────────────────────────────────────────────────────────────┐
│           🏗️ CONSTRUCCIÓN BÁSICA DE ERA DE SECADO              │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   Vista superior (4m x 6m recomendado para familia):            │
│                                                                  │
│   ┌──────────────────────────────────────────────────────────┐  │
│   │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  │
│   │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  │
│   │░░░░░░░░░░ SUPERFICIE DE SECADO ░░░░░░░░░░░░░░░░░░░░░░░░│  │
│   │░░░░░░░░░░    (cemento liso)    ░░░░░░░░░░░░░░░░░░░░░░░░│  │
│   │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  │
│   │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  │
│   └──────────────────────────────────────────────────────────┘  │
│         ↓ ligera pendiente (1-2%) hacia el borde               │
│   ════════════════════════════════════════════════════════════  │
│         Canal de drenaje (si llueve)                            │
│                                                                  │
│   Vista lateral:                                                 │
│                          ☀️                                      │
│                           ↓                                      │
│   ╔══════════════════════════════════════════════╗              │
│   ║         Superficie lisa de cemento          ║              │
│   ╠══════════════════════════════════════════════╣← 5-8 cm     │
│   ║      Base de piedra/cascajo compactado      ║              │
│   ╚══════════════════════════════════════════════╝              │
│   ════════════════════════════════════════════════              │
│            Tierra apisonada                                      │
│                                                                  │
│   Borde elevado (5 cm) para contener granos:                    │
│                                                                  │
│   ▓▓│                                        │▓▓                │
│   ▓▓│   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   │▓▓                │
│   ▓▓│   ░░░░░  GRANOS EN CAPA FINA  ░░░░░   │▓▓                │
│   ▓▓│   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   │▓▓                │
│   ▓▓└────────────────────────────────────────┘▓▓                │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

### 6.3 FASE 2: Tendido de los Granos

> [!danger] **⚠️ REGLA CRÍTICA: ESPESOR DE CAPA**
> 
> |Espesor|Resultado|
> |---|---|
> |**2-3 cm**|✅ Óptimo. Secado uniforme y rápido|
> |**5-7 cm**|✅ Aceptable. Requiere volteo frecuente|
> |**10+ cm**|❌ Superficie seca, fondo húmedo. HONGOS|
> |**15+ cm**|❌ El grano se CALIENTA. Pérdida garantizada|
> 
> **Más vale tender poco y repetir, que tender mucho y perder.**

> [!example] **📍 PASO 2.1 — Cálculo de Espacio Necesario**
> 
> **Regla práctica:** 1 metro cuadrado por cada 10 kg de grano (capa de 3-5 cm)
> 
> |Cantidad de grano|Área mínima necesaria|
> |---|---|
> |10 kg|1 m²|
> |50 kg|5 m²|
> |100 kg|10 m²|
> |500 kg|50 m² (era grande)|
> |1 tonelada|100 m² (era comunal)|
> 
> **Si no tienes suficiente espacio:** Seca en tandas. Primero un lote, guárdalo ya seco, luego el siguiente.

> [!example] **📍 PASO 2.2 — Procedimiento de Tendido**
> 
> 1. **Espera el momento correcto:**
>     - Después de que el rocío se evapore (mínimo 2 horas después del amanecer)
>     - Cuando la superficie de secado esté caliente al tacto
> 2. **Vierte los granos gradualmente:**
>     - No tires todo de golpe
>     - Vierte en un extremo y extiende hacia el otro
> 3. **Extiende con rastrillo o tabla:**
>     - Movimientos suaves para no dañar granos
>     - Busca espesor uniforme en toda el área
> 4. **Verifica el espesor:**
>     - Usa una regla, palo o los dedos (3 dedos ≈ 5 cm)
>     - Si hay zonas más gruesas, redistribuye
> 5. **Marca los lotes:**
>     - Si secas diferentes granos o fechas, sepáralos con líneas de piedras
>     - Anota en un papel qué está en cada zona

 

```
┌─────────────────────────────────────────────────────────────────┐
│              📏 VERIFICACIÓN DE ESPESOR CORRECTO                │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   ❌ INCORRECTO - Muy grueso:                                   │
│   ┌──────────────────────────────────────┐                      │
│   │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│ ← 15 cm              │
│   │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│   (MALO)             │
│   │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│                      │
│   └══════════════════════════════════════┘                      │
│                                                                  │
│   ✅ CORRECTO - Capa fina:                                      │
│   ┌──────────────────────────────────────┐                      │
│   │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│ ← 3-5 cm            │
│   └══════════════════════════════════════┘   (BUENO)            │
│                                                                  │
│   Medición con la mano:                                         │
│                                                                  │
│        ┌───┐                                                    │
│        │ 👆│ ← Un dedo = ~2 cm                                  │
│        ├───┤                                                    │
│        │👆👆│ ← Dos dedos = ~4 cm                               │
│        ├───┤                                                    │
│        │👆👆👆│ ← Tres dedos = ~6 cm (máximo)                    │
│        └───┘                                                    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

### 6.4 FASE 3: Volteo y Manejo Durante el Día

> [!success] **🔄 PROTOCOLO DE VOLTEO — La Clave del Éxito**
> 
> El volteo es lo que garantiza secado UNIFORME. Sin volteo, solo seca la capa superior.
> 
> **Frecuencia de volteo:**
> 
> |Condición|Frecuencia|Razón|
> |---|---|---|
> |Día soleado, caliente (>30°C)|Cada 1-2 horas|Secado rápido, evitar sobrecalentamiento|
> |Día nublado parcial|Cada 2-3 horas|Aprovechar cada rayo de sol|
> |Día ventoso|Cada 2 horas|El viento seca rápido pero desigual|
> |Primeros 2 días (muy húmedo)|Cada 1 hora|El grano tiene mucha agua que perder|
> |Últimos días (casi seco)|Cada 3 horas|Ya hay poca humedad que mover|

> [!example] **📍 TÉCNICA CORRECTA DE VOLTEO**
> 
> **Herramientas:** Rastrillo de madera, palo con tabla, o tus pies (descalzo/con sandalias limpias)
> 
> **Movimiento correcto:**
> 
>  
> 
> ```
>     ANTES DEL VOLTEO:           DESPUÉS DEL VOLTEO:
>     
>     ░░░░░░░░░░░░░░░             ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
>     ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓    →→→     ░░░░░░░░░░░░░░░
>     ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓             ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
>     
>     ░ = Grano de arriba (seco)
>     ▓ = Grano de abajo (húmedo)
>     
>     El objetivo es intercambiar posiciones.
> ```
> 
> **Pasos:**
> 
> 1. **Empieza por un extremo** de la era
> 2. **Arrastra suavemente** con el rastrillo, volteando el grano
> 3. **Mueve en línea recta** hacia el otro extremo
> 4. **Incluye los bordes** — el grano del borde a menudo se olvida
> 5. **Trae grano del centro a los bordes** y viceversa
> 6. **No arrastres con fuerza** — puedes dañar los granos

> [!warning] **⚠️ ERRORES COMUNES DE VOLTEO**
> 
> |Error|Consecuencia|Corrección|
> |---|---|---|
> |Solo "peinar" la superficie|El grano de abajo no se expone|Voltear profundamente, hasta el fondo|
> |Olvidar los bordes|Bordes húmedos contaminan todo|Incluir bordes en cada volteo|
> |Voltear muy fuerte|Granos se rompen, pierden valor|Movimientos suaves|
> |No voltear por horas|Superficie sobre-seca, fondo húmedo|Poner alarma/recordatorio|
> |Voltear grano mojado por rocío|Extiende la humedad|Esperar 1-2 horas de sol primero|

> [!tip] **💡 TRUCO DEL CAMINO EN ZIGZAG**
> 
> Para asegurar volteo completo, camina en zigzag sobre el grano:
> 
>  
> 
> ```
>   ┌─────────────────────────────────────┐
>   │  ╭──→ ──→ ──→ ──→ ──╮              │
>   │  │                   │              │
>   │  ╰──← ──← ──← ──← ──╯              │
>   │  ╭──→ ──→ ──→ ──→ ──╮              │
>   │  │                   │              │
>   │  ╰──← ──← ──← ──← ──╯              │
>   │  START              END             │
>   └─────────────────────────────────────┘
>   
>   Cada pasada: voltea con rastrillo frente a ti
>   mientras avanzas.
> ```

---

### 6.5 FASE 4: Protección Nocturna

> [!danger] **🌙 REGLA ABSOLUTA: NUNCA DEJES GRANO EXPUESTO DE NOCHE**
> 
> Durante la noche ocurre:
> 
> - **Rocío:** Humedad del aire se condensa sobre el grano
> - **Enfriamiento:** El grano frío absorbe más humedad
> - **Roedores:** Ratas y ratones salen de noche
> - **Lluvia inesperada:** Puede llover sin aviso
> 
> **Una sola noche de rocío puede agregar 3-5% de humedad y arruinar días de trabajo.**

> [!example] **📍 PROCEDIMIENTO DE PROTECCIÓN NOCTURNA**
> 
> **Cuándo empezar:** 2 horas antes del atardecer (cuando el sol baja)
> 
> **Opción A — Cubrir en el lugar (era con techo cercano):**
> 
> 1. **Amontonar el grano** en el centro de la era
>     - Formar un montículo alargado, no una pila alta
>     - Altura máxima: 30-40 cm
> 2. **Cubrir con lona impermeable:**
>     - La lona debe sobresalir 30+ cm por todos los lados
>     - Fijar bordes con piedras pesadas
>     - **Dejar pequeñas aberturas en las esquinas** para ventilación
> 3. **Verificar sellado:**
>     - Caminar alrededor verificando que no hay huecos
>     - El viento no debe poder levantar la lona
> 
>  
> 
> ```
>     VISTA LATERAL DEL AMONTONAMIENTO NOCTURNO:
>     
>          ╔════════════════════════════╗  ← Lona
>          ║    ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓   ║
>          ║  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  ║
>          ║▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓║ ← Grano en montículo
>     ═════╩════════════════════════════╩═════
>              Piedras fijando bordes
> ```
> 
> **Opción B — Mover bajo techo (recomendado si hay estructura):**
> 
> 4. Recoger grano en costales, baldes o carretilla
> 5. Mover a bodega, corredor, o cualquier techo
> 6. Extender en el piso (puede ser capa más gruesa por una noche)
> 7. No es necesario cubrir si hay techo y paredes

> [!warning] **⚠️ SOBRE EL "CALENTAMIENTO" NOCTURNO**
> 
> Si el grano está MUY húmedo (>20%) y lo amontonas:
> 
> - El montículo puede CALENTARSE durante la noche
> - Esto es señal de grano demasiado húmedo
> - **Solución:** Hacer montículos más pequeños y bajos
> - O no amontonar tanto y cubrir en capa más extendida

---

### 6.6 FASE 5: Evaluación y Decisión Final

> [!success] **✅ PROTOCOLO DE PRUEBA FINAL**
> 
> **Cuándo probar:** Después de 3+ días de secado, cuando creas que está listo.
> 
> **Cómo probar:**
> 
> 1. **Espera 2-3 horas después del amanecer** (que el grano se caliente)
>     
> 2. **Toma muestras de 5 lugares diferentes:**
>     
>     - Centro del área de secado
>     - Cada una de las 4 esquinas
>     - Superficie Y fondo del montículo
> 3. **Realiza AMBAS pruebas:**
>     
>     - Prueba de mordida → Todos los granos deben "quebrar"
>     - Prueba de sal → La sal debe permanecer suelta
> 4. **Criterio de decisión:**
>     


```mermaid
flowchart TD
    START["🧪 Realizar pruebas<br>de humedad"] --> MORDIDA{"🦷 Prueba de mordida:<br>¿Se quiebra limpio?"}
    
    MORDIDA -->|"Sí, todos<br>los granos"| SAL{"🧂 Prueba de sal:<br>¿Sal permanece suelta?"}
    MORDIDA -->|"Algunos sí,<br>algunos no"| PARCIAL["⚠️ SECADO DESIGUAL"]
    MORDIDA -->|"No, se<br>aplastan"| HUMEDO["❌ AÚN HÚMEDO"]
    
    SAL -->|"Sí"| LISTO["✅ ¡LISTO PARA ALMACENAR!"]
    SAL -->|"No, sal<br>apelmazada"| CASI["⚠️ CASI LISTO"]
    
    PARCIAL --> MAS1["🔄 Mezclar bien el lote<br>y secar 1 día más"]
    HUMEDO --> MAS2["🔄 Continuar secado<br>mínimo 2 días más"]
    CASI --> MAS3["🔄 Secar medio día más<br>y repetir prueba"]
    
    LISTO --> GUARDAR["📦 Proceder a<br>[[NPE-6.9.5]] Llenado"]
    
    MAS1 --> START
    MAS2 --> START
    MAS3 --> START
    
    style LISTO fill:#c8e6c9,stroke:#2e7d32
    style HUMEDO fill:#ffcdd2,stroke:#c62828
    style PARCIAL fill:#fff3e0,stroke:#f57c00
    style CASI fill:#fff9c4,stroke:#f9a825
```

> [!tip] **💡 INDICADORES DE SECADO COMPLETO**
> 
> |Indicador|Grano húmedo|Grano seco|
> |---|---|---|
> |**Peso**|Pesado|Notablemente más liviano|
> |**Color**|Brillante, vivo|Mate, opaco|
> |**Sonido al agitar**|Sordo, apagado|Claro, como piedritas|
> |**Sensación en mano**|Fresco, algo pegajoso|Seco, fluye libremente|
> |**Mordida**|Se aplasta/deforma|Se quiebra limpio|
> |**Olor**|Húmedo, terroso|Neutro, seco|

---

## 7. Métodos Alternativos por Clima

### 7.1 Sierra Seca (2000-3500 msnm, Estación Seca)

> [!success] **🏔️ CONDICIONES FAVORABLES — Método Estándar**
> 
> Esta es la zona más fácil para secar granos:
> 
> - Baja humedad relativa (40-60%)
> - Sol intenso por altitud
> - Noches frías pero secas
> - Vientos secos frecuentes
> 
> **Usar el método estándar descrito en la sección anterior.**
> 
> **Tiempo típico:** 3-5 días para la mayoría de granos.
> 
> **Precaución especial:** El sol de altura puede "quemar" el grano si está muy delgada la capa. Voltear más frecuente en días muy soleados.

### 7.2 Sierra Húmeda / Época de Lluvias

> [!warning] **🌧️ CONDICIONES DESAFIANTES**
> 
> Durante la época de lluvias en la Sierra:
> 
> - Humedad relativa 70-90%
> - Lluvias impredecibles
> - Poco sol directo
> - El grano puede RE-ABSORBER humedad
> 
> **Adaptaciones necesarias:**

> [!example] **📍 MÉTODO PARA SIERRA HÚMEDA**
> 
> **Estrategia: Secado intermitente + protección agresiva**
> 
> 1. **Aprovecha cada momento de sol:**
>     
>     - Ten todo listo para extender inmediatamente cuando salga el sol
>     - Incluso 2-3 horas de sol directo ayudan
> 2. **Protección constante:**
>     
>     - Ten lona lista para cubrir en SEGUNDOS
>     - Una persona debe vigilar el cielo constantemente
>     - Si ves nubes oscuras acercándose: cubrir inmediatamente
> 3. **Secado bajo techo transparente:**
>     
>     - Si tienes plástico transparente, construye "invernadero"
>     - El calor se concentra y la lluvia no entra
>     
>      
>     
>     ```
>         ┌─────── Plástico transparente ───────┐
>         │         ╱                   ╲        │
>         │        ╱                     ╲       │
>         │       ╱   ☀️ CALOR ATRAPADO   ╲      │
>         │      ╱                         ╲     │
>         │     ╱                           ╲    │
>         │────/───────────────────────────────\─│
>         │   ░░░░░░ GRANOS ░░░░░░░░░░░░░░░░░   │
>         └─────────────────────────────────────┘
>                Aberturas laterales para ventilación
>     ```
>     
> 4. **Capas MUY finas:**
>     
>     - Máximo 2-3 cm de espesor
>     - Mejor secar en varias tandas
> 5. **Secado nocturno con fuego indirecto:**
>     
>     - Ver sección [[#7.4 Secado con Calor de Fuego]]
> 
> **Tiempo típico:** 7-12 días (el doble o triple de lo normal)

### 7.3 Costa y Amazonía (Clima Tropical Húmedo)

> [!danger] **🌴 CONDICIONES MUY DIFÍCILES — Requiere métodos especiales**
> 
> El secado en clima tropical húmedo es el desafío MÁS GRANDE:
> 
> - Humedad relativa 80-95%
> - El grano puede ABSORBER humedad del aire incluso bajo sol
> - Noches muy húmedas (rocío abundante)
> - Lluvias frecuentes e impredecibles
> 
> **En estas zonas, el secado solar convencional PUEDE NO SER SUFICIENTE.**

> [!example] **📍 MÉTODO PARA TRÓPICO HÚMEDO**
> 
> **Estrategia: Secado combinado (solar + calor artificial)**
> 
> **FASE DIURNA (6:00 AM - 4:00 PM):**
> 
> 1. Secado solar normal pero con capas ULTRA finas (2 cm máximo)
> 2. Volteo cada HORA
> 3. Usar lona NEGRA para máximo calor
> 4. Vigilancia constante del clima
> 
> **FASE NOCTURNA (4:00 PM - 6:00 AM):**
> 
> 1. **NO DEJAR AFUERA NUNCA**
> 2. Mover a estructura con calor artificial
> 3. Ver [[#7.4 Secado con Calor de Fuego]]
> 
> **VERIFICACIÓN ESPECIAL:**
> 
> - Probar humedad CADA DÍA
> - Comparar peso del lote diariamente (debe bajar)
> - Si el peso no baja o sube: el grano está absorbiendo humedad
> 
> **Tiempo típico:** 10-21 días con método combinado

### 7.4 Secado con Calor de Fuego (Método de Emergencia/Complementario)

> [!warning] **🔥 PRECAUCIONES CRÍTICAS**
> 
> El secado con calor de fuego:
> 
> - **NUNCA debe ser con fuego directo** (quema el grano)
> - **NUNCA con humo tocando el grano** (contamina, mal sabor)
> - La temperatura del grano **NO debe superar 45°C** (mata el embrión para siembra)
> - Es un método COMPLEMENTARIO, no sustituto del sol

> [!example] **📍 CONSTRUCCIÓN DE SECADOR CON FUEGO INDIRECTO**
> 
> **Principio:** El fuego calienta aire, el aire caliente pasa por el grano, el grano suelta humedad.
> 
> **Diseño simple (tipo "horno" de secado):**
> 
>  
> 
> ```
>   VISTA LATERAL:
>   
>        Chimenea de salida
>            ╔═══╗     → Humo y vapor salen
>            ║   ║
>   ┌────────╨───╨────────┐
>   │  ░░░░░░░░░░░░░░░░   │ ← Capa de granos sobre rejilla
>   │  ════════════════   │ ← Rejilla de madera/caña
>   │                     │
>   │   ↑ Aire caliente   │ ← Cámara de aire caliente
>   │         ↑           │
>   ├─────────────────────┤ ← Pared divisoria (barro/ladrillo)
>   │                     │
>   │    🔥 FUEGO 🔥      │ ← Fogón separado
>   │                     │
>   └─────────────────────┘
>   
>   El fuego NUNCA toca el grano.
>   Solo el CALOR sube a través de la pared.
> ```
> 
> **Construcción rápida (para emergencia):**
> 
> 1. Excavar hoyo poco profundo para fogón
> 2. Cubrir con lámina de metal o piedras planas
> 3. Encima de la lámina, colocar capa de arena o tierra (aislante)
> 4. Sobre esto, colocar una rejilla de palos
> 5. Sobre la rejilla, extender el grano en capa fina
> 
>  
> 
> ```
>   ░░░░░░░░░░ Granos (5 cm)
>   ══════════ Rejilla de palos
>   ▒▒▒▒▒▒▒▒▒▒ Arena/tierra (5 cm)
>   ▓▓▓▓▓▓▓▓▓▓ Lámina de metal
>   ╔════════╗
>   ║ FUEGO  ║ Hoyo con fuego bajo
>   ╚════════╝
> ```

> [!danger] **⚠️ CONTROL DE TEMPERATURA**
> 
> |Cómo verificar|Qué significa|
> |---|---|
> |Puedes mantener la mano sobre el grano 10 segundos|✅ Temperatura correcta (~40°C)|
> |Te quema en menos de 5 segundos|❌ MUY CALIENTE — bajar fuego|
> |No sientes calor|❌ Muy frío — no está secando|
> 
> **El grano nunca debe estar "caliente al tacto"** — solo tibio.

---

## 8. Secado de Granos Específicos

### 8.1 Tabla Comparativa de Granos

> [!info] **📊 CARACTERÍSTICAS DE SECADO POR TIPO DE GRANO**
> 
> |Grano|Humedad cosecha|Humedad objetivo|Dificultad|Tiempo típico|Notas especiales|
> |---|---|---|---|---|---|
> |**Maíz (mazorca)**|25-35%|12-13%|Media|5-10 días|Secar con tusa primero|
> |**Maíz (desgranado)**|20-28%|12-13%|Fácil|3-5 días|Más rápido pero más trabajo|
> |**Fréjol**|18-25%|12-14%|Fácil|3-5 días|Evitar sol directo muy fuerte|
> |**Haba**|20-28%|12-14%|Media|4-6 días|Grano grande, seca más lento|
> |**Arveja**|18-22%|12-14%|Fácil|2-4 días|Delicada, no sobrecalentar|
> |**Lenteja**|16-20%|11-13%|Fácil|2-3 días|Muy pequeña, capa muy fina|
> |**Quinua**|15-20%|10-12%|Fácil|2-3 días|Voltear con cuidado (liviana)|
> |**Trigo**|18-22%|12-13%|Fácil|2-4 días|Tolera bien el sol|
> |**Cebada**|18-22%|12-13%|Fácil|2-4 días|Similar al trigo|
> |**Arroz (cáscara)**|22-28%|12-14%|Media-Difícil|4-7 días|Cáscara retiene humedad|
> |**Amaranto**|15-18%|10-12%|Difícil|2-3 días|Muy liviano, vuela con viento|

### 8.2 Maíz — El Grano Principal

> [!example]- **🌽 SECADO DE MAÍZ — Procedimiento Detallado** _(Click para expandir)_
> 
> **OPCIÓN A: Secado en Mazorca (Tradicional)**
> 
> _Ventajas:_ Menos trabajo inicial, la tusa protege el grano, tradición probada.  
> _Desventajas:_ Más lento, ocupa más espacio, requiere desgranado posterior.
> 
> **Procedimiento:**
> 
> 1. **Deshoje:** Retirar las hojas externas (pueden usarse para artesanía o alimento animal)
> 2. **Trenzado/Atado:** Atar mazorcas de a 2-4 por las tusas
> 3. **Colgar en lugar ventilado:**
>     - Bajo alero de casa
>     - En estructura tipo "troja"
>     - En cuerdas entre postes
> 4. **Tiempo:** 2-4 semanas hasta que la tusa esté completamente seca y quebradiza
> 5. **Desgranar** solo cuando vaya a usarse o almacenarse
> 
>  
> 
> ```
>   TROJA TRADICIONAL:
>   
>        ╔═══════════════════════════╗
>        ║      TECHO DE PAJA       ║
>        ╠═══════════════════════════╣
>        ║  🌽  🌽  🌽  🌽  🌽  🌽   ║ ← Mazorcas colgando
>        ║  🌽  🌽  🌽  🌽  🌽  🌽   ║
>        ║   │   │   │   │   │   │   ║ ← Cuerdas
>        ║ ══╪═══╪═══╪═══╪═══╪═══╪══ ║ ← Varas horizontales
>        ║         ABIERTO           ║ ← Ventilación
>        ║         A LOS            ║
>        ║         LADOS            ║
>        ╚═══════════════════════════╝
> ```
> 
> **OPCIÓN B: Secado Desgranado (Más Rápido)**
> 
> _Ventajas:_ Secado 2-3 veces más rápido, menos espacio, listo para almacenar.  
> _Desventajas:_ Más trabajo inicial (desgranar húmedo es difícil).
> 
> **Procedimiento:**
> 
> 6. **Desgranar:** Frotar mazorcas entre sí o contra superficie rugosa
>     - El maíz húmedo es difícil de desgranar — tener paciencia
>     - No usar desgranador metálico que dañe los granos
> 7. **Aventar:** Eliminar tusas, hojas, granos dañados
> 8. **Secar en era:** Seguir método estándar (capa fina, volteo)
> 9. **Tiempo:** 3-5 días en condiciones favorables
> 
> **Prueba específica para maíz:**
> 
> - El grano seco debe "sonar hueco" al golpearlo
> - Al morderlo debe quebrarse, no aplastarse
> - El embrión (puntita) debe estar duro, no chicloso

### 8.3 Fréjol y Leguminosas

> [!example]- **🫘 SECADO DE FRÉJOL — Procedimiento Detallado** _(Click para expandir)_
> 
> **Consideraciones especiales:**
> 
> - Las leguminosas son MÁS SENSIBLES al sol intenso
> - El exceso de calor puede "cocinar" el grano y hacerlo inviable para siembra
> - La vaina puede secarse antes que el grano interior
> 
> **OPCIÓN A: Secado en Vaina (Si cosechaste plantas enteras)**
> 
> 1. **Colgar plantas enteras** en lugar ventilado
> 2. **Esperar 1-2 semanas** hasta que vainas estén secas y quebradizas
> 3. **Trillar:** Golpear suavemente para liberar granos
> 4. **Aventar:** Separar granos de residuos
> 5. **Secado final en era:** 1-2 días adicionales para verificar
> 
> **OPCIÓN B: Secado de Grano Suelto**
> 
> 6. **Capa fina:** Máximo 3-4 cm
> 7. **Sol moderado:** Si el sol es muy intenso, usar lona clara o malla de sombra
> 8. **Volteo frecuente:** Cada 2 horas
> 9. **Tiempo:** 3-5 días
> 
> **Prueba específica para fréjol:**
> 
> - El grano seco "salta" al morderlo con fuerza
> - No debe haber zona blanda en el centro
> - La cáscara no debe desprenderse fácilmente

### 8.4 Quinua y Granos Pequeños

> [!example]- **🌾 SECADO DE QUINUA/AMARANTO — Procedimiento Detallado** _(Click para expandir)_
> 
> **Desafío principal:** Son MUY LIVIANOS — el viento los vuela
> 
> **Procedimiento adaptado:**
> 
> 1. **Ubicación protegida del viento:**
>     
>     - Contra una pared
>     - En un patio cerrado
>     - O usar bordes altos en la era
> 2. **Capa muy fina:** Máximo 2 cm
>     
> 3. **Volteo con herramienta suave:**
>     
>     - Escoba de paja
>     - Rama con hojas
>     - Movimientos suaves
> 4. **Tiempo:** 2-3 días (secan rápido por tamaño pequeño)
>     
> 
> **Prueba específica:**
> 
> - Apretar un puñado: debe fluir libremente
> - Morder varios granos: deben crujir
> - No deben pegarse entre sí
> 
> **Precaución para quinua:**
> 
> - Si aún tiene saponina (amargo), el lavado la humedece — secar desde cero
> - La quinua lavada tarda más en secar que la quinua cosechada

### 8.5 Arroz con Cáscara

> [!example]- **🍚 SECADO DE ARROZ — Procedimiento Detallado** _(Click para expandir)_
> 
> **Desafío principal:** La cáscara retiene humedad. El arroz parece seco por fuera pero está húmedo por dentro.
> 
> **Procedimiento:**
> 
> 1. **Capa fina:** Máximo 3-4 cm
>     
> 2. **Exposición prolongada:** El arroz necesita más días
>     
>     - No te confíes si la cáscara se ve seca
>     - El grano interior puede tener 18% aunque la cáscara tenga 12%
> 3. **Volteo frecuente:** Cada 1-2 horas
>     
> 4. **Tiempo:** 5-7 días en buenas condiciones
>     
> 5. **Prueba doble:**
>     
>     - Prueba externa: Cáscara cruje, grano suena
>     - Prueba interna: **Descascarar algunos granos y morderlos**
>         - Si el grano blanco interior se quiebra: ✅ Listo
>         - Si el grano interior está chicloso: ❌ Seguir secando
> 
> **En zonas arroceras (Costa):**
> 
> - Probablemente necesites método combinado (solar + fuego)
> - El arroz de Costa es el más difícil de secar correctamente
> - Considerar secado en tandas pequeñas

---

## 9. Protección Durante el Proceso

### 9.1 Protección Contra Lluvia

> [!danger] **🌧️ LA LLUVIA ES TU PEOR ENEMIGO**
> 
> **5 minutos de lluvia pueden arruinar 5 días de trabajo.**
> 
> El grano mojado por lluvia:
> 
> - Absorbe humedad RÁPIDAMENTE
> - Puede empezar a germinar (brote visible en 24-48 hrs)
> - Los granos se hinchan y la cáscara puede rajarse
> - Si no se seca inmediatamente: hongos garantizados

> [!example] **📍 PROTOCOLO DE EMERGENCIA CONTRA LLUVIA**
> 
> **PREPARACIÓN (antes de que llueva):**
> 
> 1. SIEMPRE ten lona/plástico listo junto al área de secado
> 2. Ten piedras pesadas listas para fijar la lona
> 3. Designa una persona para vigilar el cielo
> 4. Conoce los signos de lluvia inminente:
>     - Nubes oscuras acercándose
>     - Viento que cambia de dirección
>     - Bajada repentina de temperatura
>     - Olor a "tierra mojada" en el aire
> 
> **ACCIÓN INMEDIATA (si empieza a llover):**
> 
> 
> 
> ```mermaid
> flowchart TD
>     START["🌧️ ¡Empieza a llover!"] --> A{"¿Cuánto grano<br>hay expuesto?"}
>     
>     A -->|"Poco<br>(<50 kg)"| B["Recoger rápido<br>en costales/baldes"]
>     A -->|"Mucho<br>(>50 kg)"| C["Cubrir con lona<br>inmediatamente"]
>     
>     B --> D["Meter bajo<br>techo"]
>     C --> E["Amontonar hacia<br>centro mientras cubres"]
>     
>     E --> F{"¿La lluvia<br>durará mucho?"}
>     F -->|"Sí"| G["Después de cubrir,<br>mover bajo techo"]
>     F -->|"No, solo<br>aguacero"| H["Esperar cubierto<br>hasta que pare"]
>     
>     D --> I["Al día siguiente:<br>Extender y secar desde cero"]
>     G --> I
>     H --> J["Cuando pare:<br>Quitar lona, verificar, continuar"]
>     
>     style START fill:#bbdefb,stroke:#1976d2
>     style B fill:#c8e6c9,stroke:#388e3c
>     style C fill:#fff3e0,stroke:#f57c00
> ```
> 
> **DESPUÉS DE LA LLUVIA:**
> 
> |Situación|Acción|
> |---|---|
> |Grano cubierto a tiempo, no se mojó|Continuar secado normal|
> |Grano se mojó superficialmente|Extender inmediatamente, secar desde cero, agregar 2-3 días|
> |Grano empapado|Extender en capa ultra-fina, voltear cada hora, puede que esté perdido|
> |Grano estuvo bajo lluvia >1 hora|Probablemente perdido. Observar 24 hrs por germinación|

### 9.2 Protección Contra Aves

> [!warning] **🐦 LAS AVES SON LADRONES PERSISTENTES**
> 
> Gorriones, palomas, gallinas, y otras aves pueden consumir cantidades significativas de grano expuesto.

> [!example] **📍 MÉTODOS DE PROTECCIÓN CONTRA AVES**
> 
> |Método|Efectividad|Costo|Notas|
> |---|---|---|---|
> |**Presencia humana constante**|⭐⭐⭐⭐⭐|Gratis|El mejor método pero requiere dedicación|
> |**Espantapájaros**|⭐⭐|Bajo|Las aves se acostumbran en 2-3 días|
> |**Cintas/tiras brillantes**|⭐⭐⭐|Bajo|Papel aluminio o plástico brillante en cuerdas|
> |**CDs colgantes**|⭐⭐⭐|Bajo|Los reflejos asustan temporalmente|
> |**Red sobre el área**|⭐⭐⭐⭐⭐|Medio-Alto|Solución definitiva si tienes red|
> |**Perro entrenado**|⭐⭐⭐⭐|Gratis|Excelente si el perro entiende su trabajo|
> |**Cambiar espantapájaros diario**|⭐⭐⭐|Bajo|Moverlo o cambiar ropa confunde a las aves|
> 
> **Técnica del "vigilante con onda":**
> 
> - Una persona cerca con una honda/resortera
> - No necesita matar pájaros, solo lanzar piedras cerca
> - Las aves aprenden que esa zona es peligrosa

### 9.3 Protección Contra Roedores

> [!danger] **🐀 LOS ROEDORES ATACAN DE NOCHE**
> 
> Ratas y ratones pueden:
> 
> - Consumir grandes cantidades de grano
> - Contaminar con orina y heces
> - Atraer serpientes al área

> [!example] **📍 PREVENCIÓN DE ROEDORES**
> 
> 1. **Nunca dejar grano accesible de noche:**
>     
>     - Cubrir completamente con lona
>     - O mover a contenedores cerrados
>     - O mover a cuarto sin acceso de roedores
> 2. **Mantener área limpia:**
>     
>     - Sin grano derramado alrededor
>     - Sin escondites (tablas sueltas, materiales apilados)
>     - Hierba corta alrededor del área
> 3. **Gatos:** Un gato cazador es la mejor defensa
>     
> 4. **Trampas:** Colocar alrededor del área de secado
>     
> 5. **Superficie elevada:** Si es posible, secar sobre plataforma elevada
>     

### 9.4 Protección Contra Insectos

> [!warning] **🪲 LOS GORGOJOS ATACAN GRANO SEMI-SECO**
> 
> El grano en proceso de secado (14-18% humedad) es IDEAL para que los gorgojos pongan huevos.

> [!example] **📍 PREVENCIÓN DE INFESTACIÓN DURANTE SECADO**
> 
> 1. **Secar COMPLETAMENTE antes de almacenar:**
>     - Los gorgojos prefieren grano semi-húmedo
>     - Grano bien seco (<12%) tiene menos actividad
> 2. **No mezclar grano viejo con nuevo:**
>     - El grano viejo puede tener huevos invisibles
>     - Contaminarán el grano fresco
> 3. **Inspección visual frecuente:**
>     - Buscar gorgojos pequeños caminando
>     - Buscar agujeros en los granos
>     - Si ves uno, hay cientos ocultos
> 4. **Tratamiento preventivo:**
>     - Ver [[NPE-6.9.5]] para tratamientos post-secado
>     - NO aplicar ningún tratamiento mientras el grano está húmedo

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO #3** _(Click para expandir)_
> 
> **Escena:** Vista aérea de una era de secado andina tradicional, con persona volteando maíz con rastrillo de madera, montañas al fondo.  
> **Estilo:** Ilustración realista, colores cálidos de atardecer andino.  
> **Elementos clave:**
> 
> - Era de cemento rectangular con granos dorados extendidos
> - Persona con sombrero tradicional trabajando
> - Rastrillo de madera largo
> - Sol bajando hacia las montañas
> - Lona enrollada a un lado (lista para cubrir)
> - Casa tradicional cerca con techo de teja  
>     ** o en imagen:** Ninguno  
>     **Proporción:** 16:9

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO #4** _(Click para expandir)_
> 
> **Escena:** Diagrama de corte transversal mostrando secador con fuego indirecto, con flechas indicando flujo de calor.  
> **Estilo:** Diagrama técnico-educativo, estilo manual de supervivencia.  
> **Elementos clave:**
> 
> - Fogón en la parte inferior
> - Pared/lámina separadora
> - Cámara de aire caliente
> - Rejilla de madera con granos encima
> - Flechas rojas mostrando subida del calor
> - Flechas azules mostrando salida del vapor
> - Chimenea de escape  
>     ** o en imagen:** "Fuego", "Aire caliente", "Granos", "Vapor sale", "NUNCA contacto directo"  
>     **Proporción:** 4:3

---
## 10. Troubleshooting Completo

### 10.1 Diagrama de Diagnóstico General


```mermaid
flowchart TD
    START["🔍 PROBLEMA<br>DETECTADO"] --> CAT{"¿Qué tipo de<br>problema?"}
    
    CAT -->|"El grano no<br>seca"| A["[[#10.2 Problemas de<br>Velocidad de Secado]]"]
    CAT -->|"El grano se<br>dañó"| B["[[#10.3 Problemas de<br>Daño al Grano]]"]
    CAT -->|"Apareció moho<br>u hongos"| C["[[#10.4 Problemas de<br>Contaminación]]"]
    CAT -->|"Secado<br>desigual"| D["[[#10.5 Problemas de<br>Uniformidad]]"]
    CAT -->|"Plagas durante<br>secado"| E["[[#10.6 Problemas de<br>Plagas]]"]
    CAT -->|"Clima<br>adverso"| F["[[#10.7 Problemas<br>Climáticos]]"]
    
    style START fill:#ffcdd2,stroke:#c62828
    style A fill:#fff3e0,stroke:#f57c00
    style B fill:#fff3e0,stroke:#f57c00
    style C fill:#ffcdd2,stroke:#c62828
    style D fill:#fff3e0,stroke:#f57c00
    style E fill:#fff3e0,stroke:#f57c00
    style F fill:#e3f2fd,stroke:#1976d2
```

---

### 10.2 Problemas de Velocidad de Secado

> [!warning] **⏱️ "EL GRANO NO ESTÁ SECANDO"**

|Síntoma|Causa Probable|Solución|
|---|---|---|
|Después de 5+ días sigue húmedo|Capa demasiado gruesa|Reducir a máximo 3 cm, voltear más|
|Prueba de mordida igual que el día 1|Humedad ambiental muy alta|Usar método combinado (solar + fuego)|
|El grano se siente "igual" cada día|Volteo insuficiente|Voltear cada 1-2 horas, mezclar bordes/centro|
|Seca de día, húmedo en la mañana|Re-absorción nocturna|Amontonar y cubrir herméticamente de noche|
|Superficie seca, interior húmedo|Secado solo superficial|Capas más finas, más tiempo total|

> [!tip]- **💡 SOLUCIÓN DETALLADA: Capa Demasiado Gruesa** _(Click para expandir)_
> 
> **Diagnóstico:** Si al hundir la mano en el grano, la capa de abajo se siente más fría y húmeda que la de arriba, la capa es demasiado gruesa.
> 
> **Acción inmediata:**
> 
> 1. Dividir el lote en dos o más áreas
> 2. Extender cada mitad en capa de máximo 3 cm
> 3. Si no hay espacio, secar en tandas (mañana un lote, tarde otro)
> 
> **Verificación:**
> 
> - Debes poder ver la superficie de secado entre los granos
> - Tres dedos verticales = máximo espesor aceptable

> [!tip]- **💡 SOLUCIÓN DETALLADA: Humedad Ambiental Alta** _(Click para expandir)_
> 
> **Diagnóstico:** Si estás en Costa, Amazonía, o época lluviosa en Sierra, y el grano no baja de 15-16% humedad.
> 
> **El problema:** El aire tiene tanta agua que el grano no puede "soltar" más humedad al ambiente.
> 
> **Acciones:**
> 
> 1. **Secado en las horas menos húmedas:**
>     - Generalmente 10:00 AM - 3:00 PM
>     - Usar higrómetro si tienes (o sensación: aire "seco")
> 2. **Agregar calor artificial:**
>     - Secado sobre techo de zinc caliente
>     - Secador con fuego indirecto (ver sección 7.4)
>     - Secar dentro de cuarto cerrado con brasas en esquina (no contacto directo)
> 3. **Circulación forzada:**
>     - Abanico manual mientras se seca
>     - Ubicar en corredor con corriente de aire
> 4. **Aceptar que tomará el doble de tiempo:**
>     - En trópico húmedo, 10-14 días es normal

---

### 10.3 Problemas de Daño al Grano

> [!danger] **💔 "EL GRANO SE ESTÁ DAÑANDO"**

|Síntoma|Causa Probable|Solución|
|---|---|---|
|Granos rajados/partidos|Secado muy rápido/muy caliente|Reducir exposición solar directa, usar sombra parcial|
|Granos decolorados (oscuros)|Sobrecalentamiento|Mover a sombra, capas más gruesas temporalmente|
|Granos germinando (brote visible)|Se mojaron y están muy húmedos|Separar germinados, secar resto urgentemente, usar pronto|
|Cáscara desprendiéndose|Manipulación brusca o muy seco|Voltear con más cuidado, ya está listo|
|Olor a "cocido"|Temperatura excesiva|Detener calor artificial, revisar método|

> [!warning]- **⚠️ GRANOS GERMINADOS — Decisión Crítica** _(Click para expandir)_
> 
> **Si aparecen granos con brote visible:**
> 
> 
> 
> ```mermaid
> flowchart TD
>     GERM["🌱 Granos germinando"] --> PCT{"¿Qué porcentaje<br>del lote?"}
>     
>     PCT -->|"<5%"| A["Separar manualmente<br>los germinados"]
>     PCT -->|"5-20%"| B["Separar germinados<br>Secar resto URGENTE"]
>     PCT -->|">20%"| C["Lote comprometido"]
>     
>     A --> A1["✅ Resto del lote<br>puede salvarse"]
>     B --> B1["⚠️ Usar este lote<br>PRIMERO (prioridad)"]
>     C --> C1{"¿Cuánto germinó?"}
>     
>     C1 -->|"<50%"| C2["Separar lo salvable<br>Usar en 1-2 meses"]
>     C1 -->|">50%"| C3["Considerar uso<br>alternativo"]
>     
>     C3 --> ALT1["🍺 Malta para<br>fermentación"]
>     C3 --> ALT2["🐔 Alimento<br>animal"]
>     C3 --> ALT3["🌱 Sembrar<br>inmediatamente"]
>     
>     style GERM fill:#fff9c4,stroke:#f9a825
>     style C fill:#ffcdd2,stroke:#c62828
> ```
> 
> **Los granos germinados:**
> 
> - NO son venenosos (son nutritivos, de hecho)
> - Pero tienen vida útil MUY CORTA (días, no meses)
> - No almacenar — usar o sembrar inmediatamente
> - Indican que el lote estuvo demasiado húmedo demasiado tiempo

---

### 10.4 Problemas de Contaminación

> [!danger] **🍄 "APARECIÓ MOHO U HONGOS"**

|Síntoma|Gravedad|Acción|
|---|---|---|
|Olor a humedad/tierra|⚠️ Alerta temprana|Extender más, voltear más, verificar fondo del montón|
|Granos pegajosos entre sí|⚠️ Problema en desarrollo|Separar inmediatamente, secar agresivamente|
|Polvo verdoso/negro al mover|🔴 CRÍTICO|Ver protocolo de emergencia abajo|
|Manchas verdes/negras visibles|🔴 CRÍTICO|Ver protocolo de emergencia abajo|
|Masa compactada, olor fuerte|☠️ PÉRDIDA TOTAL|Descartar todo el lote afectado|

> [!danger] **☠️ PROTOCOLO DE EMERGENCIA: Contaminación por Hongos**
> 
> **PASO 1: EVALUACIÓN (5 minutos)**
> 
> Extiende TODO el lote en capa fina y examina:
> 
> |Observación|Clasificación|
> |---|---|
> |Algunos granos con manchas, <5% del lote|RESCATABLE|
> |Manchas en 5-20%, sin masa compactada|PARCIALMENTE RESCATABLE|
> |Masa compactada, >20% afectado, olor fuerte|PROBABLEMENTE PERDIDO|
> |Todo compactado, olor a podrido, color oscuro|PÉRDIDA TOTAL|
> 
> **PASO 2: RESCATE (si es rescatable)**
> 
> 1. **SEPARAR inmediatamente:**
>     - Descartar TODO grano con mancha visible
>     - Descartar granos adyacentes (tocaban los contaminados)
>     - Ser ESTRICTO — un grano contaminado tiene millones de esporas
> 2. **SECAR agresivamente el resto:**
>     - Capa ultra-fina (2 cm)
>     - Sol directo máximo
>     - Voltear cada hora
>     - Usar calor artificial si es necesario
> 3. **MARCAR este lote:**
>     - Almacenar separado del grano limpio
>     - Usar PRIMERO (no almacenar largo plazo)
>     - Inspeccionar frecuentemente
> 
> **PASO 3: DISPOSICIÓN DE GRANO PERDIDO**
> 
> El grano contaminado con hongos:
> 
> - ❌ NO comer (aflatoxinas causan cáncer)
> - ❌ NO dar a animales de consumo humano (las toxinas pasan a la carne/leche)
> - ⚠️ Posiblemente dar a aves de corral (más resistentes, pero no ideal)
> - ✅ Compostar (las toxinas se degradan)
> - ✅ Quemar (destrucción segura)
> - ✅ Enterrar lejos de fuentes de agua

> [!failure] **🚫 SEÑALES DE AFLATOXINAS (Invisibles pero mortales)**
> 
> Las aflatoxinas NO tienen olor ni sabor distintivo. Un grano puede verse "limpio" y estar contaminado.
> 
> **Asumir contaminación por aflatoxinas si:**
> 
> - Hubo moho visible en cualquier momento
> - El grano estuvo >18% humedad por más de 5 días
> - Hubo calentamiento del montón (se sintió tibio/caliente)
> - Olor a "hongo" en cualquier momento del proceso
> 
> **Ante la duda, descartar. Tu hígado no se regenera.**

---

### 10.5 Problemas de Uniformidad

> [!warning] **⚖️ "SECADO DESIGUAL"**

|Síntoma|Causa|Solución|
|---|---|---|
|Bordes secos, centro húmedo|No se mezclan bordes/centro|Al voltear, traer grano de bordes al centro y viceversa|
|Superficie seca, fondo húmedo|Capa gruesa o volteo insuficiente|Capa más fina, volteo más profundo|
|Algunos granos secos, otros húmedos|Lotes mezclados con diferente humedad inicial|Separar por prueba de mordida, secar por separado|
|Un lado de la era seca más rápido|Exposición solar desigual o pendiente|Rotar posición del grano, nivelar era|

> [!example] **📍 TÉCNICA DE MEZCLA COMPLETA**
> 
> Para asegurar secado uniforme, usa el "método de la X":
> 
>  
> 
> ```
>   1. Dividir era mentalmente en 5 zonas:
>   
>      ┌─────┬─────┬─────┐
>      │  1  │  2  │  3  │
>      ├─────┼─────┼─────┤
>      │  4  │  5  │  6  │
>      ├─────┼─────┼─────┤
>      │  7  │  8  │  9  │
>      └─────┴─────┴─────┘
>   
>   2. Movimientos de mezcla:
>      - Llevar 1→9 y 9→1 (diagonal)
>      - Llevar 3→7 y 7→3 (diagonal opuesta)
>      - Llevar 2→8 y 8→2 (vertical)
>      - Llevar 4→6 y 6→4 (horizontal)
>      - Mezclar 5 con todo lo demás (centro)
>   
>   3. Después de cada mezcla completa:
>      - Todo el grano ha cambiado de posición
>      - Ninguna zona queda siempre en el mismo lugar
> ```

---

### 10.6 Problemas de Plagas

> [!warning] **🪲 "HAY INSECTOS EN EL GRANO"**

|Plaga|Identificación|Acción Durante Secado|
|---|---|---|
|**Gorgojos** (pequeños, marrones/negros)|Granos con agujeros, polvo fino, insectos caminando|Extender más fino, sol intenso los ahuyenta temporalmente|
|**Polillas** (volando sobre el grano)|Polillas pequeñas, larvas blancas en granos|Aventar para eliminar larvas, inspeccionar cada grano|
|**Hormigas**|Hileras de hormigas llevándose granos|Reubicar era, barrera de ceniza o cal alrededor|
|**Moscas**|Moscas posándose sobre grano|Señal de humedad excesiva — secar más agresivamente|

> [!tip] **💡 TRATAMIENTO SOLAR CONTRA INSECTOS**
> 
> El sol intenso puede matar insectos y huevos:
> 
> 1. **Extender grano en capa de 1-2 cm**
> 2. **Superficie NEGRA** (lona negra o metal oscuro)
> 3. **Sol directo del mediodía** (11 AM - 2 PM)
> 4. **La temperatura del grano debe llegar a 50-60°C**
> 5. **Mantener 2-3 horas a esta temperatura**
> 
> **Verificación:** El grano debe estar "incómodo de tocar" pero no quemarte.
> 
> ⚠️ **Esto mata insectos pero también el embrión** — no usar para semilla de siembra.

---

### 10.7 Problemas Climáticos

> [!info] **🌦️ ADAPTACIÓN A CONDICIONES ADVERSAS**

> [!example]- **☁️ SITUACIÓN: Días Nublados Consecutivos** _(Click para expandir)_
> 
> **Problema:** El sol no aparece por días y el grano no seca.
> 
> **Soluciones en orden de preferencia:**
> 
> 1. **Aprovechar CUALQUIER sol:**
>     - Aunque sean 2 horas, extender el grano
>     - Estar listo para cubrir inmediatamente
> 2. **Secado bajo techo transparente:**
>     - Plástico transparente crea "efecto invernadero"
>     - El calor se acumula aunque esté nublado
> 3. **Secado con fuego indirecto (ver 7.4):**
>     - Si tienes acceso a leña/combustible
>     - Mantener 24/7 si es necesario
> 4. **Secado en interior con ventilación:**
>     - Extender en cuarto con corriente de aire
>     - Usar abanico manual frecuentemente
>     - Será MUY lento pero es mejor que nada
> 5. **Esperar y proteger:**
>     - Si el grano no está muy húmedo (<18%)
>     - Mantenerlo extendido, cubierto del rocío
>     - El aire en movimiento ayuda algo
>     - Apenas salga el sol, secar intensivamente

> [!example]- **🌧️ SITUACIÓN: Lluvia Inesperada Mojó el Grano** _(Click para expandir)_
> 
> **El grano se mojó por lluvia. ¿Ahora qué?**
> 
> **Evaluación inmediata:**
> 
> |Exposición a lluvia|Estado del grano|Acción|
> |---|---|---|
> |<5 minutos, llovizna|Superficie húmeda|Extender inmediatamente, secar desde cero|
> |5-15 minutos, lluvia moderada|Mojado superficial|Extender ultra-fino, voltear cada 30 min, secar urgente|
> |15-60 minutos, lluvia fuerte|Empapado|Extender, secar agresivo, observar germinación|
> |>1 hora bajo lluvia|Muy empapado|Probablemente perdido, intentar salvar pero esperar lo peor|
> 
> **Protocolo de rescate:**
> 
> 6. **NO esperar a que pare la lluvia para actuar**
>     
>     - Bajo cualquier techo disponible, extender inmediatamente
> 7. **Capa lo más fina posible** (1-2 cm)
>     
> 8. **Ventilación máxima** (corriente de aire)
>     
> 9. **Voltear cada 30 minutos** las primeras horas
>     
> 10. **Cuando salga el sol:** Secado intensivo, todo el día
>     
> 11. **Vigilar germinación:** En 24-48 horas, si hay brotes, separar
>     
> 12. **Vigilar hongos:** Si aparece olor o manchas en 48-72 hrs, separar afectados
>     
> 
> **Agregar 3-5 días extra de secado al tiempo original.**

> [!example]- **🥶 SITUACIÓN: Heladas Nocturnas (Sierra Alta)** _(Click para expandir)_
> 
> **El grano puede congelarse de noche. ¿Es problema?**
> 
> **Respuesta corta:** No es grave si el grano está seco, pero evitarlo es mejor.
> 
> **Efectos de la helada en el grano:**
> 
> |Estado del grano|Efecto de helada|
> |---|---|
> |Grano húmedo (>15%)|⚠️ El agua se congela, puede rajar el grano|
> |Grano semi-seco (12-15%)|Mínimo daño, descongelará sin problema|
> |Grano seco (<12%)|Sin efecto significativo|
> 
> **Precauciones:**
> 
> 13. En zonas de helada, cubrir SIEMPRE de noche (aunque no haya rocío)
> 14. Evitar amontonar en noches de helada (el centro puede no congelarse y crear condensación)
> 15. En la mañana, esperar 1-2 horas de sol antes de extender (que descongele gradualmente)

---

## 11. Casos Prácticos

### 11.1 Caso: Familia en Sierra Secando Maíz Post-Cosecha

> [!example] **📖 CASO 1: María y la cosecha de maíz en Imbabura**
> 
> **Situación:**
> 
> - Familia de 5 personas en Cotacachi (2,400 msnm)
> - Cosecharon 200 kg de maíz en mazorca
> - Es agosto (época seca)
> - Tienen era de cemento de 4x5 metros
> - Maíz recién cosechado a ~28% humedad
> 
> **Desarrollo día a día:**
> 
> ---
> 
> **DÍA 1 — Preparación:**
> 
> - María barre la era y verifica que no hay grietas
> - Extiende las mazorcas en el patio (era llena, capa de ~20 cm de mazorcas)
> - Las mazorcas son más gruesas que el grano suelto, necesitan más espacio
> - Voltea las mazorcas 3 veces durante el día
> - A las 4 PM, amontona en el centro y cubre con lona
> 
> **DÍA 2-3 — Secado inicial:**
> 
> - Extiende a las 9 AM cuando el rocío se ha evaporado
> - Voltea cada 2 horas (las tusas empiezan a secarse)
> - Algunas mazorcas muestran granos más claros (secándose)
> - Cubre cada noche
> 
> **DÍA 4 — Desgranado parcial:**
> 
> - Las tusas ya crujen al apretarlas
> - María desgrana 1/4 del lote (las mazorcas más secas)
> - Extiende el grano suelto en capa de 5 cm
> - El resto de mazorcas sigue secando
> 
> **DÍA 5-6 — Secado de grano suelto:**
> 
> - Desgrana el resto de mazorcas
> - Todo el grano está ahora suelto en la era
> - Capa de 5-6 cm
> - Voltea cada 2 horas
> 
> **DÍA 7 — Prueba de humedad:**
> 
> - María toma granos del centro, bordes, superficie, fondo
> - **Prueba de mordida:** Los granos del centro aún ceden un poco
> - **Prueba de sal:** La sal tiene pequeños grumos después de 20 minutos
> - **Decisión:** Un día más de secado
> 
> **DÍA 8 — Prueba final:**
> 
> - **Prueba de mordida:** Todos los granos se quiebran limpio 💥
> - **Prueba de sal:** La sal está suelta y seca ✅
> - **Sonido:** Al agitar suena como piedritas ✅
> 
> **RESULTADO:** 200 kg de maíz cosechado → 150 kg de grano seco listo para almacenar  
> (La diferencia es agua evaporada + tusas descartadas)
> 
> **Lecciones:**
> 
> - El maíz en mazorca toma 4-5 días hasta poder desgranarse
> - El grano suelto toma 3-4 días adicionales
> - Total: 7-8 días para maíz desde cosecha hasta almacenamiento
> - Siempre hacer pruebas, no confiar solo en el calendario

---

### 11.2 Caso: Emergencia de Lluvia Durante Secado

> [!example] **📖 CASO 2: La tormenta inesperada en Manabí**
> 
> **Situación:**
> 
> - Pedro está secando 50 kg de maní en la Costa
> - Es octubre, "debe" ser seco pero este año hay lluvias
> - Tiene el maní extendido sobre lona negra en su patio
> - Son las 2 PM, cielo despejado... pero de pronto nubes negras
> 
> **Lo que pasó:**
> 
> |Tiempo|Evento|Acción de Pedro|
> |---|---|---|
> |2:00 PM|Cielo despejado|Secando normalmente|
> |2:15 PM|Nubes al oeste|"Parece lejos, seguiré"|
> |2:30 PM|Viento frío repentino|"¡Viene lluvia!"|
> |2:32 PM|Primeras gotas|Corre por la lona de cobertura|
> |2:35 PM|Aguacero fuerte|Está cubriendo pero ya cayeron 3 min de lluvia|
> |2:40 PM|Cubierto|El daño está hecho|
> 
> **Evaluación del daño:**
> 
> - El maní estuvo bajo lluvia ~5 minutos
> - La lona negra evitó que se inunde (agua corrió)
> - Pero los granos están mojados superficialmente
> 
> **Acciones de rescate de Pedro:**
> 
> 1. **Inmediato (bajo un techo):**
>     - Lleva el maní en cubetas a su corredor techado
>     - Lo extiende en capa fina sobre el piso
>     - Abre puertas y ventanas para ventilación
> 2. **Esa tarde:**
>     - La lluvia para a las 4 PM
>     - El sol sale pero ya es tarde para secar afuera
>     - Voltea el maní cada 30 minutos para ventilar
> 3. **Día siguiente:**
>     - Madrugada: Verifica que no haya olor a húmedo — no lo hay ✅
>     - 9 AM: Extiende en la lona negra, capa ultra-fina (2 cm)
>     - Voltea cada hora
>     - Vigila el cielo constantemente
>     - 4 PM: Recoge y guarda bajo techo
> 4. **Días siguientes:**
>     - Repite secado intensivo por 4 días más
>     - Vigila aparición de manchas o germinación — ninguna ✅
> 5. **Día 5 post-lluvia:**
>     - Prueba de mordida: Se quiebra limpio ✅
>     - Prueba de sal: Sal suelta ✅
> 
> **RESULTADO:** Maní rescatado exitosamente.
> 
> **Lecciones:**
> 
> - 5 minutos de lluvia = 4 días extra de secado
> - Si hubiera esperado 10 minutos más para cubrir: probable pérdida
> - Actuar INMEDIATO al ver nubes sospechosas
> - SIEMPRE tener lona de cobertura lista

---

### 11.3 Caso: Secado en Amazonía (Condiciones Extremas)

> [!example] **📖 CASO 3: Rosa y el maíz en Tena**
> 
> **Situación:**
> 
> - Comunidad Kichwa cerca de Tena (500 msnm)
> - Cosecharon maíz de chacra (30 kg)
> - Humedad ambiental: 85-95%
> - Llueve casi todos los días (época normal)
> - No tienen era de cemento, solo espacio bajo techo de casa
> 
> **El desafío:**
> 
> - El secado solar convencional es prácticamente imposible
> - El grano puede RE-ABSORBER humedad en horas
> 
> **Estrategia de Rosa (método tradicional amazónico):**
> 
> **FASE 1: Secado sobre el fogón**
> 
>  
> 
> ```
>        ╔═══════════════════════════╗
>        ║    TECHO DE PALMA        ║
>        ╠═══════════════════════════╣
>        ║   ┌─────────────────┐    ║
>        ║   │ 🌽🌽🌽🌽🌽🌽🌽🌽│    ║ ← Mazorcas en zarzo
>        ║   │   (Zarzo de    │    ║    (rejilla de caña)
>        ║   │    caña)       │    ║
>        ║   └───────╤────────┘    ║
>        ║           │ ↑ ↑ ↑       ║ ← Humo y calor suben
>        ║      ────────────       ║
>        ║      │ 🔥 FOGÓN 🔥│      ║ ← Fogón familiar de cocina
>        ║      ────────────       ║
>        ╚═══════════════════════════╝
> ```
> 
> **Procedimiento:**
> 
> 1. Las mazorcas van en un "zarzo" (rejilla) sobre el fogón de cocina
> 2. El fogón se usa normalmente para cocinar (mañana, tarde, noche)
> 3. El calor y humo suben y secan lentamente las mazorcas
> 4. Cada 2-3 días, Rosa rota las mazorcas (las de arriba abajo)
> 
> **Tiempo:** 2-3 semanas para secado completo
> 
> **FASE 2: Verificación y desgranado**
> 
> - Después de 2-3 semanas, la tusa está completamente seca
> - Las mazorcas "suenan hueco" al golpearlas
> - Rosa desgrana y verifica con prueba de mordida
> 
> **FASE 3: Secado final del grano**
> 
> - Si aún hay humedad, extiende el grano sobre petate cerca del fogón
> - 2-3 días más de calor indirecto
> 
> **RESULTADO:** Maíz seco en condiciones donde el secado solar es imposible.
> 
> **Lecciones:**
> 
> - El método "sobre fogón" es tradicional y funciona
> - El humo también ayuda a preservar y ahuyentar insectos
> - Toma mucho más tiempo pero es la única opción viable
> - Este maíz tendrá sabor ligeramente ahumado (normal y aceptado)

---

## 12. Métricas de Éxito

### 12.1 Checklist de Verificación Final

> [!success] **✅ LISTA DE VERIFICACIÓN ANTES DE ALMACENAR**
> 
> **Marca cada ítem. Si falta alguno, NO almacenes todavía.**
> 
> |#|Criterio|¿Cumple?|
> |---|---|---|
> |1|Prueba de mordida: Grano se QUIEBRA limpio, no se aplasta|☐|
> |2|Prueba de sal: Sal permanece SUELTA después de 20 minutos|☐|
> |3|Prueba de sonido: Suena como piedrecitas al agitarlo|☐|
> |4|Sin granos con manchas verdes, negras o decoloración anormal|☐|
> |5|Sin olor a humedad, tierra o moho|☐|
> |6|Sin granos germinados (brotes visibles)|☐|
> |7|Sin insectos visibles caminando|☐|
> |8|Sin polvo anormal entre los granos|☐|
> |9|Muestras de DIFERENTES partes del lote pasan todas las pruebas|☐|
> |10|El grano ha perdido peso notable respecto al día 1|☐|
> 
> **Resultado:**
> 
> - ✅ 10/10: Proceder a almacenamiento [[NPE-6.9.5]]
> - ⚠️ 8-9/10: Revisar qué falta, corregir, repetir pruebas
> - ❌ <8/10: Continuar secado, hay problema que resolver

### 12.2 Indicadores de Secado Exitoso por Grano

> [!info] **📊 REFERENCIA RÁPIDA: ¿Cómo se ve el grano LISTO?**
> 
> |Grano|Apariencia cuando está listo|Señales de alerta (NO listo)|
> |---|---|---|
> |**Maíz**|Color mate, grano duro, suena hueco|Brillante, blando, silencioso|
> |**Fréjol**|Cáscara firme, "salta" al morder|Cáscara arrugada o blanda|
> |**Haba**|Color uniforme, muy duro|Manchas oscuras, centro blando|
> |**Arveja**|Verde-amarillo seco, arrugado uniforme|Verde brillante, liso, hinchado|
> |**Quinua**|Fluye libremente, cruje|Se pega en grumos|
> |**Trigo**|Dorado mate, quebradizo|Ámbar brillante, flexible|
> |**Arroz**|Cáscara cruje, grano interior duro|Cáscara callada, grano interior pastoso|

### 12.3 Registro de Secado

> [!tip] **📝 FORMATO DE REGISTRO PARA CADA LOTE**
> 
> Mantener un registro ayuda a aprender y mejorar cada temporada.
> 
>  
> 
> ```
> ═══════════════════════════════════════════════════════════
>                    REGISTRO DE SECADO
> ═══════════════════════════════════════════════════════════
> 
> INFORMACIÓN DEL LOTE
> ───────────────────────────────────────────────────────────
> Tipo de grano: _______________________
> Fecha de cosecha: ____________________
> Peso inicial (húmedo): _______________ kg
> Origen: ______________________________
> 
> PROCESO DE SECADO
> ───────────────────────────────────────────────────────────
> Fecha inicio secado: _________________
> Método usado: ☐ Solar  ☐ Fuego  ☐ Combinado
> Superficie usada: ____________________
> Espesor de capa: _____________________ cm
> 
> REGISTRO DIARIO
> ───────────────────────────────────────────────────────────
> Día 1: Clima_____ Horas sol_____ Mordida_____ Notas_______
> Día 2: Clima_____ Horas sol_____ Mordida_____ Notas_______
> Día 3: Clima_____ Horas sol_____ Mordida_____ Notas_______
> Día 4: Clima_____ Horas sol_____ Mordida_____ Notas_______
> Día 5: Clima_____ Horas sol_____ Mordida_____ Notas_______
> Día 6: Clima_____ Horas sol_____ Mordida_____ Notas_______
> Día 7: Clima_____ Horas sol_____ Mordida_____ Notas_______
> (agregar más días si es necesario)
> 
> RESULTADO FINAL
> ───────────────────────────────────────────────────────────
> Fecha fin secado: ____________________
> Peso final (seco): ___________________ kg
> Pérdida de peso: _____________________ %
> Prueba mordida: ☐ Pasa  ☐ No pasa
> Prueba sal: ☐ Pasa  ☐ No pasa
> 
> INCIDENTES
> ───────────────────────────────────────────────────────────
> ☐ Lluvia (Fecha:______ Acción:______________________)
> ☐ Plagas (Tipo:_______ Acción:______________________)
> ☐ Hongos (Cantidad:___ Acción:______________________)
> ☐ Otro: _____________________________________________
> 
> CALIFICACIÓN DEL LOTE
> ───────────────────────────────────────────────────────────
> ☐ Excelente (uso largo plazo, semilla)
> ☐ Bueno (almacenamiento normal)
> ☐ Regular (usar primero)
> ☐ Comprometido (usar inmediatamente)
> 
> ═══════════════════════════════════════════════════════════
> ```

---

## 13. Filosofía del Secado

> [!quote] **🌾 PRINCIPIOS PARA TRANSMITIR ORALMENTE**
> 
> _Estas son las verdades del secado que nuestros abuelos conocían. Memorízalas, repítelas, enseñálas._

### 13.1 Los Siete Mandamientos del Secado

> [!abstract] **📜 LOS SIETE MANDAMIENTOS**
> 
> **I. El grano húmedo es grano muerto.**  
> No hay excepción. No hay "más o menos seco". O está seco o se pudrirá.
> 
> **II. El sol es tu aliado, la noche tu enemiga.**  
> Todo el progreso del día puede perderse en una noche descubierta.
> 
> **III. Capa fina, paciencia larga.**  
> El que quiere acabar rápido con capas gruesas, no acabará nada.
> 
> **IV. Voltear es cuidar.**  
> Cada vez que volteas, le dices al grano "no te olvido".
> 
> **V. Tus dientes no mienten.**  
> La prueba de mordida ha funcionado por miles de años. Confía en ella.
> 
> **VI. Ante la duda, un día más.**  
> Nunca nadie perdió grano por secarlo un día extra. Millones lo han perdido por no hacerlo.
> 
> **VII. El moho no perdona.**  
> Una vez que entra, no hay vuelta atrás. Prevenir es la única cura.

### 13.2 Dichos Tradicionales

> [!quote] **🗣️ SABIDURÍA POPULAR ANDINA**
> 
> _"Maíz que entra mojado, maíz que sale podrido."_
> 
> _"El grano canta cuando está listo — escúchalo."_
> 
> _"Mejor era vacía que era con moho."_
> 
> _"El sol seca, el rocío pudre."_
> 
> _"Quien no voltea, no cosecha."_
> 
> _"Grano guardado es grano ganado, grano húmedo es hambre segura."_

### 13.3 La Enseñanza del Abuelo

> [!note] **👴 CÓMO ENSEÑAR A LOS NIÑOS**
> 
> El secado de granos es una de las primeras tareas que los niños pueden aprender:
> 
> **A los 5-6 años:**
> 
> - Ayudar a espantar pájaros
> - Avisar si ven nubes
> - Llevar piedras para fijar lonas
> 
> **A los 8-10 años:**
> 
> - Voltear el grano con supervisión
> - Hacer la prueba de mordida (comparar con adulto)
> - Ayudar a cubrir de noche
> 
> **A los 12+ años:**
> 
> - Responsabilidad de un lote pequeño completo
> - Todas las pruebas de humedad
> - Tomar decisiones supervisadas
> 
> **La mejor enseñanza:** Dejar que se equivoquen con un lote pequeño. Un kilo de maíz perdido por humedad enseña más que mil palabras.

---

## 14. Anexos y Referencias

### 14.1 Tabla Maestra de Humedades

> [!info] **📊 HUMEDADES DE REFERENCIA POR GRANO**
> 
> |Grano|Humedad Cosecha (%)|Humedad Segura (%)|Humedad Ideal (%)|Límite Crítico (%)|
> |---|---|---|---|---|
> |Maíz|25-35|12-13|11-12|14|
> |Fréjol|18-25|12-14|11-12|15|
> |Haba|20-28|12-14|11-13|15|
> |Arveja|18-22|12-14|11-12|15|
> |Lenteja|16-20|11-13|10-11|14|
> |Garbanzo|18-24|11-13|10-11|14|
> |Quinua|15-20|10-12|9-11|13|
> |Amaranto|15-18|10-12|9-11|13|
> |Trigo|18-22|12-13|11-12|14|
> |Cebada|18-22|12-13|11-12|14|
> |Arroz (cáscara)|22-28|12-14|11-13|15|
> |Maní|25-35|8-10|7-8|11|
> |Girasol|20-25|9-10|8-9|11|

### 14.2 Tabla de Pérdida de Peso Esperada

> [!info] **⚖️ CUÁNTO PESO DEBES PERDER**
> 
> Una guía para saber si realmente estás secando:
> 
> |Humedad inicial|Humedad final|Pérdida de peso esperada|
> |---|---|---|
> |30%|12%|~20%|
> |25%|12%|~15%|
> |20%|12%|~9%|
> |18%|12%|~7%|
> |15%|12%|~3%|
> 
> **Ejemplo:** 100 kg de maíz al 25% humedad → ~85 kg de maíz al 12% humedad.
> 
> **Si el peso no baja:** El grano no está secando (capa muy gruesa, clima muy húmedo, etc.)

### 14.3 Glosario

> [!note]- **📚 GLOSARIO DE TÉRMINOS** _(Click para expandir)_
> 
> |Término|Definición|
> |---|---|
> |**Aflatoxinas**|Toxinas producidas por hongos _Aspergillus_, cancerígenas, invisibles|
> |**Aventar**|Lanzar grano al aire para separar impurezas livianas|
> |**Era**|Superficie plana (generalmente cemento) para secar granos|
> |**Higrómetro**|Instrumento para medir humedad del aire|
> |**Humedad relativa**|Porcentaje de vapor de agua en el aire respecto al máximo posible|
> |**Humedad del grano**|Porcentaje de agua contenida en el grano|
> |**Troja**|Estructura elevada tradicional para secar mazorcas colgadas|
> |**Tusa**|La parte central de la mazorca de maíz (olote)|
> |**Volteo**|Acción de mover/mezclar el grano para exposición uniforme al sol|
> |**Zarzo**|Rejilla o estructura de caña/madera para secar granos sobre fogón|

### 14.4 Checklist de Materiales Imprimible

> [!example]- **🖨️ CHECKLIST PARA IMPRIMIR** _(Click para expandir)_
> 
>  
> 
> ```
> ╔════════════════════════════════════════════════════════════╗
> ║           CHECKLIST DE SECADO DE GRANOS                   ║
> ╠════════════════════════════════════════════════════════════╣
> ║                                                            ║
> ║  MATERIALES                                                ║
> ║  ☐ Superficie de secado (era/lona)                        ║
> ║  ☐ Lona de cobertura (para lluvia/noche)                  ║
> ║  ☐ Piedras/pesos para fijar lona                          ║
> ║  ☐ Rastrillo o herramienta de volteo                      ║
> ║  ☐ Frasco con tapa para prueba de sal                     ║
> ║  ☐ Sal seca                                                ║
> ║  ☐ Recipientes para recoger (emergencia)                  ║
> ║                                                            ║
> ║  ANTES DE EMPEZAR                                          ║
> ║  ☐ Superficie limpia y seca                               ║
> ║  ☐ Clima verificado (sin lluvia)                          ║
> ║  ☐ Lona de emergencia lista                               ║
> ║  ☐ Persona asignada para vigilar                          ║
> ║                                                            ║
> ║  DURANTE EL SECADO (cada día)                              ║
> ║  ☐ Extender después de que se evapore el rocío            ║
> ║  ☐ Voltear cada 2 horas                                   ║
> ║  ☐ Mezclar bordes con centro                              ║
> ║  ☐ Vigilar el cielo constantemente                        ║
> ║  ☐ Amontonar y cubrir 2 hrs antes del atardecer          ║
> ║                                                            ║
> ║  ANTES DE ALMACENAR                                        ║
> ║  ☐ Prueba de mordida: PASA                                ║
> ║  ☐ Prueba de sal: PASA                                    ║
> ║  ☐ Sin manchas ni olor                                    ║
> ║  ☐ Sin granos germinados                                  ║
> ║  ☐ Sin insectos visibles                                  ║
> ║                                                            ║
> ╚════════════════════════════════════════════════════════════╝
> ```

---

## 15. Metadatos del Protocolo

> [!info] **📋 INFORMACIÓN DEL DOCUMENTO**
> 
> |Campo|Valor|
> |---|---|
> |**ID**|NPE-6.9.4|
> |**Título**|Secado Óptimo Pre-Almacenamiento|
> |**Versión**|1.0-Piedra_Rosetta|
> |**Tipo**|NPE (Nota de Procedimiento Específico)|
> |**Capítulo**|6 - Conservación de Alimentos|
> |**Sección**|6.9 - Almacenamiento de Granos y Legumbres|
> |**Prioridad**|CRÍTICA|
> |**Criticidad**|VITAL|
> |**Complejidad**|Básico|
> |**Dificultad**|Media|
> |**Riesgo**|Alto|

> [!abstract] **🔗 CONEXIONES**
> 
> |Relación|Documentos|
> |---|---|
> |**Protocolo Padre**|[[PC-6.9]] Almacenamiento de Granos y Legumbres|
> |**Prerequisitos**|[[PC-6.9]], [[PC-6.1]] Conservación de Alimentos|
> |**Hermanas**|[[NPE-6.9.1]] Selección de Contenedores|
> ||[[NPE-6.9.2]] Preparación de Contenedores|
> ||[[NPE-6.9.3]] Cosecha y Selección|
> ||[[NPE-6.9.5]] Llenado y Sellado|
> |**Conceptos**|[[CON-26]], [[PC-4.3]]|
> |**Usado en**|[[NPE-6.9.1]], [[NPE-6.9.2]], [[NPE-6.9.5]]|

> [!tip] **📖 FLUJO DE TRABAJO COMPLETO**
> 
> 
> 
> ```mermaid
> flowchart LR
>     A["[[NPE-6.9.3]]<br>Cosecha y<br>Selección"] --> B["[[NPE-6.9.4]]<br>⭐ SECADO ⭐<br>(Este documento)"]
>     B --> C["[[NPE-6.9.5]]<br>Llenado y<br>Sellado"]
>     
>     D["[[NPE-6.9.1]]<br>Selección de<br>Contenedores"] --> E["[[NPE-6.9.2]]<br>Preparación de<br>Contenedores"]
>     E --> C
>     
>     style B fill:#c8e6c9,stroke:#2e7d32,stroke-width:3px
> ```

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO #5** _(Click para expandir)_
> 
> **Escena:** Infografía completa de "Los 7 Mandamientos del Secado" estilo poster educativo para comunidad rural.  
> **Estilo:** Ilustración colorida, íconos claros,  o grande legible.  
> **Elementos clave:**
> 
> - 7 secciones con ícono y  o corto para cada mandamiento
> - Grano de maíz dorado como elemento decorativo
> - Sol, luna, manos volteando grano como íconos
> - Colores cálidos (dorado, naranja, marrón)
> - Marco decorativo estilo andino  
>     ** o en imagen:** Los 7 mandamientos resumidos  
>     **Proporción:** Vertical 3:4 (tipo poster)

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO #6** _(Click para expandir)_
> 
> **Escena:** Comparación visual lado a lado: grano húmedo vs grano seco, mostrando todas las diferencias.  
> **Estilo:** Diagrama educativo comparativo, fondo neutral.  
> **Elementos clave:**
> 
> - Lado izquierdo: Grano húmedo (brillante, marca de uña visible, aplastado en mordida)
> - Lado derecho: Grano seco (mate, sin marca, partido limpio)
> - Íconos de ❌ y ✅
> - Flechas indicando características
> - Porcentajes de humedad  
>     ** o en imagen:** "HÚMEDO >14%", "SECO <12%", características listadas  
>     **Proporción:** 16:9

---

## 📍 FIN DEL DOCUMENTO NPE-6.9.4

> [!success] **✅ DOCUMENTO COMPLETO**
> 
> **Resumen de contenido:**
> 
> - 15 secciones principales
> - 3 partes
> - ~12,000 palabras totales
> - 11 casos/ejemplos detallados
> - 6 prompts de imagen
> - 15+ tablas de referencia
> - 8+ diagramas Mermaid
> - 3 casos prácticos completos
> - Checklists imprimibles
> - Glosario y anexos
> 
> **Este documento cubre completamente:**
> 
> - Fundamentos teóricos del secado
> - Pruebas caseras de humedad
> - Método principal (secado solar)
> - Métodos alternativos por clima
> - Secado específico por tipo de grano
> - Protección durante el proceso
> - Troubleshooting exhaustivo
> - Casos prácticos realistas
> - Métricas de éxito
> - Filosofía y sabiduría transmisible
> - Referencias y materiales de apoyo

---

> [!quote] **Cierre**
> 
> _"El grano bien secado es promesa guardada. Cada día de sol que le das es un día de hambre que evitas. Sé paciente con el sol, sé implacable con la humedad, y el grano te recompensará cuando más lo necesites."_
> 
> — Manual de Supervivencia Post-Guerra, Volumen II