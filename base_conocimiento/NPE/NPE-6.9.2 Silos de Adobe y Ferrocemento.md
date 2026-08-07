---

id: "NPE-6.9.2"
titulo: "Silos de Adobe y Ferrocemento"
subtitulo: "Construcción de estructuras de almacenamiento duraderas"
tipo: "NPE"
capitulo: "6"
seccion: "6.9"
version: "1.0-Piedra_Rosetta"

estado: "Pendiente"
fecha_creacion: 2025-01-02
fecha_modificacion: 2025-01-02

prioridad: "ALTA"
nivel_criticidad: "IMPORTANTE"
complejidad: "Avanzado"
dificultad: "Alta"
nivel_riesgo: "Medio"

categorias:
  - Conservación de Alimentos
  - Granos
  - Almacenamiento
  - Construcción
  - Adobe
  - Ferrocemento

tags:
  - piedra-rosetta
  - silo
  - adobe
  - ferrocemento
  - construccion
  - granos
  - almacenamiento
  - estructura

alias:
  - Silo de Adobe
  - Silo de Ferrocemento
  - Granero de Barro
  - Grain Bin Construction

conexiones:
  padre:
    - "[[PC-6.9]]"
  hermanas:
    - "[[NPE-6.9.1]]"
    - "[[NPE-6.9.3]]"
    - "[[NPE-6.9.4]]"
    - "[[NPE-6.9.5]]"
  hijas: []

protocolo_padre: "[[PC-6.9]]"
prerequisitos:
  - "[[PC-6.9]]"
  - "[[NPE-13.1.2]]"
conceptos_relacionados:
  - "[[CON-26]]"
usado_en: []

advertencia: |
  El adobe requiere protección de lluvia (alero amplio).
  El ferrocemento requiere malla y cemento. Ambos deben
  curarse completamente antes de usar. Incluir acceso
  para llenado (arriba) y vaciado (abajo).

contexto_aplicacion: |
  Guía de construcción de silos sobre el suelo usando
  adobe (bloques de barro y paja) o ferrocemento
  (malla de alambre con mortero). Estructuras duraderas
  para almacenamiento de granos a mediana y gran escala.

ambito_geografico:
  zona_primaria: "Ecuador"
  zonas_aplicacion:
    - Sierra (2000-3500 msnm) - Ideal para adobe
    - Costa (0-500 msnm) - Ferrocemento preferido

clima_optimo:
  temperatura: "Ambiente protegido"
  humedad_relativa: "<70%"

requerimientos:
  tiempo_total: "1-4 semanas construcción + curado"
  tiempo_estimado: "Planificación 1-2 días"
  personas_requeridas: 2
  materiales_criticos:
    - Adobe (barro, paja, agua) o
    - Malla de gallinero + cemento + arena
    - Techo impermeable
  herramientas:
    - Herramientas de albañilería
    - Moldes para adobe
    - Alambre
  conocimientos_previos:
    - "[[PC-6.9]]"
    - "[[NPE-13.1.2]]"

relevancia_supervivencia:
  justificacion: |
    Estructuras permanentes de gran capacidad usando
    materiales locales. El ferrocemento es más resistente
    a plagas. Inversión de trabajo que dura décadas.
  valor_estrategico:
    - Estructura permanente (décadas)
    - Gran capacidad
    - Materiales locales disponibles
    - Protección superior a sacos
  vida_util: "Estructura: 20-50 años; Granos: 2-5 años"

riesgos_principales:
  - Grietas por curado inadecuado
  - Filtración de agua
  - Roedores (requiere base elevada)
  - Fallas estructurales

bibliografia:
  - FAO Grain Storage Structures
  - Ferrocement Silos (ITDG)
  - Adobe Construction Manual
fuentes_tradicionales: "Graneros de adobe andinos y africanos tradicionales"

bibliografia_detectada:
  - MamaniMElChuoPreparacinUsoyAlmacenamiento_1978
---
---
# 🏗️ NPE-6.9.2: Silos de Adobe y Ferrocemento

> _"Mi abuelo construyó el granero de adobe en 1952. Todavía está en pie, todavía guarda grano. Me dijo: 'Hijo, los sacos duran una cosecha, los silos duran generaciones'. Tenía razón. Lo que construyes con tus manos y el barro de tu tierra se convierte en parte del paisaje, en herencia para tus nietos. Pero también me enseñó que un silo mal construido es peor que ningún silo: se agrieta, deja entrar el agua, los ratones, el aire. Y pierdes todo. Construir un silo es hacer una promesa al futuro. Hazla bien."_  
> — **Maestro Segundo Morocho**, constructor tradicional de Cañar, 73 años

---

## 📑 Índice de Navegación

> [!note]- 📋 **NAVEGACIÓN RÁPIDA** _(Click para expandir)_
> 
> ### Parte 1: Fundamentos
> 
> - [[#⚡ Resumen Rápido 30 Segundos]]
> - [[#🚨 Advertencias Críticas]]
> - [[#🎯 Cuándo Construir Cada Tipo]]
> - [[#📦 Materiales y Herramientas]]
> 
> ### Parte 2: Fundamentos Técnicos
> 
> - [[#🧱 El Adobe - Ciencia del Barro]]
> - [[#🔩 El Ferrocemento - Ciencia de la Malla]]
> - [[#📐 Diseño y Dimensionamiento]]
> 
> ### Parte 3: Construcción del Silo de Adobe
> 
> - [[#Fase 1 - Preparación del Sitio]]
> - [[#Fase 2 - Fabricación de Adobes]]
> - [[#Fase 3 - Cimientos y Base]]
> - [[#Fase 4 - Levantamiento de Muros]]
> - [[#Fase 5 - Techo y Acabados]]
> 
> ### Parte 4: Construcción del Silo de Ferrocemento
> 
> - [[#Fase 1 - Estructura de Malla]]
> - [[#Fase 2 - Aplicación de Mortero]]
> - [[#Fase 3 - Curado y Acabado]]
> 
> ### Parte 5: Sistemas Complementarios
> 
> - [[#🚪 Sistemas de Acceso]]
> - [[#🌡️ Control de Ambiente]]
> - [[#🐀 Protección contra Plagas]]
> 
> ### Parte 6: Troubleshooting y Mantenimiento
> 
> - [[#🔧 Problemas y Soluciones]]
> - [[#📆 Mantenimiento Preventivo]]
> - [[#⏰ Reparaciones de Emergencia]]
> 
> ### Parte 7: Casos Prácticos y Métricas
> 
> - [[#📍 Casos Prácticos]]
> - [[#✅ Métricas de Éxito]]
> - [[#💡 Principios de Construcción]]
> 
> ### Parte 8: Anexos
> 
> - [[#📊 Tablas de Referencia]]
> - [[#📝 Checklists]]
> - [[#📚 Glosario]]

---

## ⚡ Resumen Rápido (30 Segundos)

> [!success] **LO ESENCIAL**
> 
> |Aspecto|Adobe|Ferrocemento|
> |---|---|---|
> |**Mejor para**|Sierra seca, materiales gratuitos|Costa húmeda, máxima durabilidad|
> |**Capacidad típica**|500-2,000 kg|500-5,000 kg|
> |**Tiempo construcción**|2-4 semanas + 4 semanas curado|1-2 semanas + 4 semanas curado|
> |**Costo relativo**|Muy bajo (materiales locales)|Medio (requiere cemento, malla)|
> |**Vida útil**|20-40 años|40-60 años|
> |**Personas mínimas**|2-4|2-3|

> [!tip] **REGLA DE ORO**
> 
> 🏔️ **Sierra seca (>2,500 msnm)** → Adobe con alero de 60 cm mínimo
> 
> 🌊 **Costa húmeda (<1,000 msnm)** → Ferrocemento obligatorio
> 
> ⛰️ **Sierra húmeda (valles, páramo)** → Ferrocemento o adobe con revestimiento

---

## 🚨 Advertencias Críticas

> [!danger] **PELIGROS QUE PUEDEN MATAR TU COSECHA ENTERA**
> 
> ### ☠️ Error Fatal #1: Curado Insuficiente
> 
> - **Adobe:** Mínimo 4 semanas de secado antes de usar
> - **Ferrocemento:** Mínimo 28 días de curado húmedo
> - **Consecuencia:** Grietas, colapso, pérdida total del grano
> 
> ### ☠️ Error Fatal #2: Base en Contacto con Suelo
> 
> - El piso del silo NUNCA debe tocar tierra directamente
> - Mínimo 30 cm elevado sobre base de piedra
> - **Consecuencia:** Humedad sube por capilaridad, pudre el grano
> 
> ### ☠️ Error Fatal #3: Sin Protección de Lluvia (Adobe)
> 
> - Alero mínimo de 60 cm en TODAS direcciones
> - Sin alero: el adobe se deshace en 2-3 temporadas de lluvia
> - **Consecuencia:** Colapso estructural

> [!warning] **ADVERTENCIAS IMPORTANTES**
> 
> |Riesgo|Prevención|Señal de Alerta|
> |---|---|---|
> |Grietas estructurales|Curado lento, adobes bien mezclados|Fisuras >3mm de ancho|
> |Filtración de agua|Aleros amplios, enlucido exterior|Manchas de humedad internas|
> |Roedores|Base elevada, malla en aberturas|Excrementos, marcas de roído|
> |Colapso de techo|Estructura de madera adecuada|Crujidos, deformación visible|
> |Hongos en grano|Ventilación, grano seco al entrar|Olor mohoso, manchas|

> [!caution] **ANTES DE EMPEZAR**
> 
> **Verifica estos 5 puntos obligatorios:**
> 
> - [ ]  ¿Tienes 6-8 semanas antes de la cosecha? (tiempo mínimo de construcción + curado)
> - [ ]  ¿El sitio está elevado y drena bien?
> - [ ]  ¿Tienes acceso a agua para el curado?
> - [ ]  ¿Tienes materiales para el techo ANTES de empezar muros?
> - [ ]  ¿Hay al menos 2 personas disponibles para toda la construcción?

---

## 🎯 Cuándo Construir Cada Tipo


```mermaid
flowchart TD
    A[🌾 Necesito almacenar grano a largo plazo] --> B{¿Dónde estoy?}
    
    B -->|Sierra >2500m<br>Clima seco| C{¿Tengo acceso a<br>cemento y malla?}
    B -->|Costa <1000m<br>Clima húmedo| D[🔩 FERROCEMENTO<br>Obligatorio]
    B -->|Sierra húmeda<br>Valles, páramo| E{¿Presupuesto<br>disponible?}
    
    C -->|No| F[🧱 ADOBE<br>Opción ideal]
    C -->|Sí| G{¿Quiero máxima<br>durabilidad?}
    
    G -->|Sí| H[🔩 FERROCEMENTO]
    G -->|No, prefiero<br>costo mínimo| F
    
    E -->|Mínimo| I[🧱 ADOBE<br>+ Revestimiento<br>impermeabilizante]
    E -->|Hay recursos| D
    
    F --> J[📏 Capacidad:<br>500-2000 kg típico]
    D --> K[📏 Capacidad:<br>500-5000 kg típico]
    H --> K
    I --> J
    
    style F fill:#D2691E,color:#fff
    style D fill:#708090,color:#fff
    style H fill:#708090,color:#fff
    style I fill:#D2691E,color:#fff
```

### Tabla Comparativa Detallada

|Criterio|🧱 Adobe|🔩 Ferrocemento|
|---|---|---|
|**Costo de materiales**|⭐⭐⭐⭐⭐ Casi gratis|⭐⭐⭐ Requiere compras|
|**Disponibilidad materiales**|⭐⭐⭐⭐⭐ En cualquier lugar|⭐⭐⭐ Depende de acceso a ferretería|
|**Facilidad de construcción**|⭐⭐⭐ Requiere práctica|⭐⭐⭐⭐ Más técnico pero sistemático|
|**Resistencia a humedad**|⭐⭐ Vulnerable|⭐⭐⭐⭐⭐ Excelente|
|**Resistencia a plagas**|⭐⭐⭐ Buena con precauciones|⭐⭐⭐⭐⭐ Superior|
|**Durabilidad**|⭐⭐⭐⭐ 20-40 años|⭐⭐⭐⭐⭐ 40-60 años|
|**Aislamiento térmico**|⭐⭐⭐⭐⭐ Excelente|⭐⭐⭐ Moderado|
|**Capacidad de reparación**|⭐⭐⭐⭐⭐ Muy fácil|⭐⭐⭐ Requiere materiales|
|**Tiempo de construcción**|⭐⭐⭐ 2-4 semanas|⭐⭐⭐⭐ 1-2 semanas|

---

## 📦 Materiales y Herramientas

### Para Silo de Adobe (Capacidad 1,000 kg)

> [!info] **MATERIALES - ADOBE**
> 
> |Material|Cantidad|Dónde Obtener|Alternativa|
> |---|---|---|---|
> |**Tierra arcillosa**|2-3 m³|Excavación local, cortes de camino|Mezclar tierra común con arcilla|
> |**Paja/tamo de trigo**|50-100 kg|Residuo de cosecha|Pasto seco picado, bagazo|
> |**Arena gruesa**|0.5 m³|Río, cantera|Tierra arenosa tamizada|
> |**Agua**|500-1,000 L|Acequia, pozo, lluvia|—|
> |**Piedras grandes**|0.5 m³|Campo, río|Ladrillos rotos|
> |**Madera para techo**|8-12 vigas (2-3 m)|Eucalipto, pino local|Bambú grueso|
> |**Cubierta techo**|6-10 m²|Teja, zinc, paja|Plástico grueso (temporal)|
> |**Cal (opcional)**|25-50 kg|Ferretería, quema caliza|Ceniza de madera|

> [!tip] **PRUEBA DE TIERRA PARA ADOBE**
> 
> **Prueba del frasco:**
> 
> 1. Llena un frasco transparente 1/3 con tierra
> 2. Agrega agua hasta 2/3
> 3. Tapa y agita vigorosamente 1 minuto
> 4. Deja reposar 24 horas
> 
> **Lectura:**
> 
> - Capa de arena (abajo): debe ser 25-35%
> - Capa de limo (medio): 25-35%
> - Capa de arcilla (arriba): 30-50%
> 
> **Ideal:** 30% arena + 30% limo + 40% arcilla
> 
> ⚠️ Mucha arcilla = grietas al secar  
> ⚠️ Mucha arena = adobe débil que se deshace

### Para Silo de Ferrocemento (Capacidad 1,000 kg)

> [!info] **MATERIALES - FERROCEMENTO**
> 
> |Material|Cantidad|Especificación|Alternativa|
> |---|---|---|---|
> |**Malla de gallinero**|15-20 m²|Hexagonal, calibre 22-20|Malla electrosoldada fina|
> |**Cemento Portland**|3-4 sacos (150-200 kg)|Tipo I normal|—|
> |**Arena fina**|0.5 m³|Lavada, sin arcilla|Arena de río tamizada|
> |**Alambre de amarre**|5 kg|Calibre 18 galvanizado|Alambre recocido|
> |**Varilla corrugada**|4-6 varillas (6 m c/u)|6 mm diámetro|Alambrón grueso|
> |**Piedras para base**|0.5 m³|10-20 cm diámetro|Ladrillos, bloques rotos|
> |**Madera para techo**|6-8 vigas (2-3 m)|—|Bambú grueso|
> |**Impermeabilizante**|2-4 L|Aditivo integral|Jabón de coco (tradicional)|

### Herramientas Esenciales

> [!example]- 🔨 **HERRAMIENTAS COMPLETAS** _(Click para expandir)_
> 
> #### Para Ambos Tipos
> 
> |Herramienta|Uso|Improvisación|
> |---|---|---|
> |Pala|Mezcla, excavación|Tabla con mango|
> |Carretilla|Transporte|Costal arrastrado|
> |Baldes (3-5)|Agua, mezcla|Ollas viejas|
> |Nivel|Verificar horizontalidad|Manguera con agua|
> |Plomada|Verificar verticalidad|Piedra en cordel|
> |Cinta métrica|Mediciones|Cordel con marcas|
> |Martillo|Clavos, ajustes|Piedra pesada|
> 
> #### Específicas para Adobe
> 
> |Herramienta|Uso|Improvisación|
> |---|---|---|
> |Molde para adobes|Formar bloques|Tabla de madera clavada|
> |Pisón|Compactar tierra|Tronco con base plana|
> |Badilejo/cuchara|Enlucir|Lata aplanada|
> |Zaranda (malla)|Tamizar tierra|Marco con malla gallinero|
> 
> #### Específicas para Ferrocemento
> 
> |Herramienta|Uso|Improvisación|
> |---|---|---|
> |Alicates|Cortar/doblar malla|—|
> |Tenazas|Amarrar alambre|Dos clavos grandes|
> |Llana metálica|Alisar mortero|Tabla lisa con mango|
> |Plancha de madera|Soporte aplicación|—|
> |Tijera para metal|Cortar malla|Cuchillo fuerte + martillo|
> |Recipiente mezcla|Preparar mortero|Plástico en hoyo|

---

## 📋 Prerrequisitos y Checklist Inicial

> [!warning] **CONOCIMIENTOS PREVIOS REQUERIDOS**
> 
> Antes de construir un silo, debes haber estudiado:
> 
> |Documento|Contenido Relevante|Por Qué|
> |---|---|---|
> |[[PC-6.9]]|Principios de almacenamiento de granos|Entender qué proteger y por qué|
> |[[NPE-13.1.2]]|Fundamentos de construcción con tierra|Técnicas básicas de adobe|
> |[[CON-26]]|Humedad y conservación|Parámetros críticos|

> [!abstract]- ✅ **CHECKLIST PRE-CONSTRUCCIÓN** _(Click para expandir)_
> 
> ### Evaluación del Sitio
> 
> - [ ]  Terreno elevado (no acumula agua)
> - [ ]  Drenaje natural alejado de la estructura
> - [ ]  Distancia mínima de 3m de árboles grandes
> - [ ]  Acceso para carretilla/transporte
> - [ ]  Orientación: entrada opuesta a vientos con lluvia
> - [ ]  Espacio para techo con aleros amplios
> 
> ### Evaluación de Recursos
> 
> - [ ]  Fuente de agua a <100m para curado
> - [ ]  Tierra apropiada verificada (prueba del frasco)
> - [ ]  Materiales de techo asegurados ANTES de empezar muros
> - [ ]  Mano de obra confirmada (mínimo 2 personas)
> - [ ]  Tiempo disponible: 6-8 semanas hasta necesitar el silo
> 
> ### Planificación
> 
> - [ ]  Capacidad definida según cosecha esperada
> - [ ]  Diseño dibujado con dimensiones
> - [ ]  Cantidad de materiales calculada
> - [ ]  Secuencia de trabajo establecida
> - [ ]  Plan B para lluvias inesperadas
> 
> ### Seguridad
> 
> - [ ]  Guantes disponibles (cemento quema la piel)
> - [ ]  Agua limpia para lavarse
> - [ ]  Sombra/protección para trabajadores
> - [ ]  Primeros auxilios básicos

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Comparación Visual** _(Click para expandir)_
> 
> **Escena:** Vista comparativa lado a lado de un silo de adobe tradicional andino (izquierda) y un silo de ferrocemento (derecha), ambos en un terreno rural de sierra ecuatoriana con montañas al fondo. El silo de adobe es cilíndrico con techo de teja y amplio alero, color tierra ocre, con textura visible de barro. El silo de ferrocemento es similar en forma pero gris liso, con superficie ligeramente texturada. Ambos elevados sobre base de piedra visible.
> 
> **Estilo:** Ilustración técnica semi-realista, colores naturales, línea clara
> 
> **Elementos clave:**
> 
> - Silo adobe: textura de barro, alero amplio de 60cm, techo de teja, puerta pequeña de madera abajo, abertura de llenado arriba con tapa
> - Silo ferrocemento: superficie gris lisa, misma configuración de accesos, malla ligeramente visible en textura
> - Base de piedra elevada visible en ambos (30cm)
> - Entorno: parcela agrícola andina, eucaliptos al fondo, cielo parcialmente nublado
> - Escala humana: persona parada entre ambos silos para referencia de tamaño (silos de ~2.5m altura)
> 
> **Texto en imagen:** Etiquetas "ADOBE" y "FERROCEMENTO" sobre cada silo; indicadores de "Alero 60cm", "Base 30cm"
> 
> **Proporción:** 16:9

---
## 🧱 El Adobe - Ciencia del Barro

> _"El adobe no es solo barro. Es tierra viva que respira, que se expande con la humedad y se contrae con el sol. Aprende su ritmo y te servirá cien años. Ignóralo y se agrietará antes del primer invierno."_  
> — **Maestro Segundo Morocho**

### Composición Ideal del Adobe

El adobe es una mezcla precisa de cuatro elementos. Cada uno cumple una función específica:


```mermaid
pie title Composición Ideal del Adobe
    "Arcilla (aglutinante)" : 35
    "Limo (relleno fino)" : 25
    "Arena (estructura)" : 30
    "Fibra vegetal (refuerzo)" : 10
```

> [!info] **FUNCIÓN DE CADA COMPONENTE**
> 
> |Componente|% Ideal|Función|Si hay EXCESO|Si hay DÉFICIT|
> |---|---|---|---|---|
> |**Arcilla**|30-40%|Pega todo, da cohesión|Grietas severas al secar|Adobe se deshace|
> |**Limo**|20-30%|Relleno, trabajabilidad|Debilita estructura|Mezcla áspera|
> |**Arena**|25-35%|Esqueleto, evita grietas|Adobe frágil|Grietas al secar|
> |**Fibra (paja)**|5-15%|Refuerzo tensión, reduce grietas|Difícil de mezclar|Grietas, fragilidad|
> |**Agua**|Variable|Activa arcilla, da plasticidad|Lento secado, deformación|No se puede moldear|

### Preparación de la Mezcla Maestra

> [!example] **RECETA ESTÁNDAR PARA 100 ADOBES (30x15x10 cm)**
> 
> |Ingrediente|Cantidad|Equivalencia Práctica|
> |---|---|---|
> |Tierra arcillosa tamizada|0.5 m³|8-10 carretillas|
> |Arena gruesa|0.15 m³|2-3 carretillas|
> |Paja picada (5-10 cm)|15-20 kg|2 costales llenos|
> |Agua|80-120 L|4-6 baldes de 20L|

#### Proceso de Mezcla Paso a Paso


```mermaid
flowchart TD
    A[🔍 PASO 1<br>Tamizar tierra] --> B[💧 PASO 2<br>Remojar 24-48h]
    B --> C[🦶 PASO 3<br>Pisar/mezclar]
    C --> D[🌾 PASO 4<br>Agregar paja]
    D --> E[🦶 PASO 5<br>Pisar hasta homogéneo]
    E --> F[⏰ PASO 6<br>Reposar 24h]
    F --> G[✅ PASO 7<br>Verificar consistencia]
    G --> H{¿Pasa la<br>prueba?}
    H -->|Sí| I[🧱 Moldear adobes]
    H -->|Muy pegajoso| J[Agregar arena<br>y paja]
    H -->|Se deshace| K[Agregar arcilla<br>o más agua]
    J --> E
    K --> E
    
    style A fill:#8B4513,color:#fff
    style I fill:#228B22,color:#fff
```

> [!tip] **PRUEBA DE CONSISTENCIA CORRECTA**
> 
> ### Prueba de la Bola
> 
> 1. Forma una bola de 5 cm de diámetro
> 2. Déjala caer desde 1 metro de altura sobre superficie dura
> 3. **Resultado correcto:** Se aplasta pero NO se desmorona ni se pega
> 
> ### Prueba del Rollo
> 
> 4. Haz un rollo de 2 cm de diámetro
> 5. Extiéndelo sobre tu palma abierta
> 6. Inclina la mano lentamente
> 7. **Resultado correcto:** Se rompe cuando sobresale 8-12 cm
>     - Se rompe antes: muy seco o poca arcilla
>     - No se rompe: muy húmedo o exceso de arcilla

### Fabricación de Adobes

> [!warning] **DIMENSIONES RECOMENDADAS PARA SILOS**
> 
> |Tipo de Adobe|Dimensiones (cm)|Peso Aprox.|Uso|
> |---|---|---|---|
> |**Estándar**|30 × 15 × 10|8-10 kg|Muros rectos|
> |**Medio**|25 × 12 × 8|5-6 kg|Curvas suaves|
> |**Cuña**|Trapezoidal|4-5 kg|Muros cilíndricos|
> 
> Para silos cilíndricos: usar adobes **más pequeños** o cortar cuñas.

#### Construcción del Molde

text

```
┌─────────────────────────────────────────────────────┐
│              MOLDE PARA ADOBES (Vista superior)     │
├─────────────────────────────────────────────────────┤
│                                                     │
│    ┌──────────30 cm──────────┐                     │
│    │                         │                     │
│    │    ┌───────────────┐    │                     │
│    │    │               │    │ ← Tabla lateral     │
│ 15 │    │   CAVIDAD     │    │   (2-3 cm grosor)   │
│ cm │    │   para barro  │    │                     │
│    │    │               │    │                     │
│    │    └───────────────┘    │                     │
│    │                         │                     │
│    └─────────────────────────┘                     │
│                                                     │
│    Sin fondo (abierto) para desmoldar fácil        │
│    Asas en los extremos para levantar              │
│                                                     │
│    Material: Madera de 2-3 cm de grosor            │
│    Uniones: Clavos o amarres                       │
│    Interior: Lijar o aceitar para evitar pegado    │
└─────────────────────────────────────────────────────┘
```

> [!example]- **PROCESO DE MOLDEADO** _(Click para expandir)_
> 
> ### Secuencia de Trabajo
> 
> **1. Preparar área de secado**
> 
> - Superficie plana, firme, sin piedras
> - Ligeramente inclinada para drenaje
> - Protegida de lluvia directa
> - Espacio para 50-100 adobes por tanda
> 
> **2. Preparar molde**
> 
> - Mojar el interior con agua
> - O espolvorear arena fina (evita que pegue)
> 
> **3. Llenar molde**
> 
> - Colocar molde en el suelo
> - Lanzar barro con fuerza (elimina burbujas)
> - Llenar en dos capas, golpeando cada una
> - Enrasar con tabla o mano mojada
> 
> **4. Desmoldar**
> 
> - Levantar molde verticalmente (sin torcer)
> - Movimiento suave pero firme
> - Si se pega: más agua o arena en molde
> 
> **5. Secado inicial (3-5 días)**
> 
> - Dejar en sitio sin mover
> - Proteger de sol directo las primeras horas
> - Cubrir si amenaza lluvia
> 
> **6. Volteo (día 5-7)**
> 
> - Voltear adobes de canto
> - Permite secado uniforme
> - Separar 5 cm entre adobes para ventilación
> 
> **7. Apilado (día 14-21)**
> 
> - Apilar en cruz (permite circulación de aire)
> - Bajo techo o cubiertos
> - Continuar secado 2-3 semanas más
> 
> **8. Prueba de listo**
> 
> - Color uniforme (más claro que húmedo)
> - Sonido al golpear: "toc" seco, no sordo
> - No se marca con uña

### Tiempos de Secado por Clima

|Condición Climática|Secado Inicial|Volteo|Listo para Usar|
|---|---|---|---|
|Sierra seca (sol fuerte)|3-4 días|Día 5|3-4 semanas|
|Sierra normal|5-7 días|Día 7-10|4-5 semanas|
|Costa seca|4-5 días|Día 6|4 semanas|
|Época lluviosa|7-14 días|Día 14-21|6-8 semanas|

> [!danger] **NUNCA USES ADOBES HÚMEDOS**
> 
> Un adobe que no ha secado completamente:
> 
> - Se deforma bajo peso
> - Crea juntas débiles
> - Genera grietas en el muro terminado
> - Puede colapsar la estructura
> 
> **Prueba:** Rompe un adobe a la mitad. El interior debe ser del MISMO color que el exterior. Si está más oscuro = todavía húmedo.

---

## 🔩 El Ferrocemento - Ciencia de la Malla

> _"El ferrocemento es músculo y hueso trabajando juntos. La malla es el músculo que resiste la tensión, el mortero es el hueso que resiste la compresión. Ninguno funciona solo."_

### Principio Estructural


```mermaid
flowchart LR
    subgraph TENSIÓN["🔴 Fuerzas de Tensión"]
        T1[Malla de alambre]
        T2[Varillas de refuerzo]
    end
    
    subgraph COMPRESIÓN["🔵 Fuerzas de Compresión"]
        C1[Mortero de cemento]
        C2[Arena estructural]
    end
    
    T1 --> E[⚖️ EQUILIBRIO<br>ESTRUCTURAL]
    T2 --> E
    C1 --> E
    C2 --> E
    
    E --> R[🏗️ Estructura<br>resistente y flexible]
    
    style TENSIÓN fill:#ffcccc
    style COMPRESIÓN fill:#cce5ff
    style E fill:#90EE90
```

### Materiales Críticos

> [!info] **ESPECIFICACIONES DE MALLA**
> 
> |Tipo de Malla|Calibre|Abertura|Uso en Silo|Observaciones|
> |---|---|---|---|---|
> |**Gallinero hexagonal**|20-22|2.5-5 cm|⭐ Ideal|Flexible, fácil de moldear|
> |**Electrosoldada**|14-16|5×5 cm|✅ Buena|Más rígida, para formas rectas|
> |**Malla mosquitero**|18-20|1-2 mm|⚠️ Complemento|Sola no sirve, refuerza superficie|
> |**Alambre tejido**|Variable|Variable|✅ Alternativa|Más trabajo pero funciona|
> 
> **Mínimo:** 2 capas de malla gallinero  
> **Ideal:** 3 capas con varillas de refuerzo verticales

> [!warning] **LA MALLA DEBE SER GALVANIZADA**
> 
> Malla sin galvanizar:
> 
> - Se oxida dentro del mortero
> - El óxido expande y revienta el concreto
> - Falla estructural en 5-10 años
> 
> Si solo tienes malla negra: pintarla con lechada de cemento antes de usar

### Mortero para Ferrocemento

> [!example] **PROPORCIÓN ESTÁNDAR**
> 
> |Componente|Proporción|Por Tanda (1 balde cemento)|
> |---|---|---|
> |Cemento|1 parte|1 balde (aprox. 15 kg)|
> |Arena fina|2-2.5 partes|2-2.5 baldes|
> |Agua|0.4-0.5 partes|6-8 litros|
> 
> **Consistencia:** Como crema espesa. Debe adherirse a la malla sin escurrir.

#### Aditivos Útiles

|Aditivo|Proporción|Beneficio|Alternativa Local|
|---|---|---|---|
|**Impermeabilizante integral**|Según envase|Reduce absorción de agua|Jabón de coco rallado (2%)|
|**Cal hidratada**|10% del cemento|Mejora trabajabilidad|—|
|**Fibra de polipropileno**|200g/saco cemento|Reduce microgrietas|Pelo de animal, fibra de cabuya|

> [!tip] **JABÓN DE COCO COMO IMPERMEABILIZANTE**
> 
> Técnica tradicional efectiva:
> 
> 1. Rallar 100g de jabón de coco por saco de cemento
> 2. Disolver en el agua de mezcla (tibia)
> 3. Mezclar con cemento y arena normalmente
> 
> **Resultado:** Mortero más impermeable y trabajable
> 
> ⚠️ No usar jabón con detergentes sintéticos

### Técnica de Aplicación


```mermaid
flowchart TD
    A[🔧 PASO 1<br>Armar estructura de malla] --> B[🔧 PASO 2<br>Aplicar primera capa<br>interior - 5mm]
    B --> C[⏰ PASO 3<br>Esperar 24h]
    C --> D[🔧 PASO 4<br>Aplicar segunda capa<br>interior - 5mm]
    D --> E[🔧 PASO 5<br>Aplicar capa exterior<br>10mm]
    E --> F[✋ PASO 6<br>Alisar superficie]
    F --> G[💧 PASO 7<br>Curado húmedo<br>28 días]
    
    style A fill:#4682B4,color:#fff
    style G fill:#228B22,color:#fff
```

> [!danger] **ESPESOR TOTAL MÍNIMO: 20-25 mm**
> 
> |Capa|Espesor|Función|
> |---|---|---|
> |Interior 1|5 mm|Fija malla, penetra huecos|
> |Interior 2|5 mm|Completa cobertura interior|
> |Exterior|10-15 mm|Protección, acabado, impermeabilidad|
> |**TOTAL**|**20-25 mm**|Mínimo estructural|
> 
> Menos de 20mm = malla expuesta = corrosión = falla

### Curado del Ferrocemento

> [!warning] **EL CURADO ES OBLIGATORIO - NO OPCIONAL**
> 
> El cemento necesita agua para completar su reacción química (hidratación).
> 
> |Día|% Resistencia|Qué Hacer|
> |---|---|---|
> |1|15%|Mantener húmedo, no tocar|
> |3|35%|Mojar 3 veces al día|
> |7|65%|Mojar 2 veces al día|
> |14|85%|Mojar 1 vez al día|
> |28|100%|Curado completo, listo para usar|
> 
> **Métodos de curado:**
> 
> - Rociar agua 2-3 veces al día
> - Cubrir con costales húmedos
> - Cubrir con plástico (retiene humedad)
> - Llenar el silo con agua (si es hermético)

---

## 📐 Diseño y Dimensionamiento

### Formas Óptimas para Silos


```mermaid
quadrantChart
    title Comparacion de Formas para Silos
    x-axis Facil de Construir --> Dificil de Construir
    y-axis Baja Eficiencia --> Alta Eficiencia
    quadrant-1 Ideal pero complejo
    quadrant-2 Optimo
    quadrant-3 Evitar
    quadrant-4 Aceptable
    Cilindrico: [0.7, 0.9]
    Conico: [0.8, 0.85]
    Cuadrado: [0.2, 0.4]
    Rectangular: [0.25, 0.35]
    Hexagonal: [0.5, 0.6]
    Domo: [0.9, 0.95]
```


> [!success] **FORMA RECOMENDADA: CILÍNDRICA**
> 
> **Ventajas:**
> 
> - ✅ Máxima capacidad por material usado
> - ✅ Distribuye presión uniformemente
> - ✅ Sin esquinas donde acumulen plagas
> - ✅ Más fácil de limpiar
> - ✅ Estructuralmente más fuerte
> 
> **Desventaja:**
> 
> - ⚠️ Requiere técnica para construir curvas (adobe)
> - ⚠️ O molde/estructura auxiliar (ferrocemento)

### Cálculo de Capacidad

> [!info] **FÓRMULA DE CAPACIDAD**
> 
> Para silo cilíndrico:
> 
> **Volumen (m³) = π × r² × h**
> 
> Donde:
> 
> - π = 3.14159
> - r = radio interior en metros
> - h = altura útil en metros (descontando techo y base)
> 
> **Capacidad (kg) = Volumen × Densidad del grano**

#### Densidad de Granos Comunes

|Grano|Densidad (kg/m³)|1 m³ =|
|---|---|---|
|Maíz seco desgranado|720-760|~740 kg|
|Trigo|750-800|~775 kg|
|Cebada|600-680|~640 kg|
|Fréjol/frijol|750-850|~800 kg|
|Arveja seca|780-820|~800 kg|
|Arroz con cáscara|550-600|~575 kg|
|Arroz pilado|800-850|~825 kg|
|Quinua|680-720|~700 kg|

#### Tabla de Dimensiones Recomendadas

> [!example] **SILOS CILÍNDRICOS - DIMENSIONES ESTÁNDAR**
> 
> |Capacidad Objetivo|Diámetro Interior|Altura Útil|Volumen Real|Capacidad Maíz|
> |---|---|---|---|---|
> |**500 kg**|1.0 m|1.0 m|0.79 m³|~580 kg|
> |**1,000 kg**|1.2 m|1.3 m|1.47 m³|~1,090 kg|
> |**2,000 kg**|1.5 m|1.5 m|2.65 m³|~1,960 kg|
> |**3,000 kg**|1.8 m|1.5 m|3.82 m³|~2,825 kg|
> |**5,000 kg**|2.0 m|2.0 m|6.28 m³|~4,650 kg|
> 
> **Nota:** Altura útil = altura total menos 30 cm de espacio superior para carga

> [!tip] **REGLA PRÁCTICA DE DIMENSIONAMIENTO**
> 
> Para silos pequeños y medianos:
> 
> **Diámetro : Altura = 1 : 1 hasta 1 : 1.5**
> 
> - Más alto que ancho = inestable, difícil llenar
> - Más ancho que alto = desperdicia espacio, difícil vaciar
> 
> **Altura máxima recomendada:** 2.5 m (accesibilidad, estabilidad)

### Calculadora Visual de Capacidad


```mermaid
flowchart TD
    A[🌾 ¿Cuánto grano<br>necesitas almacenar?] --> B{Cantidad}
    
    B -->|"< 500 kg<br>(familia pequeña)"| C[📏 Silo 1.0m × 1.0m<br>Construcción: 1 semana]
    B -->|"500-1500 kg<br>(familia grande)"| D[📏 Silo 1.2m × 1.3m<br>Construcción: 2 semanas]
    B -->|"1500-3000 kg<br>(comunidad pequeña)"| E[📏 Silo 1.5-1.8m × 1.5m<br>Construcción: 3 semanas]
    B -->|"> 3000 kg<br>(comunidad/comercial)"| F[📏 Silo 2.0m × 2.0m<br>o múltiples silos<br>Construcción: 4+ semanas]
    
    C --> G[🧱 Adobe o<br>🔩 Ferrocemento<br>Ambos viables]
    D --> G
    E --> H[🔩 Ferrocemento preferido<br>por capacidad]
    F --> H
    
    style C fill:#90EE90
    style D fill:#90EE90
    style E fill:#87CEEB
    style F fill:#87CEEB
```

### Espesor de Muros

> [!warning] **ESPESORES MÍNIMOS ESTRUCTURALES**
> 
> #### Adobe
> 
> |Altura del Silo|Espesor Mínimo Muro|Observación|
> |---|---|---|
> |Hasta 1.5 m|25-30 cm (1 adobe)|Refuerzo en esquinas si hay|
> |1.5 - 2.0 m|30-40 cm|Considerar contrafuertes|
> |2.0 - 2.5 m|40-50 cm|Contrafuertes obligatorios|
> 
> #### Ferrocemento
> 
> |Altura del Silo|Espesor Mínimo|Capas de Malla|
> |---|---|---|
> |Hasta 2.0 m|20-25 mm|2-3 capas|
> |2.0 - 3.0 m|25-30 mm|3-4 capas|
> |Mayor a 3.0 m|30-40 mm + refuerzos|4+ capas + varillas|

---

## 🗺️ Planificación del Sitio

### Ubicación Ideal


```mermaid
flowchart TD
    subgraph TERRENO["🏔️ CARACTERÍSTICAS DEL TERRENO"]
        T1[Elevado sobre alrededores]
        T2[Suelo firme, no arcilla expansiva]
        T3[Alejado de árboles >3m]
        T4[Sin riesgo de inundación]
    end
    
    subgraph ACCESO["🚶 ACCESIBILIDAD"]
        A1[Cerca de vivienda vigilancia]
        A2[Camino para carretilla]
        A3[Espacio para maniobra de carga]
    end
    
    subgraph CLIMA["🌤️ PROTECCIÓN CLIMÁTICA"]
        C1[Entrada opuesta a vientos de lluvia]
        C2[Sombra parcial ideal]
        C3[Drenaje natural alejado]
    end
    
    TERRENO --> OK[✅ SITIO ADECUADO]
    ACCESO --> OK
    CLIMA --> OK
    
    style OK fill:#228B22,color:#fff
```

> [!example]- **DIAGRAMA DE SITIO IDEAL** _(Click para expandir)_
> 
> text
> 
> ```
> ┌─────────────────────────────────────────────────────────────┐
> │                    PLANIFICACIÓN DEL SITIO                  │
> │                                                             │
> │    N                                                        │
> │    ↑                                                        │
> │    │     🌳          ← Árboles a >3m                        │
> │    │      (3m)                                              │
> │    │        ↓                                               │
> │    │    ┌───────┐                                           │
> │    │    │       │     ← SILO                                │
> │    │    │   ◯   │       (entrada hacia el Este              │
> │  ──┼────│       │        opuesto a vientos de lluvia)       │
> │    │    └───────┘                                           │
> │    │        ↑                                               │
> │    │      (3m)        ← Espacio de trabajo                  │
> │    │        ↓                                               │
> │    │    ═══════════   ← Camino de acceso (carretilla)       │
> │    │                                                        │
> │    │    ↓ Pendiente para drenaje (alejado del silo)         │
> │    │    ▼▼▼▼▼▼▼▼▼▼▼                                         │
> │                                                             │
> │    🏠 Casa a 10-30m (vigilancia, no demasiado cerca)        │
> │                                                             │
> └─────────────────────────────────────────────────────────────┘
> ```

### Orientación según Clima Regional

|Zona|Vientos de Lluvia|Orientación Entrada|Techo Inclinado Hacia|
|---|---|---|---|
|**Sierra Norte** (Carchi, Imbabura)|Oeste/Noroeste|Este|Oeste|
|**Sierra Central** (Pichincha, Cotopaxi)|Oeste|Este|Oeste|
|**Sierra Sur** (Azuay, Loja)|Suroeste|Noreste|Suroeste|
|**Costa Norte** (Esmeraldas)|Oeste|Este|Oeste|
|**Costa Central** (Guayas)|Suroeste|Noreste|Suroeste/Oeste|
|**Amazonía**|Este|Oeste|Este|


---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Prueba del Frasco** _(Click para expandir)_
> 
> **Escena:** Primer plano de un frasco de vidrio transparente (tipo conserva) mostrando las capas sedimentadas de una prueba de suelo. El frasco está sobre una mesa de madera rústica con luz natural lateral. Se ven claramente tres capas: arena gruesa en el fondo (color beige/gris), limo en el medio (marrón claro), arcilla arriba (marrón rojizo). Una mano morena sostiene el frasco inclinándolo ligeramente para mostrar las capas.
> 
> **Estilo:** Fotografía educativa realista, enfoque nítido, colores naturales
> 
> **Elementos clave:**
> 
> - Frasco de vidrio transparente con tapa metálica
> - Tres capas claramente diferenciadas por color y textura
> - Regla o marcas en el frasco mostrando porcentajes
> - Mano de trabajador rural sosteniendo el frasco
> - Fondo: mesa de madera, quizás algunas herramientas de albañilería desenfocadas
> 
> **Texto en imagen:** Etiquetas señalando "ARENA 30%", "LIMO 25%", "ARCILLA 45%" con líneas apuntando a cada capa
> 
> **Proporción:** 4:3 (vertical)

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Capas de Ferrocemento** _(Click para expandir)_
> 
> **Escena:** Diagrama de corte transversal mostrando las capas de un muro de ferrocemento. Vista en sección donde se aprecia: malla de gallinero hexagonal en el centro, mortero gris cubriendo ambos lados, con indicadores de espesor. Una mano con guante aplica mortero con llana metálica.
> 
> **Estilo:** Ilustración técnica educativa, colores claros, líneas definidas
> 
> **Elementos clave:**
> 
> - Corte transversal mostrando: mortero exterior (10-15mm) → malla de gallinero (2-3 capas visibles) → mortero interior (10mm)
> - Malla hexagonal claramente visible con patrón característico
> - Flechas indicando espesores
> - Mano aplicando mortero con técnica correcta
> - Varilla de refuerzo vertical visible
> 
> **Texto en imagen:**
> 
> - "Capa exterior: 10-15mm"
> - "Malla galvanizada: 2-3 capas"
> - "Capa interior: 10mm"
> - "Espesor total: 20-25mm mínimo"
> 
> **Proporción:** 16:9

---
## 🧱 CONSTRUCCIÓN DEL SILO DE ADOBE

> _"Construir con adobe es como criar un hijo. Requiere paciencia, atención constante, y no puedes apurar los tiempos. El barro te enseña a esperar. Si lo respetas, te da una estructura que verán tus nietos."_  
> — **Maestro Segundo Morocho**

### Visión General del Proceso


```mermaid
gantt
    title Cronograma de Construcción - Silo Adobe 1,000 kg
    dateFormat  X
    axisFormat %s
    
    section Preparación
    Selección y preparación sitio    :a1, 0, 2
    Fabricación de adobes (100-150)  :a2, 1, 14
    Secado de adobes                 :a3, 3, 28
    
    section Cimientos
    Excavación                       :b1, 21, 2
    Base de piedra                   :b2, 23, 2
    Plataforma elevada               :b3, 25, 3
    
    section Muros
    Primeras 5 hiladas               :c1, 28, 4
    Hiladas 6-10                     :c2, 32, 4
    Hiladas 11-15 (si aplica)        :c3, 36, 4
    Curado de muros                  :c4, 35, 14
    
    section Acabados
    Estructura de techo              :d1, 42, 3
    Colocación cubierta              :d2, 45, 2
    Enlucido exterior                :d3, 47, 3
    Enlucido interior                :d4, 50, 2
    Sistema de acceso                :d5, 52, 2
    
    section Curado Final
    Secado completo                  :e1, 54, 14
```

> [!info] **RESUMEN DE TIEMPOS**
> 
> |Fase|Duración|Personal|Puede Paralelizarse|
> |---|---|---|---|
> |Fabricación adobes|10-14 días|2-3 personas|✅ Sí, con otras tareas|
> |Secado adobes|21-28 días|—|✅ Obligatorio esperar|
> |Cimientos y base|5-7 días|2-4 personas|❌ Secuencial|
> |Levantamiento muros|8-12 días|2-3 personas|❌ Secuencial|
> |Techo y acabados|7-10 días|2-3 personas|❌ Secuencial|
> |Curado final|14-21 días|—|✅ Solo supervisión|
> |**TOTAL MÍNIMO**|**6-8 semanas**|—|—|

---

## Fase 1: Preparación del Sitio

### Paso 1.1 - Limpieza y Nivelación

> [!example] **PROCEDIMIENTO DE PREPARACIÓN**
> 
> **Materiales necesarios:**
> 
> - Pala, pico, rastrillo
> - Estacas (8-12)
> - Cordel (20+ metros)
> - Nivel de manguera o plomada
> - Carretilla
> 
> **Área a preparar:** Diámetro del silo + 2 metros adicionales en todas direcciones

text

```
┌─────────────────────────────────────────────────────────────┐
│              ÁREA DE PREPARACIÓN DEL SITIO                  │
│                                                             │
│         ┌─────────── 5.0 m ───────────┐                    │
│         │                             │                    │
│         │    ┌─────────────────┐      │                    │
│         │    │                 │      │                    │
│         │    │   ┌───────┐     │      │ ← Área de trabajo  │
│    5.0m │    │   │ SILO  │     │      │   (preparación,    │
│         │    │   │ 1.5m  │     │      │   mezcla, acceso)  │
│         │    │   └───────┘     │      │                    │
│         │    │                 │      │                    │
│         │    └─────────────────┘      │                    │
│         │         ↑                   │                    │
│         │    Área de cimientos        │                    │
│         │    (silo + 50cm extra)      │                    │
│         └─────────────────────────────┘                    │
│                                                             │
│    Pendiente de drenaje: 2-3% alejándose del centro →→→    │
└─────────────────────────────────────────────────────────────┘
```

**Secuencia de trabajo:**

1. **Marcar el centro** con estaca firme
2. **Trazar círculo** del silo usando cordel como compás
3. **Marcar área total** de trabajo (silo + 2m)
4. **Remover vegetación** completamente (raíces incluidas)
5. **Excavar capa orgánica** (primeros 10-20 cm de tierra negra)
6. **Nivelar** dejando pendiente suave hacia afuera (2-3%)
7. **Compactar** con pisón o rodillo improvisado

> [!warning] **NO OMITIR**
> 
> - La capa orgánica (tierra negra con raíces) DEBE removerse. Si queda debajo de los cimientos, se descompone y causa asentamientos.
> - Compactar bien: saltar sobre el área. Si deja huellas profundas, necesita más compactación.

### Paso 1.2 - Verificación de Drenaje


```mermaid
flowchart TD
    A[🌧️ Prueba de Drenaje] --> B[Hacer charco de<br>10 litros de agua]
    B --> C{¿Cuánto tarda<br>en drenar?}
    
    C -->|"< 30 minutos"| D[✅ Drenaje excelente<br>Continuar]
    C -->|"30-60 minutos"| E[⚠️ Drenaje aceptable<br>Elevar base 10cm extra]
    C -->|"> 60 minutos"| F[❌ Drenaje pobre]
    
    F --> G{Soluciones}
    G --> G1[Excavar canal de<br>drenaje perimetral]
    G --> G2[Agregar capa de<br>grava 15-20 cm]
    G --> G3[Considerar otro sitio]
    
    G1 --> H[Repetir prueba]
    G2 --> H
    H --> C
    
    style D fill:#228B22,color:#fff
    style F fill:#DC143C,color:#fff
```

---

## Fase 2: Fabricación Masiva de Adobes

### Paso 2.1 - Cálculo de Adobes Necesarios

> [!info] **FÓRMULA DE CÁLCULO**
> 
> Para silo cilíndrico:
> 
> **Adobes = (Perímetro × Altura × 1.2) ÷ Área de cara del adobe**
> 
> El factor 1.2 compensa desperdicios y cortes.

#### Tabla de Referencia Rápida

|Diámetro Silo|Altura Muro|Adobe 30×15×10|Adobe 25×12×8|Observación|
|---|---|---|---|---|
|1.0 m|1.2 m|85-100|130-150|Familia pequeña|
|1.2 m|1.5 m|130-150|200-230|Familia mediana|
|1.5 m|1.5 m|160-180|250-280|Familia grande|
|1.8 m|1.8 m|230-260|360-400|Comunidad pequeña|
|2.0 m|2.0 m|290-330|450-500|Comunidad|

> [!tip] **FABRICAR 20% EXTRA**
> 
> Siempre fabrica más adobes de los calculados:
> 
> - 5-10% se rompen durante fabricación o transporte
> - 5-10% se descartan por defectos
> - Sobrarán para reparaciones futuras
> 
> **150 adobes calculados → Fabricar 180 adobes**

### Paso 2.2 - Estación de Producción

text

```
┌─────────────────────────────────────────────────────────────┐
│              ESTACIÓN DE FABRICACIÓN DE ADOBES              │
│                                                             │
│    ┌─────────────────────────────────────────────────┐      │
│    │                ÁREA DE SECADO                   │      │
│    │                                                 │      │
│    │    □ □ □ □ □ □ □ □ □ □ □ □ □ □ □ □ □          │      │
│    │    □ □ □ □ □ □ □ □ □ □ □ □ □ □ □ □ □          │      │
│    │    □ □ □ □ □ □ □ □ □ □ □ □ □ □ □ □ □          │      │
│    │                                                 │      │
│    │    Superficie plana, protegida de lluvia        │      │
│    │    Espacio: 0.1 m² por adobe                    │      │
│    └─────────────────────────────────────────────────┘      │
│                          ↑                                  │
│                          │ Transporte                       │
│                          │                                  │
│    ┌──────────────────────────────────────┐                │
│    │         ÁREA DE MOLDEO               │                │
│    │                                       │                │
│    │    [MOLDES]  ←──  [MEZCLA]           │                │
│    │       ↓            LISTA             │                │
│    │    Moldear         ↑                 │                │
│    │    aquí       Carretilla             │                │
│    └──────────────────────────────────────┘                │
│                          ↑                                  │
│    ┌──────────────────────────────────────┐                │
│    │         ÁREA DE MEZCLA (Poza)        │                │
│    │                                       │                │
│    │    ╔═══════════════════════╗         │                │
│    │    ║                       ║ ← Poza  │                │
│    │    ║   Tierra + Agua +     ║   2×2m  │                │
│    │    ║   Paja mezclándose    ║   ×30cm │                │
│    │    ║                       ║         │                │
│    │    ╚═══════════════════════╝         │                │
│    │                                       │                │
│    │    [PAJA]  [TIERRA]  [AGUA]          │                │
│    │    Materias primas cerca              │                │
│    └──────────────────────────────────────┘                │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Paso 2.3 - Proceso de Fabricación Diaria

> [!example] **RUTINA DIARIA DE PRODUCCIÓN**
> 
> **Meta:** 30-50 adobes por día (2 personas)
> 
> |Hora|Actividad|Duración|Responsable|
> |---|---|---|---|
> |6:00|Preparar mezcla del día anterior (agregar paja)|30 min|Persona 1|
> |6:30|Iniciar nueva tanda de remojo|20 min|Persona 2|
> |7:00|Moldear adobes (tanda 1: 15-20)|2 h|Ambos|
> |9:00|Descanso, voltear adobes anteriores|30 min|Ambos|
> |9:30|Moldear adobes (tanda 2: 15-20)|2 h|Ambos|
> |11:30|Almuerzo|1 h|—|
> |12:30|Pisar mezcla en remojo|1 h|Persona 1|
> |13:30|Moldear adobes (tanda 3: 10-15)|1.5 h|Ambos|
> |15:00|Cubrir adobes frescos si hay sol fuerte|30 min|Persona 2|
> |15:30|Preparar materiales para mañana|1 h|Ambos|
> |16:30|Fin del día|—|—|

### Paso 2.4 - Control de Calidad de Adobes

> [!warning] **DEFECTOS A RECHAZAR**
> 
> |Defecto|Causa|Acción|
> |---|---|---|
> |Grietas profundas (>3mm)|Mucha arcilla, secado rápido|Descartar, ajustar mezcla|
> |Se deshace al manipular|Poca arcilla, poco pisado|Descartar, más arcilla|
> |Deformación severa|Muy húmedo al moldear|Descartar, menos agua|
> |Paja visible sobresaliendo mucho|Paja muy larga|Usar (no ideal), picar más|
> |Superficie escamosa|Secado en sol directo intenso|Usar para interior|

> [!success] **ADOBE DE BUENA CALIDAD**
> 
> ✅ Color uniforme (más claro que cuando estaba húmedo)  
> ✅ Superficie firme, sin grietas mayores a 2mm  
> ✅ Sonido seco "toc" al golpear (no sordo "pum")  
> ✅ No se marca con la uña (sí con clavo)  
> ✅ Soporta peso de persona parada sobre él  
> ✅ Al romperlo, interior del mismo color que exterior

---

## Fase 3: Cimientos y Base Elevada

> [!danger] **PRINCIPIO CRÍTICO**
> 
> **El silo NUNCA debe tocar el suelo directamente.**
> 
> La humedad del suelo sube por capilaridad y destruye:
> 
> - Los adobes inferiores (se deshacen)
> - El grano almacenado (se pudre)
> 
> **Mínimo absoluto:** 30 cm de elevación sobre base impermeable

### Paso 3.1 - Excavación de Cimientos


```mermaid
flowchart TD
    A[📐 Marcar perímetro<br>Diámetro silo + 40cm] --> B[⛏️ Excavar zanja<br>circular]
    B --> C[Profundidad: 30-40 cm<br>Ancho: 40-50 cm]
    C --> D[Fondo firme y nivelado]
    D --> E{¿Suelo firme?}
    
    E -->|Sí| F[Compactar fondo<br>con pisón]
    E -->|No, suelo blando| G[Excavar 15 cm más<br>Rellenar con grava<br>y compactar]
    
    F --> H[✅ Listo para<br>base de piedra]
    G --> F
    
    style H fill:#228B22,color:#fff
```

### Paso 3.2 - Base de Piedra (Cimiento Ciclópeo)

> [!info] **CONSTRUCCIÓN DE LA BASE**
> 
> **Materiales:**
> 
> - Piedras grandes (15-30 cm): 0.3-0.5 m³
> - Piedras medianas (5-15 cm): 0.2-0.3 m³
> - Arena o tierra: para rellenar huecos
> - Agua: para asentar
> 
> **Altura total de base:** 40-60 cm sobre nivel del suelo

text

```
┌─────────────────────────────────────────────────────────────┐
│              CORTE TRANSVERSAL DE CIMIENTOS                 │
│                                                             │
│     Nivel del suelo                                         │
│    ═══════════════════════════════════════════════════      │
│         ↑                                                   │
│         │ 30-40 cm                                          │
│         │ sobre suelo     ┌───────────────────┐             │
│         ↓                 │  PLATAFORMA       │             │
│    ┌────────────────────┬─┴───────────────────┴─┬─────┐     │
│    │░░░░░░░░░░░░░░░░░░░░│                       │░░░░░│     │
│    │░░ PIEDRAS GRANDES ░░│   Área interior      │░░░░░│     │
│    │░░░ con mortero ░░░░│   rellena con        │░░░░░│     │
│    │░░░ de barro ░░░░░░░│   grava compactada   │░░░░░│     │
│    │░░░░░░░░░░░░░░░░░░░░│                       │░░░░░│     │
│    └────────────────────┴───────────────────────┴─────┘     │
│    ════════════════════════════════════════════════════     │
│         ↑               Fondo de excavación                 │
│         │ 30-40 cm      (compactado)                       │
│         │ bajo suelo                                        │
│         ↓                                                   │
│                                                             │
│    Ancho total base: 50-60 cm                               │
│    (Mayor que el muro de adobe)                             │
└─────────────────────────────────────────────────────────────┘
```

**Secuencia de construcción:**

> [!example]- **PASOS DETALLADOS** _(Click para expandir)_
> 
> #### 1. Primera capa (fondo de zanja)
> 
> - Colocar piedras grandes planas en el fondo
> - Orientar cara plana hacia arriba
> - Rellenar huecos con piedras pequeñas
> - Verter tierra húmeda o mortero de barro
> - Compactar golpeando con mazo
> 
> #### 2. Capas intermedias
> 
> - Continuar con piedras medianas y grandes
> - Intercalar tamaños (trabar como puzzle)
> - Cada 15-20 cm, rellenar y compactar
> - Verificar nivel horizontal frecuentemente
> 
> #### 3. Última capa (sobre nivel de suelo)
> 
> - Usar piedras más planas en la superficie
> - Crear superficie lo más nivelada posible
> - Esta será la base para la plataforma
> 
> #### 4. Relleno interior
> 
> - El área dentro del anillo de piedra se rellena con:
>     - Grava gruesa (15-20 cm)
>     - Piedra pequeña (10-15 cm)
>     - Arena compactada (5-10 cm)
> - Compactar cada capa
> 
> #### 5. Plataforma superior
> 
> - Sobre todo, colocar capa de mortero de barro (5-8 cm)
> - O una capa de adobes acostados
> - Nivelar cuidadosamente
> - Dejar secar 3-5 días antes de levantar muros

### Paso 3.3 - Barrera de Humedad

> [!tip] **CAPA IMPERMEABILIZANTE**
> 
> Entre la base de piedra y los primeros adobes, colocar:
> 
> |Opción|Material|Efectividad|Disponibilidad|
> |---|---|---|---|
> |**Ideal**|Plástico grueso (polietileno)|⭐⭐⭐⭐⭐|Ferretería|
> |**Buena**|Capa de cal (5 cm)|⭐⭐⭐⭐|Cal viva + agua|
> |**Aceptable**|Tejas o ladrillo cocido|⭐⭐⭐|Reciclado|
> |**Tradicional**|Ceniza compactada (10 cm)|⭐⭐⭐|Fogón|
> |**Mínima**|Mortero con cal|⭐⭐|Cal + arena|

---

## Fase 4: Levantamiento de Muros

### Paso 4.1 - Preparación del Mortero de Pega

> [!info] **MORTERO PARA JUNTAS**
> 
> **Composición:**
> 
> |Componente|Proporción|Función|
> |---|---|---|
> |Barro (mismo del adobe)|3 partes|Base|
> |Arena fina|1 parte|Reduce grietas|
> |Paja picada corta (2-3 cm)|Puñado|Refuerzo|
> |Agua|Hasta consistencia cremosa|Trabajabilidad|
> 
> **Consistencia:** Como mantequilla blanda. Debe untarse fácil pero no escurrir.

### Paso 4.2 - Técnica de Muros Cilíndricos

> [!warning] **DESAFÍO PRINCIPAL**
> 
> Los adobes son rectangulares, el silo es cilíndrico. Hay tres soluciones:


```mermaid
flowchart TD
    A[🧱 ¿Cómo hacer<br>muro curvo con<br>adobes rectos?] --> B{Opciones}
    
    B --> C[OPCIÓN 1<br>Adobes pequeños<br>+ juntas gruesas]
    B --> D[OPCIÓN 2<br>Adobes trapezoidales<br>cortados]
    B --> E[OPCIÓN 3<br>Muro poligonal<br>8-12 lados]
    
    C --> C1[Más fácil<br>Más mortero<br>Menos resistente]
    D --> D1[Mejor acabado<br>Más trabajo<br>Más desperdicio]
    E --> E1[Más fácil<br>Esquinas débiles<br>Funcional]
    
    C1 --> F[✅ Recomendado<br>para principiantes]
    D1 --> G[✅ Recomendado<br>para expertos]
    E1 --> H[✅ Alternativa<br>válida]
    
    style F fill:#90EE90
    style G fill:#87CEEB
    style H fill:#DDA0DD
```

#### Opción 1: Adobes Pequeños con Juntas Gruesas (Recomendada)

text

```
┌─────────────────────────────────────────────────────────────┐
│         VISTA SUPERIOR - ACOMODACIÓN EN CURVA               │
│                                                             │
│                      Radio del silo                         │
│                           ↓                                 │
│              ┌───────────────────────┐                     │
│             ╱                         ╲                    │
│            ╱   ┌─────┐ ┌─────┐ ┌─────┐ ╲                   │
│           │    │ADOBE│ │ADOBE│ │ADOBE│  │                  │
│           │    └─────┘ └─────┘ └─────┘  │                  │
│           │     ↑           ↑           │                  │
│           │   Junta       Junta         │                  │
│           │   gruesa      gruesa        │                  │
│           │   (exterior)  (exterior)    │                  │
│            ╲                           ╱                   │
│             ╲                         ╱                    │
│              └───────────────────────┘                     │
│                                                             │
│    JUNTA EXTERIOR: 3-5 cm (forma la curva)                 │
│    JUNTA INTERIOR: 1-2 cm (mínima)                         │
│                                                             │
│    Usar adobes de 25×12×8 cm para curvas más suaves        │
└─────────────────────────────────────────────────────────────┘
```

> [!tip] **CÁLCULO DE JUNTAS**
> 
> Para silo de 1.5 m de diámetro interior usando adobes de 25 cm:
> 
> - Perímetro interior = π × 1.5 = 4.71 m
> - Número de adobes por hilada = ~19 adobes
> - Junta interior promedio = 1.5 cm
> - Junta exterior promedio = 4-5 cm
> 
> **Regla:** A menor diámetro, usar adobes más pequeños o más juntas.

### Paso 4.3 - Colocación Hilada por Hilada

> [!example] **SECUENCIA DE COLOCACIÓN**
> 
> #### Primera Hilada (La Más Importante)
> 
> 1. **Tender cordel guía** alrededor del perímetro a altura del adobe
> 2. **Mojar la base** donde irán los adobes (mejora adherencia)
> 3. **Aplicar mortero** de 2-3 cm de espesor
> 4. **Colocar primer adobe** verificando:
>     - Nivel horizontal (burbuja o agua)
>     - Alineación con el centro (usar cordel desde estaca central)
> 5. **Aplicar mortero lateral** en la junta
> 6. **Colocar siguiente adobe** presionando contra el anterior
> 7. **Verificar nivel** cada 3-4 adobes
> 8. **Completar la hilada** dejando espacio para la puerta inferior
> 9. **Dejar secar 24-48 horas** antes de siguiente hilada


```mermaid
flowchart TD
    A[🧱 Primera hilada<br>completa y nivelada] --> B[⏰ Esperar 24-48h]
    B --> C[🧱 Segunda hilada<br>TRASLAPAR juntas]
    C --> D[⏰ Esperar 24h]
    D --> E[🧱 Tercera hilada]
    E --> F{¿Llegó a<br>altura de<br>puerta inferior?}
    
    F -->|No| G[Continuar<br>hiladas]
    G --> D
    
    F -->|Sí| H[📐 Instalar marco<br>de puerta]
    H --> I[Continuar hiladas<br>alrededor del marco]
    I --> J{¿Llegó a<br>altura del<br>techo?}
    
    J -->|No| I
    J -->|Sí| K[🏠 Instalar<br>viga perimetral<br>estructura de techo]
    
    style A fill:#8B4513,color:#fff
    style K fill:#228B22,color:#fff
```

### Paso 4.4 - Regla del Traslape

> [!danger] **OBLIGATORIO: JUNTAS TRASLAPADAS**
> 
> Las juntas verticales de una hilada NUNCA deben coincidir con las de la hilada inferior.
> 
> **Mínimo traslape:** 1/3 del largo del adobe (8-10 cm)  
> **Ideal:** 1/2 del largo del adobe (12-15 cm)

text

```
┌─────────────────────────────────────────────────────────────┐
│              VISTA FRONTAL - PATRÓN DE TRASLAPE             │
│                                                             │
│    CORRECTO ✅                    INCORRECTO ❌              │
│                                                             │
│    ┌──────┬──────┬──────┐       ┌──────┬──────┬──────┐     │
│    │      │      │      │       │      │      │      │     │
│    └──────┴──────┴──────┘       └──────┴──────┴──────┘     │
│       ┌──────┬──────┬──────┐       ┌──────┬──────┬──────┐  │
│       │      │      │      │       │      │      │      │  │
│       └──────┴──────┴──────┘       └──────┴──────┴──────┘  │
│    ┌──────┬──────┬──────┐       ┌──────┬──────┬──────┐     │
│    │      │      │      │       │      │      │      │     │
│    └──────┴──────┴──────┘       └──────┴──────┴──────┘     │
│                                         ↑                   │
│    Las juntas verticales          Juntas alineadas =        │
│    nunca se alinean               MURO DÉBIL, se agrieta    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Paso 4.5 - Ritmo de Construcción

> [!warning] **NO CONSTRUIR DEMASIADO RÁPIDO**
> 
> El peso de las hiladas superiores puede deformar las inferiores si el mortero no ha secado.
> 
> |Hiladas por día|Condición|
> |---|---|
> |2-3 hiladas|Clima seco, sol, viento|
> |1-2 hiladas|Clima húmedo, nublado|
> |1 hilada|Época de lluvias|
> 
> **Regla general:** Si al presionar la junta de la hilada anterior deja marca profunda, esperar más tiempo.

### Paso 4.6 - Verificaciones Continuas

> [!abstract] **CHECKLIST POR CADA 3 HILADAS**
> 
> - [ ]  **Plomada:** Muro perfectamente vertical (no se inclina)
> - [ ]  **Nivel:** Cada hilada horizontal (sin ondulaciones)
> - [ ]  **Traslape:** Juntas nunca alineadas verticalmente
> - [ ]  **Juntas:** Completamente rellenas, sin huecos
> - [ ]  **Espesor:** Mortero uniforme (2-3 cm)
> - [ ]  **Círculo:** Diámetro consistente (medir con cordel desde centro)
> - [ ]  **Puerta:** Marco recto y nivelado
> - [ ]  **Humedad:** Hiladas inferiores secando bien

---

## Fase 5: Techo y Acabados

### Paso 5.1 - Viga Perimetral (Collar)

> [!info] **FUNCIÓN DEL COLLAR**
> 
> Es un anillo de madera o bambú que:
> 
> - Distribuye el peso del techo uniformemente
> - Une la parte superior de todos los muros
> - Evita que el muro se abra hacia afuera
> - Sirve de base para fijar la estructura del techo

text

```
┌─────────────────────────────────────────────────────────────┐
│              VISTA SUPERIOR - COLLAR PERIMETRAL             │
│                                                             │
│                    ┌─────────────────┐                     │
│                   ╱╱╲               ╱╲                     │
│                  ╱╱  ╲   VIGA      ╱  ╲                    │
│                 ╱╱    ╲  CENTRAL  ╱    ╲                   │
│                ╱╱      ╲        ╱      ╲                  │
│               ││        ╲      ╱        ││                 │
│               ││  COLLAR ╲    ╱ ANILLO  ││                 │
│               ││  MADERA  ╲  ╱  MADERA  ││ ← Vigas 8-10cm  │
│               ││           ╲╱           ││    diámetro     │
│               ││           ╱╲           ││                 │
│               ││          ╱  ╲          ││                 │
│                ╲╲        ╱    ╲        ╱╱                  │
│                 ╲╲      ╱      ╲      ╱╱                   │
│                  ╲╲    ╱        ╲    ╱╱                    │
│                   ╲╲  ╱          ╲  ╱╱                     │
│                    ╲╲╱            ╲╱╱                      │
│                     └──────────────┘                       │
│                                                             │
│    Material: Eucalipto, pino, o bambú grueso               │
│    Uniones: Amarradas con alambre o clavadas               │
│    El collar se empotra en la última hilada de adobe       │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Paso 5.2 - Estructura de Techo Cónico

> [!example] **COMPONENTES DEL TECHO**
> 
> |Elemento|Material|Dimensión|Cantidad|
> |---|---|---|---|
> |Collar perimetral|Eucalipto 10 cm Ø|Perímetro + 20%|2-3 tramos|
> |Vigas radiales|Eucalipto 8 cm Ø|Radio + 60 cm (alero)|6-8 vigas|
> |Poste central (opcional)|Eucalipto 12 cm Ø|Altura + 50 cm|1|
> |Largueros|Varas 5 cm Ø|Según diseño|10-15|
> |Cubierta|Teja, zinc, paja|Área + 20%|Según cálculo|

text

```
┌─────────────────────────────────────────────────────────────┐
│              CORTE LATERAL - TECHO CÓNICO                   │
│                                                             │
│                         ╱╲                                  │
│                        ╱  ╲  ← Punta (puede tener tapa      │
│                       ╱    ╲    o ventilación)              │
│                      ╱      ╲                               │
│                     ╱        ╲                              │
│                    ╱          ╲                             │
│                   ╱  CUBIERTA  ╲  ← Paja, teja, o zinc      │
│                  ╱   (INCLINADA ╲   Pendiente: 30-45°       │
│                 ╱     30-45°)    ╲                          │
│                ╱                  ╲                         │
│               ╱                    ╲                        │
│              ╱══════════════════════╲ ← ALERO (60-80 cm)    │
│             ╱                        ╲   PROTEGE EL MURO    │
│     ───────╱──────────────────────────╲───────              │
│            │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│                    │
│            │▓▓▓▓▓ MURO DE ADOBE ▓▓▓▓▓▓│                    │
│            │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│                    │
│            │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│                    │
│            └──────────────────────────┘                     │
│            ┌══════════════════════════┐                     │
│            │     BASE DE PIEDRA       │                     │
│            └══════════════════════════┘                     │
│                                                             │
│    ALERO MÍNIMO: 60 cm en todas direcciones                 │
│    Protege el adobe de la lluvia                            │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

> [!danger] **EL ALERO ES VITAL PARA EL ADOBE**
> 
> |Tamaño Alero|Protección|Vida Útil del Muro|
> |---|---|---|
> |Sin alero|❌ Ninguna|2-5 años|
> |30 cm|⚠️ Mínima|10-15 años|
> |**60 cm**|✅ Adecuada|20-30 años|
> |80-100 cm|⭐ Excelente|40+ años|
> 
> **El agua de lluvia es el enemigo #1 del adobe.**

### Paso 5.3 - Enlucido (Revoque)

> [!info] **CAPAS DE ENLUCIDO**
> 
> #### Enlucido Exterior (Obligatorio para adobe)
> 
> |Capa|Composición|Espesor|Función|
> |---|---|---|---|
> |Base|Barro + arena + paja corta|10-15 mm|Regularizar superficie|
> |Acabado|Barro + arena fina + cal (10%)|5-10 mm|Protección, estética|
> |Lechada (opcional)|Cal + agua|1-2 mm|Impermeabiliza, blanquea|
> 
> #### Enlucido Interior (Recomendado)
> 
> |Capa|Composición|Espesor|Función|
> |---|---|---|---|
> |Única|Barro + arena fina|8-12 mm|Superficie lisa, fácil limpieza|

> [!tip] **RECETA DE ENLUCIDO RESISTENTE**
> 
> **Para 1 m² de superficie:**
> 
> |Ingrediente|Cantidad|Preparación|
> |---|---|---|
> |Barro tamizado|5 kg|Remojar 24h|
> |Arena fina|2 kg|Tamizar|
> |Baba de nopal/tuna|1 L|Remojar pencas 3 días|
> |Cal apagada (opcional)|0.5 kg|Mezclar al final|
> |Paja finamente picada|200 g|Picar a 1-2 cm|
> 
> **La baba de nopal/tuna** actúa como impermeabilizante natural y mejora la adherencia. Extraer remojando pencas cortadas en agua por 3-5 días.

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Construcción de Muro Curvo** _(Click para expandir)_
> 
> **Escena:** Dos trabajadores rurales andinos construyendo un muro cilíndrico de adobe para silo. Uno está colocando un adobe mientras verifica con un cordel tenso desde una estaca central. El otro está aplicando mortero de barro con una paleta. El muro tiene 4-5 hiladas completadas, mostrando el patrón de juntas traslapadas. Se ve la base de piedra elevada debajo. Contexto: sierra ecuatoriana, día soleado, herramientas tradicionales visibles.
> 
> **Estilo:** Ilustración técnica educativa con elementos realistas, colores tierra cálidos
> 
> **Elementos clave:**
> 
> - Muro curvo de adobe en construcción (4-5 hiladas)
> - Estaca central con cordeles radiales para guía
> - Trabajador verificando alineación con cordel
> - Mortero de barro visible entre adobes
> - Base de piedra elevada (30 cm) claramente visible
> - Adobes apilados esperando ser usados
> - Balde con mortero
> - Nivel de burbuja o manguera con agua
> 
> **Texto en imagen:**
> 
> - "Cordel guía desde centro"
> - "Juntas traslapadas"
> - "Base elevada 30 cm"
> - "Junta exterior más gruesa (curva)"
> 
> **Proporción:** 16:9

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Sistema de Alero** _(Click para expandir)_
> 
> **Escena:** Silo de adobe completado mostrando claramente el sistema de techo con alero amplio. Vista en ángulo de 3/4 que muestra: techo cónico de teja o paja, alero sobresaliendo 60-80 cm del muro, estructura de madera visible bajo el alero, muro de adobe enlucido, y base de piedra. Incluir una persona parada junto al silo para escala. Gotas de lluvia cayendo y siendo desviadas por el alero (lluvia ligera).
> 
> **Estilo:** Ilustración técnica-arquitectónica, corte parcial mostrando estructura
> 
> **Elementos clave:**
> 
> - Techo cónico con pendiente 35-40°
> - Alero de 60-80 cm claramente medido
> - Vigas de madera visibles bajo el alero
> - Muro de adobe con enlucido exterior
> - Gotas de lluvia siendo desviadas lejos del muro
> - Líneas de goteo cayendo fuera de la base
> - Persona de referencia (altura ~1.7m)
> - Pequeña puerta inferior visible
> 
> **Texto en imagen:**
> 
> - "Alero 60-80 cm"
> - "Pendiente 35-40°"
> - "Lluvia desviada del muro"
> - Flechas mostrando trayectoria del agua
> 
> **Proporción:** 4:3

---
## 🔩 CONSTRUCCIÓN DEL SILO DE FERROCEMENTO

> _"El ferrocemento es como tejer una canasta de metal y luego vestirla de piedra. La malla es tu tejido, el mortero es tu vestido. Si el tejido está flojo, el vestido se cae. Si el vestido es muy delgado, el tejido se oxida. Ambos deben ser perfectos."_  
> — **Ing. Miguel Ángel Pauta**, constructor rural de Azuay

### Visión General del Proceso


```mermaid
gantt
    title Cronograma de Construcción - Silo Ferrocemento 1,500 kg
    dateFormat X
    axisFormat %s
    
    section Preparación
    Preparación del sitio           :a1, 0, 2
    Acopio de materiales            :a2, 0, 3
    Construcción base de piedra     :a3, 2, 4
    
    section Estructura
    Armado de varillas verticales   :b1, 6, 2
    Colocación malla (capas)        :b2, 8, 3
    Amarres y refuerzos             :b3, 10, 2
    
    section Mortero
    Primera capa interior           :c1, 12, 1
    Fraguado inicial 24h            :c2, 13, 1
    Segunda capa interior           :c3, 14, 1
    Capa exterior                   :c4, 15, 2
    Acabado y alisado               :c5, 17, 1
    
    section Curado
    Curado húmedo días 1-7          :d1, 18, 7
    Curado húmedo días 8-14         :d2, 25, 7
    Curado húmedo días 15-28        :d3, 32, 14
    
    section Acabados
    Instalación techo               :e1, 35, 3
    Sistema de acceso               :e2, 38, 2
    Inspección final                :e3, 40, 1
```

> [!success] **VENTAJAS DEL FERROCEMENTO**
> 
> |Aspecto|Beneficio|
> |---|---|
> |**Resistencia**|Soporta presión del grano sin deformarse|
> |**Impermeabilidad**|Excelente barrera contra humedad|
> |**Anti-roedores**|Imposible de roer o perforar|
> |**Durabilidad**|40-60 años con mantenimiento mínimo|
> |**Forma libre**|Fácil hacer cilindros perfectos|
> |**Reparable**|Parches simples con mortero|

---

## Fase 1: Estructura de Malla y Armado

### Paso 1.1 - Base y Cimientos

> [!info] **LA BASE ES IDÉNTICA AL SILO DE ADOBE**
> 
> Seguir exactamente los pasos de [[#Fase 3 Cimientos y Base Elevada]]:
> 
> 1. Excavación circular (diámetro + 40 cm)
> 2. Base de piedra ciclópea (40-60 cm altura)
> 3. Relleno interior con grava compactada
> 4. Plataforma superior nivelada
> 5. Barrera de humedad (plástico o cal)

### Paso 1.2 - Métodos de Armado

Existen tres métodos para crear la estructura cilíndrica de malla:


```mermaid
flowchart TD
    A[🔩 ¿Cómo armar<br>el cilindro de malla?] --> B{Elige tu método}
    
    B --> C[MÉTODO 1<br>Molde interior<br>removible]
    B --> D[MÉTODO 2<br>Armado libre<br>con varillas]
    B --> E[MÉTODO 3<br>Molde exterior<br>de tierra]
    
    C --> C1[✅ Más fácil<br>⚠️ Requiere molde<br>⭐ Mejor acabado interior]
    
    D --> D1[✅ Sin materiales extra<br>⚠️ Más difícil<br>⭐ Más flexible]
    
    E --> E1[✅ Muy estable<br>⚠️ Más trabajo<br>⭐ Ideal para grandes]
    
    C1 --> F[Recomendado para<br>PRINCIPIANTES]
    D1 --> G[Recomendado para<br>EXPERTOS]
    E1 --> H[Recomendado para<br>silos >2m diámetro]
    
    style F fill:#90EE90
    style G fill:#87CEEB
    style H fill:#DDA0DD
```

### Método 1: Molde Interior Removible (Recomendado)

> [!example] **CONSTRUCCIÓN DEL MOLDE**
> 
> **Materiales para molde:**
> 
> - Tablas de madera o bambú
> - Alambre para amarrar
> - Plástico grueso (para cubrir)
> 
> **Proceso:**

text

```
┌─────────────────────────────────────────────────────────────┐
│           MOLDE INTERIOR PARA FERROCEMENTO                  │
│                                                             │
│              VISTA SUPERIOR                                 │
│                                                             │
│                 ┌─────────────┐                            │
│                ╱       │       ╲                           │
│               ╱        │        ╲                          │
│              ╱    ┌────┴────┐    ╲                         │
│             │     │  POSTE  │     │                        │
│             │     │ CENTRAL │     │                        │
│             │     └────┬────┘     │                        │
│             │          │          │                        │
│             │   ───────┼───────   │ ← Travesaños           │
│             │          │          │   horizontales         │
│              ╲         │         ╱                         │
│               ╲   TABLAS VERTICALES (costillas)           │
│                ╲       │       ╱   amarradas al           │
│                 ╲      │      ╱    poste central          │
│                  └─────┴─────┘                             │
│                                                             │
│              VISTA LATERAL                                  │
│                                                             │
│                    │ ← Poste central sobresale             │
│                    │   para maniobrar                      │
│               ┌────┴────┐                                  │
│              ╱│         │╲                                 │
│             ╱ │         │ ╲                                │
│            ╱  │  MOLDE  │  ╲ ← Tablas verticales          │
│           │   │ INTERIOR│   │   formando cilindro         │
│           │   │(cubierto│   │                              │
│           │   │   con   │   │                              │
│           │   │plástico)│   │                              │
│           │   │         │   │                              │
│           └───┴─────────┴───┘                              │
│           ════════════════════ ← Base                      │
│                                                             │
│    El molde se cubre con plástico para que el mortero      │
│    no se pegue y pueda removerse después.                  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Pasos de construcción del molde:**

> [!abstract]- **PASOS DETALLADOS DEL MOLDE** _(Click para expandir)_
> 
> #### 1. Poste central
> 
> - Clavar poste de 10-12 cm Ø en el centro exacto de la base
> - Altura: altura del silo + 50 cm
> - Debe estar perfectamente vertical (verificar con plomada)
> 
> #### 2. Anillo inferior
> 
> - Amarrar un aro de alambre grueso o varilla flexible
> - Radio = radio interior del silo
> - A 5 cm sobre la base
> 
> #### 3. Anillo superior
> 
> - Igual que el inferior
> - A la altura final del muro
> 
> #### 4. Costillas verticales
> 
> - Amarrar tablas o varas cada 20-30 cm
> - Desde anillo inferior hasta superior
> - Todas deben tocar los aros y el poste
> 
> #### 5. Travesaños (opcional pero recomendado)
> 
> - Amarrar aros intermedios cada 40-50 cm de altura
> - Estabilizan las costillas
> 
> #### 6. Cubrir con plástico
> 
> - Envolver todo el exterior del molde con plástico
> - Fijar con cinta o amarres
> - El plástico evita que el mortero se pegue
> 
> #### 7. Verificación final
> 
> - El molde debe ser rígido (no se deforma al empujar)
> - Superficie exterior relativamente lisa
> - Circunferencia uniforme en toda la altura

### Paso 1.3 - Armado de Varillas de Refuerzo

> [!info] **ESTRUCTURA DE REFUERZO**
> 
> El ferrocemento para silos necesita:
> 
> |Elemento|Material|Espaciamiento|Función|
> |---|---|---|---|
> |**Varillas verticales**|Varilla 6mm o alambrón 8mm|Cada 20-25 cm|Resistir presión lateral|
> |**Anillos horizontales**|Varilla 6mm o alambre grueso|Cada 20-25 cm|Mantener forma circular|
> |**Malla de gallinero**|Calibre 20-22, hexagonal|2-3 capas|Refuerzo distribuido|

text

```
┌─────────────────────────────────────────────────────────────┐
│           ESTRUCTURA DE REFUERZO - VISTA DESARROLLADA       │
│                                                             │
│    (Imagina el cilindro "desenrollado" como una tela)       │
│                                                             │
│    ←───────────── Perímetro del cilindro ──────────────→    │
│                                                             │
│    │    │    │    │    │    │    │    │    │    │    │      │
│    │    │    │    │    │    │    │    │    │    │    │ ← Varillas
│    ├════╪════╪════╪════╪════╪════╪════╪════╪════╪════┤      verticales
│    │    │    │    │    │    │    │    │    │    │    │      (6mm)
│    ├════╪════╪════╪════╪════╪════╪════╪════╪════╪════┤      cada 20cm
│    │    │    │    │    │    │    │    │    │    │    │
│    ├════╪════╪════╪════╪════╪════╪════╪════╪════╪════┤ ← Anillos
│    │    │    │    │    │    │    │    │    │    │    │   horizontales
│    ├════╪════╪════╪════╪════╪════╪════╪════╪════╪════┤   cada 20cm
│    │    │    │    │    │    │    │    │    │    │    │
│    ├════╪════╪════╪════╪════╪════╪════╪════╪════╪════┤
│    │    │    │    │    │    │    │    │    │    │    │
│    └────┴────┴────┴────┴────┴────┴────┴────┴────┴────┘
│                                                             │
│    Sobre esta cuadrícula se envuelve la malla de gallinero  │
│    en 2-3 capas, cada capa en dirección opuesta.            │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Paso 1.4 - Colocación de la Malla

> [!warning] **PRINCIPIOS CRÍTICOS DE LA MALLA**
> 
> 1. **Mínimo 2 capas**, ideal 3 capas
> 2. **Capas en direcciones opuestas** (45° entre sí)
> 3. **Traslapes mínimos de 5 cm** entre paños
> 4. **Sin bolsas o arrugas** — debe quedar tensa
> 5. **Amarres cada 10-15 cm** en las intersecciones


```mermaid
flowchart TD
    A[🔩 Armado de malla] --> B[Colocar varillas<br>verticales sobre<br>el molde]
    B --> C[Amarrar anillos<br>horizontales a<br>las varillas]
    C --> D[Envolver PRIMERA<br>capa de malla<br>↗️ diagonal 45°]
    D --> E[Amarrar malla<br>a la estructura<br>cada 10-15 cm]
    E --> F[Envolver SEGUNDA<br>capa de malla<br>↘️ diagonal opuesta]
    F --> G[Amarrar segunda<br>capa igual]
    G --> H{¿Silo grande<br>>1.5m diámetro?}
    
    H -->|Sí| I[Agregar TERCERA<br>capa de malla]
    H -->|No| J[Verificar tensión<br>y amarres]
    
    I --> J
    J --> K[✅ Estructura lista<br>para mortero]
    
    style K fill:#228B22,color:#fff
```

> [!example]- **TÉCNICA DE ENVOLTURA DE MALLA** _(Click para expandir)_
> 
> #### Materiales por capa (silo 1.5m Ø × 1.5m alto):
> 
> - Malla gallinero: rollo de 1.5m ancho × 6-7m largo
> - Alambre de amarre calibre 18: ~0.5 kg
> - Alicates y tenazas
> 
> #### Secuencia:
> 
> **1. Preparar la malla**
> 
> - Desenrollar sobre superficie plana
> - Cortar al largo necesario (perímetro + 10 cm traslape)
> - Aplanar ondulaciones
> 
> **2. Primera capa (diagonal)**
> 
> - Comenzar desde la base
> - Inclinar la malla 45° respecto a horizontal
> - Envolver alrededor del molde/estructura
> - Traslapar 5 cm donde se encuentra el inicio
> - Amarrar cada 10-15 cm con alambre
> 
> **3. Segunda capa (diagonal opuesta)**
> 
> - Inclinar en dirección opuesta (-45°)
> - Esto crea un patrón de diamantes
> - Amarrar a la primera capa Y a las varillas
> 
> **4. Tercera capa (si aplica)**
> 
> - Puede ser horizontal
> - O repetir patrón diagonal
> 
> **5. Verificación**
> 
> - Empujar la malla: no debe haber bolsas
> - Golpear: debe sonar firme, no hueco
> - Verificar amarres: ninguno flojo

### Paso 1.5 - Refuerzos Especiales

> [!danger] **ZONAS QUE REQUIEREN REFUERZO EXTRA**
> 
> |Zona|Por Qué|Refuerzo|
> |---|---|---|
> |**Base (primeros 30 cm)**|Mayor presión del grano|Capa extra de malla + mortero más grueso|
> |**Bordes de aberturas**|Concentración de esfuerzos|Marco de varilla 8mm alrededor|
> |**Borde superior**|Manipulación, golpes|Anillo de varilla 8mm embebido|
> |**Unión con base**|Transición de materiales|Empotramiento 10 cm en base|

text

```
┌─────────────────────────────────────────────────────────────┐
│           DETALLE DE REFUERZOS ESPECIALES                   │
│                                                             │
│                  BORDE SUPERIOR                             │
│              ═══════════════════════                        │
│              ▓▓▓ Anillo varilla 8mm ▓▓▓                     │
│              ═══════════════════════                        │
│             │░░░░░░░░░░░░░░░░░░░░░░░│                      │
│             │░░                   ░░│                      │
│             │░░    ABERTURA       ░░│                      │
│             │░░    SUPERIOR       ░░│ ← Marco de varilla   │
│             │░░    (llenado)      ░░│   8mm alrededor      │
│             │░░                   ░░│                      │
│             │░░░░░░░░░░░░░░░░░░░░░░░│                      │
│             │                       │                      │
│             │    Muro normal        │                      │
│             │    (2-3 capas malla)  │                      │
│             │                       │                      │
│             │░░░░░░░░░░░░░░░░░░░░░░░│                      │
│             │░░    ABERTURA       ░░│ ← Marco de varilla   │
│             │░░    INFERIOR       ░░│   8mm alrededor      │
│             │░░    (vaciado)      ░░│                      │
│             │░░░░░░░░░░░░░░░░░░░░░░░│                      │
│    ════════════════════════════════════════                │
│    ▓▓▓▓▓▓▓▓▓▓▓▓ BASE REFORZADA ▓▓▓▓▓▓▓▓▓▓▓▓▓               │
│    ════════════════════════════════════════                │
│    │          │ ← Empotramiento 10 cm en base de piedra    │
│    └──────────┘                                            │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Fase 2: Aplicación de Mortero

### Paso 2.1 - Preparación del Mortero

> [!info] **MEZCLA DE MORTERO PARA FERROCEMENTO**
> 
> |Componente|Proporción|Por Balde de Cemento|
> |---|---|---|
> |Cemento Portland|1 parte|1 balde (~15 kg)|
> |Arena fina (tamizada)|2 partes|2 baldes|
> |Agua|0.45-0.5 partes|7-8 litros|
> |Aditivo impermeabilizante|Según envase|~100 ml|
> 
> **Consistencia:** Pasta espesa que se adhiere a la malla sin escurrir.

> [!warning] **CALIDAD DE LA ARENA**
> 
> La arena DEBE ser:
> 
> - ✅ Fina (pasa malla de 2mm)
> - ✅ Limpia (sin tierra, arcilla, hojas)
> - ✅ Angular (de río o triturada, no redonda de playa)
> 
> **Prueba:** Apretar arena húmeda en el puño. Al abrir:
> 
> - Si mantiene forma pero se desmorona al tocar = ✅ buena
> - Si queda como bola pegajosa = ❌ tiene arcilla
> - Si se desmorona inmediatamente = ❌ muy seca o muy gruesa

### Paso 2.2 - Secuencia de Aplicación


```mermaid
flowchart TD
    A[🧱 Aplicación de mortero] --> B[CAPA 1: Interior<br>5-8 mm<br>Desde DENTRO del molde]
    B --> C[⏰ Esperar 24 horas<br>Mantener húmedo]
    C --> D[CAPA 2: Interior<br>5-8 mm<br>Completar cobertura]
    D --> E[⏰ Esperar 24 horas]
    E --> F[CAPA 3: Exterior<br>10-12 mm<br>Desde AFUERA]
    F --> G[Alisar superficie<br>exterior con llana]
    G --> H[⏰ Curado 28 días<br>Mantener húmedo]
    H --> I[✅ Ferrocemento<br>completo]
    
    style B fill:#ADD8E6
    style D fill:#ADD8E6
    style F fill:#87CEEB
    style I fill:#228B22,color:#fff
```

### Paso 2.3 - Técnica de Aplicación

> [!example] **CAPA 1: PRIMERA INTERIOR**
> 
> **Objetivo:** Penetrar la malla y anclar el mortero desde adentro.
> 
> **Herramientas:**
> 
> - Llana metálica pequeña
> - Balde con mortero
> - Guantes de goma (cemento quema)
> - Tabla para empujar desde afuera
> 
> **Técnica:**

text

```
┌─────────────────────────────────────────────────────────────┐
│           TÉCNICA DE APLICACIÓN - PRIMERA CAPA              │
│                                                             │
│                  VISTA EN CORTE                             │
│                                                             │
│         EXTERIOR          │         INTERIOR                │
│                           │                                 │
│                           │    ┌─── Llana aplicando         │
│                           │    │    mortero desde adentro   │
│                           │    ▼                            │
│    ┌──── Tabla plana ─────┤░░░░░░░░                        │
│    │     presionando      │░░░░░░░░ ← Mortero              │
│    │     desde afuera     ├────────   penetrando           │
│    │     para que         │▓▓▓▓▓▓▓▓   la malla             │
│    ▼     penetre         │▓▓▓▓▓▓▓▓ ← Malla                 │
│    ═══════════════════════╪════════                         │
│                           │                                 │
│    Mientras una persona   │  Otra persona aplica           │
│    presiona desde afuera  │  mortero desde adentro         │
│                           │                                 │
│    El mortero debe ATRAVESAR la malla y quedar visible     │
│    en ambos lados.                                          │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

> [!tip] **TRABAJO EN EQUIPO**
> 
> La aplicación de la primera capa requiere **2 personas**:
> 
> |Persona 1 (Interior)|Persona 2 (Exterior)|
> |---|---|
> |Aplica mortero con llana|Sostiene tabla plana contra la malla|
> |Presiona para que penetre|Mueve la tabla siguiendo la aplicación|
> |Trabaja en secciones de 30×30 cm|Verifica que el mortero atraviese|
> 
> **Alternar posiciones** cada 30 minutos (el trabajo interior es más incómodo).

### Paso 2.4 - Capas Sucesivas

> [!info] **CAPA 2: SEGUNDA INTERIOR**
> 
> **Objetivo:** Completar cobertura interior, alisar superficie.
> 
> **Cuándo aplicar:** 24 horas después de capa 1 (firme pero no seca)
> 
> **Técnica:**
> 
> - Humedecer capa anterior (rociar agua)
> - Aplicar mortero fresco (5-8 mm)
> - Trabajar con llana para alisar
> - No necesita presión desde afuera
> 
> **Verificar:**
> 
> - Superficie interior lisa (el grano la tocará)
> - Sin huecos ni burbujas
> - Malla completamente cubierta

> [!info] **CAPA 3: EXTERIOR**
> 
> **Objetivo:** Protección final, impermeabilización, acabado.
> 
> **Cuándo aplicar:** 24 horas después de capa 2
> 
> **Técnica:**
> 
> - Remover el molde interior (si lo hay)
> - Humedecer superficie
> - Aplicar mortero generosamente (10-12 mm)
> - Trabajar de abajo hacia arriba
> - Alisar con llana metálica húmeda
> - Textura final: lisa (facilita limpieza, repele agua)

### Paso 2.5 - Espesores Finales

> [!danger] **ESPESORES MÍNIMOS OBLIGATORIOS**
> 
> |Zona|Espesor Mínimo|Espesor Recomendado|
> |---|---|---|
> |Muro general|20 mm|25 mm|
> |Base (primeros 30 cm)|25 mm|30-35 mm|
> |Alrededor de aberturas|25 mm|30 mm|
> |Borde superior|25 mm|30 mm (con anillo)|
> 
> **Verificar con clavo:** Clavar un clavo y medir cuánto penetra antes de tocar malla. Debe ser >10 mm en exterior, >8 mm en interior.

---

## Fase 3: Curado y Acabado

### Paso 3.1 - El Curado es Obligatorio

> [!danger] **SIN CURADO ADECUADO = ESTRUCTURA DÉBIL**
> 
> El cemento necesita agua para completar su reacción química.
> 
> |Día|% Resistencia|Acción de Curado|
> |---|---|---|
> |1|15%|Cubrir con plástico, no tocar|
> |3|35%|Mojar 3-4 veces al día|
> |7|65%|Mojar 2-3 veces al día|
> |14|85%|Mojar 1-2 veces al día|
> |21|95%|Mojar 1 vez al día|
> |28|100%|Curado completo|
> 
> **⚠️ Si deja de mojar antes del día 7, pierde hasta 40% de resistencia final.**

### Paso 3.2 - Métodos de Curado

> [!example]- **MÉTODOS DE CURADO** _(Click para expandir)_
> 
> #### Método 1: Rociado frecuente
> 
> - Rociar agua con manguera o balde
> - 3-4 veces al día los primeros 7 días
> - 2 veces al día del día 8 al 14
> - 1 vez al día del día 15 al 28
> - **Ventaja:** Simple
> - **Desventaja:** Requiere constancia
> 
> #### Método 2: Costales húmedos
> 
> - Cubrir toda la superficie con costales de yute
> - Mantener los costales mojados permanentemente
> - Remojar 2-3 veces al día
> - **Ventaja:** Retiene humedad más tiempo
> - **Desventaja:** Requiere costales
> 
> #### Método 3: Cubierta plástica
> 
> - Cubrir con plástico transparente o negro
> - El plástico atrapa la humedad
> - Solo rociar una vez al día bajo el plástico
> - **Ventaja:** Menos trabajo diario
> - **Desventaja:** Riesgo de sobrecalentamiento con sol fuerte
> 
> #### Método 4: Inundación (silos pequeños)
> 
> - Si el silo es hermético, llenarlo con agua
> - Mantener lleno por 7-14 días
> - Vaciar y dejar secar
> - **Ventaja:** Curado perfecto
> - **Desventaja:** Requiere silo ya terminado y hermético

### Paso 3.3 - Acabado Impermeabilizante

> [!tip] **CAPA FINAL IMPERMEABILIZANTE**
> 
> Después del curado, aplicar una de estas opciones:
> 
> |Opción|Preparación|Aplicación|Efectividad|
> |---|---|---|---|
> |**Lechada de cemento**|Cemento + agua (como pintura)|2 capas con brocha|⭐⭐⭐|
> |**Sellador acrílico**|Listo de fábrica|Según instrucciones|⭐⭐⭐⭐⭐|
> |**Cal + jabón**|Cal apagada + jabón de coco rallado|2 capas con brocha|⭐⭐⭐|
> |**Aceite de linaza**|Diluir con trementina 1:1|1-2 capas con trapo|⭐⭐ (interior)|

---

## 🚪 Sistemas de Acceso

> [!warning] **TODO SILO NECESITA DOS ABERTURAS**
> 
> |Abertura|Ubicación|Tamaño Mínimo|Función|
> |---|---|---|---|
> |**Superior**|Parte alta del muro o techo|40×40 cm|Llenado del grano|
> |**Inferior**|Base del muro (10-20 cm del piso)|25×25 cm|Vaciado del grano|

### Diseño de Puerta Inferior (Vaciado)

text

```
┌─────────────────────────────────────────────────────────────┐
│           PUERTA INFERIOR - SISTEMA DE VACIADO              │
│                                                             │
│              VISTA FRONTAL            VISTA LATERAL         │
│                                                             │
│         ┌───────────────┐                 │                 │
│         │               │                 │                 │
│         │    MURO       │                 │                 │
│         │               │                 │                 │
│    ─────┤               ├─────       ─────┼─────            │
│         │░░░░░░░░░░░░░░░│                 │                 │
│         │░ ┌─────────┐ ░│            │    │    │            │
│         │░ │  TAPA   │ ░│            │ ───┼─── │            │
│    25cm │░ │ MADERA  │ ░│ 25cm       │    │    │            │
│         │░ │  +SELLO │ ░│            │    │////│ ← Tapa     │
│         │░ └─────────┘ ░│            │    │    │            │
│         │░░░ MARCO ░░░░░│                 │                 │
│    ═════╧═══════════════╧═════       ════════════           │
│         │   10-15 cm    │            │         │            │
│         │   del piso    │            Base piedra            │
│                                                             │
│    DETALLES:                                                │
│    - Marco: Varilla 8mm embebida en mortero (ferrocemento)  │
│            o madera tratada empotrada (adobe)               │
│    - Tapa: Madera + empaque de goma/cuero                   │
│    - Inclinación: Leve hacia afuera (facilita salida grano) │
│    - Cierre: Pasador + candado (seguridad)                  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Diseño de Abertura Superior (Llenado)

text

```
┌─────────────────────────────────────────────────────────────┐
│           ABERTURA SUPERIOR - SISTEMA DE LLENADO            │
│                                                             │
│              OPCIÓN A: EN EL MURO        OPCIÓN B: EN TECHO │
│                                                             │
│                    ╱╲                         ╱╲            │
│                   ╱  ╲                       ╱  ╲           │
│                  ╱    ╲                     ╱ ┌┐ ╲ ← Tapa   │
│                 ╱      ╲                   ╱  └┘  ╲  remov. │
│                ╱        ╲                 ╱        ╲         │
│     ─────────╱──────────╲───────     ───╱──────────╲───     │
│             │░░░░░░░░░░░░│                                  │
│             │░ ┌──────┐ ░│             │            │       │
│             │░ │ TAPA │ ░│             │   Acceso   │       │
│             │░ │      │ ░│             │   desde    │       │
│             │░ └──────┘ ░│             │   arriba   │       │
│             │            │             │            │       │
│             │   MURO     │             │   MURO     │       │
│             │            │             │            │       │
│                                                             │
│    Opción A: Abertura en muro alto (40×40 cm)               │
│    - Más fácil de construir                                 │
│    - Requiere escalera para llenar                          │
│                                                             │
│    Opción B: Abertura en techo                              │
│    - Mejor acceso con escalera fija                         │
│    - Más complejo de impermeabilizar                        │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Construcción de Tapas Herméticas

> [!example] **TAPA HERMÉTICA PARA ABERTURAS**
> 
> **Materiales:**
> 
> - Tabla de madera dura (2-3 cm espesor)
> - Caucho/cuero/empaque de goma
> - Bisagras (opcional) o simplemente removible
> - Pasadores o cerrojos
> 
> **Construcción:**
> 
> |Capa|Material|Función|
> |---|---|---|
> |Base|Madera cortada 2 cm más grande que abertura|Estructura|
> |Sello|Tira de caucho/cuero clavada al borde|Hermeticidad|
> |Protección|Lámina de zinc (opcional)|Impermeabilidad|
> 
> **Instalación:**
> 
> - El marco de la abertura debe tener un reborde interno de 2-3 cm
> - La tapa se asienta sobre este reborde
> - El sello de caucho comprime contra el reborde
> - Pasadores o peso mantienen la tapa cerrada

> [!tip] **SELLO DE ARENA (Tradicional)**
> 
> Alternativa sin materiales especiales:
> 
> 1. Marco de la abertura con canal de 3-4 cm de ancho × 3 cm profundo
> 2. Tapa con borde que entra en el canal
> 3. Llenar el canal con arena seca
> 4. La arena sella cualquier hueco
> 
> **Ventaja:** Sin materiales industriales  
> **Desventaja:** Hay que renovar la arena si se moja

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Armado de Malla** _(Click para expandir)_
> 
> **Escena:** Dos trabajadores armando la estructura de malla para un silo de ferrocemento. Se ve el molde interior de madera ya instalado, y los trabajadores están envolviendo la malla de gallinero alrededor. Uno sostiene el rollo de malla mientras el otro amarra con alambre. Las varillas verticales de refuerzo son visibles. Herramientas en el suelo: alicates, rollo de alambre, tenazas.
> 
> **Estilo:** Ilustración técnica educativa, colores realistas, enfoque en el proceso
> 
> **Elementos clave:**
> 
> - Molde interior cilíndrico de madera visible
> - Malla de gallinero hexagonal siendo envuelta
> - Varillas verticales espaciadas regularmente
> - Anillos horizontales de alambre grueso
> - Trabajador amarrando con alambre y tenazas
> - Segundo trabajador sosteniendo rollo de malla
> - Base de piedra visible debajo
> - Herramientas ordenadas en el suelo
> 
> **Texto en imagen:**
> 
> - "Varillas cada 20 cm"
> - "Malla en diagonal 45°"
> - "Traslape 5 cm"
> - "Amarres cada 10-15 cm"
> 
> **Proporción:** 16:9

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Aplicación de Mortero** _(Click para expandir)_
> 
> **Escena:** Trabajo en equipo aplicando mortero a la estructura de malla. Vista en corte mostrando: una persona dentro del cilindro (molde removido) aplicando mortero con llana hacia la malla, mientras otra persona afuera sostiene una tabla plana contra la malla para que el mortero penetre. Se ve mortero fresco atravesando la malla. Baldes con mezcla, herramientas.
> 
> **Estilo:** Ilustración técnica tipo diagrama con elementos realistas
> 
> **Elementos clave:**
> 
> - Corte transversal mostrando interior y exterior
> - Persona interior con llana aplicando mortero
> - Persona exterior con tabla presionando
> - Malla visible siendo cubierta por mortero
> - Mortero atravesando los huecos de la malla
> - Guantes de goma visibles
> - Balde con mortero fresco
> - Capas ya aplicadas visibles en otra sección
> 
> **Texto en imagen:**
> 
> - "Mortero penetra la malla"
> - "Presión desde exterior"
> - "Capa interior 5-8mm"
> - "Trabajar en equipo"
> 
> **Proporción:** 16:9

---
## 🌡️ Control de Ambiente Interno

> _"El grano es como nosotros: si hace mucho calor, suda; si hay mucha humedad, se enferma. Un silo sin ventilación es una olla de presión para hongos."_  
> — **Don Aurelio Chuquimarca**, agricultor de Chimborazo

### El Problema: Microclima del Silo


```mermaid
flowchart TD
    subgraph PROBLEMA["⚠️ SIN CONTROL DE AMBIENTE"]
        P1[Grano almacenado<br>respira y genera calor]
        P2[Humedad ambiental<br>entra y se condensa]
        P3[Diferencia de temperatura<br>entre día y noche]
    end
    
    P1 --> R1[Acumulación de CO₂<br>y calor]
    P2 --> R2[Puntos de<br>condensación]
    P3 --> R3[Sudoración en<br>paredes internas]
    
    R1 --> X[❌ Hongos, insectos,<br>germinación, pérdida]
    R2 --> X
    R3 --> X
    
    subgraph SOLUCIÓN["✅ CON CONTROL DE AMBIENTE"]
        S1[Ventilación<br>controlada]
        S2[Aislamiento<br>térmico]
        S3[Barreras de<br>humedad]
    end
    
    S1 --> OK[✅ Grano seco,<br>fresco, protegido]
    S2 --> OK
    S3 --> OK
    
    style PROBLEMA fill:#ffcccc
    style SOLUCIÓN fill:#ccffcc
    style X fill:#DC143C,color:#fff
    style OK fill:#228B22,color:#fff
```

### Sistema de Ventilación Pasiva

> [!info] **PRINCIPIO DE VENTILACIÓN**
> 
> El aire caliente sube, el aire frío baja. Aprovechamos esto para crear circulación natural:
> 
> |Elemento|Ubicación|Función|
> |---|---|---|
> |**Entrada de aire**|Parte baja (10-20 cm del piso)|Ingreso de aire fresco|
> |**Salida de aire**|Parte alta (techo o muro superior)|Salida de aire caliente|
> |**Protección**|Malla fina en ambas|Impedir entrada de plagas|

text

```
┌─────────────────────────────────────────────────────────────┐
│           SISTEMA DE VENTILACIÓN PASIVA                     │
│                                                             │
│                         ╱╲                                  │
│                        ╱  ╲                                 │
│                       ╱ ○○ ╲ ← Salida de aire caliente      │
│                      ╱  ↑↑  ╲   (respiradero en techo)      │
│                     ╱   ↑↑   ╲  con malla mosquitero        │
│                    ╱    ↑↑    ╲ y sombrerete                │
│               ────╱─────↑↑─────╲────                        │
│                  │      ↑↑      │                           │
│                  │   ┌──↑↑──┐   │                           │
│                  │   │ AIRE │   │ ← Aire caliente           │
│                  │   │CALIEN│   │   asciende por            │
│                  │   │  TE  │   │   convección natural      │
│                  │   │  ↑   │   │                           │
│                  │   │  ↑   │   │                           │
│                  │   │GRANO │   │                           │
│                  │   │  ↑   │   │                           │
│                  │   └──↑───┘   │                           │
│              ════╪══════↑═══════╪════                       │
│          ──→ ░░░░│      ↑       │░░░░ ←── Entrada aire      │
│          ──→ ░░░░│  ────↑────   │░░░░ ←── fresco (2-4       │
│              ════╧══════════════╧════     tubos de 5cm Ø    │
│                  │              │         con malla)        │
│                  └──────────────┘                           │
│                                                             │
│    FLUJO: Aire fresco entra por abajo → calienta →          │
│           sube → sale por arriba → entra más aire fresco    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Construcción de Respiraderos

> [!example] **RESPIRADERO INFERIOR (Entrada)**
> 
> **Materiales:**
> 
> - Tubo PVC o bambú: 5-7 cm diámetro
> - Malla mosquitero metálica
> - Alambre para fijar malla
> 
> **Instalación:**
> 
> |Paso|Acción|Detalle|
> |---|---|---|
> |1|Ubicar|10-15 cm sobre nivel del piso interior|
> |2|Perforar|Atravesar muro completo|
> |3|Insertar tubo|Debe sobresalir 5 cm hacia afuera|
> |4|Sellar bordes|Con mortero (ferrocemento) o barro (adobe)|
> |5|Colocar malla|En extremo exterior, fijar con alambre|
> |6|Orientar|Hacia sotavento (opuesto a vientos de lluvia)|
> 
> **Cantidad:** 2-4 respiraderos distribuidos uniformemente

> [!example] **RESPIRADERO SUPERIOR (Salida)**
> 
> **Opción A: En el techo**

text

```
┌─────────────────────────────────────────────────────────────┐
│           SOMBRERETE PARA RESPIRADERO DE TECHO              │
│                                                             │
│                    ┌─────────┐                              │
│                    │ SOMBRERO│ ← Protección contra lluvia   │
│                    │   ╱─╲   │   (lata, teja, madera)       │
│                    └──╱───╲──┘                              │
│                      ╱ ○○○ ╲  ← Aberturas laterales         │
│                     ╱  ○○○  ╲   (permiten salida de aire,   │
│                    │   ○○○   │   impiden entrada de lluvia) │
│                    │  ═════  │ ← Malla mosquitero           │
│                    │    │    │                              │
│                    │    │    │ ← Tubo de 10-15 cm Ø         │
│               ─────┴────┴────┴─────                         │
│               ╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱ ← Techo del silo        │
│                                                             │
│    Altura del tubo sobre techo: 15-20 cm                    │
│    Sombrero sobresale 5-10 cm más que el tubo              │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

> [!warning] **CONTROL DE VENTILACIÓN**
> 
> La ventilación debe poder **cerrarse** cuando:
> 
> - Hay tormentas fuertes con lluvia horizontal
> - Humedad ambiente supera 80%
> - Vientos muy fuertes que pueden introducir polvo
> 
> **Solución:** Tapones removibles de madera o corcho para los respiraderos.

### Aislamiento Térmico

> [!info] **POR QUÉ IMPORTA LA TEMPERATURA**
> 
> |Problema|Causa|Consecuencia|
> |---|---|---|
> |Calentamiento diurno|Sol directo en muros|Insectos se reproducen más rápido|
> |Enfriamiento nocturno|Radiación al cielo|Condensación en paredes internas|
> |Cambio brusco|Diferencia día/noche >15°C|Sudoración del grano|

**El adobe tiene excelente aislamiento natural.** El ferrocemento no.

> [!tip] **MEJORAR AISLAMIENTO EN FERROCEMENTO**
> 
> |Método|Materiales|Efectividad|Costo|
> |---|---|---|---|
> |**Encalado exterior**|Cal viva + agua|⭐⭐|Bajo|
> |**Pintura blanca**|Pintura látex blanca|⭐⭐⭐|Medio|
> |**Capa de barro**|Barro + paja (5-8 cm)|⭐⭐⭐⭐|Bajo|
> |**Techo de paja**|Paja sobre estructura|⭐⭐⭐⭐⭐|Bajo|
> |**Doble techo**|Techo con cámara de aire|⭐⭐⭐⭐⭐|Medio|

text

```
┌─────────────────────────────────────────────────────────────┐
│           SISTEMA DE DOBLE TECHO (Aislamiento)              │
│                                                             │
│                         ╱╲                                  │
│                        ╱  ╲ ← Techo exterior (zinc, teja)   │
│                       ╱    ╲                                │
│                      ╱ ════ ╲ ← Cámara de aire (10-15 cm)   │
│                     ╱   ╱╲   ╲   actúa como aislante        │
│                    ╱   ╱  ╲   ╲                             │
│                   ╱   ╱    ╲   ╲ ← Techo interior           │
│              ────╱───╱──────╲───╲────  (paja, estera)       │
│                 │                 │                         │
│                 │     SILO        │                         │
│                 │                 │                         │
│                                                             │
│    El aire entre ambos techos:                              │
│    - Aísla del calor solar                                  │
│    - Ventila por convección                                 │
│    - Reduce condensación                                    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 🐀 Protección Contra Plagas

> [!danger] **LAS TRES AMENAZAS PRINCIPALES**
> 
> |Plaga|Daño que Causa|Señales de Presencia|
> |---|---|---|
> |**Roedores**|Comen grano, contaminan con heces/orina, hacen nidos|Excrementos, marcas de roído, olor a orina|
> |**Insectos**|Comen interior del grano, reproducción explosiva|Polvo fino, granos perforados, larvas|
> |**Aves**|Comen grano expuesto, contaminan|Plumas, excrementos blancos|

### Protección Anti-Roedores


```mermaid
flowchart TD
    A[🐀 Protección<br>contra roedores] --> B{Nivel de<br>defensa}
    
    B --> C[NIVEL 1<br>Barreras físicas]
    B --> D[NIVEL 2<br>Disuasión]
    B --> E[NIVEL 3<br>Control activo]
    
    C --> C1[Base elevada 30+ cm]
    C --> C2[Sin grietas >6mm]
    C --> C3[Malla en aberturas]
    C --> C4[Tapa hermética]
    
    D --> D1[Plantas repelentes]
    D --> D2[Área despejada 1m]
    D --> D3[Sin alimento cerca]
    
    E --> E1[Trampas mecánicas]
    E --> E2[Gatos]
    E --> E3[Cebos tóxicos*]
    
    C1 --> OK[✅ Protección<br>efectiva]
    C2 --> OK
    C3 --> OK
    C4 --> OK
    D1 --> OK
    D2 --> OK
    D3 --> OK
    
    style OK fill:#228B22,color:#fff
```

> [!warning] **DIMENSIONES CRÍTICAS**
> 
> Un ratón adulto puede pasar por un agujero de **6 mm** (diámetro de un lápiz).  
> Una rata joven puede pasar por un agujero de **12 mm**.
> 
> **Toda abertura mayor a 6 mm debe cubrirse con malla metálica.**

#### Diseño Anti-Roedor de la Base

text

```
┌─────────────────────────────────────────────────────────────┐
│           BASE ANTI-ROEDOR - DISEÑO DETALLADO               │
│                                                             │
│                    │░░░░░░░░░░░░░░░│                        │
│                    │░░░ MURO ░░░░░░│                        │
│                    │░░░░░░░░░░░░░░░│                        │
│               ═════╧═══════════════╧═════                   │
│               │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│ ← Reborde hacia     │
│               │▓ PLATAFORMA CON LABIO ▓│   afuera (10 cm)   │
│    ══════════╧▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓╧══════════           │
│    │░░░░░░░░░░░░░░░░░░░│                                    │
│    │░░░░░ BASE ░░░░░░░░│ ← 30-40 cm                         │
│    │░░░ PIEDRA ░░░░░░░░│   sobre el suelo                   │
│    │░░░░░░░░░░░░░░░░░░░│                                    │
│    └───────────────────┘                                    │
│    ═══════════════════════════════════ ← Nivel del suelo    │
│                                                             │
│    CARACTERÍSTICAS:                                          │
│    1. Base lisa (roedor no puede trepar)                    │
│    2. Labio hacia afuera (impide subir desde abajo)         │
│    3. Sin grietas ni huecos                                 │
│    4. Piedras bien mortereadas                              │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

> [!tip] **LÁMINA ANTI-TREPADO**
> 
> Para máxima protección, colocar banda de lata lisa alrededor de la base:
> 
> |Material|Ancho|Instalación|
> |---|---|---|
> |Lámina de zinc lisa|30-40 cm|Clavar/empotrar a 20 cm del suelo|
> |Lata de aceite aplanada|Variable|Traslapar piezas, sin huecos|
> |Plástico liso grueso|40 cm|Temporal, menos efectivo|
> 
> Los roedores no pueden trepar superficies lisas verticales de más de 25 cm.

### Protección Anti-Insectos

> [!info] **INSECTOS COMUNES EN GRANOS ALMACENADOS**
> 
> |Insecto|Apariencia|Ciclo de Vida|Daño|
> |---|---|---|---|
> |**Gorgojo del maíz**|Negro, 3-4 mm, pico largo|30-40 días|Perfora y vacía granos|
> |**Gorgojo del trigo**|Marrón rojizo, 3 mm|30-35 días|Perfora granos|
> |**Polilla de granos**|Mariposa gris 12 mm|40-50 días|Larva come germen|
> |**Carcoma dentada**|Marrón, 3 mm, antenas largas|25-30 días|Grano partido, harinas|


```mermaid
flowchart TD
    A[🐛 Control de<br>insectos] --> B{Estrategia}
    
    B --> C[PREVENCIÓN<br>Impedir entrada]
    B --> D[CONTROL<br>Eliminar presentes]
    
    C --> C1[Grano SECO <12%<br>humedad]
    C --> C2[Mallas finas en<br>todas aberturas]
    C --> C3[Limpieza previa<br>del silo]
    C --> C4[Grano limpio<br>sin polvo ni basura]
    
    D --> D1[Tierra de<br>diatomeas]
    D --> D2[Cal en polvo<br>mezclada]
    D --> D3[Ceniza de<br>madera]
    D --> D4[Plantas<br>repelentes]
    
    C1 --> OK[✅ Grano protegido<br>1-3 años]
    C2 --> OK
    C3 --> OK
    C4 --> OK
    D1 --> OK
    D2 --> OK
    
    style OK fill:#228B22,color:#fff
```

#### Tratamientos Naturales Anti-Insectos

> [!example]- **TRATAMIENTOS NATURALES** _(Click para expandir)_
> 
> #### 1. Tierra de Diatomeas (Muy Efectivo)
> 
> **Qué es:** Polvo de algas fosilizadas microscópicas  
> **Cómo funciona:** Daña la capa cerosa del insecto, lo deshidrata  
> **Dosis:** 1-2 kg por tonelada de grano  
> **Aplicación:** Mezclar uniformemente al almacenar  
> **Seguridad:** No tóxica para humanos, usar mascarilla al aplicar
> 
> #### 2. Ceniza de Madera
> 
> **Qué es:** Ceniza fina de fogón (madera, no plástico)  
> **Cómo funciona:** Absorbe humedad de insectos, repele  
> **Dosis:** 2-3 kg por quintal de grano  
> **Aplicación:** Capas alternadas (grano-ceniza-grano)  
> **Seguridad:** Completamente segura, lavar grano antes de consumir
> 
> #### 3. Cal Apagada
> 
> **Qué es:** Hidróxido de calcio (cal viva + agua)  
> **Cómo funciona:** Deshidrata insectos, repele  
> **Dosis:** 0.5-1 kg por quintal  
> **Aplicación:** Mezclar o en capas  
> **Seguridad:** Irritante, lavar bien el grano
> 
> #### 4. Plantas Repelentes
> 
> |Planta|Parte a Usar|Modo de Uso|
> |---|---|---|
> |Eucalipto|Hojas secas|Capas entre el grano|
> |Menta/hierba buena|Hojas secas|Bolsitas en el silo|
> |Ají/chile seco|Frutos molidos|Mezclado en pequeña cantidad|
> |Ruda|Hojas secas|Bolsitas colgadas|
> |Marco/altamisa|Hojas secas|Capas o bolsitas|
> 
> #### 5. Método del Sello Hermético
> 
> **Principio:** Sin oxígeno, los insectos mueren  
> **Requisito:** Silo perfectamente hermético  
> **Tiempo:** Cerrar 2-3 semanas, sin abrir  
> **Ventaja:** Mata insectos sin químicos  
> **Desventaja:** Requiere excelente hermeticidad

### Tabla de Aplicación de Tratamientos

> [!info] **CUÁNDO USAR CADA TRATAMIENTO**
> 
> |Situación|Tratamiento Recomendado|Cantidad|
> |---|---|---|
> |**Almacenamiento preventivo**|Ceniza + plantas repelentes|Ligera|
> |**Grano de zona con gorgojos**|Tierra de diatomeas|Dosis completa|
> |**Silo nuevo**|Limpieza + ceniza en paredes|Antes de llenar|
> |**Reinfestación detectada**|Vaciar, tratar, sellar hermético|Intensivo|
> |**Clima muy húmedo**|Cal + buena ventilación|Media|

---

## 🛡️ Sistemas Adicionales de Protección

### Trampa de Humedad (Para Zonas Húmedas)

> [!tip] **ABSORBENTES DE HUMEDAD**
> 
> Para zonas con humedad >70%, colocar absorbentes dentro del silo:
> 
> |Material|Preparación|Cambio|Efectividad|
> |---|---|---|---|
> |**Cal viva** (sin apagar)|En recipiente abierto|Cuando se "hinche"|⭐⭐⭐⭐⭐|
> |**Carbón vegetal**|En costal abierto|Cada 2-3 meses|⭐⭐⭐|
> |**Sal gruesa**|En recipiente abierto|Cuando se disuelva|⭐⭐⭐|
> |**Arroz crudo**|En bolsa de tela|Cada 1-2 meses|⭐⭐|

text

```
┌─────────────────────────────────────────────────────────────┐
│           UBICACIÓN DE ABSORBENTES DE HUMEDAD               │
│                                                             │
│                    ┌─────────────────┐                     │
│                    │                 │                     │
│                    │                 │                     │
│                    │     GRANO       │                     │
│                    │                 │                     │
│                    │  ┌─────────┐    │                     │
│                    │  │ABSORBENT│    │ ← Recipiente con    │
│                    │  │ (Cal o  │    │   absorbente        │
│                    │  │ carbón) │    │   (NO toca el grano)│
│                    │  └─────────┘    │                     │
│                    │        ↑        │                     │
│                    │   Sobre capa    │                     │
│                    │   de paja       │                     │
│                    └─────────────────┘                     │
│                                                             │
│    El absorbente captura humedad del AIRE, no del grano.    │
│    Colocar en la parte superior donde se concentra          │
│    la humedad por evaporación.                              │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Indicador de Humedad Casero

> [!example] **HIGRÓMETRO CASERO**
> 
> **Materiales:**
> 
> - Piña de pino o ciprés (con escamas)
> - Cordel para colgar
> 
> **Funcionamiento:**
> 
> - Humedad ALTA: escamas de la piña se CIERRAN
> - Humedad BAJA: escamas se ABREN
> 
> **Instalación:**
> 
> - Colgar dentro del silo, visible desde la abertura
> - Revisar semanalmente
> 
> **Interpretación:**
> 
> |Estado de la Piña|Humedad Aproximada|Acción|
> |---|---|---|
> |Muy abierta|<50%|✅ Óptimo|
> |Medio abierta|50-70%|✅ Aceptable|
> |Casi cerrada|70-80%|⚠️ Ventilar más|
> |Completamente cerrada|>80%|🚨 Abrir y secar|

### Registro de Monitoreo

> [!abstract] **HOJA DE CONTROL DEL SILO**
> 
> Mantener registro escrito (en cuaderno pegado al silo):
> 
> |Fecha|Nivel Grano|Estado Piña|Olor|Plagas Vistas|Acción Tomada|
> |---|---|---|---|---|---|
> |01/03|Lleno|Abierta|Normal|Ninguna|Ninguna|
> |15/03|90%|Media|Normal|Ninguna|Ninguna|
> |01/04|85%|Media|Normal|1 polilla|Revisar malla|
> |15/04|80%|Cerrada|Mohoso|Ninguna|Ventilar, vaciar parcialmente|
> 
> **Revisar:** Cada 15 días mínimo, cada semana en época húmeda.

---

## 📋 Checklist de Protección Completa

> [!success] **VERIFICACIÓN DE SISTEMAS DE PROTECCIÓN**
> 
> ### Anti-Roedores
> 
> - [ ]  Base elevada mínimo 30 cm
> - [ ]  Superficie lisa sin grietas >6 mm
> - [ ]  Labio/reborde hacia afuera en plataforma
> - [ ]  Área despejada 1 m alrededor del silo
> - [ ]  Malla metálica en todas las aberturas
> - [ ]  Tapas bien ajustadas
> 
> ### Anti-Insectos
> 
> - [ ]  Grano almacenado con <13% humedad
> - [ ]  Silo limpio antes de llenar
> - [ ]  Tratamiento preventivo aplicado (ceniza/diatomeas)
> - [ ]  Malla mosquitero en respiraderos
> - [ ]  Plantas repelentes colocadas
> 
> ### Control de Ambiente
> 
> - [ ]  Respiraderos instalados (inferior y superior)
> - [ ]  Mallas protectoras en respiraderos
> - [ ]  Tapones disponibles para cerrar en tormentas
> - [ ]  Aislamiento térmico (si ferrocemento)
> - [ ]  Absorbente de humedad (si zona húmeda)
> 
> ### Monitoreo
> 
> - [ ]  Indicador de humedad instalado
> - [ ]  Hoja de registro iniciada
> - [ ]  Calendario de revisión establecido

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Sistema de Ventilación** _(Click para expandir)_
> 
> **Escena:** Corte transversal de un silo mostrando el sistema de ventilación pasiva. Se ve el silo lleno de grano hasta 3/4 de su capacidad. Flechas azules muestran el flujo de aire: entrando por respiraderos bajos, subiendo a través del espacio sobre el grano, y saliendo por el respiradero del techo con sombrerete. El sombrerete tiene diseño detallado mostrando cómo protege de la lluvia.
> 
> **Estilo:** Diagrama técnico educativo con colores claros y flechas de flujo
> 
> **Elementos clave:**
> 
> - Corte lateral del silo completo
> - Grano visible llenando 3/4 del volumen
> - 2 respiraderos inferiores con malla (tubos de 5-7 cm)
> - 1 respiradero superior en techo con sombrerete
> - Flechas azules mostrando flujo de aire
> - Malla mosquitero visible en los respiraderos
> - Espacio de aire sobre el grano
> 
> **Texto en imagen:**
> 
> - "Entrada aire fresco (abajo)"
> - "Salida aire caliente (arriba)"
> - "Malla anti-insectos"
> - "Sombrerete anti-lluvia"
> - Flechas etiquetadas con dirección del flujo
> 
> **Proporción:** 4:3 (vertical)

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Base Anti-Roedor** _(Click para expandir)_
> 
> **Escena:** Detalle de la base de un silo mostrando las características anti-roedor. Vista en ángulo bajo mostrando: la base de piedra elevada 40 cm, la plataforma con labio sobresaliente, una banda de lata lisa alrededor de la base. Un ratón está en el suelo, incapaz de subir la superficie lisa. Contexto: patio rural, suelo de tierra, silo de adobe o ferrocemento parcialmente visible.
> 
> **Estilo:** Ilustración técnica semi-realista, enfoque en los detalles de protección
> 
> **Elementos clave:**
> 
> - Base de piedra ciclópea elevada 30-40 cm
> - Plataforma con labio hacia afuera (10 cm)
> - Banda de lata/zinc lisa (30 cm de alto)
> - Superficie sin grietas visibles
> - Ratón en el suelo (para escala y contexto)
> - Líneas de medición indicando alturas
> - Área despejada alrededor del silo
> 
> **Texto en imagen:**
> 
> - "30-40 cm elevación"
> - "Labio anti-trepado"
> - "Banda lisa (lata/zinc)"
> - "Sin huecos >6mm"
> 
> **Proporción:** 16:9

---
## 🔧 Problemas y Soluciones

> _"Un silo te habla si sabes escuchar. Las grietas, los olores, los sonidos... todo te dice algo. El problema no es que aparezcan problemas — es no verlos a tiempo."_  
> — **Maestro Segundo Morocho**

### Diagnóstico Rápido de Problemas


```mermaid
flowchart TD
    A[🔍 Detecté un<br>problema en mi silo] --> B{¿Qué observo?}
    
    B --> C[Grietas en muros]
    B --> D[Humedad/manchas]
    B --> E[Olor extraño]
    B --> F[Plagas visibles]
    B --> G[Grano dañado]
    
    C --> C1{¿Tipo de grieta?}
    C1 --> C2[Finas <3mm<br>→ Monitorear]
    C1 --> C3[Medianas 3-10mm<br>→ Reparar pronto]
    C1 --> C4[Grandes >10mm<br>→ Reparar urgente]
    
    D --> D1{¿Ubicación?}
    D1 --> D2[Base<br>→ Problema cimientos]
    D1 --> D3[Muros<br>→ Problema techo/lluvia]
    D1 --> D4[Interior<br>→ Condensación]
    
    E --> E1{¿Tipo de olor?}
    E1 --> E2[Mohoso<br>→ Hongos, humedad]
    E1 --> E3[Avinagrado<br>→ Fermentación]
    E1 --> E4[Amoniaco<br>→ Roedores]
    
    F --> F1[Ver sección<br>Anti-plagas]
    
    G --> G1{¿Tipo de daño?}
    G1 --> G2[Perforado<br>→ Gorgojos]
    G1 --> G3[Mohoso<br>→ Humedad]
    G1 --> G4[Roído<br>→ Roedores]
    
    style C4 fill:#DC143C,color:#fff
    style E2 fill:#FF8C00,color:#fff
    style E3 fill:#DC143C,color:#fff
```

---

### Problema 1: Grietas en Muros

> [!danger] **CLASIFICACIÓN DE GRIETAS**
> 
> |Tipo|Ancho|Gravedad|Acción|
> |---|---|---|---|
> |**Fisura**|<1 mm|Baja|Observar, no requiere acción inmediata|
> |**Grieta menor**|1-3 mm|Media|Reparar en próximo mantenimiento|
> |**Grieta media**|3-10 mm|Alta|Reparar en 1-2 semanas|
> |**Grieta severa**|>10 mm|Crítica|Vaciar silo, reparar inmediatamente|
> |**Grieta estructural**|Atraviesa muro|Emergencia|Vaciar, evaluar demolición parcial|

#### Patrones de Grietas y Sus Causas

text

```
┌─────────────────────────────────────────────────────────────┐
│           PATRONES DE GRIETAS Y SUS CAUSAS                  │
│                                                             │
│   PATRÓN A              PATRÓN B              PATRÓN C      │
│   Verticales            Horizontales          Diagonales    │
│                                                             │
│   ┌─────────┐           ┌─────────┐           ┌─────────┐   │
│   │    │    │           │─────────│           │    ╱    │   │
│   │    │    │           │         │           │   ╱     │   │
│   │    │    │           │─────────│           │  ╱      │   │
│   │    │    │           │         │           │ ╱       │   │
│   │    │    │           │─────────│           │╱        │   │
│   └─────────┘           └─────────┘           └─────────┘   │
│                                                             │
│   CAUSA:                CAUSA:                CAUSA:        │
│   - Asentamiento        - Presión del         - Asentamiento│
│     diferencial           grano excesiva        de un lado  │
│   - Contracción         - Muro muy delgado    - Cimiento    │
│     por secado          - Hiladas débiles       dañado      │
│   - Cimientos malos                           - Sismo       │
│                                                             │
│   GRAVEDAD: ⚠️ Media    GRAVEDAD: 🚨 Alta     GRAVEDAD: 🚨 Alta│
│                                                             │
│                                                             │
│   PATRÓN D              PATRÓN E              PATRÓN F      │
│   En esquinas           Estrella/radial       Mapa/craquelado│
│                                                             │
│   ┌─────────┐           ┌─────────┐           ┌─────────┐   │
│   │╲       ╱│           │  ╲ │ ╱  │           │▓▓│▓▓│▓▓▓│   │
│   │ ╲     ╱ │           │   ╲│╱   │           │──┼──┼───│   │
│   │  ╲   ╱  │           │────●────│           │▓▓│▓▓│▓▓▓│   │
│   │   ╲ ╱   │           │   ╱│╲   │           │──┼──┼───│   │
│   │    ╳    │           │  ╱ │ ╲  │           │▓▓│▓▓│▓▓▓│   │
│   └─────────┘           └─────────┘           └─────────┘   │
│                                                             │
│   CAUSA:                CAUSA:                CAUSA:        │
│   - Concentración       - Impacto puntual     - Secado muy  │
│     de esfuerzos        - Golpe fuerte          rápido      │
│   - Marco de puerta     - Explosión interna   - Mucha arcilla│
│     mal instalado         (raro)              - Solo estético│
│                                                             │
│   GRAVEDAD: ⚠️ Media    GRAVEDAD: 🚨 Alta     GRAVEDAD: ✅ Baja│
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

#### Reparación de Grietas en Adobe

> [!example] **PROCEDIMIENTO DE REPARACIÓN - ADOBE**
> 
> **Materiales:**
> 
> - Mortero de barro (igual al de construcción)
> - Agua
> - Espátula o cuchillo
> - Brocha
> 
> **Pasos:**

|Paso|Acción|Detalle|
|---|---|---|
|1|**Limpiar**|Remover material suelto con cuchillo/espátula|
|2|**Abrir**|Si grieta <3mm, ensanchar a 5mm con herramienta|
|3|**Humedecer**|Mojar bien los bordes de la grieta|
|4|**Rellenar**|Presionar mortero de barro en la grieta|
|5|**Compactar**|Golpear suavemente para eliminar aire|
|6|**Alisar**|Emparejar con superficie existente|
|7|**Curar**|Mantener húmedo 3-5 días|
|8|**Enlucir**|Aplicar capa fina de acabado|

> [!tip] **MEJORA DEL MORTERO DE REPARACIÓN**
> 
> Para grietas que reaparecen, agregar al mortero:
> 
> |Aditivo|Cantidad|Beneficio|
> |---|---|---|
> |Baba de nopal/tuna|10% del agua|Mayor adherencia|
> |Fibra de cabuya picada|1-2% del volumen|Refuerzo|
> |Cal apagada|5% del barro|Dureza, resistencia al agua|
> |Estiércol de burro/caballo|5-10% del barro|Fibra + flexibilidad|

#### Reparación de Grietas en Ferrocemento

> [!example] **PROCEDIMIENTO DE REPARACIÓN - FERROCEMENTO**
> 
> **Materiales:**
> 
> - Mortero de cemento (1:2 cemento:arena)
> - Resina epóxica o lechada de cemento (para grietas finas)
> - Malla de fibra de vidrio (para grietas grandes)
> - Cincel pequeño
> - Brocha
> 
> **Para grietas <3mm:**

|Paso|Acción|
|---|---|
|1|Limpiar grieta con cepillo de alambre|
|2|Soplar/aspirar polvo|
|3|Humedecer (sin encharcar)|
|4|Aplicar lechada de cemento muy fluida|
|5|Dejar penetrar, aplicar segunda capa|
|6|Curar húmedo 7 días|

> [!warning] **Para grietas >5mm:**
> 
> |Paso|Acción|Detalle|
> |---|---|---|
> |1|**Abrir en V**|Con cincel, hacer corte en V de 10-15mm de profundidad|
> |2|**Limpiar**|Remover todo material suelto|
> |3|**Verificar malla**|Si malla expuesta/oxidada, tratar con convertidor de óxido|
> |4|**Humedecer**|Saturar sin encharcar|
> |5|**Primera capa**|Mortero cemento-arena 1:2, presionar bien|
> |6|**Malla de refuerzo**|Si grieta >10mm, embeber malla de fibra de vidrio|
> |7|**Segunda capa**|Cubrir malla, alisar|
> |8|**Curar**|Mantener húmedo 14 días|

---

### Problema 2: Humedad y Filtraciones

> [!danger] **UBICACIÓN DE HUMEDAD = DIAGNÓSTICO**
> 
> |Ubicación|Causa Probable|Solución|
> |---|---|---|
> |**Base del muro**|Capilaridad desde suelo|Mejorar barrera de humedad|
> |**Muro bajo ventanas/aberturas**|Filtración por lluvia|Sellar, agregar goterón|
> |**Muro general**|Alero insuficiente|Extender alero|
> |**Interior uniforme**|Condensación|Mejorar ventilación|
> |**Interior en puntos**|Filtración de techo|Reparar cubierta|
> |**Piso interior**|Drenaje deficiente|Mejorar base, drenaje perimetral|

#### Solución: Humedad por Capilaridad

text

```
┌─────────────────────────────────────────────────────────────┐
│           CORTE DE CAPILARIDAD EN MURO EXISTENTE            │
│                                                             │
│   ANTES                           DESPUÉS                   │
│                                                             │
│   │░░░░░░░░│                     │░░░░░░░░│                │
│   │░ MURO ░│ ← Humedad sube      │░ MURO ░│                │
│   │░░░░░░░░│                     │░░░░░░░░│                │
│   │░░░↑░░░░│                     ├════════┤ ← Barrera      │
│   │░░░↑░░░░│                     │▓▓▓▓▓▓▓▓│   inyectada    │
│   │░░░↑░░░░│                     │░░░░░░░░│                │
│   ═══════════                    ═══════════                │
│   │███████│ ← Humedad            │███████│                 │
│   │███████│   del suelo          │███████│                 │
│                                                             │
│   MÉTODO DE INYECCIÓN:                                      │
│   1. Perforar agujeros cada 10-15 cm a 45°                 │
│   2. Inyectar silicato de sodio o aceite quemado           │
│   3. Sellar agujeros con mortero                           │
│   4. Dejar secar 2-4 semanas                               │
│                                                             │
│   ALTERNATIVA (más trabajo):                                │
│   - Excavar alrededor de la base                           │
│   - Aplicar impermeabilizante exterior                     │
│   - Colocar drenaje francés                                │
│   - Rellenar con grava                                     │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

> [!tip] **IMPERMEABILIZANTES CASEROS**
> 
> |Material|Preparación|Aplicación|Efectividad|
> |---|---|---|---|
> |**Aceite quemado de motor**|Usar directamente|Brocha, 2 capas|⭐⭐⭐⭐|
> |**Brea/chapopote**|Calentar hasta fluir|Brocha caliente|⭐⭐⭐⭐⭐|
> |**Cal + jabón**|Cal apagada + jabón rallado|Brocha, 2-3 capas|⭐⭐⭐|
> |**Silicato de sodio**|Diluir 1:5 con agua|Brocha o inyección|⭐⭐⭐⭐|
> |**Parafina/cera**|Derretir al baño maría|Brocha caliente|⭐⭐⭐|

---

### Problema 3: Olor Anormal en el Silo


```mermaid
flowchart TD
    A[👃 Olor extraño<br>en el silo] --> B{¿Qué tipo<br>de olor?}
    
    B --> C[🍄 Mohoso/<br>húmedo]
    B --> D[🍷 Avinagrado/<br>fermentado]
    B --> E[💨 Amoniaco/<br>orina]
    B --> F[🔥 Quemado/<br>caliente]
    
    C --> C1[CAUSA: Hongos<br>por humedad >14%]
    C1 --> C2[ACCIÓN:<br>1. Vaciar inmediatamente<br>2. Secar al sol<br>3. Separar dañado<br>4. Ventilar silo<br>5. Reparar filtración]
    
    D --> D1[CAUSA: Grano húmedo<br>fermentando]
    D1 --> D2[ACCIÓN:<br>1. Vaciar URGENTE<br>2. Grano posiblemente<br>   perdido<br>3. Evaluar para animales<br>4. Limpiar silo con cal]
    
    E --> E1[CAUSA: Roedores<br>orinando dentro]
    E1 --> E2[ACCIÓN:<br>1. Vaciar y revisar<br>2. Descartar contaminado<br>3. Limpiar con cal<br>4. Sellar entradas<br>5. Trampas afuera]
    
    F --> F1[CAUSA: Calentamiento<br>por insectos/hongos]
    F1 --> F2[ACCIÓN:<br>1. ¡URGENTE! Vaciar<br>2. Extender al aire<br>3. Puede haber<br>   autocombustión<br>4. Revisar todo el lote]
    
    style D1 fill:#DC143C,color:#fff
    style F1 fill:#DC143C,color:#fff
```

> [!danger] **OLOR A CALIENTE = EMERGENCIA**
> 
> El grano que "huele caliente" puede alcanzar temperaturas de **autocombustión** (>70°C).
> 
> **Señales de alerta:**
> 
> - Vapor saliendo de aberturas
> - Superficie del grano caliente al tacto
> - Olor a pan tostado o quemado
> - Condensación excesiva en tapa
> 
> **Acción inmediata:**
> 
> 1. NO abrir completamente (oxígeno aviva combustión)
> 2. Vaciar por abertura inferior si es posible
> 3. Extender en capas finas al aire libre
> 4. Mojar si hay humo visible
> 5. No almacenar grano caliente nunca

---

### Problema 4: Deformación o Inclinación

> [!warning] **SEÑALES DE PROBLEMAS ESTRUCTURALES GRAVES**
> 
> |Señal|Significado|Urgencia|
> |---|---|---|
> |Muro se inclina hacia afuera|Presión del grano excede resistencia|🚨 ALTA|
> |Muro se inclina hacia adentro|Presión externa o cimiento hundido|🚨 ALTA|
> |Grietas que se abren progresivamente|Falla estructural activa|🚨 ALTA|
> |Puerta no cierra como antes|Asentamiento diferencial|⚠️ MEDIA|
> |Techo se pandea|Estructura de techo débil|⚠️ MEDIA|

> [!danger] **SI EL SILO MUESTRA DEFORMACIÓN VISIBLE:**
> 
> 1. **VACIAR INMEDIATAMENTE** — el peso del grano empeora todo
> 2. **NO ENTRAR AL SILO** — riesgo de colapso
> 3. **Apuntalar desde afuera** si es posible
> 4. **Evaluar con experto** antes de reparar
> 5. **Considerar demolición** si daño es severo

---

## 📆 Mantenimiento Preventivo

### Calendario Anual de Mantenimiento


```mermaid
gantt
    title Calendario de Mantenimiento del Silo
    dateFormat MM
    axisFormat %b
    
    section Inspección
    Inspección completa (vacío)    :a1, 01, 1M
    Inspección mensual             :a2, 02, 11M
    
    section Limpieza
    Limpieza profunda anual        :b1, 01, 1M
    Limpieza de respiraderos       :b2, 04, 1M
    Limpieza de respiraderos       :b3, 10, 1M
    
    section Reparaciones
    Reparación de grietas          :c1, 02, 2M
    Retoque de enlucido            :c2, 02, 2M
    
    section Tratamiento
    Aplicar cal exterior (adobe)   :d1, 04, 1M
    Renovar repelentes             :d2, 05, 1M
    Verificar trampas              :d3, 01, 12M
    
    section Preparación
    Preparar para cosecha          :e1, 05, 1M
    Verificar techo antes lluvias  :e2, 10, 1M
```

### Inspección Visual Mensual

> [!abstract] **CHECKLIST DE INSPECCIÓN MENSUAL** _(5-10 minutos)_
> 
> #### Exterior
> 
> - [ ]  Grietas nuevas o que crecieron
> - [ ]  Manchas de humedad
> - [ ]  Daños en techo/alero
> - [ ]  Vegetación creciendo cerca (<1m)
> - [ ]  Madrigueras de roedores cerca
> - [ ]  Estado de respiraderos
> - [ ]  Estado de la base (erosión, grietas)
> 
> #### Interior _(si accesible)_
> 
> - [ ]  Olor normal (no mohoso, no avinagrado)
> - [ ]  Superficie del grano uniforme
> - [ ]  Presencia de insectos
> - [ ]  Condensación en paredes/techo
> - [ ]  Estado del indicador de humedad
> - [ ]  Tapas bien selladas
> 
> #### Registrar
> 
> - [ ]  Fecha de inspección
> - [ ]  Nivel de grano
> - [ ]  Observaciones
> - [ ]  Acciones tomadas

### Inspección Anual Completa

> [!example]- **PROTOCOLO DE INSPECCIÓN ANUAL** _(Click para expandir)_
> 
> **Realizar cuando el silo esté VACÍO**, idealmente después de la última extracción y antes de la nueva cosecha.
> 
> #### Fase 1: Preparación
> 
> |Paso|Acción|Materiales|
> |---|---|---|
> |1|Vaciar completamente el silo|Baldes, costales|
> |2|Barrer/aspirar residuos|Escoba, recogedor|
> |3|Dejar ventilar 24-48 horas|Abrir todas las aberturas|
> 
> #### Fase 2: Inspección Estructural
> 
> |Elemento|Qué Revisar|Herramientas|
> |---|---|---|
> |Muros exteriores|Grietas, erosión, manchas|Visual, linterna|
> |Muros interiores|Grietas, manchas, residuos|Linterna, espejo|
> |Base|Erosión, grietas, nivel|Visual, nivel|
> |Techo|Goteras, daños, estructura|Visual, desde adentro con luz|
> |Aberturas|Sellado, bisagras, mallas|Manipular, verificar cierre|
> |Respiraderos|Obstrucciones, mallas|Varilla para limpiar|
> 
> #### Fase 3: Limpieza Profunda
> 
> |Paso|Acción|Frecuencia|
> |---|---|---|
> |1|Raspar residuos adheridos|Anual|
> |2|Lavar con agua y jabón|Anual|
> |3|Aplicar lechada de cal (adobe)|Anual|
> |4|Dejar secar completamente|3-7 días|
> |5|Aplicar tratamiento anti-insectos|Anual|
> 
> #### Fase 4: Reparaciones
> 
> - Ejecutar todas las reparaciones identificadas
> - Documentar trabajos realizados
> - Verificar curado antes de usar
> 
> #### Fase 5: Preparación para Nuevo Ciclo
> 
> |Paso|Acción|
> |---|---|
> |1|Verificar que todo esté seco|
> |2|Colocar nuevos repelentes (plantas, ceniza)|
> |3|Renovar absorbentes de humedad|
> |4|Probar cierre hermético de tapas|
> |5|Actualizar registro/hoja de control|

### Mantenimiento por Tipo de Silo

> [!info] **MANTENIMIENTO ESPECÍFICO - ADOBE**
> 
> |Tarea|Frecuencia|Procedimiento|
> |---|---|---|
> |**Encalado exterior**|Anual|2 capas de cal apagada diluida|
> |**Retoque de enlucido**|Según necesidad|Mortero de barro + fibra|
> |**Revisión de aleros**|Semestral|Verificar que no haya daños|
> |**Limpieza de canaletas**|Antes de lluvias|Remover hojas, residuos|
> |**Tratamiento de base**|Anual|Aceite quemado o brea en base|

> [!info] **MANTENIMIENTO ESPECÍFICO - FERROCEMENTO**
> 
> |Tarea|Frecuencia|Procedimiento|
> |---|---|---|
> |**Inspección de fisuras**|Trimestral|Marcar con pintura, medir|
> |**Sellado de fisuras**|Según necesidad|Lechada de cemento|
> |**Pintura/encalado**|Cada 2-3 años|Pintura blanca o cal|
> |**Verificar herrajes**|Semestral|Aceitar bisagras, verificar cierres|
> |**Limpiar mallas**|Semestral|Cepillo, aire comprimido|

---

## ⏰ Reparaciones de Emergencia

### Kit de Reparación de Emergencia

> [!warning] **TENER SIEMPRE DISPONIBLE**
> 
> |Material|Cantidad|Uso|
> |---|---|---|
> |Mortero seco (barro o cemento)|5-10 kg|Parches rápidos|
> |Plástico grueso|2 m²|Cubrir filtraciones|
> |Cinta adhesiva resistente al agua|1 rollo|Sellado temporal|
> |Malla metálica|0.5 m²|Tapar huecos|
> |Alambre|2 m|Amarres de emergencia|
> |Costales vacíos|5-10|Transferir grano si es necesario|
> |Silicona o sellador|1 tubo|Sellado rápido|
> |Cal viva|2-5 kg|Desinfección, absorber humedad|

### Reparación: Filtración Activa de Agua

> [!danger] **PROCEDIMIENTO DE EMERGENCIA**
> 
> **Situación:** Está lloviendo y hay filtración visible.
> 
> text
> 
> ```
> PASO 1: PROTEGER EL GRANO
> ─────────────────────────
> - Cubrir superficie del grano con plástico
> - O transferir grano mojado a costales secos
> 
> PASO 2: DESVIAR EL AGUA
> ───────────────────────
> - Desde AFUERA, cubrir la zona con plástico
> - Fijar con piedras o clavos
> - Crear pendiente para que escurra
> 
> PASO 3: SELLADO TEMPORAL
> ────────────────────────
> - Si grieta es accesible: aplicar silicona
> - Si es grande: embutir trapo con plástico
> - Desde adentro: colocar recipiente para recoger gotas
> 
> PASO 4: REPARACIÓN DEFINITIVA
> ─────────────────────────────
> - Esperar a que deje de llover
> - Esperar a que seque (24-48h)
> - Reparar según procedimiento normal
> ```

### Reparación: Hueco por Roedor

> [!example] **SELLADO DE EMERGENCIA**
> 
> **Materiales inmediatos:**
> 
> - Malla metálica
> - Piedras pequeñas
> - Mortero (barro o cemento)
> - Vidrios rotos (opcional, disuasorio)
> 
> **Procedimiento:**
> 
> |Paso|Acción|
> |---|---|
> |1|Introducir vidrios rotos en el hueco (opcional)|
> |2|Rellenar con piedras pequeñas|
> |3|Cubrir con malla metálica doblada|
> |4|Aplicar mortero grueso sobre la malla|
> |5|Alisar y dejar curar|
> |6|Colocar trampa cerca del punto|

### Reparación: Tapa Dañada o Perdida

> [!tip] **TAPA DE EMERGENCIA**
> 
> Si la tapa del silo se daña o pierde:
> 
> **Opción rápida (horas):**
> 
> - Cubrir con plástico grueso
> - Fijar con piedras pesadas o cuerdas
> - Funcional pero no hermético
> 
> **Opción temporal (1 día):**
> 
> - Cortar tabla o lámina al tamaño
> - Colocar empaque de tela o caucho
> - Fijar con peso o amarres
> 
> **Opción definitiva (2-3 días):**
> 
> - Fabricar nueva tapa según especificaciones
> - Con sello apropiado
> - Con cierre seguro

---

## 📊 Tabla de Vida Útil y Factores

> [!info] **FACTORES QUE AFECTAN LA DURABILIDAD**
> 
> |Factor|Impacto en Adobe|Impacto en Ferrocemento|
> |---|---|---|
> |**Lluvia directa sin alero**|🚨 Crítico (-80% vida)|⚠️ Moderado (-20% vida)|
> |**Humedad del suelo**|🚨 Crítico (-70% vida)|⚠️ Moderado (-30% vida)|
> |**Mantenimiento nulo**|⚠️ Alto (-50% vida)|⚠️ Moderado (-30% vida)|
> |**Grietas no reparadas**|⚠️ Alto (-40% vida)|🚨 Crítico (-50% vida)|
> |**Sismos frecuentes**|⚠️ Alto (-30% vida)|✅ Bajo (-10% vida)|
> |**Sol intenso constante**|✅ Bajo (-10% vida)|⚠️ Moderado (-20% vida)|

> [!success] **VIDA ÚTIL ESPERADA**
> 
> |Condición|Adobe|Ferrocemento|
> |---|---|---|
> |**Con mantenimiento óptimo**|40-50 años|50-70 años|
> |**Con mantenimiento regular**|25-35 años|40-50 años|
> |**Con mantenimiento mínimo**|15-20 años|25-35 años|
> |**Sin mantenimiento**|5-10 años|15-20 años|


---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Tipos de Grietas** _(Click para expandir)_
> 
> **Escena:** Diagrama educativo mostrando 6 tipos de grietas en muros de silo, cada una con su patrón característico. Organizado en cuadrícula 2×3. Cada panel muestra un segmento de muro con el patrón de grieta, nombre y nivel de gravedad con código de color.
> 
> **Estilo:** Diagrama técnico tipo manual de construcción, fondo neutro, líneas claras
> 
> **Elementos clave:**
> 
> - 6 paneles mostrando: Verticales, Horizontales, Diagonales, En esquina, Radiales, Craquelado
> - Cada panel con fondo de textura de muro (adobe o cemento)
> - Grietas dibujadas en rojo oscuro
> - Indicador de gravedad con semáforo (verde/amarillo/rojo)
> - Etiqueta con nombre del patrón
> 
> **Texto en imagen:**
> 
> - Títulos: "VERTICALES", "HORIZONTALES", "DIAGONALES", "EN ESQUINA", "RADIALES", "CRAQUELADO"
> - Niveles: "⚠️ MEDIA", "🚨 ALTA", "✅ BAJA" según corresponda
> 
> **Proporción:** 16:9

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Kit de Emergencia** _(Click para expandir)_
> 
> **Escena:** Vista superior de un kit de reparación de emergencia para silos, organizado en una caja de madera abierta. Los materiales están etiquetados y ordenados: bolsa de mortero seco, rollo de plástico, cinta adhesiva, pedazo de malla metálica, rollo de alambre, tubo de silicona, bolsa de cal, y costales doblados.
> 
> **Estilo:** Fotografía tipo inventario, iluminación uniforme, etiquetas claras
> 
> **Elementos clave:**
> 
> - Caja de madera rústica como contenedor
> - Cada material claramente visible y etiquetado
> - Herramientas básicas incluidas (espátula, alicates)
> - Instrucciones básicas en tarjeta visible
> - Contexto: almacén o cobertizo rural
> 
> **Texto en imagen:**
> 
> - Etiquetas en cada material
> - Título: "KIT DE EMERGENCIA - REPARACIÓN DE SILOS"
> 
> **Proporción:** 4:3

---
## 📍 Casos Prácticos

> _"La teoría te dice cómo debería ser. La práctica te enseña cómo realmente es. Cada silo que construyes te hace mejor constructor, pero solo si prestas atención a lo que salió mal."_  
> — **Maestro Segundo Morocho**

---

### Caso Práctico 1: Familia Campesina en Chimborazo

> [!example] **CONTEXTO: SILO DE ADOBE PARA MAÍZ - SIERRA ALTA**
> 
> |Aspecto|Detalle|
> |---|---|
> |**Ubicación**|Comunidad Pulinguí, Chimborazo (3,200 msnm)|
> |**Familia**|6 personas, 2 adultos + 4 hijos|
> |**Cosecha anual**|800-1,000 kg de maíz seco|
> |**Necesidad**|Almacenar para consumo familiar (8-10 meses)|
> |**Recursos disponibles**|Tierra arcillosa abundante, paja de páramo, piedra del río|
> |**Limitaciones**|Sin acceso a cemento, mínimo dinero efectivo|
> |**Clima**|Seco con heladas nocturnas, lluvias octubre-abril|

#### Decisiones de Diseño


```mermaid
flowchart TD
    A[🌾 800-1000 kg maíz<br>para 8-10 meses] --> B{¿Qué tipo<br>de silo?}
    
    B -->|Sin cemento<br>disponible| C[🧱 ADOBE<br>Decisión tomada]
    
    C --> D[📐 Dimensionamiento]
    D --> D1[Capacidad: 1,200 kg<br>Margen de 20%]
    D1 --> D2[Diámetro: 1.3 m<br>Altura: 1.4 m]
    
    C --> E[📍 Ubicación]
    E --> E1[Junto a cocina<br>Vigilancia fácil<br>Lado este - opuesto a lluvia]
    
    C --> F[🛠️ Materiales]
    F --> F1[Tierra del terreno<br>Paja del páramo<br>Piedra del río Chimbo<br>Eucalipto de la finca]
    
    style C fill:#D2691E,color:#fff
```

#### Cronograma Real de Construcción

|Semana|Actividad|Personal|Observaciones|
|---|---|---|---|
|1|Fabricación de adobes (180 unidades)|3 personas|Aprovecharon días secos|
|2-4|Secado de adobes|—|Cubiertos con plástico por lluvias|
|4|Excavación y base de piedra|4 personas (minga)|Piedras del río cercano|
|5|Primeras 6 hiladas|2 personas|2 hiladas por día|
|6|Hiladas 7-12 + marco puerta|2 personas|Pausas por lluvia|
|7|Estructura de techo|3 personas|Eucalipto de la finca|
|7-8|Techo de paja + enlucido|2 personas|Paja del páramo|
|8-10|Curado|—|Secado natural|

#### Problemas Encontrados y Soluciones

> [!warning] **PROBLEMA 1: Tierra con mucha arcilla**
> 
> **Síntoma:** Primeros adobes se agrietaron severamente al secar.
> 
> **Diagnóstico:** Prueba del frasco mostró 55% arcilla (ideal: 30-40%).
> 
> **Solución aplicada:**
> 
> - Mezclar 1 parte de arena del río por cada 3 partes de tierra
> - Aumentar paja de 10% a 15%
> - Secar más lentamente (cubrir del sol directo)
> 
> **Resultado:** Adobes siguientes sin grietas significativas.

> [!warning] **PROBLEMA 2: Lluvia inesperada durante construcción**
> 
> **Síntoma:** Cuarta hilada recién colocada se mojó por lluvia nocturna.
> 
> **Daño:** 8 adobes de la hilada superior se ablandaron.
> 
> **Solución aplicada:**
> 
> - Remover adobes dañados inmediatamente
> - Dejar secar base 3 días adicionales
> - Cubrir con plástico cada noche durante resto de construcción
> - Reemplazar con adobes secos de reserva
> 
> **Lección aprendida:** Siempre fabricar 25% más adobes de lo calculado.

> [!success] **RESULTADO FINAL**
> 
> |Aspecto|Resultado|
> |---|---|
> |**Tiempo total**|10 semanas (6 semanas de trabajo activo)|
> |**Costo monetario**|Equivalente a $15 USD (solo clavos y plástico)|
> |**Capacidad lograda**|1,150 kg de maíz|
> |**Primera cosecha almacenada**|Junio 2023|
> |**Estado después de 18 meses**|Excelente, sin pérdidas de grano|
> |**Pérdida por plagas**|<2% (usaron ceniza mezclada)|

---

### Caso Práctico 2: Asociación de Productores en la Costa

> [!example] **CONTEXTO: SILO DE FERROCEMENTO COMUNITARIO - COSTA**
> 
> |Aspecto|Detalle|
> |---|---|
> |**Ubicación**|Recinto Las Piedras, Los Ríos (180 msnm)|
> |**Organización**|Asociación de 12 familias productoras de arroz|
> |**Cosecha combinada**|4,000-5,000 kg de arroz por ciclo (2 ciclos/año)|
> |**Necesidad**|Almacenar para venta en mejor precio (3-6 meses)|
> |**Recursos**|Acceso a ferretería, fondo comunitario disponible|
> |**Limitaciones**|Humedad alta (85%+), riesgo de inundación|
> |**Clima**|Muy húmedo, lluvias diciembre-mayo, calor constante|

#### Decisiones de Diseño


```mermaid
flowchart TD
    A[🌾 4,000-5,000 kg arroz<br>Zona muy húmeda] --> B{¿Qué tipo<br>de silo?}
    
    B -->|Humedad 85%+<br>Adobe NO viable| C[🔩 FERROCEMENTO<br>Obligatorio]
    
    C --> D[📐 Dimensionamiento]
    D --> D1[Capacidad: 5,500 kg<br>Margen de 10%]
    D1 --> D2[Diámetro: 2.0 m<br>Altura: 2.2 m]
    
    C --> E[📍 Ubicación]
    E --> E1[Terreno más alto disponible<br>Base elevada 50 cm<br>Techo metálico amplio]
    
    C --> F[💰 Presupuesto]
    F --> F1[Cemento: 10 sacos<br>Malla: 30 m²<br>Varilla: 12 unidades<br>Total: ~$180 USD]
    
    style C fill:#708090,color:#fff
```

#### Cronograma Real de Construcción

|Semana|Actividad|Personal|Observaciones|
|---|---|---|---|
|1|Preparación sitio, acopio materiales|4 personas|Minga comunitaria|
|1-2|Construcción base elevada (50 cm)|6 personas|Piedra + concreto pobre|
|2|Armado de estructura de malla|3 personas|Molde de bambú interior|
|3|Aplicación de mortero (3 días)|4 personas|Trabajaron en turnos|
|3-6|Curado (28 días)|Rotativo|Riego 3 veces/día|
|7|Estructura de techo metálico|4 personas|Zinc con alero de 80 cm|
|7|Sistema de acceso y acabados|2 personas|Puertas metálicas|
|8|Inspección y prueba|Todos|Llenado con arroz seco|

#### Problemas Encontrados y Soluciones

> [!warning] **PROBLEMA 1: Mortero se secaba muy rápido**
> 
> **Síntoma:** Capas de mortero se agrietaban antes de poder alisar.
> 
> **Diagnóstico:** Temperatura ambiente 32°C + viento = secado prematuro.
> 
> **Solución aplicada:**
> 
> - Trabajar en horas frescas (6-10 AM y 3-6 PM)
> - Humedecer malla antes de aplicar cada capa
> - Cubrir áreas terminadas inmediatamente con plástico
> - Agregar más agua al mortero (consistencia más fluida)
> 
> **Resultado:** Capas siguientes sin agrietamiento.

> [!warning] **PROBLEMA 2: Condensación interna excesiva**
> 
> **Síntoma:** Después del primer llenado, goteo interno por condensación.
> 
> **Diagnóstico:** Diferencia de temperatura día/noche causaba condensación en techo interior.
> 
> **Solución aplicada:**
> 
> - Instalar doble techo (zinc + estera de caña a 15 cm)
> - Agregar 4 respiraderos adicionales
> - Colocar capa de paja sobre el arroz como absorbente
> 
> **Resultado:** Condensación reducida 80%.

> [!warning] **PROBLEMA 3: Base insuficiente para primera inundación**
> 
> **Síntoma:** Inundación menor (15 cm) llegó a la base del silo.
> 
> **Diagnóstico:** Base de 50 cm insuficiente para evento extremo.
> 
> **Solución aplicada (post-evento):**
> 
> - Construir drenaje francés alrededor del silo
> - Levantar base adicional 20 cm con concreto
> - Instalar zócalo impermeabilizado de 30 cm
> 
> **Resultado:** Siguiente temporada sin problemas.

> [!success] **RESULTADO FINAL**
> 
> |Aspecto|Resultado|
> |---|---|
> |**Tiempo total**|8 semanas|
> |**Costo total**|$215 USD (materiales + transporte)|
> |**Costo por familia**|$18 USD|
> |**Capacidad lograda**|5,200 kg de arroz|
> |**Beneficio económico**|Venta diferida generó 25% más ingreso|
> |**Pérdida primer año**|3% (por condensación, corregida después)|
> |**Pérdida segundo año**|<1%|

---

### Caso Práctico 3: Reconstrucción Post-Desastre

> [!example] **CONTEXTO: RECONSTRUCCIÓN DESPUÉS DE TERREMOTO**
> 
> |Aspecto|Detalle|
> |---|---|
> |**Ubicación**|Zona rural de Manabí post-terremoto 2016|
> |**Situación**|Silos tradicionales destruidos, cosecha inminente|
> |**Urgencia**|6 semanas hasta cosecha de maíz|
> |**Recursos**|Donaciones de materiales, voluntarios|
> |**Decisión**|Construir silo de ferrocemento (más resistente a sismos)|

#### Adaptaciones para Construcción Rápida


```mermaid
flowchart TD
    A[⏰ Solo 6 semanas<br>hasta cosecha] --> B{¿Cómo<br>acelerar?}
    
    B --> C[Reducir tamaño<br>Capacidad: 800 kg]
    B --> D[Usar molde<br>prefabricado]
    B --> E[Equipo grande<br>10 voluntarios]
    B --> F[Curado acelerado<br>con aditivo]
    
    C --> G[Diámetro: 1.0 m<br>Altura: 1.3 m]
    D --> H[Molde de tambor<br>metálico como forma]
    E --> I[Construcción paralela<br>3 silos simultáneos]
    F --> J[Aditivo acelerante<br>Curado: 14 días]
    
    G --> OK[✅ 3 silos listos<br>en 5 semanas]
    H --> OK
    I --> OK
    J --> OK
    
    style OK fill:#228B22,color:#fff
```

> [!tip] **LECCIONES DE LA RECONSTRUCCIÓN RÁPIDA**
> 
> |Lección|Aplicación General|
> |---|---|
> |Moldes improvisados funcionan|Tambores, tanques, cualquier forma cilíndrica|
> |Trabajo en paralelo ahorra semanas|Si hay suficiente personal y materiales|
> |Aditivos aceleran pero cuestan más|Reservar para emergencias|
> |Silos pequeños son más rápidos|Considerar varios pequeños vs. uno grande|
> |La comunidad es el mejor recurso|Minga acelera todo|

---

## ✅ Métricas de Éxito

### ¿Cómo Saber si Tu Silo Está Bien Construido?

> [!success] **INDICADORES DE CALIDAD - CONSTRUCCIÓN**
> 
> #### Durante la Construcción
> 
> |Indicador|Cómo Medir|Estándar Aceptable|
> |---|---|---|
> |**Verticalidad**|Plomada en 4 puntos|Desviación <1 cm por metro|
> |**Nivel de hiladas**|Nivel de manguera|Sin ondulaciones visibles|
> |**Circularidad**|Medir diámetro en 4 direcciones|Diferencia <2 cm|
> |**Espesor de juntas**|Regla|2-4 cm (adobe), 20-25 mm (ferrocemento)|
> |**Traslape de adobes**|Visual|Mínimo 1/3 del largo|
> |**Cobertura de malla**|Clavo de prueba|Malla a >8 mm de superficie|

> [!success] **INDICADORES DE CALIDAD - TERMINADO**
> 
> #### Después de Curado
> 
> |Indicador|Cómo Medir|Estándar Aceptable|
> |---|---|---|
> |**Grietas**|Inspección visual|Ninguna >3 mm de ancho|
> |**Sonido al golpear**|Golpe con nudillo|Sonido sólido, no hueco|
> |**Hermeticidad tapa**|Prueba de humo|Sin escape visible|
> |**Prueba de agua techo**|Manguera 10 minutos|Sin filtración interior|
> |**Estabilidad**|Empujar lateralmente|Sin movimiento perceptible|
> |**Alero**|Medir|Mínimo 60 cm en todas direcciones|

### Pruebas de Aceptación

> [!example] **PROTOCOLO DE PRUEBA ANTES DE PRIMER USO**
> 
> #### Prueba 1: Hermeticidad (Prueba de Humo)
> 
> |Paso|Acción|
> |---|---|
> |1|Cerrar todas las aberturas excepto la superior|
> |2|Introducir material humeante (paja húmeda encendida)|
> |3|Cerrar abertura superior|
> |4|Observar exterior durante 5 minutos|
> |**Éxito**|No hay escape de humo por grietas o juntas|
> |**Falla**|Humo escapa → marcar punto, sellar, repetir|
> 
> #### Prueba 2: Impermeabilidad del Techo
> 
> |Paso|Acción|
> |---|---|
> |1|Vaciar completamente el interior|
> |2|Rociar techo con manguera 15 minutos|
> |3|Esperar 30 minutos|
> |4|Inspeccionar interior con linterna|
> |**Éxito**|Interior completamente seco|
> |**Falla**|Goteras → reparar techo, repetir|
> 
> #### Prueba 3: Resistencia de Tapas
> 
> |Paso|Acción|
> |---|---|
> |1|Cerrar tapa normalmente|
> |2|Aplicar presión moderada desde afuera|
> |3|Verificar que no se abre ni se mueve|
> |4|Verificar que sello queda comprimido|
> |**Éxito**|Tapa firme, sello visible comprimido|
> |**Falla**|Ajustar cierre o mejorar sello|

### Métricas de Desempeño en Uso

> [!info] **EVALUACIÓN DESPUÉS DE 6 MESES DE USO**
> 
> |Métrica|Cómo Evaluar|Excelente|Aceptable|Problema|
> |---|---|---|---|---|
> |**Pérdida de grano**|Pesar entrada vs. salida|<1%|1-3%|>3%|
> |**Calidad del grano**|Inspección visual, olor|Sin cambio|Leve polvo|Mohoso/dañado|
> |**Infestación**|Contar insectos por kg|0|1-5|>5|
> |**Humedad del grano**|Prueba de mordida*|Crujiente|Firme|Blando|
> |**Grietas nuevas**|Inspección|Ninguna|Fisuras <1mm|Grietas >3mm|
> |**Deformación**|Medir diámetro|Sin cambio|<1cm|>1cm|
> 
> *Prueba de mordida: morder un grano. Si cruje limpiamente = seco. Si se aplasta = húmedo.

---

## 💡 Principios de Construcción

> _"Lo que te enseño aquí son cosas que mi abuelo me enseñó sin escribir nada. Son verdades que duran generaciones porque funcionan. Memorízalas, repítelas, pásalas a tus hijos."_  
> — **Maestro Segundo Morocho**

### Los 12 Principios del Constructor de Silos

> [!quote] **PRINCIPIO 1: EL AGUA ES EL ENEMIGO**
> 
> _"El agua que no controlas destruye lo que construyes."_
> 
> - El techo protege el muro
> - El alero protege la base
> - El drenaje protege el cimiento
> - El secado protege el grano
> 
> **Todo diseño debe responder: ¿A dónde va el agua?**

> [!quote] **PRINCIPIO 2: LA BASE ES EL FUTURO**
> 
> _"Un silo con buena base dura generaciones. Un silo con mala base no dura ni una."_
> 
> - Nunca escatimes en la base
> - Más alto es mejor (30 cm mínimo)
> - Piedra bien trabada = solidez
> - Sin grietas en la base = sin roedores

> [!quote] **PRINCIPIO 3: EL TIEMPO ES MATERIAL**
> 
> _"La prisa es el peor enemigo del constructor."_
> 
> - Adobes que no secan = muros que se agrietan
> - Cemento que no cura = estructura que falla
> - Trabajo apresurado = reparaciones eternas

> [!quote] **PRINCIPIO 4: LA CURVA ES FUERTE**
> 
> _"La naturaleza no hace esquinas porque las esquinas son débiles."_
> 
> - Silos cilíndricos resisten más
> - Sin esquinas = sin puntos débiles
> - La presión se distribuye uniforme

> [!quote] **PRINCIPIO 5: CIERRA LOS CAMINOS**
> 
> _"Si un ratón puede meter la nariz, puede meter el cuerpo."_
> 
> - 6 mm es demasiado grande
> - Malla en toda abertura
> - Revisa cada grieta

> [!quote] **PRINCIPIO 6: EL AIRE DEBE FLUIR**
> 
> _"Un silo sellado es una tumba para el grano."_
> 
> - Entrada abajo, salida arriba
> - Aire fresco desplaza aire viciado
> - Pero siempre con malla

> [!quote] **PRINCIPIO 7: LO SECO SE CONSERVA**
> 
> _"Grano húmedo es grano perdido."_
> 
> - Nunca almacenes grano mojado
> - Si hay duda, seca más
> - 13% humedad máximo

> [!quote] **PRINCIPIO 8: LA LIMPIEZA PREVIENE**
> 
> _"Un silo sucio es una invitación a las plagas."_
> 
> - Limpia antes de llenar
> - Limpia después de vaciar
> - No dejes residuos

> [!quote] **PRINCIPIO 9: EL ALERO ES VIDA**
> 
> _"60 centímetros de alero son 20 años de vida."_
> 
> - Nunca menos de 60 cm
> - 80 cm es mejor
> - El alero que falta se paga con el muro

> [!quote] **PRINCIPIO 10: OBSERVA Y ACTÚA**
> 
> _"El problema pequeño de hoy es la catástrofe de mañana."_
> 
> - Revisa cada mes
> - Repara inmediatamente
> - Registra lo que ves

> [!quote] **PRINCIPIO 11: LA COMUNIDAD CONSTRUYE**
> 
> _"Una minga hace en un día lo que tú solo haces en una semana."_
> 
> - Pide ayuda, ofrece ayuda
> - El conocimiento se comparte
> - Construir juntos es construir mejor

> [!quote] **PRINCIPIO 12: CONSTRUYE PARA TUS NIETOS**
> 
> _"No construyas para ti. Construye para los que vendrán."_
> 
> - Calidad sobre velocidad
> - Durabilidad sobre economía
> - Tu silo es tu legado

---

### Resumen Visual de los Principios


```mermaid
mindmap
  root((🏗️ SILO<br>EXITOSO))
    💧 Agua
      Alero amplio
      Base elevada
      Drenaje
    ⏰ Tiempo
      Secado completo
      Curado total
      Sin prisa
    🛡️ Protección
      Anti-roedores
      Anti-insectos
      Anti-humedad
    🌬️ Ambiente
      Ventilación
      Temperatura
      Monitoreo
    👥 Comunidad
      Minga
      Conocimiento
      Legado
```

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Antes y Después** _(Click para expandir)_
> 
> **Escena:** Composición de dos imágenes lado a lado mostrando "Antes" y "Después" de un proyecto de silo comunitario. Izquierda: terreno vacío con estacas marcando el sitio, materiales apilados, grupo de personas reunidas planificando. Derecha: silo de ferrocemento terminado, pintado de blanco, con techo de zinc, familia posando orgullosa junto a él, sacos de grano visibles cerca.
> 
> **Estilo:** Fotografía documental, colores naturales, atmósfera de logro comunitario
> 
> **Elementos clave:**
> 
> - Izquierda: Terreno preparado, materiales (sacos de cemento, rollos de malla), grupo diverso planificando
> - Derecha: Silo completo y funcional, familia campesina sonriendo, cosecha almacenada
> - Transición visual clara entre las dos etapas
> - Contexto rural ecuatoriano (montañas, vegetación local)
> 
> **Texto en imagen:**
> 
> - "ANTES" / "DESPUÉS"
> - "6 semanas de trabajo comunitario"
> 
> **Proporción:** 16:9

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Los 12 Principios** _(Click para expandir)_
> 
> **Escena:** Póster educativo ilustrado mostrando los 12 principios del constructor de silos. Diseño tipo infografía con 12 íconos/ilustraciones pequeñas, cada una representando un principio. Organizado en cuadrícula 4×3 o formato circular alrededor de un silo central. Estilo rústico pero legible.
> 
> **Estilo:** Ilustración tipo cartel educativo rural, colores tierra, íconos simples y memorables
> 
> **Elementos clave:**
> 
> - 12 íconos distintivos (gota de agua, reloj, círculo, ratón tachado, flechas de aire, sol/seco, escoba, techo con alero, ojo, grupo de personas, abuelo con niño, herramientas)
> - Cada ícono con frase corta del principio
> - Silo ilustrado en el centro
> - Borde decorativo andino
> 
> **Texto en imagen:**
> 
> - Título: "LOS 12 PRINCIPIOS DEL CONSTRUCTOR"
> - Frases cortas de cada principio
> - Subtítulo: "Sabiduría que dura generaciones"
> 
> **Proporción:** 3:4 (vertical, tipo póster)

---
## 📊 Tablas de Referencia Completas

### Tabla Maestra de Dimensionamiento

> [!info] **DIMENSIONES Y CAPACIDADES - SILOS CILÍNDRICOS**
> 
> |Diámetro (m)|Altura (m)|Volumen (m³)|Maíz (kg)|Trigo (kg)|Arroz c/c (kg)|Fréjol (kg)|
> |---|---|---|---|---|---|---|
> |0.8|1.0|0.50|370|390|290|400|
> |1.0|1.0|0.79|580|610|450|630|
> |1.0|1.2|0.94|700|730|540|750|
> |1.2|1.2|1.36|1,010|1,050|780|1,090|
> |1.2|1.5|1.70|1,260|1,320|980|1,360|
> |1.5|1.5|2.65|1,960|2,050|1,520|2,120|
> |1.5|1.8|3.18|2,350|2,460|1,830|2,540|
> |1.8|1.8|4.58|3,390|3,550|2,630|3,660|
> |2.0|2.0|6.28|4,650|4,870|3,610|5,020|
> |2.0|2.5|7.85|5,810|6,080|4,510|6,280|
> |2.5|2.5|12.27|9,080|9,510|7,060|9,820|
> 
> **Fórmula:** Volumen = π × (diámetro/2)² × altura
> 
> **Densidades usadas:** Maíz 740 kg/m³ | Trigo 775 kg/m³ | Arroz c/cáscara 575 kg/m³ | Fréjol 800 kg/m³

---

### Tabla de Materiales por Tamaño de Silo

#### Para Silo de Adobe

> [!example] **MATERIALES - SILO DE ADOBE**
> 
> |Capacidad|Diámetro|Adobes (30×15×10)|Tierra (m³)|Paja (kg)|Piedra Base (m³)|Madera Techo (m)|
> |---|---|---|---|---|---|---|
> |500 kg|1.0 m|90-110|0.8-1.0|25-35|0.3|8-10|
> |1,000 kg|1.2 m|140-170|1.2-1.5|40-50|0.4|10-12|
> |1,500 kg|1.5 m|180-220|1.8-2.2|55-70|0.5|12-15|
> |2,000 kg|1.5 m|220-260|2.2-2.6|70-85|0.6|14-18|
> |3,000 kg|1.8 m|280-340|2.8-3.4|90-110|0.8|16-20|
> 
> **Notas:**
> 
> - Incluye 20% extra por desperdicio
> - Piedra para base de 40 cm altura
> - Madera: eucalipto 8-10 cm diámetro

#### Para Silo de Ferrocemento

> [!example] **MATERIALES - SILO DE FERROCEMENTO**
> 
> |Capacidad|Diámetro|Cemento (sacos)|Arena (m³)|Malla (m²)|Varilla 6mm (m)|Alambre (kg)|
> |---|---|---|---|---|---|---|
> |500 kg|1.0 m|3-4|0.25|12-15|15-20|2-3|
> |1,000 kg|1.2 m|4-5|0.35|18-22|22-28|3-4|
> |1,500 kg|1.5 m|6-7|0.50|25-30|30-38|4-5|
> |2,000 kg|1.5 m|7-8|0.55|28-35|35-42|5-6|
> |3,000 kg|1.8 m|9-11|0.70|38-45|45-55|6-8|
> |5,000 kg|2.0 m|12-15|0.90|50-60|58-70|8-10|
> 
> **Notas:**
> 
> - Malla calculada para 3 capas
> - Incluye 15% extra por desperdicio
> - Sacos de cemento de 50 kg

---

### Tabla de Tiempos de Construcción

> [!info] **TIEMPOS ESTIMADOS POR FASE**
> 
> #### Silo de Adobe (1,000 kg capacidad)
> 
> |Fase|Duración|Personal|Puede Paralelizar|
> |---|---|---|---|
> |Fabricación adobes|5-7 días|2-3|✅ Con preparación sitio|
> |Secado adobes|21-28 días|—|✅ Obligatorio esperar|
> |Preparación sitio|2-3 días|2|✅ Con fabricación adobes|
> |Base de piedra|3-4 días|3-4|❌|
> |Levantamiento muros|8-12 días|2-3|❌|
> |Estructura techo|2-3 días|2-3|❌|
> |Cubierta y acabados|3-4 días|2|❌|
> |Curado final|14-21 días|—|✅ Solo supervisión|
> |**TOTAL**|**6-8 semanas**|—|—|
> 
> #### Silo de Ferrocemento (1,000 kg capacidad)
> 
> |Fase|Duración|Personal|Puede Paralelizar|
> |---|---|---|---|
> |Preparación sitio|2-3 días|2|✅ Con acopio|
> |Acopio materiales|1-2 días|1-2|✅ Con preparación|
> |Base de piedra|3-4 días|3-4|❌|
> |Armado malla|2-3 días|2-3|❌|
> |Aplicación mortero|3-4 días|3-4|❌|
> |Curado húmedo|28 días|Rotativo|✅ Solo riego|
> |Techo y acabados|3-4 días|2-3|❌|
> |**TOTAL**|**5-6 semanas**|—|—|

---

### Tabla de Costos Estimados (Ecuador, 2024)

> [!warning] **NOTA SOBRE COSTOS**
> 
> Estos costos son referenciales y pueden variar significativamente según:
> 
> - Ubicación (costa vs. sierra vs. oriente)
> - Disponibilidad local de materiales
> - Transporte
> - Temporada
> 
> **En escenario post-colapso:** El dinero puede no tener valor. El costo real es el **trabajo** y el **trueque** de materiales.

> [!info] **COSTOS ESTIMADOS - CONDICIONES NORMALES**
> 
> #### Silo de Adobe (1,000 kg)
> 
> |Material/Servicio|Cantidad|Costo Unitario|Total|
> |---|---|---|---|
> |Tierra arcillosa|Local/gratis|$0|$0|
> |Paja|50 kg|$0.50/kg o gratis|$0-25|
> |Piedra|0.5 m³|$15/m³ o gratis|$0-8|
> |Madera techo|10 m|$2/m|$20|
> |Clavos|2 kg|$3/kg|$6|
> |Cubierta (zinc/teja)|8 m²|$8-15/m²|$64-120|
> |Plástico|3 m²|$2/m²|$6|
> |**TOTAL ADOBE**|—|—|**$25-185**|
> 
> #### Silo de Ferrocemento (1,000 kg)
> 
> |Material/Servicio|Cantidad|Costo Unitario|Total|
> |---|---|---|---|
> |Cemento|5 sacos|$8/saco|$40|
> |Arena|0.4 m³|$25/m³|$10|
> |Malla gallinero|20 m²|$2/m²|$40|
> |Varilla 6mm|25 m|$0.60/m|$15|
> |Alambre amarre|4 kg|$3/kg|$12|
> |Piedra base|0.5 m³|$15/m³|$8|
> |Madera techo|8 m|$2/m|$16|
> |Cubierta (zinc)|8 m²|$10/m²|$80|
> |**TOTAL FERROCEMENTO**|—|—|**$220-250**|

---

### Tabla de Proporciones de Mezclas

> [!example] **PROPORCIONES DE MEZCLAS**
> 
> #### Mortero de Barro (Adobe)
> 
> |Uso|Tierra|Arena|Paja|Agua|Aditivo|
> |---|---|---|---|---|---|
> |Fabricar adobes|3 partes|1 parte|10-15% vol.|Hasta consistencia|—|
> |Juntas de pega|3 partes|1 parte|5% vol. (corta)|Cremoso|Baba nopal 5%|
> |Enlucido base|2 partes|1 parte|3% vol. (muy corta)|Pasta|—|
> |Enlucido fino|1 parte|1 parte|—|Pasta fina|Cal 10%|
> 
> #### Mortero de Cemento (Ferrocemento)
> 
> |Uso|Cemento|Arena|Agua|Aditivo|
> |---|---|---|---|---|
> |Mortero estructural|1 parte|2 partes|0.45-0.5|Impermeabilizante|
> |Lechada selladora|1 parte|—|Hasta fluido|—|
> |Reparación grietas|1 parte|1.5 partes|0.4|—|
> |Enlucido exterior|1 parte|2.5 partes|0.5|—|

---

### Tabla de Densidades de Granos

> [!info] **DENSIDAD APARENTE DE GRANOS SECOS**
> 
> |Grano|Densidad (kg/m³)|Humedad de Almacenamiento|
> |---|---|---|
> |Maíz desgranado|720-760|<13%|
> |Maíz en mazorca|350-400|<14%|
> |Trigo|750-800|<12%|
> |Cebada|600-680|<12%|
> |Avena|400-500|<12%|
> |Arroz con cáscara|550-600|<14%|
> |Arroz pilado|800-850|<14%|
> |Fréjol/frijol|750-850|<13%|
> |Lenteja|780-820|<13%|
> |Arveja seca|780-820|<13%|
> |Haba seca|700-750|<13%|
> |Quinua|680-720|<12%|
> |Amaranto|700-750|<12%|
> |Chocho seco|650-700|<13%|
> |Maní en cáscara|280-320|<9%|
> |Maní pelado|550-600|<9%|

---

## 📝 Checklists Imprimibles

### Checklist 1: Antes de Construir

> [!abstract] **✅ CHECKLIST PRE-CONSTRUCCIÓN**
> 
> #### Evaluación del Sitio
> 
> - [ ]  Terreno elevado (no acumula agua)
> - [ ]  Suelo firme (no arcilla expansiva)
> - [ ]  Distancia de árboles >3 metros
> - [ ]  Acceso para transporte de materiales
> - [ ]  Drenaje natural hacia afuera
> - [ ]  Espacio suficiente para aleros
> 
> #### Evaluación de Recursos
> 
> - [ ]  Fuente de agua disponible (<100m)
> - [ ]  Tierra apropiada (prueba del frasco ✓)
> - [ ]  Materiales de techo asegurados
> - [ ]  Personal confirmado (mínimo 2)
> - [ ]  Tiempo disponible (6-8 semanas)
> 
> #### Planificación
> 
> - [ ]  Capacidad definida: _______ kg
> - [ ]  Tipo de silo: Adobe / Ferrocemento
> - [ ]  Dimensiones: Ø _____ m × _____ m alto
> - [ ]  Cantidad de materiales calculada
> - [ ]  Cronograma de trabajo establecido
> 
> #### Materiales Críticos Disponibles
> 
> - [ ]  ________________________________
> - [ ]  ________________________________
> - [ ]  ________________________________
> - [ ]  ________________________________
> 
> **Fecha de verificación:** ____________  
> **Responsable:** ____________________

---

### Checklist 2: Durante la Construcción

> [!abstract] **✅ CHECKLIST DE CONSTRUCCIÓN**
> 
> #### Cimientos y Base
> 
> - [ ]  Excavación a profundidad correcta (30-40 cm)
> - [ ]  Fondo compactado y nivelado
> - [ ]  Piedras grandes en primera capa
> - [ ]  Relleno sin huecos
> - [ ]  Base elevada mínimo 30 cm sobre suelo
> - [ ]  Superficie superior nivelada
> - [ ]  Barrera de humedad instalada
> 
> #### Muros (verificar cada 3 hiladas)
> 
> - [ ]  Plomada: muros verticales
> - [ ]  Nivel: hiladas horizontales
> - [ ]  Traslape: juntas no alineadas
> - [ ]  Juntas: completamente rellenas
> - [ ]  Circularidad: diámetro uniforme
> - [ ]  Marco de puerta: recto y nivelado
> 
> #### Techo
> 
> - [ ]  Estructura de madera sólida
> - [ ]  Pendiente mínima 30°
> - [ ]  Alero mínimo 60 cm todas direcciones
> - [ ]  Cubierta bien fijada
> - [ ]  Sin filtraciones (prueba de agua)
> - [ ]  Respiradero superior instalado
> 
> #### Acabados
> 
> - [ ]  Enlucido exterior completo
> - [ ]  Enlucido interior liso
> - [ ]  Respiraderos con malla
> - [ ]  Tapas con sello
> - [ ]  Cierres funcionando
> 
> #### Curado
> 
> - [ ]  Fecha inicio curado: ____________
> - [ ]  Método de curado: _______________
> - [ ]  Riego diario registrado
> - [ ]  Fecha fin curado: ______________
> 
> **Supervisor:** ____________________

---

### Checklist 3: Inspección Mensual

> [!abstract] **✅ CHECKLIST INSPECCIÓN MENSUAL**
> 
> **Fecha:** ____________ **Inspector:** ____________
> 
> #### Exterior (marcar ✓ si OK, ✗ si problema)
> 
> - [ ]  Sin grietas nuevas
> - [ ]  Sin manchas de humedad
> - [ ]  Techo sin daños
> - [ ]  Alero intacto
> - [ ]  Base sin erosión
> - [ ]  Sin vegetación a <1m
> - [ ]  Sin madrigueras cerca
> - [ ]  Respiraderos despejados
> 
> #### Interior
> 
> - [ ]  Olor normal
> - [ ]  Sin condensación visible
> - [ ]  Sin insectos visibles
> - [ ]  Tapas bien selladas
> - [ ]  Indicador humedad OK
> 
> #### Nivel de Grano
> 
> - [ ]  Nivel actual: _______ %
> - [ ]  Cambio desde última vez: _______
> 
> #### Problemas Detectados
> 
> 1. ---
>     
> 2. ---
>     
> 3. ---
>     
> 
> #### Acciones Tomadas
> 
> 4. ---
>     
> 5. ---
>     
> 
> **Próxima inspección:** ____________

---

### Checklist 4: Mantenimiento Anual

> [!abstract] **✅ CHECKLIST MANTENIMIENTO ANUAL**
> 
> **Fecha:** ____________ **Año:** ____________
> 
> #### Preparación (silo vacío)
> 
> - [ ]  Silo completamente vaciado
> - [ ]  Residuos removidos
> - [ ]  Ventilado 48+ horas
> 
> #### Inspección Estructural
> 
> - [ ]  Muros exteriores revisados
> - [ ]  Muros interiores revisados
> - [ ]  Base inspeccionada
> - [ ]  Techo revisado desde interior
> - [ ]  Todas las grietas marcadas
> - [ ]  Mediciones de grietas registradas
> 
> #### Limpieza
> 
> - [ ]  Residuos raspados
> - [ ]  Lavado con agua y jabón
> - [ ]  Aplicada lechada de cal (adobe)
> - [ ]  Secado completo (3-7 días)
> - [ ]  Tratamiento anti-insectos aplicado
> 
> #### Reparaciones Realizadas
> 
> |Ubicación|Tipo de Daño|Reparación|Material Usado|
> |---|---|---|---|
> |||||
> |||||
> |||||
> 
> #### Preparación para Nuevo Ciclo
> 
> - [ ]  Todo seco
> - [ ]  Nuevos repelentes colocados
> - [ ]  Absorbentes renovados
> - [ ]  Tapas probadas
> - [ ]  Registro actualizado
> 
> **Estado general:** Excelente / Bueno / Regular / Malo
> 
> **Observaciones:** ________________________________
> 
> **Firma:** ____________________

---

## 📚 Glosario Técnico

> [!info]- **GLOSARIO DE TÉRMINOS** _(Click para expandir)_
> 
> |Término|Definición|
> |---|---|
> |**Adobe**|Bloque de construcción hecho de barro, paja y agua, secado al sol|
> |**Alero**|Extensión del techo que sobresale del muro para protegerlo de la lluvia|
> |**Arcilla**|Componente fino del suelo que actúa como aglutinante en el adobe|
> |**Capilaridad**|Fenómeno por el cual el agua sube por materiales porosos|
> |**Cimiento ciclópeo**|Base de piedras grandes unidas con mortero|
> |**Collar**|Viga perimetral en la parte superior del muro que une y distribuye cargas|
> |**Contrafuerte**|Refuerzo vertical adosado al muro para aumentar resistencia|
> |**Curado**|Proceso de hidratación controlada del cemento para alcanzar resistencia|
> |**Enlucido**|Capa de acabado aplicada sobre el muro (revoque)|
> |**Ferrocemento**|Material compuesto de malla de alambre y mortero de cemento|
> |**Gorgojo**|Insecto que perfora y consume granos almacenados|
> |**Hilada**|Fila horizontal de adobes o ladrillos en un muro|
> |**Impermeabilizante**|Sustancia que impide el paso del agua|
> |**Lechada**|Mezcla muy fluida de cemento y agua|
> |**Malla galvanizada**|Malla de alambre con recubrimiento de zinc anticorrosivo|
> |**Minga**|Trabajo comunitario tradicional andino|
> |**Mortero**|Mezcla para unir elementos de construcción o recubrir superficies|
> |**Plomada**|Herramienta para verificar verticalidad|
> |**Respiradero**|Abertura para permitir circulación de aire|
> |**Silo**|Estructura para almacenar granos u otros productos agrícolas|
> |**Sombrerete**|Cubierta sobre respiradero que permite salida de aire pero impide entrada de lluvia|
> |**Tamizar**|Pasar material por malla para separar partículas por tamaño|
> |**Tierra de diatomeas**|Polvo de algas fosilizadas usado como insecticida natural|
> |**Traslape**|Superposición de elementos para evitar juntas continuas|
> |**Varilla corrugada**|Barra de acero con resaltes para mejor adherencia al concreto|

---

## 🔗 Referencias y Conexiones

### Documentos Relacionados

> [!note] **CONEXIONES EN EL MANUAL**
> 
> #### Documento Padre
> 
> - [[PC-6.9]] — Protocolo Central de Almacenamiento de Granos
> 
> #### Documentos Hermanos
> 
> - [[NPE-6.9.1]] — Selección y Preparación de Granos para Almacenamiento
> - [[NPE-6.9.3]] — Silos Subterráneos y Trojas
> - [[NPE-6.9.4]] — Control de Plagas en Granos Almacenados
> - [[NPE-6.9.5]] — Monitoreo y Rotación de Reservas
> 
> #### Conceptos Fundamentales
> 
> - [[CON-26]] — Humedad y Conservación de Alimentos
> 
> #### Prerequisitos
> 
> - [[NPE-13.1.2]] — Fundamentos de Construcción con Tierra

### Fuentes Bibliográficas

> [!quote] **FUENTES CONSULTADAS**
> 
> #### Publicaciones Técnicas
> 
> - FAO. _Grain Storage Structures: Design and Operation_. Technical Bulletin.
> - ITDG (Practical Action). _Ferrocement Water Tanks and Silos_. Technical Brief.
> - CRATerre. _Adobe Construction Manual_. Building Advisory Service.
> - Mamani M., E. (1978). _El Chuño: Preparación, Uso y Almacenamiento_. Centro de Investigaciones Agrícolas.
> 
> #### Conocimiento Tradicional
> 
> - Tradiciones constructivas de graneros andinos de Ecuador, Perú y Bolivia
> - Técnicas de construcción en adobe de las comunidades de Chimborazo y Cañar
> - Prácticas de almacenamiento de granos en la Costa ecuatoriana
> 
> #### Entrevistas y Experiencia de Campo
> 
> - Maestros constructores tradicionales de la sierra ecuatoriana
> - Técnicos de desarrollo rural y extensión agrícola
> - Familias campesinas con silos en funcionamiento

---

## 📋 Metadatos del Protocolo

> [!info] **INFORMACIÓN DEL DOCUMENTO**
> 
> |Campo|Valor|
> |---|---|
> |**ID**|NPE-6.9.2|
> |**Título**|Silos de Adobe y Ferrocemento|
> |**Tipo**|Nota de Procedimiento Específico|
> |**Versión**|1.0-Piedra_Rosetta|
> |**Estado**|Completo|
> |**Fecha de Creación**|2025-01-02|
> |**Última Modificación**|2025-01-02|
> |**Extensión**|~22,000 palabras|
> |**Partes**|8|
> 
> |Campo|Valor|
> |---|---|
> |**Prioridad**|ALTA|
> |**Criticidad**|IMPORTANTE|
> |**Complejidad**|Avanzado|
> |**Dificultad**|Alta|
> |**Nivel de Riesgo**|Medio|
> 
> |Campo|Valor|
> |---|---|
> |**Tiempo de Construcción**|5-8 semanas|
> |**Personal Mínimo**|2 personas|
> |**Ámbito Geográfico**|Ecuador (Sierra y Costa)|
> |**Vida Útil Estructura**|20-60 años|
> |**Vida Útil Grano**|2-5 años|

---

## 🎯 Resumen Ejecutivo Final

> [!success] **LO QUE APRENDISTE EN ESTE DOCUMENTO**
> 
> ### Conocimientos Adquiridos
> 
> ✅ **Fundamentos:** Diferencias entre adobe y ferrocemento, cuándo usar cada uno
> 
> ✅ **Diseño:** Cómo dimensionar un silo según capacidad necesaria
> 
> ✅ **Construcción Adobe:** Fabricación de adobes, técnica de muros curvos, tiempos de secado
> 
> ✅ **Construcción Ferrocemento:** Armado de malla, aplicación de mortero, curado
> 
> ✅ **Sistemas Complementarios:** Ventilación, protección anti-plagas, control de humedad
> 
> ✅ **Mantenimiento:** Inspección, reparación de grietas, cuidado preventivo
> 
> ✅ **Troubleshooting:** Diagnóstico y solución de problemas comunes
> 
> ### Decisiones Clave
> 
> |Situación|Decisión|
> |---|---|
> |Sierra seca, sin dinero|→ Adobe|
> |Costa húmeda|→ Ferrocemento obligatorio|
> |Máxima durabilidad|→ Ferrocemento|
> |Materiales 100% locales|→ Adobe|
> |Capacidad >3,000 kg|→ Ferrocemento preferido|
> 
> ### Los 3 Errores Fatales a Evitar
> 
> 1. 🚫 **Curado insuficiente** — esperar tiempo completo siempre
> 2. 🚫 **Base en contacto con suelo** — elevar mínimo 30 cm
> 3. 🚫 **Sin alero (adobe)** — mínimo 60 cm en todas direcciones

---

> [!quote] **PALABRAS FINALES**
> 
> _"Un silo bien construido es una promesa cumplida al futuro. Es decirle a tus hijos y nietos: 'Me importó lo suficiente como para hacerlo bien'. Cada adobe que coloques, cada capa de mortero que apliques, es una carta de amor a los que vendrán después de ti._
> 
> _No construyas rápido. Construye bien. El tiempo que inviertas hoy se multiplicará en décadas de servicio. Y cuando ya no estés, tu silo seguirá alimentando a tu familia._
> 
> _Esa es la verdadera riqueza que nadie te puede quitar."_
> 
> — **Maestro Segundo Morocho**, constructor tradicional de Cañar

---

**FIN DEL DOCUMENTO NPE-6.9.2**

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Portada del Documento** _(Click para expandir)_
> 
> **Escena:** Ilustración de portada mostrando dos silos lado a lado en un paisaje andino ecuatoriano. A la izquierda, silo de adobe tradicional color tierra con techo de teja y amplio alero. A la derecha, silo de ferrocemento gris claro con techo de zinc. Ambos sobre bases de piedra elevadas. Al fondo, montañas andinas con cielo parcialmente nublado. En primer plano, una familia campesina (abuelo, padre, niño) observando los silos con satisfacción. Sacos de grano apilados cerca.
> 
> **Estilo:** Ilustración semi-realista tipo portada de manual técnico, colores cálidos y acogedores
> 
> **Elementos clave:**
> 
> - Dos silos contrastando materiales pero complementándose
> - Familia multigeneracional (transmisión de conocimiento)
> - Paisaje andino reconocible
> - Atmósfera de seguridad alimentaria y tradición
> - Detalles técnicos visibles (aleros, bases, techos)
> 
> **Texto en imagen:**
> 
> - Título: "SILOS DE ADOBE Y FERROCEMENTO"
> - Subtítulo: "Construcción de estructuras de almacenamiento duraderas"
> - Código: "NPE-6.9.2"
> 
> **Proporción:** 3:4 (vertical, tipo portada)

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Infografía Resumen** _(Click para expandir)_
> 
> **Escena:** Infografía de una página resumiendo el proceso completo de construcción de silo, dividida en 6 secciones visuales: 1) Elección del tipo (adobe vs ferrocemento), 2) Preparación del sitio, 3) Construcción de base, 4) Levantamiento de muros, 5) Techo y acabados, 6) Sistemas de protección. Cada sección con ícono distintivo y 2-3 puntos clave. Diseño limpio, fácil de imprimir.
> 
> **Estilo:** Infografía educativa tipo póster, colores tierra y azul, íconos simples
> 
> **Elementos clave:**
> 
> - 6 secciones claramente delimitadas
> - Íconos representativos por sección
> - Puntos clave en texto corto
> - Flujo visual de izquierda a derecha o arriba a abajo
> - Ilustraciones pequeñas de cada fase
> - Código de colores consistente
> 
> **Texto en imagen:**
> 
> - Título: "CONSTRUYE TU SILO - GUÍA VISUAL"
> - Subtítulos de cada fase
> - Puntos clave (2-3 por sección)
> - Tiempo estimado total
> 
> **Proporción:** 2:3 (vertical, tipo póster A3)