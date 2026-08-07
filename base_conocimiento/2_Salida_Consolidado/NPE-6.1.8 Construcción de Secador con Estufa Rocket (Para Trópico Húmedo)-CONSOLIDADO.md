---
id: NPE-6.1.8
titulo: Secador Rocket para Trópico Húmedo
subtitulo: Guía Completa para Diseño, Operación y Mantenimiento
tipo: Protocolo Consolidado
capitulo: 6
seccion: 1
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-06-01
fecha_modificacion: 2026-06-01
prioridad: CRÍTICA
nivel_criticidad: VITAL
complejidad: Avanzada
dificultad: Alta
nivel_riesgo: Alto
categorias:
  - Secado de Alimentos
  - Tecnologías para el Desarrollo
  - Energías Renovables
  - Innovación en el Trópico
  - Seguridad Alimentaria
tags:
  - piedra-rosetta
  - secador-rocket
  - tropico-humedo
  - energia-renovable
  - innovacion
  - seguridad-alimentaria
  - desarrollo-sostenible
  - tecnologia-aplicada
  - alimentos-secos
alias:
  - Secador de Alimentos para el Trópico
  - Tecnología de Secado por Convección
  - Sistema de Secado Rocket
conexiones:
  padre: []
  hermanas: []
  hijas: []
  protocolo_padre: ""
  prerequisitos: []
conceptos_relacionados: []
usado_en: []
advertencia: |
  ╔══════════════════════════════════════════════════════════════════╗
  ║ ⚠️ ADVERTENCIA CRÍTICA:                                          ║
  ║ • El uso inadecuado del secador rocket puede generar incendios o    ║
  ║   explosiones debido a la acumulación de gases inflamables.      ║
  ║ • La falta de mantenimiento adecuado puede llevar a la           ║
  ║   contaminación de los alimentos y riesgos para la salud.        ║
  ╚══════════════════════════════════════════════════════════════════╝
contexto_aplicacion: |
  Este protocolo se aplica en regiones tropicales húmedas, como la Costa y la Amazonía en Ecuador, donde el secado solar es ineficiente debido a la alta humedad relativa y las lluvias frecuentes. El secador rocket es una solución efectiva para secar alimentos de manera rápida y segura, manteniendo su calidad nutricional y prolongando su vida útil.
ambito_geografico:
  zona_primaria: Ecuador
  zonas_aplicacion:
    - Costa
    - Amazonía
  clima_optimo: Tropical húmedo
  precipitacion: Alta
requerimientos:
  tiempo_total: 2-3 días
  personas_requeridas: 2-3
  materiales_criticos:
    - Combustible
    - Materiales de construcción para el secador
    - Equipos de seguridad
  herramientas:
    - Herramientas de construcción
    - Equipos de medición
    - Herramientas de mantenimiento
  conocimientos_previos:
    - Conocimientos básicos de física y química
    - Experiencia en el manejo de equipos y herramientas
relevancia_supervivencia:
  justificacion: |
    El secador rocket es crucial para la supervivencia en regiones tropicales húmedas, ya que permite secar alimentos de manera eficiente y segura, lo que ayuda a prevenir la pérdida de nutrientes y la contaminación. Esto es especialmente importante en áreas donde la disponibilidad de alimentos frescos es limitada.
  valor_estrategico:
    - Mejora la seguridad alimentaria
    - Reduce la pérdida de nutrientes
    - Incrementa la vida útil de los alimentos
  vida_util: 1-2 años
riesgos_principales:
  - Incendios o explosiones
  - Contaminación de los alimentos
  - Fallos en el equipo
extraccion_tematica:
  - Secado de alimentos
  - Energías renovables
  - Innovación en el trópico
ecuador:
  costa: true
  sierra: false
  amazonia: true
  galapagos: false
indice_tematico:
  suelo: false
  agua: false
  cultivos: true
  conservacion: true
  animales: false
  salud: true
  seguridad: true
  cocina: false
  energia: true
  comunidad: true
activos:
  imagenes:
    - Diagrama del secador rocket
    - Imagen de la construcción del secador
  simuladores: []
bibliografia: []
fuentes_tradicionales: []
---

> [!quote] 🧠 ANCLAJE PSICOLÓGICO
> El secador rocket es una herramienta vital para la supervivencia en regiones tropicales húmedas, ya que permite secar alimentos de manera eficiente y segura, lo que ayuda a prevenir la pérdida de nutrientes y la contaminación. Es importante seguir las instrucciones y recomendaciones de este protocolo para asegurar el uso seguro y efectivo del secador.

> [!danger] ☢️ ALERTA / TROUBLESHOOTING
> El uso inadecuado del secador rocket puede generar incendios o explosiones debido a la acumulación de gases inflamables. Es importante seguir las instrucciones de seguridad y realizar un mantenimiento regular para prevenir estos riesgos.

> [!abstract]- 🔥🌬️ **NPE-6.1.8 — Desarrollo Extendido (Entrega 1)**  
> **Enfoque de esta entrega:** profundización completa de **1.0 a 3.0** (principios + parámetros + materiales/herramientas), con tablas de consulta, mermaids adicionales y prompts para imágenes de apoyo.

---
> [!summary]- 📑 Contenido de Esta Nota
> ```toc
> min_depth: 1
> max_depth: 3
> ```

> [!abstract]- 🧠 **1.0 Principios de funcionamiento (rocket + convección + separación de humo)**  
> Esta sección explica **por qué** el secador rocket es la solución preferida en trópico húmedo, y **qué mecanismos físicos** hacen que funcione incluso con humedad exterior alta. Es la base conceptual para construir bien (y para corregir fallos).

---

> [!abstract]- 🌧️ **1.1 Problema del trópico húmedo: por qué el secado solar falla**  
> En condiciones típicas de Costa/Amazonía (Ecuador) se combinan:
> 
> - Humedad relativa exterior alta (frecuente **70–95%**).
> - Nubes y lluvias intermitentes.
> - Noches con rocío y condensación.
> 
> En secado solar, el objetivo real no es “poner al sol”, sino lograr:
> 
> - **Evaporación sostenida** (calor constante).
> - **Extracción del vapor** (flujo constante).
> 
> Cuando el aire ambiente ya está “cargado” de agua, el vapor que sale del alimento:
> 
> - se queda alrededor del producto (microclima saturado),
> - o recondensa al bajar la temperatura,
> - o se revierte cuando cae el sol.
> 
> **Efecto práctico observado en campo (típico):**
> 
> - El alimento parece secarse en superficie durante el día.
> - En la noche se humedece nuevamente.
> - En 24–72 horas aparece olor a fermentación o moho, especialmente en frutas dulces (bayas) por:
>     - alta humedad,
>     - azúcar disponible,
>     - microbiota natural (levaduras/mohos).
> 
> **Conclusión operativa:** en trópico húmedo, el secado solar “abierto” tiene una tasa alta de fracaso. La solución robusta es un secador de **convección** con fuente térmica controlable (rocket).

---

> [!abstract]- 💨 **1.2 Qué significa “secador de convección” en este NPE**  
> Un secador de convección es un sistema donde:
> 
> - se calienta aire,
> - el aire circula a través del alimento,
> - el aire sale llevando humedad,
> - el alimento pierde agua hasta llegar a humedad residual segura (según [[NPE-6.1.0]]).
> 
> **Convección natural vs inducida**
> 
> - Convección natural: el aire caliente sube (sin ventilador).
> - Convección inducida: se usa ventilador o diseño que acelera tiro.
> 
> En este NPE, el flujo puede ser:
> 
> - **inducido por chimenea** (la más común y resiliente),
> - o asistido por ventilador (si hay electricidad disponible, mejora mucho).

---

> [!abstract]- 🔥 **1.3 Rocket stove: combustión eficiente y estable**  
> La estufa rocket se usa porque maximiza:
> 
> - temperatura de combustión,
> - estabilidad del tiro,
> - eficiencia del combustible,
> - reducción de humo (si está bien construida y la leña está seca).
> 
> **Por qué importa “menos humo” para un secador:**
> 
> - Aun si el diseño separa humo, una combustión sucia:
>     - produce hollín excesivo en intercambiador,
>     - reduce transferencia de calor,
>     - aumenta riesgo de fugas por presión irregular,
>     - obliga a mantenimiento frecuente.
> 
> **En un rocket bien afinado:**
> 
> - el humo visible se reduce,
> - el calor útil aumenta,
> - el sistema es más predecible.

---

> [!abstract]- 🧱 **1.4 Componentes de un rocket (modelo funcional)**  
> Este NPE trabaja con dos geometrías típicas:
> 
> - **Rocket tipo L:** simple de construir, buena para prototipos.
> - **Rocket tipo J:** mejor tiro, mejor combustión, más estable.
> 
> **Componentes clave (cualquiera de los dos):**
> 
> - **Feed (alimentación):** por donde entra leña y aire.
> - **Burn tunnel (túnel):** donde ocurre la combustión principal.
> - **Riser (elevador):** chimenea interna aislada que acelera combustión.
> - **Salida hacia intercambiador:** gases calientes pasan a transferir calor.
> - **Chimenea de humo:** expulsa gases al exterior.

---

> [!abstract]- 🧭 **1.5 Regla inviolable: separación humo/alimento**  
> En este protocolo:
> 
> - el secador NO es “ahumador”,
> - no se busca sabor a humo,
> - se busca **aire limpio** caliente.
> 
> Por tanto:
> 
> - el humo debe quedar confinado al circuito: rocket → intercambiador → chimenea de humo.
> - el aire que toca alimentos debe venir de: exterior → calentamiento indirecto → cámara → exterior.
> 
> **Si esta separación falla:**
> 
> - el alimento puede contaminarse,
> - la operación se vuelve peligrosa y/o de mala calidad,
> - la conservación se compromete.

---

> [!abstract]- 🧩 **1.6 Mermaid: doble circuito (humo vs aire limpio)**



```mermaid
flowchart LR
  subgraph Circuito_Humo["Circuito 1: HUMO<br>(NO toca alimentos)"]
    direction LR
    R[Rocket] --> HX1[Intercambiador<br>gases calientes]
    HX1 --> CH[Chimenea exterior]
  end

  subgraph Circuito_Aire["Circuito 2: AIRE LIMPIO<br>(sí toca alimentos)"]
    direction LR
    IN[Aire exterior] --> HX2[Intercambiador<br>aire limpio]
    HX2 --> CAM[Cámara de secado]
    CAM --> OUT[Salida aire húmedo]
  end

  HX1 -.-x|Transferencia<br>de calor| HX2
  
  style Circuito_Humo fill:#f8d7da,stroke:#721c24
  style Circuito_Aire fill:#d4edda,stroke:#155724
  style R fill:#dc3545,color:white
  style HX1 fill:#dc3545,color:white
  style HX2 fill:#28a745,color:white
  style CAM fill:#28a745,color:white
```

---

> [!abstract]- 🌡️ **1.7 Concepto crítico: “aire caliente = aire relativamente más seco”**  
> Aunque el aire exterior tenga alta humedad absoluta, al calentarlo:
> 
> - aumenta su capacidad de contener vapor,
> - baja su humedad relativa,
> - se vuelve “más sediento” de agua.
> 
> Esto permite secar incluso con HR exterior alta.
> 
> **Tabla conceptual (no requiere cálculos exactos)**
> 
> |Aire exterior|Si lo calientas sin añadir agua|Efecto práctico|
> |---|---|---|
> |28°C y 85% HR|lo subes a 50°C|HR efectiva baja mucho, seca mejor|
> |26°C y 95% HR|lo subes a 55°C|se vuelve posible secar, pero requiere más flujo|
> 
> **Regla práctica:** en trópico húmedo, el éxito no está solo en “más calor”, sino en “calor + flujo”.

---

> [!abstract]- 🧯 **1.8 Riesgos físicos del proceso (por qué hay control)**
> 
> - Si la temperatura es muy alta, el alimento:
>     - se cocina,
>     - oscurece,
>     - pierde aroma,
>     - puede formar “costra” exterior (case hardening) que atrapa humedad interna.
> - Si la temperatura es baja pero el flujo es malo:
>     - fermenta,
>     - se enmohece,
>     - se pierde el lote.
> 
> El secador rocket es un motor potente: necesita control.

---

## 2.0 🎯 Parámetros técnicos objetivo (diseño y operación)

> [!abstract]- 🎛️ **2.0 Parámetros técnicos: por qué deben definirse antes de construir**  
> Diseñar un secador sin parámetros es como construir una olla sin saber si cocinarás sopa o pan.
> 
> Aquí definimos:
> 
> - Rango térmico objetivo (40–60°C típico).
> - Límite superior para proteger nutrientes y ura.
> - Necesidades de flujo.
> - Señales de saturación de humedad.
> 
> Esto permite:
> 
> - dimensionar chimeneas y salidas,
> - definir número de bandejas,
> - incluir compuertas,
> - evitar rediseños caros.

---

> [!abstract]- 🌡️ **2.1 Temperatura objetivo por alimento (tabla de consulta)**
> 
> |Producto / categoría|Objetivo|Máximo|Comentarios operativos|
> |---|---|---|---|
> |Bayas (fresas/frambuesas/moras)|45–58°C|60°C|protege color (antocianinas), evita caramelizar|
> |Arándanos|50–60°C|62°C|con checking; sin checking requiere más tiempo|
> |Cuero de frutas|57–60°C constante|63°C|la constancia evita bordes duros y centro húmedo|
> |Verduras densas|50–60°C|63°C|iniciar más bajo reduce case hardening|
> |Hojas/hierbas|35–45°C|50°C|volatiliza aromas si es alto|
> 
> Nota de integración: para punto final y humedad residual usar [[NPE-6.1.0]] y [[NPE-6.1.2]].

---

> [!abstract]- 🌬️ **2.2 Flujo de aire: metas y síntomas**  
> No hay una cifra universal de “m³/h” para un secador artesanal, pero sí señales claras:
> 
> **Señales de flujo suficiente:**
> 
> - Aire sale por arriba perceptiblemente caliente.
> - No hay condensación en techo interno.
> - Olor a alimento se percibe en la salida (vapor real).
> 
> **Señales de flujo insuficiente:**
> 
> - Condensación visible (gotas) dentro.
> - Producto “suda” y permanece pegajoso por horas.
> - Secado se estanca en mitad del proceso.
> 
> **Regla:** si aparece condensación, tu secador está actuando como “caja de vapor”, no como secador.

---

> [!abstract]- 🧭 **2.3 Control operativo (tres perillas)**  
> En operación real, controlas:
> 
> 1. **Combustible** (cantidad, tamaño, humedad)
> 2. **Entrada de aire** (tiro y compuerta del rocket)
> 3. **Salida superior** (ventilación de cámara)
> 
> Relación:
> 
> - Más combustible + más aire → más calor (pero requiere salida).
> - Menos salida → sube temp pero puede saturar humedad (peligro).
> - Más salida → baja temp pero acelera extracción (a veces mejora secado).
> 
> Objetivo: equilibrio.

---

> [!abstract]- 💧 **2.4 Diseño para HR exterior >70%**  
> Implicaciones:
> 
> - Cámara debe tener buena extracción superior.
> - Puerta debe cerrar (insectos) pero no necesita ser hermética absoluta.
> - El sistema debe evitar rehumedecimiento nocturno:
>     - no dejar producto dentro con sistema apagado si el ambiente es muy húmedo,
>     - o dejar ventilación para que no condense.
> 
> En trópico, muchas pérdidas ocurren “de noche”, no de día.

---

> [!abstract]- 🧪 **2.5 Tabla: “síntoma → ajuste” para calibración inicial**
> 
> |Síntoma en calibración|Lectura probable|Ajuste principal|
> |---|---|---|
> |No sube de 35–40°C|poca potencia / leña húmeda / tiro pobre|secar leña, limpiar ceniza, aumentar tiro|
> |Sube >65°C rápido|exceso potencia / poca salida|reducir carga, abrir salida, regular entrada|
> |Mucho humo al encender|leña húmeda / riser no aislado / geometría mala|usar leña seca, mejorar aislamiento, revisar sección|
> |Cámara con olor a humo|fuga intercambiador|detener, sellar, prueba “cero humo”|

---

## 3.0 🧰 Materiales y herramientas (desarrollado)

> [!abstract]- 🧱 **3.1 Filosofía de materiales en trópico**  
> En clima húmedo:
> 
> - la madera se hincha, se deforma y puede pudrirse si no está protegida,
> - los metales se corroen más rápido,
> - la leña tiende a estar húmeda (hay que planear secado de combustible).
> 
> Por ello se prioriza:
> 
> - mampostería (ladrillo/piedra/adobe estabilizado),
> - metales simples y reemplazables (láminas),
> - componentes modulares (bandejas removibles),
> - techado protector.

---

> [!abstract]- 🧰 **3.2 Tabla de materiales (por subsistema)**
> 
> |Subsistema|Materiales|Función|Fallo típico si falta|
> |---|---|---|---|
> |Rocket núcleo|ladrillo/adobe + mortero/barro + aislamiento|combustión limpia y caliente|humo + baja potencia|
> |Intercambiador|lámina/tambor + sellos|separar humo y aire|contaminación / olor a humo|
> |Chimenea humo|tubo + sombrerete|tiro y seguridad|retorno de humo, CO|
> |Cámara secado|gabinete + malla|higiene e insectos|infestación, polvo, humedad|
> |Bandejas|malla + marco|flujo a través del alimento|secado desigual, pegado|

---

> [!abstract]- 🧱 **3.3 Materiales críticos (lista detallada de compra/acopio)**
> 
> - Ladrillos o adobe (cantidad depende del diseño)
> - Arena y cemento o barro (según técnica)
> - Lámina metálica 1–2 mm (intercambiador y ductos)
> - Malla metálica (bandejas)
> - Tubo chimenea 3”–6” (según tamaño)
> - Tornillos/remaches/alambre
> - Bisagras y cierre (puerta)
> - Malla fina anti insectos (entradas/salidas)
> - Pintura alta temperatura (opcional, exterior metal; nunca interior con contacto alimentario)

---

> [!abstract]- 🛠️ **3.4 Herramientas (detalle con alternativas)**
> 
> |Herramienta|Ideal|Alternativa|Observación|
> |---|---|---|---|
> |Corte metal|amoladora + disco|sierra manual metal|en trópico, proteger metal de corrosión|
> |Perforación|taladro + brocas|punzón + martillo|precisión en ductos mejora sellado|
> |Ensamble|remachadora|tornillos + tuercas|remache resiste vibración|
> |Sellado|masilla alta temp|barro/arena + lámina|sellos deben revisarse periódicamente|
> |Medición|cinta + escuadra|cuerda marcada|errores de sección arruinan tiro|

---

> [!abstract]- 🧪 **3.5 Métodos de sellado (tabla de consulta rápida)**
> 
> |Zona a sellar|Método recomendado|Método alternativo|Señal de éxito|
> |---|---|---|---|
> |Ladrillo-ladrillo|mortero o barro + arena|barro con fibra|no sale humo por juntas|
> |Metal-metal|masilla alta temp + remache|cinta aluminio alta temp|no hay olor, no hay manchas|
> |Metal-mampostería|brida + masilla|barro + aro metálico|presión estable, sin fuga|

---

> [!abstract]- 🧭 **3.6 Prompts para imágenes (materiales y herramientas)**  
> **Prompt 1 (kit de materiales):**  
> “Top-down photo-realistic layout of materials for building a rocket stove food dryer: bricks, metal sheet, chimney pipe, mesh trays, screws, tools, labeled, survival appropriate technology style, high humidity tropical background.”
> 
> **Prompt 2 (herramientas albañilería):**  
> “Instructional illustration showing masonry tools used for building a rocket stove base and combustion tunnel, labeled in Spanish, clean educational style, no logos.”
> 
> **Prompt 3 (sellado y fugas):**  
> “Technical diagram highlighting sealing points in a metal heat exchanger connected to a rocket stove, showing red circles on joints, arrows indicating smoke leakage risks, manual style.”

---

> [!abstract]- 📌 **Cierre de entrega (qué sigue)**  
> En la próxima entrega desarrollaré a nivel “manual de obra”:
> 
> - **4.0 Diseños y dimensiones** con planos ASCII más detallados, listas de corte (cut list) y variantes A/B.
> - **5.0 Construcción paso a paso** (2–3 días) con secuencia de obra, tiempos, control de calidad por etapa, y checklist de “puntos de no retorno”.
> - Mermaid de “árbol de decisiones de diseño” (qué construir según recursos).
> 
> Indica si quieres que el diseño de referencia base sea:
> 
> - **A) Familiar 60×60×120 (6 bandejas)** o
> - **B) Semi-comunitario 80×80×160 (10 bandejas)**  
>     para que los planos y listas de corte queden consistentes desde la siguiente entrega.

> [!abstract]- 📐 **4.0 Diseños recomendados (tres niveles)**  
> Esta sección define arquitecturas, proporciones y planos conceptuales para construir un secador rocket confiable en trópico húmedo. El objetivo no es solo “que caliente”, sino que:
> 
> - genere **aire caliente limpio**,
> - mantenga **flujo constante**,
> - permita **control de temperatura**,
> - y se construya con materiales realistas (Ecuador Costa/Amazonía).

---

> [!abstract]- 🧩 **4.1 Elección del diseño: A vs B vs C**  
> **Diseño A (Recomendado): Intercambiador + gabinete vertical**
> 
> - Separación humo/alimento máxima.
> - Controlable y reproducible.
> - Mejor para uso intensivo y para enseñar a terceros.
> 
> **Diseño B: Ducto largo + gabinete**
> 
> - Construcción puede ser más simple si ya tienes tubo largo.
> - Menos piezas de metal “finas”, pero más longitud.
> - Más sensible a pérdidas térmicas por lluvia/aire.
> 
> **Diseño C: Adaptación tradicional sobre fogón**
> 
> - Se incluye como referencia cultural.
> - No cumple el estándar “sin humo” estrictamente.
> - Solo útil cuando el objetivo sea “secado con humo” (otro protocolo).

---

> [!abstract]- 🌳 **4.2 Mermaid: árbol de decisión (qué diseño construir según recursos)**


```mermaid
graph TD
    A[¿Cero humo?] -->|Sí| B[¿Lámina/tambor?]
    A -->|No| Z[Diseño C]
    
    B -->|Sí| C[Diseño A]
    B -->|No| D[¿Tubo metálico?]
    
    D -->|Sí| E[Diseño B]
    D -->|No| F[Obtener metal o abortar]
```

---

> [!abstract]- 📏 **4.3 Parámetros geométricos no negociables**  
> Independiente del tamaño, hay reglas que si se rompen, el sistema falla:
> 
> 1. **La cámara debe ser “vertical” o con salida alta**
> 
> - Aire caliente entra abajo y sale arriba.
>     
> - Si la salida está al costado bajo, se “corta el flujo”.
>     
> 
> 2. **El intercambiador debe estar sellado**
> 
> - Metal-metal o metal-mampostería sin fugas.
>     
> - Si hay fuga, el humo entra por depresión.
>     
> 
> 3. **El rocket debe mantener sección interna consistente**
> 
> - Cambios bruscos generan turbulencia, humo y baja eficiencia.
>     
> 
> 4. **La chimenea de humo debe tener altura efectiva**
> 
> - Para trópico húmedo: mínimo 2 m, ideal 3 m.
>     
> - Con sombrerete anti-lluvia.
>     
> 
> 5. **La cámara debe tener compuerta/ventilación de salida regulable**
> 
> - El control térmico sin “escape” genera saturación de humedad.
> - En secado, el escape es parte del motor.

---

> [!abstract]- 🧱 **4.4 Diseño A (Recomendado): Intercambiador + gabinete vertical**  
> **Descripción estructural:**
> 
> - Rocket (L o J) produce gases calientes.
> - Esos gases pasan por un canal metálico (interior) y salen a chimenea.
> - Alrededor del canal metálico circula aire limpio, calentándose.
> - Ese aire limpio entra al gabinete por abajo.
> - Dentro del gabinete, sube por bandejas y sale por arriba.
> 
> **Ventaja crítica para trópico húmedo:**  
> incluso con lluvia/HR alta, el flujo de aire caliente puede mantenerse estable bajo techo, sin depender de radiación.

---

> [!abstract]- 🧭 **4.5 Plano conceptual del Diseño A (corte lateral)**


```
CORTE LATERAL (Diseño A)

   (Salida aire húmedo / chimenea superior)
                 ↑
        ┌───────────────────────┐
        │     GABINETE          │
        │  [bandejas 1..N]      │
        │  ░ ░ ░ ░ ░ ░ ░        │
        │  ░ ░ ░ ░ ░ ░ ░        │
        │  ░ ░ ░ ░ ░ ░ ░        │
        └─────────┬─────────────┘
                  │ Aire limpio caliente
                  ▼
        ┌───────────────────────┐
        │  PLENUM / DISTRIBUCIÓN│  (cámara inferior)
        └─────────┬─────────────┘
                  │
                  ▼
        ┌───────────────────────┐
        │ INTERCAMBIADOR        │
        │ ┌───────────────┐     │
Humo --->│ │ Canal de humo │---->│--> Chimenea humo (afuera)
        │ └───────────────┘     │
        │  Aire limpio rodea    │
        └─────────┬─────────────┘
                  │
                  ▼
           ┌─────────────┐
           │ ROCKET (L/J)│
           └─────────────┘
```

---

> [!abstract]- 🧩 **4.6 Diseño B: Ducto largo + gabinete (cuando no hay intercambiador tipo “campana”)**  
> **Descripción:**
> 
> - Rocket expulsa gases calientes por un ducto metálico largo.
> - El ducto pasa por un “túnel de calor” o cámara separada que calienta aire limpio.
> - Es más fácil de improvisar con tubería recuperada.
> 
> **Riesgo:** pérdidas térmicas. En lluvia/aire fresco nocturno, el ducto se enfría, baja potencia útil.

---

> [!abstract]- 🧭 **4.7 Plano conceptual Diseño B (corte lateral simplificado)**



```
CORTE LATERAL (Diseño B)

Rocket -> ducto humo largo (caliente) -> chimenea exterior

Aire limpio entra por cámara alrededor del ducto (sin mezclar)
y luego va al gabinete.

[Gabinete]  ↑ salida aire húmedo
   ▲
   │ aire limpio calentado
┌──┴────────────────────────────┐
│ Cámara de calentamiento (aire) │
│  ┌─────────────────────────┐  │
│  │ Ducto de HUMO caliente   │  │ -> chimenea humo
│  └─────────────────────────┘  │
└───────────────────────────────┘
```

---

> [!abstract]- 📏 **4.8 Tamaños recomendados (A y B)**  
> **Modelo A (Familiar)**
> 
> - Gabinete: 60×60×120 cm
> - Bandejas: 6
> - Separación entre bandejas: 12–15 cm
> - Entrada aire (plenum inferior): 10–15 cm alto
> - Salida superior: abertura regulable 10×10 a 20×20 cm con malla
> 
> **Modelo B (Semi-comunitario)**
> 
> - Gabinete: 80×80×160 cm
> - Bandejas: 10
> - Separación: 12–15 cm
> - Plenum inferior: 15–20 cm alto
> - Salida superior: abertura regulable 15×15 a 25×25 cm con malla

---

> [!abstract]- 📊 **4.9 Tabla: capacidad por bandeja (consultas rápidas)**  
> _Capacidad real depende del grosor, tipo de alimento y espaciado; aquí se sugiere rango “operable” sin sobrecargar._
> 
> |Tipo de alimento|Carga típica por bandeja (60×60)|Carga típica por bandeja (80×80)|Nota crítica|
> |---|---|---|---|
> |Fresas rodajas (4–5mm)|400–700 g frescas|700–1200 g frescas|NO tocarse; 1 capa|
> |Arándanos|600–900 g frescos|1000–1500 g frescos|checking recomendado|
> |Frambuesas/moras|250–500 g frescas|500–900 g frescas|delicadas, espaciado mayor|
> |Cuero (puré)|300–500 ml por bandeja|600–900 ml por bandeja|grosor 5–6mm|
> |Hierbas|100–250 g|200–400 g|mucho volumen, poco peso|
> 
> Regla: la sobrecarga “mata” la convección y sube el riesgo de moho.

---

> [!abstract]- 🧱 **4.10 Dimensiones del rocket: guía de proporción (sin cálculo complejo)**  
> En práctica comunitaria, una sección interna de 10–15 cm es común.
> 
> **Tabla guía (sección interna vs gabinete)**
> 
> |Gabinete|Rocket recomendado|Comentario|
> |---|---|---|
> |60×60×120|10×10 o 12×12 cm|suficiente si hay buen aislamiento|
> |80×80×160|12×12 o 15×15 cm|más carga requiere más flujo térmico|
> 
> Regla práctica: si el gabinete crece, el rocket debe crecer o mejorarse el aislamiento y tiro.

---

> [!abstract]- 🧱 **4.11 Chimeneas: dos chimeneas, dos funciones**  
> En diseño A/B existen dos “salidas”:
> 
> 1. **Chimenea de humo** (gases de combustión)
>     - genera tiro del rocket
>     - debe ir al exterior
> 2. **Salida superior de aire húmedo** (del gabinete)
>     - es el “escape” del secado
>     - debe tener malla anti insectos y/o ducto
> 
> No se deben confundir ni unir.

---

> [!abstract]- 📏 **4.12 Tabla: alturas y ubicaciones recomendadas**
> 
> |Elemento|Recomendación mínima|Recomendación ideal|Por qué|
> |---|---|---|---|
> |Chimenea de humo|2 m|3 m|tiro estable y salida de gases|
> |Gabinete sobre suelo|20 cm|40–60 cm|higiene, menos insectos/humedad|
> |Distancia a madera|1 m|1.5–2 m|seguridad fuego|
> |Salida superior de aire|10×10 cm|20×20 cm regulable|evitar saturación humedad|

---

> [!abstract]- 🧭 **4.13 Plano de gabinete (vista frontal con bandejas)**



```
VISTA FRONTAL (gabinete)

┌─────────────────────────┐
│  Salida superior (malla)│  ← compuerta regulable
├─────────────────────────┤
│ [Bandeja 1]             │
├─────────────────────────┤
│ [Bandeja 2]             │
├─────────────────────────┤
│ [Bandeja 3]             │
├─────────────────────────┤
│ [Bandeja 4]             │
├─────────────────────────┤
│ [Bandeja 5]             │
├─────────────────────────┤
│ [Bandeja 6]             │
├─────────────────────────┤
│ Plenum inferior          │  ← distribuye aire
├───────────┬─────────────┤
│Entrada aire│ Puerta      │
│caliente    │ principal   │
└───────────┴─────────────┘
```

---

> [!abstract]- 🧰 **4.14 Lista de corte (cut list) — Gabinete Modelo A (60×60×120)**  
> _Esta lista asume gabinete de madera con forro interior metálico. Si se hace completamente metálico, cambia la lista pero conserva dimensiones._
> 
> **Estructura (madera o metal):**
> 
> |Pieza|Cantidad|Dimensiones sugeridas|Nota|
> |---|---|---|---|
> |Panel lateral|2|120×60 cm|madera + forro interior|
> |Panel trasero|1|120×60 cm|preferible una pieza|
> |Panel superior|1|60×60 cm|con abertura de salida|
> |Panel inferior|1|60×60 cm|base sobre patas|
> |Marco puerta frontal|1|120×60 cm|con refuerzos|
> |Puerta|1|115×55 cm aprox|según marco real|
> 
> **Carriles para bandejas (listones o perfiles):**
> 
> - 12 carriles (6 niveles × 2 lados), longitud 55–58 cm
> - Separación vertical 12–15 cm
> 
> **Bandejas:**
> 
> - 6 marcos 55×55 cm (malla en el centro)
> 
> **Plenum inferior:**
> 
> - altura interna 10–15 cm
> - divisor/deflector opcional para repartir aire

---

> [!abstract]- 🧰 **4.15 Lista de corte (cut list) — Gabinete Modelo B (80×80×160)**  
> **Estructura:**
> 
> |Pieza|Cantidad|Dimensiones sugeridas|Nota|
> |---|---|---|---|
> |Panel lateral|2|160×80 cm|reforzar por altura|
> |Panel trasero|1|160×80 cm|o 2 piezas 160×40|
> |Panel superior|1|80×80 cm|salida regulable mayor|
> |Panel inferior|1|80×80 cm|base firme|
> |Marco puerta|1|160×80 cm|bisagras robustas|
> |Puerta|1|155×75 cm aprox|según marco real|
> 
> **Carriles:**
> 
> - 20 carriles (10 niveles × 2 lados), longitud 75–78 cm
> 
> **Bandejas:**
> 
> - 10 marcos 75×75 cm
> 
> **Plenum inferior:**
> 
> - altura interna 15–20 cm

---

> [!abstract]- 🧲 **4.16 Lista de corte — Lámina metálica (intercambiador y ductos)**  
> _Las medidas exactas dependen del intercambiador elegido (placa vs campana vs tambor). Aquí se propone dos rutas:_
> 
> **Ruta 1 (Tambor metálico como campana de intercambio):**
> 
> - 1 tambor metálico limpio (ideal 55 gal / 200 L)
> - 2–4 bocas: entrada/salida humo + entrada/salida aire limpio
> - 1 placa metálica para base/soporte
> 
> **Ruta 2 (Caja intercambiadora con lámina):**
> 
> - 2 paneles 60×40 cm (laterales)
> - 2 paneles 40×40 cm (tapas)
> - 1 canal interno de humo (tubo o caja) 10–15 cm sección
> - bridas y tornillería
> 
> **Nota:** en trópico, el tambor como campana suele ser más fácil de conseguir y más rápido de ensamblar.

---

> [!abstract]- 🧭 **4.17 “Mapa de calor” esperado dentro del gabinete**  
> En la mayoría de gabinetes verticales:
> 
> - parte baja: más caliente (entrada),
> - centro: estable,
> - parte alta: puede bajar algo por evaporación y pérdida al salir.
> 
> Esto implica:
> 
> - rotación de bandejas (si no hay ventilador),
> - monitoreo de “bandejas críticas” (arriba y abajo).

---

> [!abstract]- 🔁 **4.18 Mermaid: gradiente térmico y rotación de bandejas**


```mermaid
graph TB
  A[Entrada aire caliente] --> B[Bandejas inferiores: +temp]
  B --> C[Bandejas medias: temp estable]
  C --> D[Bandejas superiores: temp variable]
  D --> E[Salida aire húmedo]

  R[Rotación recomendada] --> B
  R --> D
```

---

> [!abstract]- 🧯 **4.19 Integración de seguridad contra incendio (diseño)**  
> Reglas de diseño:
> 
> - Escudo térmico (lámina) entre intercambiador/rocket y gabinete si están cercanos.
> - Cámara no debe recibir llama directa.
> - Evitar que el gabinete sea “estructura portante” del rocket; mejor que sean módulos separados unidos por ducto.
> - Piso alrededor de rocket sin madera ni plástico.
> 
> **Tabla: distancias recomendadas**
> 
> |Elemento caliente|Distancia a madera|Distancia a plástico|Nota|
> |---|---|---|---|
> |Rocket núcleo|100 cm|150 cm|mejor con escudo térmico|
> |Ducto de humo|30–50 cm|100 cm|ducto puede superar 200°C|
> |Intercambiador exterior|20–40 cm|80–100 cm|depende de aislamiento|

---

> [!abstract]- 🧭 **4.20 Prompts para imágenes (planos, diagramas y renders del capítulo 4)**  
> **Prompt A (blueprint del modelo A):**  
> “Blueprint technical drawing of a 60x60x120 cm vertical food drying cabinet with 6 mesh trays, bottom hot air plenum, top adjustable vent with insect mesh, front door, dimensions annotated in Spanish, clean schematic style.”
> 
> **Prompt B (blueprint del modelo B):**  
> “Blueprint technical drawing of an 80x80x160 cm vertical drying cabinet with 10 trays and a larger top exhaust vent, labeled, Spanish annotations, high detail, workshop manual style.”
> 
> **Prompt C (sistema completo con flujos):**  
> “Technical schematic showing full rocket stove dryer system: rocket stove, sealed heat exchanger, clean hot air duct, vertical cabinet, smoke chimney and separate moist air outlet, arrows color-coded (red smoke, yellow clean hot air, blue moist exhaust), Spanish labels, manual style.”
> 
> **Prompt D (foto realista bajo techo tropical):**  
> “Photo-realistic image of a small tropical covered outdoor kitchen with a masonry rocket stove connected to a metal heat exchanger and a tall drying cabinet, rain outside, humid environment, safe chimneys, no people.”

---

> [!abstract]- ✅ **Checkpoint del capítulo 4 (antes de pasar a construcción)**  
> Antes de construir (capítulo 5), debes haber decidido:
> 
> - Diseño A o B.
> - Tamaño (Modelo A o B).
> - Ubicación física y ruta de chimenea.
> - Material principal del gabinete (madera forrada vs metal).
> - Tipo de intercambiador (tambor campana vs caja metálica).
> 
> Si esto no está definido, la construcción se vuelve improvisación y aparecen fugas y fallos térmicos.

---

> [!abstract]- 🌡️ **6.0 Calibración y control de temperatura (operación segura)**  
> Este capítulo convierte una construcción en una máquina confiable. La calibración busca 4 resultados simultáneos:
> 
> 1. **Sin humo** en cámara de secado (seguridad alimentaria).
> 2. **Temperatura estable** dentro del rango objetivo (calidad + seguridad).
> 3. **Flujo suficiente** (evitar saturación de humedad).
> 4. **Repetibilidad** (que mañana funcione igual).
> 
> En trópico húmedo, la calibración es tan importante como la construcción, porque:
> 
> - la leña cambia (humedad),
> - el viento cambia (tiro),
> - la lluvia enfría ductos,
> - la carga de alimento cambia (libera vapor).

---

## 6.1 🧪 Instrumentación mínima (tres niveles)

> [!abstract]- 🧰 **6.1 Instrumentación mínima**  
> La medición no es lujo: en un sistema con fuego es control de riesgo.
> 
> **Niveles:**
> 
> - **Nivel 1 (Ideal):** termómetro(s) + higrómetro + registro.
> - **Nivel 2 (Intermedio):** termómetro simple + observación sistemática.
> - **Nivel 3 (Emergencia):** método de mano + pruebas del alimento + disciplina extrema.

---

> [!abstract]- 🌡️ **6.1.1 Tabla: instrumentación por nivel**
> 
> |Nivel|Instrumentos|Qué puedes controlar|Riesgos|
> |---|---|---|---|
> |**Ideal**|2–3 termómetros (entrada/centro/salida) + higrómetro + reloj|temperatura estable + detectar gradientes|bajo|
> |**Intermedio**|1 termómetro (centro) + reloj|mantener rango aproximado|medio (zonas calientes/frías)|
> |**Emergencia**|prueba de mano + inspección + test del frasco|solo aproximación|alto (sobre/sub-secado)|

---

> [!abstract]- 🌡️ **6.1.2 Ubicación correcta de sensores**  
> Colocar termómetro “donde no sirve” da una falsa sensación de control.
> 
> **Puntos recomendados:**
> 
> - **T1: Entrada de aire caliente (plenum inferior)** → indica potencia real.
> - **T2: Centro de cámara (bandejas medias)** → indica condiciones promedio de secado.
> - **T3: Salida superior (escape)** → indica saturación + energía remanente.
> 
> Si solo tienes 1:
> 
> - colócalo en bandeja media, zona central, no pegado a paredes.

---

> [!abstract]- 🧭 **6.1.3 Diagrama: puntos de medición (ASCII)**



```
VISTA LATERAL (mediciones)

   Salida aire húmedo (T3)
            ↑
   ┌──────────────────┐
   │  Bandejas altas   │
   │  (zona variable)  │
   ├──────────T2───────┤  ← centro cámara (promedio)
   │  Bandejas medias  │
   ├──────────────────┤
   │  Plenum inferior  │  ← entrada aire caliente (T1)
   └──────────T1───────┘
```

---

## 6.2 🛑 Prueba “cero humo” (OBLIGATORIA)

> [!abstract]- 🛑 **6.2 Prueba “cero humo” (antes de secar alimentos)**  
> Esta prueba valida el principio más importante del NPE: **humo NO toca alimento**.
> 
> **No se negocia.** Si falla, el secador no es apto para conservación de alimentos bajo estándar NPE.

---

> [!abstract]- 🧪 **6.2.1 Prueba 0: inspección estática (sin fuego)**  
> Antes de encender:
> 
> - revisa juntas del intercambiador,
> - busca orificios, remaches sueltos,
> - revisa uniones ducto–gabinete,
> - revisa que la chimenea de humo no tenga retorno hacia la cámara.
> 
> **Checklist:**
> 
> - [ ]  No hay agujeros visibles hacia el gabinete
> - [ ]  No hay puntos “sin sello” metal–metal
> - [ ]  No hay grietas en mampostería cerca del intercambiador
> - [ ]  Ducto de aire limpio no comparte piezas con ducto de humo

---

> [!abstract]- 🧪 **6.2.2 Prueba 1: paño blanco detector (método recomendado)**  
> **Material:**
> 
> - 1 paño blanco limpio (ideal algodón), ligeramente húmedo
> - 1 gancho o cuerda para colgarlo dentro sin tocar paredes
> 
> **Procedimiento:**
> 
> 1. Enciende rocket y estabiliza 15 min.
> 2. Cierra gabinete como en operación real.
> 3. Cuelga el paño blanco en el centro (zona T2).
> 4. Deja operar 30–45 min.
> 5. Retira paño y evalúa:
>     - olor (humo/creosota),
>     - manchas gris/negro,
>     - color amarillento (alquitrán).
> 
> **Criterio:**
> 
> - ✅ Aprobado: paño sin olor y sin manchas.
> - ❌ Fallo: olor a humo o manchas → fuga.

---

> [!abstract]- 🧪 **6.2.3 Tabla: interpretación del paño**
> 
> |Observación|Interpretación|Acción|
> |---|---|---|
> |Paño limpio, olor neutro|Separación correcta|aprobar y continuar|
> |Olor leve a humo, sin manchas|microfuga o retorno|localizar, sellar, repetir prueba|
> |Manchas grises/negras|fuga directa de partículas|detener, rearmar junta crítica|
> |Amarillo/aceitoso|creosota/tar|fuga + combustión sucia|

---

> [!abstract]- 🧪 **6.2.4 Prueba 2: “olfato del gabinete” (rápida pero no suficiente)**
> 
> - Útil como alerta, no como certificación.
> - Si huele a humo: fallo.
> - Si no huele: aún se requiere prueba del paño para confirmar.

---

## 6.3 🧯 Prueba de fugas y diagnóstico (cuando falla el “cero humo”)

> [!abstract]- 🧯 **6.3 Diagnóstico sistemático de fugas**  
> Si hay humo en cámara, normalmente ocurre por:
> 
> - microfugas en intercambiador,
> - depresión en gabinete que “chupa” aire desde zonas contaminadas,
> - chimenea de humo con tiro pobre que empuja humo hacia atrás,
> - codos/obstrucciones en chimenea.

---

> [!abstract]- 🧪 **6.3.1 Prueba con humo visible dirigido**  
> **Objetivo:** ver por dónde entra el humo.
> 
> **Método seguro:**
> 
> 1. Genera humo en el circuito de humo (rocket) usando leña húmeda solo por 10–20 s.
> 2. Observa con luz lateral (linterna) si aparece humo en zonas de gabinete.
> 3. Recorre las juntas exteriores del intercambiador.
> 
> **Nota:** no usar químicos; solo biomasa.

---

> [!abstract]- 🧪 **6.3.2 Método con incienso (detectar succión/retorno)**  
> **Objetivo:** detectar si el gabinete está chupando aire desde un punto indebido.
> 
> Procedimiento:
> 
> - Con sistema funcionando, acerca incienso al exterior de juntas.
> - Si el humo del incienso es absorbido hacia una junta → ahí hay depresión/entrada de aire.
> - Esto no confirma humo, pero marca rutas de flujo.

---

> [!abstract]- 🧰 **6.3.3 Tabla: “zona probable de fuga”**
> 
> |Síntoma|Zona probable|Causa típica|Reparación|
> |---|---|---|---|
> |Humo solo al inicio|intercambiador cerca del feed|combustión sucia inicial|encendido correcto + sellos|
> |Humo constante|junta metal-metal|remache flojo / sin masilla|re-sellar, reforzar|
> |Olor a humo cuando cierras salida superior|gabinete en depresión|salida insuficiente|abrir salida, mejorar tiro|
> |Humo en días de lluvia|enfriamiento chimenea|tiro cae|aumentar altura, aislar, sombrerete|

---

> [!abstract]- 🧱 **6.3.4 Reparaciones típicas (sin rehacer todo)**
> 
> - Re-sellar con masilla alta temperatura.
> - Añadir “segunda piel” metálica (placa) cubriendo junta.
> - Cambiar orientación de ducto para evitar que el gabinete succione desde cerca del humo.
> - Aumentar altura de chimenea de humo.
> - Reducir codos o hacer radio amplio.
> 
> Regla: “Parche sin prueba” no sirve. Siempre repetir prueba paño.

---

## 6.4 🎛️ Control térmico (estabilización 40–60°C)

> [!abstract]- 🎛️ **6.4 Control térmico: cómo estabilizar sin saturar humedad**  
> La temperatura depende de:
> 
> - potencia del rocket,
> - superficie del intercambiador,
> - pérdidas térmicas (lluvia/aire),
> - flujo (ventilación superior).
> 
> El error más común es intentar controlar temperatura solo “cerrando” ventilación.  
> Eso sube temperatura, pero también:
> 
> - reduce extracción de vapor,
> - aumenta humedad interna,
> - empeora secado,
> - puede provocar condensación y moho.

---

> [!abstract]- 🎚️ **6.4.1 Las 3 perillas (procedimiento correcto)**
> 
> 1. **Combustible**
> 
> - leña más fina = respuesta rápida
>     
> - leña más gruesa = estabilidad pero menos control
>     
> - leña húmeda = humo + baja potencia + hollín
>     
> 
> 2. **Aire del rocket (compuerta o control de feed)**
> 
> - más aire (sin exceso) = combustión más caliente
>     
> - demasiado aire puede enfriar si la cámara no retiene calor
>     
> 
> 3. **Salida superior del gabinete**
> 
> - abrir aumenta flujo, suele bajar temp pero mejora secado
> - cerrar aumenta temp pero puede saturar humedad (peligro)

---

> [!abstract]- 🌡️ **6.4.2 “Arranque en 3 fases” (para evitar case hardening y saturación)**  
> **Fase A — Calentamiento del sistema (sin alimento o con poca carga)**
> 
> - 10–20 min
> - objetivo: estabilizar tiro y calentar intercambiador
> 
> **Fase B — Entrada al rango objetivo**
> 
> - ajustar combustible para llegar a 45–55°C según alimento
> 
> **Fase C — Estabilización**
> 
> - mantener 40–60°C con ventilación suficiente
> - registrar cada 15–30 min al inicio

---

> [!abstract]- 🧾 **6.4.3 Tabla: control rápido por lectura térmica**
> 
> |Lectura|Interpretación|Ajuste recomendado|
> |---|---|---|
> |<40°C sostenido|potencia insuficiente|leña más seca/fina, limpiar ceniza, mejorar tiro|
> |40–50°C estable|rango bueno para inicio|mantener, vigilar flujo|
> |50–60°C estable|rango óptimo general|mantener, rotar bandejas|
> |>60°C sostenido|riesgo bayas/cuero|abrir salida, reducir combustible|
> |>65°C|sobrecalentamiento|detener/descargar potencia y re-calibrar|

---

## 6.5 🗺️ “Mapa térmico” del gabinete (medir y corregir gradientes)

> [!abstract]- 🗺️ **6.5 Mapa térmico: cómo saber si unas bandejas secan más rápido**  
> Los gabinetes verticales suelen tener gradiente:
> 
> - bandejas inferiores más calientes,
> - superiores más frías.
> 
> Esto se corrige con:
> 
> - deflectores en plenum,
> - rotación programada,
> - ventilación adecuada,
> - (opcional) ventilador resistente al calor fuera de la cámara.

---

> [!abstract]- 🧪 **6.5.1 Procedimiento para mapear temperaturas (sin alimento)**
> 
> 1. Poner termómetro en bandeja inferior (zona central).
> 2. Luego moverlo a bandeja media y alta (cada 10 min).
> 3. Registrar lecturas con sistema estable.
> 
> **Resultado esperado:**
> 
> - diferencia baja (±3–6°C) en buen gabinete.
> - diferencia alta (>8–10°C) → requiere rotación frecuente o rediseño de plenum.

---

> [!abstract]- 📊 **6.5.2 Tabla: gradiente y respuesta**
> 
> |Diferencia (inferior vs superior)|Estado|Acción|
> |---|---|---|
> |0–3°C|excelente|rotación mínima|
> |4–6°C|aceptable|rotación cada 2–3 h|
> |7–10°C|problema|deflector + salida ajustada + rotación 1–2 h|
> |>10°C|crítico|plenum mal distribuido / ducto mal ubicado|

---

> [!abstract]- 🔁 **6.5.3 Mermaid: rutina de rotación por gradiente**


```mermaid
graph TD
    A[Medir gradiente] --> B{T ≤ 3°C?}
    B -->|Sí| C[Mínima rotación]
    B -->|No| D{T ≤ 6°C?}
    D -->|Sí| E[Rotar 2-3h]
    D -->|No| F{T ≤ 10°C?}
    F -->|Sí| G[Rotar 1-2h + ajustes]
    F -->|No| H[Rediseñar sistema]
    
    C --> Z[Continuar proceso]
    E --> Z
    G --> Z
    H --> Z[Reevaluar]
```

---

## 6.6 💨 Control de flujo (evitar saturación y condensación)

> [!abstract]- 💨 **6.6 El flujo es el “segundo motor” del secado**  
> En trópico húmedo, el flujo suele ser el limitante real, no el calor.
> 
> **Indicadores de saturación:**
> 
> - condensación en techo interno,
> - gotitas en paredes,
> - producto permanece “sudado” muchas horas.

---

> [!abstract]- 🧪 **6.6.1 Prueba de saturación (observación directa)**  
> Con el secador operando:
> 
> - abre la puerta 2–3 segundos:
>     - si sale una nube intensa de vapor y cae condensación: flujo insuficiente.
> - revisa techo:
>     - si hay gotitas: salida insuficiente o carga excesiva.
> 
> Corrección:
> 
> - abrir salida superior,
> - reducir carga,
> - aumentar tiro del gabinete (chimenea de aire húmedo).

---

> [!abstract]- 📏 **6.6.2 Tabla: tamaños de salida superior (regla práctica)**
> 
> |Gabinete|Salida mínima|Salida recomendada|Nota|
> |---|---|---|---|
> |60×60×120|10×10 cm|15×15–20×20 cm regulable|con malla|
> |80×80×160|15×15 cm|20×20–25×25 cm regulable|con malla|
> 
> En trópico, casi siempre se usa la salida en el rango alto, luego se regula con compuerta.

---

## 6.7 🔥 Combustible y potencia (control práctico)

> [!abstract]- 🔥 **6.7 Combustible: en trópico húmedo es un sistema aparte**  
> Si el combustible está húmedo:
> 
> - sube humo,
> - baja temperatura,
> - sube hollín,
> - se ensucia intercambiador,
> - falla secado.
> 
> **Por eso, la “gestión de leña” es parte del secador.**

---

> [!abstract]- 🪵 **6.7.1 Tabla: selección de combustible**
> 
> |Combustible|Ventaja|Problema|Uso recomendado|
> |---|---|---|---|
> |ramas finas secas|responde rápido|se consume rápido|ajustes finos|
> |astillas secas|combustión limpia|requiere preparación|operación estándar|
> |leña gruesa|dura más|control más lento|estabilización larga|
> |leña húmeda|fácil de encontrar|humo + hollín|evitar; solo emergencia|

---

> [!abstract]- 🧭 **6.7.2 “Curado de leña” mínimo (trópico)**
> 
> - Almacenar bajo techo con ventilación.
> - Elevar del suelo (palets/piedras).
> - Separar leña “hoy” (seca) de leña “mañana” (en secado).
> 
> Objetivo práctico: que el combustible “suene seco” y sea liviano comparado a recién cortado.

---

## 6.8 🧑‍🏭 Rutinas de operador (modo manual)

> [!abstract]- 🧑‍🏭 **6.8 Rutina estándar de operación (para 8–12h)**
> 
> 1. **Precalentar** 15–20 min.
> 2. **Entrar a rango** (ajustar combustible y aire).
> 3. **Cargar alimento** (cuando T2 esté cerca de objetivo).
> 4. **Monitorear cada 30–60 min** las primeras 3 horas:
>     - temperatura,
>     - salida de vapor,
>     - pegajosidad/condensación.
> 5. **Rotar bandejas** según gradiente (ver 6.5).
> 6. **Ajuste fino** en fase final (más control, menos potencia).
> 7. **Enfriamiento** del alimento antes de pruebas y empaque (según NPE del alimento).

---

> [!abstract]- 🧾 **6.8.1 Tabla de registro de calibración (plantilla rápida)**
> 
> |Tiempo|T1 entrada|T2 centro|T3 salida|Salida abierta (%)|Combustible (tipo/cantidad)|Observaciones|
> |---|---|---|---|---|---|---|
> |0:00|||||||
> |0:15|||||||
> |0:30|||||||
> |1:00|||||||
> |2:00|||||||

---

## 6.9 🧪 Calibración por tipo de alimento (tablas de consulta)

> [!abstract]- 🍓 **6.9.1 Calibración recomendada para bayas**  
> **Objetivo:** evitar >60°C y evitar saturación.
> 
> |Fase|Acción|Temperatura objetivo|Ventilación|
> |---|---|---|---|
> |Precalentar|calentar gabinete vacío|45–50°C|media-alta|
> |Carga|cargar bandejas 1 capa|45–52°C|alta|
> |Medio|secado activo|50–58°C|alta|
> |Final|acabado|55–60°C|media-alta (no baja)|
> 
> Nota: la ventilación rara vez se baja mucho en trópico; se controla más por combustible.

---

> [!abstract]- 🍯 **6.9.2 Calibración recomendada para cuero de frutas**  
> **Objetivo:** 57–60°C constante y flujo uniforme.
> 
> |Fase|Acción|Temperatura objetivo|Ventilación|
> |---|---|---|---|
> |Precalentar|estabilizar|57°C|media|
> |Secado|mantener constante|58–60°C|media|
> |Si bordes secan demasiado|bajar potencia|55–57°C|media (no cerrar demasiado)|
> 
> Regla: el cuero necesita constancia, no picos.

---

> [!abstract]- 🥬 **6.9.3 Calibración recomendada para hierbas**  
> **Objetivo:** secar sin “cocinar” aromas.
> 
> |Fase|Temperatura|Ventilación|Nota|
> |---|---|---|---|
> |Todo el proceso|35–45°C|alta|secan rápido si hay flujo|

---

## 6.10 🧯 Seguridad operativa: CO, incendio y manejo humano

> [!abstract]- ☣️ **6.10.1 Riesgo de CO (monóxido de carbono)**
> 
> - El rocket produce gases peligrosos.
> - Operar solo en área ventilada.
> - No operar dentro de cuarto cerrado.
> - Si hay dolor de cabeza/mareo: detener y ventilar.
> 
> Ideal: detector de CO (si existe).

---

> [!abstract]- 🧯 **6.10.2 Seguridad contra incendio**
> 
> - Mantener zona libre de hojas secas.
> - Tener arena/agua disponible.
> - No usar plásticos como aislamiento cerca del rocket.
> - Escudos metálicos donde haya radiación fuerte.

---

## 6.11 Prompts visuales (refuerzo del capítulo 6)

> [!abstract]- 🖼️ **6.11 Prompts para imágenes**  
> **Prompt 1 (panel de control conceptual):**  
> “Instructional diagram showing the three controls of a rocket stove food dryer: fuel feed rate, primary air intake, and top exhaust vent opening, with arrows and Spanish labels, manual style.”
> 
> **Prompt 2 (mapa térmico):**  
> “Thermal map illustration of a vertical food drying cabinet, showing hotter bottom and cooler top zones, with recommended tray rotation arrows, Spanish annotations, high clarity.”
> 
> **Prompt 3 (prueba paño blanco):**  
> “Educational illustration showing the ‘white cloth smoke contamination test’ inside a food drying cabinet, cloth hanging in the center, rocket stove running outside, clean air path, Spanish labels, simple style.”

---

> [!abstract]- ✅ **Cierre del capítulo 6 (criterios de aprobación antes de secar en serio)**  
> Antes de procesar alimentos de alto riesgo (bayas, carnes, lotes grandes), el sistema debe cumplir:
> 
> - ✅ Prueba paño blanco: sin olor ni manchas (cero humo).
> - ✅ Temperatura controlable 40–60°C (sin picos >65°C).
> - ✅ Flujo suficiente (sin condensación interna sostenida).
> - ✅ Rutina de operador definida (registro y ajustes).
> - ✅ Plan de combustible seco (continuidad).
> 
> Si algo no se cumple: corregir antes de producir.
---
> [!abstract]- 🧩 **7.0 Operación de secado (integración con NPEs)**  
> Este secador resuelve la limitación climática (HR alta, lluvia, noche húmeda), pero **no reemplaza** los protocolos de control de humedad residual, acondicionamiento, higiene y punto final.
> 
> Se integra principalmente con:
> 
> - [[NPE-6.1.0]] — Evaluación y Control de Humedad Residual en Alimentos Deshidratados
> - [[NPE-6.1.2]] — Secado de Bayas y Elaboración de Cuero de Frutas
> - [[PC-6.1]] — Protocolo maestro (teoría)
> - [[PC-6.1-T3]] — (herramientas/técnicas relacionadas)
> 
> **Regla central:** el secador rocket crea un ambiente controlado; el operador determina seguridad y calidad mediante medición y pruebas.

---

## 7.1 🧼 Higiene, inocuidad y pre-requisitos operativos (antes de cargar)

> [!abstract]- 🧼 **7.1 Higiene pre-operación (en trópico es crítico)**  
> En trópico húmedo, el riesgo de contaminación aumenta por:
> 
> - insectos activos,
> - esporas de mohos omnipresentes,
> - superficies húmedas,
> - alimentos que fermentan rápido.
> 
> **Checklist de higiene antes del lote:**
> 
> - [ ]  Bandejas limpias y secas
> - [ ]  Gabinete sin residuos del lote anterior
> - [ ]  Sin olor a humo (cap. 6 “cero humo” aprobado)
> - [ ]  Mallas anti-insectos instaladas
> - [ ]  Superficie de trabajo limpia
> - [ ]  Agua limpia disponible para lavado/sanitización de fruta
> - [ ]  Recipiente para “rechazo” (moho/fermentación) separado

---

> [!abstract]- 🧯 **7.1.1 Seguridad operativa mínima**
> 
> - Operar bajo techo o con protección lluvia.
> - Mantener el área de fuego libre de hojas secas.
> - Mantener niños y mascotas fuera del perímetro.
> - Tener arena/agua al alcance.
> - No operar en interior cerrado por riesgo de CO.

---

## 7.2 🌡️ Parámetros operativos del secador rocket (base)

> [!abstract]- 🌡️ **7.2 Parámetros base del secador rocket**  
> Este secador está diseñado para operar como “secador de convección limpia”:
> 
> - Temperatura de cámara: 40–60°C (según alimento)
> - Flujo continuo: salida superior activa
> - Ajustes por: combustible + aire rocket + ventilación superior
> 
> En trópico, casi siempre funciona mejor:
> 
> - **con ventilación superior relativamente alta**,
> - controlando temperatura por potencia de fuego (no ahogando salida).

---

> [!abstract]- 📊 **7.2.1 Tabla: “configuración base” por fase del lote**
> 
> |Fase del lote|Objetivo|Temperatura típica|Ventilación superior|Acción del operador|
> |---|---|---|---|---|
> |Precalentamiento|estabilizar tiro y paredes|45–55°C|media-alta|15–20 min antes de cargar|
> |Arranque de secado|remover humedad superficial rápido|45–55°C|alta|revisar condensación|
> |Secado activo|extraer agua interna|50–60°C|alta|rotación y registro|
> |Acabado|alcanzar punto final sin cocinar|52–60°C|media-alta|pruebas frecuentes|
> |Enfriamiento|evitar condensación en empaque|N/A|puerta cerrada sin fuego o aireación|esperar antes de evaluar|

---

## 7.3 🧺 Carga del secador: espaciado, bandejas y distribución

> [!abstract]- 🧺 **7.3 Principios de carga (convección efectiva)**  
> En el secador rocket, la convección solo funciona si:
> 
> - el aire puede pasar entre piezas,
> - las bandejas no actúan como “barrera”,
> - la carga no bloquea el flujo.
> 
> **Reglas:**
> 
> - Una sola capa estricta en casi todo (salvo hierbas muy livianas).
> - Piezas NO deben tocarse en bayas/frutas pegajosas.
> - Separar por tamaño: bandejas con piezas similares.

---

> [!abstract]- 📏 **7.3.1 Tabla: espaciado mínimo por alimento**
> 
> |Alimento|Espaciado recomendado|Nota|
> |---|---|---|
> |Fresas rodajas|1–1.5 cm|se pegan fácil|
> |Arándanos|1 cm|necesitan checking para secar rápido|
> |Frambuesas/moras|1.5–2 cm|delicadas; colapsan si se manipulan mucho|
> |Rodajas de plátano|0.5–1 cm|se oscurecen si temp alta|
> |Yuca/camote en láminas|0.5–1 cm|densos, secan lento|
> |Ají/chile|0.5–1 cm|piel puede endurecerse|
> |Hierbas|“suelto” sin amontonar|exceso bloquea aire|

---

> [!abstract]- 🧭 **7.3.2 Diagrama ASCII: carga correcta vs incorrecta**



```
CARGA CORRECTA (1 capa, separadas):
○   ○   ○   ○
  ○   ○   ○
○   ○   ○   ○

CARGA INCORRECTA (tocándose):
○○○○○○○○○○○
○○○○○○○○○○○
```

---

## 7.4 🔁 Rotación de bandejas (rutina estándar)

> [!abstract]- 🔁 **7.4 Rotación (por gradiente térmico)**  
> Si no tienes ventilador interno, casi siempre habrá gradiente:
> 
> - abajo más caliente,
> - arriba más frío.
> 
> **Rutina recomendada (sin ventilador):**
> 
> - cada 2 horas: rotación superior ↔ inferior
> - cada 4 horas: rotación completa (1→N, 2→N-1, etc.)
> - fase final: rotar solo si se detecta desigualdad

---

> [!abstract]- 🔁 **7.4.1 Mermaid: rutina operacional del lote**


```mermaid
graph
  A[Precalentar 15-20 min] --> B[Cargar bandejas]
  B --> C[Hora 1-2: inspección humedad/condensación]
  C --> D{¿Hay condensación?}
  D -- Sí --> E[Abrir salida + reducir carga/ajustar potencia] --> C
  D -- No --> F[Rotar bandejas cada 2h]
  F --> G[Hora 6+: iniciar pruebas punto final]
  G --> H{¿Pasa tests?}
  H -- No --> I[Continuar + revisar cada 30-60 min] --> H
  H -- Sí --> J[Enfriar + pruebas finales + acondicionamiento/almacenamiento]
```

---

## 7.5 🧪 Punto final y control de humedad residual (integración directa)

> [!abstract]- 🧪 **7.5 Punto final: el secador no “garantiza” sequedad**  
> Aunque el secador genere condiciones buenas, la seguridad se confirma con pruebas:
> 
> - **Peso / humedad residual**: [[NPE-6.1.0]]
> - **Pruebas sensoriales**: [[NPE-6.1.0]] + [[NPE-6.1.2]]
> - **Test del frasco** (24h) para bayas: [[NPE-6.1.2]]
> - **Acondicionamiento** (bayas): obligatorio [[NPE-6.1.2]]
> 
> En trópico húmedo, el **test del frasco** se vuelve aún más importante.

---

> [!abstract]- 🧾 **7.5.1 Tabla: qué prueba usar por producto**
> 
> |Producto|Prueba primaria|Prueba secundaria|Prueba definitiva|
> |---|---|---|---|
> |Bayas|táctil + presión|rotura|frasco 24h|
> |Cuero|despegue + tacto central|flexión/enrollado|enfriamiento completo|
> |Verduras densas|rotura (“snap”)|humedad interna|peso/estabilización|
> |Hierbas|desmoronar|crujido|frasco 2–4h|
> 
> Referencias: [[NPE-6.1.0]], [[NPE-6.1.2]]

---

## 7.6 🍓 Operación específica: Bayas (fresas, frambuesas, moras, arándanos)

> [!abstract]- 🫐 **7.6 Bayas: por qué son el “test de calidad” del secador**  
> Las bayas:
> 
> - tienen 84–92% agua,
> - fermentan rápido,
> - son pegajosas,
> - y son sensibles a sobrecalor.
> 
> En trópico, el rocket permite secarlas cuando el solar falla, pero requiere:
> 
> - control térmico fino,
> - flujo constante,
> - sanitización rigurosa.

---

> [!abstract]- 🍓 **7.6.1 Parámetros recomendados (bayas)**
> 
> |Baya|Inicio|Medio|Final|Nota crítica|
> |---|---|---|---|---|
> |Fresas rodajas|45–50°C|52–55°C|55–58°C|evitar >60°C|
> |Arándanos (checking)|50–52°C|55–58°C|58–60°C|checking obligatorio|
> |Frambuesas/moras|45–48°C|50–52°C|52–55°C|delicadas, no manipular|

---

> [!abstract]- 🫐 **7.6.2 “Checking” para arándanos (recordatorio operativo)**  
> En ambiente húmedo, si no haces checking:
> 
> - el secado se vuelve muy largo,
> - aumenta riesgo microbiano.
> 
> Opciones (según [[NPE-6.1.2]]):
> 
> - blanching 30–60 s + hielo 1–2 min
> - checking químico bicarbonato breve
> - congelado previo (si existe)

---

## 7.7 🍯 Operación específica: Cuero de frutas

> [!abstract]- 🍯 **7.7 Cuero: por qué el rocket es ideal**  
> El cuero necesita:
> 
> - temperatura constante,
> - flujo estable,
> - protección contra polvo/insectos,
> - y enfriamiento completo antes de enrollar.
> 
> En trópico, el rocket permite hacerlo incluso cuando llueve.

---

> [!abstract]- 🍯 **7.7.1 Parámetros (cuero)**
> 
> |Variable|Valor|
> |---|---|
> |Grosor extendido|5–6 mm (±1mm)|
> |Temperatura|57–60°C constante|
> |Ventilación|media (pero sin ahogar)|
> |Tiempo típico|6–12 h (depende de carga/humedad puré)|
> |Error fatal|enrollar caliente (moho 48–72h)|

---

## 7.8 🥕 Operación específica: Verduras densas (yuca, camote, zanahoria)

> [!abstract]- 🥕 **7.8 Verduras densas: riesgo de “case hardening”**  
> En secadores con fuego es fácil endurecer exterior y dejar interior húmedo.
> 
> Mitigación:
> 
> - inicio más bajo (45–50°C) con flujo alto,
> - luego subir (55–60°C),
> - cortes uniformes (3–6 mm ideal según protocolo general),
> - prueba de rotura interna.

---

> [!abstract]- 🥕 **7.8.1 Parámetros recomendados (verduras densas)**
> 
> |Producto|Inicio|Medio|Final|Prueba clave|
> |---|---|---|---|---|
> |Zanahoria 4mm|45–50°C|52–55°C|55–60°C|snap + interior seco|
> |Yuca 3–5mm|45–50°C|55°C|55–60°C|interior mate|
> |Camote 4mm|45–50°C|52–55°C|55–60°C|sin brillo interno|

---

## 7.9 🌿 Operación específica: Hierbas y hojas

> [!abstract]- 🌿 **7.9 Hierbas: el rocket debe “bajar potencia”**  
> Hierbas y hojas:
> 
> - secan rápido,
> - pierden aroma si el calor es alto.
> 
> Operación:
> 
> - 35–45°C
> - ventilación alta
> - tiempo corto
> - frascos de verificación 2–4h

---

## 7.10 📊 Rocket vs Solar (comparativa para trópico húmedo)

> [!abstract]- 📊 **7.10 Comparativa: secado solar vs rocket (trópico húmedo)**
> 
> |Factor|Solar (trópico húmedo)|Rocket (este NPE)|
> |---|---|---|
> |Dependencia clima|altísima|baja|
> |Riesgo noche húmeda|muy alto|controlable|
> |Tasa de éxito bayas|baja|alta (si calibrado)|
> |Costos energéticos|“gratis” pero falla|leña/biomasa local|
> |Control temperatura|bajo|medio-alto|
> |Insectos/polvo|alto|bajo (gabinete)|
> |Continuidad anual|mala|buena|

---

## 7.11 🧪 Casos operativos tropicales (sin “recetas”, como procedimiento de secado)

> [!abstract]- 🧪 **7.11 Caso operativo 1: Plátano (rodajas) — lote de calibración**  
> **Objetivo:** primer lote “seguro” para aprender control térmico antes de bayas.
> 
> - Corte: 4–6 mm
> - Inicio: 45–50°C (1–2h)
> - Medio: 52–55°C (3–5h)
> - Final: 55–58°C (1–3h)
> - Pruebas: táctil + condensación en frasco 4h
> 
> Observación: plátano oscurece si hay sobrecalor; sirve como “alarma visual”.

---

> [!abstract]- 🧪 **7.11 Caso operativo 2: Piña (rodajas)**
> 
> - Corte: 5–8 mm
> - Inicio: 45–50°C
> - Medio: 52–55°C
> - Final: 55–58°C
> - Prueba: flexión + frasco
> 
> Nota: piña es muy jugosa; requiere ventilación alta.

---

> [!abstract]- 🧪 **7.11 Caso operativo 3: Ají (mitades)**
> 
> - Partir y retirar semillas si se quiere acelerar
> - Inicio: 45–50°C
> - Medio: 50–55°C
> - Final: 55°C
> - Prueba: paredes secas, sin humedad al presionar
> 
> Nota: si la piel endurece y adentro queda húmedo → bajar inicio y subir flujo.

---

> [!abstract]- 🧪 **7.11 Caso operativo 4: Pescado (advertencia)**  
> Este NPE no cubre seguridad completa de carnes/pescados.
> 
> En trópico húmedo, el secado de pescado requiere protocolos estrictos:
> 
> - salado/curado,
> - control de temperatura,
> - prevención de moscas,
> - control microbiano.
> 
> **Por ahora:** remitir a NPE específico de carnes (si existe en tu sistema). Si se usa, debe ser bajo supervisión y con control estricto; no se recomienda como primer uso del secador.

---

## 7.12 🧾 Registro del lote (operación con disciplina)

> [!abstract]- 🧾 **7.12 Registro mínimo (operación real)**  
> En trópico, la repetibilidad se gana registrando:
> 
> - hora de encendido,
> - temperaturas T1/T2/T3,
> - ajustes de ventilación,
> - cantidad y tipo de leña,
> - hora de rotación,
> - pruebas de punto final,
> - resultado del frasco y acondicionamiento.
> 
> Esto permite construir tu “tabla local” (tu microclima + tu leña + tu secador).

---

> [!abstract]- 🧠 **7.13 Mermaid: flujo operacional completo por lote**

```mermaid
graph TD
    A[Preparar alimento] --> B[Precalentar]
    B --> C[Verificar condiciones]
    C --> D[Cargar bandejas]
    D --> E[Secado + Rotación]
    E --> F[Pruebas]
    F --> G{¿Listo?}
    G -->|No| E
    G -->|Sí| H[Enfriar]
    H --> I[Pruebas finales]
    I --> J[Acondicionar]
    J --> K[Almacenar]
```

---

> [!abstract]- 🖼️ **7.14 Prompts para imágenes (capítulo 7)**  
> **Prompt 1 (carga correcta):**  
> “Instructional image showing correct tray loading in a rocket stove food dryer: single layer fruit slices spaced apart, airflow arrows rising, Spanish labels, clean manual style.”
> 
> **Prompt 2 (rotación de bandejas):**  
> “Diagram showing tray rotation schedule in a vertical drying cabinet: arrows moving top trays down and bottom trays up, time markers every 2 hours, Spanish annotations.”
> 
> **Prompt 3 (rocket vs solar):**  
> “Split-panel illustration comparing tropical solar drying vs rocket stove convection dryer: left panel cloudy humid conditions with mold risk, right panel controlled cabinet with airflow, Spanish labels, educational style.”

---
> [!abstract]- ⚠️ **8.0 Troubleshooting (visión general)**  
> Un secador rocket en trópico es un sistema “vivo” porque:
> 
> - la humedad de la leña cambia,
> - la lluvia enfría ductos,
> - el viento altera tiro,
> - la carga de alimento cambia el vapor generado.
> 
> El troubleshooting se hace por **subsistemas**, no por “sensación”.

---

## 8.1 🧩 Matriz de fallos por subsistema (tabla principal)

> [!abstract]- 🧩 **8.1 Matriz de fallos — Diagnóstico por subsistema**
> 
> |Subsistema|Síntoma|Causa probable|Prueba rápida|Corrección|
> |---|---|---|---|---|
> |Rocket|humo sale por feed|tiro pobre / riser frío|papel atraído débil|aislar riser, aumentar chimenea, leña seca|
> |Rocket|poco calor|leña húmeda / sección grande|no supera 40–45°C|combustible seco y fino, limpiar ceniza|
> |Chimenea humo|retorno de humo|chimenea corta / codos|humo visible cerca del rocket|elevar chimenea, reducir codos, sombrerete|
> |Intercambiador|olor a humo en gabinete|fuga de junta|prueba paño blanco|sellar, rearmar, refuerzo placa|
> |Intercambiador|baja transferencia|hollín/creosota|metal ennegrecido|limpiar, mejorar combustión|
> |Gabinete|condensación interna|salida insuficiente / carga alta|gotas techo|abrir salida, reducir carga, aumentar flujo|
> |Gabinete|secado desigual|plenum deficiente|diferencias >8°C|deflector, rotación, ajustar ducto|
> |Bandejas|alimento pegado|falta antiadherente|se rompe al retirar|papel manteca + aceite imperceptible|
> |Operación|moho post-secado|sub-secado / sin acondicionamiento|frasco con condensación|re-secar + acondicionar, mejorar punto final|

---

## 8.2 🔥 Fallos del rocket (combustión, tiro, potencia)

> [!abstract]- 🔥 **8.2.1 Síntoma: humo sale por el feed**  
> **Causas probables:**
> 
> - riser no aislado (frío),
> - chimenea humo corta,
> - exceso de codos,
> - ceniza acumulada,
> - leña húmeda.
> 
> **Pruebas rápidas:**
> 
> - prueba del papel en el feed (¿hay succión?),
> - observar humo en chimenea (¿sale fuerte?),
> - revisar ceniza en base.
> 
> **Correcciones:**
> 
> - añadir aislamiento al riser,
> - elevar chimenea humo,
> - limpiar ceniza,
> - usar leña más fina y seca.

---

> [!abstract]- 🔥 **8.2.2 Síntoma: no alcanza temperatura (>40°C)**  
> **Causas probables:**
> 
> - combustible húmedo,
> - fuga de calor por ductos expuestos a lluvia,
> - intercambiador con hollín,
> - gabinete demasiado grande para rocket.
> 
> **Prueba rápida:**
> 
> - medir T1 (entrada) y T2 (centro) en operación estable.
> 
> **Corrección:**
> 
> - cambiar combustible,
> - aislar ducto aire limpio,
> - limpiar intercambiador,
> - reducir carga o tiempo (o aumentar potencia/rocket).

---

> [!abstract]- 🧪 **8.2.3 Tabla: “temperatura no sube”**
> 
> |Lectura|Interpretación|Acción inmediata|
> |---|---|---|
> |T1 < 45°C|rocket débil o leña húmeda|leña fina seca, mejorar tiro|
> |T1 60°C pero T2 < 40°C|pérdidas hacia gabinete|aislar ducto, sellar uniones|
> |T2 sube y baja|potencia inestable|regular carga combustible más constante|

---

## 8.3 🧯 Fallos de chimenea de humo (retorno, tiro irregular)

> [!abstract]- 🧯 **8.3.1 Síntoma: humo retorna en días de lluvia**  
> **Causa:** aire frío + lluvia enfría chimenea, baja tiro; además cambios de presión.
> 
> **Pruebas:**
> 
> - ¿ocurre solo con lluvia/viento?
> - ¿chimenea tiene sombrerete anti-lluvia?
> 
> **Correcciones:**
> 
> - instalar sombrerete,
> - aislar el tramo exterior de chimenea,
> - aumentar altura,
> - reducir codos.

---

> [!abstract]- 🧯 **8.3.2 Tabla: chimenea de humo**
> 
> |Problema|Señal|Causa|Solución|
> |---|---|---|---|
> |chimenea corta|humo lento, retorno|tiro insuficiente|+1 m de altura|
> |muchos codos|humo “perezoso”|pérdida de presión|codos suaves o menos|
> |sin sombrerete|lluvia entra|enfriamiento + agua|sombrerete + drenaje|
> |obstrucción|humo sale por feed|nidos/hollín|limpieza + malla anti-aves|

---

## 8.4 🧲 Fallos del intercambiador (fugas y baja transferencia)

> [!abstract]- 🧲 **8.4.1 Síntoma: olor a humo en gabinete**  
> **Causa:** fuga (siempre).
> 
> **Diagnóstico:**
> 
> - prueba paño blanco (cap. 6),
> - inspección de juntas,
> - manchas negras cerca de uniones.
> 
> **Corrección prioritaria (orden):**
> 
> 1. detener uso alimentario,
> 2. sellar juntas críticas,
> 3. reforzar con “placa-cubrejunta” (segunda piel),
> 4. repetir prueba paño blanco.

---

> [!abstract]- 🧲 **8.4.2 Síntoma: baja transferencia (calienta poco)**  
> **Causas:**
> 
> - hollín/creosota como aislante en metal,
> - intercambiador con poca superficie,
> - gases salen demasiado rápido sin “entregar” calor,
> - aire limpio circula muy rápido (no se calienta).
> 
> **Correcciones:**
> 
> - limpiar metal por dentro (circuito humo),
> - aumentar superficie (placas deflectoras internas para humo),
> - ajustar flujo de aire limpio (sin ahogarlo).

---

> [!abstract]- 🧪 **8.4.3 Tabla: diagnóstico del intercambiador**
> 
> |Síntoma|Medición|Causa|Acción|
> |---|---|---|---|
> |T1 muy baja|<45°C|rocket débil|ver 8.2|
> |T1 alta pero T2 baja|T1>60, T2<40|pérdidas / poco intercambio|aislar ducto, aumentar superficie|
> |T1 estable pero olor a humo|olor|fuga|sellar y re-probar|
> |metal “pegajoso” negro|hollín + creosota|combustión sucia|mejorar leña y aire, limpiar|

---

## 8.5 🌫️ Fallos del gabinete (condensación, estancamiento, desigualdad)

> [!abstract]- 🌫️ **8.5.1 Síntoma: condensación en techo/pared**  
> **Causa:** saturación de aire interno (flujo insuficiente o carga excesiva).
> 
> **Acción inmediata:**
> 
> - abrir salida superior,
> - reducir carga por bandeja,
> - aumentar temperatura moderadamente (si está muy baja),
> - revisar que no haya obstrucción en salida.
> 
> **Error común:** cerrar salida para “subir temperatura”. Eso empeora condensación.

---

> [!abstract]- 🌫️ **8.5.2 Tabla: condensación**
> 
> |Condensación|Causa dominante|Solución|
> |---|---|---|
> |gotas grandes|salida muy pequeña|ampliar/abrir salida|
> |niebla ligera|flujo marginal|abrir 10–20% más|
> |solo en noche|enfriamiento externo|aislar gabinete/ductos, operar continuo o retirar producto|

---

> [!abstract]- 🧊 **8.5.3 Síntoma: secado se estanca “a mitad”**  
> **Causa:** cámara se satura; el aire ya no tiene capacidad de absorber más agua.
> 
> **Acciones:**
> 
> - aumentar flujo (abrir salida),
> - rotar bandejas,
> - reducir densidad de carga,
> - incrementar ligeramente temperatura si aún está bajo 55°C (según alimento).
> 
> Nota: esto es común en frutas muy acuosas (piña, guayaba, bayas).

---

> [!abstract]- 🧭 **8.5.4 Síntoma: secado desigual**  
> **Causas:**
> 
> - ducto entra en una esquina (chorro),
> - plenum sin deflector,
> - bandejas muy juntas,
> - gabinete con fugas de aire frío en un lado.
> 
> **Corrección:**
> 
> - instalar deflector,
> - rotación,
> - sellar fugas frías,
> - aumentar separación bandejas.

---

## 8.6 🧺 Fallos en bandejas y carga (pegado, deformación, higiene)

> [!abstract]- 🧺 **8.6.1 Síntoma: bayas se pegan a la bandeja**  
> **Causa:** falta antiadherente o temperatura inicial muy alta.
> 
> **Corrección inmediata:**
> 
> - espátula fina (si se puede),
> - reducir temperatura,
> - usar papel manteca + aceite imperceptible (ver NPE-6.1.2).
> 
> Prevención: para fresas/cuero, el antiadherente es “crítico”.

---

> [!abstract]- 🧺 **8.6.2 Síntoma: bandejas se deforman / no deslizan**  
> **Causa:** madera expande con humedad + calor; rieles muy ajustados.
> 
> **Corrección:**
> 
> - aumentar holgura 2–4 mm por lado,
> - sellar madera exterior,
> - preferir rieles metálicos si es posible.

---

## 8.7 🦟 Fallos por trópico: insectos, mohos, rehumedecimiento nocturno

> [!abstract]- 🦟 **8.7.1 Insectos en cámara o cerca del alimento**  
> **Causa:** malla ausente o puerta con rendijas.
> 
> **Corrección:**
> 
> - instalar doble malla en salida y entradas,
> - mejorar cierre puerta,
> - operar con presión positiva leve (más aire entrando que fugas saliendo).
> 
> Nota: insectos en secado no son “cosméticos”; pueden dejar huevos invisibles.

---

> [!abstract]- 🌙 **8.7.2 Rehumedecimiento nocturno**  
> **Causa:** el aire nocturno húmedo entra al gabinete apagado y condensa.
> 
> **Soluciones:**
> 
> - si el lote no terminó: continuar secado de manera continua (ideal),
> - si se detiene: retirar alimento y guardarlo temporalmente en contenedor protegido, o mantener gabinete con ventilación que evite condensación.
> 
> Riesgo: bayas y frutas dulces son muy vulnerables.

---

## 8.8 🧼 Mantenimiento preventivo (diario, semanal, mensual)

> [!abstract]- 🧼 **8.8 Filosofía de mantenimiento**  
> El secador rocket funciona mejor y más seguro si:
> 
> - el rocket mantiene tiro (sin ceniza acumulada),
> - el intercambiador mantiene transferencia (sin hollín/creosota),
> - el gabinete se mantiene higiénico (sin residuos y sin humedad atrapada),
> - la chimenea no se obstruye (nidos/hojas/hollín).

---

> [!abstract]- 📅 **8.8.1 Mantenimiento diario (cada uso)**
> 
> - [ ]  Retirar ceniza (si hay acumulación)
> - [ ]  Revisar que chimenea no esté bloqueada
> - [ ]  Revisar olor en gabinete (sin humo)
> - [ ]  Limpiar bandejas y secarlas
> - [ ]  Revisar malla anti-insectos
> - [ ]  Guardar leña bajo techo (separar “seca”)
> 
> Nota: la ceniza es el enemigo silencioso del tiro.

---

> [!abstract]- 📅 **8.8.2 Mantenimiento semanal**
> 
> - [ ]  Inspección de juntas del intercambiador (sellos)
> - [ ]  Limpieza ligera del canal de humo (si hay hollín visible)
> - [ ]  Revisar corrosión en ductos
> - [ ]  Verificar funcionamiento de compuertas/puertas
> - [ ]  Revisar tornillos/remaches (vibración térmica afloja)
> 
> En trópico, la corrosión progresa rápido: la inspección semanal ahorra reconstrucción.

---

> [!abstract]- 📅 **8.8.3 Mantenimiento mensual (o cada 30–50 horas de uso)**
> 
> - [ ]  Limpieza profunda del intercambiador (canal de humo)
> - [ ]  Limpieza de chimenea de humo (hollín/creosota)
> - [ ]  Re-sellado preventivo de juntas críticas
> - [ ]  Revisión estructural del rocket (grietas)
> - [ ]  Revisión de base y aislamiento (humedad en aislante = pérdida)
> 
> Si se detecta creosota pegajosa: es señal de combustión sucia (leña húmeda o poco aire).

---

## 8.9 🧪 Hollín y creosota: qué son y por qué importan

> [!abstract]- 🧪 **8.9.1 Hollín vs creosota**
> 
> - **Hollín:** polvo negro seco; reduce transferencia pero se limpia fácil.
> - **Creosota:** residuo negro/marrón pegajoso (alquitrán); es aislante, huele fuerte, inflamable, difícil de limpiar.
> 
> Creosota aparece por:
> 
> - combustión a baja temperatura,
> - leña húmeda,
> - falta de oxígeno.

---

> [!abstract]- 🧪 **8.9.2 Tabla: señales de combustión sucia**
> 
> |Señal|Interpretación|Acción|
> |---|---|---|
> |humo visible constante|combustión incompleta|más aire, leña más seca|
> |olor fuerte a “alquitrán”|creosota|limpiar intercambiador, mejorar combustión|
> |intercambiador pegajoso|condensación + tar|elevar temperatura de combustión|
> |chimenea gotea negro|tar líquido|detener, limpiar, revisar diseño|

---

## 8.10 🧭 Mermaid: flujo de diagnóstico rápido

> [!abstract]- 🧭 **8.10 Diagnóstico rápido (Mermaid)**


```mermaid
graph TD
  A[Problema observado] --> B{¿Huele a humo en gabinete?}
  B -- Sí --> C[Detener uso alimentario] --> D[Probar paño blanco] --> E[Sellar fugas] --> F[Repetir prueba]
  B -- No --> G{¿Hay condensación interna?}
  G -- Sí --> H[Abrir salida / aumentar flujo] --> I[Reducir carga] --> J[Re-evaluar]
  G -- No --> K{¿Temp <40°C?}
  K -- Sí --> L[Leña seca / limpiar ceniza / mejorar tiro]
  K -- No --> M{¿Temp >65°C?}
  M -- Sí --> N[Reducir combustible / abrir salida / aislar ductos]
  M -- No --> O[Revisar desigualdad: plenum/rotación]
```

---

## 8.11 Prompts visuales (fallos y reparaciones)

> [!abstract]- 🖼️ **8.11 Prompts para imágenes**  
> **Prompt 1 (matriz de fallos):**  
> “Technical poster showing a troubleshooting matrix for a rocket stove food dryer: subsystems (rocket, chimney, heat exchanger, cabinet), symptoms, causes, fixes, Spanish labels, clean layout.”
> 
> **Prompt 2 (fuga de humo):**  
> “Cutaway diagram of a heat exchanger with highlighted smoke leak points, showing soot marks near joints, arrows indicating smoke entering clean air channel, Spanish annotations.”
> 
> **Prompt 3 (condensación en gabinete):**  
> “Educational illustration of condensation droplets forming inside a drying cabinet due to insufficient airflow, with recommended solution: open top vent and increase airflow, Spanish labels.”
> 
> **Prompt 4 (limpieza creosota):**  
> “Step-by-step illustration sequence for cleaning soot and creosote from a metal duct/heat exchanger, showing tools (brush, scraper), safety gloves, Spanish labels.”

---
> [!abstract]- ✅ **9.0 Checklists (control operacional)**  
> Este capítulo está diseñado para:
> 
> - imprimir y laminar,
> - usar en campo sin internet,
> - reducir fallos por olvido,
> - permitir auditoría rápida si varias personas operan el secador.
> 
> En trópico húmedo, la disciplina del checklist es la diferencia entre:
> 
> - “funcionó una vez” vs “funciona siempre”.

---

## 9.1 🧱 Checklist de construcción (validación final del equipo)

> [!abstract]- 🧱 **9.1 Checklist final de construcción (antes de operar)**  
> **SITIO Y SEGURIDAD**
> 
> - [ ]  Base no combustible (cemento/ladrillo/piedra)
> - [ ]  Bajo techo o protegido de lluvia
> - [ ]  Distancia mínima a combustibles (madera/plástico) respetada
> - [ ]  Ruta de chimenea humo hacia exterior definida y libre
> - [ ]  Arena/agua disponible para emergencia
> 
> **ROCKET**
> 
> - [ ]  Sección interna consistente (sin estrechamientos bruscos)
> - [ ]  Riser vertical y aislado
> - [ ]  Acceso a limpieza de ceniza disponible
> - [ ]  Encendido probado: tiro estable en 10–15 min
> 
> **CHIMENEA HUMO**
> 
> - [ ]  Altura efectiva mínima 2 m (ideal 3 m)
> - [ ]  Sombrerete anti-lluvia instalado
> - [ ]  Codos mínimos (o radio amplio)
> - [ ]  Sin obstrucciones (malla anti-aves si aplica)
> 
> **INTERCAMBIADOR**
> 
> - [ ]  Montaje firme, sin vibración
> - [ ]  Juntas selladas (metal-metal y metal-mampostería)
> - [ ]  Canal de humo completamente separado del aire limpio
> - [ ]  Acceso de inspección/limpieza planificado
> 
> **DUCTO AIRE LIMPIO**
> 
> - [ ]  Ducto corto, sellado
> - [ ]  No comparte piezas con ducto de humo
> - [ ]  No toma aire desde zona contaminada por humo
> 
> **GABINETE**
> 
> - [ ]  Plenum inferior instalado (distribución de aire)
> - [ ]  Bandejas removibles, separación 10–15 cm
> - [ ]  Salida superior regulable + malla anti insectos
> - [ ]  Puerta cierra correctamente (sin rendijas grandes)
> - [ ]  Superficies internas limpias y lavables (o forro)
> 
> **Bandejas**
> 
> - [ ]  Material apto (sin pintura, sin plástico cerca del calor)
> - [ ]  No se deforman con peso
> - [ ]  Deslizan sin atascarse

---

## 9.2 🧪 Checklist “Cero humo” (certificación de uso alimentario)

> [!abstract]- 🛑 **9.2 Checklist “Cero humo” (OBLIGATORIO antes de cada temporada o después de reparaciones)**
> 
> - [ ]  Inspección visual de juntas (sin fuego)
> - [ ]  Encendido y estabilización 15 min
> - [ ]  Gabinete cerrado como operación real
> - [ ]  Paño blanco ligeramente húmedo colgado en centro (zona T2)
> - [ ]  Operación 30–45 min
> - [ ]  Paño sin olor a humo
> - [ ]  Paño sin manchas grises/negras
> - [ ]  Gabinete sin olor a humo al abrir
> - [ ]  Repetición de prueba si se hizo re-sellado
> 
> **Si alguna casilla falla:**
> 
> - ❌ NO secar alimentos para almacenamiento.
> - ✅ corregir sellos y repetir prueba.

---

## 9.3 🌡️ Checklist de calibración térmica (antes del primer lote)

> [!abstract]- 🌡️ **9.3 Checklist de calibración térmica (sin alimento)**
> 
> - [ ]  Termómetro(s) instalados o método definido
> - [ ]  Medición T1 (entrada), T2 (centro), T3 (salida) si es posible
> - [ ]  Precalentamiento 15–20 min
> - [ ]  T2 llega al rango objetivo (según alimento) sin superar límites
> - [ ]  Ajuste de ventilación superior probado
> - [ ]  No hay condensación interna sostenida
> - [ ]  Registro de 45–60 min completado (temperatura estable)
> 
> **Resultado esperado:**
> 
> - sistema controlable entre 40–60°C (o 35–45°C para hierbas).

---

## 9.4 🧼 Checklist de pre-operación por lote (antes de cargar alimentos)

> [!abstract]- 🧼 **9.4 Pre-operación (antes de cargar)**  
> **HIGIENE**
> 
> - [ ]  Bandejas limpias y secas
> - [ ]  Gabinete limpio y sin residuos
> - [ ]  Mallas anti insectos intactas
> - [ ]  Área de preparación limpia
> - [ ]  Agua limpia disponible
> 
> **EQUIPO**
> 
> - [ ]  Leña seca disponible (separada por tamaños)
> - [ ]  Herramientas para manipular bandejas listas (guantes/tenazas)
> - [ ]  Registro listo (cuaderno/lápiz)
> - [ ]  Prueba de olor: sin humo en gabinete
> 
> **ALIMENTO**
> 
> - [ ]  Selección sin moho/fermentación
> - [ ]  Sanitización aplicada si corresponde (bayas especialmente)
> - [ ]  Superficie escurrida/seca antes de cargar

---

## 9.5 🔥 Checklist durante la operación (rutina del operador)

> [!abstract]- 🔥 **9.5 Durante operación (rutina estándar)**
> 
> - [ ]  Precalentar 15–20 min antes de cargar
> - [ ]  Cargar bandejas sin sobrecargar (1 capa)
> - [ ]  Ventilación superior abierta (no ahogar)
> - [ ]  Monitoreo primeras 3 horas:
>     - [ ]  temperatura estable
>     - [ ]  salida de vapor visible en escape
>     - [ ]  sin condensación interna
> - [ ]  Rotación bandejas según gradiente:
>     - [ ]  cada 2 horas (si no hay ventilador)
> - [ ]  Ajuste de combustible (constancia, no picos)
> - [ ]  Inicio de pruebas de punto final en fase final (ver 9.7)

---

## 9.6 🌙 Checklist de operación nocturna (trópico húmedo)

> [!abstract]- 🌙 **9.6 Operación nocturna y alta humedad (trópico)**
> 
> - [ ]  Plan definido: ¿operación continua o pausa?
> - [ ]  Si se pausa:
>     - [ ]  retirar alimento y proteger (contenedor/bolsa)
>     - [ ]  evitar que se quede en gabinete frío y húmedo
> - [ ]  Si operación continua:
>     - [ ]  combustible suficiente y seguro
>     - [ ]  supervisión programada
> - [ ]  Confirmar que no entra lluvia por salida superior
> - [ ]  Revisar insectos (malla + puerta)

---

## 9.7 ✅ Checklist de punto final (por tipo de alimento)

> [!abstract]- ✅ **9.7 Punto final — BAYAS**
> 
> - [ ]  Enfriar muestra 3–5 min antes de evaluar
> - [ ]  Test táctil: seco, coriáceo, no húmedo
> - [ ]  Arándanos: test de presión (cede y recupera ~70%)
> - [ ]  Test de rotura: interior mate (no brillante)
> - [ ]  Test frasco 24h (definitivo)
> - [ ]  Acondicionamiento 5–7 días (obligatorio)
> 
> **Si hay duda:** secar 2 horas más.

---

> [!abstract]- ✅ **9.7 Punto final — CUERO DE FRUTAS**
> 
> - [ ]  Se despega limpiamente del papel (test primario)
> - [ ]  Centro no se pega al dedo (puede ser levemente “tacky”)
> - [ ]  Flexión 180° sin agrietar
> - [ ]  Enrolla sin pegarse
> - [ ]  Enfriamiento completo 2–4h antes de enrollar (OBLIGATORIO)
> 
> **Si hay duda:** secar 1–2 horas más.

---

> [!abstract]- ✅ **9.7 Punto final — VERDURAS DENSAS**
> 
> - [ ]  Enfriar muestra antes de evaluar
> - [ ]  Test “snap” (rompe con sonido) cuando aplica
> - [ ]  Interior al partir: mate, sin brillo húmedo
> - [ ]  Sin zonas blandas
> - [ ]  (Si se puede) peso estabilizado / comparativa con meta
> 
> **Si hay duda:** extender secado y re-evaluar.

---

> [!abstract]- ✅ **9.7 Punto final — HIERBAS**
> 
> - [ ]  Enfriar muestra
> - [ ]  Se desmorona fácilmente
> - [ ]  Cruje al manipular
> - [ ]  Test frasco 2–4h sin condensación
> 
> Nota: evitar temperatura alta por pérdida de aroma.

---

## 9.8 📦 Checklist post-operación (enfriamiento, acondicionamiento, almacenamiento)

> [!abstract]- 📦 **9.8 Post-operación (después del secado)**
> 
> - [ ]  Apagar fuego y permitir enfriamiento controlado
> - [ ]  Enfriar producto completamente antes de empacar
> - [ ]  Bayas: acondicionar 5–7 días (tapa suelta, inspección diaria)
> - [ ]  Cuero: enfriar 2–4h, enrollar con papel
> - [ ]  Etiquetar: producto + fecha + lote
> - [ ]  Almacenar: fresco, oscuro, seco, hermético
> - [ ]  Programar inspección: semana 1 diaria, luego semanal/mensual (según NPE)

---

## 9.9 🧼 Checklist de mantenimiento (preventivo)

> [!abstract]- 🧼 **9.9 Mantenimiento diario (cada uso)**
> 
> - [ ]  Retirar ceniza acumulada
> - [ ]  Revisar tiro (papel en feed)
> - [ ]  Revisar que no haya humo en zona de aire limpio
> - [ ]  Limpiar bandejas y secarlas
> - [ ]  Revisar mallas anti insectos
> - [ ]  Guardar leña bajo techo
> 
> **Mantenimiento semanal**
> 
> - [ ]  Revisar sellos del intercambiador
> - [ ]  Revisar tornillos/remaches
> - [ ]  Revisar corrosión de ductos
> - [ ]  Limpieza ligera de hollín
> 
> **Mantenimiento mensual (o 30–50h uso)**
> 
> - [ ]  Limpieza profunda intercambiador (canal humo)
> - [ ]  Limpieza chimenea humo
> - [ ]  Re-sellado preventivo de juntas
> - [ ]  Revisar grietas en rocket/mampostería

---

## 9.10 🚨 Protocolo de decisión rápida (una página)

> [!danger]- 🚨 **DECISIÓN RÁPIDA: ¿Puedo secar y almacenar con este secador HOY?**  
> Responde TODAS. Si alguna es NO, NO almacenes.
> 
> 1. ¿El gabinete está libre de olor a humo durante operación? ⬜ SÍ / ⬜ NO
> 2. ¿La prueba de paño blanco (última verificación) no mostró manchas ni olor? ⬜ SÍ / ⬜ NO
> 3. ¿La temperatura T2 se mantiene en el rango del alimento (sin picos >65°C)? ⬜ SÍ / ⬜ NO
> 4. ¿No hay condensación interna sostenida? ⬜ SÍ / ⬜ NO
> 5. ¿El alimento pasa sus pruebas de punto final (según tipo)? ⬜ SÍ / ⬜ NO
> 6. ¿Si son bayas, pasó test del frasco 24h y acondicionamiento? ⬜ SÍ / ⬜ NO
> 
> **Si todas son SÍ:** ✅ Proceder a almacenamiento final  
> **Si alguna es NO:** ❌ Corregir y/o continuar secado, re-evaluar

---

## 9.11 📊 Tablas rápidas de parámetros (consulta inmediata)

> [!abstract]- 📊 **9.11 Tabla rápida — Temperaturas por alimento**
> 
> |Categoría|Rango|Máximo|
> |---|---|---|
> |Bayas|45–58°C|60°C|
> |Arándanos|50–60°C|62°C|
> |Cuero|57–60°C|63°C|
> |Verduras densas|45–60°C|63°C|
> |Hierbas|35–45°C|50°C|

---

> [!abstract]- 📊 **9.11 Tabla rápida — Ventilación superior**
> 
> |Síntoma|Ventilación recomendada|
> |---|---|
> |Condensación interna|abrir más|
> |Temp demasiado alta|abrir más + reducir combustible|
> |Secado lento sin condensación|abrir un poco más + aumentar flujo|
> |Producto se reseca exterior y centro húmedo|subir flujo y bajar inicio térmico|

---

> [!abstract]- 🖼️ **9.12 Prompts para imágenes (checklists y posters imprimibles)**  
> **Prompt 1 (poster checklist):**  
> “Printable one-page checklist poster for operating a rocket stove food dryer in humid tropics, Spanish , sections: pre-operation, operation, finish tests, maintenance, bold icons, clean layout, black and white for printing.”
> 
> **Prompt 2 (decision rapid card):**  
> “Pocket card design ‘Decisión rápida’ for safe food drying storage, Spanish, yes/no boxes, minimalistic survival manual style.”
> 
> **Prompt 3 (parameter quick table):**  
> “Quick reference table poster: drying temperatures and vent settings for berries, fruit leather, dense vegetables, herbs; Spanish; simple grid; printable.”

---

## 10.1 🧾 Plantilla de registro de lote (versión completa)

> [!abstract]- 🧾 **10.1 Plantilla de Registro — Lote (Secador Rocket)**



```Markdown
## NPE-6.1.8 — REGISTRO DE LOTE (SECADOR ROCKET)
LOTE: ____________   FECHA: ___/___/___   OPERADOR: ____________

### 1) EQUIPO (CONFIG_CONFIRMADA)
- Modelo gabinete: A 60×60×120 / B 80×80×160 / Otro: ____________
- Rocket: Tipo L / Tipo J
- Sección interna (cm): ____×____
- Aislamiento riser: perlita / pómez / ceniza / otro: ____________
- Intercambiador: tambor campana / caja metálica / otro: ____________
- Chimenea humo (altura): ____ m    Sombrerete: Sí / No
- Ventilación superior (tamaño): ____×____ cm   Comp puerta: Sí / No

### 2) PRUEBA CERO HUMO (OBLIGATORIA)
- Fecha última prueba paño blanco: ___/___/___
- Resultado: APROBADO / FALLÓ
- Observación (olor/manchas): __________________________________

### 3) PRODUCTO
- Producto: ______________________
- Categoría: bayas / cuero / verdura densa / hierba / otro: ______
- Cantidad fresca total: ________ kg
- Corte / grosor: ________ mm
- Pre-tratamiento: _____________________________________________
- Sanitización (si aplica): vinagre / bicarbonato / otro: _________

### 4) CARGA Y DISTRIBUCIÓN
- Nº bandejas usadas: ________
- Carga por bandeja (aprox): ________ g o ________ ml (cuero)
- Separación entre piezas: ________ cm
- Papel/antiadherente: Sí / No (tipo: ____________________________)

### 5) OPERACIÓN (REGISTRO)
| Hora | T1 entrada °C | T2 centro °C | T3 salida °C | Vent % | Combustible (tipo/cant) | Observaciones |
|------|---------------:|-------------:|-------------:|-------:|--------------------------|--------------|
|      |                |              |              |        |                          |              |
|      |                |              |              |        |                          |              |
|      |                |              |              |        |                          |              |

### 6) ROTACIÓN / EVENTOS
- Rotación bandejas: cada ____ h
- Eventos: (condensación/lluvia/viento/fallo) ____________________

### 7) PUNTO FINAL (según NPE del alimento)
- Bayas: táctil / presión / rotura / frasco 24h / acondicionamiento
- Cuero: despegue / tacto / flexión / enrollado / enfriamiento
- Otros: _______________________________________________

Resultado punto final: APROBADO / CONTINUAR / RECHAZADO

### 8) POST-SECADO
- Enfriamiento completo: Sí / No (tiempo: ____ h)
- Acondicionamiento: Sí / No (días: ____ )  Contenedor: _________
- Empaque final: ________________________________________________
- Ubicación almacenamiento: ______________________________________

### 9) LECCIONES APRENDIDAS
- Qué funcionó: _________________________________________________
- Qué mejorar: _________________________________________________
- Ajustes propuestos (tiraje/vent/combustible): ___________________
```

---

## 10.2 🧾 Plantilla de mantenimiento (registro por horas de uso)

> [!abstract]- 🧾 **10.2 Plantilla de Registro — Mantenimiento**


```Markdown
## NPE-6.1.8 — REGISTRO DE MANTENIMIENTO (SECADOR ROCKET)
EQUIPO ID: ____________   UBICACIÓN: ____________

### CONTADOR DE USO
- Horas estimadas desde último mantenimiento profundo: ______ h
- Última limpieza chimenea humo: ___/___/___
- Última limpieza intercambiador: ___/___/___
- Último re-sellado de juntas: ___/___/___

### CHECKLIST DIARIO (cada uso)
- [ ] Retiro ceniza
- [ ] Tiro correcto (papel atraído)
- [ ] No olor a humo en gabinete
- [ ] Bandejas limpias y secas
- [ ] Mallas anti-insectos OK

### CHECKLIST SEMANAL
- [ ] Revisar tornillos/remaches
- [ ] Revisar corrosión
- [ ] Revisar sellos intercambiador
- [ ] Revisar sombrerete y obstrucciones chimenea

### CHECKLIST MENSUAL / 30-50H
- [ ] Limpieza profunda intercambiador (canal de humo)
- [ ] Limpieza profunda chimenea de humo
- [ ] Revisión grietas en rocket/mampostería
- [ ] Revisión aislamiento riser (seco)
- [ ] Prueba paño blanco (si hubo reparaciones)

### OBSERVACIONES / REPARACIONES
Fecha: ___/___/___
Descripción: _________________________________________________
Materiales usados: ___________________________________________
Responsable: ________________________________________________
```

---

## 10.3 🧾 Plantilla de auditoría comunitaria (múltiples operadores)

> [!abstract]- 🧾 **10.3 Auditoría comunitaria (control de calidad y seguridad)**


```Markdown
## AUDITORÍA COMUNITARIA — SECADOR ROCKET (NPE-6.1.8)
FECHA: ___/___/___   AUDITOR: ____________   EQUIPO: ____________

### A) SEGURIDAD
- [ ] Área fuego limpia (sin combustibles cercanos)
- [ ] Chimenea humo conduce al exterior
- [ ] Sombrerete instalado
- [ ] Extintor/arena/agua disponible
- [ ] Señalización (niños fuera del área)

### B) INOCUIDAD (cero humo)
- [ ] Última prueba paño blanco registrada
- [ ] Resultado: APROBADO
- [ ] Sin olor a humo en cámara durante operación

### C) OPERACIÓN
- [ ] Registro de lotes se llena
- [ ] Temperatura controlable (40–60°C)
- [ ] Ventilación superior funcional
- [ ] Rotación bandejas aplicada cuando corresponde

### D) MANTENIMIENTO
- [ ] Retiro ceniza (diario)
- [ ] Limpieza intercambiador programada
- [ ] Limpieza chimenea programada
- [ ] Sellos revisados

### E) OBSERVACIONES Y ACCIONES
Hallazgos: _________________________________________________
Acciones correctivas: _______________________________________
Responsable: __________________  Fecha compromiso: ___/___/___
```

---

## 10.4 📊 Tablas de consulta (consumo, costo, capacidad) — rangos operativos

> [!abstract]- 📊 **10.4.1 Tabla de consumo de combustible (rangos orientativos)**  
> _El consumo real depende de: humedad de leña, eficiencia del rocket, aislamiento, tamaño del gabinete, viento/lluvia. Se dan rangos para planificación._
> 
> |Modelo|Rango de operación|Consumo leña seca (aprox)|Nota|
> |---|---|---|---|
> |A (60×60×120)|45–60°C por 8–12h|5–12 kg|aumenta con lluvia/frío|
> |B (80×80×160)|45–60°C por 8–12h|10–25 kg|depende de carga y aislamiento|
> 
> **Regla:** si la leña está húmeda, el consumo puede duplicarse y el desempeño caer.

---

> [!abstract]- 📊 **10.4.2 Tabla de capacidad diaria (carga fresca → seca)**  
> _Rangos. Para conversiones exactas usar tablas del NPE del alimento (ej. [[NPE-6.1.2]] para bayas)._
> 
> |Producto|Carga fresca por ciclo (Modelo A)|Carga fresca por ciclo (Modelo B)|Rendimiento típico|
> |---|---|---|---|
> |Bayas mixtas|6–10 kg|15–25 kg|8–15%|
> |Rodajas de frutas|8–15 kg|20–40 kg|10–25% (según fruta)|
> |Verduras densas|10–18 kg|25–45 kg|8–15%|
> |Hierbas|volumen alto|volumen muy alto|5–10%|
> |Cuero (puré)|2–5 kg fruta|5–10 kg fruta|20–35%|
> 
> Nota: la limitación suele ser el **espacio y flujo**, no solo peso.

---

> [!abstract]- 📊 **10.4.3 Tabla de costos (rango) — Ecuador (referencia)**  
> _Los costos varían por reciclaje de materiales. Se dan rangos para planificación, no como precio fijo._
> 
> |Componente|Ideal (nuevo)|Mixto (reciclado)|Emergencia (local)|
> |---|---|---|---|
> |Ladrillo/adobe/piedra|$$–$$$|$–$$|$|
> |Tambor/lámina|$$–$$$|$–$$|$|
> |Chimenea|$$|$|$|
> |Malla bandejas|$$|$–$$|$|
> |Tornillería/sellos|$–$$|$|$|
> |Total aproximado|$$$|$$|$|
> 
> Clave: el costo mayor suele ser **metal** (chimenea + intercambiador + bandejas).

---

## 10.5 📐 Anexo de planos ASCII ampliados (más detallados)

> [!abstract]- 🧭 **10.5.1 Plano: gabinete con ducto lateral y plenum**



```
CORTE LATERAL (gabinete + ducto lateral)

   ┌──────────────────────────┐
   │  Salida superior (malla)  │  ← compuerta
   ├──────────────────────────┤
   │  Bandejas                 │
   │  ░░░░░░░░░░░░░░░░░░░░░░    │
   │  ░░░░░░░░░░░░░░░░░░░░░░    │
   ├──────────────────────────┤
   │  Plenum inferior          │
   │  (distribución aire)      │
   ├───────────┬──────────────┤
   │ Ducto aire │              │
   │ limpio --->│   Puerta     │
   └───────────┴──────────────┘
```

---

> [!abstract]- 🧭 **10.5.2 Plano: deflector simple en plenum (mejora uniformidad)**

 

```
VISTA SUPERIOR (plenum)

Entrada ducto ->  ┌───────────────┐
                  │   ■ deflector  │  ← placa que rompe “chorro”
                  │  /         \   │
                  │ /           \  │
                  │/             \ │
                  └───────────────┘
Aire se reparte hacia toda el área inferior
```

---

> [!abstract]- 🧭 **10.5.3 Plano: intercambiador tipo tambor con rutas separadas**

 

```
TAMBOR (vista conceptual)

   Humo entra  →  [Tambor]  →  humo sale a chimenea
                   ↑  ↑
         Aire limpio entra  (alrededor/por cámara externa)
         Aire limpio sale caliente → ducto → gabinete

Nota: aire limpio nunca entra al tambor.
```

---

## 10.6 🔁 Mermaid: mantenimiento y auditoría (flujo anual)

> [!abstract]- 🔁 **10.6 Mermaid — Ciclo de vida operativo**


```mermaid
flowchart TD
  A[Construcción / Reparación] --> B[Prueba Cero Humo]
  B --> C{¿Aprobado?}
  C -- No --> D[Sellar/Corregir] --> B
  C -- Sí --> E[Calibración térmica]
  E --> F[Operación por lotes]
  F --> G[Mantenimiento diario]
  G --> H[Mantenimiento semanal]
  H --> I[Mantenimiento mensual]
  I --> J[Auditoría comunitaria]
  J --> F
```

---

## 10.7 🧠 Biblioteca de prompts (imágenes, diagramas, renders) — paquete ampliado

> [!abstract]- 🖼️ **10.7 Prompts para generar imágenes (biblioteca)**  
> **A) Manual técnico (diagramas)**
> 
> 1. “Blueprint cutaway of rocket stove food dryer, separate smoke chimney and clean hot air duct, Spanish labels, arrows color-coded, high detail, technical manual style, white background.”
> 2. “Exploded view diagram of a vertical drying cabinet with trays, plenum, top adjustable vent, insect mesh, Spanish annotations, technical style.”
> 3. “Step-by-step diagram showing how to seal heat exchanger joints with high-temp sealant and rivets, Spanish labels, close-up technical illustration.”
> 
> **B) Operación (procedimientos)**  
> 4. “Instructional illustration showing correct tray loading with spacing for berries, airflow arrows, Spanish labels, no people, clean style.”  
> 5. “Illustration showing ‘white cloth zero-smoke test’ inside drying cabinet, cloth hanging, rocket running, Spanish labels, educational style.”  
> 6. “Thermal gradient diagram of cabinet showing temperature zones and recommended tray rotation arrows, Spanish annotations.”
> 
> **C) Foto-realismo (con o trópico húmedo)**  
> 1. “Photo-realistic tropical covered kitchen, masonry rocket stove connected to metal heat exchanger and tall drying cabinet, rainy humid background, safe chimneys, no people, high resolution.”  
> 2. “Photo-realistic close-up of sealed metal duct joints with rivets and high-temp sealant, workshop environment, high detail.”
> 
> **D) Posters imprimibles**  
> 3. “Printable black-and-white poster: Rocket dryer safety checklist and zero-smoke test steps, Spanish, checkbox layout, minimalistic.”  
> 4. “Printable quick reference table: drying temperatures and ventilation guidance for berries/fruit leather/dense vegetables/herbs, Spanish, clean grid.”

---

## 10.8 📦 Anexo: lista de “materiales críticos” por falla (kit de reparación)

> [!abstract]- 🧰 **10.8 Kit de reparación recomendado**
> 
> |Elemento|Para qué sirve|Prioridad|
> |---|---|---|
> |Masilla alta temp|sellar fugas metal-metal|alta|
> |Cinta aluminio alta temp|juntas y parches|alta|
> |Remaches/tornillos + arandelas|reforzar uniones|alta|
> |Cepillo metálico + raspador|limpiar hollín/creosota|alta|
> |Malla anti-insectos extra|reemplazo inmediato|media|
> |Guantes + lentes|seguridad mantenimiento|alta|
> |Termómetro extra|redundancia|media|
> |Lámina pequeña (parches)|cubrejuntas/escudos|media|

---

> [!abstract]- ✅ **Cierre del capítulo 10**  
> Con estos anexos, el NPE se vuelve “implementable” con trazabilidad y control de calidad.
> 
> El secador rocket en trópico húmedo funciona como infraestructura comunitaria si:
> 
> - se registran lotes,
> - se aplica mantenimiento,
> - se audita el “cero humo”,
> - se opera con disciplina.

> [!abstract]- 📖 **11.0 Casos prácticos extendidos (Trópico Húmedo)**  
> Este capítulo está pensado para que un operador:
> 
> - vea ejemplos completos (preparación → secado → pruebas → post),
> - identifique decisiones típicas en ambiente húmedo,
> - aprenda patrones de fallos y correcciones.
> 
> **Estructura repetida en cada caso:**
> 
> 1. Con o (clima, recursos, objetivo)
> 2. Preparación del alimento (higiene + corte)
> 3. Configuración del secador (T1/T2/T3 + ventilación)
> 4. Timeline operativo (inspecciones + rotación)
> 5. Pruebas de punto final
> 6. Post-secado (enfriamiento, acondicionamiento, almacenamiento)
> 7. Lecciones aprendidas

---

## 11.1 🧪 Caso 1 — “Lote de calibración” con plátano (rodajas)

> [!example]- 🍌 **CASO 1: Plátano (rodajas) como lote de calibración**  
> **Con o:**  
> Operador nuevo en Costa (0–200 msnm). HR exterior 80–95%, lluvia intermitente. Objetivo: aprender a estabilizar 45–58°C y evaluar flujo sin arriesgar un producto caro.
> 
> **Materia prima:**  
> 8 kg plátano maduro-firme (no sobremaduro, sin fermentación).
> 
> **Preparación:**
> 
> - Lavado superficial.
> - Pelado.
> - Corte: 4–6 mm rodajas.
> - Escurrir superficie (no cargar “mojado”).
> 
> **Secador (objetivo):**
> 
> - Precalentar 15–20 min.
> - T2 objetivo inicial: 45–50°C.
> - Ventilación superior: alta (para evitar condensación).
> 
> **Timeline:**
> 
> - Hora 0: carga en 6 bandejas, 1 capa, espaciado 0.5–1 cm.
> - Hora 1–2: inspección de condensación (techo y paredes).
> - Hora 2: primera rotación bandejas (arriba↔abajo).
> - Hora 4: revisar color (alarma de sobrecalor si oscurece muy rápido).
> - Hora 6: inicio de pruebas táctiles.
> - Hora 8–12: fase final, pruebas cada 60 min.
> 
> **Punto final (pruebas):**
> 
> -  ura: flexible-seco, sin humedad al presionar.
> - Test frasco 4h (opcional): sin condensación visible.
> 
> **Post-secado:**
> 
> - Enfriamiento completo (mínimo 1h).
> - Empaque hermético.
> - Inspección semanal en primera fase (por HR alta).
> 
> **Lecciones:**
> 
> - El plátano oscurece con picos >60°C (sirve como “termómetro visual”).
> - Ventilación alta reduce pegajosidad y evita “caja de vapor”.

---

## 11.2 🫐 Caso 2 — Fresas (secado directo) en ambiente húmedo

> [!example]- 🍓 **CASO 2: Fresas rodajas (bayas) — Secado directo**  
> **Con o:**  
> Zona tropical con moscas de la fruta activas. HR exterior 85%. Se dispone de vinagre blanco. Objetivo: producir fresas secas para cereal/snack sin moho.
> 
> **Materia prima:**  
> 6 kg fresas (firmes, sin moho). Se rechaza cualquier pieza con olor fermentado.
> 
> **Preparación (según NPE-6.1.2):**
> 
> - Lavado suave.
> - Baño sanitizante vinagre 1:3 por 5 min.
> - Enjuague y secado superficial en paño (crítico).
> - Remoción de cáliz.
> - Corte: 4–5 mm rodajas.
> - Bandeja: papel manteca + aceite imperceptible.
> 
> **Secador (parámetros):**
> 
> - Inicio: 45–48°C (2 h).
> - Medio: 52–55°C (4–6 h).
> - Final: 55–58°C (2–4 h).
> - Máximo absoluto: 60°C.
> - Ventilación: alta casi todo el proceso (trópico).
> 
> **Timeline y decisiones:**
> 
> - Hora 0: carga 1 capa, espaciado 1–1.5 cm.
> - Hora 2: inspección pegajosidad y separación de piezas; rotación bandejas.
> - Hora 4: revisar color (si se vuelve marrón, hay exceso térmico).
> - Hora 6+: pruebas cada 60 min.
> - Hora 10–12: finalización (variable).
> 
> **Pruebas punto final (según NPE-6.1.2):**
> 
> - Táctil: coriáceo-flexible, no húmedo.
> - Rotura: interior mate.
> - Frasco 24h: definitivo (sin condensación).
> 
> **Acondicionamiento (obligatorio):**
> 
> - 5–7 días con tapa suelta.
> - Agitar diario.
> - Si hay condensación: re-secar 2–4h y reiniciar.
> 
> **Lecciones:**
> 
> - En trópico, el “frasco 24h” evita moho tardío.
> - La ventilación alta reduce fermentación en primeras 6h.

---

## 11.3 🫐 Caso 3 — Arándanos (checking dual) + rocket

> [!example]- 🫐 **CASO 3: Arándanos — checking obligatorio, enfoque trópico**  
> **Con o:**  
> Arándanos con piel cerosa; en ambiente húmedo el secado sin checking es demasiado lento. Se busca producto tipo “pasas”.
> 
> **Materia prima:**  
> 8 kg arándanos (firmes).
> 
> **Checking (según NPE-6.1.2):**
> 
> - Blanching 45–60 s.
> - Choque en agua helada 1–2 min.
> - Escurrido completo.
> 
> **Secador (parámetros):**
> 
> - Inicio: 50–52°C.
> - Medio: 55–58°C.
> - Final: 58–60°C.
> - Ventilación: alta para evitar saturación.
> 
> **Prueba clave:**
> 
> - Test de presión: cede, recupera ~70%, sin salir humedad.
> - Frasco 24h.
> 
> **Lección:**
> 
> - Sin checking, en trópico el riesgo microbiano sube por tiempo excesivo.

---

## 11.4 🍯 Caso 4 — Cuero de frutas con guayaba + fresa (marmolado opcional)

> [!example]- 🍯 **CASO 4: Cuero de frutas tropical — Guayaba + fresa**  
> **Con o:**  
> Se tienen frutas “imperfectas” (magulladas, maduras) que no sirven para secado directo. Objetivo: snack estable para niños, fácil de almacenar.
> 
> **Materia prima:**
> 
> - 3 kg guayaba madura (sin moho)
> - 2 kg fresa madura (sin moho)
> 
> **Preparación:**
> 
> - Lavado + sanitización.
> - Cocción 10–20 min hasta ablandar.
> - Licuado y filtrado (guayaba tiene semillas duras; filtrado recomendado).
> - Ajuste consistencia: miel espesa.
> - Ajuste sabor: limón (para color) + azúcar opcional.
> 
> **Extensión:**
> 
> - Papel manteca + aceite imperceptible.
> - Grosor 5–6 mm uniforme.
> 
> **Secado (parámetros):**
> 
> - 57–60°C constante.
> - Ventilación media (sin ahogar).
> - Tiempo 6–12h (variable).
> 
> **Punto final:**
> 
> - Despegue limpio.
> - Centro no pegajoso (o levemente tacky).
> - Flexión 180° sin agrietar.
> - Enfriamiento 2–4h antes de enrollar (error fatal si no).
> 
> **Almacenamiento:**
> 
> - Enrollar con papel manteca nuevo.
> - Envuelto en film + frasco o bolsa.
> 
> **Lección:**
> 
> - El rocket permite cuero incluso con lluvia.
> - Enfriamiento es paso crítico anti-moho.

---

## 11.5 🥕 Caso 5 — Yuca (láminas) para harina/almidón/stock seco

> [!example]- 🥕 **CASO 5: Yuca en láminas (base de seguridad alimentaria)**  
> **Con o:**  
> En Amazonía la yuca es base. Objetivo: secar yuca para almacenamiento prolongado y molienda.
> 
> **Materia prima:**  
> 20 kg yuca fresca.
> 
> **Preparación:**
> 
> - Pelar y lavar.
> - Corte: 3–5 mm (uniforme).
> - Escurrir.
> 
> **Secado:**
> 
> - Inicio 45–50°C (reduce case hardening).
> - Medio 55°C.
> - Final 55–60°C.
> - Ventilación alta.
> 
> **Punto final:**
> 
> - Interior mate al partir.
> - Sin zonas blandas.
> - Si se busca molienda: puede llevarse a “muy seco”.
> 
> **Post:**
> 
> - Enfriar, empacar hermético, proteger de humedad (desecante si hay).
> 
> **Lección:**
> 
> - La yuca tolera más calor que bayas, pero case hardening ocurre si se inicia demasiado alto.

---

## 11.6 🌶️ Caso 6 — Ají/chile (mitades) y control de piel

> [!example]- 🌶️ **CASO 6: Ají en mitades (condimento estable)**  
> **Con o:**  
> Ají fresco se pudre rápido. Objetivo: ají seco para molienda (polvo).
> 
> **Preparación:**
> 
> - Lavado.
> - Corte: mitades longitudinales.
> - Retirar semillas si se quiere acelerar.
> 
> **Secado:**
> 
> - Inicio 45–50°C.
> - Medio 50–55°C.
> - Final 55°C.
> - Ventilación alta (evita interior húmedo).
> 
> **Punto final:**
> 
> - Piel seca, interior sin brillo al presionar.
> - Si se va a polvo: continuar hasta quebradizo.
> 
> **Lección:**
> 
> - Ají puede endurecer piel y retener humedad; flujo alto es clave.

---

## 11.7 🌿 Caso 7 — Hierbas (cilantro/oreganito amazónico) con control de aroma

> [!example]- 🌿 **CASO 7: Hierbas aromáticas (alta sensibilidad térmica)**  
> **Con o:**  
> Se busca conservar aroma. En trópico, secado al aire se enmohece.
> 
> **Preparación:**
> 
> - Lavado rápido, secado superficial.
> - Separar hojas dañadas.
> 
> **Secado:**
> 
> - 35–45°C (no más).
> - Ventilación alta.
> - Tiempo corto (variable por carga).
> 
> **Punto final:**
> 
> - Se desmorona.
> - Cruje.
> - Frasco 2–4h sin condensación.
> 
> **Lección:**
> 
> - En hierbas, calor alto “mata” el valor (aroma), aunque se conserve.

---

## 11.8 🧪 Caso 8 — “Rescate” de fruta casi perdida (solo cuero)

> [!example]- 🛟 **CASO 8: Rescate de fruta (12–24h antes de perderse) → cuero**  
> **Con o:**  
> Frutas blandas, con magulladuras, sin moho visible. En trópico esto se pierde rápido.
> 
> **Regla:** NO intentar secado directo (riesgo fermentación).
> 
> **Protocolo:**
> 
> - Inspección exhaustiva (descartar cualquier moho).
> - Sanitización agresiva vinagre 1:2 por 5 min, enjuague triple.
> - Cocción 20 min (pasteuriza).
> - Licuar y filtrar.
> - Secado a 60°C inicial (pasteurización extra) y luego 57–60°C.
> - Uso prioritario (vida útil menor que cuero estándar).
> 
> **Lección:**
> 
> - El cuero es la herramienta anti-desperdicio más fuerte en trópico.

---

## 11.9 📊 Tabla de comparación (casos vs riesgos vs controles)

> [!abstract]- 📊 **11.9 Comparativa de casos (riesgo y controles críticos)**
> 
> |Caso|Producto|Riesgo principal|Control crítico|Prueba definitiva|
> |---|---|---|---|---|
> |1|Plátano|sobrecalor visual|controlar picos|frasco 4h opcional|
> |2|Fresas|moho tardío|frasco 24h + acondicionamiento|frasco 24h|
> |3|Arándanos|secado demasiado lento|checking + flujo alto|presión + frasco|
> |4|Cuero|moho por enrollar caliente|enfriamiento 2–4h|despegue + enrollado|
> |5|Yuca|case hardening|inicio bajo + flujo alto|interior mate|
> |6|Ají|interior húmedo|ventilación alta|quebradizo/polvo|
> |7|Hierbas|pérdida de aroma|temp 35–45°C|frasco 2–4h|
> |8|Rescate|contaminación/fermentación|cocción + secado inmediato|consumo prioritario|

---

## 11.10 🧾 Registros ejemplo (mini-tablas)

> [!abstract]- 🧾 **11.10 Registro ejemplo — Caso 2 (fresas)**
> 
> |Hora|T2 centro (°C)|Vent %|Observación|
> |---|---|---|---|
> |08:00|47|80|carga inicial, vapor alto|
> |10:00|52|90|pegajosas normal, rotación|
> |12:00|55|80|color rojo oscuro, sin condensación|
> |14:00|57|70|táctil coriáceo en 60%|
> |16:00|58|70|90% listo → enfriar y frasco 24h|

---

> [!abstract]- 🧾 **11.10 Registro ejemplo — Caso 4 (cuero)**
> 
> |Hora|T2 (°C)|Observación|
> |---|---|---|
> |09:00|57|inicia, no abrir 2h|
> |11:00|58|superficie semi-mate|
> |13:00|59|bordes despegan 2–3cm|
> |15:00|60|despegue 70%|
> |17:00|59|listo, apagar, enfriar 2–4h|

---

## 11.11 🖼️ Prompts visuales (casos prácticos)

> [!abstract]- 🖼️ **11.11 Prompts para imágenes (casos)**  
> **Prompt 1 (caso fresas):**  
> “Step-by-step infographic of drying strawberries in a rocket stove convection dryer in humid tropics: washing, slicing 4mm, tray spacing, temperature phases, jar test 24h, conditioning 5-7 days, Spanish labels, clean style.”
> 
> **Prompt 2 (caso cuero guayaba):**  
> “Infographic showing fruit leather process using guava and strawberries: cooking puree, blending, filtering seeds, spreading 5-6mm, drying at 57-60C, cooling 2-4h, rolling with parchment, Spanish annotations.”
> 
> **Prompt 3 (caso yuca):**  
> “Instructional diagram for drying cassava/yuca slices in a rocket dryer: slice thickness 3-5mm, low initial temp to prevent case hardening, airflow arrows, final interior dryness test, Spanish labels.”
> 
> **Prompt 4 (caso hierbas):**  
> “Educational poster showing gentle drying of herbs at 35-45C in a rocket dryer, preserving aroma, with crumble test and jar test, Spanish labels, minimalistic.”

---

> [!abstract]- ✅ **Cierre del capítulo 11**  
> Los casos muestran un patrón repetible en trópico húmedo:
> 
> - El secador rocket habilita secado donde el solar falla,
> - pero el éxito depende de:
>     - control térmico,
>     - flujo suficiente,
>     - pruebas de punto final,
>     - y disciplina post-secado (enfriamiento, acondicionamiento).
> 
> Los casos 2 y 3 (bayas) son los más exigentes; el caso 1 (plátano) es el mejor para aprender.

## 16.0 📜 Principios Específicos (estilo “filosofía del protocolo”)

> [!quote]- 🔥 **PRINCIPIO 1: EL HUMO NO ES UN INGREDIENTE, ES UN CONTAMINANTE (en este NPE)**  
> “En el trópico húmedo, la necesidad empuja a secar cerca del fuego. Pero este protocolo enseña un límite: el calor puede tocar el alimento, el humo no. La separación entre ambos no es lujo; es seguridad. Si el humo entra, el secador deja de ser herramienta y se vuelve riesgo.”
> 
> Aplicación práctica:
> 
> - Prueba “paño blanco” no es opcional.
> - Olor a humo = detener, corregir, repetir prueba.
> - Sin separación, no hay almacenamiento seguro.

---

> [!quote]- 🌬️ **PRINCIPIO 2: SIN FLUJO NO HAY SECADO (HAY VAPOR)**  
> “Muchos intentan secar calentando una caja cerrada. Lo que obtienen no es alimento seco, sino alimento cocido en vapor. El secado real necesita escape: una salida superior viva, que respire, que arrastre humedad. El calor sin flujo es engaño.”
> 
> Aplicación práctica:
> 
> - Condensación en cámara = flujo insuficiente.
> - Abrir salida suele mejorar secado aunque baje temperatura.

---

> [!quote]- 🪵 **PRINCIPIO 3: EL COMBUSTIBLE ES PARTE DEL EQUIPO**  
> “En climas húmedos se intenta secar con leña húmeda. Ese error crea humo, creosota, y destruye el intercambiador. La leña no es solo insumo; es componente del sistema. La leña seca sostiene la estabilidad.”
> 
> Aplicación práctica:
> 
> - Gestión de leña bajo techo es parte del protocolo.
> - Leña húmeda multiplica consumo y reduce control.

---

> [!quote]- 🧱 **PRINCIPIO 4: UNA BUENA OBRA REDUCE EL TRABAJO DEL OPERADOR**  
> “El secador mal construido obliga al operador a compensar con vigilancia constante. El secador bien construido trabaja solo: mantiene tiro, distribuye calor, y respira humedad. La albañilería bien hecha es energía ahorrada y alimento salvado.”
> 
> Aplicación práctica:
> 
> - Plenum con deflector reduce desigualdad.
> - Chimenea adecuada evita retornos.
> - Sellos correctos evitan re-trabajo.

---

> [!quote]- ⏱️ **PRINCIPIO 5: EL TIEMPO ES MÁS BARATO QUE EL MOHO**  
> “En trópico húmedo, el moho no avisa. Si dudas, seca más. El sobre-secado moderado se corrige rehidratando; el sub-secado destruye el lote. El operador paciente conserva. El ansioso pierde.”
> 
> Aplicación práctica:
> 
> - En bayas: siempre frasco 24h + acondicionamiento.
> - En cuero: enfriamiento completo antes de enrollar.

---

## 🎓 12.0 Certificación de Competencia (para operador y constructor)

> [!success]- 🏆 **Certificación de competencia — NPE-6.1.8**  
> Usted ha completado el estudio de **NPE-6.1.8** cuando puede:
> 
> 1. ✅ Explicar y dibujar el doble circuito: **humo separado** del **aire limpio**.
> 2. ✅ Construir (o supervisar) un rocket tipo **L** o **J** con tiro funcional.
> 3. ✅ Instalar un intercambiador térmico y **sellarlo** sin fugas detectables.
> 4. ✅ Ejecutar y documentar la **prueba “cero humo”** (paño blanco) y repetirla tras reparaciones.
> 5. ✅ Calibrar el secador para mantener **40–60°C** con ventilación suficiente sin condensación interna.
> 6. ✅ Operar lotes de referencia (plátano/verdura densa) antes de bayas sin fallos críticos.
> 7. ✅ Integrar el secador con protocolos de punto final: [[NPE-6.1.0]] y [[NPE-6.1.2]].
> 8. ✅ Implementar mantenimiento preventivo (ceniza, hollín/creosota, corrosión) con registro.
> 9. ✅ Diagnosticar fallas por subsistema (rocket/chimenea/intercambiador/gabinete) y aplicar correcciones seguras.
> 10. ✅ Enseñar el procedimiento a otra persona con seguridad y claridad.

---

## 🔗 15.0 Referencias Cruzadas y Protocolos Relacionados (formal)

> [!abstract]- 📚 **15.0 Referencias cruzadas (sistema NPE/PC)**  
> **Protocolo padre:**
> 
> - [[PC-6.1]]
> 
> **Prerequisitos:**
> 
> - [[PC-6.1]]
> - [[PC-6.1-T3]]
> - [[NPE-12.2.1]]
> 
> **Protocolos hermanas (relacionados):**
> 
> - [[NPE-6.1.0]] (control de humedad residual)
> - [[PC-6.1-T3]]
> 
> **Conceptos relacionados:**
> 
> - [[CON-26]]
> - [[CON-39]]
> - [[NTA-6.0.2]]
> 
> **Usado en:**
> 
> - [[NTA-6.1.5]]

---

## 🌍 Notas Regionales (Ecuador: Costa y Amazonía)

> [!abstract]- 🇪🇨 **Notas regionales — Costa (0–500 msnm)**  
> Condiciones típicas:
> 
> - HR alta sostenida
> - vientos costeros variables
> - lluvias estacionales
> 
> Recomendaciones:
> 
> - salida superior amplia + malla doble
> - sombrerete robusto para chimenea
> - almacenar leña fuera de salpicadura de lluvia y en altura

---

> [!abstract]- 🇪🇨 **Notas regionales — Amazonía (200–1000 msnm)**  
> Condiciones típicas:
> 
> - HR muy alta + lluvias frecuentes
> - biomasa abundante pero húmeda
> - insectos intensos
> 
> Recomendaciones:
> 
> - priorizar aislamiento del riser (para tolerar leña menos ideal)
> - gabinete con cierre más estricto y malla reforzada
> - operar preferentemente bajo cubierta amplia
> - planificar “cadena de leña seca” (stock mínimo)

---

## 📖 Historial de Versiones

> [!abstract]- 🗂️ **Historial de versiones**
> 
> |Versión|Fecha|Cambios|
> |---|---|---|
> |1.0-Piedra_Rosetta|2026-01-23|Versión inicial (estructura y operación base para trópico húmedo)|

---

## ✅ Apéndice: Verificación Final (Checklist de “equipo listo”)

> [!check]- 🧾 **Equipo listo para producción (verificación final)**  
> **CERO HUMO**
> 
> - [ ]  Prueba paño blanco aprobada (sin olor, sin manchas)
> - [ ]  Sin olor a humo durante operación estable
> 
> **CONTROL**
> 
> - [ ]  T2 estable en rango objetivo del alimento
> - [ ]  Sin picos >65°C (y sin >60°C para bayas)
> - [ ]  Ventilación superior funcional (regulable)
> 
> **FLUJO**
> 
> - [ ]  Sin condensación interna sostenida
> - [ ]  Aire sale por arriba perceptible
> 
> **HIGIENE**
> 
> - [ ]  Bandejas limpias y secas
> - [ ]  Malla anti-insectos instalada
> - [ ]  Gabinete limpio
> 
> **MANTENIMIENTO**
> 
> - [ ]  Ceniza controlada
> - [ ]  Intercambiador sin acumulación crítica de hollín/creosota
> - [ ]  Chimenea humo sin obstrucciones
> 
> **DOCUMENTACIÓN**
> 
> - [ ]  Registro de lote disponible
> - [ ]  Registro de mantenimiento activo

---

> [!quote]- 🌾 **Cierre del protocolo**  
> “En el trópico húmedo, el sol no obedece. La lluvia interrumpe, la noche rehidrata, el moho espera. Este secador rocket no vence al clima con fuerza bruta, sino con principio: calor limpio, flujo constante, control y disciplina. Cuando el clima falla, el conocimiento permanece.”

---

**FIN — NPE-6.1.8: Construcción de Secador con Estufa Rocket (Para Trópico Húmedo)**