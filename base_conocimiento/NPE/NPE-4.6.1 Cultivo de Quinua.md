---

id: NPE-4.6.1
capitulo: "Capítulo 4-A: Cultivos Autóctonos Andinos"
seccion: 4.6 - Granos Andinos
tipo: Nota de Procedimiento Específico
subtitulo: El Grano de Oro de los Incas - Proteína Completa para la Soberanía Alimentaria
version: 3.0-Piedra_Rosetta
estado: Validado
prioridad: CRÍTICA
tags:
  - proyecto-cassandra
  - granos-andinos
  - quinua
  - chenopodium-quinoa
  - proteina-completa
  - pseudocereal
  - cultivo-sierra
  - seguridad-alimentaria
  - nivel-intermedio
  - saponinas
alias:
  - Quinua
  - Quinoa
  - Quínoa
  - Kinwa
  - Grano de Oro
  - Chenopodium quinoa
fecha_creacion: 2026-01-13
fecha_modificacion: 2026-01-13
conexiones_principales:
  - "[[PC-4.6 Granos Andinos]]"
  - "[[NTA-4.6.4 Procesamiento Post-Cosecha de Granos Andinos]]"
  - "[[NPE-4.6.2 Cultivo de Amaranto-Kiwicha]]"
  - "[[NPE-4.6.3 Cultivo y Desamargado de Chocho-Tarwi]]"
  - "[[NTA-4.6.7 El Sistema de Chakra Andina]]"
  - "[[PC-3.1 Construcción de Bancales Elevados]]"
prerequisitos:
  - "[[PC-4.6 Granos Andinos]]"
  - "[[PC-3.2 Diseño del Huerto y Planificación de la Rotación]]"
  - "[[PC-2.3 Producción de Compost Casero]]"
  - "[[CON-02 Ciclos Lunares y Siembra]]"
bibliografia_primaria:
  - "Mujica, A. et al. (2001). Quinua: Ancestral Cultivo Andino. FAO."
  - Jacobsen, S.E. (2003). The Worldwide Potential for Quinoa. Food Reviews International.
  - Tapia, M. (1979). Historia y distribución geográfica de la quinua. FAO.
  - Gandarillas, H. (1979). Genética y origen de la quinua. IBTA.
  - Repo-Carrasco, R. (1992). Cultivos Andinos y la Alimentación Infantil. CCTA.
  - INIAP Ecuador (2009). Variedades de Quinua para la Sierra Ecuatoriana.
  - Conocimiento tradicional de agricultores de Chimborazo, Cotopaxi, Imbabura

bibliografia_detectada:
---

# 🌾 NPE-4.6.1: CULTIVO DE QUINUA (Chenopodium quinoa)

> [!quote] 📜 EL EPÍGRAFE DEL SOBREVIVIENTE
> *"Mama Quinua fue el regalo de los Apus a los pueblos de las alturas. Donde el maíz no crece y el trigo se hiela, ella prospera. Los conquistadores la llamaron 'comida de indios' y la prohibieron, pero los abuelos la sembraron en secreto, de noche, en las quebradas donde nadie vigilaba. Hoy, cuando el mundo busca el alimento perfecto, encuentra que siempre estuvo aquí, guardado por quienes nunca dejaron de creer en ella."*
> — Tradición oral de Chimborazo

---
## 📑 Contenido de Esta Nota

```toc
```
---
## 🧭 1.0 PORTAL DE NAVEGACIÓN Y PROPÓSITO

### 1.1 El Mandato de Supervivencia

**¿Por qué la quinua es EL cultivo más importante para la supervivencia andina?**

La quinua es el único alimento vegetal que contiene **todos los aminoácidos esenciales** en proporciones balanceadas, comparable a la proteína de la leche materna. En un escenario post-colapso:

> [!success] 🎯 LO QUE LA QUINUA OFRECE
> 
> | Característica | Valor para Supervivencia |
> |----------------|--------------------------|
> | **Proteína completa** | Reemplaza carne/huevos en nutrición |
> | **Resistencia extrema** | Soporta heladas, sequía, suelos pobres |
> | **Adaptabilidad** | Crece de 0 a 4,000 msnm |
> | **Almacenamiento** | Dura 2+ años seco |
> | **Rendimiento** | 1-3 kg por metro cuadrado |
> | **Semilla pequeña** | Fácil de transportar/esconder |
> | **Autopolinización** | No depende de insectos |
> | **Hojas comestibles** | Alimento antes de la cosecha |
> | **Sin gluten** | Apto para celíacos |

> [!danger] ⚠️ ADVERTENCIA CRÍTICA
> **La quinua cruda contiene SAPONINAS que son tóxicas**
> 
> - Causan irritación digestiva severa
> - Dan sabor extremadamente amargo
> - SIEMPRE lavar antes de consumir
> - El lavado es OBLIGATORIO, no opcional

**OBJETIVO DE ESTA NOTA:**

Dominar el ciclo completo del cultivo de quinua, desde la selección de variedades hasta el procesamiento post-cosecha, permitiendo producir proteína completa de alta calidad sin dependencia de insumos externos.

---

### 1.2 Mapa del Ecosistema

> [!note]- 🗺️ DIAGRAMA DE NAVEGACIÓN (Expandir)
> 
> ```mermaid
> graph TB
>     subgraph FUNDAMENTOS
>         A[Biología de la Quinua] --> B[Variedades Ecuatorianas]
>         B --> C[Requerimientos Climáticos]
>     end
>     
>     subgraph ESTABLECIMIENTO
>         D[Preparación del Terreno] --> E[Métodos de Siembra]
>         E --> F[Densidad y Espaciamiento]
>     end
>     
>     subgraph MANEJO
>         G[Raleo y Aporque] --> H[Riego y Fertilización]
>         H --> I[Plagas y Enfermedades]
>     end
>     
>     subgraph COSECHA
>         J[Señales de Madurez] --> K[Corte y Secado]
>         K --> L[Trilla y Limpieza]
>         L --> M[Lavado de Saponinas]
>         M --> N[Almacenamiento]
>     end
>     
>     C --> D
>     F --> G
>     I --> J
>     
>     style A fill:#FFD700
>     style N fill:#90EE90
> ```

---

### 1.3 Prerrequisitos

| Concepto | Vínculo | Importancia |
|----------|---------|-------------|
| Granos Andinos (visión general) | [[PC-4.6 Granos Andinos]] | Fundamental |
| Preparación de suelos | [[PC-3.1 Construcción de Bancales]] | Fundamental |
| Rotación de cultivos | [[PC-3.2 Diseño del Huerto]] | Crítico |
| Producción de compost | [[PC-2.3 Producción de Compost]] | Importante |
| Calendario lunar | [[CON-02 Ciclos Lunares]] | Recomendado |

---

### 1.4 Ficha de Identificación Rápida

> [!tip]- 🆔 PERFIL DE LA QUINUA (Expandir)
> 
> ```
> ╔══════════════════════════════════════════════════════════════╗
> ║              QUINUA - FICHA DE IDENTIFICACIÓN                ║
> ╠══════════════════════════════════════════════════════════════╣
> ║                                                              ║
> ║  NOMBRE CIENTÍFICO: Chenopodium quinoa Willd.               ║
> ║  FAMILIA: Amaranthaceae (antes Chenopodiaceae)              ║
> ║  TIPO: Pseudocereal (semilla, no pasto)                     ║
> ║                                                              ║
> ║  NOMBRES COMUNES:                                            ║
> ║  • Ecuador/Perú: Quinua, Quinoa                             ║
> ║  • Bolivia: Quinua, Jupha                                   ║
> ║  • Quechua: Kinwa, Kinúa                                    ║
> ║  • Aymara: Jupha, Jiura                                     ║
> ║                                                              ║
> ╠══════════════════════════════════════════════════════════════╣
> ║  CARACTERÍSTICAS DE LA PLANTA:                               ║
> ║                                                              ║
> ║  ALTURA:           0.5 - 2.5 metros (según variedad)        ║
> ║  TALLO:            Erecto, cilíndrico, ramificado           ║
> ║  HOJAS:            Romboidales, alternas, dentadas          ║
> ║  INFLORESCENCIA:   Panoja (glomérulos en racimos)           ║
> ║  SEMILLA:          Disco lenticular, 1.5-2.5 mm             ║
> ║  COLORES SEMILLA:  Blanco, crema, amarillo, rojo, negro     ║
> ║  RAÍZ:             Pivotante, profunda (hasta 1.5 m)        ║
> ║                                                              ║
> ╠══════════════════════════════════════════════════════════════╣
> ║  CICLO DE CULTIVO:                                           ║
> ║                                                              ║
> ║  DURACIÓN:         150-240 días (según variedad y altitud)  ║
> ║  SIEMBRA:          Septiembre-Diciembre (sierra Ecuador)    ║
> ║  COSECHA:          Abril-Julio                              ║
> ║  TIPO:             Anual                                    ║
> ║                                                              ║
> ╠══════════════════════════════════════════════════════════════╣
> ║  VALOR NUTRICIONAL (por 100g grano seco):                   ║
> ║                                                              ║
> ║  PROTEÍNA:         14-16 g (COMPLETA - todos aminoácidos)   ║
> ║  CARBOHIDRATOS:    64 g                                     ║
> ║  GRASA:            6 g                                      ║
> ║  FIBRA:            7 g                                      ║
> ║  HIERRO:           4.6 mg                                   ║
> ║  CALCIO:           47 mg                                    ║
> ║  CALORÍAS:         368 kcal                                 ║
> ║                                                              ║
> ╠══════════════════════════════════════════════════════════════╣
> ║  ⚠️ ANTINUTRIENTES:                                          ║
> ║                                                              ║
> ║  SAPONINAS:        0.1-3% según variedad                    ║
> ║                    REQUIERE LAVADO OBLIGATORIO              ║
> ║                                                              ║
> ╚══════════════════════════════════════════════════════════════╝
> ```

> [!abstract]- 🖼️ Imagen 1: Anatomía Completa de la Planta de Quinua
> 
>![](Pasted%20image%2020260113215658.png)
---

## 🧠 2.0 FUNDAMENTO CIENTÍFICO

### 2.1 Biología y Morfología

> [!abstract]- 🔬 ANATOMÍA DE LA PLANTA DE QUINUA (Expandir)
> 
> ```
> ESTRUCTURA COMPLETA DE LA PLANTA DE QUINUA
> ═══════════════════════════════════════════════════════════════
> 
>                         PANOJA
>                    (inflorescencia)
>                         │
>                    ┌────┴────┐
>                   ╱╲╱╲╱╲╱╲╱╲╱╲         Tipos de panoja:
>                  ╱ ○○○○○○○○○ ╲        • Glomerulada (compacta)
>                 │ ○○○○○○○○○○○ │       • Amarantiforme (laxa)
>                 │ ○○○○○○○○○○○ │       • Intermedia
>                  ╲ ○○○○○○○○○ ╱
>                   ╲╱╲╱╲╱╲╱╲╱╱
>                    └────┬────┘
>                         │
>                    TALLO PRINCIPAL ─────── Altura: 0.5-2.5 m
>                    (verde, rojo o           Estrías longitudinales
>                     púrpura)                Puede ramificar
>                         │
>              ┌──────────┼──────────┐
>              │          │          │
>          ◇───┤      ◇───┤      ◇───┤ ─── HOJAS
>          │   │      │   │      │   │     Romboidales
>          │   │      │   │      │   │     Alternas
>              │          │          │     Dentadas
>              │          │          │     COMESTIBLES
>              │          │          │
>          ◇───┤      ◇───┤      ◇───┤
>          │   │      │   │      │   │
>              │          │          │
>              └──────────┼──────────┘
>                         │
>              ═══════════╪═══════════
>                   NIVEL DEL SUELO
>              ═══════════╪═══════════
>                         │
>                    ┌────┴────┐
>                    │  RAÍZ   │
>                    │PIVOTANTE│ ─────── Profundidad: 0.5-1.5 m
>                    │    │    │         Permite resistir sequía
>                    │    │    │         Ancla planta alta
>                    │    ▼    │
>                    └─────────┘
> 
> ═══════════════════════════════════════════════════════════════
> 
> DETALLE DEL GRANO DE QUINUA:
> 
>         ┌─────────────────────────┐
>         │      PERICARPIO         │ ← Cáscara externa
>         │   (contiene saponinas)  │   SE ELIMINA CON LAVADO
>         ├─────────────────────────┤
>         │      EPISPERMA          │ ← Capa protectora
>         │                         │
>         ├─────────────────────────┤
>         │      ENDOSPERMA         │ ← Almidón
>         │   (almidón, carbos)     │   ENERGÍA
>         │                         │
>         ├─────────────────────────┤
>         │      EMBRIÓN            │ ← Proteína concentrada
>         │   (anillo externo)      │   AMINOÁCIDOS
>         │   ◯◯◯◯◯◯◯◯◯            │   30% del grano
>         └─────────────────────────┘
> 
>         Diámetro: 1.5-2.5 mm
>         Peso 1000 granos: 2-4 g
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **FASES FENOLÓGICAS:**
> 
> | Fase | Días (aprox.) | Descripción | Necesidades |
> |------|---------------|-------------|-------------|
> | Emergencia | 0-10 | Cotiledones emergen | Humedad constante |
> | 2 hojas verdaderas | 10-20 | Primeras hojas | Humedad, luz |
> | 4 hojas | 20-35 | Raleo si es necesario | Inicio deshierbe |
> | Ramificación | 35-50 | Tallos secundarios | Primer aporque |
> | Panojamiento | 50-70 | Aparece inflorescencia | Agua, nutrientes |
> | Floración | 70-100 | Flores abiertas | Crítico: no estrés |
> | Grano lechoso | 100-130 | Grano blando, líquido | Vigilar plagas |
> | Grano pastoso | 130-160 | Grano firme, húmedo | Reducir riego |
> | Madurez fisiológica | 160-200 | Grano duro, seco | Preparar cosecha |
> | Madurez de cosecha | 180-240 | <14% humedad | COSECHAR |

> [!abstract]- 🖼️ Imagen 2: Fases Fenológicas de la Quinua
> 
>![](Pasted%20image%2020260113220115.png)
---

### 2.2 Adaptaciones a Condiciones Extremas

> [!example]- 🏔️ ¿POR QUÉ LA QUINUA SOBREVIVE DONDE OTROS FALLAN? (Expandir)
> 
> La quinua desarrolló adaptaciones únicas durante 7,000 años de domesticación en los Andes:
> 
> **RESISTENCIA A HELADAS:**
> 
> | Mecanismo | Explicación | Límite |
> |-----------|-------------|--------|
> | Acumulación de solutos | Baja el punto de congelación celular | -4°C sin daño |
> | Hojas pequeñas en altura | Menos superficie expuesta | -8°C (variedades altura) |
> | Recuperación post-helada | Rebrota de nudos inferiores | Dependiendo de etapa |
> 
> ```
> TOLERANCIA A HELADAS POR ETAPA
> ═══════════════════════════════════════════════════════════════
> 
> ETAPA               TOLERANCIA    DAÑO SI SE EXCEDE
> ───────────────────────────────────────────────────────────────
> Emergencia          -2°C          Muerte de plántulas
> Vegetativo          -4°C          Quema de hojas, recupera
> Ramificación        -4°C          Daño a brotes, rebrota
> Panojamiento        -2°C          ⚠️ CRÍTICO - daño a panoja
> Floración           -1°C          ⚠️ MUY CRÍTICO - esterilidad
> Grano lechoso       -2°C          Granos vanos
> Madurez             -4°C          Poco efecto
> ───────────────────────────────────────────────────────────────
> 
> ⚠️ PERÍODO CRÍTICO: Floración - Evitar heladas a toda costa
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **RESISTENCIA A SEQUÍA:**
> 
> | Mecanismo | Función |
> |-----------|---------|
> | Raíz pivotante profunda | Alcanza agua a 1.5 m de profundidad |
> | Hojas con oxalatos de calcio | Cristales reflejan luz, reducen evaporación |
> | Estomas sensibles | Cierran rápidamente ante estrés |
> | Vesículas en hojas | Almacenan agua de emergencia |
> | Ciclo ajustable | Acorta ciclo en sequía |
> 
> **TOLERANCIA A SALINIDAD:**
> 
> La quinua tolera suelos con hasta 40 mS/cm de conductividad eléctrica (la mayoría de cultivos mueren sobre 4 mS/cm). Algunas variedades crecen incluso en bordes de salares.
> 
> **TOLERANCIA A SUELOS POBRES:**
> 
> - Crece con pH de 4.5 a 9.0
> - Tolera suelos con baja fertilidad
> - No requiere fertilización química

---

## 🌈 3.0 VARIEDADES DE QUINUA

### 3.1 Clasificación por Ecotipo

> [!tip]- 📊 TIPOS DE QUINUA SEGÚN ZONA DE ORIGEN (Expandir)
> 
> **CLASIFICACIÓN POR ECOTIPO:**
> 
> ```
> ECOTIPOS DE QUINUA Y SU DISTRIBUCIÓN
> ═══════════════════════════════════════════════════════════════
> 
> METROS
> ──────
> 4,500 ┤
>       │                    ████████████
> 4,000 ┤                    ████ SALARES ████
>       │                    ████ (Bolivia) ████
> 3,800 ┤               █████████████████████████
>       │               ████ ALTIPLANO ██████████
> 3,500 ┤          ██████████████████████████████████
>       │          ██████████████████████████████████
> 3,000 ┤     █████████████████████████████████████████████
>       │     ████████ VALLES INTERANDINOS ████████████████
> 2,500 ┤████████████████████████████████████████████████████████
>       │████████████████████████████████████████████████████████
> 2,000 ┤     ████████████████████████████████████████████
>       │          ██████████████████████████████████
> 1,500 ┤               █████████████████████████
>       │                    ████████████
> 1,000 ┤                         ████
>       │                    ████ COSTA ████
> 500   ┤                    ████ (Chile) ████
>       │
> ──────┴────────────────────────────────────────────────────────
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> | Ecotipo | Altitud | Características | Variedades Ejemplo |
> |---------|---------|-----------------|-------------------|
> | **Valles** | 2,000-3,500 m | Plantas altas, granos grandes, menos saponinas | Tunkahuan, INIAP Pata de Venado |
> | **Altiplano** | 3,500-4,000 m | Ciclo corto, resistencia heladas | Real, Sajama |
> | **Salares** | 3,600-4,200 m | Máxima resistencia, granos grandes | Real de Bolivia |
> | **Costa** | 0-1,000 m | Ciclo corto, sensible a fotoperiodo | Nuevas variedades |
> | **Yungas** | 1,500-2,500 m | Adaptado a humedad | Menos comunes |

---

### 3.2 Variedades para Ecuador

> [!important]- 🇪🇨 VARIEDADES ECUATORIANAS RECOMENDADAS (Expandir)
> 
> **VARIEDADES INIAP (Probadas y recomendadas):**
> 
> | Variedad | Altitud (msnm) | Ciclo (días) | Grano | Saponinas | Rendimiento |
> |----------|----------------|--------------|-------|-----------|-------------|
> | **INIAP Tunkahuan** | 2,400-3,200 | 150-170 | Blanco, grande | Bajo (dulce) | 2.0-2.5 t/ha |
> | **INIAP Pata de Venado** | 2,800-3,600 | 160-180 | Blanco, mediano | Bajo | 1.8-2.2 t/ha |
> | **INIAP Ingapirca** | 3,000-3,600 | 170-190 | Blanco, mediano | Medio | 1.5-2.0 t/ha |
> | **INIAP Cochasquí** | 2,600-3,200 | 140-160 | Crema, pequeño | Bajo | 1.5-1.8 t/ha |
> 
> **VARIEDADES TRADICIONALES (Locales):**
> 
> | Nombre Local | Zona | Características | Notas |
> |--------------|------|-----------------|-------|
> | Chaucha | Chimborazo | Precoz, grano pequeño | Ciclo corto |
> | Quinua Negra | Cotopaxi | Grano oscuro, alta proteína | Muy nutritiva |
> | Quinua Roja | Imbabura | Grano rojizo, saponinas altas | Buen sabor lavada |
> | Amarilla | Bolívar | Grano amarillento | Tradicional |
> | Blanca de Julio | Carchi | Cosecha en julio | Ciclo largo |
> 
> ```
> COMPARACIÓN VISUAL DE VARIEDADES
> ═══════════════════════════════════════════════════════════════
> 
>   TUNKAHUAN     PATA DE VENADO    NEGRA        ROJA
>   ══════════    ══════════════    ═════        ════
> 
>   ○○○○○○        ○○○○○○            ●●●●●●       ◐◐◐◐◐◐
>   ○○○○○○        ○○○○○○            ●●●●●●       ◐◐◐◐◐◐
>   ○○○○○○        ○○○○○○            ●●●●●●       ◐◐◐◐◐◐
>   
>   Grano:        Grano:            Grano:       Grano:
>   Blanco        Blanco            Negro        Rojo
>   Grande        Mediano           Mediano      Mediano
>   (2.2 mm)      (2.0 mm)          (1.8 mm)     (2.0 mm)
>   
>   Saponinas:    Saponinas:        Saponinas:   Saponinas:
>   Bajo          Bajo              Alto         Alto
>   
>   Altitud:      Altitud:          Altitud:     Altitud:
>   2400-3200m    2800-3600m        2800-3500m   2500-3200m
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **RECOMENDACIONES POR ZONA:**
> 
> | Provincia | Altitud Típica | Variedades Recomendadas | Época Siembra |
> |-----------|----------------|-------------------------|---------------|
> | Carchi | 2,800-3,200 | Tunkahuan, Pata de Venado | Oct-Nov |
> | Imbabura | 2,200-2,800 | Tunkahuan, Cochasquí | Sep-Nov |
> | Pichincha | 2,400-3,000 | Tunkahuan, Ingapirca | Oct-Nov |
> | Cotopaxi | 2,800-3,600 | Pata de Venado, Ingapirca | Oct-Dic |
> | Tungurahua | 2,500-3,200 | Tunkahuan, locales | Oct-Nov |
> | Chimborazo | 2,800-3,800 | Pata de Venado, Chaucha | Oct-Dic |
> | Bolívar | 2,500-3,000 | Tunkahuan, Amarilla local | Oct-Nov |
> | Cañar | 2,500-3,200 | Tunkahuan, Ingapirca | Oct-Dic |
> | Azuay | 2,400-3,000 | Tunkahuan, Cochasquí | Sep-Nov |
> | Loja | 2,000-2,800 | Cochasquí, Tunkahuan | Oct-Nov |
> 
> > [!success] 💡 RECOMENDACIÓN POST-COLAPSO
> > 
> > **Para principiantes:** Comenzar con **INIAP Tunkahuan**
> > - Más versátil (amplio rango de altitud)
> > - Bajo en saponinas (menos lavado)
> > - Grano grande (fácil de cosechar)
> > - Buen rendimiento
> > 
> > **Para alturas extremas (>3,400m):** **INIAP Pata de Venado**
> > - Mayor tolerancia a heladas
> > - Adaptada a condiciones duras
> > 
> > **Siempre mantener 2-3 variedades** diferentes como respaldo.

> [!abstract]- 🖼️ Imagen 3: Variedades de Quinua por Color
> 
>![](Pasted%20image%2020260113215926.png)
---

## 🌍 4.0 PREPARACIÓN DEL TERRENO Y REQUERIMIENTOS

### 4.1 Requerimientos Agroecológicos

> [!example]- 🌡️ CONDICIONES ÓPTIMAS DE CULTIVO (Expandir)
> 
> **CLIMA:**
> 
> | Factor | Óptimo | Tolerable | Crítico |
> |--------|--------|-----------|---------|
> | **Altitud** | 2,500-3,500 msnm | 1,500-4,000 msnm | <1,000 o >4,200 |
> | **Temperatura media** | 10-18°C | 5-25°C | <-4°C o >35°C |
> | **Precipitación** | 500-800 mm/ciclo | 300-1,000 mm | <250 mm sin riego |
> | **Humedad relativa** | 40-60% | 30-80% | >85% prolongado (hongos) |
> | **Horas luz** | 10-12 h/día | 8-14 h/día | Muy sensible al fotoperiodo |
> 
> **SUELO:**
> 
> | Factor | Óptimo | Tolerable | Problemático |
> |--------|--------|-----------|--------------|
> | **Textura** | Franco, Franco-arenoso | Cualquier bien drenado | Arcilla pesada |
> | **pH** | 5.5-7.0 | 4.5-9.0 | Extremos sin enmienda |
> | **Materia orgánica** | >3% | 1-5% | <1% |
> | **Drenaje** | Excelente | Bueno | Encharcamiento = muerte |
> | **Profundidad** | >40 cm | 30-40 cm | <30 cm |
> | **Salinidad** | <4 mS/cm | 4-15 mS/cm | >15 mS/cm (variedades especiales) |
> 
> ```
> TOLERANCIA A DIFERENTES CONDICIONES
> ═══════════════════════════════════════════════════════════════
> 
>              BAJA                              ALTA
>                │                                 │
> HELADAS:      ─┼─────────────◆─────────────────┼─  ★★★★☆
>                │             (algunas variedades │
>                │              hasta -8°C)        │
>                │                                 │
> SEQUÍA:       ─┼───────────────────◆────────────┼─  ★★★★★
>                │                   (300 mm/ciclo│
>                │                    posible)    │
>                │                                 │
> SALINIDAD:    ─┼───────────────────────◆────────┼─  ★★★★★
>                │                       (hasta   │
>                │                        40 mS/cm)│
>                │                                 │
> SUELOS POBRES:─┼─────────────────◆──────────────┼─  ★★★★☆
>                │                 (crece sin     │
>                │                  fertilizar)   │
>                │                                 │
> CALOR:        ─┼─◆──────────────────────────────┼─  ★★☆☆☆
>                │ (sensible a                     │
>                │  temperaturas altas)            │
>                │                                 │
> HUMEDAD ALTA: ─┼──◆─────────────────────────────┼─  ★★☆☆☆
>                │   (susceptible                  │
>                │    a hongos)                    │
> 
> ═══════════════════════════════════════════════════════════════
> ```

---

### 4.2 Preparación del Suelo

> [!note]- 🛠️ PREPARACIÓN DEL TERRENO (Expandir)
> 
> **MOMENTO DE PREPARACIÓN:**
> - Iniciar 1-2 meses antes de la siembra
> - Aprovechar las primeras lluvias para facilitar el trabajo
> - En suelos muy secos, esperar humedad
> 
> **PROCEDIMIENTO:**
> 
> | Paso | Labor | Herramienta | Profundidad | Propósito |
> |------|-------|-------------|-------------|-----------|
> | 1 | Limpieza | Machete, azadón | Superficie | Eliminar rastrojos, malezas |
> | 2 | Arado/volteado | Azadón, pala, yunta | 20-30 cm | Voltear, airear, enterrar materia orgánica |
> | 3 | Desmenuzado | Azadón, rastrillo | 15-20 cm | Romper terrones |
> | 4 | Incorporar compost | Pala, rastrillo | 10-15 cm | Mezclar 2-4 kg/m² compost |
> | 5 | Nivelado | Rastrillo, tabla | Superficie | Evitar encharcamiento |
> | 6 | Surcado (opcional) | Azadón | 15-20 cm | Si se siembra en surcos |
> 
> ```
> PREPARACIÓN DEL TERRENO PARA QUINUA
> ═══════════════════════════════════════════════════════════════
> 
> ANTES:                           DESPUÉS:
> ──────                           ────────
> 
>   🌿🌿🌿🌿🌿🌿                    ════════════════════
>   │ Malezas │                    │                  │
>   ├─────────┤                    │  Superficie      │
>   │Terrones │                    │  nivelada        │
>   │grandes  │                    │  ░░░░░░░░░░░     │ ← Compost
>   ├─────────┤                    │  ░░░░░░░░░░░     │   mezclado
>   │Suelo    │                    │                  │
>   │compacto │                    │  Suelo suelto    │
>   │         │                    │  aireado         │
>   └─────────┘                    │                  │
>                                  └──────────────────┘
>                                  
>   Profundidad de preparación: 20-30 cm
> 
> ═══════════════════════════════════════════════════════════════
> 
> SISTEMAS DE SIEMBRA:
> 
> A) SURCOS (tradicional):
> 
>     ←─── 40-60 cm ───→
>     
>     ╱▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╲
>    ╱                   ╲
>   ╱                     ╲────── Fondo del surco
>  ▔                       ▔      (donde va la semilla)
>     ←─── 40-60 cm ───→
>     
>     Surco: 15-20 cm profundidad
>     Siembra en el fondo del surco
> 
> B) VOLEO (alternativa):
> 
>     ═══════════════════════════
>     │ ● ● ● ● ● ● ● ● ● ● ● │   Semillas distribuidas
>     │ ● ● ● ● ● ● ● ● ● ● ● │   uniformemente
>     │ ● ● ● ● ● ● ● ● ● ● ● │   Cubrir con rastrillo
>     ═══════════════════════════
>     
>     Requiere más semilla
>     Raleo obligatorio posterior
> 
> C) BANCAL ELEVADO (intensivo):
> 
>     ┌─────────────────────────┐
>     │ ● ● ● ● ● ● ● ● ● ● ● │ ← 3 hileras
>     │                        │
>     │ ● ● ● ● ● ● ● ● ● ● ● │
>     │                        │
>     │ ● ● ● ● ● ● ● ● ● ● ● │
>     └─────────────────────────┘
>     ←──────── 1.2 m ─────────→
>     
>     Espaciado: 30-40 cm entre hileras
>                10-20 cm entre plantas
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **ENMIENDAS RECOMENDADAS:**
> 
> | Enmienda | Cantidad | Propósito | Cuándo Aplicar |
> |----------|----------|-----------|----------------|
> | Compost maduro | 2-4 kg/m² | Nutrientes, estructura | En preparación |
> | Ceniza de madera | 100-200 g/m² | Potasio, pH | En preparación |
> | Estiércol bien descompuesto | 2-3 kg/m² | Nitrógeno, fósforo | 1 mes antes |
> | Cal (si pH <5) | 100-200 g/m² | Corregir acidez | 2 meses antes |

---

### 4.3 Rotación de Cultivos

> [!tip]- 🔄 ROTACIÓN ÓPTIMA CON QUINUA (Expandir)
> 
> **MEJORES ANTECESORES (cultivo anterior a quinua):**
> 
> | Antecesor | Beneficio | Calificación |
> |-----------|-----------|--------------|
> | **Chocho/Tarwi** | Fija nitrógeno, limpia suelo | ★★★★★ Excelente |
> | **Papa** | Diferente familia, deja suelo suelto | ★★★★☆ Muy bueno |
> | **Leguminosas (haba, fréjol)** | Fijan nitrógeno | ★★★★☆ Muy bueno |
> | **Maíz** | Diferente familia, usa nitrógeno | ★★★☆☆ Bueno |
> | **Descanso (barbecho)** | Recuperación natural | ★★★☆☆ Bueno |
> 
> **PEORES ANTECESORES (evitar):**
> 
> | Antecesor | Problema | Calificación |
> |-----------|----------|--------------|
> | **Quinua** | Mismas plagas, agota nutrientes | ❌ Evitar |
> | **Amaranto** | Familia similar, plagas comunes | ⚠️ No recomendado |
> | **Remolacha, acelga** | Familia Amaranthaceae | ⚠️ No recomendado |
> 
> **ESQUEMA DE ROTACIÓN RECOMENDADO:**
> 
> ```
> ROTACIÓN DE 4 AÑOS CON QUINUA
> ═══════════════════════════════════════════════════════════════
> 
> AÑO 1:     AÑO 2:      AÑO 3:      AÑO 4:
> ──────     ──────      ──────      ──────
> 
>   🫘         🌾          🥔          🌽
> CHOCHO    QUINUA       PAPA        MAÍZ
> (fija N)  (usa N)    (rompe)    (diferente)
>   │          │          │           │
>   │          │          │           │
>   └──────────┴──────────┴───────────┘
>                    │
>                    ▼
>              VOLVER A AÑO 1
>              (CHOCHO)
> 
> Lógica:
> • Chocho fija nitrógeno → Quinua lo aprovecha
> • Papa tiene diferente raíz → Rompe ciclo de plagas
> • Maíz es gramínea → Completamente diferente
> • Ciclo se repite
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> > [!warning] ⚠️ NUNCA REPETIR
> > No sembrar quinua en el mismo terreno por 2 años consecutivos:
> > - Acumula plagas específicas (polilla de la quinua)
> > - Agota nutrientes específicos
> > - Aumenta enfermedades del suelo
> > - Rendimiento cae 30-50%

---

### 4.4 Calendario de Siembra

> [!example]- 📆 ÉPOCA ÓPTIMA DE SIEMBRA (Expandir)
> 
> **CALENDARIO POR REGIÓN EN ECUADOR:**
> 
> | Región | Siembra Principal | Siembra Secundaria | Cosecha |
> |--------|-------------------|-------------------|---------|
> | Sierra Norte | Octubre-Noviembre | Febrero-Marzo | Abril-Junio |
> | Sierra Central | Octubre-Diciembre | Enero-Febrero | Mayo-Julio |
> | Sierra Sur | Octubre-Enero | - | Mayo-Agosto |
> 
> ```
> CALENDARIO ANUAL DE QUINUA EN ECUADOR
> ═══════════════════════════════════════════════════════════════
> 
>        ENE  FEB  MAR  ABR  MAY  JUN  JUL  AGO  SEP  OCT  NOV  DIC
>        ─────────────────────────────────────────────────────────
> 
> LLUVIAS████ ████ ████ ███░ ░░░░ ░░░░ ░░░░ ░░░░ ░███ ████ ████ ████
> 
> ─────────────────────────────────────────────────────────────────
> PREPARAR                                    ████ ████ ░░░░ ░░░░
> TERRENO                                (Agosto-Octubre ideal)
> 
> ─────────────────────────────────────────────────────────────────
> SIEMBRA                                          ████ ████ ████
> PRINCIPAL                               (Octubre-Diciembre)
>        ████ ████ ░░░░
>        (secundaria)
> 
> ─────────────────────────────────────────────────────────────────
> CRECIMIENTO
>        ████ ████ ████ ████ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░ ████ ████ ████
> 
> ─────────────────────────────────────────────────────────────────
> FLORACIÓN
>        ████ ████ ████ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░ ████
>           (crítico - evitar heladas y sequía)
> 
> ─────────────────────────────────────────────────────────────────
> COSECHA
>        ░░░░ ░░░░ ░░░░ ████ ████ ████ ████ ░░░░ ░░░░ ░░░░ ░░░░ ░░░░
>                       (Abril-Julio según fecha de siembra)
> 
> ═══════════════════════════════════════════════════════════════
> 
> ████ = Actividad principal    ░░░░ = Posible/variable
> ```
> 
> **CONSIDERACIONES PARA ELEGIR FECHA:**
> 
> | Factor | Consideración |
> |--------|---------------|
> | **Inicio de lluvias** | Sembrar cuando el suelo tenga humedad |
> | **Heladas** | Calcular que floración NO coincida con época de heladas (junio-agosto) |
> | **Cosecha** | Cosechar en época seca para facilitar secado |
> | **Luna** | Sembrar en luna menguante (tradición) |
> 
> > [!note] 🌙 CALENDARIO LUNAR
> > **Siembra recomendada:** Luna menguante → Luna nueva
> > - Favorece desarrollo radicular
> > - Menor actividad de plagas
> > 
> > **Evitar:** Luna llena (mayor crecimiento foliar, menos granos)


## 🌱 5.0 SIEMBRA

### 5.1 Métodos de Siembra

> [!note]- 🌾 TÉCNICAS DE SIEMBRA (Expandir)
> 
> **COMPARACIÓN DE MÉTODOS:**
> 
> | Método | Ventajas | Desventajas | Semilla Necesaria | Recomendado Para |
> |--------|----------|-------------|-------------------|------------------|
> | **Surcos** | Control de malezas, aporque fácil | Más trabajo inicial | 8-10 kg/ha | Áreas grandes |
> | **Voleo** | Rápido, simple | Difícil deshierbe, requiere raleo | 12-15 kg/ha | Terrenos limpios |
> | **Golpes/Pocetas** | Ahorra semilla, preciso | Lento, laborioso | 4-6 kg/ha | Huertos pequeños |
> | **Trasplante** | Máximo control, ahorra semilla | Muy laborioso, estrés | 2-3 kg/ha | Semilla escasa |
> 
> ---
> 
> **MÉTODO 1: SIEMBRA EN SURCOS (Recomendado)**
> 
> ```
> SIEMBRA EN SURCOS - VISTA EN CORTE
> ═══════════════════════════════════════════════════════════════
> 
>     ←───── 40-60 cm ─────→←───── 40-60 cm ─────→
>     
>     ╱▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╲    ╱▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╲
>    ╱                   ╲  ╱                   ╲
>   ╱    CAMELLÓN         ╲╱    CAMELLÓN         ╲
>  ▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
>            │                      │
>            ▼                      ▼
>         SURCO                  SURCO
>      ●●●●●●●●●               ●●●●●●●●●
>      (semillas)              (semillas)
>            │                      │
>            ▼                      ▼
>     Profundidad: 1-2 cm    Profundidad: 1-2 cm
> 
> 
> PROCEDIMIENTO:
> 
> 1. Trazar surcos con cordel y estacas
>    ════════════════════════════════════
>    │●────────────────────────────────●│ ← Estacas
>    │         Cordel guía             │
>    ════════════════════════════════════
> 
> 2. Abrir surco con azadón (15-20 cm profundidad)
>    
>        ╱╲
>       ╱  ╲  ← Azadón
>      ╱    ╲
>     ════════════════════
>          ▼
>     ╱▔▔▔▔▔▔▔▔▔╲
>    ╱           ╲
>   ▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
> 
> 3. Depositar semilla en chorro continuo
>    
>    ╱▔▔▔▔▔▔▔▔▔▔▔▔▔╲
>   ╱ ●●●●●●●●●●●●● ╲  ← Semillas en fondo
>  ▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
>  
> 4. Tapar ligeramente (1-2 cm de tierra)
>    
>    ╱▔▔▔▔▔▔▔▔▔▔▔▔▔╲
>   ╱ ░░░░░░░░░░░░░ ╲  ← Tierra cubriendo
>  ▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> ---
> 
> **MÉTODO 2: SIEMBRA AL VOLEO**
> 
> ```
> SIEMBRA AL VOLEO
> ═══════════════════════════════════════════════════════════════
> 
>     ┌─────────────────────────────────────┐
>     │                                     │
>     │     ●    ●  ●    ●   ●   ●  ●      │
>     │  ●    ●    ●   ●    ●     ●    ●   │
>     │    ●   ●    ●    ●   ●  ●    ●     │  Distribución
>     │  ●   ●    ●   ●     ●    ●   ●     │  uniforme
>     │    ●    ●   ●   ●  ●   ●     ●     │
>     │  ●   ●    ●    ●   ●    ●  ●       │
>     │                                     │
>     └─────────────────────────────────────┘
> 
> TÉCNICA:
> 
>            ╱╲
>           ╱  ╲        1. Mezclar semilla con arena seca
>          ╱    ╲          (1 parte semilla : 3 partes arena)
>         │ ●●●● │      
>         │ ●●●● │      2. Caminar en zigzag
>          ╲    ╱       
>           ╲  ╱        3. Lanzar con movimiento de abanico
>         ───┼───
>            │          4. Pasar rastrillo suavemente
>       ╱────┼────╲
>      ●  ●  ●  ●  ●    5. Apisonar con tabla o pisando
>     ●  ●  ●  ●  ●  ●
> 
> DESPUÉS: Ralear cuando plantas tengan 10-15 cm
>          Dejar 10-20 cm entre plantas
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> ---
> 
> **MÉTODO 3: SIEMBRA EN GOLPES/POCETAS**
> 
> ```
> SIEMBRA EN GOLPES (Para huerto familiar)
> ═══════════════════════════════════════════════════════════════
> 
>     ←── 30-40 cm ──→←── 30-40 cm ──→
>     
>     ┌───┐           ┌───┐           ┌───┐
>     │●●●│           │●●●│           │●●●│    Fila 1
>     └───┘           └───┘           └───┘
>        │               │               │
>        │  30-40 cm     │               │
>        ▼               ▼               ▼
>     ┌───┐           ┌───┐           ┌───┐
>     │●●●│           │●●●│           │●●●│    Fila 2
>     └───┘           └───┘           └───┘
> 
> PROCEDIMIENTO:
> 
> 1. Marcar posiciones con estacas
> 
> 2. Hacer hoyo pequeño (3-5 cm profundidad)
>    
>        ╲ ╱
>         ╳   ← Dedo o palo
>        ╱ ╲
>       ┌───┐
>       │   │
>       └───┘
> 
> 3. Depositar 5-10 semillas por golpe
>    
>       ┌───┐
>       │●●●│ ← 5-10 semillas
>       │●●●│
>       └───┘
> 
> 4. Tapar con 1-2 cm de tierra fina
> 
> 5. Ralear a 2-3 plantas por golpe después
> 
> ═══════════════════════════════════════════════════════════════
> ```

---

> [!abstract]- 🖼️ IMAGEN 4: Métodos de Siembra de Quinua
> 
> ![](Pasted%20image%2020260113214713.png) 

---

### 5.2 Densidades y Profundidad

> [!tip]- 📏 PARÁMETROS TÉCNICOS DE SIEMBRA (Expandir)
> 
> **DENSIDAD DE SIEMBRA:**
> 
> | Sistema | Distancia Surcos | Distancia Plantas | Plantas/m² | Semilla kg/ha |
> |---------|------------------|-------------------|------------|---------------|
> | **Surcos tradicional** | 40-60 cm | 10-20 cm (post-raleo) | 15-25 | 8-12 |
> | **Surcos intensivo** | 30-40 cm | 10-15 cm | 25-35 | 10-15 |
> | **Voleo** | - | 10-20 cm (post-raleo) | 20-30 | 12-18 |
> | **Golpes** | 30-40 cm | 30-40 cm | 6-10 golpes | 4-6 |
> | **Bancal intensivo** | 25-30 cm | 15-20 cm | 20-30 | 8-10 |
> 
> **PROFUNDIDAD DE SIEMBRA:**
> 
> ```
> PROFUNDIDAD CORRECTA DE SIEMBRA
> ═══════════════════════════════════════════════════════════════
> 
> SUPERFICIAL (0.5-1 cm):          ÓPTIMO (1-2 cm):
> ───────────────────────          ─────────────────
> 
>    SUPERFICIE                       SUPERFICIE
>    ════════════                     ════════════
>    ░░●░░░●░░░░    ← Semillas       ░░░░░░░░░░░░░
>    ░░░░░░░░░░░      muy            ░░░●░░░●░░░░░  ← Semillas
>    ░░░░░░░░░░░      superficiales  ░░░░░░░░░░░░░    bien cubiertas
>    ░░░░░░░░░░░                     ░░░░░░░░░░░░░
> 
>    ⚠️ PROBLEMA:                    ✅ CORRECTO:
>    • Se secan rápido               • Humedad constante
>    • Pájaros las comen             • Protegidas
>    • Germinación errática          • Germinación uniforme
> 
> 
> PROFUNDO (>3 cm):
> ─────────────────
> 
>    SUPERFICIE
>    ════════════
>    ░░░░░░░░░░░░░
>    ░░░░░░░░░░░░░
>    ░░░░░░░░░░░░░
>    ░░░●░░░●░░░░░  ← Semillas muy profundas
>    ░░░░░░░░░░░░░
> 
>    ❌ PROBLEMA:
>    • No tienen energía para emerger
>    • Germinación muy baja
>    • Plántulas débiles
> 
> ═══════════════════════════════════════════════════════════════
> 
> REGLA PRÁCTICA:
> 
>    Profundidad = 2-3 veces el diámetro de la semilla
>    
>    Semilla quinua ≈ 2 mm
>    Profundidad ideal = 4-6 mm ≈ 0.5-1 cm
>    
>    En suelos secos: hasta 2 cm (buscar humedad)
>    En suelos húmedos: 0.5-1 cm (evitar pudrición)
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **CANTIDAD DE SEMILLA POR ÁREA:**
> 
> | Área | Semilla Aproximada | Producción Esperada |
> |------|-------------------|---------------------|
> | 1 m² | 1-2 g | 100-300 g |
> | 10 m² | 10-20 g | 1-3 kg |
> | 100 m² | 100-200 g | 10-30 kg |
> | 1,000 m² (0.1 ha) | 1-1.5 kg | 100-300 kg |
> 
> > [!success] 💡 REGLA DE ORO
> > **Siempre sembrar un poco más de lo necesario**
> > - Asumir 70-80% de germinación
> > - Pérdidas por pájaros, insectos
> > - Raleo posterior ajusta densidad

---

### 5.3 Cuidados Post-Siembra

> [!example]- 🌱 PRIMEROS DÍAS DESPUÉS DE SEMBRAR (Expandir)
> 
> **CRONOGRAMA POST-SIEMBRA:**
> 
> | Día | Evento | Acción Requerida |
> |-----|--------|------------------|
> | 0 | Siembra | Regar suavemente si suelo seco |
> | 1-3 | Espera | Mantener humedad, no encharcar |
> | 4-7 | Emergencia inicia | Vigilar, proteger de pájaros |
> | 7-10 | Cotiledones visibles | Continuar riego suave |
> | 10-15 | 2 hojas verdaderas | Primer conteo, evaluar densidad |
> | 15-20 | 4 hojas verdaderas | Iniciar raleo si es necesario |
> 
> ```
> EMERGENCIA DE LA QUINUA
> ═══════════════════════════════════════════════════════════════
> 
> DÍA 0:                    DÍA 4-5:                  DÍA 7-10:
> SIEMBRA                   GERMINACIÓN               EMERGENCIA
> 
>    ════════               ════════                  ════════
>    ░░●░░░░░               ░░░↑░░░░                  ░░╱╲░░░░
>    ░░░░░░░░               ░░●┘░░░░                  ░╱  ╲░░░
>    ░░░░░░░░               ░░░░░░░░                  ░░░░░░░░
> 
>    Semilla                Radícula                  Cotiledones
>    enterrada              emerge                    abren
>                           primero
> 
> ─────────────────────────────────────────────────────────────
> 
> DÍA 12-15:                DÍA 18-25:
> 2 HOJAS VERDADERAS        4 HOJAS VERDADERAS
> 
>       ╱╲                      ╱╲  ╱╲
>      ╱  ╲                    ╱  ╲╱  ╲
>     ◇    ◇                  ◇    ◇
>     │    │                  │    │
>    ═╧════╧═                ═╧════╧═
>    ░░░░░░░░                ░░░░░░░░
> 
>    Hojas romboidales       Planta establecida
>    aparecen                Lista para raleo
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **PROTECCIÓN DE PÁJAROS:**
> 
> Los pájaros (especialmente gorriones y tórtolas) son atraídos por las semillas de quinua recién sembradas y las plántulas tiernas.
> 
> | Método | Descripción | Efectividad |
> |--------|-------------|-------------|
> | **Espantapájaros** | Figura humana con ropa vieja | ★★☆☆☆ Se acostumbran |
> | **Cintas brillantes** | Tiras de plástico metalizado | ★★★☆☆ Funciona inicialmente |
> | **Malla de protección** | Cubrir área con malla | ★★★★★ Mejor método |
> | **Ruido intermitente** | Latas, campanas con viento | ★★★☆☆ Variable |
> | **Siembra profunda** | Cubrir bien las semillas | ★★★★☆ Prevención |
> | **Vigilancia** | Presencia humana frecuente | ★★★★☆ Laborioso pero efectivo |

---

## 🔧 6.0 MANEJO DEL CULTIVO

### 6.1 Labores Culturales

> [!important]- 📋 CRONOGRAMA DE LABORES (Expandir)
> 
> **CALENDARIO DE LABORES DURANTE EL CICLO:**
> 
> | Semana | Fase | Labor | Detalle |
> |--------|------|-------|---------|
> | 1-2 | Emergencia | Vigilancia, riego | Proteger de pájaros |
> | 3-4 | 4 hojas | **RALEO** | Dejar 10-20 cm entre plantas |
> | 3-4 | 4 hojas | Deshierbe 1 | Eliminar malezas manualmente |
> | 5-6 | 6-8 hojas | **APORQUE 1** | Subir tierra 5-8 cm al tallo |
> | 7-8 | Ramificación | Deshierbe 2 | Si es necesario |
> | 9-10 | Pre-panoja | **APORQUE 2** | Subir tierra 8-10 cm más |
> | 11-14 | Panojamiento | Vigilancia | Control de plagas |
> | 15-18 | Floración | **CRÍTICO** | No estresar, vigilar plagas |
> | 19-22 | Grano lechoso | Vigilancia | Pájaros, polillas |
> | 23-26 | Maduración | Reducir riego | Preparar cosecha |
> 
> ---
> 
> **RALEO (Labor crítica):**
> 
> ```
> RALEO DE QUINUA
> ═══════════════════════════════════════════════════════════════
> 
> ANTES DEL RALEO:                 DESPUÉS DEL RALEO:
> (Plantas muy juntas)             (Espaciamiento correcto)
> 
>    ╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲                ╱╲      ╱╲      ╱╲
>   ╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲              ╱  ╲    ╱  ╲    ╱  ╲
>   │││││││││││││││││               │  │    │  │    │  │
>   ════════════════════           ════════════════════════
>                                   ←10-20→ ←10-20→
>                                      cm      cm
> 
> TÉCNICA:
> 
> 1. Esperar a que plantas tengan 4-6 hojas (15-20 cm)
> 
> 2. Seleccionar las MÁS VIGOROSAS para dejar
>    
>    ╱╲  ╱╲  ╱╲
>    │ ✓ │ ✗ │ ✓    ← Marcar cuáles quedan
>    │   │   │
> 
> 3. Arrancar las débiles SUAVEMENTE
>    (no dañar raíces de las que quedan)
>    
>    ╱╲      ╱╲
>    │ ✓    │ ✓     ← Resultado final
>    │      │
>    ══════════
> 
> 4. Las plantas arrancadas = COMIDA
>    (hojas tiernas son comestibles, como espinaca)
> 
> ⚠️ NO RALEAR EN SOL FUERTE - Hacer en mañana o tarde
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> ---
> 
> **APORQUE (Labor esencial):**
> 
> ```
> APORQUE DE QUINUA - DOS ETAPAS
> ═══════════════════════════════════════════════════════════════
> 
> ANTES DEL APORQUE:           PRIMER APORQUE (Semana 5-6):
> ─────────────────            ─────────────────────────────
> 
>       ╱╲  ╱╲                        ╱╲  ╱╲
>      ╱  ╲╱  ╲                      ╱  ╲╱  ╲
>      │      │                      │      │
>      │      │                   ╱▔▔▔▔▔▔▔▔▔▔╲
>   ───┴──────┴───               ╱──┴──────┴──╲
>      │      │                 ╱──────────────╲
>      └──────┘                ▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
>                               Altura: 5-8 cm
>   Cuello expuesto            
>   Inestable                  Cuello cubierto
>                              Mejor anclaje
> 
> ─────────────────────────────────────────────────────────────
> 
> SEGUNDO APORQUE (Semana 9-10):
> ───────────────────────────────
> 
>            ╱╲  ╱╲  ╱╲
>           ╱  ╲╱  ╲╱  ╲
>           │          │
>       ╱▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔╲
>      ╱────┴──────┴────╲
>     ╱──────────────────╲
>    ╱────────────────────╲
>   ▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
>    Altura total: 12-18 cm
> 
>   BENEFICIOS:
>   ✓ Mejor anclaje (plantas de 1-2 m)
>   ✓ Control de malezas
>   ✓ Protección contra heladas
>   ✓ Mayor desarrollo radicular
>   ✓ Evita volcamiento
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **DESHIERBE:**
> 
> | Momento | Método | Precaución |
> |---------|--------|------------|
> | Semana 3-4 | Manual, arrancando | No dañar raíces de quinua |
> | Semana 7-8 | Con azadón superficial | Solo entre surcos |
> | Después de aporque | Mínimo necesario | La quinua ya domina |
> 
> > [!tip] 💡 LAS MALEZAS TIENEN VALOR
> > Las malezas arrancadas jóvenes pueden:
> > - Usarse como acolchado
> > - Agregarse al compost
> > - Alimentar animales
> > - Indicar fertilidad del suelo

---

> [!abstract]- 🖼️ IMAGEN 5: Labores Culturales de Quinua
> 
> ![](Pasted%20image%2020260113215007.png)


---

### 6.2 Riego

> [!note]- 💧 MANEJO DEL AGUA (Expandir)
> 
> **REQUERIMIENTOS HÍDRICOS:**
> 
> La quinua es MUY eficiente en uso de agua, pero tiene períodos críticos:
> 
> | Fase | Necesidad | Frecuencia (sin lluvia) | Cantidad |
> |------|-----------|-------------------------|----------|
> | Siembra-Emergencia | Alta | Cada 2-3 días | Ligero, mantener húmedo |
> | Establecimiento | Media-Alta | Cada 3-4 días | Moderado |
> | Crecimiento vegetativo | Media | Cada 5-7 días | Moderado |
> | Ramificación | Media | Cada 5-7 días | Moderado |
> | **Panojamiento** | **Alta** | **Cada 3-4 días** | **Abundante** |
> | **Floración** | **CRÍTICA** | **Cada 2-3 días** | **No debe faltar** |
> | Grano lechoso | Media-Alta | Cada 4-5 días | Moderado |
> | Grano pastoso | Baja | Cada 7-10 días | Reducir |
> | Maduración | Muy baja | Suspender | Nada |
> 
> ```
> CURVA DE NECESIDAD DE AGUA EN QUINUA
> ═══════════════════════════════════════════════════════════════
> 
> NECESIDAD
> DE AGUA
>     │
> ALTA│                    ████
>     │                 ████████████
>     │              ████████████████
>     │           ██████████████████████
> MEDIA│        ████████████████████████████
>     │      ██████████████████████████████████
>     │    ████████████████████████████████████████
> BAJA│  ██████████████████████████████████████████████░░░░
>     │██████████████████████████████████████████████████░░░░░░
>     └──────────────────────────────────────────────────────────
>     Siembra  Crec.  Ramif.  Panoja  FLOR   Lechoso  Maduro
>                                      ↑
>                               PERÍODO CRÍTICO
>                          (No debe faltar agua)
> 
> ═══════════════════════════════════════════════════════════════
> 
> ⚠️ ESTRÉS HÍDRICO EN FLORACIÓN:
> 
> • Aborto de flores
> • Granos vanos (sin contenido)
> • Reducción de 50-80% del rendimiento
> • Granos pequeños y de mala calidad
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **SEÑALES DE ESTRÉS HÍDRICO:**
> 
> | Señal | Severidad | Acción |
> |-------|-----------|--------|
> | Hojas caídas en la mañana | Leve | Regar pronto |
> | Hojas enrolladas | Moderado | Regar inmediatamente |
> | Hojas con bordes secos | Severo | Regar, probable daño |
> | Hojas amarillas de abajo | Severo | Regar, revisar nutrientes |
> | Planta marchita persistente | Crítico | Regar, daño probable permanente |
> 
> **MÉTODO DE RIEGO:**
> 
> | Método | Ventajas | Desventajas |
> |--------|----------|-------------|
> | **Surco/Inundación** | Simple, tradicional | Usa más agua, hongos |
> | **Aspersión** | Uniforme | Puede causar enfermedades foliares |
> | **Goteo** | Eficiente, menos hongos | Requiere instalación |
> | **Manual (regadera)** | Control total | Laborioso para áreas grandes |
> 
> > [!warning] ⚠️ EXCESO DE AGUA
> > Tan peligroso como la sequía:
> > - Pudrición de raíces
> > - Enfermedades fúngicas (mildiu)
> > - Amarillamiento de hojas
> > - Muerte de plantas
> > 
> > **Nunca encharcar. La quinua odia el "pie mojado".**

---

### 6.3 Plagas y Enfermedades

> [!warning]- 🐛 PROBLEMAS FITOSANITARIOS (Expandir)
> 
> **PLAGAS PRINCIPALES:**
> 
> | Plaga | Parte Afectada | Síntomas | Control Orgánico |
> |-------|----------------|----------|------------------|
> | **Polilla de la quinua** (Eurysacca quinoae) | Panojas, granos | Telarañas, granos comidos | Trampas luz, ceniza, eliminación manual |
> | **Pulgones** | Hojas, brotes | Colonias, hojas enrolladas | Agua jabonosa, ajo, ceniza |
> | **Gusanos cortadores** | Plántulas | Plantas cortadas al ras | Collares de cartón, ceniza |
> | **Kcona kcona** (Eurysacca) | Hojas, tallos | Hojas pegadas, minadas | Eliminación manual, podas |
> | **Pájaros** | Semillas, granos | Granos comidos | Mallas, espantapájaros, vigilancia |
> | **Ratones** | Granos almacenados | Pérdidas en almacén | Trampas, gatos, almacén hermético |
> 
> ```
> CICLO DE LA POLILLA DE LA QUINUA
> ═══════════════════════════════════════════════════════════════
> 
>        ╱───────────╲
>       ╱   ADULTO    ╲        Mariposa pequeña (15-20 mm)
>      │   🦋         │        Color gris-marrón
>       ╲             ╱        Vuela de noche
>        ╲───────────╱
>              │
>              │ pone huevos
>              ▼ en panojas
>        ╭───────────╮
>        │  HUEVOS   │         En la panoja
>        │  ○○○○○○   │         50-200 por hembra
>        ╰───────────╯
>              │
>              │ eclosionan
>              ▼ en 4-8 días
>        ╭───────────╮
>        │  LARVA    │         Come granos
>        │  ~~~~~    │         Hace telarañas
>        │  (oruga)  │         ETAPA QUE HACE DAÑO
>        ╰───────────╯
>              │
>              │ se transforma
>              ▼ en 15-25 días
>        ╭───────────╮
>        │  PUPA     │         En el suelo
>        │  ◎        │         o en la panoja
>        ╰───────────╯
>              │
>              └──────────→ vuelve a ADULTO
> 
> CONTROL:
> • Trampas de luz (los adultos vuelan hacia la luz)
> • Espolvorear ceniza en panojas
> • Eliminación manual de orugas
> • Rotación de cultivos
> • Cosecha oportuna (no dejar mucho tiempo)
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> ---
> 
> **ENFERMEDADES PRINCIPALES:**
> 
> | Enfermedad | Agente | Síntomas | Control |
> |------------|--------|----------|---------|
> | **Mildiu** (Peronospora variabilis) | Hongo | Manchas amarillas en hojas, polvo gris debajo | Reducir humedad, ceniza, rotación |
> | **Mancha foliar** | Hongos varios | Manchas pardas/negras en hojas | Eliminar hojas afectadas, espaciar |
> | **Podredumbre del tallo** | Hongos del suelo | Base del tallo blanda, planta cae | Drenaje, rotación, no mojar tallo |
> | **Mancha bacteriana** | Bacterias | Manchas acuosas, mal olor | Eliminar plantas, rotación |
> 
> ```
> MILDIU DE LA QUINUA - IDENTIFICACIÓN
> ═══════════════════════════════════════════════════════════════
> 
> HOJA SANA:                    HOJA CON MILDIU:
> ──────────                    ─────────────────
> 
>      ╱──────╲                      ╱──────╲
>     ╱        ╲                    ╱ ▓▓  ▓▓ ╲
>    │   VERDE  │                  │  ▓▓▓▓▓▓  │  ← Manchas
>    │  UNIFORME│                  │ ▓▓    ▓▓ │    amarillentas
>     ╲        ╱                    ╲  ▓▓▓▓  ╱     irregulares
>      ╲──────╱                      ╲──────╱
>                                        │
>                                        ▼
>                               ENVÉS DE LA HOJA:
>                                   ╱──────╲
>                                  ╱ ░░░░░░ ╲  ← Polvo grisáceo
>                                 │  ░░░░░░  │   (esporas)
>                                  ╲ ░░░░░░ ╱
>                                   ╲──────╱
> 
> CONDICIONES FAVORABLES:
> • Alta humedad (>80%)
> • Temperaturas frescas (15-20°C)
> • Noches frías, días tibios
> • Plantas muy juntas (poca ventilación)
> 
> CONTROL ORGÁNICO:
> 1. Aumentar espaciamiento entre plantas
> 2. Evitar riego por aspersión
> 3. Espolvorear ceniza sobre hojas afectadas
> 4. Eliminar hojas muy afectadas
> 5. Preparado de leche (1:10 con agua) aspersión
> 6. Infusión de cola de caballo
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **PREPARADOS NATURALES DE CONTROL:**
> 
> | Preparado | Receta | Uso | Contra |
> |-----------|--------|-----|--------|
> | **Agua de ceniza** | 1 kg ceniza + 10 L agua, reposar 24h, colar | Aspersión foliar | Mildiu, insectos |
> | **Infusión de ajo** | 100 g ajo + 1 L agua, macerar 24h | Aspersión | Pulgones, hongos |
> | **Agua jabonosa** | 20 g jabón neutro + 1 L agua | Aspersión directa | Pulgones, mosca |
> | **Leche diluida** | 1 parte leche + 9 partes agua | Aspersión foliar | Mildiu (preventivo) |
> | **Infusión de ortiga** | 1 kg ortiga + 10 L agua, fermentar 5 días | Diluir 1:10, riego | Fortalece plantas |
> | **Ceniza seca** | Ceniza de madera tamizada | Espolvorear | Babosas, larvas |

---

> [!abstract]- 🖼️ IMAGEN 6: Plagas y Enfermedades de Quinua
> 
> ![](Pasted%20image%2020260113214839.png)


---

## 🌾 7.0 COSECHA Y PROCESAMIENTO

### 7.1 Señales de Madurez

> [!note]- 📊 INDICADORES DE COSECHA (Expandir)
> 
> **SEÑALES VISUALES DE MADUREZ:**
> 
> | Indicador | Descripción | Confiabilidad |
> |-----------|-------------|---------------|
> | **Color de panoja** | Cambia de verde a amarillo/rojo según variedad | ★★★★☆ Alta |
> | **Hojas basales** | Amarillas y cayendo | ★★★★☆ Alta |
> | **Desgrane** | Granos se sueltan al frotar suavemente | ★★★★★ Definitivo |
> | **Dureza del grano** | Duro, no se marca con la uña | ★★★★★ Definitivo |
> | **Sonido** | Al sacudir, granos suenan secos | ★★★★☆ Alta |
> | **Humedad del grano** | <14% (difícil medir sin equipo) | ★★★★★ Ideal |
> | **Tiempo desde siembra** | 150-240 días según variedad | ★★★☆☆ Referencial |
> 
> ```
> EVOLUCIÓN HACIA LA MADUREZ
> ═══════════════════════════════════════════════════════════════
> 
> FLORACIÓN           GRANO LECHOSO         GRANO PASTOSO
> (Semana 12-14)      (Semana 16-18)        (Semana 20-22)
> 
>      ╱╲                  ╱╲                    ╱╲
>     ╱╲╱╲                ╱╲╱╲                  ╱╲╱╲
>    ╱    ╲              ╱    ╲                ╱    ╲
>   │ ○○○○ │            │ ●●●● │              │ ●●●● │
>   │ ○○○○ │            │ ●●●● │              │ ●●●● │
>   │ ○○○○ │            │ ●●●● │              │ ●●●● │
>    ╲    ╱              ╲    ╱                ╲    ╱
>     ╲╱╲╱                ╲╱╲╱                  ╲╱╲╱
>      ╲╱                  ╲╱                    ╲╱
>       │                   │                     │
> 
>   VERDE                VERDE                 VERDE-AMARILLO
>   Flores abiertas      Grano blando          Grano firme
>   Panoja suelta        Líquido al apretar    Pasta al apretar
>   ❌ No cosechar       ❌ No cosechar        ⚠️ Casi listo
> 
> ─────────────────────────────────────────────────────────────
> 
> MADUREZ FISIOLÓGICA        MADUREZ DE COSECHA
> (Semana 22-24)             (Semana 24-28)
> 
>      ╱╲                         ╱╲
>     ╱╲╱╲                       ╱╲╱╲
>    ╱    ╲                     ╱    ╲
>   │ ●●●● │                   │ ●●●● │
>   │ ●●●● │                   │ ●●●● │
>   │ ●●●● │                   │ ●●●● │
>    ╲    ╱                     ╲    ╱
>     ╲╱╲╱                       ╲╱╲╱
>      ╲╱                         ╲╱
>       │                          │
> 
>   AMARILLO/ROJO            SECO, COLOR FINAL
>   Hojas caen               Granos se sueltan
>   Grano duro               Menos de 14% humedad
>   ⚠️ Listo pronto          ✅ COSECHAR AHORA
> 
> ═══════════════════════════════════════════════════════════════
> 
> PRUEBA DE DESGRANE:
> 
>    Tomar panoja        Frotar suavemente     Resultado:
>    
>       ╱╲                    ╱╲                 ●●●●●
>      ╱╲╱╲       →      🤲  ╱╲╱╲  🤲    →     ●●●●●
>     ╱    ╲              ╲╱╲╱╲╱              
>    │ ●●●● │                                 Granos sueltos
>                                             = LISTO
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **PRUEBA DE MADUREZ DEL GRANO:**
> 
> | Prueba | Método | Resultado si Maduro |
> |--------|--------|---------------------|
> | **Uña** | Presionar grano con uña | No se marca |
> | **Diente** | Morder un grano | Cruje, se rompe limpio |
> | **Frotado** | Frotar panoja entre manos | Granos se desprenden fácil |
> | **Visual** | Observar color | Panoja seca, hojas caídas |
> 
> > [!warning] ⚠️ COSECHAR A TIEMPO
> > 
> > **Muy temprano:**
> > - Granos con alta humedad
> > - Difícil trilla
> > - Riesgo de hongos
> > - Menor peso
> > 
> > **Muy tarde:**
> > - Desgrane natural (pérdida)
> > - Pájaros consumen granos
> > - Lluvias dañan calidad
> > - Germinación en panoja

---

### 7.2 Técnica de Cosecha

> [!example]- ⛏️ PROCEDIMIENTO DE COSECHA (Expandir)
> 
> **MÉTODOS DE COSECHA:**
> 
> | Método | Descripción | Ventajas | Desventajas |
> |--------|-------------|----------|-------------|
> | **Corte de panoja** | Solo cortar panojas maduras | Secado rápido, selectivo | Laborioso |
> | **Siega completa** | Cortar planta entera | Más rápido | Requiere más espacio secado |
> | **Arranque** | Arrancar planta de raíz | Simple | Tierra en granos |
> 
> **PROCEDIMIENTO PASO A PASO:**
> 
> ```
> COSECHA DE QUINUA - MÉTODO TRADICIONAL
> ═══════════════════════════════════════════════════════════════
> 
> PASO 1: CORTE
> ─────────────
> 
>     Opción A: Solo panojas          Opción B: Planta entera
>     
>          ✂ ← Cortar aquí                  │
>          │                                │
>         ╱╲                               ╱╲
>        ╱╲╱╲                             ╱╲╱╲
>       ╱ ●● ╲                           ╱ ●● ╲
>      │ ●●●● │                         │ ●●●● │
>       ╲ ●● ╱                           ╲ ●● ╱
>          │                                │
>          │ Dejar tallo                    │
>          │                                │
>          │                                │
>                                      ─────┼───── ← Cortar
>                                           │        a 15-20 cm
>                                           │        del suelo
> 
> ─────────────────────────────────────────────────────────────
> 
> PASO 2: FORMACIÓN DE PARVAS (Secado en campo)
> ──────────────────────────────────────────────
> 
>     Vista lateral:              Vista superior:
>     
>          ╱▔▔╲                    ┌─────────────┐
>         ╱    ╲                   │  ╱╲╱╲╱╲╱╲  │
>        ╱      ╲                  │ ╱╲╱╲╱╲╱╲╱╲ │
>       │ ╱╲╱╲╱╲ │                 │╱╲╱╲╱╲╱╲╱╲╱╲│
>       │ PANOJAS│                 │ PANOJAS    │
>       │        │                 │ HACIA      │
>       │ Tallos │                 │ ARRIBA     │
>       └────────┘                 └─────────────┘
>       
>     • Panojas hacia ARRIBA (no tocan suelo)
>     • Tallos hacia abajo
>     • Tapar si amenaza lluvia
>     • Dejar 5-10 días hasta secar
> 
> ─────────────────────────────────────────────────────────────
> 
> PASO 3: TRANSPORTE A ERA
> ─────────────────────────
> 
>     ┌─────────────────────────────────────┐
>     │                                     │
>     │     ╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲        │
>     │     Panojas en mantas/lonas        │
>     │                                     │
>     │     Transportar a lugar de trilla  │
>     │                                     │
>     └─────────────────────────────────────┘
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **HERRAMIENTAS NECESARIAS:**
> 
> | Herramienta | Uso | Alternativa |
> |-------------|-----|-------------|
> | Hoz/segadera | Cortar plantas | Machete, cuchillo |
> | Mantas/lonas | Transportar, secar | Costales abiertos |
> | Cuerdas | Amarrar manojos | Fibra natural |
> | Canastos | Recolectar panojas | Costales |
> 
> **RENDIMIENTOS ESPERADOS:**
> 
> | Condición | kg/m² | kg/100m² | t/ha |
> |-----------|-------|----------|------|
> | Óptimo | 0.2-0.3 | 20-30 | 2.0-3.0 |
> | Normal | 0.1-0.2 | 10-20 | 1.0-2.0 |
> | Pobre | 0.05-0.1 | 5-10 | 0.5-1.0 |

> [!abstract]- 🖼️ IMAGEN 7: Cosecha y Procesamiento de Quinua
> 
> ![](Pasted%20image%2020260113215154.png)
---

### 7.3 Trilla y Limpieza

> [!important]- 🌬️ PROCESAMIENTO POST-COSECHA (Expandir)
> 
> **SECADO POST-COSECHA:**
> 
> ```
> SECADO DE PANOJAS
> ═══════════════════════════════════════════════════════════════
> 
> OPCIÓN A: EN CAMPO (Parvas)         OPCIÓN B: BAJO TECHO
> 
>     ☀️☀️☀️☀️☀️                      ┌─────────────────┐
>                                      │    TECHO        │
>          ╱▔▔╲                        │                 │
>         ╱ ╱╲ ╲                       │  ╱╲╱╲╱╲╱╲╱╲╱╲  │
>        ╱ ╱╲╱╲ ╲                      │  ═════════════  │
>       │ ╱╲╱╲╱╲ │                     │   (colgadas)    │
>       └────────┘                     └─────────────────┘
>       
>     • 5-10 días sol                 • Si hay riesgo de lluvia
>     • Voltear diariamente           • Ventilación importante
>     • Cubrir de noche               • 7-14 días
> 
> ─────────────────────────────────────────────────────────────
> 
> PUNTO DE SECADO CORRECTO:
> 
>     Prueba del diente:        Prueba del desgrane:
>     
>        ●  →  👄               ╱╲╱╲  →  ●●●●●
>                              🤲  🤲
>        ¿Cruje?               ¿Se sueltan fácil?
>        
>        ✓ SÍ = Listo          ✓ SÍ = Listo
>        ✗ NO = Más secado     ✗ NO = Más secado
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **TRILLA MANUAL:**
> 
> ```
> MÉTODOS DE TRILLA
> ═══════════════════════════════════════════════════════════════
> 
> MÉTODO 1: GOLPEO CON PALOS (Tradicional)
> ─────────────────────────────────────────
> 
>     Personas con palos
>           │ │
>           ▼ ▼
>     ┌─────────────────────────────┐
>     │    💨  💨  💨  💨  💨      │
>     │  ╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲   │  ← Panojas extendidas
>     │  ════════════════════════  │     en lona/era
>     │  ●●●●●●●●●●●●●●●●●●●●●●   │  ← Granos caen
>     └─────────────────────────────┘
>     
>     • Extender panojas en capa fina
>     • Golpear con palos de madera
>     • Voltear y repetir
>     • 2-3 pasadas hasta que salgan todos los granos
> 
> ─────────────────────────────────────────────────────────────
> 
> MÉTODO 2: PISADO (Con pies o animales)
> ───────────────────────────────────────
> 
>     ┌─────────────────────────────┐
>     │         👣 👣 👣 👣          │
>     │  ╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲╱╲   │
>     │  ════════════════════════  │
>     │  ●●●●●●●●●●●●●●●●●●●●●●   │
>     └─────────────────────────────┘
>     
>     • Tradicional en Andes
>     • Caminar sobre panojas
>     • Suave pero efectivo
>     • Menos daño a granos que golpeo fuerte
> 
> ─────────────────────────────────────────────────────────────
> 
> MÉTODO 3: FROTADO MANUAL (Pequeñas cantidades)
> ───────────────────────────────────────────────
> 
>         ╱╲╱╲
>        ╱●●●●╲
>       🤲    🤲     → Frotar panoja entre las manos
>        ╲●●●●╱      → Granos caen en recipiente
>         ╲╱╲╱
>           │
>           ▼
>       ┌──────┐
>       │●●●●●●│
>       │●●●●●●│     ← Recipiente debajo
>       └──────┘
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **LIMPIEZA Y VENTEO:**
> 
> ```
> VENTEO TRADICIONAL DE QUINUA
> ═══════════════════════════════════════════════════════════════
> 
>                    VIENTO
>                ═══════════►
> 
>       Persona de pie
>            │
>            │  ← Bandeja con granos + paja
>            │
>       ┌────┴────┐
>       │ ●●●░░░░ │     Levantar bandeja
>       │ ●●░░░░░ │     Altura: 1.5-2 m
>       └─────────┘     Dejar caer lentamente
>            │
>            │ Caída controlada
>            │
>    ════════╧════════
>            │
>     ┌──────┴──────┐
>     │             │
>     ▼             ▼
>   GRANOS        PAJA
>  (pesados)    (liviana)
>  caen aquí   vuela lejos
>     │             │
>  ●●●●●●●     ░░░░░░░░░░
>  ●●●●●●●        ░░░░░
>     │
>  Recoger
>  granos
>  limpios
> 
> REPETIR 3-5 VECES hasta que granos estén limpios
> 
> ═══════════════════════════════════════════════════════════════
> 
> ZARANDEO (Para separar por tamaño):
> 
>     ┌────────────────────────────┐
>     │ ╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬ │  ← Malla 2-3 mm
>     │ ●●●░░░░░░●●░░░●●●░░░░●● │     Agitar
>     └────────────────────────────┘
>               │
>               ▼
>     ┌────────────────────────────┐
>     │         ●●●●●●●●●         │  ← Granos limpios
>     │         ●●●●●●●●●         │     pasan la malla
>     └────────────────────────────┘
>     
>     Paja y restos grandes quedan arriba
> 
> ═══════════════════════════════════════════════════════════════
> ```

---
> [!abstract]- 🖼️ Imagen 8: Proceso de Trilla Manual
> 
>![](Pasted%20image%2020260113220501.png)


---

### 7.4 Lavado de Saponinas (CRÍTICO)

> [!danger]- 🚿 ELIMINACIÓN DE SAPONINAS - OBLIGATORIO (Expandir)
> 
> **¿QUÉ SON LAS SAPONINAS?**
> 
> Las saponinas son compuestos amargos en la cáscara de la quinua que:
> - Dan sabor muy amargo
> - Producen espuma como jabón
> - Causan irritación digestiva
> - Pueden causar náuseas en grandes cantidades
> 
> **CONTENIDO DE SAPONINAS:**
> 
> | Variedad | Saponinas (%) | Sabor sin Lavar | Lavado Necesario |
> |----------|---------------|-----------------|------------------|
> | Dulces (Tunkahuan) | 0.02-0.04% | Ligeramente amargo | Mínimo (5 min) |
> | Semi-dulces | 0.04-0.10% | Amargo | Moderado (10-15 min) |
> | Amargas | 0.10-0.30% | Muy amargo | Extenso (20-30 min) |
> 
> ---
> 
> **PROCEDIMIENTO DE LAVADO:**
> 
> ```
> LAVADO DE SAPONINAS - MÉTODO CASERO
> ═══════════════════════════════════════════════════════════════
> 
> PASO 1: PREPARAR
> ─────────────────
> 
>     ┌─────────────────┐
>     │  ●●●●●●●●●●●●●  │    1 parte quinua
>     │  ~~~~~~~~~~~~   │    3 partes agua
>     │  ~~~~~~~~~~~~   │
>     │  ~~~~~~~~~~~~   │    Recipiente grande
>     └─────────────────┘
> 
> ─────────────────────────────────────────────────────────────
> 
> PASO 2: FROTAR VIGOROSAMENTE
> ─────────────────────────────
> 
>     ┌─────────────────┐
>     │     🤲          │    Frotar granos
>     │  ●●≋≋≋≋≋≋●●    │    entre las manos
>     │  ~~~~~~~~~~~~   │    30-60 segundos
>     │  ~~~~~~~~~~~~   │
>     └─────────────────┘
> 
> ─────────────────────────────────────────────────────────────
> 
> PASO 3: OBSERVAR ESPUMA
> ────────────────────────
> 
>     ┌─────────────────┐
>     │  ○○○○○○○○○○○   │ ← ESPUMA = Saponinas
>     │  ~~~~~~~~~~~~   │    Agua turbia, blanquecina
>     │  ●●●●●●●●●●●●●  │
>     └─────────────────┘
> 
>     MUCHA espuma = MUCHAS saponinas = Más lavados necesarios
> 
> ─────────────────────────────────────────────────────────────
> 
> PASO 4: ESCURRIR Y REPETIR
> ───────────────────────────
> 
>     ┌─────────────────┐
>     │  ●●●●●●●●●●●●●  │    Botar agua jabonosa
>     │  ▼▼▼▼▼▼▼▼▼▼▼   │    Agregar agua limpia
>     └─────────────────┘    Repetir pasos 2-4
> 
>     REPETIR: 5-7 veces (mínimo)
>              Hasta que NO haya espuma
> 
> ─────────────────────────────────────────────────────────────
> 
> PASO 5: PRUEBA FINAL
> ─────────────────────
> 
>     ┌─────────────────┐
>     │  ~~~~~~~~~~~~   │ ← SIN ESPUMA
>     │  ~~~~~~~~~~~~   │    Agua CLARA
>     │  ●●●●●●●●●●●●●  │    ✅ LISTA
>     └─────────────────┘
> 
>     Probar UN grano crudo:
>     • ¿Amargo? → Continuar lavando
>     • ¿Neutro/suave? → ✅ Listo para cocinar
> 
> ═══════════════════════════════════════════════════════════════
> 
> MÉTODO ALTERNATIVO: LAVADO EN RÍO/ACEQUIA
> ──────────────────────────────────────────
> 
>         Agua corriente
>              │
>         ═════╪═════
>              │
>         ┌────┴────┐
>         │ COSTAL  │    • Quinua en costal de malla fina
>         │ ●●●●●●● │    • Sumergir en agua corriente
>         │ ●●●●●●● │    • Frotar y agitar
>         └─────────┘    • 15-20 minutos
>              │
>         ═════╪═════
>              │
>         Saponinas se
>         van con el agua
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **DESPUÉS DEL LAVADO:**
> 
> | Opción | Procedimiento | Uso |
> |--------|---------------|-----|
> | **Cocinar inmediatamente** | Escurrir, agregar agua, hervir 15-20 min | Consumo mismo día |
> | **Secar para almacenar** | Extender al sol 1-2 días hasta secar | Almacenamiento prolongado |
> | **Guardar húmeda** | Refrigerar, usar en 2-3 días | Consumo próximo |
> 
> > [!warning] ⚠️ SEÑALES DE LAVADO INSUFICIENTE
> > 
> > - Agua sigue espumosa después de 5 lavados
> > - Granos aún saben amargos
> > - Al cocinar, el agua espuma mucho
> > - Sabor jabonoso en la comida
> > 
> > **SOLUCIÓN:** Seguir lavando hasta que desaparezca la espuma completamente.

---

> [!abstract]- 🖼️ IMAGEN 9: Lavado de Saponinas
> 
> ![](Pasted%20image%2020260113215309.png)


---

### 7.5 Almacenamiento de Quinua

> [!important]- 📦 CONSERVACIÓN A LARGO PLAZO (Expandir)
> 
> **REQUISITOS PARA ALMACENAMIENTO SEGURO:**
> 
> | Factor | Óptimo | Aceptable | Peligroso |
> |--------|--------|-----------|-----------|
> | **Humedad del grano** | 10-12% | 12-13% | >14% (hongos) |
> | **Humedad ambiente** | <65% | 65-75% | >75% |
> | **Temperatura** | 10-15°C | 15-25°C | >30°C |
> | **Luz** | Oscuridad total | Penumbra | Luz directa |
> | **Plagas** | Ninguna | Control activo | Infestación |
> 
> **PRUEBAS DE SECADO ANTES DE ALMACENAR:**
> 
> ```
> VERIFICACIÓN DE HUMEDAD DEL GRANO
> ═══════════════════════════════════════════════════════════════
> 
> PRUEBA 1: DEL DIENTE
> ─────────────────────
> 
>     Tomar un grano → Morder
>     
>     ✅ SECO: Cruje, se rompe limpio, suena como arena
>     
>     ❌ HÚMEDO: Se aplasta, es pastoso, no cruje
> 
> ───────────────────────────────────────────────────────────────
> 
> PRUEBA 2: DE LA UÑA
> ────────────────────
> 
>     Presionar grano con la uña
>     
>     ✅ SECO: No se marca, rebota
>     
>     ❌ HÚMEDO: Se hunde la uña, queda marca
> 
> ───────────────────────────────────────────────────────────────
> 
> PRUEBA 3: DEL FRASCO (más precisa)
> ───────────────────────────────────
> 
>     ┌─────────────────┐
>     │  ●●●●●●●●●●●●●  │    1. Llenar frasco con quinua
>     │  ●●●●●●●●●●●●●  │    2. Tapar herméticamente
>     │  ●●●●●●●●●●●●●  │    3. Poner al sol 3-4 horas
>     └───────┬─────────┘    4. Revisar paredes internas
>             │
>             ▼
>     
>     ✅ Sin gotitas = SECA (lista para guardar)
>     
>     ❌ Gotitas en paredes = HÚMEDA (seguir secando)
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **CONTENEDORES RECOMENDADOS:**
> 
> | Contenedor | Duración | Ventajas | Desventajas |
> |------------|----------|----------|-------------|
> | **Tinaja de barro** | 2+ años | Respira, fresco, tradicional | Pesada, frágil |
> | **Bidón plástico** | 2+ años | Hermético, barato, fácil | Puede condensar |
> | **Costal de yute doble** | 1-2 años | Respira, apilable | Vulnerable a roedores |
> | **Bolsa de polipropileno** | 1-2 años | Económico, disponible | Menos protección |
> | **Caneca metálica** | 3+ años | Muy resistente | Puede oxidar, cara |
> 
> **SISTEMA DE ALMACENAMIENTO TRADICIONAL:**
> 
> ```
> ALMACENAMIENTO EN TINAJA PARA QUINUA
> ═══════════════════════════════════════════════════════════════
> 
>                    ┌───────┐
>                    │ TAPA  │ ← Ajustada pero no hermética
>                    │ ═════ │    (permite algo de respiración)
>                    └───┬───┘
>     ┌────────────────┬─┴─┬────────────────┐
>     │░░░░░░░░░░░░░░░░│   │░░░░░░░░░░░░░░░░│ ← CENIZA o CAL
>     │░░░░░░░░░░░░░░░░│   │░░░░░░░░░░░░░░░░│   (absorbe humedad,
>     ├────────────────┴───┴────────────────┤    repele insectos)
>     │                                      │   3-5 cm
>     │  ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●  │
>     │  ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●  │
>     │  ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●  │
>     │  ●●●●●●🌿●●●●●●●🌿●●●●●●●🌿●●●●●●  │ ← QUINUA con
>     │  ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●  │   MUÑA intercalada
>     │  ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●  │
>     │  ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●  │
>     │  ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●  │
>     │                                      │
>     ├──────────────────────────────────────┤
>     │  🌿🌿🌿 HIERBAS REPELENTES 🌿🌿🌿   │ ← MUÑA, eucalipto,
>     │  🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿  │   marco, ají seco
>     └──────────────────────────────────────┘   5-8 cm
>            │                    │
>            ▼                    ▼
>     Sobre TARIMA           Lugar FRESCO,
>     (15-20 cm del          SECO, OSCURO
>      suelo)
> 
> ═══════════════════════════════════════════════════════════════
> 
> PLANTAS REPELENTES PARA MEZCLAR CON QUINUA:
> 
> ┌─────────────┬────────────────────┬─────────────────┐
> │   PLANTA    │     PREPARACIÓN    │    CANTIDAD     │
> ├─────────────┼────────────────────┼─────────────────┤
> │ Muña        │ Hojas secas        │ 2-3% del peso   │
> │ Eucalipto   │ Hojas secas        │ 1-2% del peso   │
> │ Marco       │ Ramas secas        │ En el fondo     │
> │ Ají seco    │ Molido grueso      │ 0.5% del peso   │
> │ Ceniza      │ Madera limpia      │ Capa superior   │
> └─────────────┴────────────────────┴─────────────────┘
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **DURACIÓN DE ALMACENAMIENTO:**
> 
> | Condición | Consumo | Semilla |
> |-----------|---------|---------|
> | Óptima (seco, fresco, protegido) | 3-5 años | 3-4 años |
> | Normal (ambiente controlado) | 2-3 años | 2-3 años |
> | Limitada (ambiente variable) | 1-2 años | 1-2 años |
> 
> **SEÑALES DE DETERIORO:**
> 
> | Señal | Significado | Acción |
> |-------|-------------|--------|
> | Olor rancio | Oxidación de grasas | Consumir pronto o descartar |
> | Moho visible | Hongos (PELIGROSO) | Descartar TODO el lote |
> | Polvo fino | Actividad de gorgojos | Cernir, solear, evaluar |
> | Granos unidos/apelmazados | Humedad | Secar y separar |
> | Color grisáceo | Envejecimiento | Aún seguro, consumir pronto |
> | Olor a humedad | Absorción de agua | Secar urgente |
> 
> > [!danger] ⚠️ QUINUA CON MOHO
> > **NUNCA consumir quinua con moho visible**
> > 
> > Los hongos producen micotoxinas que:
> > - Son invisibles (el moho visible es solo la parte externa)
> > - NO se destruyen con cocción
> > - Causan daño hepático
> > - Son cancerígenas
> > 
> > **Si hay moho en parte del lote, descartar TODO.**

> [!abstract]- 🖼️ Imagen 10: Almacenamiento en Tinaja Tradicional
> 
>![](Pasted%20image%2020260113220930.png)

---

## 🍲 8.0 PREPARACIÓN Y CONSUMO

### 8.1 Lavado Obligatorio de Saponinas

> [!warning]- 🚿 PROCEDIMIENTO DE LAVADO (Expandir)
> 
> **¿POR QUÉ LAVAR?**
> 
> Las saponinas son compuestos naturales en la cáscara de la quinua que:
> - Producen espuma abundante (como jabón)
> - Dan sabor muy amargo
> - Pueden causar irritación digestiva
> - Interfieren con absorción de nutrientes
> 
> **CONTENIDO DE SAPONINAS:**
> 
> | Tipo de Quinua | Saponinas | Lavado Necesario |
> |----------------|-----------|------------------|
> | Dulce (Tunkahuan) | 0.02-0.04% | Mínimo (5-10 min) |
> | Semi-dulce | 0.04-0.10% | Moderado (10-15 min) |
> | Amarga (tradicionales) | 0.10-0.30% | Extenso (20-30 min) |
> 
> ```
> PROCEDIMIENTO DE LAVADO DE QUINUA
> ═══════════════════════════════════════════════════════════════
> 
> MÉTODO 1: LAVADO EN RECIPIENTE (Pequeñas cantidades)
> ─────────────────────────────────────────────────────
> 
>     PASO 1: Medir quinua
>     
>         ┌─────────────────┐
>         │  ●●●●●●●●●●●●●  │    1 taza de quinua
>         └─────────────────┘
> 
>     PASO 2: Agregar agua (3:1)
>     
>         ┌─────────────────┐
>         │  ~~~~~~~~~~~~   │    3 tazas de agua
>         │  ~~~~~~~~~~~~   │
>         │  ●●●●●●●●●●●●●  │
>         └─────────────────┘
> 
>     PASO 3: Frotar vigorosamente
>     
>         ┌─────────────────┐
>         │     🤲          │    Frotar granos entre
>         │  ●●≋≋≋≋≋≋●●    │    las palmas de las manos
>         │  ~~~~~~~~~~~~   │    30-60 segundos
>         └─────────────────┘
> 
>     PASO 4: Observar espuma
>     
>         ┌─────────────────┐
>         │  ○○○○○○○○○○○   │ ← ESPUMA = Saponinas
>         │  ~~~~~~~~~~~~   │    saliendo
>         │  ●●●●●●●●●●●●●  │
>         └─────────────────┘
> 
>     PASO 5: Escurrir agua jabonosa
>     
>         ┌─────────────────┐
>         │  ●●●●●●●●●●●●●  │    Usar colador fino
>         │  ▼▼▼▼▼▼▼▼▼▼▼   │    NO perder granos
>         └─────────────────┘    (son pequeños)
> 
>     PASO 6: Repetir 5-7 veces
>     
>         Lavado 1: Mucha espuma, agua muy blanca
>         Lavado 2: Espuma abundante
>         Lavado 3: Espuma moderada
>         Lavado 4: Poca espuma
>         Lavado 5: Espuma mínima
>         Lavado 6-7: Sin espuma → ✅ LISTO
> 
> ═══════════════════════════════════════════════════════════════
> 
> MÉTODO 2: LAVADO EN COSTAL (Grandes cantidades)
> ────────────────────────────────────────────────
> 
>         Río, acequia o tanque
>              │
>         ═════╪═════════════
>              │
>         ┌────┴────┐
>         │ COSTAL  │    • Quinua en costal de malla fina
>         │ ●●●●●●● │    • Sumergir en agua corriente
>         │ ●●●●●●● │    • Frotar y agitar
>         │ ●●●●●●● │    • 15-30 minutos
>         └─────────┘
>              │
>         ═════╪═════════════
>              │
>         Agua sale
>         con saponinas
>         (espumosa)
> 
>     Ventajas:
>     • Procesa grandes cantidades
>     • Agua corriente = lavado continuo
>     • Menos trabajo manual
> 
> ═══════════════════════════════════════════════════════════════
> 
> MÉTODO 3: ESCARIFICADO PREVIO (Reduce tiempo de lavado)
> ────────────────────────────────────────────────────────
> 
>     Frotar quinua seca contra superficie áspera
>     para remover parte de la cáscara antes de lavar
>     
>         ●●●●●●●●●    Quinua con cáscara completa
>            │
>            ▼
>         ┌─────────┐
>         │░░░░░░░░░│  Piedra áspera, malla metálica,
>         │░░░░░░░░░│  o mortero
>         └─────────┘
>            │
>            ▼
>         ○○○○○○○○○    Quinua parcialmente pelada
>         
>     Luego: Lavado normal (tiempo reducido a 5-10 min)
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **VERIFICACIÓN DE LAVADO COMPLETO:**
> 
> | Indicador | Lavado Completo | Insuficiente |
> |-----------|-----------------|--------------|
> | Espuma | Ninguna | Todavía hace espuma |
> | Agua | Clara, transparente | Turbia, blanquecina |
> | Sabor (1 grano crudo) | Neutro | Amargo, jabonoso |
> | Textura del agua | Normal | Resbalosa/jabonosa |
> 
> > [!tip] 💡 CONSEJO PRÁCTICO
> > **El agua de lavado de quinua NO es tóxica**
> > 
> > Usos del agua con saponinas:
> > - Lavado de ropa (hace espuma natural)
> > - Repelente de insectos en plantas
> > - Limpieza de superficies
> > 
> > ¡No desperdicies, aprovecha!

---

### 8.2 Métodos de Cocción

> [!example]- 👨‍🍳 PREPARACIÓN BÁSICA (Expandir)
> 
> **COCCIÓN BÁSICA:**
> 
> ```
> RECETA: QUINUA COCIDA BÁSICA
> ═══════════════════════════════════════════════════════════════
> 
> INGREDIENTES:
> • 1 taza quinua LAVADA
> • 2 tazas agua
> • 1/2 cucharadita sal (opcional)
> 
> PROCEDIMIENTO:
> 
>     ┌─────────────────┐
>     │  ~~~~~~~~~~~~   │    1. Hervir agua con sal
>     │  ~~~~~~~~~~~~   │
>     │  🔥🔥🔥🔥🔥🔥🔥  │
>     └─────────────────┘
>            │
>            ▼
>     ┌─────────────────┐
>     │  ●●●●●●●●●●●●●  │    2. Agregar quinua
>     │  ~~~~~~~~~~~~   │       Revolver una vez
>     │  🔥🔥🔥🔥🔥🔥🔥  │
>     └─────────────────┘
>            │
>            ▼
>     ┌─────────────────┐
>     │  ═════════════  │    3. Tapar
>     │  ●●●●●●●●●●●●●  │       Reducir fuego (bajo)
>     │  ~~~~~~~~~~~~   │       Cocinar 15-20 min
>     │  🔥░░░░░░░░░🔥  │
>     └─────────────────┘
>            │
>            ▼
>     ┌─────────────────┐
>     │  ═════════════  │    4. Reposar 5 min tapada
>     │  ●●●●●●●●●●●●●  │       (sin fuego)
>     │  ●●●●●●●●●●●●●  │
>     └─────────────────┘
>            │
>            ▼
>     ┌─────────────────┐
>     │  ●●●●●●●●●●●●●  │    5. Esponjar con tenedor
>     │  ●  ●  ●  ●  ● │       ✅ Lista para servir
>     │  ●●●●●●●●●●●●●  │
>     └─────────────────┘
> 
> SEÑALES DE COCCIÓN CORRECTA:
> • Grano translúcido
> • "Colita" blanca visible (el germen se despega)
> • Textura esponjosa, no pastosa
> • Sin agua residual
> 
> RINDE: ~3 tazas cocidas (1 taza seca)
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **OTRAS PREPARACIONES:**
> 
> | Preparación | Método | Uso |
> |-------------|--------|-----|
> | **Sopa de quinua** | Hervir en caldo con verduras | Plato principal |
> | **Quinua graneada** | Tostar antes de hervir | Guarnición |
> | **Harina de quinua** | Moler grano crudo o tostado | Pan, coladas |
> | **Quinua pop** | Tostar en seco hasta reventar | Snack, decoración |
> | **Colada de quinua** | Hervir harina con leche/agua | Bebida nutritiva |
> | **Chicha de quinua** | Fermentar quinua cocida | Bebida tradicional |
> 
> **RECETA: COLADA DE QUINUA (Para niños y ancianos)**
> 
> ```
> ═══════════════════════════════════════════════════════════════
> 
> INGREDIENTES:
> • 4 cucharadas harina de quinua
> • 1 litro agua o leche
> • Panela o miel al gusto
> • Canela (opcional)
> 
> PROCEDIMIENTO:
> 1. Disolver harina en 1 taza de agua fría
> 2. Hervir el resto del líquido
> 3. Agregar mezcla de harina revolviendo
> 4. Cocinar 10-15 min a fuego bajo
> 5. Endulzar y aromatizar
> 6. Servir tibia
> 
> IDEAL PARA:
> • Niños en crecimiento
> • Mujeres embarazadas/lactantes
> • Ancianos
> • Convalecientes
> • Desayuno nutritivo
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> **HOJAS DE QUINUA (Bonus):**
> 
> Las hojas tiernas de quinua son comestibles y muy nutritivas:
> - Usar antes de floración
> - Cocinar como espinaca
> - Ricas en proteína y hierro
> - Aprovecha plantas raleadas

---

## 🧘 9.0 EL FACTOR HUMANO

### 9.1 Manejo del Ciclo Emocional

> [!quote] 💭 PARA EL CULTIVADOR DE QUINUA
> *"La quinua enseña paciencia. No es un cultivo de resultados inmediatos. Siembras en octubre y cosechas en mayo - siete meses de espera, de observar, de cuidar. Pero cuando finalmente sostienes en tus manos ese grano dorado que tú mismo cultivaste, entiendes por qué los antiguos la llamaban el Grano de los Incas. No es solo comida. Es dignidad. Es autonomía. Es la certeza de que puedes alimentar a tu familia sin depender de nadie."*

### 9.2 Problemas Comunes y Soluciones

> [!success]- 🌱 GUÍA DE RESOLUCIÓN DE PROBLEMAS (Expandir)
> 
> **PROBLEMAS EN GERMINACIÓN/ESTABLECIMIENTO:**
> 
> | Problema | Causa Probable | Solución |
> |----------|----------------|----------|
> | No germina | Semilla vieja, muy profunda, seca | Resiembra, profundidad correcta, riego |
> | Plántulas débiles | Suelo pobre, competencia | Ralear, fertilizar, deshierbar |
> | Plántulas se caen | Damping-off (hongo) | Mejor drenaje, menos riego, ceniza |
> | Hojas amarillas tempranas | Exceso agua, falta nitrógeno | Drenar, aplicar compost |
> 
> **PROBLEMAS EN CRECIMIENTO:**
> 
> | Problema | Causa Probable | Solución |
> |----------|----------------|----------|
> | Plantas muy altas, sin panoja | Exceso nitrógeno, sombra | Reducir fertilización, más luz |
> | Crecimiento lento | Suelo pobre, frío, plagas | Fertilizar, proteger, revisar |
> | Hojas comidas | Insectos (ticona, pulgones) | Control manual, ceniza, rotación |
> | Hojas con manchas | Hongos (mildiu) | Espaciar, eliminar afectadas, ceniza |
> 
> **PROBLEMAS EN COSECHA:**
> 
> | Problema | Causa Probable | Solución |
> |----------|----------------|----------|
> | Granos pequeños | Sequía en llenado, suelo pobre | Riego oportuno, mejor fertilización |
> | Granos vanos | Helada en floración | Proteger época crítica |
> | Panoja podrida | Lluvias en madurez | Cosechar antes, secar bajo techo |
> | Mucha pérdida en trilla | Técnica incorrecta | Secar mejor, golpear más suave |
> | Quinua amarga | Lavado insuficiente | Lavar más veces |
> 
> > [!tip] 💪 MENSAJE DE ALIENTO
> > 
> > **El primer año siempre es difícil.**
> > 
> > - Cosecha del 50% de lo esperado = ÉXITO para principiante
> > - Cada error es una lección pagada con esfuerzo
> > - Los agricultores andinos tardaron 7,000 años en perfeccionar esto
> > - Tú tienes este manual, ellos empezaron de cero
> > 
> > *No te juzgues por el primer intento. Júzgate por seguir intentando.*

---

### 9.3 El Consuelo del Maestro

> [!info] 🕊️ SI TODO SALE MAL
> 
> *"¿Perdiste la cosecha por helada? Los abuelos también la perdieron, muchas veces. Por eso siempre guardaban semilla de tres años atrás.*
> 
> *¿Los pájaros se comieron tu quinua? Ellos también tienen hambre. El próximo año sabrás protegerla mejor.*
> 
> *¿No supiste cuándo cosechar y se llovió todo? Ahora tu cuerpo recordará para siempre las señales de madurez.*
> 
> *La tierra no juzga. La tierra enseña. Y cada temporada es una nueva oportunidad de aprender."*

---

## 🔗 10.0 CONEXIONES Y NAVEGACIÓN

### 10.1 Glosario de Términos

| Término | Definición |
|---------|------------|
| **Panoja** | Inflorescencia de la quinua, donde se forman los granos |
| **Saponinas** | Compuestos amargos en la cáscara, se eliminan con lavado |
| **Glomérulo** | Grupo de flores/granos en la panoja |
| **Raleo** | Eliminación de plantas excesivas para dar espacio |
| **Aporque** | Acumular tierra alrededor del tallo |
| **Trilla** | Separar los granos de la panoja seca |
| **Venteo** | Limpiar granos usando el viento |
| **Escarificado** | Remoción mecánica de la cáscara |
| **Pseudocereal** | Planta con semillas usadas como cereal pero de otra familia |
| **Mildiu** | Enfermedad fúngica común de la quinua |

### 10.2 Navegación Rápida

> [!info] 🧭 MAPA DE NAVEGACIÓN
> 
> **VOLVER A:**
> - [[PC-4.6 Granos Andinos]] ← Protocolo del capítulo
> - [[Índice-Proyecto-Cassandra]] ← Índice general
> 
> **CONTINUAR CON:**
> - [[NPE-4.6.2 Cultivo de Amaranto-Kiwicha]] → Siguiente grano
> - [[NPE-4.6.3 Cultivo y Desamargado de Chocho-Tarwi]] → Leguminosa andina
> 
> **RELACIONADOS:**
> - [[NTA-4.6.4 Procesamiento Post-Cosecha de Granos Andinos]] → Procesamiento detallado
> - [[NTA-4.6.7 El Sistema de Chakra Andina]] → Policultivo integrado
> - [[PC-4.5 Cultivos de Tubérculos Andinos]] → Complemento alimenticio

---

> [!quote] 🕊️ NOTA DE ESPERANZA FINAL
> *"Hace quinientos años, cuando los conquistadores prohibieron la quinua llamándola 'comida de indios', los abuelos la escondieron. La sembraron en las quebradas, lejos de los caminos, donde nadie vigilaba. La guardaron en tinajas enterradas. La protegieron como se protege un tesoro, porque sabían que algún día sus nietos la necesitarían.*
> 
> *Hoy, ese día ha llegado. La quinua que plantas no es solo un cultivo. Es la herencia de miles de generaciones que se negaron a rendirse. Cada grano que cosechas es una victoria sobre todos los que intentaron borrar este conocimiento.*
> 
> *Cuando alimentes a tu familia con quinua que tú mismo cultivaste, estarás cerrando un círculo de 7,000 años. Estarás honrando a los abuelos. Estarás demostrando que el conocimiento ancestral vale más que todas las tecnologías que fallaron.*
> 
> *Siembra con fe. Cosecha con gratitud. Y nunca olvides guardar semilla para los que vendrán después de ti."*

---

FIN DE NPE-4.6.1
---


