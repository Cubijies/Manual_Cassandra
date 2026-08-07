---
id: NPE-4.6.2
titulo: Cultivo de Amaranto-Kiwicha
subtitulo: Producción de Amaranthus caudatus y especies relacionadas
tipo: Nota de Procedimiento Especializado
capitulo: 4-A
seccion: "4.6"
version: 1.0-Piedra_Rosetta
estado: Pendiente
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-01-27
prioridad: ALTA
nivel_criticidad: IMPORTANTE
complejidad: Básico
dificultad: Baja
nivel_riesgo: Bajo
categorias:
  - Cultivos Autóctonos
  - Amaranto
  - Pseudocereales
tags:
  - piedra-rosetta
  - amaranto
  - kiwicha
  - sangorache
  - ataco
  - amaranthus
alias:
  - Amaranth Cultivation
  - Kiwicha
  - Sangorache
  - Ataco
conexiones:
  padre:
    - "[[PC-4.6]]"
  hermanas:
    - "[[NPE-4.6.1]]"
    - "[[NPE-4.6.3]]"
  hijas: []
protocolo_padre: "[[PC-4.6]]"
prerequisitos:
  - "[[PC-4.6]]"
conceptos_relacionados: []
usado_en:
  - "[[PC-4.6]]"
advertencia: |
  Las hojas de amaranto también son comestibles y muy nutritivas.
  No descartar - usar como verdura de hoja. Las semillas son
  muy pequeñas, requieren cuidado en cosecha.
contexto_aplicacion: |
  Cultivo de amaranto de grano y hoja. Incluye las especies
  A. caudatus (kiwicha/sangorache) y A. cruentus. Es más
  tolerante al calor que la quinua y puede cultivarse en
  rangos altitudinales más amplios.
ambito_geografico:
  zona_primaria: Ecuador
  zonas_aplicacion:
    - Sierra ecuatoriana (2000-3500 msnm)
    - Valles templados
clima_optimo:
  temperatura: 12-22°C promedio
  precipitacion: 500-800 mm/año
  altitud: 2000-3500 msnm
requerimientos:
  tiempo_total: 4-6 meses
  tiempo_estimado: Variable por fase
  personas_requeridas: 1
  materiales_criticos:
    - Semilla de amaranto
  herramientas:
    - Azadón
  conocimientos_previos: []
tiempo_cosecha: 4-6 meses desde siembra
relevancia_supervivencia:
  justificacion: |
    El amaranto es más fácil de cultivar que la quinua y
    proporciona tanto grano nutritivo como hojas comestibles.
    Es un doble cultivo en uno.
  valor_estrategico:
    - Doble uso (grano + hojas)
    - Más tolerante que quinua
    - Alta producción de biomasa
    - Rango altitudinal amplio
  vida_util: 3+ años el grano almacenado
riesgos_principales:
  - Desgrane antes de cosecha
  - Semillas muy pequeñas
  - Barrenadores del tallo
bibliografia:
  - INIAP - Amaranto
  - Cultivos Andinos (FAO)
fuentes_tradicionales: Uso tradicional del ataco/sangorache
bibliografia_detectada:
---

# 🌺 NPE-4.6.2: CULTIVO DE AMARANTO - KIWICHA (Amaranthus caudatus)

> [!quote]- 📜 EL EPÍGRAFE DEL SOBREVIVIENTE
>
> *"El amaranto fue tan sagrado para los aztecas que los conquistadores lo prohibieron bajo pena de muerte. Cortaban las manos de quien lo cultivara. Pero el amaranto no murió. Sobrevivió en los bordes de los caminos, en las huertas escondidas, en la memoria de los pueblos que sabían que ningún imperio dura para siempre, pero las semillas sí. Hoy, la planta que quisieron exterminar alimenta a millones. Esa es la venganza silenciosa de los vencidos."*
>
> — Reflexión sobre la historia del amaranto

---

> [!summary]- 📑 Contenido de Esta Nota
>
> ```toc
> min_depth: 1
> max_depth: 3
> ```

---

## 🧭 1.0 PORTAL DE NAVEGACIÓN Y PROPÓSITO

### 1.1 El Mandato de Supervivencia

**¿Por qué el amaranto es esencial para la supervivencia post-colapso?**

El amaranto combina tres características únicas que lo hacen invaluable:

> [!success]- 🎯 LAS TRES VIRTUDES DEL AMARANTO
>
> Virtud	Descripción	Valor para Supervivencia
> **NUTRICIÓN**	Proteína completa, alta en lisina	Complementa cereales deficientes
> **FACILIDAD**	Cultivo muy sencillo, pocas plagas	Ideal para principiantes
> **VERSATILIDAD**	Grano, hojas, colorante, ornamental	Múltiples usos de una planta

**COMPARACIÓN CON QUINUA:**

Característica	Amaranto	Quinua
Dificultad de cultivo	★★☆☆☆ Fácil	★★★☆☆ Moderada
Resistencia a plagas	★★★★☆ Alta	★★★☆☆ Media
Procesamiento	★★★★★ Mínimo	★★★☆☆ Requiere lavado
Rendimiento	★★★☆☆ Medio	★★★★☆ Alto
Proteína	13-15%	14-16%
Altitud máxima	3,200 m	4,000 m
Rango de temperatura	Más amplio	Más estrecho
Hojas comestibles	★★★★★ Excelentes	★★★☆☆ Buenas

> [!tip]- 💡 VENTAJA CLAVE
>
> **El amaranto NO requiere lavado antes de consumir**
>
> A diferencia de la quinua que tiene saponinas amargas, el amaranto puede:
> - Cocinarse directamente después de trillar
> - Tostarse y comerse como snack (pop)
> - Molerse crudo para harina
>
> Esto ahorra tiempo, agua y esfuerzo.

**OBJETIVO DE ESTA NOTA:**

Dominar el cultivo completo del amaranto, desde la siembra hasta el procesamiento, aprovechando su facilidad de manejo para asegurar una fuente confiable de proteína vegetal de alta calidad.

---

### 1.2 Mapa del Ecosistema

> [!note]- 🗺️ DIAGRAMA DE NAVEGACIÓN (Expandir)
>
> ```mermaid
> graph TB
> subgraph FUNDAMENTOS
> A[Biología del Amaranto] --> B[Variedades Andinas]
> B --> C[Requerimientos Climáticos]
> end
>
> subgraph ESTABLECIMIENTO
> D[Preparación del Terreno] --> E[Métodos de Siembra]
> E --> F[Densidad y Transplante]
> end
>
> subgraph MANEJO
> G[Raleo y Aporque] --> H[Riego y Fertilización]
> H --> I[Plagas Mínimas]
> end
>
> subgraph COSECHA_Y_USO
> J[Señales de Madurez] --> K[Corte y Secado]
> K --> L[Trilla Simple]
> L --> M[Usos Múltiples]
> end
>
> C --> D
> F --> G
> I --> J
>
> style A fill:#FF6B6B
> style M fill:#90EE90
> ```

---

### 1.3 Prerrequisitos

Concepto	Vínculo	Importancia
Granos Andinos (visión general)	[[PC-4.6 Granos Andinos]]	Fundamental
Preparación de suelos	[[PC-3.1 Construcción de Bancales]]	Importante
Rotación de cultivos	[[PC-3.2 Diseño del Huerto]]	Recomendado
Producción de compost	[[PC-2.3 Producción de Compost]]	Recomendado

---

### 1.4 Ficha de Identificación Rápida

> [!tip]- 🆔 PERFIL DEL AMARANTO (Expandir)
>
> ```
> ╔══════════════════════════════════════════════════════════════╗
> ║ AMARANTO/KIWICHA - FICHA DE IDENTIFICACIÓN                   ║
> ╠══════════════════════════════════════════════════════════════╣
> ║                                                              ║
> ║ NOMBRE CIENTÍFICO: Amaranthus caudatus L.                    ║
> ║ FAMILIA: Amaranthaceae                                       ║
> ║ TIPO: Pseudocereal (semilla, no pasto)                       ║
> ║                                                              ║
> ║ NOMBRES COMUNES:                                             ║
> ║ • Ecuador: Sangorache, Ataco, Amaranto                       ║
> ║ • Perú: Kiwicha, Achita, Coyo                                ║
> ║ • Bolivia: Millmi, Coimi                                     ║
> ║ • México: Alegría, Huautli                                   ║
> ║ • General: Bledo, Amaranto de grano                          ║
> ║                                                              ║
> ╠══════════════════════════════════════════════════════════════╣
> ║ CARACTERÍSTICAS DE LA PLANTA:                                ║
> ║                                                              ║
> ║ ALTURA: 1.0 - 2.5 metros                                     ║
> ║ TALLO: Erecto, grueso, coloreado                             ║
> ║ HOJAS: Ovadas, alternas, verdes/rojas                        ║
> ║ INFLORESCENCIA: Panoja colgante (cola de zorro)              ║
> ║ SEMILLA: Muy pequeña (1-1.5 mm), brillante                   ║
> ║ COLORES: Blanco, crema, dorado, negro, rojo                  ║
> ║ RAÍZ: Pivotante, profunda                                    ║
> ║                                                              ║
> ╠══════════════════════════════════════════════════════════════╣
> ║ CICLO DE CULTIVO:                                            ║
> ║                                                              ║
> ║ DURACIÓN: 120-180 días (más corto que quinua)                ║
> ║ SIEMBRA: Septiembre-Noviembre                               ║
> ║ COSECHA: Febrero-Mayo                                       ║
> ║ TIPO: Anual                                                  ║
> ║                                                              ║
> ╠══════════════════════════════════════════════════════════════╣
> ║ VALOR NUTRICIONAL (por 100g grano seco):                     ║
> ║                                                              ║
> ║ PROTEÍNA: 13-15 g (alta en lisina)                          ║
> ║ CARBOHIDRATOS: 65 g                                         ║
> ║ GRASA: 7 g (aceite de alta calidad)                         ║
> ║ FIBRA: 6.7 g                                                ║
> ║ HIERRO: 7.6 mg (más que quinua)                             ║
> ║ CALCIO: 159 mg (3x más que quinua)                          ║
> ║ CALORÍAS: 371 kcal                                          ║
> ║                                                              ║
> ╠══════════════════════════════════════════════════════════════╣
> ║ ✅ VENTAJAS ESPECIALES:                                      ║
> ║                                                              ║
> ║ • NO requiere lavado (sin saponinas)                         ║
> ║ • Hojas muy nutritivas y abundantes                         ║
> ║ • Altamente ornamental (embellece el huerto)                 ║
> ║ • Colorante natural (variedades rojas)                      ║
> ║ • Muy pocas plagas                                          ║
> ║ • Tolera suelos pobres                                      ║
> ║                                                              ║
> ╚══════════════════════════════════════════════════════════════╝
> ```

> [!info]- 🖼️ IMAGEN 1 - Ciclo de Crecimiento Visual
> ![](Pasted%20image%2020260113231244.png)

---

## 🧠 2.0 FUNDAMENTO CIENTÍFICO

### 2.1 Biología y Morfología

> [!abstract]- 🔬 ANATOMÍA DE LA PLANTA DE AMARANTO (Expandir)
>
> ```
> ESTRUCTURA COMPLETA DE LA PLANTA DE AMARANTO
> ═══════════════════════════════════════════════════════════════
>
>                PANOJA (Inflorescencia)
>                ══════════════════════
>
>                     ┌─────────┐
>                    ╱│ ░░░░░░░ │╲
>                   ╱ │ ░░░░░░░ │ ╲
>                  │  │ ░░░░░░░ │  │      Panoja colgante
>                  │  │ ░░░░░░░ │  │      "Cola de zorro"
>                  │  │ ░░░░░░░ │  │      
>                   ╲ │ ░░░░░░░ │ ╱       Longitud: 30-90 cm
>                    ╲│ ░░░░░░░ │╱        
>                     │ ░░░░░░░ │         Colores:
>                     │ ░░░░░░░ │         • Rojo intenso
>                     │ ░░░░░░░ │         • Púrpura
>                     │ ░░░░░░░ │         • Dorado
>                     │ ░░░░░░░ │         • Verde-amarillo
>                     └────┬────┘
>                          │
>                TALLO PRINCIPAL ────────── Altura: 1.0-2.5 m
>                (verde, rojo o              Grueso: 2-5 cm
>                 púrpura, estriado)         Ramificado
>                          │
>          ┌───────────────┼───────────────┐
>          │               │               │
>      ◇───┤           ◇───┤           ◇───┤
>     ╱ ╲  │          ╱ ╲  │          ╱ ╲  │ ─── HOJAS
>    ╱   ╲ │         ╱   ╲ │         ╱   ╲ │     Ovadas-lanceoladas
>   ╱     ╲│        ╱     ╲│        ╱     ╲│     Alternas
>          │               │               │     Pecíolo largo
>          │               │               │     COMESTIBLES
>          │               │               │     (muy nutritivas)
>          │               │               │
>          └───────────────┼───────────────┘
>                          │
>          ════════════════╪════════════════
>                    NIVEL DEL SUELO
>          ════════════════╪════════════════
>                          │
>                     ┌────┴────┐
>                     │  RAÍZ   │
>                     │PIVOTANTE│ ────────── Profundidad: 0.5-1.0 m
>                     │    │    │            Permite resistir sequía
>                     │    │    │            
>                     │    ▼    │
>                     └─────────┘
> ```
>
> ═══════════════════════════════════════════════════════════════
>
> DETALLE DE LA PANOJA Y EL GRANO:
>
> ```
>     PANOJA                      GRANO (muy pequeño)
>     ══════                      ════════════════════
>
> ░░░░░░░░░░                         ┌───────┐
> ░░○○○○○░░░                         │  ◉    │ ← Embrión
> ░○○○○○○○░░    Glomérulos           │       │   (anillo)
> ░░○○○○○░░░    con miles            └───────┘
> ░░░○○○░░░░    de granos            
> ░░░░○░░░░░                         Diámetro: 1-1.5 mm
>                                    Peso 1000 granos: 0.5-1.0 g
> ○ = Glomérulos                     (MÁS PEQUEÑO que quinua)
>   con granos
>                                    Colores: blanco, crema,
>                                    dorado, rosa, negro
> ```
>
> ═══════════════════════════════════════════════════════════════
> ```

**FASES FENOLÓGICAS:**

Fase	Días (aprox.)	Descripción	Observaciones
Emergencia	0-8	Cotiledones salen	Riego cuidadoso
2 hojas verdaderas	8-15	Primeras hojas	Inicio deshierbe
Desarrollo vegetativo	15-45	Crecimiento rápido	Raleo si necesario
Ramificación	45-60	Tallos secundarios	Primer aporque
Inicio panojamiento	60-75	Aparece inflorescencia	Espectacular color
Floración	75-100	Flores abiertas	Menos crítico que quinua
Grano lechoso	100-120	Grano tierno	Vigilar pájaros
Grano pastoso	120-140	Grano firme	Preparar cosecha
Madurez	140-180	Grano duro	COSECHAR

> [!info]- IMAGEN 2 - Anatomía del Amaranto
> ![](Pasted%20image%2020260113222954.png)

---

### 2.2 Especies de Amaranto Cultivadas

> [!example]- 🌿 TIPOS DE AMARANTO (Expandir)
>
> Existen varias especies de amaranto cultivadas, cada una con usos específicos:
>
> **ESPECIES PRINCIPALES:**
>
> Especie	Nombre Común	Uso Principal	Distribución
> **A. caudatus**	Kiwicha, Sangorache	Grano + Colorante	Andes (predominante)
> **A. cruentus**	Amaranto africano	Grano	México, África
> **A. hypochondriacus**	Alegría	Grano	México, Centroamérica
> **A. tricolor**	Amaranto de hoja	Hojas (verdura)	Asia, adaptado
> **A. hybridus**	Bledo, Yuyo	Hojas (verdura)	Silvestre/cultivado
>
> **EN ECUADOR, LA ESPECIE PRINCIPAL ES A. caudatus:**
>
> ```
> COMPARACIÓN DE ESPECIES DE AMARANTO
> ═══════════════════════════════════════════════════════════════
>
> A. CAUDATUS                A. CRUENTUS                 A. HYPOCHONDRIACUS
> (Kiwicha/Sangorache)       (Africano)                  (Alegría)
> ════════════════           ══════════════              ══════════════════
>
>    ╲│╱                        │                        ┌┐
>     │                        ╱│╲                      ╱││╲
>    ╱│╲                      ╱ │ ╲                    ╱ ││ ╲
>   ╱ │ ╲                    │  │  │                  │  ││  │
>  │  │  │                   │  │  │                  │  ││  │
>  │░░░░░│                   │░░│░░│                  │░░││░░│
>  │░░░░░│                   │░░│░░│                  │░░││░░│
>   ╲░░░╱                     ╲░│░╱                    ╲░││░╱
>    ╲░╱                       ╲│╱                      ╲││╱
>     ▼                         │                        ▼▼
>                               │
>
> PANOJA COLGANTE             PANOJA ERECTA             PANOJA COMPACTA
> (decorativa)                (menos vistosa)           (más densa)
>
> ANDES                       MÉXICO/ÁFRICA             MÉXICO
>
> Color: Rojo intenso         Color: Variable           Color: Variable
>
> ✅ Más común                ⚠️ Menos común             ⚠️ Menos común
> en Ecuador                  en Ecuador                en Ecuador
>
> ═══════════════════════════════════════════════════════════════
> ```
>
> **HOJAS COMO VERDURA:**
>
> Todas las especies de amaranto tienen hojas comestibles, pero algunas son mejores:
>
> Para Hojas	Calidad	Notas
> A. tricolor	★★★★★	Cultivado específicamente para hoja
> A. hybridus (bledo)	★★★★☆	Silvestre, muy nutritivo
> A. caudatus	★★★★☆	Hojas abundantes, buen sabor
> A. cruentus	★★★☆☆	Hojas aceptables

---

## 🌈 3.0 VARIEDADES PARA ECUADOR

### 3.1 Variedades por Color y Uso

> [!tip]- 🎨 VARIEDADES DE AMARANTO/SANGORACHE (Expandir)
>
> **CLASIFICACIÓN POR COLOR DE PANOJA:**
>
> Variedad	Color Panoja	Color Grano	Uso Principal	Zona
> **Sangorache rojo**	Rojo intenso	Rojo/negro	Colorante + Grano	Imbabura, Cotopaxi
> **Ataco púrpura**	Púrpura	Negro	Colorante + Bebida	Chimborazo
> **Amaranto dorado**	Amarillo-dorado	Blanco/crema	Grano	Loja, Azuay
> **Amaranto verde**	Verde-amarillo	Blanco	Grano + Hojas	Diversas
> **Amaranto rosado**	Rosa	Rosado	Ornamental + Grano	Jardines
>
> ```
> VARIEDADES POR COLOR - VISTA COMPARATIVA
> ═══════════════════════════════════════════════════════════════
>
> SANGORACHE         ATACO               DORADO              VERDE
> ROJO               PÚRPURA             
> ══════════         ══════════          ══════════          ══════════
>
>  ╲│╱              ╲│╱                ╲│╱                ╲│╱
>   │                │                  │                  │
>  ╱│╲              ╱│╲                ╱│╲                ╱│╲
> ╱ │ ╲            ╱ │ ╲              ╱ │ ╲              ╱ │ ╲
>
> │▓▓│▓▓│          │██│██│            │░░│░░│            │▒▒│▒▒│
> │▓▓│▓▓│          │██│██│            │░░│░░│            │▒▒│▒▒│
> ╲▓│▓╱            ╲█│█╱              ╲░│░╱              ╲▒│▒╱
>  ╲│╱              ╲│╱                ╲│╱                ╲│╱
>   ▼                ▼                  ▼                  ▼
>
> Grano: Negro      Grano: Negro       Grano: Blanco      Grano: Blanco
> Uso: Colorante    Uso: Bebidas       Uso: Grano         Uso: Hojas
>       + Grano                         principal          + Grano
>
> ▓ = Rojo intenso  █ = Púrpura        ░ = Dorado         ▒ = Verde
>
> ═══════════════════════════════════════════════════════════════
> ```
>
> **VARIEDADES INIAP ECUADOR:**
>
> Variedad	Características	Altitud	Ciclo	Rendimiento
> **INIAP Alegría**	Grano blanco, panoja amarilla	2,200-2,800 m	150-180 días	1.5-2.0 t/ha
> **Local Sangorache**	Grano oscuro, panoja roja	2,400-3,000 m	160-200 días	1.0-1.5 t/ha
> **Local Ataco**	Colorante, bebidas tradicionales	2,500-3,200 m	170-210 días	0.8-1.2 t/ha
>
> **RECOMENDACIONES POR OBJETIVO:**
>
> Objetivo	Variedad Recomendada	Razón
> Máximo grano	Amaranto dorado/Alegría	Mayor rendimiento, grano grande
> Colorante natural	Sangorache rojo/Ataco	Alto contenido de betalaínas
> Hojas como verdura	Cualquiera + bledo silvestre	Todas producen hojas
> Ornamental	Sangorache rojo	Muy decorativo
> Doble propósito	Sangorache	Colorante + grano + hojas

> [!info]- 🖼️ IMAGEN 3 - Variedades por Color
> ![](Pasted%20image%2020260113224633.png)

---

### 3.2 El Sangorache: Tesoro Ecuatoriano

> [!important]- 🇪🇨 EL SANGORACHE Y EL ATACO (Expandir)
>
> En Ecuador, las variedades de color rojo/púrpura tienen nombres e usos tradicionales específicos:
>
> **SANGORACHE vs ATACO:**
>
> Característica	Sangorache	Ataco
> Color panoja	Rojo intenso	Púrpura oscuro
> Uso principal	Grano + Colorante	Bebida (agua de ataco)
> Zona	Imbabura, Cotopaxi	Chimborazo, Tungurahua
> Sabor bebida	Suave	Más intenso
> Tradición	Colada morada	Agua de ataco, chicha
>
> **USOS TRADICIONALES DEL SANGORACHE/ATACO:**
>
> ```
> USOS TRADICIONALES EN ECUADOR
> ═══════════════════════════════════════════════════════════════
>
> 1. COLADA MORADA (Día de Difuntos)
>    ─────────────────────────────────
>
> ┌─────────────────────────────────────┐
> │ 🫐 Mora + Mortiño + Frutilla       │
> │ 🌺 SANGORACHE (color púrpura)      │
> │ 🍊 Naranjilla + Babaco             │
> │ 🌿 Hierbas aromáticas              │
> │ 🌾 Harina de maíz negro            │
> │ 🍯 Panela                          │
> └─────────────────────────────────────┘
>           │
>           ▼
> ═══════════════════════════════════════
> │ COLADA MORADA TRADICIONAL         │
> │ (2 de noviembre)                  │
> ═══════════════════════════════════════
>
> 2. AGUA DE ATACO (Bebida refrescante)
>    ────────────────────────────────────
>
> • Hervir panojas de ataco en agua
> • Endulzar con panela
> • Servir fría
> • Color: púrpura intenso
> • Propiedades: refrescante, digestiva
>
> 3. COLORANTE NATURAL
>    ──────────────────
>
> • Teñir alimentos (arroz, sopas)
> • Teñir textiles (lana)
> • Repostería tradicional
> • Sin químicos artificiales
>
> 4. GRANO ALIMENTICIO
>    ──────────────────
>
> • Tostado (pop de amaranto)
> • Harina para coladas
> • Sopas y guisos
>
> ═══════════════════════════════════════════════════════════════
> ```

> [!success]- 💡 DOBLE PROPÓSITO
>
> El sangorache/ataco permite:
> 1. **Cosechar hojas** durante el crecimiento (verdura)
> 2. **Usar las panojas** para colorante y bebidas
> 3. **Trillar el grano** para alimento
>
> Una sola planta = tres productos

---

## 🌍 4.0 REQUERIMIENTOS Y PREPARACIÓN DEL TERRENO

### 4.1 Condiciones Agroecológicas

> [!example]- 🌡️ CONDICIONES ÓPTIMAS (Expandir)
>
> El amaranto es **MÁS FLEXIBLE** que la quinua en sus requerimientos:
>
> **CLIMA:**
>
> Factor	Óptimo	Tolerable	Crítico
> **Altitud**	2,000-2,800 msnm	1,500-3,200 msnm	<1,000 o >3,400
> **Temperatura media**	15-22°C	10-28°C	<5°C o >35°C
> **Precipitación**	500-800 mm/ciclo	400-1,000 mm	<300 mm sin riego
> **Humedad relativa**	50-70%	40-80%	>85% prolongado
>
> **SUELO:**
>
> Factor	Óptimo	Tolerable	Problemático
> **Textura**	Franco, Franco-arenoso	Casi cualquiera	Arcilla muy pesada
> **pH**	6.0-7.5	5.5-8.0	<5.0 o >8.5
> **Materia orgánica**	>2%	1-4%	<1%
> **Drenaje**	Bueno a excelente	Moderado	Encharcamiento
> **Profundidad**	>30 cm	20-30 cm	<20 cm
> **Fertilidad**	Media	Baja-Alta	-
>
> ```
> COMPARACIÓN DE TOLERANCIA: AMARANTO vs QUINUA
> ═══════════════════════════════════════════════════════════════
>
>          BAJA                              ALTA
>            │                                 │
>
> CALOR: ─┼───────────────────────◆────────┼─ AMARANTO ★★★★☆
>      ─┼─────────◆──────────────────────┼─ Quinua ★★☆☆☆
>        │                                │
> HELADAS: ─┼─────────────◆──────────────────┼─ AMARANTO ★★★☆☆
>         ─┼───────────────────◆────────────┼─ Quinua ★★★★☆
>           │                              │
> SEQUÍA: ─┼───────────────◆────────────────┼─ AMARANTO ★★★★☆
>        ─┼───────────────────◆────────────┼─ Quinua ★★★★★
>          │                              │
> SUELOS ─┼───────────────────◆────────────┼─ AMARANTO ★★★★☆
> POBRES: ─┼─────────────────◆──────────────┼─ Quinua ★★★★☆
>          │                              │
> PLAGAS: ─┼───────────────────────◆────────┼─ AMARANTO ★★★★★
>        ─┼───────────────◆────────────────┼─ Quinua ★★★☆☆
>
> ═══════════════════════════════════════════════════════════════
>
> CONCLUSIÓN:
> • AMARANTO: Mejor en valles cálidos, menos plagas
> • QUINUA: Mejor en alturas frías, más resistente a heladas
> • AMBOS: Complementarios en diferentes pisos ecológicos
>
> ═══════════════════════════════════════════════════════════════
> ```

**ZONAS RECOMENDADAS EN ECUADOR:**

Provincia	Altitud	Aptitud Amaranto	Variedades
Imbabura	2,200-2,600	★★★★★ Excelente	Sangorache, Alegría
Pichincha	2,400-2,800	★★★★☆ Muy buena	Todas
Cotopaxi	2,600-3,000	★★★★☆ Muy buena	Sangorache
Tungurahua	2,400-2,800	★★★★☆ Muy buena	Ataco, locales
Chimborazo	2,600-3,000	★★★☆☆ Buena	Ataco
Bolívar	2,400-2,800	★★★★☆ Muy buena	Locales
Azuay	2,200-2,600	★★★★★ Excelente	Alegría, locales
Loja	2,000-2,400	★★★★★ Excelente	Alegría

---

### 4.2 Preparación del Terreno

> [!note]- 🛠️ PREPARACIÓN DEL SUELO (Expandir)
>
> **MOMENTO DE PREPARACIÓN:**
> - 2-4 semanas antes de la siembra
> - Aprovechar primeras lluvias para facilitar trabajo
> - Idealmente agosto-septiembre
>
> **PROCEDIMIENTO SIMPLIFICADO:**
>
> Paso	Labor	Herramienta	Detalle
> 1	Limpieza	Machete, azadón	Eliminar malezas, rastrojos
> 2	Aflojado	Azadón, pala	Profundidad 20-25 cm
> 3	Incorporar compost	Rastrillo	2-3 kg/m²
> 4	Desmenuzar	Rastrillo	IMPORTANTE: semilla muy pequeña
> 5	Nivelar	Tabla, rastrillo	Superficie fina y uniforme
>
> ```
> PREPARACIÓN PARA SEMILLA PEQUEÑA
> ═══════════════════════════════════════════════════════════════
>
> PROBLEMA: La semilla de amaranto es MUY PEQUEÑA (1 mm)
> Necesita contacto perfecto con el suelo
>
> ANTES (incorrecto):            DESPUÉS (correcto):
> ────────────────────            ─────────────────────
>
> ┌─ Terrones ─┐                  ══════════════════
> │ ▓▓▓ ▓▓▓   │                  │                 │
> │ ▓▓▓ ▓▓    │                  │   Superficie    │
> │ ▓▓ ▓▓▓   │                  │     FINA        │
> │ ▓▓ ▓▓▓   │                  │  como harina    │
> └────────────┘                  │                 │
>                                 └────────────────┘
> ❌ Semilla cae                  ✅ Semilla hace
>    entre terrones,                 contacto con
>    no germina                     suelo húmedo
>
> TÉCNICA DE DESMENUZADO FINAL:
>
> 1. Rastrillar en una dirección
> 2. Rastrillar perpendicular
> 3. Pasar tabla arrastrando
> 4. Resultado: "cama de siembra" fina
>
> ════════════════════════════════
> │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  ← Superficie
> │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│     como polvo fino
> ════════════════════════════════
>
> ═══════════════════════════════════════════════════════════════
> ```

**ENMIENDAS RECOMENDADAS:**

Enmienda	Cantidad	Propósito	Momento
Compost maduro	2-3 kg/m²	Fertilidad, estructura	En preparación
Ceniza de madera	100 g/m²	Potasio, elevar pH	En preparación
Estiércol seco	1-2 kg/m²	Nitrógeno	1 mes antes

---

### 4.3 Rotación de Cultivos

> [!tip]- 🔄 ROTACIÓN CON AMARANTO (Expandir)
>
> **MEJORES ANTECESORES:**
>
> Antecesor	Beneficio	Calificación
> Leguminosas (haba, chocho, fréjol)	Nitrógeno residual	★★★★★ Excelente
> Papa	Diferente familia, suelo suelto	★★★★☆ Muy bueno
> Maíz	Diferente familia	★★★★☆ Muy bueno
> Cereales	Rompe ciclo	★★★☆☆ Bueno
>
> **EVITAR COMO ANTECESOR:**
>
> Antecesor	Problema
> Amaranto (mismo)	Acumula plagas, agota nutrientes
> Quinua	Misma familia (Amaranthaceae)
> Remolacha, acelga	Familia relacionada
>
> **ESQUEMA DE ROTACIÓN:**
>
> ```
> ROTACIÓN DE 4 AÑOS INCLUYENDO AMARANTO
> ═══════════════════════════════════════════════════════════════
>
> AÑO 1:     AÑO 2:     AÑO 3:     AÑO 4:
> ──────     ──────     ──────     ──────
>
> 🫐         🌺         🥔         🌽
> CHOCHO     AMARANTO   PAPA       MAÍZ
> (fija N)   (usa N)    (rompe)    (diferente)
>
>   │         │         │         │
>   └─────────┴─────────┴─────────┘
>            │
>            ▼
>      VOLVER A AÑO 1
>
> ═══════════════════════════════════════════════════════════════
>
> ALTERNATIVA CON QUINUA:
>
> AÑO 1: CHOCHO
> AÑO 2: QUINUA (altura) o AMARANTO (valle)
> AÑO 3: PAPA
> AÑO 4: MAÍZ
>
> Quinua y amaranto en diferentes parcelas según altitud
>
> ═══════════════════════════════════════════════════════════════
> ```

---

### 4.4 Calendario de Siembra

> [!example]- 📆 ÉPOCA DE SIEMBRA (Expandir)
>
> **CALENDARIO POR REGIÓN:**
>
> Región	Siembra Principal	Cosecha	Ciclo
> Sierra Norte	Sep-Nov	Feb-Abr	140-160 días
> Sierra Central	Oct-Dic	Mar-May	150-180 días
> Sierra Sur	Sep-Nov	Feb-Abr	140-170 días
> Valles templados	Ago-Nov	Ene-Abr	120-150 días
>
> ```
> CALENDARIO ANUAL DEL AMARANTO EN ECUADOR
> ═══════════════════════════════════════════════════════════════
>
>    ENE  FEB  MAR  ABR  MAY  JUN  JUL  AGO  SEP  OCT  NOV  DIC
>    ─────────────────────────────────────────────────────────
>
> LLUVIAS████ ████ ████ ███░ ░░░░ ░░░░ ░░░░ ░░░░ ░███ ████ ████ ████
>
> ─────────────────────────────────────────────────────────────────
> PREPARAR  ████ ████ ░░░░ ░░░░
> TERRENO   (Agosto-Octubre)
>
> ─────────────────────────────────────────────────────────────────
> SIEMBRA         ████ ████ ████ ░░░░
>                 (Septiembre-Noviembre)
>
> ─────────────────────────────────────────────────────────────────
> CRECIMIENTO     ████ ████ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░ ████ ████ ████
>
> ─────────────────────────────────────────────────────────────────
> FLORACIÓN             ░░░░ ████ ████ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░ ████
>                       (Espectacular color)
>
> ─────────────────────────────────────────────────────────────────
> COSECHA                ░░░░ ████ ████ ████ ████ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░
>                        (Febrero-Mayo, época seca ideal)
>
> ═══════════════════════════════════════════════════════════════
>
> ████ = Actividad principal
> ░░░░ = Variable/posible
> ```

> [!success]- 💡 CICLO MÁS CORTO
>
> El amaranto madura 2-4 semanas antes que la quinua.
>
> Esto permite:
> - Cosecha en época más seca
> - Menor riesgo de lluvias en madurez
> - Segunda siembra posible en valles bajos

> [!info]- 🖼️ IIMAGEN 4 - Calendario Circular
> ![](Pasted%20image%2020260113225350.png)

---

## 🌱 5.0 SIEMBRA

### 5.1 Métodos de Siembra

> [!note]- 🌾 TÉCNICAS DE SIEMBRA (Expandir)
>
> El amaranto puede sembrarse de tres formas principales:
>
> **COMPARACIÓN DE MÉTODOS:**
>
> Método	Semilla/m²	Ventajas	Desventajas	Recomendado para
> **Voleo**	2-3 g	Rápido, simple	Irregular, más raleo	Áreas grandes
> **Surcos**	1-2 g	Ordenado, fácil deshierbe	Más trabajo inicial	Huertos familiares
> **Trasplante**	-	Control total, ahorra semilla	Más laborioso	Semilla escasa
>
> ```
> MÉTODO 1: SIEMBRA AL VOLEO
> ═══════════════════════════════════════════════════════════════
>
> PROCEDIMIENTO:
>
> 1. Preparar mezcla de siembra
>
>    ┌─────────────────────────────┐
>    │  SEMILLA  +  ARENA FINA    │    Proporción 1:10
>    │    ●●●    +   ░░░░░░░░    │    (semilla muy pequeña,
>    │           =   ░●░●░●░     │     arena ayuda a distribuir)
>    └─────────────────────────────┘
>
> 2. Esparcir uniformemente
>
>    ┌─────────────────────────────────────┐
>    │   ░●░   ░●░   ░●░   ░●░   ░●░      │
>    │     ░●░   ░●░   ░●░   ░●░          │
>    │   ░●░   ░●░   ░●░   ░●░   ░●░      │
>    └─────────────────────────────────────┘
>
>    Movimiento de abanico con la mano
>    Caminar en zigzag
>
> 3. Cubrir ligeramente
>
>    ════════════════════════════════════
>    │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│   Pasar rastrillo
>    │●  ●  ●  ●  ●  ●  ●  ●  ●  ●  ● │   MUY suave
>    ════════════════════════════════════   Cubrir 0.5-1 cm
>
>    ⚠️ NO enterrar profundo (semilla pequeña)
>
> 4. Apisonar suavemente
>
>    Pasar tabla o pisar suave
>    Asegura contacto semilla-suelo
> ```
>
> ═══════════════════════════════════════════════════════════════
>
> MÉTODO 2: SIEMBRA EN SURCOS
> ═══════════════════════════════════════════════════════════════
>
> ```
> 1. Trazar surcos poco profundos
>
>    ←──── 40-50 cm ────→
>
>    ▔▔▔▔▔▔╲      ╱▔▔▔▔▔▔╲      ╱▔▔▔▔▔▔
>           ╲    ╱        ╲    ╱
>            ╲  ╱          ╲  ╱
>             ╲╱            ╲╱
>
>    Profundidad: 2-3 cm (poco profundo)
>
> 2. Depositar semilla en el fondo
>
>             ╲  ╱          ╲  ╱
>              ╲╱            ╲╱
>              ●●            ●●     ← Semilla en línea
>              ││            ││       (chorrillo)
>
> 3. Cubrir con tierra fina
>
>    ════════════════════════════════
>    │                              │   Tapar surco
>    │  ●──────────●──────────●    │   0.5-1 cm de tierra
>    ════════════════════════════════
>
> 4. Apisonar ligeramente
> ```
>
> ═══════════════════════════════════════════════════════════════
>
> MÉTODO 3: TRASPLANTE (cuando la semilla es escasa)
> ═══════════════════════════════════════════════════════════════
>
> ```
> 1. Preparar semillero (almácigo)
>
>    ┌─────────────────────────┐
>    │ ░░░░░░░░░░░░░░░░░░░░░░░ │   Bandeja o cajón
>    │ ░░●░░●░░●░░●░░●░░●░░●░░ │   Sustrato fino
>    │ ░░░░░░░░░░░░░░░░░░░░░░░ │   Siembra superficial
>    └─────────────────────────┘
>
>    Mantener húmedo, semi-sombra
>    Germinación: 5-8 días
>
> 2. Trasplantar cuando tenga 4-6 hojas (3-4 semanas)
>
>    ╱╲ ╱╲
>    │  │  │    Plántula de 8-10 cm
>    │  │  │
>    └──┴──┘
>       │
>       ▼
>    ═══════════
>    │    ●    │   Hoyo de plantación
>    │   ╱╲╱╲  │   Regar bien después
>    ═══════════
>
> Distancia: 30-40 cm entre plantas
>            40-50 cm entre hileras
> ```
>
> ═══════════════════════════════════════════════════════════════
> ```

**CANTIDAD DE SEMILLA:**

Método	Semilla/m²	Semilla/100 m²	Semilla/hectárea
Voleo	2-3 g	200-300 g	2-3 kg
Surcos	1-2 g	100-200 g	1-2 kg
Trasplante	0.5 g (almácigo)	50 g	0.5 kg

> [!tip]- 💡 TRUCO PARA SEMILLA PEQUEÑA
>
> **Mezclar semilla con:**
> - Arena fina seca (10 partes arena : 1 parte semilla)
> - O ceniza fina tamizada
> - O harina de maíz
>
> Esto permite distribuir uniformemente y ver dónde ya sembraste.

---

### 5.2 Profundidad y Densidad de Siembra

> [!important]- 📏 PARÁMETROS CRÍTICOS (Expandir)
>
> **PROFUNDIDAD DE SIEMBRA:**
>
> ```
> PROFUNDIDAD CORRECTA vs INCORRECTA
> ═══════════════════════════════════════════════════════════════
>
> ✅ CORRECTO (0.5-1 cm):
>
> ════════════════════════════════
> │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  ← 0.5-1 cm de cobertura
> │●──────●──────●──────●───────│  ← Semillas
> ════════════════════════════════
>
> La semilla recibe luz filtrada
> Emerge en 5-8 días
> ```
>
> ───────────────────────────────────────────────────────────────
>
> ❌ MUY PROFUNDO (>2 cm):
>
> ```
> ════════════════════════════════
> │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
> │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  ← Demasiada tierra
> │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
> │●──────●──────●──────●───────│  ← Semillas muy abajo
> ════════════════════════════════
>
> ❌ La plántula no tiene fuerza para emerger
> ❌ Se pudre antes de salir
> ```
>
> ───────────────────────────────────────────────────────────────
>
> ❌ EN SUPERFICIE (sin cubrir):
>
> ```
> ●──────●──────●──────●───────    ← Semillas expuestas
> ════════════════════════════════
> │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
> ════════════════════════════════
>
> ❌ Se seca rápidamente
> ❌ Los pájaros se la comen
> ❌ El viento la desplaza
> ```
>
> ═══════════════════════════════════════════════════════════════
> ```

**DENSIDAD FINAL DESEADA:**

Sistema	Plantas/m²	Distancia entre plantas	Distancia entre hileras
Intensivo	15-20	20-25 cm	30-40 cm
Semi-intensivo	10-15	25-30 cm	40-50 cm
Extensivo	6-10	30-40 cm	50-60 cm

**RALEO (Obligatorio si siembra al voleo):**

```
PROCESO DE RALEO
═══════════════════════════════════════════════════════════════

ANTES DEL RALEO (3-4 semanas después de siembra):

╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲    Plantas muy juntas
││││││││││││││││││││││││││││    Compiten por luz y agua
```

───────────────────────────────────────────────────────────────

DESPUÉS DEL RALEO:

```
╱╲      ╱╲      ╱╲      ╱╲      Plantas espaciadas
││      ││      ││      ││      20-30 cm entre ellas

←─ 25 cm ─→
```

───────────────────────────────────────────────────────────────

PROCEDIMIENTO:

1. Regar el día anterior (facilita extracción)
2. Arrancar plantas más débiles, dejar las fuertes
3. Mantener distancia uniforme
4. Las plantas arrancadas son comestibles (verdura)

⚠️ MOMENTO IDEAL: Cuando tienen 4-6 hojas verdaderas (10-15 cm de altura)

═══════════════════════════════════════════════════════════════

> [!success]- 💡 APROVECHA EL RALEO
>
> Las plantas arrancadas en el raleo son **excelentes como verdura**:
> - Hojas tiernas muy nutritivas
> - Sabor suave, similar a espinaca
> - Cocinar como cualquier hoja verde
> - ¡No desperdicies!

> [!info]- 🖼️ IMAGEN 5 - Métodos de Siembra
> ![](Pasted%20image%2020260113230141.png)

---

## 🔧 6.0 MANEJO DEL CULTIVO

### 6.1 Labores Culturales

> [!tip]- 🛠️ LABORES DURANTE EL CICLO (Expandir)
>
> El amaranto requiere **MENOS TRABAJO** que la quinua:
>
> **CRONOGRAMA DE LABORES:**
>
> Semana	Labor	Detalle	Intensidad
> 1-2	Vigilancia	Verificar emergencia, riego suave	Baja
> 3-4	Raleo	Espaciar plantas, comer plántulas	Media
> 4-5	Primer deshierbe	Eliminar malezas competidoras	Media
> 5-6	Primer aporque	Arrimar tierra al tallo	Media
> 7-8	Segundo deshierbe	Limpiar entre hileras	Baja
> 9-10	Segundo aporque (opcional)	Si plantas muy altas	Baja
> 10-14	Vigilancia	Observar floración, plagas	Baja
> 14-18	Preparar cosecha	Verificar madurez	Baja
>
> ```
> TÉCNICA DE APORQUE
> ═══════════════════════════════════════════════════════════════
>
> ANTES DEL APORQUE:            DESPUÉS DEL APORQUE:
> ─────────────────────         ──────────────────────
>
>   ╱╲   ╱╲                        ╱╲   ╱╲
>  ╱  ╲ ╱  ╲                      ╱  ╲ ╱  ╲
>  │   │   │                      │   │   │
>  │   │   │                      │   │   │
>
> ───┴───┴───┴───              ╱▔▔▔┴───┴▔▔▔╲
> │        │                   │   │   │   │
> │        │                   ╱   │   │   ╲
> │        │                 ╱──────┴────────╲
> ▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
>
> Cuello expuesto               Cuello cubierto
> Planta inestable              Planta firme
>                              Raíces adventicias
>
> ═══════════════════════════════════════════════════════════════
>
> BENEFICIOS DEL APORQUE:
>
> ✓ Estabiliza plantas altas (pueden superar 2 metros)
> ✓ Estimula raíces adicionales
> ✓ Controla malezas
> ✓ Mejora drenaje alrededor del tallo
>
> ═══════════════════════════════════════════════════════════════
> ```

**DESHIERBE:**

Etapa	Importancia	Método
Primeras 4 semanas	★★★★★ Crítico	Manual, cuidadoso
Semanas 5-8	★★★★☆ Alto	Manual o azadón suave
Después de 8 semanas	★★☆☆☆ Bajo	El amaranto domina

> [!success]- 💡 VENTAJA DEL AMARANTO
>
> Una vez establecido (después de 6-8 semanas), el amaranto crece tan rápido y denso que **sombrea y suprime las malezas** naturalmente.
>
> Menos deshierbes = menos trabajo

---

### 6.2 Riego

> [!note]- 💧 MANEJO DEL AGUA (Expandir)
>
> **REQUERIMIENTOS DE AGUA:**
>
> Fase	Necesidad	Frecuencia (sin lluvia)	Cantidad
> Germinación	Alta	Diario (suave)	Mantener húmedo
> Establecimiento (1-4 sem)	Alta	Cada 2-3 días	Moderada
> Crecimiento (4-10 sem)	Media	Cada 4-5 días	Abundante
> Floración (10-14 sem)	Media-Alta	Cada 3-4 días	Abundante
> Maduración (14+ sem)	Baja	Reducir	Mínimo
>
> ```
> RIEGO SEGÚN ETAPA DE CRECIMIENTO
> ═══════════════════════════════════════════════════════════════
>
> SEMANAS:   1-2  3-4  5-8  9-12  13-16  17+
>            │    │    │    │     │      │
> NECESIDAD: ████ ████ ███ ████ ███ ░░
> DE AGUA    Alta Alta Media Media Media Baja
>            │    │    │    │     │      │
>            │    │    │    │     │      │
>            ▼    ▼    ▼    ▼     ▼      ▼
>           │    │    │    │     │      │
>           FASE: Germ. Establ. Crec. Flor Grano Madur.
>           │    │    │    │     │      │
>           └──────┴──────┴──────┴──────┴───────┘
>
> ⚠️ PERÍODO SENSIBLE: Germinación y establecimiento
> Si falta agua en las primeras 4 semanas: pérdida de plantas
>
> ⚠️ REDUCIR RIEGO: En maduración
> Exceso de agua cerca de cosecha: granos se pudren
>
> ═══════════════════════════════════════════════════════════════
> ```

**SEÑALES DE ESTRÉS HÍDRICO:**

Señal	Diagnóstico	Acción
Hojas caídas en la mañana	Falta de agua	Regar profundo
Hojas enrolladas hacia adentro	Falta severa	Regar urgente
Puntas de hojas secas	Falta + calor	Regar y acolchar
Amarillamiento general	Posible exceso	Verificar drenaje

> [!tip]- 💡 TOLERANCIA A SEQUÍA
>
> El amaranto tiene **buena tolerancia a sequía** una vez establecido:
> - Raíz profunda (hasta 1 metro)
> - Hojas que reducen pérdida de agua
> - Recupera bien después de estrés
>
> Sin embargo, para buen rendimiento, no descuidar el riego.

---

### 6.3 Fertilización

> [!example]- 🌿 NUTRICIÓN DEL CULTIVO (Expandir)
>
> El amaranto es **poco exigente** en fertilización:
>
> **PLAN DE FERTILIZACIÓN ORGÁNICA:**
>
> Momento	Fertilizante	Cantidad	Método
> Preparación suelo	Compost maduro	2-3 kg/m²	Incorporar
> Preparación suelo	Ceniza	100 g/m²	Incorporar
> Primer aporque (sem 5-6)	Compost	0.5 kg/planta	Alrededor
> Floración (sem 10-12)	Purín de ortiga	200 ml/planta	Riego
>
> ```
> FERTILIZACIÓN SEGÚN FASE
> ═══════════════════════════════════════════════════════════════
>
> FASE              NUTRIENTE     FUENTE ORGÁNICA
>                   PRINCIPAL
> ─────────────────────────────────────────────────────────────
>
> ESTABLECIMIENTO   FÓSFORO       Compost, huesos molidos
> (semanas 1-4)     (raíces)      (preparación inicial)
>
> CRECIMIENTO       NITRÓGENO     Purín de ortiga,
> (semanas 4-10)    (hojas/tallos) estiércol fermentado
>
> FLORACIÓN         POTASIO       Ceniza de madera,
> (semanas 10-14)   (flores/grano) cáscaras de plátano
>
> MADURACIÓN        NINGUNO       No fertilizar
> (semanas 14+)                   (favorece secado)
>
> ═══════════════════════════════════════════════════════════════
> ```

> [!success]- 💡 CULTIVO FRUGAL
>
> Si el suelo tiene algo de materia orgánica, el amaranto produce aceptablemente **sin fertilización adicional**.
>
> Ideal para suelos pobres o situaciones donde el compost es escaso.

---

### 6.4 Plagas y Enfermedades

> [!warning]- 🐛 PROBLEMAS FITOSANITARIOS (Expandir)
>
> **BUENAS NOTICIAS:** El amaranto tiene **muy pocas plagas**
>
> **PLAGAS OCASIONALES:**
>
> Plaga	Daño	Frecuencia	Control
> **Pulgones**	Colonias en brotes, hojas enrolladas	Baja	Agua jabonosa, ceniza
> **Gusanos cortadores**	Cortan plántulas al nivel del suelo	Baja-Media	Ceniza, collar de cartón
> **Barrenador del tallo**	Galerías en tallo, debilita planta	Rara	Eliminar plantas afectadas
> **Pájaros**	Comen semillas en madurez	Media	Espantapájaros, malla
> **Babosas**	Mordeduras en hojas bajas	Baja	Ceniza, trampas cerveza
>
> ```
> NIVEL DE SUSCEPTIBILIDAD COMPARADO
> ═══════════════════════════════════════════════════════════════
>
> CULTIVO    PLAGAS       ENFERMEDADES   FACILIDAD
> ─────────────────────────────────────────────────────────────
>
> AMARANTO   ██░░░░░░     ██░░░░░░░░     ★★★★★
>            Bajo         Bajo           MUY FÁCIL
>
> QUINUA     ████░░░░     █████░░░░░     ★★★☆☆
>            Medio        Medio-Alto     Moderado
>
> MAÍZ       ██████░░     ████░░░░░░     ★★★★☆
>            Alto         Medio          Fácil
>
> PAPA       ████████     ███████░░░     ★★☆☆☆
>            Muy alto     Alto           Difícil
>
> ═══════════════════════════════════════════════════════════════
>
> ✅ El amaranto es de los cultivos MÁS RESISTENTES
> Ideal para principiantes y situaciones difíciles
>
> ═══════════════════════════════════════════════════════════════
> ```

**ENFERMEDADES:**

Enfermedad	Síntomas	Condiciones	Control
**Damping-off**	Plántulas se caen y mueren	Exceso humedad, frío	Mejorar drenaje, no sobreriego
**Manchas foliares**	Manchas pardas en hojas	Humedad alta	Espaciar plantas, eliminar afectadas
**Pudrición del tallo**	Base del tallo blanda	Encharcamiento	Mejorar drenaje urgente

**CONTROL NATURAL:**

Preparado	Uso	Contra
Ceniza espolvoreada	Base de plantas	Babosas, hongos suelo
Agua jabonosa	Aspersión foliar	Pulgones
Infusión de ajo	Aspersión	Insectos en general
Collar de cartón	Alrededor del tallo	Gusanos cortadores

> [!success]- 💪 LA MEJOR DEFENSA
>
> **Planta sana en suelo sano = casi ningún problema**
>
> El amaranto es naturalmente resistente. Si sigues las prácticas básicas:
> - Buen drenaje
> - Espacio adecuado
> - Rotación de cultivos
>
> Raramente tendrás problemas.

---

## 🌾 7.0 COSECHA Y PROCESAMIENTO

### 7.1 Señales de Madurez

> [!note]- 📊 INDICADORES DE COSECHA (Expandir)
>
> **SEÑALES VISUALES:**
>
> Indicador	Descripción	Confiabilidad
> **Color de panoja**	Cambia de vivo a opaco/seco	★★★★★ Alta
> **Hojas inferiores**	Amarillas y cayendo	★★★★☆ Alta
> **Granos**	Duros al presionar con uña	★★★★★ Definitivo
> **Desgrane**	Granos caen al frotar suave	★★★★★ Definitivo
> **Tiempo**	140-180 días desde siembra	★★★☆☆ Variable
>
> ```
> EVOLUCIÓN DE LA PANOJA HACIA LA MADUREZ
> ═══════════════════════════════════════════════════════════════
>
> FLORACIÓN           GRANO LECHOSO           MADUREZ
> (semana 10-12)      (semana 12-14)         (semana 16-20)
> ──────────────      ──────────────          ──────────────
>
>  ╲│╱                    ╲│╱                    ╲│╱
>   │                      │                      │
>  ╱│╲                    ╱│╲                    ╱│╲
> ╱ │ ╲                  ╱ │ ╲                  ╱ │ ╲
>
> │▓▓│▓▓│              │▒▒│▒▒│                │░░│░░│
> │▓▓│▓▓│              │▒▒│▒▒│                │░░│░░│
> ╲▓│▓╱                ╲▒│▒╱                  ╲░│░╱
>  ╲│╱                  ╲│╱                    ╲│╱
>   ▼                    ▼                      ▼
>
> COLOR:               COLOR:                 COLOR:
> Rojo/púrpura         Menos brillante        Opaco, seco
> brillante            GRANO:                 GRANO:
> GRANO:               Duro, seco             En formación
> Blando, lechoso                            Cae al frotar
>
> ❌ NO cosechar       ⚠️ Muy temprano        ✅ COSECHAR
>
> ═══════════════════════════════════════════════════════════════
> ```

**PRUEBA DE MADUREZ:**

```
PRUEBA DEL GRANO
═══════════════════════════════════════════════════════════════

1. Tomar una panoja
    
2. Frotar suavemente entre las manos
    
┌─────────────┐
│      🤲     │
│   ░░░░░░░   │    Frotar
│   ░░●●●░░   │    entre las manos
│   ░░●●●░░   │
│      ▼      │    Granos caen
│    ●●●●●    │
└─────────────┘

3. Observar:

✅ MADURO:
   Granos se desprenden fácilmente
   Granos duros y brillantes
   Color uniforme (blanco, dorado o negro según variedad)

❌ INMADURO:
   Granos no se sueltan
   Granos blandos al presionar
   Color verdoso o desigual

4. Prueba del diente:

   ● → 🦷 → CRUJE = Maduro
               APLASTA = Inmaduro

═══════════════════════════════════════════════════════════════
```

---

### 7.2 Técnica de Cosecha

> [!example]- ⛏️ PROCEDIMIENTO DE COSECHA (Expandir)
>
> **DOS MÉTODOS DE COSECHA:**
>
> Método	Descripción	Ventaja	Desventaja
> **Corte de panoja**	Cortar solo las panojas	Secado más rápido	Más viajes al campo
> **Corte de planta**	Cortar planta completa	Menos trabajo	Secado más lento
>
> ```
> MÉTODO 1: CORTE DE PANOJA (Recomendado)
> ═══════════════════════════════════════════════════════════════
>
> PROCEDIMIENTO:
>
>  ╲│╱
>   │
>  ╱│╲
> ╱ │ ╲
>
> │░░│░░│ ← Panoja madura
> │░░│░░│
> ╲░│░╱
>  ╲│╱
>   │ ← CORTAR AQUÍ
> ═══╪═══ (15-20 cm debajo de panoja)
>   │
>   │ ← Tallo queda en campo
>   │
>
> HERRAMIENTA: Hoz, cuchillo o tijera
>
> HORA IDEAL: Mañana temprano (menos desgrane)
>
> RECIPIENTE: Costales, canastas, lonas (para recoger granos que caen)
>
> ═══════════════════════════════════════════════════════════════
>
> MÉTODO 2: CORTE DE PLANTA COMPLETA
> ═══════════════════════════════════════════════════════════════
>
>  ╲│╱
>   │
>  ╱│╲
> ╱ │ ╲
>
> │░░│░░│
> │░░│░░│
> ╲░│░╱
>  ╲│╱
>   │
>   │
>   │ ← CORTAR AQUÍ
> ═══╪═══ (10 cm del suelo)
>
> Formar "parvas" o gavillas para secar en campo
>
> ═══════════════════════════════════════════════════════════════
> ```

**SECADO POST-COSECHA:**

```
SECADO DE PANOJAS
═══════════════════════════════════════════════════════════════

OPCIÓN A: Secado en tendal

☀️☀️☀️☀️☀️☀️☀️☀️☀️

┌─────────────────────────────────────┐
│ ░░░░░░  ░░░░░░  ░░░░░░  ░░░░░░    │   Panojas extendidas
│ ░░░░░░  ░░░░░░  ░░░░░░  ░░░░░░    │   Capa única
└─────────────────────────────────────┘   Sobre plástico/lona

Voltear 1-2 veces al día
Cubrir por las noches
Duración: 5-10 días
```

───────────────────────────────────────────────────────────────

OPCIÓN B: Secado colgado

```
       ╔══════════════════════════╗
       ║                          ║
       ║   ░░░  ░░░  ░░░  ░░░    ║   Panojas colgadas
       ║    │    │    │    │     ║   Bajo techo
       ║   ░░░  ░░░  ░░░  ░░░    ║   Buena ventilación
       ║    │    │    │    │     ║
       ╚══════════════════════════╝

Duración: 7-14 días
Ideal en época de lluvias
```

═══════════════════════════════════════════════════════════════

SEÑAL DE SECADO COMPLETO:
• Tallo de panoja se quiebra (no se dobla)
• Granos suenan al agitar
• Granos duros al morder

═══════════════════════════════════════════════════════════════

---

### 7.3 Trilla y Limpieza

> [!important]- 🔨 PROCESAMIENTO POST-COSECHA (Expandir)
>
> **VENTAJA DEL AMARANTO:**
>
> > [!success]- ✅ TRILLA FÁCIL
> >
> > El amaranto es MÁS FÁCIL de trillar que la quinua:
> > - Granos se desprenden con facilidad
> > - No requiere golpes fuertes
> > - Menos daño al grano
>
> **MÉTODOS DE TRILLA:**
>
> ```
> TRILLA DEL AMARANTO
> ═══════════════════════════════════════════════════════════════
>
> MÉTODO 1: FROTADO MANUAL (Pequeñas cantidades)
> ─────────────────────────────────────────────
>
> ┌─────────────────┐
> │      🤲         │
> │   ░░░░░░░       │    Frotar panojas secas
> │   ░░●●●░░       │    entre las manos
> │   ░░●●●░░       │
> │      ▼          │    Granos caen
> │    ●●●●●        │
> └─────────────────┘
>
> Fácil, suave, sin herramientas
> Ideal para huerto familiar
> ```
>
> ───────────────────────────────────────────────────────────────
>
> MÉTODO 2: GOLPEO EN COSTAL (Cantidades medianas)
> ─────────────────────────────────────────────────
>
> ```
> ┌─────────────────────┐
> │   COSTAL            │
> │   ░░░░░░░░░░░       │    Panojas secas
> │   ░░░░░░░░░░░       │    dentro del costal
> │   ░░░░░░░░░░░       │
> └─────────────────────┘
>          │
>          ▼
>     ╔════════╗
>     ║ PALO   ║    Golpear suavemente
>     ╚════════╝    con palo o pisotear
>          │
>          ▼
> ●●●●●●●●●●●●●●●    Granos se separan
> ```
>
> ───────────────────────────────────────────────────────────────
>
> MÉTODO 3: PISOTEO (Cantidades grandes)
> ───────────────────────────────────────
>
> ```
> ┌───────────────────────────────────┐
> │   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │   Panojas sobre lona
> │   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │
> │        🦶    🦶    🦶            │   Caminar encima
> │   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │   o animales
> └───────────────────────────────────┘
>
> Tradicional, eficiente para grandes cantidades
> ```
>
> ═══════════════════════════════════════════════════════════════
> ```

**LIMPIEZA (VENTEO):**

```
VENTEO DEL AMARANTO
═══════════════════════════════════════════════════════════════

⚠️ CUIDADO: Los granos de amaranto son MUY PEQUEÑOS
El viento fuerte los puede volar

                    VIENTO SUAVE
                ═══════════════►

    Persona de pie
         │
         │  ← Bandeja con granos + paja
         │
    ┌────┴────┐
    │ ●●●●●●● │    Levantar bandeja
    │ ●●░░░●● │    30-40 cm de altura
    │ ●●●●●●● │    (NO muy alto)
    └─────────┘
         │
         │ Caída CORTA
         │
════════╧════════
         │
  ┌──────┴──────┐
  │             │
  ▼             ▼

GRANOS          PAJA
(pesados)       (liviana)
●●●●●●●         ░░░░░░░░░

ALTERNATIVA: Usar dos recipientes

┌───────┐          ┌───────┐
│●●░░●●│ ──────►   │●●●●●●│
│░░●●░░│   Verter  │●●●●●●│
└───────┘  suave   └───────┘
    │                   │
    ▼                   │
  Paja               Granos
  cae               quedan

═══════════════════════════════════════════════════════════════
```

**CERNIDO FINAL:**

Malla	Propósito
Gruesa (3-4 mm)	Elimina restos de panoja, piedras
Fina (1-2 mm)	Retiene granos, pasa polvo

> [!tip]- 💡 NO REQUIERE LAVADO
>
> A diferencia de la quinua, el amaranto **NO tiene saponinas**. Después de limpiar bien (sin paja ni polvo) está listo para:
> - Cocinar directamente
> - Tostar
> - Moler
>
> ¡Ahorra tiempo y agua!

> [!info]- 🖼️ IMAGEN 6 - Cosecha y Trilla
> ![](Pasted%20image%2020260113230350.png)

---

## 🍲 8.0 USOS MÚLTIPLES

### 8.1 El Grano: Preparaciones

> [!example]- 👨‍🍳 USOS ALIMENTICIOS DEL GRANO (Expandir)
>
> **PREPARACIONES PRINCIPALES:**
>
> Preparación	Método	Uso	Sabor
> **Cocido**	Hervir 20-25 min	Guarnición, sopas	Suave, ligeramente dulce
> **Pop/reventado**	Tostar en seco	Snack, barras	Crujiente, acaramelado
> **Harina**	Moler grano	Pan, coladas	Integración
> **Atole/colada**	Hervir harina	Bebida nutritiva	Cremoso
>
> ```
> RECETA: AMARANTO COCIDO BÁSICO
> ═══════════════════════════════════════════════════════════════
>
> INGREDIENTES:
> • 1 taza amaranto (lavado superficialmente)
> • 2.5-3 tazas agua
> • Sal al gusto
>
> PROCEDIMIENTO:
>
> ┌─────────────────┐
> │  ~~~~~~~~~~~~   │    1. Hervir agua con sal
> │  ~~~~~~~~~~~~   │
> │  🔥🔥🔥🔥🔥🔥🔥  │
> └─────────────────┘
>        │
>        ▼
> ┌─────────────────┐
> │  ●●●●●●●●●●●●●  │    2. Agregar amaranto
> │  ~~~~~~~~~~~~   │       Reducir fuego
> │  🔥░░░░░░░░░🔥  │
> └─────────────────┘
>        │
>        ▼
> ┌─────────────────┐
> │  ═════════════  │    3. Tapar
> │  ●●●●●●●●●●●●●  │       Cocinar 20-25 min
> │  ~~~~~~~~~~~~   │       Revolver ocasionalmente
> │  🔥░░░░░░░░░🔥  │
> └─────────────────┘
>        │
>        ▼
> ┌─────────────────┐
> │  ●●●●●●●●●●●●●  │    4. El grano absorbe toda el agua
> │  ●●●●●●●●●●●●●  │       Textura: algo gelatinosa
> │                 │       (diferente a quinua)
> └─────────────────┘
>
> TEXTURA FINAL: Más "pegajosa" que la quinua
>                Normal para el amaranto
>
> RINDE: ~3 tazas cocido
>
> ═══════════════════════════════════════════════════════════════
>
> RECETA: AMARANTO POP (Reventado)
> ═══════════════════════════════════════════════════════════════
>
> ¡Snack delicioso y crujiente!
>
> 1. Calentar sartén SECA a fuego alto
>
>    ┌─────────────────────┐
>    │                     │
>    │  🔥🔥🔥🔥🔥🔥🔥🔥🔥  │   Sartén muy caliente
>    └─────────────────────┘
>
> 2. Agregar UNA CUCHARADA de amaranto
>
>    ┌─────────────────────┐
>    │   ●●●●●●●●●●●      │   PEQUEÑA cantidad
>    │  🔥🔥🔥🔥🔥🔥🔥🔥🔥  │   (se quema si es mucho)
>    └─────────────────────┘
>
> 3. Agitar constantemente (5-10 segundos)
>
>    ┌─────────────────────┐
>    │   ○○○○○○○○○○○      │   Los granos "revientan"
>    │   ↻ MOVER ↻        │   como palomitas pequeñas
>    └─────────────────────┘
>
> 4. Retirar INMEDIATAMENTE cuando revienten
>    (se queman en segundos)
>
> 5. Repetir en pequeñas tandas
>
> USOS DEL AMARANTO POP:
> • Comer solo como snack
> • Mezclar con miel → barras energéticas ("alegría" mexicana)
> • Espolvorear sobre yogur, frutas
> • Decorar postres
> • Añadir a sopas como crujiente
>
> ═══════════════════════════════════════════════════════════════
> ```

**RECETA: BARRAS DE ALEGRÍA (Dulce tradicional):**

```
BARRAS DE AMARANTO CON MIEL
═══════════════════════════════════════════════════════════════

INGREDIENTES:
• 2 tazas amaranto pop (ya reventado)
• 1/2 taza miel de abeja o panela derretida
• Opcional: semillas, frutas secas

PROCEDIMIENTO:

1. Preparar amaranto pop
    
2. Calentar miel hasta que esté líquida
   ┌─────────────┐
   │ ~~~~miel    │
   │ 🔥 bajo 🔥 │ NO hervir
   └─────────────┘
    
3. Mezclar rápidamente
   ┌─────────────┐
   │ ○○○ + ~~~~  │
   │     ↻       │
   └─────────────┘
    
4. Verter en molde engrasado
   ┌─────────────────────┐
   │ ○○○○○○○○○○○○○○○○○○ │
   │ ○○○○○○○○○○○○○○○○○○ │ Presionar bien
   └─────────────────────┘
    
5. Dejar enfriar y cortar en barras
    
DURACIÓN: 2-3 semanas en lugar seco

═══════════════════════════════════════════════════════════════
```

---

### 8.2 Las Hojas: Verdura Nutritiva

> [!tip]- 🥬 HOJAS DE AMARANTO COMO ALIMENTO (Expandir)
>
> Las hojas de amaranto son **extremadamente nutritivas**:
>
> **VALOR NUTRICIONAL DE HOJAS (por 100g):**
>
> Nutriente	Hojas Amaranto	Espinaca	Acelga
> Proteína	3.5 g	2.9 g	1.8 g
> Hierro	2.3 mg	2.7 mg	1.8 mg
> Calcio	215 mg	99 mg	51 mg
> Vitamina A	5,800 IU	9,400 IU	6,100 IU
> Vitamina C	43 mg	28 mg	30 mg
>
> > [!success]- 💡 MÁS CALCIO QUE ESPINACA
> >
> > Las hojas de amaranto tienen **más del doble de calcio** que la espinaca. Excelente para niños, embarazadas y ancianos.
>
> **CUÁNDO Y CÓMO COSECHAR HOJAS:**
>
> ```
> COSECHA DE HOJAS
> ═══════════════════════════════════════════════════════════════
>
> MEJOR MOMENTO: Antes de la floración
>                Plantas de 30-60 cm de altura
>                Hojas tiernas y grandes
>
> MÉTODO 1: Plantas del raleo
> ────────────────────────────
>
> ╱╲╱╲╱╲╱╲╱╲╱╲         ╱╲      ╱╲      ╱╲
> ││││││││││││   →    ││      ││      ││
>
> Plantas muy juntas    Plantas raleadas
>                       ↓
>                 Las arrancadas
>                 = verdura excelente
>
> MÉTODO 2: Cosecha de hojas laterales
> ──────────────────────────────────────
>
>      ╱╲╱╲
>     │    │
>  ◇──┤    ├──◇  ← Cosechar hojas laterales
>     │    │       Dejar crecer el centro
>  ◇──┤    ├──◇
>     │    │
>
> La planta sigue creciendo para grano
> Cosechas múltiples de hojas posibles
>
> ═══════════════════════════════════════════════════════════════
>
> PREPARACIÓN DE HOJAS:
>
> • Lavar bien (pueden tener tierra)
> • Cocinar como espinaca
> • Saltear con ajo y cebolla
> • Añadir a sopas
> • Mezclar con huevos revueltos
>
> SABOR: Suave, ligeramente terroso
>        Más suave que espinaca
>        Muy aceptable para niños
>
> ═══════════════════════════════════════════════════════════════
> ```

---

### 8.3 El Sangorache: Colorante y Bebida

> [!note]- 🎨 USOS TRADICIONALES DEL SANGORACHE (Expandir)
>
> Las variedades rojas/púrpuras tienen usos especiales en Ecuador:
>
> **AGUA DE SANGORACHE/ATACO:**
>
> ```
> RECETA: AGUA DE ATACO
> ═══════════════════════════════════════════════════════════════
>
> INGREDIENTES:
> • 2-3 panojas frescas o secas de sangorache/ataco
> • 2 litros de agua
> • Panela o azúcar al gusto
> • Canela, clavo de olor (opcional)
>
> PROCEDIMIENTO:
>
> ┌─────────────────────────────┐
> │   ░░░░░░░░   +   ~~~~~~~~  │   Panojas + agua
> │   (panojas)      (agua)    │
> └─────────────────────────────┘
>            │
>            ▼
> ┌─────────────────────────────┐
> │   ════════════════════     │   Hervir 10-15 minutos
> │   ~~~~~~~~~~~~~~~~~~~~~~~~  │   El agua se vuelve
> │   🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥  │   PÚRPURA intenso
> └─────────────────────────────┘
>            │
>            ▼
> ┌─────────────────────────────┐
> │   ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓   │   Colar
> │   (agua púrpura)            │   Endulzar
> └─────────────────────────────┘   Enfriar
>            │
>            ▼
> ┌─────────────────────────────┐
> │   🥤 AGUA DE ATACO 🥤       │   Servir fría
> │   Refrescante               │   Color hermoso
> │   Digestiva                 │   
> └─────────────────────────────┘
> ```
>
> ═══════════════════════════════════════════════════════════════
> ```

**COLADA MORADA (Día de Difuntos):**

```
INGREDIENTES TRADICIONALES
═══════════════════════════════════════════════════════════════

BASE:
┌─────────────────────────────────────────────────────────────┐
│ 🌾 Harina de maíz negro                                     │
│ 🌺 SANGORACHE (da el color púrpura característico)          │
│ 🫐 Mora, mortiño                                            │
│ 🍓 Frutilla                                                 │
│ 🍊 Naranjilla, babaco                                       │
│ 🍍 Piña                                                     │
│ 🌿 Hierbas: arrayán, hierba luisa, cedrón                  │
│ 🍯 Panela                                                   │
│ 🎄 Especias: canela, clavo, pimienta dulce                  │
└─────────────────────────────────────────────────────────────┘

El SANGORACHE es lo que da el color púrpura profundo
característico de la colada morada

Sin sangorache, la colada no tiene el color tradicional

═══════════════════════════════════════════════════════════════
```

**COMO COLORANTE NATURAL:**

Uso	Método	Resultado
Arroz morado	Hervir arroz en agua de sangorache	Arroz de color púrpura
Teñir textiles	Hervir lana en agua concentrada	Tintes rosados/púrpuras
Repostería	Usar agua de sangorache	Colores naturales
Decoración	Panojas secas	Arreglos florales

> [!tip]- 💡 COLORANTE SIN QUÍMICOS
>
> En un mundo post-colapso sin colorantes artificiales, el sangorache ofrece:
> - Color púrpura/rosado natural
> - Seguro para consumo
> - Fácil de producir
> - Tradición cultural

> [!info]- 🖼️ IMAGEN 7 - Usos Múltiples del Amaranto
> ![](Pasted%20image%2020260113230622.png)

---

## 🧘 9.0 EL FACTOR HUMANO

### 9.1 Manejo de Expectativas

> [!quote]- 💭 PARA EL CULTIVADOR DE AMARANTO
>
> *"El amaranto es el cultivo del principiante y del sabio. El principiante lo elige porque es fácil; el sabio porque sabe que la facilidad es una forma de sabiduría. No todos los tesoros requieren sudor. A veces, la naturaleza nos regala plantas generosas que piden poco y dan mucho. El amaranto es uno de esos regalos. Acéptalo con humildad y gratitud."*

### 9.2 Por Qué Empezar con Amaranto

> [!success]- 🌱 IDEAL PARA PRINCIPIANTES (Expandir)
>
> **RAZONES PARA ELEGIR AMARANTO COMO PRIMER CULTIVO DE GRANO:**
>
> Ventaja	Explicación
> **Siembra simple**	Tolera errores de profundidad
> **Germinación rápida**	Ver resultados en 5-8 días (motivador)
> **Pocas plagas**	Menos frustración
> **Flexible en suelo**	Funciona en suelos pobres
> **Visual**	Plantas hermosas (recompensa estética)
> **Sin lavado**	Procesamiento más fácil que quinua
> **Múltiples cosechas**	Hojas durante crecimiento + grano al final
> **Ciclo más corto**	Resultados en 4-5 meses
>
> **PROGRESIÓN RECOMENDADA:**
>
> ```
> RUTA DEL PRINCIPIANTE EN GRANOS ANDINOS
> ═══════════════════════════════════════════════════════════════
>
> AÑO 1: AMARANTO
> ══════════
> • Cultivo más fácil
> • Aprender lo básico
> • Ganar confianza
>     │
>     ▼
> AÑO 2: AMARANTO + QUINUA
> ════════════════════
> • Continuar con amaranto (ya dominas)
> • Añadir quinua (desafío moderado)
> • Aprender lavado de saponinas
>     │
>     ▼
> AÑO 3: AMARANTO + QUINUA + CHOCHO
> ══════════════════════════════
> • Añadir chocho (más exigente)
> • Aprender desamargado
> • Sistema completo de rotación
>     │
>     ▼
> AÑO 4+: SISTEMA CHAKRA COMPLETO
> ══════════════════════════
> • Policultivo integrado
> • Máxima diversidad
> • Autosuficiencia en granos
>
> ═══════════════════════════════════════════════════════════════
> ```

> [!info]- 🖼️ IMAGEN 8 - Comparación Amaranto vs Quinua
> ![](Pasted%20image%2020260113231047.png)

### 9.3 Resolución de Problemas Comunes

> [!tip]- 🔧 SI ALGO SALE MAL (Expandir)
>
> **PROBLEMAS Y SOLUCIONES:**
>
> Problema	Causa Probable	Solución
> No germina	Muy profundo, suelo seco	Resiembra superficial, regar
> Plántulas débiles	Competencia, suelo pobre	Ralear, fertilizar
> Plantas muy altas, se caen	Falta aporque, viento	Aporcar, tutorar si necesario
> Pocas hojas	Suelo muy pobre	Aplicar compost, purín
> Panoja pequeña	Sequía en floración	Riego oportuno
> Granos no llenan	Cosecha muy temprana	Esperar más tiempo
> Pájaros comen granos	Madurez sin protección	Espantapájaros, malla, cosecha temprana
> Granos se pudren	Lluvia en madurez	Cosechar antes, secar bajo techo
>
> > [!info] 🕊️ MENSAJE DE ALIENTO
> >
> > *El amaranto perdona muchos errores. Es la planta de la paciencia, no de la perfección.*
> >
> > - ¿Sembraste muy profundo? Algunas plantas saldrán igual.
> > - ¿Olvidaste regar? Recuperará cuando llueva.
> > - ¿No aporcaste? La planta sobrevivirá.
> >
> > *El amaranto quiere vivir. Déjalo, y te sorprenderá con su generosidad.*

---

## 🔗 10.0 CONEXIONES Y NAVEGACIÓN

### 10.1 Glosario de Términos

Término	Definición
**Panoja**	Inflorescencia del amaranto, colgante en A. caudatus
**Glomérulo**	Grupo denso de flores/granos en la panoja
**Raleo**	Eliminación de plantas excesivas
**Aporque**	Arrimar tierra al tallo
**Venteo**	Limpiar granos con viento
**Amaranto pop**	Grano reventado por calor seco
**Sangorache**	Variedad roja ecuatoriana de A. caudatus
**Ataco**	Nombre quichua para amaranto de color
**Betalaínas**	Pigmentos que dan color rojo/púrpura
**Alegría**	Dulce tradicional mexicano de amaranto pop

### 10.2 Navegación Rápida

> [!info]- 🧭 MAPA DE NAVEGACIÓN
>
> **VOLVER A:**
> - [[PC-4.6 Granos Andinos]] ← Protocolo del capítulo
> - [[Índice-Proyecto-Cassandra]] ← Índice general
>
> **NOTAS RELACIONADAS:**
> - [[NPE-4.6.1 Cultivo de Quinua]] ← Grano complementario
> - [[NPE-4.6.3 Cultivo y Desamargado de Chocho-Tarwi]] → Siguiente grano
>
> **PROCESAMIENTO:**
> - [[NTA-4.6.4 Procesamiento Post-Cosecha de Granos Andinos]]
>
> **SISTEMA INTEGRADO:**
> - [[NTA-4.6.7 El Sistema de Chakra Andina]]

---

> [!quote]- 🕊️ NOTA DE ESPERANZA FINAL
>
> *"El amaranto fue la semilla de la resistencia. Cuando los conquistadores cortaban las manos de quien lo cultivara, el pueblo lo sembró en secreto. Cuando lo llamaron 'hierba del demonio', las abuelas lo guardaron como tesoro. Cuando el mundo moderno lo olvidó, los científicos lo redescubrieron como 'superalimento'.*
>
> *Hoy, tú tienes en tus manos esa misma semilla que sobrevivió a la persecución, al olvido, al desprecio. Una semilla que nunca dejó de germinar, nunca dejó de alimentar, nunca dejó de ser hermosa.*
>
> *Cuando siembres amaranto, no siembras solo un grano. Siembras la memoria de un pueblo que nunca se rindió. Y cada panoja roja que florezca en tu huerto es una bandera de victoria silenciosa contra todos los que intentaron borrarla.*
>
> *Cuídala bien. Ella cuidará de ti."*

---

**FIN DE NPE-4.6.2**