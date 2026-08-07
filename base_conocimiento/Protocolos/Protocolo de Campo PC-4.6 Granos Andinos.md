---
id: PC-4.6
capitulo: "Capítulo 4-A: Cultivos Autóctonos Andinos"
tipo: Protocolo Maestro
titulo: Granos Andinos
subtitulo: Sistema Integrado de Producción de Quinua, Amaranto, Chocho, Cañihua y Maíz de Altura
version: 3.0-Piedra_Rosetta
estado: Completo
prioridad: CRÍTICA
zona_aplicacion:
  - Sierra Norte ecuatoriana (Carchi, Imbabura, Pichincha)
  - Sierra Central (Cotopaxi, Tungurahua, Chimborazo, Bolívar)
  - Sierra Sur (Cañar, Azuay, Loja)
  - Valles interandinos (2200-3200 msnm)
  - Páramos productivos (3200-4000 msnm)
altitud_optima:
  quinua: 2500-3800 msnm
  amaranto: 2000-3200 msnm
  chocho: 2800-3600 msnm
  canihua: 3500-4200 msnm
  maiz_altura: 2200-3200 msnm
clima_objetivo:
  temperatura_media: 8-16°C
  precipitacion_anual: 400-1200 mm
  estacionalidad: Marcada (seca/lluviosa)
tags:
  - protocolo-maestro
  - piedra-rosetta
  - granos-andinos
  - quinua
  - amaranto
  - kiwicha
  - chocho
  - tarwi
  - canihua
  - maiz-andino
  - sierra-ecuador
  - seguridad-alimentaria
  - chakra-andina
  - simulador
alias:
  - Agricultura de Granos de Altura
  - Sistema de Producción de Pseudocereales Andinos
  - Protocolo de Cultivos Ancestrales de Sierra
fecha_creacion: 2026-01-14
fecha_modificacion: 2026-02-14
notas_derivadas:
  procedimientos:
    - "[[NPE-4.6.1 Cultivo de Quinua (Variedades, Siembra, Cosecha)]]"
    - "[[NPE-4.6.2 Cultivo de Amaranto-Kiwicha]]"
    - "[[NPE-4.6.3 Cultivo y Desamargado de Chocho-Tarwi]]"
  notas_tecnicas:
    - "[[NTA-4.6.4 Procesamiento Post-Cosecha de Granos Andinos]]"
    - "[[NTA-4.6.5 Variedades de Maíz Andino y sus Usos]]"
    - "[[NTA-4.6.6 Cultivo de Cañihua]]"
    - "[[NTA-4.6.7 El Sistema de Chakra Andina (Policultivo de Sierra)]]"
protocolos_relacionados:
  - "[[PC-4.5 Cultivos de Tubérculos Andinos]]"
  - "[[PC-4.7 Cultivos Tropicales de Subsistencia]]"
  - "[[PC-4.8 Árboles y Frutales de Subsistencia]]"
  - "[[PC-3.1 Construcción de Bancales Elevados]]"
  - "[[PC-3.2 Diseño del Huerto y Planificación de Rotación]]"
  - "[[PC-7.2 Producción de Cuyes de Subsistencia]]"
notas_apoyo:
  - "[[NTAG-4.1 Análisis de Mano de Obra para Siembra]]"
  - "[[NTAG-4.2 Análisis de Mano de Obra para Mantenimiento]]"
  - "[[NTAG-4.3 Análisis de Mano de Obra para Cosecha]]"
  - "[[NTR-4.6.1 Registro de Producción de Granos Andinos]]"
prerequisitos:
  - "[[PC-3.2 Diseño del Huerto y Planificación de Rotación]]"
  - "[[CON-02 Principios de Agricultura Regenerativa]]"
  - "[[PC-4.5 Cultivos de Tubérculos Andinos]]"
bibliografia_primaria:
  - Tapia, Mario. Cultivos Andinos Subexplotados. FAO, 1990
  - INIAP. Catálogo de Variedades Mejoradas de Quinua
  - "Mujica, Ángel. Quinua: Ancestral Cultivo Andino. CIP, 2001"
  - Jacobsen, Sven-Erik. The Worldwide Potential for Quinoa
  - Tradición oral comunidades Kichwa de la Sierra
  - Conocimiento ancestral de pueblos Cañari y Puruhá
incluye_simulador: true
simulador_id: SPAG-4.6-ANDINO
incluye_registro: true
registro_id: NTR-4.6.1
incluye_dashboard: true
exportacion:
  - CSV
  - PDF
  - JSON
bibliografia_detectada:
---

---

# 🌾 PC-4.6: GRANOS ANDINOS

> [!quote] 📜 EL EPÍGRAFE DEL SOBREVIVIENTE  
> _"El grano pequeño guarda el sol de todo un año. La quinua que siembras en octubre es la fuerza que tendrás en julio. Los abuelos decían: quien tiene granos guardados, tiene la vida guardada. El grano no se pudre, no huye, no muere. Espera paciente hasta que lo necesites."_  
> — Sabiduría Kichwa de la Sierra

---

> [!abstract] 📖 PROPÓSITO DEL PROTOCOLO
> 
> Este Protocolo Maestro es la **guía central** para el cultivo, procesamiento y almacenamiento de granos andinos en la Sierra ecuatoriana. Integra conocimiento ancestral de más de 7,000 años con técnicas modernas de agricultura regenerativa.
> 
> **Objetivo primario:** Establecer un sistema de producción de granos que proporcione proteína vegetal de alta calidad, carbohidratos complejos y nutrientes esenciales para garantizar la seguridad alimentaria en zonas de altura.
> 
> **Este protocolo proporciona:**
> 
> - 🗺️ Marco estratégico para cultivo de granos andinos
> - 📊 Datos técnicos de rendimientos, tiempos y recursos
> - 🔄 Sistema integrado de chakra andina (policultivo)
> - 📅 Calendario agrícola adaptado a la Sierra ecuatoriana
> - 🧮 **Simulador de planificación SPAG** con hoja de cálculo
> - 📋 Sistema de registro y seguimiento
> - 📈 Dashboard con KPIs para monitoreo

---

## 📑 Contenido de Este Protocolo


```toc
```

---

## 🧭 1.0 PORTAL DE NAVEGACIÓN Y PROPÓSITO

### 1.1 El Mandato de Supervivencia

> [!danger] 🎯 POR QUÉ LOS GRANOS ANDINOS SON CRÍTICOS
> 
> En un escenario de colapso sistémico, la Sierra ecuatoriana enfrenta desafíos únicos pero también posee ventajas extraordinarias. Los granos andinos son **la llave de la supervivencia** en zonas de altura por razones fundamentales:
> 
> |Ventaja de los Granos|Importancia para Supervivencia|
> |---|---|
> |**Almacenamiento prolongado**|2-5 años sin refrigeración (vs días para vegetales frescos)|
> |**Alta densidad nutricional**|Proteína completa, todos los aminoácidos esenciales|
> |**Resistencia extrema**|Toleran heladas, sequías, granizo, suelos pobres|
> |**Bajo requerimiento de agua**|400-600 mm de lluvia suficientes|
> |**Autosuficiencia en semillas**|Se reproducen fácilmente, no requieren compra|
> |**Procesamiento simple**|No requieren electricidad ni equipos complejos|
> |**Versatilidad culinaria**|Harinas, sopas, bebidas, tostados, germinados|
> 
> **El problema histórico:** Durante la colonización, los granos andinos fueron despreciados y reemplazados por trigo y cebada europeos. Esto creó una **dependencia alimentaria** que en un escenario de crisis sería catastrófica.
> 
> **La solución:** Recuperar el conocimiento ancestral de cultivo de quinua, amaranto, chocho, cañihua y maíz andino.


### 1.2 Mapa del Ecosistema de Conocimiento

> [!note]- 🗺️ DIAGRAMA DE NAVEGACIÓN DEL PROTOCOLO (Expandir)
> 
> 
> 
> ```mermaid
> graph TB
>     subgraph PROTOCOLO_MAESTRO["🌾 PC-4.6 GRANOS ANDINOS"]
>         A[Fundamento Estratégico] --> B[Marco Científico]
>         B --> C[Sistema de Chakra]
>         C --> D[Calendario Agrícola]
>         D --> E[Procesamiento]
>         E --> F[Simulador y Registro]
>     end
>     
>     subgraph PROCEDIMIENTOS["📋 Procedimientos Específicos"]
>         NPE1[NPE-4.6.1<br>Quinua]
>         NPE2[NPE-4.6.2<br>Amaranto-Kiwicha]
>         NPE3[NPE-4.6.3<br>Chocho-Tarwi]
>     end
>     
>     subgraph NOTAS_TECNICAS["📚 Notas Técnicas"]
>         NTA4[NTA-4.6.4<br>Procesamiento Post-Cosecha]
>         NTA5[NTA-4.6.5<br>Maíz Andino]
>         NTA6[NTA-4.6.6<br>Cañihua]
>         NTA7[NTA-4.6.7<br>Chakra Andina]
>     end
>     
>     subgraph HERRAMIENTAS["🛠️ Herramientas"]
>         SIM[Simulador<br>SPAG-4.6]
>         REG[Registro<br>NTR-4.6.1]
>         DASH[Dashboard<br>KPIs]
>     end
>     
>     subgraph CONEXIONES["🔗 Protocolos Relacionados"]
>         PC45[PC-4.5<br>Tubérculos Andinos]
>         PC72[PC-7.2<br>Cuyes]
>     end
>     
>     C --> NPE1
>     C --> NPE2
>     C --> NPE3
>     
>     D --> NTA4
>     D --> NTA5
>     C --> NTA6
>     C --> NTA7
>     
>     F --> SIM
>     F --> REG
>     SIM --> DASH
>     REG --> DASH
>     
>     A --> PC45
>     C --> PC72
> ```
> 
> ### Ruta de Aprendizaje Recomendada
> 
> |Nivel|Contenido|Tiempo Estimado|
> |---|---|---|
> |**1. Fundamentos**|PC-4.6 Secciones 1-3|2-3 horas lectura|
> |**2. Grano Base**|NPE-4.6.1 (Quinua) + NTA-4.6.4 (Procesamiento)|3-4 horas|
> |**3. Proteína**|NPE-4.6.3 (Chocho-Tarwi)|2-3 horas|
> |**4. Diversificación**|NPE-4.6.2, NTA-4.6.5, NTA-4.6.6|4-5 horas|
> |**5. Sistema Completo**|NTA-4.6.7 (Chakra Andina) + Simulador|3-4 horas|
> |**TOTAL**|Dominio básico del sistema|15-20 horas|


### 1.3 Prerrequisitos y Conocimientos Previos

> [!tip]- 📚 LO QUE NECESITAS SABER ANTES (Expandir)
> 
> |Concepto|Vínculo|Importancia|¿Por Qué?|
> |---|---|---|---|
> |Tubérculos andinos|[[PC-4.5]]|Fundamental|Sistema integrado chakra|
> |Diseño de huerto|[[PC-3.2]]|Importante|Rotación con tubérculos|
> |Preparación de suelos|[[PC-3.1]]|Importante|Suelos andinos específicos|
> |Calendario lunar|[[NTA-Calendario-Lunar]]|Útil|Tradición de siembra|
> |Producción de cuyes|[[PC-7.2]]|Complementario|Ciclo de nutrientes|
> 
> ### Conocimientos Prácticos Mínimos
> 
> Antes de implementar este sistema, deberías poder:
> 
> - ✅ Identificar las estaciones andinas (seca vs lluviosa)
> - ✅ Reconocer señales de helada inminente
> - ✅ Usar herramientas básicas (azadón, hoz, trillo)
> - ✅ Preparar abono orgánico (compost, guano)
> - ✅ Leer el cielo y las plantas para predecir clima

---

## 🎯 2.0 FUNDAMENTO ESTRATÉGICO

### 2.1 ¿Por Qué Granos Andinos para Supervivencia?

> [!success]- 💡 EL TESORO NUTRICIONAL DE LOS ANDES
> 
> Los granos andinos son considerados **superalimentos** por la ciencia moderna, pero fueron la base de la alimentación de civilizaciones que construyeron imperios sin conocer el hambre.
> 
>  
> 
> ```
> COMPARACIÓN NUTRICIONAL: GRANOS ANDINOS VS CEREALES COMUNES
> ═══════════════════════════════════════════════════════════════
> 
>     PROTEÍNA (g/100g grano seco)
>     ─────────────────────────────────────────────────────────
>     Chocho         ████████████████████████████████████ 44-47
>     Quinua         ████████████████ 14-16
>     Amaranto       ██████████████ 13-15
>     Cañihua        ████████████████ 14-18
>     Maíz andino    ██████████ 9-10
>     ────────────────────────────────────────
>     Trigo          ████████████ 11-13
>     Arroz          ██████ 6-8
>     
>     AMINOÁCIDOS ESENCIALES (Lisina mg/g proteína)
>     ─────────────────────────────────────────────────────────
>     Quinua         ████████████████████████████████ 68
>     Amaranto       ██████████████████████████████ 63
>     Chocho         █████████████████████████████ 61
>     ────────────────────────────────────────
>     Trigo          █████████████ 27 ← Deficiente
>     Maíz           █████████ 18 ← Muy deficiente
>     
>     NOTA: La lisina es el aminoácido limitante en cereales.
>           Los granos andinos tienen perfil proteico COMPLETO.
>     
> ═══════════════════════════════════════════════════════════════
> ```
> 
> ### Los "Cuatro Pilares" de la Subsistencia Andina de Granos
> 
> |Pilar|Grano Principal|Rol|Característica Única|
> |---|---|---|---|
> |🌾 **ENERGÍA**|Quinua|Carbohidratos + proteína completa|Tolera hasta -4°C|
> |🌻 **PROTEÍNA**|Chocho/Tarwi|Máxima proteína vegetal (44%)|Fija nitrógeno al suelo|
> |🌽 **VERSATILIDAD**|Maíz andino|Múltiples usos (choclo, mote, tostado)|Asociable con fréjol|
> |🌱 **RESILIENCIA**|Cañihua|Cultivo de emergencia en altura extrema|Crece hasta 4,200 msnm|


### 2.2 Zonas de Aplicación en Ecuador

> [!note]- 🗺️ MAPA DE ZONAS ANDINAS DE ECUADOR (Expandir)
> 
>  
> 
> ```
> ZONAS DE APLICACIÓN DEL PC-4.6 EN ECUADOR
> ═══════════════════════════════════════════════════════════════
> 
>                      COLOMBIA
>                         ▲
>                        ╱ ╲
>     ┌─────────────────╱───╲────────────────────┐
>     │               ╱     ╲                    │
>     │   COSTA     ╱ CARCHI ╲     AMAZONÍA     │
>     │            ╱  ⛰️⛰️⛰️  ╲                  │
>     │           ╱ IMBABURA  ╲                  │
>     │          ╱   ⛰️⛰️⛰️    ╲                 │
>     │         ╱  PICHINCHA   ╲                 │
>     │        ╱    ⛰️⛰️⛰️      ╲                │
>     │       ╱   COTOPAXI      ╲               │
>     │      ╱     ⛰️⛰️⛰️        ╲              │
>     │     ╱   TUNGURAHUA       ╲             │
>     │    ╱      ⛰️⛰️⛰️          ╲            │
>     │   ╱    CHIMBORAZO         ╲           │
>     │  ╱       ⛰️⛰️⛰️            ╲          │
>     │ ╱      BOLÍVAR             ╲         │
>     │╱        ⛰️⛰️                 ╲        │
>     │        CAÑAR                 ╲       │
>     │         ⛰️⛰️⛰️                ╲      │
>     │        AZUAY                  ╲     │
>     │         ⛰️⛰️⛰️                 ╲    │
>     │        LOJA                    ╲   │
>     │         ⛰️⛰️                    ╲  │
>     └──────────────────────────────────╲──┘
>                                         ╲
>                       PERÚ               ╲
>     
>     LEYENDA:
>     ⛰️ = Zona de aplicación directa del PC-4.6
>     
>     PISOS ALTITUDINALES:
>     ▓▓▓ 2000-2800 msnm: Maíz, amaranto
>     ███ 2800-3500 msnm: Quinua, chocho, maíz altura
>     ░░░ 3500-4200 msnm: Cañihua, quinua de altura
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> ### Caracterización de Zonas por Pisos Ecológicos
> 
> |Piso|Altitud|Temp. Media|Precipitación|Granos Principales|Riesgos|
> |---|---|---|---|---|---|
> |**Valle templado**|2000-2500 m|14-18°C|600-1000 mm|Maíz, amaranto|Sequía|
> |**Valle interandino**|2500-3200 m|10-14°C|500-800 mm|Quinua, chocho, maíz|Heladas ocasionales|
> |**Páramo bajo**|3200-3600 m|8-12°C|800-1200 mm|Quinua, chocho, cañihua|Heladas frecuentes|
> |**Páramo alto**|3600-4200 m|4-8°C|600-1000 mm|Cañihua, quinua amarga|Heladas severas, granizo|
> 
> ### Distribución Provincial de Cultivos
> 
> |Provincia|Quinua|Chocho|Maíz|Amaranto|Cañihua|
> |---|---|---|---|---|---|
> |**Carchi**|✓✓|✓✓✓|✓✓|✓|-|
> |**Imbabura**|✓✓✓|✓✓|✓✓✓|✓✓|-|
> |**Pichincha**|✓✓|✓✓|✓✓|✓✓|-|
> |**Cotopaxi**|✓✓✓|✓✓✓|✓✓|✓|✓|
> |**Tungurahua**|✓✓|✓✓|✓✓|✓|-|
> |**Chimborazo**|✓✓✓|✓✓✓|✓|✓|✓✓|
> |**Bolívar**|✓✓|✓|✓✓✓|✓|-|
> |**Cañar**|✓✓|✓✓|✓✓|✓|-|
> |**Azuay**|✓✓|✓|✓✓|✓|-|
> |**Loja**|✓|✓|✓✓✓|✓✓|-|
> 
> _Leyenda: ✓ = Cultivo menor, ✓✓ = Cultivo importante, ✓✓✓ = Zona principal_


### 2.3 Los Granos Clave y su Jerarquía

> [!example]- 📊 MATRIZ DE GRANOS ANDINOS PRIORITARIOS (Expandir)
> 
> #### Clasificación por Importancia Estratégica
> 
> |Nivel|Grano|Razón de Prioridad|% Área Sugerido|
> |---|---|---|---|
> |**CRÍTICO**|Quinua|Proteína completa, versatilidad, almacenamiento|30-40%|
> |**ESENCIAL**|Chocho/Tarwi|Máxima proteína, fija nitrógeno|20-25%|
> |**IMPORTANTE**|Maíz andino|Versatilidad culinaria, tradición|25-30%|
> |**COMPLEMENTARIO**|Amaranto, Cañihua|Diversificación, nichos extremos|10-15%|
> 
> #### Tabla Comparativa Completa
> 
> |Característica|QUINUA|CHOCHO|MAÍZ ANDINO|AMARANTO|CAÑIHUA|
> |---|---|---|---|---|---|
> |**Proteína (%)**|14-16|44-47|9-10|13-15|14-18|
> |**Ciclo (meses)**|5-8|6-8|6-9|4-6|4-5|
> |**Altitud óptima**|2800-3600|2800-3600|2200-3200|2000-3200|3500-4200|
> |**Tolerancia helada**|-4°C|-6°C|-2°C|-2°C|-8°C|
> |**Rendimiento (kg/ha)**|800-2000|800-1500|1500-4000|1000-2000|500-1000|
> |**Almacenamiento**|3-5 años|2-3 años|2-4 años|3-5 años|3-5 años|
> |**Procesamiento**|Lavado (saponinas)|Desamargado (5-7 días)|Simple|Simple|Simple|
> |**Dificultad**|Media|Alta|Baja|Baja|Baja|
> 
> #### Rendimientos Comparativos
> 
>  
> 
> ```
> PRODUCCIÓN POR HECTÁREA (kg grano seco)
> ═══════════════════════════════════════════════════════════════
> 
>     Maíz andino       ████████████████████████████████████ 3000-4000
>     Amaranto          ████████████████████ 1500-2000
>     Quinua            ████████████████ 1200-2000
>     Chocho            ████████████ 1000-1500
>     Cañihua           ████████ 600-1000
>     
>     Nota: Rendimientos en agricultura de subsistencia
>           con buen manejo orgánico
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> #### Valor Calórico por Grano
> 
>  
> 
> ```
> CALORÍAS POR 100g DE GRANO SECO
> ═══════════════════════════════════════════════════════════════
> 
>     Chocho (seco)     █████████████████████████████████████ 450 kcal
>     Amaranto          █████████████████████████████████████ 370 kcal
>     Maíz andino       ███████████████████████████████████ 365 kcal
>     Quinua            ████████████████████████████████ 368 kcal
>     Cañihua           ███████████████████████████████ 340 kcal
>     
>     NOTA: El chocho cocido/desamargado tiene ~140 kcal/100g
>           debido a la absorción de agua
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> #### Aporte Nutricional Único de Cada Grano
> 
> |Grano|Nutriente Destacado|Importancia|
> |---|---|---|
> |**Quinua**|Aminoácidos esenciales completos|Única proteína vegetal completa|
> |**Chocho**|44% proteína + 18% grasa saludable|Reemplaza carne y aceite|
> |**Maíz**|Carbohidratos + fibra|Energía de liberación lenta|
> |**Amaranto**|Escualeno + lisina alta|Antioxidante, piel, cabello|
> |**Cañihua**|Hierro + fibra + tolerancia extrema|Previene anemia, alimento de emergencia|
> 
> > [!success] 💡 CONCLUSIÓN ESTRATÉGICA
> > 
> > **La combinación de quinua + chocho proporciona proteína completa de alta calidad comparable a la carne.** En un escenario sin acceso a proteína animal, estos dos granos son literalmente la diferencia entre desnutrición y supervivencia saludable.
> > 
> > **Estrategia recomendada:** Quinua + Chocho como pilares, maíz para versatilidad, amaranto y cañihua para diversificación y nichos extremos.


### 2.4 El Modelo de la Chakra Andina: Filosofía Central

> [!quote] 📜 LA SABIDURÍA DE LA CHAKRA  
> _"La chakra no es un campo, es un ser vivo. La quinua protege al maíz del viento. El chocho regala fuerza a la tierra. La papa descansa bajo la sombra del maíz. Cuando cosechas uno, otro está creciendo. Cuando uno falla, otro sostiene. Así enseñaron los abuelos: nunca sembrar uno solo."_  
> — Tradición Kichwa de Chimborazo

> [!abstract] 📖 DEFINICIÓN DE CHAKRA ANDINA
> 
> **Chakra** (del kichwa _chacra_, _chakra_): Sistema agrícola tradicional andino caracterizado por:
> 
> 1. **Policultivo rotativo**: Granos + tubérculos + leguminosas en el mismo terreno
> 2. **Rotación plurianual**: Ciclos de 3-7 años que restauran el suelo
> 3. **Integración vertical**: Uso de pisos ecológicos (valle + ladera + altura)
> 4. **Asociación temporal**: Siembras escalonadas que aseguran cosecha continua
> 5. **Ciclo cerrado**: Animales (cuyes, llamas) + cultivos en mutuo beneficio
> 
> Este modelo contrasta con el monocultivo industrial y representa **más de 7,000 años de adaptación humana a los Andes**.

> [!note]- 🌾 SISTEMA DE ROTACIÓN TRADICIONAL ANDINA (Expandir)
> 
>  
> 
> ```
> ROTACIÓN CLÁSICA EN CHAKRA (Ciclo de 5-7 años)
> ═══════════════════════════════════════════════════════════════
> 
>     AÑO 1: PAPA (Tubérculo de apertura)
>     ────────────────────────────────────
>     • Rompe el suelo compactado
>     • Aprovecha nutrientes acumulados
>     • Deja suelo suelto para siguiente cultivo
>     
>            ┌─────────────────────────────┐
>            │  🥔🥔🥔🥔🥔🥔🥔🥔🥔🥔🥔🥔🥔  │
>            │  PAPA + OCA + MELLOCO       │
>            └─────────────────────────────┘
>     
>     AÑO 2: GRANOS (Quinua, Chocho)
>     ────────────────────────────────────
>     • Aprovecha suelo suelto de papa
>     • Chocho fija nitrógeno
>     • Quinua tolera menor fertilidad
>     
>            ┌─────────────────────────────┐
>            │  🌾🌾🌾  +  🫘🫘🫘            │
>            │  QUINUA  +  CHOCHO          │
>            └─────────────────────────────┘
>     
>     AÑO 3: MAÍZ + FRÉJOL
>     ────────────────────────────────────
>     • Maíz usa nitrógeno fijado por chocho
>     • Fréjol aporta más nitrógeno
>     • Asociación clásica andina
>     
>            ┌─────────────────────────────┐
>            │  🌽🫛🌽🫛🌽🫛🌽🫛🌽🫛         │
>            │  MAÍZ + FRÉJOL              │
>            └─────────────────────────────┘
>     
>     AÑO 4: CEREALES MENORES / CEBADA
>     ────────────────────────────────────
>     • Cultivo menos exigente
>     • Aprovecha fertilidad residual
>     • Paja para animales y acolchado
>     
>     AÑO 5-6: DESCANSO / PASTURA
>     ────────────────────────────────────
>     • Animales pastorean y abonan
>     • Vegetación natural recupera estructura
>     • Preparación para nuevo ciclo
>     
>     AÑO 7: REINICIA CON PAPA
>     ────────────────────────────────────
>     
>     ═══════════════════════════════════════════════════════════
>     
>     PRINCIPIO CLAVE:
>     "Después de leguminosa (chocho, fréjol, haba)
>      siempre siembra algo que necesite nitrógeno"
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> ### Beneficios del Sistema de Chakra vs Monocultivo
> 
> |Aspecto|Chakra Andina|Monocultivo|
> |---|---|---|
> |**Biodiversidad**|Alta (8-15 especies)|Baja (1 especie)|
> |**Fertilidad**|Automantenida (leguminosas)|Agotamiento (requiere insumos)|
> |**Plagas**|Confundidas, controladas|Explosivas|
> |**Riesgo climático**|Distribuido|Concentrado|
> |**Nutrición familiar**|Completa y variada|Deficiente|
> |**Trabajo**|Distribuido todo el año|Concentrado en épocas|
> |**Semillas**|Autoabastecimiento|Dependencia externa|
> |**Sostenibilidad**|Milenios|5-10 años|


### 2.5 Integración con Tubérculos Andinos (PC-4.5)

> [!tip]- 🔗 SINERGIA GRANOS + TUBÉRCULOS (Expandir)
> 
> Los granos andinos no funcionan aislados; son parte de un sistema mayor con tubérculos:
> 
>  
> 
> ```
> COMPLEMENTARIEDAD NUTRICIONAL
> ═══════════════════════════════════════════════════════════════
> 
>     TUBÉRCULOS (PC-4.5)          GRANOS (PC-4.6)
>     ─────────────────────        ─────────────────────
>     • Carbohidratos              • Proteínas
>     • Potasio                    • Hierro
>     • Vitamina C                 • Calcio
>     • Energía rápida             • Energía sostenida
>     • Cosecha fresca             • Almacenamiento largo
>     
>                    DIETA COMPLETA
>                         ▼
>     ┌─────────────────────────────────────────────────────┐
>     │                                                     │
>     │    DESAYUNO: Colada de quinua + papa cocida        │
>     │    ALMUERZO: Locro de papa + chocho + maíz tostado │
>     │    CENA: Sopa de cebada + melloco + huevo          │
>     │                                                     │
>     │    = Proteína completa + carbohidratos + vitaminas │
>     │                                                     │
>     └─────────────────────────────────────────────────────┘
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> #### Rotación Integrada Granos-Tubérculos
> 
> |Año|Cultivo Principal|Por qué en Este Orden|
> |---|---|---|
> |1|Papa + oca + melloco|Rompe suelo, usa fertilidad acumulada|
> |2|Quinua|Aprovecha suelo suelto, tolera menos fertilidad|
> |3|Chocho|Fija nitrógeno para el siguiente|
> |4|Maíz + fréjol|Usa el nitrógeno fijado|
> |5|Papa (nuevo ciclo) o descanso|Según estado del suelo|
> 
> #### Asociaciones en el Mismo Terreno
> 
> |Asociación|Beneficio Mutuo|
> |---|---|
> |**Maíz + fréjol + calabaza**|"Tres hermanas" andinas: soporte, nitrógeno, cobertura|
> |**Quinua + tarwi en bordes**|Tarwi repele plagas de quinua|
> |**Papa + quinua en surcos alternos**|Diferentes profundidades de raíz|
> |**Maíz + chocho intercalado**|Chocho fija N para maíz|

> [!note]- 🖼️ IMAGEN: Chakra Andina Tradicional
> 
> ![](Pasted%20image%2020260115142243.png)
---
## 🔬 3.0 FUNDAMENTO CIENTÍFICO Y ESTRATÉGICO

### 3.1 Climatología Andina del Ecuador

> [!abstract] 🔬 LA CIENCIA DEL CLIMA DE ALTURA
> 
> El clima andino ecuatoriano es único en el mundo: estamos en el ecuador geográfico pero a gran altitud. Esto crea condiciones que ningún otro lugar del planeta tiene, y los granos andinos evolucionaron específicamente para aprovecharlas.
> 
> **Características únicas:**
> 
> - Día y noche casi iguales todo el año (12 horas luz)
> - Radiación solar intensa (menor atmósfera que filtrar)
> - Temperatura determinada por altitud, no por estación
> - Dos épocas marcadas: lluviosa y seca

> [!note]- 🌦️ PATRONES CLIMÁTICOS DE LA SIERRA ECUATORIANA (Expandir)
> 
> #### Variación de Temperatura por Altitud
> 
>  
> 
> ```
> GRADIENTE TÉRMICO EN LOS ANDES ECUATORIANOS
> ═══════════════════════════════════════════════════════════════
> 
>     ALTITUD        TEMP. MEDIA      TIPO DE CLIMA
>     ─────────────────────────────────────────────────────────
>     
>     4500 m ┤       2-6°C          GLACIAR / PÁRAMO ALTO
>            │       ❄️❄️❄️           Heladas casi diarias
>            │                       Solo cañihua y pastos
>     4000 m ┤       
>            │       6-10°C         PÁRAMO BAJO
>     3600 m ┤       ❄️❄️             Heladas frecuentes
>            │                       Cañihua, quinua amarga
>            │       
>     3200 m ┤       10-14°C        ZONA ALTA DE GRANOS
>            │       ❄️               Heladas ocasionales
>            │                       Quinua, chocho, papa
>     2800 m ┤       
>            │       12-16°C        ZONA ÓPTIMA DE GRANOS
>     2400 m ┤       ☀️               Heladas raras
>            │                       Todos los granos andinos
>            │       
>     2000 m ┤       16-20°C        VALLE TEMPLADO
>            │       ☀️☀️              Sin heladas
>            │                       Maíz, amaranto
>     
>     ─────────────────────────────────────────────────────────
>     REGLA: Por cada 200m de ascenso, temperatura baja ~1°C
>     
> ═══════════════════════════════════════════════════════════════
> ```
> 
> #### Estaciones en la Sierra Ecuatoriana
> 
> |Período|Nombre Local|Característica|Actividad Agrícola|
> |---|---|---|---|
> |**Oct-May**|Invierno/Lluvias|Precipitación 60-80% anual|Siembra y crecimiento|
> |**Jun-Sep**|Verano/Seco|Poca lluvia, vientos, heladas|Cosecha y secado|
> |**Sep-Oct**|Transición|Lluvias irregulares iniciando|Preparación de suelo|
> |**May-Jun**|Transición|Lluvias terminando|Cosecha tardía|
> 
> #### Régimen de Lluvias
> 
>  
> 
> ```
> PRECIPITACIÓN MENSUAL - SIERRA CENTRAL ECUADOR
> ═══════════════════════════════════════════════════════════════
> 
>     Precipitación (mm)
>     
>     150│            ████
>        │         ████████
>     120│      ████████████
>        │   ████████████████
>      90│████████████████████
>        │████████████████████████
>      60│████████████████████████░░░░
>        │████████████████████████░░░░░░░░
>      30│████████████████████████░░░░░░░░░░░░
>        │████████████████████████░░░░░░░░░░░░░░░░
>       0┼──┬──┬──┬──┬──┬──┬──┬──┬──┬──┬──┬──┬──
>         E  F  M  A  M  J  J  A  S  O  N  D
>         
>     ████ = Época lluviosa (Invierno andino)
>     ░░░░ = Época seca (Verano andino)
>     
>     NOTA: Patrón varía entre Sierra Norte, Central y Sur
>           Norte: Más lluvia, menos marcada la sequía
>           Sur: Más seco en general
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> #### El Fenómeno de las Heladas
> 
> |Tipo de Helada|Temperatura|Época|Daño Potencial|Cultivos Afectados|
> |---|---|---|---|---|
> |**Helada suave**|0 a -2°C|Jun-Sep (noches)|Daño foliar leve|Maíz, amaranto|
> |**Helada moderada**|-2 a -4°C|Jul-Ago|Daño severo a sensibles|Maíz, fréjol|
> |**Helada fuerte**|-4 a -6°C|Jul-Ago (madrugada)|Pérdida de cultivos sensibles|Solo toleran quinua, chocho|
> |**Helada extrema**|< -6°C|Ocasional|Daño generalizado|Solo cañihua sobrevive|
> 
>  
> 
> ```
> PREDICCIÓN TRADICIONAL DE HELADAS
> ═══════════════════════════════════════════════════════════════
> 
>     SEÑALES DE HELADA INMINENTE (misma noche):
>     
>     ✓ Cielo completamente despejado al atardecer
>     ✓ Viento calma total después de las 6pm
>     ✓ Estrellas brillan con intensidad inusual
>     ✓ Frío intenso antes de las 8pm
>     ✓ Rocío abundante temprano (se congelará)
>     
>     SEÑALES DE HELADA EN PRÓXIMOS DÍAS:
>     
>     ✓ Luna llena o cercana a llena en época seca
>     ✓ Cerros "limpios" (sin nubes) varios días
>     ✓ Viento del norte sostenido
>     ✓ Animales buscan refugio temprano
>     
>     PROTECCIÓN DE EMERGENCIA:
>     
>     • Riego por la tarde (agua libera calor al congelarse)
>     • Humo antes del amanecer (capa de humo retiene calor)
>     • Cubrir plantas jóvenes con paja o tela
>     • Amontonar tierra alrededor de tallos (aporque)
> 
> ═══════════════════════════════════════════════════════════════
> ```


### 3.2 Suelos Andinos: Características y Manejo

> [!note]- 🌍 TIPOS DE SUELOS DE LA SIERRA ECUATORIANA (Expandir)
> 
> #### La Riqueza Volcánica
> 
>  
> 
> ```
> ORIGEN DE LOS SUELOS ANDINOS ECUATORIANOS
> ═══════════════════════════════════════════════════════════════
> 
>     Los suelos de la Sierra ecuatoriana son principalmente
>     de origen VOLCÁNICO (andisoles), lo que les da:
>     
>     VENTAJAS:
>     ┌─────────────────────────────────────────────────────┐
>     │ ✓ Alta fertilidad natural (minerales volcánicos)   │
>     │ ✓ Buena retención de agua                          │
>     │ ✓ Estructura suelta, fácil de trabajar             │
>     │ ✓ pH generalmente favorable (5.5-7.0)              │
>     │ ✓ Alto contenido de materia orgánica en altura     │
>     └─────────────────────────────────────────────────────┘
>     
>     DESAFÍOS:
>     ┌─────────────────────────────────────────────────────┐
>     │ ⚠️ Fijación de fósforo (alofanos retienen P)        │
>     │ ⚠️ Erosión en pendientes (lluvia intensa)           │
>     │ ⚠️ Compactación si se trabaja mojado                │
>     │ ⚠️ Acidificación en páramos (pH <5.5)               │
>     └─────────────────────────────────────────────────────┘
>     
>     COMPARACIÓN CON OTROS SUELOS:
>     
>     Suelo andino ecuatoriano     vs    Suelo templado típico
>     ─────────────────────────────────────────────────────────
>     Fertilidad natural: ALTA           Media
>     Trabajo necesario: MEDIO           Alto
>     Respuesta a abono: ALTA            Media
>     Riesgo erosión: ALTO               Medio
> 
> ═══════════════════════════════════════════════════════════════
> ```
> 
> #### Tipos de Suelo por Zona
> 
> |Zona Ecológica|Tipo Predominante|pH|Materia Orgánica|Cultivos Óptimos|
> |---|---|---|---|---|
> |**Páramo alto**|Andosoles húmicos|4.5-5.5|Muy alta (8-15%)|Cañihua, pastos|
> |**Páramo bajo**|Andosoles|5.0-6.0|Alta (5-8%)|Quinua, chocho, papa|
> |**Valle interandino**|Andosoles/Mollisoles|5.5-7.0|Media (3-5%)|Todos los granos|
> |**Laderas secas**|Inceptisoles|6.0-7.5|Baja (2-3%)|Maíz, amaranto|
> |**Valles bajos**|Mollisoles|6.5-7.5|Media (3-5%)|Maíz, amaranto|
> 
> #### Indicadores Naturales de Calidad del Suelo
> 
>  
> 
> ```
> PLANTAS INDICADORAS EN LA SIERRA
> ═══════════════════════════════════════════════════════════════
> 
>     SUELO FÉRTIL Y BIEN DRENADO:
>     ✓ Chilca (Baccharis) abundante
>     ✓ Ortiga (Urtica) vigorosa
>     ✓ Marco (Ambrosia) en bordes
>     ✓ Hierba buena silvestre
>     ✓ Lombrices abundantes al cavar
>     
>     SUELO POBRE O DEGRADADO:
>     ✗ Sigse/Cortadera (Cortaderia) dominante
>     ✗ Paja de páramo invadiendo zonas bajas
>     ✗ Helechos abundantes
>     ✗ Suelo desnudo visible
>     ✗ Costras superficiales
>     
>     SUELO MUY ÁCIDO (pH < 5.5):
>     • Musgos abundantes
>     • Almohadillas de páramo bajando
>     • Poco crecimiento de cultivos
>     
>     SUELO MAL DRENADO:
>     • Totora, juncos
>     • Berro silvestre
>     • Manchas grises al cavar
>     
> ═══════════════════════════════════════════════════════════════
> ```
> 
> #### Manejo de Suelos para Granos Andinos
> 
> |Problema|Causa|Solución Low-Tech|
> |---|---|---|
> |**Acidez**|Páramo, lluvia|Cal agrícola 1-2 ton/ha, ceniza de fogón|
> |**Baja fertilidad**|Uso continuo|Rotación con chocho (fija N), guano, compost|
> |**Erosión**|Pendiente + lluvia|Terrazas, curvas de nivel, cobertura permanente|
> |**Compactación**|Pisoteo, trabajo mojado|No trabajar mojado, arado con yunta, abono orgánico|
> |**Fósforo fijo**|Alofanos volcánicos|Guano de isla, huesos molidos, micorrizas|
> |**Sequía estacional**|Época seca prolongada|Acolchado, surcos profundos, siembra temprana|


### 3.3 Pisos Ecológicos y Distribución de Cultivos

> [!example]- 🏔️ SISTEMA DE PISOS ECOLÓGICOS ANDINOS (Expandir)
> 
> #### El Concepto de Verticalidad Andina
> 
> Los pueblos andinos desarrollaron un sistema único de aprovechamiento de múltiples pisos ecológicos. Una familia tradicional podía tener parcelas en diferentes altitudes para diversificar producción y riesgo.
> 
>  
> 
> ```
> PISOS ECOLÓGICOS Y CULTIVOS EN ECUADOR
> ═══════════════════════════════════════════════════════════════
> 
>     ALTITUD    PISO ECOLÓGICO           GRANOS ANDINOS
>     ─────────────────────────────────────────────────────────
>     
>     4500 m ─┬─ SUPERPÁRAMO            (Sin cultivos)
>             │   Glaciares, roca
>             │
>     4000 m ─┼─ PÁRAMO ALTO            CAÑIHUA
>             │   Pajonales, frío        (único grano viable)
>             │   extremo
>             │
>     3600 m ─┼─ PÁRAMO BAJO            QUINUA AMARGA
>             │   Pajonal + arbustos     CAÑIHUA
>             │                          PAPA NATIVA
>             │
>     3200 m ─┼─ ZONA ALTA              QUINUA (óptimo)
>             │   Cultivos de altura     CHOCHO (óptimo)
>             │                          PAPA
>             │
>     2800 m ─┼─ ZONA MEDIA             QUINUA
>             │   Óptima para granos     CHOCHO
>             │                          MAÍZ DE ALTURA
>             │                          AMARANTO
>             │
>     2400 m ─┼─ VALLE INTERANDINO      MAÍZ (óptimo)
>             │   Clima templado         AMARANTO (óptimo)
>             │                          FRÉJOL
>             │
>     2000 m ─┼─ VALLE BAJO             MAÍZ
>             │   Templado-cálido        AMARANTO
>             │                          Frutales
>     
> ═══════════════════════════════════════════════════════════════
> ```
> 
> #### Distribución Óptima de Granos por Altitud
> 
> |Grano|Altitud Mínima|Altitud Óptima|Altitud Máxima|Tolerancia Frío|
> |---|---|---|---|---|
> |**Cañihua**|3500 m|3800-4000 m|4200 m|Excelente (-8°C)|
> |**Quinua amarga**|3200 m|3500-3800 m|4000 m|Muy buena (-6°C)|
> |**Quinua dulce**|2500 m|2800-3400 m|3600 m|Buena (-4°C)|
> |**Chocho**|2600 m|2800-3400 m|3600 m|Buena (-6°C)|
> |**Maíz altura**|2200 m|2600-3000 m|3200 m|Moderada (-2°C)|
> |**Amaranto**|1800 m|2200-2800 m|3200 m|Baja (-2°C)|
> 
> #### Estrategia de Múltiples Pisos
> 
>  
> 
> ```
> MODELO DE FAMILIA CON PARCELAS EN DIFERENTES PISOS
> ═══════════════════════════════════════════════════════════════
> 
>     PARCELA ALTA (3400 m) - 0.5 ha
>     ┌─────────────────────────────────────────┐
>     │  QUINUA + CHOCHO                        │
>     │  Siembra: Octubre                       │
>     │  Cosecha: Junio-Julio                   │
>     │  Reserva de emergencia                  │
>     └─────────────────────────────────────────┘
>                    │
>                    ▼ (30 min caminando)
>     
>     PARCELA MEDIA (2900 m) - 1 ha
>     ┌─────────────────────────────────────────┐
>     │  PAPA + MAÍZ + FRÉJOL                   │
>     │  Producción principal                   │
>     │  Rotación anual                         │
>     │  Vivienda familiar                      │
>     └─────────────────────────────────────────┘
>                    │
>                    ▼ (1 hora caminando)
>     
>     PARCELA BAJA (2400 m) - 0.5 ha
>     ┌─────────────────────────────────────────┐
>     │  MAÍZ + AMARANTO + FRUTALES             │
>     │  Clima más benigno                      │
>     │  Menos riesgo de heladas                │
>     │  Diversificación                        │
>     └─────────────────────────────────────────┘
>     
>     BENEFICIO: Si helada destruye parcela alta,
>                parcela baja sobrevive (y viceversa)
> 
> ═══════════════════════════════════════════════════════════════
> ```

---
## 4.0 EL SISTEMA DE CHAKRA ANDINA

### 4.1 Concepto y Filosofía

> [!quote] Sabiduría Ancestral  
> _"La chakra no es solo un terreno, es un organismo vivo donde conversan el cielo, la tierra, el agua y las semillas"_  
> — Sabiduría Kichwa de Chimborazo

> [!abstract]+ ¿Qué es la Chakra Andina?
> 
> La **chakra** es el sistema agrícola tradicional andino que integra múltiples cultivos, animales y prácticas en un espacio productivo holístico. No es simplemente un "huerto" o "parcela", sino un **ecosistema diseñado** que imita la diversidad natural de los Andes.
> 
> **Principios fundamentales:**
> 
> 1. **Diversidad obligatoria**: Nunca monocultivo
> 2. **Rotación continua**: Cada cultivo prepara el suelo para el siguiente
> 3. **Estratificación vertical**: Cultivos altos, medios y rastreros juntos
> 4. **Integración animal**: Cuyes, aves, camélidos aportan fertilidad
> 5. **Ciclos cerrados**: Los residuos de uno alimentan a otro
> 6. **Reservas**: Siempre guardar semillas y excedentes


# 🌾 4.2 Diseño Espacial de la Chakra de Granos Andinos


> [!abstract]- **📍 Diseño Espacial - Modelo de Chakra Andina para Granos (2000 m²)**
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║            MODELO DE CHAKRA ANDINA PARA GRANOS (2000 m²)                      ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  N                                                                            ║
> ║  ↑           ╔═══════════════════════════════════════════════════════╗       ║
> ║  │           ║                    CORTINA ROMPEVIENTOS               ║       ║
> ║              ║    (Quinua alta + Lupinos nativos + Chilca)           ║       ║
> ║              ╠═══════════════════════════════════════════════════════╣       ║
> ║              ║         │         │         │         │               ║       ║
> ║              ║  LOTE 1 │  LOTE 2 │  LOTE 3 │  LOTE 4 │   LOTE 5     ║       ║
> ║              ║  QUINUA │  CHOCHO │  MAÍZ   │ DESCANSO│  TUBÉRCULOS  ║       ║
> ║              ║  (400m²)│  (350m²)│  (400m²)│  (300m²)│   (350m²)    ║       ║
> ║              ║         │         │         │         │               ║       ║
> ║              ║  ◦◦◦◦◦◦ │  ⬡⬡⬡⬡⬡⬡ │  ┃┃┃┃┃┃ │  ≈≈≈≈≈≈ │   ○○○○○○     ║       ║
> ║              ║  ◦◦◦◦◦◦ │  ⬡⬡⬡⬡⬡⬡ │  ┃┃┃┃┃┃ │  ≈≈≈≈≈≈ │   ○○○○○○     ║       ║
> ║              ║  ◦◦◦◦◦◦ │  ⬡⬡⬡⬡⬡⬡ │  ┃┃┃┃┃┃ │  ≈≈≈≈≈≈ │   ○○○○○○     ║       ║
> ║              ║  ◦◦◦◦◦◦ │  ⬡⬡⬡⬡⬡⬡ │  ┃┃┃┃┃┃ │  ABONO  │   ○○○○○○     ║       ║
> ║              ║         │         │  +fréjol│  VERDE  │               ║       ║
> ║              ╠═════════╧═════════╧═════════╧═════════╧═══════════════╣       ║
> ║              ║                      CAMINO CENTRAL                   ║       ║
> ║              ╠═══════════════════════════════════════════════════════╣       ║
> ║              ║         │              │                │             ║       ║
> ║              ║  LOTE 6 │    LOTE 7    │    LOTE 8      │   LOTE 9   ║       ║
> ║              ║ AMARANTO│   CAÑIHUA    │   HUERTO       │   CUYES    ║       ║
> ║              ║  (100m²)│    (50m²)    │  MEDICINAL     │   (50m²)   ║       ║
> ║              ║         │              │    (100m²)     │            ║       ║
> ║              ║  ●●●●●● │   ∴∴∴∴∴∴     │  ┌───────────┐ │   ╔══════╗ ║       ║
> ║              ║  ●●●●●● │   ∴∴∴∴∴∴     │  │ Manzanilla│ │   ║GALPÓN║ ║       ║
> ║              ║  ●●●●●● │   ∴∴∴∴∴∴     │  │ Ruda      │ │   ║cuyes ║ ║       ║
> ║              ║         │              │  │ Ortiga    │ │   ║      ║ ║       ║
> ║              ║         │              │  └───────────┘ │   ╚══════╝ ║       ║
> ║              ╠═══════════════════════════════════════════════════════╣       ║
> ║              ║                   ACEQUIA / CANAL DE RIEGO            ║       ║
> ║              ╚═══════════════════════════════════════════════════════╝       ║
> ║                                                                               ║
> ║  LEYENDA:                                                                     ║
> ║  ◦ Quinua    ⬡ Chocho    ┃ Maíz+fréjol    ○ Tubérculos    ● Amaranto         ║
> ║  ∴ Cañihua   ≈ Abono verde/descanso                                          ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝

# 🔄 4.3 Sistema de Rotación de la Chakra

> [!example]- **📅 Rotación Quinquenal de la Chakra - Diagrama de Ciclo**
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                    ROTACIÓN QUINQUENAL DE LA CHAKRA                           ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  La rotación sigue el principio: "Lo que un cultivo quita, el siguiente      ║
> ║  lo devuelve"                                                                 ║
> ║                                                                               ║
> ║  AÑO 1        AÑO 2        AÑO 3        AÑO 4        AÑO 5                   ║
> ║  ══════       ══════       ══════       ══════       ══════                   ║
> ║                                                                               ║
> ║  LOTE 1:                                                                      ║
> ║  ┌──────┐    ┌──────┐    ┌──────┐    ┌──────┐    ┌──────┐                    ║
> ║  │QUINUA│ →  │CHOCHO│ →  │MAÍZ  │ →  │PAPAS │ →  │DESCAN│                    ║
> ║  └──────┘    └──────┘    └──────┘    └──────┘    └──────┘                    ║
> ║  Extrae N    Fija N      Usa N       Usa K       Recupera                    ║
> ║                                                                               ║
> ║  LOTE 2:                                                                      ║
> ║  ┌──────┐    ┌──────┐    ┌──────┐    ┌──────┐    ┌──────┐                    ║
> ║  │CHOCHO│ →  │MAÍZ  │ →  │PAPAS │ →  │DESCAN│ →  │QUINUA│                    ║
> ║  └──────┘    └──────┘    └──────┘    └──────┘    └──────┘                    ║
> ║                                                                               ║
> ║  LOTE 3:                                                                      ║
> ║  ┌──────┐    ┌──────┐    ┌──────┐    ┌──────┐    ┌──────┐                    ║
> ║  │MAÍZ  │ →  │PAPAS │ →  │DESCAN│ →  │QUINUA│ →  │CHOCHO│                    ║
> ║  └──────┘    └──────┘    └──────┘    └──────┘    └──────┘                    ║
> ║                                                                               ║
> ║  LOTE 4:                                                                      ║
> ║  ┌──────┐    ┌──────┐    ┌──────┐    ┌──────┐    ┌──────┐                    ║
> ║  │PAPAS │ →  │DESCAN│ →  │QUINUA│ →  │CHOCHO│ →  │MAÍZ  │                    ║
> ║  └──────┘    └──────┘    └──────┘    └──────┘    └──────┘                    ║
> ║                                                                               ║
> ║  LOTE 5:                                                                      ║
> ║  ┌──────┐    ┌──────┐    ┌──────┐    ┌──────┐    ┌──────┐                    ║
> ║  │DESCAN│ →  │QUINUA│ →  │CHOCHO│ →  │MAÍZ  │ →  │PAPAS │                    ║
> ║  └──────┘    └──────┘    └──────┘    └──────┘    └──────┘                    ║
> ║                                                                               ║
> ║  ═══════════════════════════════════════════════════════════════════════════ ║
> ║                                                                               ║
> ║  LÓGICA DE LA ROTACIÓN:                                                       ║
> ║  ─────────────────────                                                        ║
> ║                                                                               ║
> ║  QUINUA ──────→ CHOCHO                                                        ║
> ║  • Quinua extrae nitrógeno moderado                                          ║
> ║  • Chocho fija nitrógeno atmosférico (100-200 kg N/ha)                       ║
> ║  • Chocho rompe ciclos de plagas de quinua                                   ║
> ║                                                                               ║
> ║  CHOCHO ──────→ MAÍZ                                                          ║
> ║  • Maíz aprovecha el nitrógeno fijado                                        ║
> ║  • Estructura de raíz diferente, sin competencia                             ║
> ║  • Residuos de chocho mejoran estructura del suelo                           ║
> ║                                                                               ║
> ║  MAÍZ ────────→ PAPAS                                                         ║
> ║  • Papas aprovechan residuos de maíz                                         ║
> ║  • Diferentes familias botánicas (gramínea → solanácea)                      ║
> ║  • Papas limpian el suelo de malezas                                         ║
> ║                                                                               ║
> ║  PAPAS ───────→ DESCANSO                                                      ║
> ║  • Papas agotan el suelo (alta demanda de K)                                 ║
> ║  • Descanso con abono verde regenera fertilidad                              ║
> ║  • Incorporación de estiércol de cuyes/llamas                                ║
> ║                                                                               ║
> ║  DESCANSO ────→ QUINUA                                                        ║
> ║  • Suelo recuperado inicia nuevo ciclo                                       ║
> ║  • Quinua en suelo descansado = máximo rendimiento                           ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝

> [!warning]- **🚫❌ Reglas Críticas de Rotación - Qué NO hacer y qué SIEMPRE hacer**
> **NUNCA hacer:**
> - Quinua después de quinua (acumulación de mildiu)
> - Chocho después de chocho (antracnosis)
> - Papas después de papas (nematodos, lancha)
> - Maíz después de maíz más de 2 años (agotamiento)
>
> **SIEMPRE hacer:**
> - Leguminosa (chocho) cada 3-4 años en cada lote
> - Descanso con abono verde al menos 1 año de cada 5
> - Incorporar estiércol antes de tubérculos

# 🌱 4.4 Asociaciones de Cultivos en la Chakra

> [!success]- **🤝 Asociaciones Beneficiosas de Granos Andinos - Combinaciones Probadas**
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                    ASOCIACIONES BENEFICIOSAS DE GRANOS ANDINOS                ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  ASOCIACIÓN 1: MAÍZ + FRÉJOL + CALABAZA (La Milpa Andina)                    ║
> ║  ════════════════════════════════════════════════════════                     ║
> ║                                                                               ║
> ║           ┃┃┃ MAÍZ                    Beneficios:                             ║
> ║          ╱┃┃┃╲                        • Maíz = tutor para fréjol             ║
> ║         ╱ ┃┃┃ ╲                       • Fréjol = fija nitrógeno              ║
> ║        ╱  ┃┃┃  ╲  ∿ Fréjol           • Calabaza = cubre suelo               ║
> ║       ╱   ┃┃┃   ╲ ∿ trepador         • Sombra mutua regula temperatura       ║
> ║      ╱    ┃┃┃    ╲                   • Calabaza repele plagas del maíz       ║
> ║     ╱     ┃┃┃     ╲                                                          ║
> ║    ▓▓▓▓▓▓▓┃┃┃▓▓▓▓▓▓▓                 Espaciamiento:                          ║
> ║    ▓▓▓CALABAZA▓▓▓▓▓▓                 • Maíz: 80cm entre surcos               ║
> ║    ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓                 • Fréjol: 2 semillas/sitio de maíz     ║
> ║                                       • Calabaza: 1 planta cada 2m           ║
> ║                                                                               ║
> ║  ═══════════════════════════════════════════════════════════════════════════ ║
> ║                                                                               ║
> ║  ASOCIACIÓN 2: QUINUA + AMARANTO EN BORDES                                    ║
> ║  ═════════════════════════════════════════════                                ║
> ║                                                                               ║
> ║    ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●● Amaranto (borde exterior)                ║
> ║    ●                              ●                                           ║
> ║    ●  ◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦  ●  Beneficios:                              ║
> ║    ●  ◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦  ●  • Amaranto atrae plagas                  ║
> ║    ●  ◦◦◦◦◦◦QUINUA◦◦◦◦◦◦◦◦◦◦◦◦  ●    (trampa viviente)                      ║
> ║    ●  ◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦  ●  • Protege quinua del viento              ║
> ║    ●  ◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦◦  ●  • Diferente época de cosecha             ║
> ║    ●                              ●  • Diversifica producción                 ║
> ║    ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●                                           ║
> ║                                                                               ║
> ║  ═══════════════════════════════════════════════════════════════════════════ ║
> ║                                                                               ║
> ║  ASOCIACIÓN 3: CHOCHO + MELLOCO/OCA EN HILERAS ALTERNAS                       ║
> ║  ═══════════════════════════════════════════════════════                      ║
> ║                                                                               ║
> ║    ⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡  Hilera de chocho                                          ║
> ║    ○○○○○○○○○○○○○  Hilera de melloco                                          ║
> ║    ⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡  Hilera de chocho      Beneficios:                         ║
> ║    ○○○○○○○○○○○○○  Hilera de oca         • Chocho fija N para tubérculos     ║
> ║    ⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡  Hilera de chocho      • Tubérculos cubren suelo           ║
> ║    ○○○○○○○○○○○○○  Hilera de melloco      • Cosechas escalonadas              ║
> ║                                         • Chocho repele gusanos              ║
> ║                                                                               ║
> ║  ═══════════════════════════════════════════════════════════════════════════ ║
> ║                                                                               ║
> ║  ASOCIACIÓN 4: QUINUA + HABAS (Tradicional de Chimborazo)                     ║
> ║  ═══════════════════════════════════════════════════════                      ║
> ║                                                                               ║
> ║    ◦ ⬢ ◦ ⬢ ◦ ⬢ ◦ ⬢ ◦ ⬢ ◦     ◦ = Quinua    ⬢ = Haba                        ║
> ║    ⬢ ◦ ⬢ ◦ ⬢ ◦ ⬢ ◦ ⬢ ◦ ⬢                                                    ║
> ║    ◦ ⬢ ◦ ⬢ ◦ ⬢ ◦ ⬢ ◦ ⬢ ◦     Beneficios:                                    ║
> ║    ⬢ ◦ ⬢ ◦ ⬢ ◦ ⬢ ◦ ⬢ ◦ ⬢     • Habas fijan nitrógeno                        ║
> ║    ◦ ⬢ ◦ ⬢ ◦ ⬢ ◦ ⬢ ◦ ⬢ ◦     • Alturas similares, no compiten por luz       ║
> ║                               • Diferentes plagas                             ║
> ║    Patrón ajedrezado          • Haba atrae polinizadores                     ║
> ║    40cm entre plantas                                                         ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝

> [!danger]- **⚠️ Asociaciones a Evitar (Incompatibilidades) - Tabla de Combinaciones Problemáticas**
> | Cultivo A | Cultivo B | Problema | Solución |
> |-----------|-----------|----------|----------|
> | Quinua | Quinua (monocultivo) | Acumulación de mildiu, agotamiento | Rotar obligatoriamente |
> | Chocho | Otro Lupinus | Antracnosis cruzada | Separar por distancia |
> | Maíz | Otro maíz seguido | Gusanos cogolleros, agotamiento N | Intercalar leguminosa |
> | Amaranto | Quinua muy cerca | Competencia directa (familia similar) | Bordes, no mezclados |
> | Cualquier grano | Papa con lancha | Microclima húmedo propaga hongos | Distancia y drenaje |
> | Chocho | Ajo/Cebolla | Alelopatía negativa | Separar >3 metros |

# 🌿 4.6 Integración de Plantas Auxiliares

> [!info]- **🛡️🌼 Plantas Auxiliares en la Chakra - El Huerto Medicinal y de Apoyo**
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                    PLANTAS AUXILIARES EN LA CHAKRA                            ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  CATEGORÍA 1: REPELENTES DE PLAGAS                                            ║
> ║  ─────────────────────────────────────                                        ║
> ║  ┌─────────────┬──────────────────────────────────────────────────────────┐  ║
> ║  │ Planta      │ Función y Ubicación                                      │  ║
> ║  ├─────────────┼──────────────────────────────────────────────────────────┤  ║
> ║  │ RUDA        │ Repele pulgones y moscas. Plantar en esquinas de lotes  │  ║
> ║  │ (Ruta       │ de quinua y amaranto. 1 planta cada 5 metros de borde.  │  ║
> ║  │ graveolens) │                                                          │  ║
> ║  ├─────────────┼──────────────────────────────────────────────────────────┤  ║
> ║  │ MARCO       │ Repelente general. Extracto para fumigación.            │  ║
> ║  │ (Ambrosia   │ Plantar en bordes externos. Usar como mulch.            │  ║
> ║  │ arborescens)│                                                          │  ║
> ║  ├─────────────┼──────────────────────────────────────────────────────────┤  ║
> ║  │ ORTIGA      │ Atrae predadores de plagas. Fermentado = fertilizante.  │  ║
> ║  │ (Urtica     │ Sección dedicada para cosechar y preparar purín.        │  ║
> ║  │ dioica)     │                                                          │  ║
> ║  ├─────────────┼──────────────────────────────────────────────────────────┤  ║
> ║  │ CHILCA      │ Cortavientos. Atrae insectos benéficos.                 │  ║
> ║  │ (Baccharis) │ Cerco vivo en lado de vientos predominantes.            │  ║
> ║  └─────────────┴──────────────────────────────────────────────────────────┘  ║
> ║                                                                               ║
> ║  CATEGORÍA 2: ATRAYENTES DE POLINIZADORES                                     ║
> ║  ─────────────────────────────────────────                                    ║
> ║  ┌─────────────┬──────────────────────────────────────────────────────────┐  ║
> ║  │ Planta      │ Función y Ubicación                                      │  ║
> ║  ├─────────────┼──────────────────────────────────────────────────────────┤  ║
> ║  │ FLOR DE     │ Floración prolongada. Atrae abejas nativas.             │  ║
> ║  │ MUERTO      │ Intercalar en bordes de maíz y quinua.                  │  ║
> ║  │ (Tagetes)   │ También repele nematodos del suelo.                     │  ║
> ║  ├─────────────┼──────────────────────────────────────────────────────────┤  ║
> ║  │ LUPINO      │ Fija nitrógeno + atrae polinizadores.                   │  ║
> ║  │ SILVESTRE   │ Intercalar con chocho cultivado.                        │  ║
> ║  ├─────────────┼──────────────────────────────────────────────────────────┤  ║
> ║  │ TRÉBOL      │ Cobertura viva entre surcos. Fija N.                    │  ║
> ║  │ BLANCO      │ Atrae abejas, cubre suelo, evita erosión.               │  ║
> ║  └─────────────┴──────────────────────────────────────────────────────────┘  ║
> ║                                                                               ║
> ║  CATEGORÍA 3: MEDICINALES Y MULTIUSO                                          ║
> ║  ─────────────────────────────────────                                        ║
> ║  ┌─────────────┬──────────────────────────────────────────────────────────┐  ║
> ║  │ Planta      │ Usos                                                     │  ║
> ║  ├─────────────┼──────────────────────────────────────────────────────────┤  ║
> ║  │ MANZANILLA  │ Té medicinal. Extracto fungicida suave.                 │  ║
> ║  │             │ Plantar en huerto medicinal dedicado.                    │  ║
> ║  ├─────────────┼──────────────────────────────────────────────────────────┤  ║
> ║  │ COLA DE     │ Té contra hongos (silicio). Fungicida natural.          │  ║
> ║  │ CABALLO     │ Recolectar de bordes húmedos.                           │  ║
> ║  ├─────────────┼──────────────────────────────────────────────────────────┤  ║
> ║  │ AJÍ         │ Extracto insecticida. Uso culinario.                    │  ║
> ║  │             │ Plantar en zona protegida de heladas.                    │  ║
> ║  ├─────────────┼──────────────────────────────────────────────────────────┤  ║
> ║  │ PAICO       │ Antiparasitario humano y animal.                        │  ║
> ║  │             │ Hojas en alimentación de cuyes.                          │  ║
> ║  └─────────────┴──────────────────────────────────────────────────────────┘  ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝

# 💧 4.7 Manejo del Agua en la Chakra

> [!todo]- **🚰 Sistema de Agua en la Chakra Andina - Diseño Hídrico Integrado**
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                    SISTEMA DE AGUA EN LA CHAKRA ANDINA                        ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  FUENTES DE AGUA (por orden de preferencia):                                  ║
> ║  ───────────────────────────────────────────                                  ║
> ║  1. Acequia comunal (turnos de riego establecidos)                           ║
> ║  2. Vertiente natural (canalización)                                         ║
> ║  3. Cosecha de agua lluvia (techos → reservorio)                             ║
> ║  4. Pozo superficial (si nivel freático accesible)                           ║
> ║                                                                               ║
> ║  DISEÑO DEL SISTEMA:                                                          ║
> ║                                                                               ║
> ║       ACEQUIA PRINCIPAL (comunal)                                             ║
> ║       ═══════════════════════════════════════════════════                     ║
> ║              ║                                                                ║
> ║              ║  Compuerta                                                     ║
> ║              ╠══════════════════╗                                             ║
> ║              ║  Canal principal ║                                             ║
> ║              ║  a la chakra     ║                                             ║
> ║              ║                  ║                                             ║
> ║              ║    ╔═════════════╬═══════════════════════╗                     ║
> ║              ║    ║   RESERVORIO FAMILIAR              ║                     ║
> ║              ║    ║   (Mínimo 5000 litros)             ║                     ║
> ║              ║    ║   ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓            ║                     ║
> ║              ║    ║   ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓            ║                     ║
> ║              ║    ╚════════════╦════════════════════════╝                     ║
> ║              ║                 ║                                              ║
> ║              ║      ┌──────────╬──────────┬──────────┐                        ║
> ║              ║      │          ║          │          │                        ║
> ║              ║   Lote 1     Lote 2     Lote 3     Lote 4                     ║
> ║              ║   QUINUA     CHOCHO     MAÍZ       PAPAS                      ║
> ║              ║      │          │          │          │                        ║
> ║              ║      └──────────┴──────────┴──────────┘                        ║
> ║              ║                 ║                                              ║
> ║              ║      DRENAJE INFERIOR                                          ║
> ║              ║      ════════════════════════════════════                      ║
> ║              ║                 ║                                              ║
> ║              ╚═════════════════╝                                              ║
> ║                     Retorno a acequia o infiltración                         ║
> ║                                                                               ║
> ║  ═══════════════════════════════════════════════════════════════════════════ ║
> ║                                                                               ║
> ║  MÉTODOS DE RIEGO POR CULTIVO:                                                ║
> ║  ─────────────────────────────                                                ║
> ║  ┌──────────┬────────────────────┬─────────────────────────────────────────┐ ║
> ║  │ Cultivo  │ Método preferido   │ Frecuencia y notas                      │ ║
> ║  ├──────────┼────────────────────┼─────────────────────────────────────────┤ ║
> ║  │ QUINUA   │ Por surcos         │ Cada 10-15 días. Evitar encharcamiento. │ ║
> ║  │          │                    │ Suspender en floración si hay humedad.  │ ║
> ║  ├──────────┼────────────────────┼─────────────────────────────────────────┤ ║
> ║  │ CHOCHO   │ Por surcos/melgas  │ Cada 15-20 días. Muy tolerante a sequía.│ ║
> ║  │          │                    │ Reducir en floración.                   │ ║
> ║  ├──────────┼────────────────────┼─────────────────────────────────────────┤ ║
> ║  │ MAÍZ     │ Por surcos         │ Cada 8-12 días. Crítico en espigamiento │ ║
> ║  │          │                    │ y formación de mazorca.                 │ ║
> ║  ├──────────┼────────────────────┼─────────────────────────────────────────┤ ║
> ║  │ AMARANTO │ Por surcos         │ Cada 10-15 días. Moderadamente tolerante│ ║
> ║  │          │                    │ Evitar exceso que pudre raíz.           │ ║
> ║  ├──────────┼────────────────────┼─────────────────────────────────────────┤ ║
> ║  │ CAÑIHUA  │ Por inundación     │ Tolera exceso de agua. Páramo húmedo.   │ ║
> ║  │          │ temporal           │ Casi no requiere riego suplementario.   │ ║
> ║  └──────────┴────────────────────┴─────────────────────────────────────────┘ ║
> ║                                                                               ║
> ║  COSECHA DE AGUA LLUVIA:                                                      ║
> ║  ───────────────────────                                                      ║
> ║  • Techo de 50 m² con 600mm lluvia/año = 30,000 litros potenciales          ║
> ║  • Eficiencia real: 70% = 21,000 litros/año                                  ║
> ║  • Reservorio recomendado: 5,000-10,000 litros                               ║
> ║  • Material: Geomembrana o ferrocemento                                       ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝

# 🧪 4.8 Fertilización Integrada de la Chakra

> [!tip]- **♻️ Sistema de Fertilización de la Chakra - Ciclo Cerrado de Nutrientes**
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                    SISTEMA DE FERTILIZACIÓN DE LA CHAKRA                      ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║                         CICLO CERRADO DE NUTRIENTES                           ║
> ║                         ═══════════════════════════                           ║
> ║                                                                               ║
> ║                    ┌─────────────────────────────┐                            ║
> ║                    │       CULTIVOS DE GRANOS    │                            ║
> ║                    │   Quinua, Maíz, Amaranto    │                            ║
> ║                    └──────────────┬──────────────┘                            ║
> ║                                   │                                           ║
> ║                          Residuos de cosecha                                  ║
> ║                          (tallos, hojas, paja)                                ║
> ║                                   │                                           ║
> ║                                   ▼                                           ║
> ║     ┌──────────────┐      ┌──────────────────┐      ┌──────────────────┐     ║
> ║     │    CUYES     │◄─────│  PILA DE COMPOST │◄─────│    COCINA        │     ║
> ║     │  (proteína)  │      │                  │      │ (restos orgánicos)│     ║
> ║     └──────┬───────┘      └────────┬─────────┘      └──────────────────┘     ║
> ║            │                       │                                          ║
> ║      Estiércol                 Compost                                        ║
> ║      de cuy                    maduro                                         ║
> ║            │                       │                                          ║
> ║            └───────────┬───────────┘                                          ║
> ║                        │                                                      ║
> ║                        ▼                                                      ║
> ║              ┌─────────────────────┐                                          ║
> ║              │   ABONADO AL SUELO  │                                          ║
> ║              │  (antes de siembra) │                                          ║
> ║              └──────────┬──────────┘                                          ║
> ║                         │                                                     ║
> ║                         ▼                                                     ║
> ║              ┌─────────────────────┐                                          ║
> ║              │   CULTIVOS NUEVOS   │                                          ║
> ║              │  (ciclo reinicia)   │                                          ║
> ║              └─────────────────────┘                                          ║
> ║                                                                               ║
> ║  ═══════════════════════════════════════════════════════════════════════════ ║
> ║                                                                               ║
> ║  FUENTES DE FERTILIDAD DISPONIBLES:                                           ║
> ║  ──────────────────────────────────                                           ║
> ║                                                                               ║
> ║  ┌─────────────────┬────────────┬────────────────────────────────────────┐   ║
> ║  │ Fuente          │ N-P-K aprox│ Uso recomendado                        │   ║
> ║  ├─────────────────┼────────────┼────────────────────────────────────────┤   ║
> ║  │ Estiércol cuy   │ 1.5-1.0-0.8│ Compostado 2 meses. 2-3 kg/m².         │   ║
> ║  │ (cuyasa)        │            │ Ideal para todos los granos.           │   ║
> ║  ├─────────────────┼────────────┼────────────────────────────────────────┤   ║
> ║  │ Estiércol llama │ 1.2-0.5-0.7│ Puede usarse más fresco.               │   ║
> ║  │ (takia)         │            │ 3-4 kg/m². Excelente estructura.       │   ║
> ║  ├─────────────────┼────────────┼────────────────────────────────────────┤   ║
> ║  │ Estiércol oveja │ 1.0-0.8-0.9│ Compostar 3 meses (quema).             │   ║
> ║  │                 │            │ 2-3 kg/m². Bueno para maíz.            │   ║
> ║  ├─────────────────┼────────────┼────────────────────────────────────────┤   ║
> ║  │ Gallinaza       │ 3.0-2.5-1.5│ Compostar bien (muy fuerte).           │   ║
> ║  │                 │            │ 1-2 kg/m². Diluir con otros.           │   ║
> ║  ├─────────────────┼────────────┼────────────────────────────────────────┤   ║
> ║  │ Compost maduro  │ 1.0-0.5-0.8│ Uso directo. 4-6 kg/m².                │   ║
> ║  │                 │            │ Base para todos los cultivos.          │   ║
> ║  ├─────────────────┼────────────┼────────────────────────────────────────┤   ║
> ║  │ Humus de lombriz│ 2.0-1.5-1.0│ Uso directo. 1-2 kg/m².                │   ║
> ║  │                 │            │ Ideal para semilleros y trasplantes.   │   ║
> ║  ├─────────────────┼────────────┼────────────────────────────────────────┤   ║
> ║  │ Ceniza de leña  │ 0-1.5-5.0  │ Corrige acidez. 200-400 g/m².          │   ║
> ║  │                 │            │ No mezclar con estiércol fresco.       │   ║
> ║  ├─────────────────┼────────────┼────────────────────────────────────────┤   ║
> ║  │ Rastrojo chocho │ 3.0-0-0    │ Incorporar como abono verde.           │   ║
> ║  │ (fijador N)     │ (fijado)   │ Equivale a 100-200 kg N/ha.            │   ║
> ║  └─────────────────┴────────────┴────────────────────────────────────────┘   ║
> ║                                                                               ║
> ║  DOSIS POR CULTIVO:                                                           ║
> ║  ──────────────────                                                           ║
> ║  ┌──────────┬─────────────────────────────────────────────────────────────┐  ║
> ║  │ Cultivo  │ Requerimiento y aplicación                                  │  ║
> ║  ├──────────┼─────────────────────────────────────────────────────────────┤  ║
> ║  │ QUINUA   │ MEDIO. 2-3 kg compost/m² antes de siembra.                 │  ║
> ║  │          │ Complementar con purín de ortiga en desarrollo.            │  ║
> ║  ├──────────┼─────────────────────────────────────────────────────────────┤  ║
> ║  │ CHOCHO   │ BAJO. 1-2 kg compost/m². Fija su propio N.                 │  ║
> ║  │          │ Suelo pobre es suficiente (mejora para siguiente).         │  ║
> ║  ├──────────┼─────────────────────────────────────────────────────────────┤  ║
> ║  │ MAÍZ     │ ALTO. 4-5 kg compost/m² + estiércol.                       │  ║
> ║  │          │ Aporque con compost adicional a los 45 días.               │  ║
> ║  ├──────────┼─────────────────────────────────────────────────────────────┤  ║
> ║  │ AMARANTO │ MEDIO-BAJO. 2-3 kg compost/m².                             │  ║
> ║  │          │ Exceso de N produce mucha hoja, poco grano.                │  ║
> ║  ├──────────┼─────────────────────────────────────────────────────────────┤  ║
> ║  │ CAÑIHUA  │ MUY BAJO. 1 kg compost/m². Tolera suelos pobres.           │  ║
> ║  │          │ Páramo natural es suficiente.                               │  ║
> ║  └──────────┴─────────────────────────────────────────────────────────────┘  ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝


> [!note]+ 🎨 Imagen Conceptual del Sistema de Chakra
> 
>![](Pasted%20image%2020260115212542.png)
 ---
 ## 5.0 CALENDARIO AGRÍCOLA ANDINO

# 🌞 5.1 El Año Agrícola en la Cosmovisión Andina

> [!quote] Sabiduría Ancestral  
> _"Mushuk Nina, Mushuk Kawsay" - "Fuego nuevo, Vida nueva"_  
> — Celebración del Pawkar Raymi (Equinoccio de Marzo)

> [!abstract]- **🕰️ Los Cuatro Raymis: Pilares del Calendario Andino**
> 
> El calendario agrícola andino está estructurado alrededor de cuatro festividades solares principales que marcan los momentos críticos del ciclo productivo:
> 
> |Raymi|Fecha Aprox.|Evento Solar|Significado Agrícola|
> |---|---|---|---|
> |**Pawkar Raymi**|21 Marzo|Equinoccio|Florecimiento, inicio de cosechas|
> |**Inti Raymi**|21 Junio|Solsticio|Cosecha mayor, agradecimiento|
> |**Koya Raymi**|21 Sept.|Equinoccio|Preparación, inicio de siembras|
> |**Kapak Raymi**|21 Dic.|Solsticio|Germinación, renovación|

> [!example]- **🔄 Ciclo Anual Agrícola Andino (Rueda del Tiempo)**
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                    CICLO ANUAL AGRÍCOLA ANDINO (Rueda del Tiempo)            ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║                              PAWKAR RAYMI                                     ║
> ║                              (21 Marzo)                                       ║
> ║                            🌸 Florecimiento                                   ║
> ║                                  │                                            ║
> ║                     Marzo ───────┼─────── Abril                               ║
> ║                   /              │              \                             ║
> ║               Feb /              │               \ Mayo                       ║
> ║                 /                │                 \                          ║
> ║               /     LLUVIAS      │      LLUVIAS     \                         ║
> ║           Ene/      MAYORES      │      MENORES      \Junio                   ║
> ║            /                     │                     \                      ║
> ║ KAPAK ────●                     ◉                      ●──── INTI             ║
> ║ RAYMI     │                  CENTRO                    │     RAYMI            ║
> ║ (21 Dic)  │                                            │     (21 Junio)       ║
> ║ 🌱Germinar│                                            │     🌾Cosecha        ║
> ║            \                     │                     /                      ║
> ║          Dic\     LLUVIAS        │      VERANO      /Julio                   ║
> ║              \    CRECIENDO      │      ANDINO    /                          ║
> ║               \                  │               /                            ║
> ║             Nov \                │              / Agosto                      ║
> ║                  \               │             /                              ║
> ║                   Oct ───────────┼─────── Sept                                ║
> ║                                  │                                            ║
> ║                            🌾 Preparación                                     ║
> ║                              KOYA RAYMI                                       ║
> ║                              (21 Sept.)                                       ║
> ║                                                                               ║
> ║  ═══════════════════════════════════════════════════════════════════════════ ║
> ║                                                                               ║
> ║  ACTIVIDADES POR CUADRANTE:                                                   ║
> ║                                                                               ║
> ║  ┌─────────────────────────────────────────────────────────────────────────┐ ║
> ║  │ CUADRANTE ESTE (Sep-Dic): TARPUY PACHA - Tiempo de Siembra             │ ║
> ║  │ • Preparar suelos después de heladas                                    │ ║
> ║  │ • Sembrar quinua, chocho, maíz temprano                                │ ║
> ║  │ • Incorporar abonos                                                     │ ║
> ║  │ • Primeras lluvias: aprovechar humedad                                 │ ║
> ║  └─────────────────────────────────────────────────────────────────────────┘ ║
> ║  ┌─────────────────────────────────────────────────────────────────────────┐ ║
> ║  │ CUADRANTE NORTE (Dic-Mar): WIÑAY PACHA - Tiempo de Crecimiento         │ ║
> ║  │ • Desarrollo vegetativo máximo                                          │ ║
> ║  │ • Lluvias intensas: vigilar drenaje                                     │ ║
> ║  │ • Aporques de maíz y chocho                                             │ ║
> ║  │ • Control de malezas (competencia intensa)                             │ ║
> ║  └─────────────────────────────────────────────────────────────────────────┘ ║
> ║  ┌─────────────────────────────────────────────────────────────────────────┐ ║
> ║  │ CUADRANTE OESTE (Mar-Jun): PALLAY PACHA - Tiempo de Cosecha            │ ║
> ║  │ • Floración → maduración                                                │ ║
> ║  │ • Cosecha escalonada                                                    │ ║
> ║  │ • Secado y almacenamiento                                               │ ║
> ║  │ • Selección de semillas                                                 │ ║
> ║  └─────────────────────────────────────────────────────────────────────────┘ ║
> ║  ┌─────────────────────────────────────────────────────────────────────────┐ ║
> ║  │ CUADRANTE SUR (Jun-Sep): SAMAY PACHA - Tiempo de Descanso              │ ║
> ║  │ • Heladas: proteger semilleros tardíos                                  │ ║
> ║  │ • Trilla y procesamiento                                                │ ║
> ║  │ • Descanso de suelos, abonado                                           │ ║
> ║  │ • Planificación del próximo ciclo                                       │ ║
> ║  └─────────────────────────────────────────────────────────────────────────┘ ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

# 📅 5.2 Calendario Detallado por Cultivo

> [!tip]- **🗓️ Calendario Mensual de Granos Andinos - Sierra Ecuatoriana**
> ```
> ╔══════════════════════════════════════════════════════════════════════════════════════════════════════╗
> ║                              CALENDARIO AGRÍCOLA - GRANOS ANDINOS - SIERRA ECUATORIANA               ║
> ║                                    (Altitud referencia: 2800-3400 msnm)                              ║
> ╠════════════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╣
> ║  CULTIVO   ║  ENE  ║  FEB  ║  MAR  ║  ABR  ║  MAY  ║  JUN  ║  JUL  ║  AGO  ║  SEP  ║  OCT  ║  NOV  ║  DIC  ║
> ╠════════════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╣
> ║            ║░░░░░░░║░░░░░░░║▓▓▓▓▓▓▓║▓▓▓▓▓▓▓║███████║███████║ trilla║       ║  prep ║▒▒▒▒▒▒▒║▒▒▒▒▒▒▒║░░░░░░░║
> ║  QUINUA    ║ desar.║ flora.║madurac║cosecha║cosecha║ secado║selec. ║       ║ suelo ║SIEMBRA║emergen║ desar.║
> ║            ║ veget ║  ión  ║       ║tempran║tardía ║       ║semilla║       ║       ║ PPAL  ║  cia  ║ veget ║
> ╠════════════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╣
> ║            ║░░░░░░░║░░░░░░░║░░░░░░░║▓▓▓▓▓▓▓║▓▓▓▓▓▓▓║███████║███████║ desamg║  prep ║▒▒▒▒▒▒▒║▒▒▒▒▒▒▒║░░░░░░░║
> ║  CHOCHO    ║ desar.║ flora.║ llen. ║madurac║cosecha║ secado║desamar║ almac.║ suelo ║SIEMBRA║emergen║ desar.║
> ║            ║ veget ║  ión  ║ vaina ║       ║       ║       ║ gado  ║       ║       ║ PPAL  ║  cia  ║ veget ║
> ╠════════════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╣
> ║            ║░░░░░░░║░░░░░░░║▓▓▓▓▓▓▓║▓▓▓▓▓▓▓║▓▓▓▓▓▓▓║███████║███████║ trilla║       ║  prep ║▒▒▒▒▒▒▒║░░░░░░░║
> ║  MAÍZ      ║ desar.║espigam║ choclo║madurac║madurac║cosecha║ secado║ almac.║       ║SIEMBRA║emergen║ desar.║
> ║  ANDINO    ║ veget ║jilote ║tierno ║  ión  ║ total ║ seco  ║       ║       ║       ║ PPAL  ║  cia  ║ veget ║
> ╠════════════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╣
> ║            ║▒▒▒▒▒▒▒║░░░░░░░║░░░░░░░║▓▓▓▓▓▓▓║███████║███████║       ║       ║  prep ║▒▒▒▒▒▒▒║▒▒▒▒▒▒▒║░░░░░░░║
> ║  AMARANTO  ║SIEMBRA║ desar.║ flora.║madurac║cosecha║ secado║ almac.║       ║ suelo ║siemb. ║emergen║ desar.║
> ║            ║tardía ║ veget ║  ión  ║       ║       ║       ║       ║       ║       ║tempran║  cia  ║ veget ║
> ╠════════════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╣
> ║            ║░░░░░░░║░░░░░░░║▓▓▓▓▓▓▓║▓▓▓▓▓▓▓║███████║███████║ trilla║       ║  prep ║▒▒▒▒▒▒▒║▒▒▒▒▒▒▒║░░░░░░░║
> ║  CAÑIHUA   ║ desar.║ flora.║madurac║madurac║cosecha║ secado║tostado║ almac.║ suelo ║SIEMBRA║emergen║ desar.║
> ║  (>3500m)  ║ veget ║  ión  ║       ║       ║       ║       ║       ║       ║       ║       ║  cia  ║ veget ║
> ╠════════════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╣
> ║                                                                                                           ║
> ║  LEYENDA:  ▒▒▒ Siembra   ░░░ Desarrollo   ▓▓▓ Maduración/Floración   ███ Cosecha/Procesamiento            ║
> ║                                                                                                           ║
> ╠═══════════════════════════════════════════════════════════════════════════════════════════════════════════╣
> ║                                        EVENTOS CRÍTICOS DEL AÑO                                           ║
> ╠═══════════════════════════════════════════════════════════════════════════════════════════════════════════╣
> ║                                                                                                           ║
> ║  ❄️ HELADAS:          ████████████████████████████████████████████                                        ║
> ║                       Jun ─────────────────────────────────── Sep                                         ║
> ║                       (Riesgo alto: Jul-Ago, especialmente noches despejadas)                             ║
> ║                                                                                                           ║
> ║  🌧️ LLUVIAS:          ░░░░░░░░░░░░░░░░░░░░░░░░░░░░                    ░░░░░░░░░░░░░░░░                    ║
> ║                       Oct ────────────────────────── May              (Sep-Nov leves)                     ║
> ║                       (Máximas: Feb-Abr, mínimas: Jul-Ago)                                                ║
> ║                                                                                                           ║
> ║  ⚡ GRANIZADAS:       ▓▓▓▓▓▓          ▓▓▓▓▓▓          ▓▓▓▓▓▓          ▓▓▓▓▓▓                              ║
> ║                       Feb-Mar        May              Sep-Oct         Dic                                 ║
> ║                       (Transiciones estacionales, impredecibles)                                          ║
> ║                                                                                                           ║
> ║  💨 VIENTOS:                                          ████████████████████████                            ║
> ║                                                       Jul ──────────────── Sep                            ║
> ║                       (Agosto = mes más ventoso, proteger cultivos tiernos)                               ║
> ║                                                                                                           ║
> ╚═══════════════════════════════════════════════════════════════════════════════════════════════════════════╝
> ```

# 📋 5.3 Fichas Técnicas Resumidas por Cultivo

> [!info]- **🌾 FICHA TÉCNICA: QUINUA (Chenopodium quinoa) - "Chisiya Mama"**
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                         FICHA TÉCNICA: QUINUA                                 ║
> ║                    "Chisiya Mama" - Grano Madre                               ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  CARACTERÍSTICAS GENERALES                                                    ║
> ║  ─────────────────────────                                                    ║
> ║  Familia: Chenopodiaceae (Amaranthaceae)                                     ║
> ║  Ciclo: 150-180 días (variedades de altura)                                  ║
> ║  Altura planta: 1.0-2.5 metros según variedad                                ║
> ║  Tipo: Anual, autógama (se autopoliniza)                                     ║
> ║                                                                               ║
> ║  REQUERIMIENTOS                                                               ║
> ║  ─────────────                                                                ║
> ║  ┌──────────────────┬─────────────────────────────────────────────────────┐  ║
> ║  │ Factor           │ Rango óptimo                                        │  ║
> ║  ├──────────────────┼─────────────────────────────────────────────────────┤  ║
> ║  │ Altitud          │ 2500-3800 msnm (óptimo 2800-3400)                   │  ║
> ║  │ Temperatura      │ 10-20°C día, 4-10°C noche                           │  ║
> ║  │ Tolerancia frío  │ Hasta -4°C (algunas variedades -6°C)                │  ║
> ║  │ Precipitación    │ 400-800 mm/ciclo                                    │  ║
> ║  │ pH suelo         │ 5.5-8.0 (tolera amplio rango)                       │  ║
> ║  │  ura suelo    │ Franco a franco-arenoso, buen drenaje              │  ║
> ║  └──────────────────┴─────────────────────────────────────────────────────┘  ║
> ║                                                                               ║
> ║  VARIEDADES RECOMENDADAS PARA ECUADOR                                         ║
> ║  ─────────────────────────────────────                                        ║
> ║  ┌────────────────┬──────────────┬────────────────────────────────────────┐  ║
> ║  │ Variedad       │ Ciclo (días) │ Características                        │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ INIAP Tunkahuan│ 150-170      │ Grano grande, blanco, dulce.           │  ║
> ║  │                │              │ Baja saponina. Más común.              │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ INIAP Pata de  │ 160-180      │ Grano mediano, rosado.                 │  ║
> ║  │ Venado         │              │ Alta rusticidad, zonas secas.          │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ INIAP Chimbo-  │ 140-160      │ Precoz, grano pequeño.                 │  ║
> ║  │ razo           │              │ Para altitudes menores.                │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ Criolla local  │ Variable     │ Conservar siempre. Adaptadas.          │  ║
> ║  │ (varias)       │              │ Colores: blanco, rojo, negro.          │  ║
> ║  └────────────────┴──────────────┴────────────────────────────────────────┘  ║
> ║                                                                               ║
> ║  SIEMBRA                                                                      ║
> ║  ───────                                                                      ║
> ║  Época: Octubre-Diciembre (con primeras lluvias)                             ║
> ║  Método: Directa en surcos o al voleo                                        ║
> ║  Densidad:                                                                    ║
> ║    • En surcos: 8-10 kg/ha (filas a 60-80 cm)                               ║
> ║    • Al voleo: 12-15 kg/ha                                                   ║
> ║  Profundidad: 1-2 cm (semilla pequeña)                                       ║
> ║  Germinación: 4-7 días                                                       ║
> ║                                                                               ║
> ║  LABORES CULTURALES                                                           ║
> ║  ──────────────────                                                           ║
> ║  ┌─────────────────┬───────────────────────────────────────────────────────┐ ║
> ║  │ Labor           │ Momento y detalles                                    │ ║
> ║  ├─────────────────┼───────────────────────────────────────────────────────┤ ║
> ║  │ Raleo           │ A 4 hojas, dejar 10-15 cm entre plantas              │ ║
> ║  │ Deshierbe       │ Dos: a los 30 y 60 días                              │ ║
> ║  │ Aporque         │ A los 45-60 días (coincide con 2do deshierbe)        │ ║
> ║  │ Riego           │ Crítico en floración si no llueve                    │ ║
> ║  │ Vigilancia      │ Mildiu en humedad alta, pájaros en madurez          │ ║
> ║  └─────────────────┴───────────────────────────────────────────────────────┘ ║
> ║                                                                               ║
> ║  COSECHA                                                                      ║
> ║  ───────                                                                      ║
> ║  Indicador: Hojas caídas, grano no se marca con uña                          ║
> ║  Método: Corte de panojas, secado 5-7 días, trilla manual                    ║
> ║  Rendimiento esperado:                                                        ║
> ║    • Tradicional: 500-1000 kg/ha                                             ║
> ║    • Mejorado: 1500-2500 kg/ha                                               ║
> ║    • Óptimo: 3000-4000 kg/ha                                                 ║
> ║                                                                               ║
> ║  POST-COSECHA                                                                 ║
> ║  ────────────                                                                 ║
> ║  1. Secado hasta 12% humedad                                                 ║
> ║  2. Venteo (eliminar impurezas livianas)                                     ║
> ║  3. LAVADO para eliminar saponinas (7-10 lavados)                            ║
> ║  4. Secado post-lavado                                                       ║
> ║  5. Almacenamiento en lugar fresco y seco                                    ║
> ║                                                                               ║
> ║  VALOR NUTRICIONAL (por 100g grano seco)                                      ║
> ║  ───────────────────────────────────────                                      ║
> ║  Proteína: 14-18g    │  Hierro: 5.2mg    │  Fibra: 7g                        ║
> ║  Carbohidratos: 64g  │  Calcio: 47mg     │  Calorías: 368 kcal               ║
> ║  Grasa: 6g           │  Zinc: 3.1mg      │  Índice glucémico: BAJO           ║
> ║                                                                               ║
> ║  ★ CONTIENE LOS 9 AMINOÁCIDOS ESENCIALES (Proteína completa)                 ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

> [!info]- **🌿 FICHA TÉCNICA: CHOCHO/TARWI (Lupinus mutabilis) - "Tauri"**
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                         FICHA TÉCNICA: CHOCHO/TARWI                           ║
> ║                    "Tauri" - El Fijador de Nitrógeno                          ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  CARACTERÍSTICAS GENERALES                                                    ║
> ║  ─────────────────────────                                                    ║
> ║  Familia: Fabaceae (Leguminosa)                                              ║
> ║  Ciclo: 180-240 días (largo, pero mejora el suelo)                           ║
> ║  Altura planta: 1.5-2.0 metros                                               ║
> ║  Tipo: Anual, leguminosa fijadora de nitrógeno                               ║
> ║                                                                               ║
> ║  ⚠️ ADVERTENCIA: Contiene alcaloides tóxicos. REQUIERE DESAMARGADO.          ║
> ║                                                                               ║
> ║  REQUERIMIENTOS                                                               ║
> ║  ─────────────                                                                ║
> ║  ┌──────────────────┬─────────────────────────────────────────────────────┐  ║
> ║  │ Factor           │ Rango óptimo                                        │  ║
> ║  ├──────────────────┼─────────────────────────────────────────────────────┤  ║
> ║  │ Altitud          │ 2500-3800 msnm (óptimo 2800-3500)                   │  ║
> ║  │ Temperatura      │ 10-18°C día, tolera heladas suaves                  │  ║
> ║  │ Tolerancia frío  │ Hasta -4°C en etapas vegetativas                    │  ║
> ║  │ Precipitación    │ 350-600 mm/ciclo (muy tolerante a sequía)           │  ║
> ║  │ pH suelo         │ 5.0-7.0 (tolera acidez)                             │  ║
> ║  │  ura suelo    │ Cualquiera con drenaje, tolera pobres               │  ║
> ║  │ FIJACIÓN N       │ 100-200 kg N/ha (equivale a 200-400 kg urea)        │  ║
> ║  └──────────────────┴─────────────────────────────────────────────────────┘  ║
> ║                                                                               ║
> ║  VARIEDADES EN ECUADOR                                                        ║
> ║  ─────────────────────                                                        ║
> ║  ┌────────────────┬──────────────┬────────────────────────────────────────┐  ║
> ║  │ Variedad       │ Ciclo (días) │ Características                        │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ INIAP 450      │ 180-200      │ Grano grande, alto rendimiento.        │  ║
> ║  │ Andino         │              │ Menor contenido de alcaloides.         │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ INIAP 451      │ 200-220      │ Tolerante a antracnosis.               │  ║
> ║  │ Guaranguito    │              │ Para zonas húmedas.                    │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ Criollo local  │ 200-240      │ Alta rusticidad, menor rendimiento.    │  ║
> ║  │                │              │ Mayor alcaloide pero más resistente.   │  ║
> ║  └────────────────┴──────────────┴────────────────────────────────────────┘  ║
> ║                                                                               ║
> ║  SIEMBRA                                                                      ║
> ║  ───────                                                                      ║
> ║  Época: Octubre-Noviembre (inicio de lluvias)                                ║
> ║  Método: Directa en surcos                                                   ║
> ║  Densidad:                                                                    ║
> ║    • 80-100 kg/ha                                                            ║
> ║    • Surcos a 60-80 cm, plantas cada 30-40 cm                               ║
> ║    • 2-3 semillas por golpe, ralear a 1                                     ║
> ║  Profundidad: 3-5 cm (semilla grande)                                        ║
> ║  Germinación: 15-20 días (lenta)                                             ║
> ║                                                                               ║
> ║  LABORES CULTURALES                                                           ║
> ║  ──────────────────                                                           ║
> ║  ┌─────────────────┬───────────────────────────────────────────────────────┐ ║
> ║  │ Labor           │ Momento y detalles                                    │ ║
> ║  ├─────────────────┼───────────────────────────────────────────────────────┤ ║
> ║  │ Raleo           │ A 3-4 hojas, dejar la más vigorosa                   │ ║
> ║  │ Deshierbe       │ Dos: a los 40 y 80 días                              │ ║
> ║  │ Aporque         │ A los 60 días (importante para soporte)              │ ║
> ║  │ Riego           │ Mínimo, solo sequía extrema                          │ ║
> ║  │ NO ABONAR       │ Fija su propio N; P y K si suelo muy pobre           │  ║
> ║  └─────────────────┴───────────────────────────────────────────────────────┘ ║
> ║                                                                               ║
> ║  COSECHA                                                                      ║
> ║  ───────                                                                      ║
> ║  Indicador: Vainas secas, color marrón, semillas sueltas al agitar          ║
> ║  Método: Arrancar plantas completas, secar en montones, trillar             ║
> ║  Rendimiento esperado:                                                        ║
> ║    • Tradicional: 600-1000 kg/ha                                             ║
> ║    • Mejorado: 1500-2500 kg/ha                                               ║
> ║                                                                               ║
> ║  ═══════════════════════════════════════════════════════════════════════════ ║
> ║                                                                               ║
> ║  ⚠️ PROCESO DE DESAMARGADO (CRÍTICO - NO OMITIR)                             ║
> ║  ─────────────────────────────────────────────────                            ║
> ║                                                                               ║
> ║  El chocho crudo contiene alcaloides tóxicos (lupanina, esparteína)          ║
> ║  que DEBEN ser eliminados antes del consumo.                                 ║
> ║                                                                               ║
> ║  MÉTODO TRADICIONAL (5-7 días):                                               ║
> ║                                                                               ║
> ║  ┌─────────────────────────────────────────────────────────────────────────┐ ║
> ║  │ Día 1-2: HIDRATACIÓN                                                    │ ║
> ║  │ • Remojar granos en agua fría (relación 3:1 agua:chocho)               │ ║
> ║  │ • Cambiar agua cada 12 horas                                            │ ║
> ║  │ • Granos duplican su tamaño                                             │ ║
> ║  ├─────────────────────────────────────────────────────────────────────────┤ ║
> ║  │ Día 3: COCCIÓN                                                          │ ║
> ║  │ • Hervir durante 1 hora (agua con sal opcional)                        │ ║
> ║  │ • Escurrir y desechar el agua (tóxica)                                 │ ║
> ║  ├─────────────────────────────────────────────────────────────────────────┤ ║
> ║  │ Día 4-7: LAVADO EN AGUA CORRIENTE                                       │ ║
> ║  │ • Colocar en malla o costal en acequia/río                             │ ║
> ║  │ • O cambiar agua 3-4 veces por día                                     │ ║
> ║  │ • Mínimo 48-72 horas de lavado continuo                                │ ║
> ║  │ • PRUEBA: Probar un grano - debe estar SIN SABOR AMARGO               │ ║
> ║  └─────────────────────────────────────────────────────────────────────────┘ ║
> ║                                                                               ║
> ║  VALOR NUTRICIONAL (por 100g chocho desamargado, cocido)                      ║
> ║  ───────────────────────────────────────────────────────                      ║
> ║  Proteína: 44-51g   │  Hierro: 4.4mg    │  Fibra: 15g                        ║
> ║  Carbohidratos: 28g │  Calcio: 85mg     │  Calorías: 151 kcal                ║
> ║  Grasa: 14g         │  Zinc: 2.6mg      │  Grasa: Mayormente insaturada      ║
> ║                                                                               ║
> ║  ★ LA PROTEÍNA MÁS ALTA DE TODAS LAS LEGUMINOSAS                             ║
> ║  ★ MEJORA EL SUELO PARA EL SIGUIENTE CULTIVO                                 ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

> [!info]- **🌽 FICHA TÉCNICA: MAÍZ ANDINO (Zea mays) - "Sara"**
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                         FICHA TÉCNICA: MAÍZ ANDINO                            ║
> ║                    "Sara" - Base Calórica de los Andes                        ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  CARACTERÍSTICAS GENERALES                                                    ║
> ║  ─────────────────────────                                                    ║
> ║  Familia: Poaceae (Gramínea)                                                 ║
> ║  Ciclo: 180-270 días (variedades de altura, muy largo)                       ║
> ║  Altura planta: 1.5-3.0 metros según variedad                                ║
> ║  Tipo: Anual, monoica (flores masculinas y femeninas separadas)              ║
> ║                                                                               ║
> ║  REQUERIMIENTOS                                                               ║
> ║  ─────────────                                                                ║
> ║  ┌──────────────────┬─────────────────────────────────────────────────────┐  ║
> ║  │ Factor           │ Rango óptimo                                        │  ║
> ║  ├──────────────────┼─────────────────────────────────────────────────────┤  ║
> ║  │ Altitud          │ 2000-3200 msnm (óptimo 2400-3000)                   │  ║
> ║  │ Temperatura      │ 12-22°C día, >8°C noche                             │  ║
> ║  │ Tolerancia frío  │ Hasta -2°C (sensible, especialmente joven)          │  ║
> ║  │ Precipitación    │ 500-800 mm/ciclo (exigente en agua)                 │  ║
> ║  │ pH suelo         │ 5.5-7.5                                             │  ║
> ║  │  ura suelo    │ Franco, profundo, bien drenado, fértil             │  ║
> ║  │ Fertilidad       │ ALTA demanda de nitrógeno                           │  ║
> ║  └──────────────────┴─────────────────────────────────────────────────────┘  ║
> ║                                                                               ║
> ║  VARIEDADES ANDINAS ECUATORIANAS                                              ║
> ║  ───────────────────────────────                                              ║
> ║  ┌────────────────┬──────────────┬────────────────────────────────────────┐  ║
> ║  │ Variedad       │ Uso principal│ Características                        │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ Chaucho        │ Choclo/mote  │ Grano suave, blanco. Cotopaxi,         │  ║
> ║  │                │              │ Tungurahua. Ciclo 200-240 días.        │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ Morocho        │ Harina/mote  │ Grano duro, blanco-amarillo.           │  ║
> ║  │                │              │ Para coladas, muy almacenable.         │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ Canguil        │ Palomitas    │ Grano pequeño, revienta. Altitudes     │  ║
> ║  │                │              │ menores. Ciclo más corto.              │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ Negro/Morado   │ Colada morada│ Antocianinas. Ceremonial. Chimborazo,  │  ║
> ║  │ (Racimo Uva)   │ chicha       │ Cañar. Alto valor cultural.            │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ Zhima          │ Tostado      │ Grano duro, alturas medias.            │  ║
> ║  │                │              │ Azuay, Cañar.                          │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ INIAP 122      │ Multiuso     │ Mejorado, precoz (180 días).           │  ║
> ║  │ Chaucho Mejorado│             │ Grano grande, buen rendimiento.        │  ║
> ║  └────────────────┴──────────────┴────────────────────────────────────────┘  ║
> ║                                                                               ║
> ║  SIEMBRA                                                                      ║
> ║  ───────                                                                      ║
> ║  Época: Septiembre-Noviembre (aprovechar lluvias completas)                  ║
> ║  Método: Directa en golpes o surcos                                          ║
> ║  Densidad:                                                                    ║
> ║    • Tradicional: 25-30 kg/ha                                                ║
> ║    • Surcos a 80-100 cm, golpes cada 50 cm                                  ║
> ║    • 3-4 semillas por golpe, ralear a 2                                     ║
> ║  Profundidad: 5-7 cm                                                         ║
> ║  Germinación: 8-12 días                                                      ║
> ║                                                                               ║
> ║  ASOCIACIÓN TRADICIONAL (La Milpa Andina):                                    ║
> ║  ─────────────────────────────────────────                                    ║
> ║  • Maíz + Fréjol trepador + Calabaza/zambo                                   ║
> ║  • Sembrar fréjol 15-20 días después del maíz                                ║
> ║  • Calabaza entre surcos, 1 planta cada 2 metros                             ║
> ║                                                                               ║
> ║  LABORES CULTURALES                                                           ║
> ║  ──────────────────                                                           ║
> ║  ┌─────────────────┬───────────────────────────────────────────────────────┐ ║
> ║  │ Labor           │ Momento y detalles                                    │ ║
> ║  ├─────────────────┼───────────────────────────────────────────────────────┤ ║
> ║  │ Raleo           │ A 15-20 cm altura, dejar 2 plantas/golpe             │ ║
> ║  │ Deshierbe       │ Dos: a los 25 y 50 días (crítico)                    │ ║
> ║  │ Aporque 1       │ A 30-40 días, subir tierra al tallo                  │ ║
> ║  │ Aporque 2       │ A 60-70 días, reforzar soporte                       │ ║
> ║  │ Riego           │ Crítico en floración y llenado de grano             │ ║
> ║  │ Deshoje         │ Quitar hojas bajeras secas (mejora ventilación)      │ ║
> ║  └─────────────────┴───────────────────────────────────────────────────────┘ ║
> ║                                                                               ║
> ║  COSECHA                                                                      ║
> ║  ───────                                                                      ║
> ║  Choclo (tierno): 120-150 días, cuando grano lechoso                         ║
> ║  Grano seco: 200-270 días, cuando hojas secas, grano duro                    ║
> ║  Método: Manual, doblar caña y dejar secar, luego cosechar                   ║
> ║  Rendimiento esperado:                                                        ║
> ║    • Tradicional: 1000-2000 kg/ha (grano seco)                               ║
> ║    • Mejorado: 3000-5000 kg/ha                                               ║
> ║    • Choclo: 8000-15000 unidades/ha                                          ║
> ║                                                                               ║
> ║  USOS Y PROCESAMIENTO                                                         ║
> ║  ─────────────────────                                                        ║
> ║  ┌──────────────────┬──────────────────────────────────────────────────────┐ ║
> ║  │ Producto         │ Proceso                                              │ ║
> ║  ├──────────────────┼──────────────────────────────────────────────────────┤ ║
> ║  │ Choclo           │ Consumo directo hervido o asado                      │ ║
> ║  │ Mote             │ Grano pelado en ceniza/cal, hervido                  │ ║
> ║  │ Tostado          │ Grano seco tostado en tiesto                         │ ║
> ║  │ Harina           │ Moler grano seco (batán o molino)                    │ ║
> ║  │ Chicha           │ Fermentación (bebida tradicional)                    │ ║
> ║  │ Colada           │ Harina cocida con especias                           │ ║
> ║  └──────────────────┴──────────────────────────────────────────────────────┘ ║
> ║                                                                               ║
> ║  VALOR NUTRICIONAL (por 100g grano seco)                                      ║
> ║  ───────────────────────────────────────                                      ║
> ║  Proteína: 8-10g    │  Hierro: 2.7mg    │  Fibra: 7g                         ║
> ║  Carbohidratos: 74g │  Calcio: 7mg      │  Calorías: 365 kcal                ║
> ║  Grasa: 4g          │  Zinc: 2.2mg      │  Vitamina A: Maíz amarillo alto    ║
> ║                                                                               ║
> ║  ★ BASE CALÓRICA PRINCIPAL EN LA DIETA ANDINA                                ║
> ║  ★ COMBINAR CON LEGUMINOSA (CHOCHO/FRÉJOL) PARA PROTEÍNA COMPLETA           ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

> [!info]- **🌺 FICHA TÉCNICA: AMARANTO/KIWICHA (Amaranthus caudatus) - "Sangorache/Ataco"**
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                         FICHA TÉCNICA: AMARANTO/KIWICHA                       ║
> ║                    "Sangorache/Ataco" - Grano de los Incas                    ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  CARACTERÍSTICAS GENERALES                                                    ║
> ║  ─────────────────────────                                                    ║
> ║  Familia: Amaranthaceae                                                      ║
> ║  Ciclo: 120-180 días (más corto que otros granos andinos)                    ║
> ║  Altura planta: 1.5-2.5 metros                                               ║
> ║  Tipo: Anual, inflorescencias muy vistosas (rojas, moradas, doradas)         ║
> ║                                                                               ║
> ║  REQUERIMIENTOS                                                               ║
> ║  ─────────────                                                                ║
> ║  ┌──────────────────┬─────────────────────────────────────────────────────┐  ║
> ║  │ Factor           │ Rango óptimo                                        │  ║
> ║  ├──────────────────┼─────────────────────────────────────────────────────┤  ║
> ║  │ Altitud          │ 1500-3200 msnm (óptimo 2000-2800)                   │  ║
> ║  │ Temperatura      │ 15-25°C día (prefiere algo más cálido)              │  ║
> ║  │ Tolerancia frío  │ Hasta -2°C (sensible a heladas)                     │  ║
> ║  │ Precipitación    │ 400-600 mm/ciclo                                    │  ║
> ║  │ pH suelo         │ 6.0-7.5                                             │  ║
> ║  │  ura suelo    │ Franco, buen drenaje                                │  ║
> ║  │ Luz              │ Requiere pleno sol                                  │  ║
> ║  └──────────────────┴─────────────────────────────────────────────────────┘  ║
> ║                                                                               ║
> ║  VARIEDADES EN ECUADOR                                                        ║
> ║  ─────────────────────                                                        ║
> ║  ┌────────────────┬──────────────┬────────────────────────────────────────┐  ║
> ║  │ Tipo           │ Color        │ Características                        │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ Sangorache     │ Rojo oscuro  │ Tradicional ecuatoriano. Muy vistoso.  │  ║
> ║  │ (Ataco)        │ púrpura      │ Hojas comestibles. Uso ritual.         │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ Kiwicha        │ Dorado       │ Variedad peruana, mayor grano.         │  ║
> ║  │ (A. caudatus)  │ anaranjado   │ Alto rendimiento.                      │  ║
> ║  ├────────────────┼──────────────┼────────────────────────────────────────┤  ║
> ║  │ INIAP Alegría  │ Rosado       │ Selección mejorada, precoz.            │  ║
> ║  │                │              │ Grano claro, menos pigmento.           │  ║
> ║  └────────────────┴──────────────┴────────────────────────────────────────┘  ║
> ║                                                                               ║
> ║  SIEMBRA                                                                      ║
> ║  ───────                                                                      ║
> ║  Época: Octubre-Diciembre (o Enero-Febrero siembra tardía)                   ║
> ║  Método: Directa en surcos (semilla MUY pequeña)                             ║
> ║  Densidad:                                                                    ║
> ║    • 3-5 kg/ha (semilla diminuta, como polvo)                               ║
> ║    • Mezclar con arena para distribuir mejor                                 ║
> ║    • Surcos a 60-80 cm                                                       ║
> ║  Profundidad: 0.5-1 cm MÁXIMO (apenas cubrir)                                ║
> ║  Germinación: 5-7 días                                                       ║
> ║                                                                               ║
> ║  LABORES CULTURALES                                                           ║
> ║  ──────────────────                                                           ║
> ║  ┌─────────────────┬───────────────────────────────────────────────────────┐ ║
> ║  │ Labor           │ Momento y detalles                                    │ ║
> ║  ├─────────────────┼───────────────────────────────────────────────────────┤ ║
> ║  │ Raleo           │ A 10-15 cm altura, dejar 20-30 cm entre plantas      │ ║
> ║  │ Deshierbe       │ Crítico primeros 45 días (crecimiento lento inicial) │ ║
> ║  │ Aporque         │ A los 45 días, ligero                                │ ║
> ║  │ Riego           │ Moderado, evitar encharcamiento (pudrición)          │ ║
> ║  │ Tutoreo         │ Opcional en zonas ventosas                           │ ║
> ║  └─────────────────┴───────────────────────────────────────────────────────┘ ║
> ║                                                                               ║
> ║  COSECHA                                                                      ║
> ║  ───────                                                                      ║
> ║  Indicador: Inflorescencia seca, granos se desprenden al frotar             ║
> ║  Método: Cortar inflorescencias, secar bajo sombra, trillar suavemente      ║
> ║  Cuidado: Granos muy pequeños, usar malla fina para ventear                  ║
> ║  Rendimiento esperado:                                                        ║
> ║    • Tradicional: 800-1200 kg/ha                                             ║
> ║    • Mejorado: 2000-3000 kg/ha                                               ║
> ║                                                                               ║
> ║  USOS                                                                         ║
> ║  ─────                                                                        ║
> ║  ┌──────────────────┬──────────────────────────────────────────────────────┐ ║
> ║  │ Producto         │ Descripción                                          │ ║
> ║  ├──────────────────┼──────────────────────────────────────────────────────┤ ║
> ║  │ Grano reventado  │ Como palomitas, snack nutritivo                      │ ║
> ║  │ Harina           │ Para coladas, atoles, panificación                   │ ║
> ║  │ Hojas            │ Verdura cocida (alto hierro)                         │ ║
> ║  │ Colorante        │ Variedad roja para colada morada                     │ ║
> ║  │ Horchata         │ Bebida tradicional de Loja                           │ ║
> ║  └──────────────────┴──────────────────────────────────────────────────────┘ ║
> ║                                                                               ║
> ║  VALOR NUTRICIONAL (por 100g grano seco)                                      ║
> ║  ───────────────────────────────────────                                      ║
> ║  Proteína: 13-18g   │  Hierro: 7.6mg ★  │  Fibra: 6.7g                       ║
> ║  Carbohidratos: 65g │  Calcio: 159mg ★  │  Calorías: 371 kcal                ║
> ║  Grasa: 7g          │  Zinc: 2.9mg      │  Lisina: MUY ALTA                  ║
> ║                                                                               ║
> ║  ★ EXCEPCIONAL EN HIERRO Y CALCIO                                            ║
> ║  ★ ALTO EN LISINA (aminoácido limitante en otros granos)                     ║
> ║  ★ LIBRE DE GLUTEN                                                            ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

> [!info]- **⛰️ FICHA TÉCNICA: CAÑIHUA (Chenopodium pallidicaule) - "Qañiwa"**
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                         FICHA TÉCNICA: CAÑIHUA                                ║
> ║                    "Qañiwa" - El Grano del Páramo                             ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  CARACTERÍSTICAS GENERALES                                                    ║
> ║  ─────────────────────────                                                    ║
> ║  Familia: Chenopodiaceae (Amaranthaceae)                                     ║
> ║  Ciclo: 140-180 días                                                         ║
> ║  Altura planta: 30-60 cm (pequeña, adaptada al frío extremo)                 ║
> ║  Tipo: Anual, muy rústica, pariente de la quinua                             ║
> ║                                                                               ║
> ║  ★ EL CULTIVO MÁS RESISTENTE AL FRÍO DE TODOS LOS GRANOS                     ║
> ║                                                                               ║
> ║  REQUERIMIENTOS                                                               ║
> ║  ─────────────                                                                ║
> ║  ┌──────────────────┬─────────────────────────────────────────────────────┐  ║
> ║  │ Factor           │ Rango óptimo                                        │  ║
> ║  ├──────────────────┼─────────────────────────────────────────────────────┤  ║
> ║  │ Altitud          │ 3500-4500 msnm (prospera donde nada más crece)      │  ║
> ║  │ Temperatura      │ 5-15°C día, tolera 0°C noche                        │  ║
> ║  │ Tolerancia frío  │ Hasta -8°C ★★★ (extraordinaria)                     │  ║
> ║  │ Precipitación    │ 400-800 mm/ciclo                                    │  ║
> ║  │ pH suelo         │ 4.5-7.0 (tolera suelos ácidos de páramo)            │  ║
> ║  │  ura suelo    │ Cualquiera, tolera suelos muy pobres                │  ║
> ║  │ Fertilidad       │ Muy baja demanda                                    │  ║
> ║  └──────────────────┴─────────────────────────────────────────────────────┘  ║
> ║                                                                               ║
> ║  NOTA SOBRE DISPONIBILIDAD:                                                   ║
> ║  ──────────────────────────                                                   ║
> ║  La cañihua es menos común en Ecuador que en Perú/Bolivia.                   ║
> ║  Buscar semillas en:                                                          ║
> ║  • INIAP (estaciones experimentales de altura)                               ║
> ║  • Comunidades de Chimborazo alto                                            ║
> ║  • Intercambio con agricultores peruanos/bolivianos                          ║
> ║  • Bancos de germoplasma                                                     ║
> ║                                                                               ║
> ║  SIEMBRA                                                                      ║
> ║  ───────                                                                      ║
> ║  Época: Octubre-Noviembre (con primeras lluvias)                             ║
> ║  Método: Al voleo (tradicional) o surcos                                     ║
> ║  Densidad:                                                                    ║
> ║    • Al voleo: 6-8 kg/ha                                                     ║
> ║    • En surcos: 4-5 kg/ha, surcos a 40-50 cm                                ║
> ║  Profundidad: 0.5-1 cm (semilla muy pequeña)                                 ║
> ║  Germinación: 5-10 días                                                      ║
> ║                                                                               ║
> ║  LABORES CULTURALES                                                           ║
> ║  ──────────────────                                                           ║
> ║  ┌─────────────────┬───────────────────────────────────────────────────────┐ ║
> ║  │ Labor           │ Momento y detalles                                    │ ║
> ║  ├─────────────────┼───────────────────────────────────────────────────────┤ ║
> ║  │ Raleo           │ Generalmente no se hace (crecimiento denso natural)  │ ║
> ║  │ Deshierbe       │ Uno a los 30-40 días (crece lento al inicio)         │ ║
> ║  │ Riego           │ Raramente necesario (páramo húmedo)                   │ ║
> ║  │ Abonado         │ No necesario en suelos de páramo                     │ ║
> ║  │ Vigilancia      │ Mínima (muy pocas plagas a esa altitud)              │ ║
> ║  └─────────────────┴───────────────────────────────────────────────────────┘ ║
> ║                                                                               ║
> ║  COSECHA                                                                      ║
> ║  ───────                                                                      ║
> ║  Indicador: Planta completamente seca, color pajizo                          ║
> ║  Método: Arrancar plantas, formar parvas, trillar                            ║
> ║  Desafío: Grano muy pequeño, difícil separar de tallos                       ║
> ║  Rendimiento esperado:                                                        ║
> ║    • Tradicional: 400-800 kg/ha                                              ║
> ║    • Mejorado: 1000-1500 kg/ha                                               ║
> ║                                                                               ║
> ║  PROCESAMIENTO: CAÑIHUACO                                                     ║
> ║  ────────────────────────                                                     ║
> ║  ┌─────────────────────────────────────────────────────────────────────────┐ ║
> ║  │ 1. Limpiar grano (ventear, cernir)                                      │ ║
> ║  │ 2. TOSTAR en tiesto de barro a fuego medio                              │ ║
> ║  │ 3. Revolver constantemente hasta color dorado                           │ ║
> ║  │ 4. Enfriar y moler fino                                                 │ ║
> ║  │ 5. Resultado: CAÑIHUACO (harina tostada lista para consumir)            │ ║
> ║  └─────────────────────────────────────────────────────────────────────────┘ ║
> ║                                                                               ║
> ║  USOS                                                                         ║
> ║  ─────                                                                        ║
> ║  ┌──────────────────┬──────────────────────────────────────────────────────┐ ║
> ║  │ Producto         │ Descripción                                          │ ║
> ║  ├──────────────────┼──────────────────────────────────────────────────────┤ ║
> ║  │ Cañihuaco        │ Harina tostada, consumo directo con azúcar          │ ║
> ║  │ Mazamorra        │ Papilla nutritiva para niños                         │ ║
> ║  │ Bebida caliente  │ Cañihuaco en agua/leche caliente                    │ ║
> ║  │ Panificación     │ Mezclar con harina de trigo                          │ ║
> ║  └──────────────────┴──────────────────────────────────────────────────────┘ ║
> ║                                                                               ║
> ║  VALOR NUTRICIONAL (por 100g grano seco)                                      ║
> ║  ───────────────────────────────────────                                      ║
> ║  Proteína: 15-19g   │  Hierro: 15mg ★★  │  Fibra: 9.8g                       ║
> ║  Carbohidratos: 60g │  Calcio: 110mg    │  Calorías: 340 kcal                ║
> ║  Grasa: 8g          │  Zinc: 4.5mg      │                                    ║
> ║                                                                               ║
> ║  ★★ HIERRO EXCEPCIONAL (el más alto de todos los granos andinos)             ║
> ║  ★ CULTIVO DE SEGURIDAD PARA ALTITUDES EXTREMAS                              ║
> ║  ★ LIBRE DE GLUTEN                                                            ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

# 📊 5.4 Tabla Comparativa de los 5 Granos Andinos

> [!abstract]- **⚖️ Comparación Rápida para Decisiones de Siembra**
> 
> | Característica | QUINUA | CHOCHO | MAÍZ | AMARANTO | CAÑIHUA | **Altitud óptima** |
> |---|---|---|---|---|---|---|
> | 2800-3400 | 2800-3500 | 2400-3000 | 2000-2800 | 3500-4200 | **Ciclo (días)** | 150-180 |
> | 180-240 | 180-270 | 120-180 | 140-180 | **Tolerancia helada** | -4°C a -6°C | -4°C |
> | -2°C | -2°C | **-8°C** | **Demanda agua** | Media | Baja | Alta |
> | Media | Baja | **Demanda fertilidad** | Media | **Muy baja** | **Alta** | Media-baja |
> | Muy baja | **Proteína (%)** | 14-18 | **44-51** | 8-10 | 13-18 | 15-19 |
> | **Aminoácidos** | Completos | Completos | Incompletos | Alto lisina | Completos | **Procesamiento** |
> | Lavado saponinas | **Desamargado** | Variable | Ninguno | Tostado | **Dificultad cultivo** | Media |
> | Media | Media-alta | Baja | Baja | **Mejora suelo** | No | **SÍ (fija N)** |
> | No | No | No | **Almacenamiento** | Excelente | Excelente | Excelente |
> | Bueno | Excelente | **Rendimiento kg/ha** | 1500-2500 | 1500-2500 | 3000-5000 | 2000-3000 |
> | 800-1500 | **Prioridad** | **CRÍTICA** | **CRÍTICA** | ALTA | MEDIA | ALTA (altura) |
# 🛡️ 6.0 PLANIFICACIÓN DE SEGURIDAD ALIMENTARIA

## 📊 6.1 Requerimientos Nutricionales Familiares

> [!warning] Premisa Fundamental  
> La seguridad alimentaria en los Andes debe garantizar no solo calorías suficientes, sino especialmente **proteína de calidad** y **micronutrientes críticos** (hierro, zinc, calcio). Los granos andinos son la solución más eficiente para lograr esto sin depender de proteína animal.

> [!abstract]- **🧬 Requerimientos Nutricionales Diarios por Persona**
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║             REQUERIMIENTOS NUTRICIONALES DIARIOS POR PERSONA                  ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  CATEGORÍA         │ CALORÍAS │ PROTEÍNA │ HIERRO │ CALCIO │ ZINC           ║
> ║  ──────────────────┼──────────┼──────────┼────────┼────────┼────────        ║
> ║  Adulto hombre     │ 2500     │ 56g      │ 8mg    │ 1000mg │ 11mg           ║
> ║  (trabajo físico)  │ (3000)   │ (70g)    │        │        │                ║
> ║  ──────────────────┼──────────┼──────────┼────────┼────────┼────────        ║
> ║  Adulto mujer      │ 2000     │ 46g      │ 18mg★  │ 1000mg │ 8mg            ║
> ║  (trabajo físico)  │ (2400)   │ (58g)    │        │        │                ║
> ║  ──────────────────┼──────────┼──────────┼────────┼────────┼────────        ║
> ║  Mujer embarazada  │ 2300     │ 71g      │ 27mg★★ │ 1300mg │ 11mg           ║
> ║  ──────────────────┼──────────┼──────────┼────────┼────────┼────────        ║
> ║  Mujer lactando    │ 2700     │ 71g      │ 10mg   │ 1300mg │ 12mg           ║
> ║  ──────────────────┼──────────┼──────────┼────────┼────────┼────────        ║
> ║  Niño 1-3 años     │ 1000     │ 13g      │ 7mg    │ 700mg  │ 3mg            ║
> ║  ──────────────────┼──────────┼──────────┼────────┼────────┼────────        ║
> ║  Niño 4-8 años     │ 1400     │ 19g      │ 10mg   │ 1000mg │ 5mg            ║
> ║  ──────────────────┼──────────┼──────────┼────────┼────────┼────────        ║
> ║  Niño 9-13 años    │ 1800     │ 34g      │ 8mg    │ 1300mg │ 8mg            ║
> ║  ──────────────────┼──────────┼──────────┼────────┼────────┼────────        ║
> ║  Adolescente 14-18 │ 2400     │ 52g      │ 15mg   │ 1300mg │ 11mg           ║
> ║  ──────────────────┼──────────┼──────────┼────────┼────────┼────────        ║
> ║  Adulto mayor >60  │ 1800     │ 46g      │ 8mg    │ 1200mg │ 8mg            ║
> ║                                                                               ║
> ║  ★ Mujeres en edad fértil: alta demanda de hierro                            ║
> ║  ★★ Embarazadas: demanda crítica de hierro (prevenir anemia)                 ║
> ║                                                                               ║
> ║  Valores entre paréntesis: con trabajo físico intenso (agricultura)          ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

## 👨‍👩‍👧‍👦 6.2 Cálculo para Familia Tipo

> [!example]- **📈 Ejemplo: Familia de 5 personas en Chimborazo - Cálculo de Requerimientos**
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║         CÁLCULO DE REQUERIMIENTOS - FAMILIA TIPO (5 PERSONAS)                 ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  COMPOSICIÓN FAMILIAR:                                                        ║
> ║  ─────────────────────                                                        ║
> ║  • Padre (35 años, trabajo agrícola) ......... 3000 kcal, 70g prot, 8mg Fe  ║
> ║  • Madre (32 años, trabajo agrícola) ......... 2400 kcal, 58g prot, 18mg Fe ║
> ║  • Hijo (12 años) ............................ 1800 kcal, 34g prot, 8mg Fe  ║
> ║  • Hija (8 años) ............................. 1400 kcal, 19g prot, 10mg Fe ║
> ║  • Hijo (4 años) ............................. 1000 kcal, 13g prot, 7mg Fe  ║
> ║                                                                               ║
> ║  ═══════════════════════════════════════════════════════════════════════════ ║
> ║                                                                               ║
> ║  TOTALES DIARIOS FAMILIARES:                                                  ║
> ║  ───────────────────────────                                                  ║
> ║  Calorías:    9,600 kcal/día  ──→  3,504,000 kcal/año                        ║
> ║  Proteína:    194 g/día       ──→  70.8 kg/año                               ║
> ║  Hierro:      51 mg/día       ──→  18.6 g/año                                ║
> ║                                                                               ║
> ║  ═══════════════════════════════════════════════════════════════════════════ ║
> ║                                                                               ║
> ║  APORTE DE GRANOS ANDINOS (meta: 50-60% de calorías, 70-80% de proteína):    ║
> ║  ─────────────────────────────────────────────────────────────────────────── ║
> ║                                                                               ║
> ║  Meta de calorías desde granos: 5,280 kcal/día (55%)                         ║
> ║  Meta de proteína desde granos: 155 g/día (80%)                              ║
> ║                                                                               ║
> ║  DISTRIBUCIÓN PROPUESTA:                                                      ║
> ║  ───────────────────────                                                      ║
> ║                                                                               ║
> ║  ┌───────────┬─────────────┬───────────┬────────────┬───────────────────────┐║
> ║  │ Grano     │ Consumo     │ Calorías  │ Proteína   │ Producción necesaria  │║
> ║  │           │ diario (g)  │ (kcal)    │ (g)        │ anual (kg)            │║
> ║  ├───────────┼─────────────┼───────────┼────────────┼───────────────────────┤║
> ║  │ Quinua    │ 400         │ 1,472     │ 64         │ 146 kg                │║
> ║  │ Chocho*   │ 200         │ 302       │ 96 ★       │ 73 kg (desamargado)   │║
> ║  │ Maíz      │ 500         │ 1,825     │ 45         │ 182 kg                │║
> ║  │ Amaranto  │ 100         │ 371       │ 16         │ 36 kg                 │║
> ║  │ Cañihua   │ 50          │ 170       │ 9          │ 18 kg                 │║
> ║  ├───────────┼─────────────┼───────────┼────────────┼───────────────────────┤║
> ║  │ SUBTOTAL  │ 1,250 g     │ 4,140     │ 230 ★★     │ 455 kg GRANO/AÑO      │║
> ║  │ GRANOS    │             │           │            │                       │║
> ║  └───────────┴─────────────┴───────────┴────────────┴───────────────────────┘║
> ║                                                                               ║
> ║  * Chocho: 73 kg desamargado ≈ 100 kg grano seco (pérdida en proceso)        ║
> ║  ★★ 230g proteína supera la meta de 194g (margen de seguridad)               ║
> ║                                                                               ║
> ║  COMPLEMENTOS NECESARIOS:                                                     ║
> ║  ─────────────────────────                                                    ║
> ║  • Tubérculos (papas, ocas, mellocos): 3-4 kg/día = 1,200 kg/año             ║
> ║  • Vegetales y hierbas: 0.5 kg/día                                           ║
> ║  • Proteína animal (cuyes, huevos): 100-200g/día                             ║
> ║  • Grasas (aceite, manteca): 50-100g/día                                     ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

## 🌾 6.3 Área de Cultivo Necesaria

> [!tip]- **📏 Cálculo de Superficie Requerida - Familia de 5 Personas**
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║              ÁREA NECESARIA PARA PRODUCIR GRANOS - FAMILIA DE 5              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  PREMISAS:                                                                    ║
> ║  • Rendimientos: nivel "tradicional mejorado" (no óptimo, realista)          ║
> ║  • Incluye 20% adicional para pérdidas y reserva de semillas                 ║
> ║  • Altitud referencia: 3000 msnm, suelo franco volcánico                     ║
> ║                                                                               ║
> ║  ┌───────────┬────────────────┬───────────────┬───────────────┬─────────────┐║
> ║  │ Grano     │ Necesidad      │ Rendimiento   │ Área base     │ + 20%       │║
> ║  │           │ anual (kg)     │ (kg/ha)       │ (m²)          │ reserva     │║
> ║  ├───────────┼────────────────┼───────────────┼───────────────┼─────────────┤║
> ║  │ Quinua    │ 146            │ 1,500         │ 973           │ 1,168 m²    │║
> ║  │ Chocho    │ 100 (seco)     │ 1,200         │ 833           │ 1,000 m²    │║
> ║  │ Maíz      │ 182            │ 2,500         │ 728           │ 874 m²      │║
> ║  │ Amaranto  │ 36             │ 1,500         │ 240           │ 288 m²      │║
> ║  │ Cañihua   │ 18             │ 800           │ 225           │ 270 m²      │║
> ║  ├───────────┼────────────────┼───────────────┼───────────────┼─────────────┤║
> ║  │ TOTAL     │ 482 kg         │               │ 2,999 m²      │ 3,600 m²    │║
> ║  │ GRANOS    │                │               │               │             │║
> ║  └───────────┴────────────────┴───────────────┴───────────────┴─────────────┘║
> ║                                                                               ║
> ║  ÁREA TOTAL RECOMENDADA PARA GRANOS: 3,600 m² (0.36 hectáreas)               ║
> ║                                                                               ║
> ║  ═══════════════════════════════════════════════════════════════════════════ ║
> ║                                                                               ║
> ║  DISTRIBUCIÓN TOTAL DE LA CHAKRA (incluyendo todos los cultivos):            ║
> ║  ──────────────────────────────────────────────────────────────              ║
> ║                                                                               ║
> ║  ┌──────────────────────────────┬────────────────────────────────────────────┐║
> ║  │ Uso                          │ Área (m²)        │ Porcentaje              │║
> ║  ├──────────────────────────────┼────────────────────────────────────────────┤║
> ║  │ Granos andinos               │ 3,600            │ 45%                     │║
> ║  │ Tubérculos (papa, oca, etc.) │ 2,000            │ 25%                     │║
> ║  │ Descanso/abono verde         │ 1,200            │ 15%                     │║
> ║  │ Huerto diverso               │ 600              │ 7.5%                    │║
> ║  │ Medicinales y aromáticas     │ 200              │ 2.5%                    │║
> ║  │ Caminos y bordes             │ 400              │ 5%                      │║
> ║  ├──────────────────────────────┼────────────────────────────────────────────┤║
> ║  │ TOTAL CHAKRA                 │ 8,000 m²         │ 100%                    │║
> ║  │                              │ (0.8 hectáreas)  │                         │║
> ║  └──────────────────────────────┴────────────────────────────────────────────┘║
> ║                                                                               ║
> ║  NOTA: Si el terreno es menor, priorizar en este orden:                      ║
> ║  1. Chocho (proteína + mejora suelo)                                         ║
> ║  2. Quinua (nutrición completa)                                              ║
> ║  3. Maíz (calorías)                                                          ║
> ║  4. Papas (rendimiento alto por área)                                        ║
> ║  5. Amaranto/Cañihua (complemento)                                           ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

## 📅 6.4 Flujo de Cosechas y Disponibilidad Anual

> [!abstract]- **🌾 Distribución Temporal de la Producción - Flujo de Cosechas**
> ```
> ╔══════════════════════════════════════════════════════════════════════════════════════════════════════════════════╗
> ║                                    FLUJO DE COSECHAS Y DISPONIBILIDAD ANUAL                                       ║
> ╠════════════════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╦═══════╣
> ║ MES            ║  ENE  ║  FEB  ║  MAR  ║  ABR  ║  MAY  ║  JUN  ║  JUL  ║  AGO  ║  SEP  ║  OCT  ║  NOV  ║  DIC  ║
> ╠════════════════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╣
> ║ COSECHAS       ║       ║       ║ 🌾    ║ 🌾🌾  ║ 🌾🌾🌾║ 🌾🌾  ║       ║       ║       ║       ║       ║       ║
> ║ (época ppal.)  ║       ║       ║ Quin  ║Quin   ║Choch  ║Maíz   ║       ║       ║       ║       ║       ║       ║
> ║                ║       ║       ║ temp  ║Amara  ║Cañih  ║seco   ║       ║       ║       ║       ║       ║       ║
> ╠════════════════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╣
> ║ SIEMBRAS       ║       ║       ║       ║       ║       ║       ║       ║       ║ 🌱    ║ 🌱🌱🌱║ 🌱🌱  ║ 🌱    ║
> ║ (época ppal.)  ║       ║       ║       ║       ║       ║       ║       ║       ║ prep  ║TODOS  ║emerg  ║desar  ║
> ╠════════════════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╬═══════╣
> ║ DISPONIBILIDAD ║       ║       ║       ║       ║       ║       ║       ║       ║       ║       ║       ║       ║
> ║ EN RESERVA     ║       ║       ║       ║       ║       ║       ║       ║       ║       ║       ║       ║       ║
> ╠────────────────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╣
> ║ Quinua         ║ ▓▓▓▓  ║ ▓▓▓   ║ ▓▓    ║ ████  ║ ████  ║ ████  ║ ████  ║ ████  ║ ▓▓▓▓  ║ ▓▓▓   ║ ▓▓    ║ ▓     ║
> ║ (reserva %)    ║ 35%   ║ 25%   ║ 15%   ║ 100%  ║ 90%   ║ 80%   ║ 70%   ║ 60%   ║ 50%   ║ 45%   ║ 40%   ║ 35%   ║
> ╠────────────────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╣
> ║ Chocho         ║ ▓▓▓▓  ║ ▓▓▓   ║ ▓▓    ║ ▓     ║ ████  ║ ████  ║ ████  ║ ████  ║ ▓▓▓▓  ║ ▓▓▓   ║ ▓▓    ║ ▓     ║
> ║ (reserva %)    ║ 30%   ║ 20%   ║ 15%   ║ 10%   ║ 100%  ║ 90%   ║ 80%   ║ 70%   ║ 60%   ║ 50%   ║ 40%   ║ 30%   ║
> ╠────────────────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╣
> ║ Maíz           ║ ▓▓▓▓  ║ ▓▓▓   ║ ▓▓    ║ ▓     ║ ▓     ║ ████  ║ ████  ║ ████  ║ ████  ║ ▓▓▓▓  ║ ▓▓▓   ║ ▓▓    ║
> ║ (reserva %)    ║ 40%   ║ 35%   ║ 30%   ║ 25%   ║ 20%   ║ 100%  ║ 90%   ║ 80%   ║ 70%   ║ 60%   ║ 50%   ║ 45%   ║
> ╠────────────────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╬───────╣
> ║ PERÍODO        ║░░░░░░░║░░░░░░░║░░░░░░░║       ║       ║       ║       ║       ║░░░░░░░║░░░░░░░║░░░░░░░║░░░░░░░║
> ║ DE ESCASEZ     ║CRÍTICO║ MEDIO ║ LEVE  ║       ║       ║       ║       ║       ║ LEVE  ║       ║       ║       ║
> ╚════════════════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╩═══════╝
> 
> LEYENDA:
> ████ Cosecha reciente, reservas llenas (90-100%)
> ▓▓▓▓ Reservas disminuyendo (50-89%)
> ▓▓   Reservas bajas (20-49%)
> ▓    Reservas críticas (10-19%)
> ░░░  Período de mayor dependencia de reservas
> 
> ESTRATEGIA PARA PERÍODO DE ESCASEZ (Ene-Mar):
> • Maximizar consumo de tubérculos almacenados (papa, oca)
> • Consumir chocho desamargado conservado en refrigeración/salmuera
> • Amaranto almacenado como reserva de hierro
> • Huevos y cuyes como proteína de emergencia
> • NO CONSUMIR semilla reservada para próxima siembra
> ```

## 🍽️ 6.5 Menú Tipo Basado en Granos Andinos

> [!tip]- **👨‍🍳 Ejemplo de Alimentación Diaria - Menú Tipo Familia Andina**
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                    MENÚ TIPO DIARIO - FAMILIA ANDINA                          ║
> ║                    (5 personas, basado en granos andinos)                     ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  ☀️ DESAYUNO (6:00 AM - antes de ir al campo)                                 ║
> ║  ─────────────────────────────────────────────                                ║
> ║  • Colada de quinua con leche/agua                                           ║
> ║    (50g quinua/persona = 250g total)                                         ║
> ║  • Tostado de maíz (30g/persona)                                             ║
> ║  • Huevo cocido (si disponible)                                              ║
> ║                                                                               ║
> ║  Aporte: ~500 kcal, 20g proteína por persona                                 ║
> ║                                                                               ║
> ║  ──────────────────────────────────────────────────────────────────────────  ║
> ║                                                                               ║
> ║  🌾 CUCAYO/FIAMBRE (10:00 AM - en el campo)                                   ║
> ║  ─────────────────────────────────────────────                                ║
> ║  • Mote (maíz pelado) con chocho                                             ║
> ║    (40g maíz + 30g chocho/persona)                                           ║
> ║  • Habas tostadas o canguil                                                  ║
> ║  • Agua de hierbas                                                           ║
> ║                                                                               ║
> ║  Aporte: ~400 kcal, 18g proteína por persona                                 ║
> ║                                                                               ║
> ║  ──────────────────────────────────────────────────────────────────────────  ║
> ║                                                                               ║
> ║  🍲 ALMUERZO (1:00 PM - comida principal)                                     ║
> ║  ─────────────────────────────────────────────                                ║
> ║  • Sopa de quinua con papas y verduras                                       ║
> ║    (60g quinua + 200g papa/persona)                                          ║
> ║  • Segundo: Locro de melloco con cuy o huevo                                 ║
> ║  • Arroz de cebada o maíz                                                    ║
> ║                                                                               ║
> ║  Aporte: ~800 kcal, 35g proteína por persona                                 ║
> ║                                                                               ║
> ║  ──────────────────────────────────────────────────────────────────────────  ║
> ║                                                                               ║
> ║  🥣 MERIENDA (7:00 PM - antes de dormir)                                      ║
> ║  ─────────────────────────────────────────────                                ║
> ║  • Colada de amaranto o cañihuaco                                            ║
> ║    (30g/persona)                                                             ║
> ║  • Pan o tortillas de maíz                                                   ║
> ║  • Ceviche de chocho (cuando disponible)                                     ║
> ║                                                                               ║
> ║  Aporte: ~400 kcal, 15g proteína por persona                                 ║
> ║                                                                               ║
> ║  ═══════════════════════════════════════════════════════════════════════════ ║
> ║                                                                               ║
> ║  TOTAL DIARIO POR PERSONA:                                                    ║
> ║  • Calorías: ~2,100 kcal                                                     ║
> ║  • Proteína: ~88g (supera requerimiento promedio)                            ║
> ║  • Complementar con: vegetales frescos, frutas locales, grasas               ║
> ║                                                                               ║
> ║  CONSUMO DIARIO DE GRANOS (familia 5 personas):                               ║
> ║  • Quinua: 250-300g                                                          ║
> ║  • Maíz: 400-500g                                                            ║
> ║  • Chocho: 150-200g (desamargado)                                            ║
> ║  • Amaranto/Cañihua: 100-150g                                                ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

## 📖 6.6 Recetas Básicas de Supervivencia

> [!example]- **👩‍🍳 Recetario Básico - Platos Fundamentales con Granos Andinos**
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                              RECETARIO BÁSICO                                 ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                               ║
> ║  RECETA 1: SOPA DE QUINUA (Plato principal, 6 porciones)                      ║
> ║  ════════════════════════════════════════════════                             ║
> ║  Ingredientes:                                                                ║
> ║  • 200g quinua lavada                                                        ║
> ║  • 500g papas peladas y cortadas                                             ║
> ║  • 2 litros agua                                                             ║
> ║  • Cebolla, ajo, sal                                                         ║
> ║  • Leche (opcional)                                                          ║
> ║  • Hierbas frescas (cilantro, paico)                                         ║
> ║                                                                               ║
> ║  Preparación:                                                                 ║
> ║  1. Lavar quinua hasta que el agua salga clara (eliminar saponinas)          ║
> ║  2. Hacer refrito con cebolla y ajo                                          ║
> ║  3. Agregar agua y papas, hervir 10 min                                      ║
> ║  4. Añadir quinua, cocinar 15 min más                                        ║
> ║  5. Agregar leche al final si disponible                                     ║
> ║  6. Servir con hierbas frescas                                               ║
> ║                                                                               ║
> ║  ──────────────────────────────────────────────────────────────────────────  ║
> ║                                                                               ║
> ║  RECETA 2: CEVICHE DE CHOCHO (Plato frío, alto en proteína)                   ║
> ║  ═══════════════════════════════════════════════════════════                  ║
> ║  Ingredientes:                                                                ║
> ║  • 500g chocho desamargado                                                   ║
> ║  • 2 tomates picados                                                         ║
> ║  • 1 cebolla en juliana (encurtida en limón)                                 ║
> ║  • Jugo de 4-5 limones                                                       ║
> ║  • Cilantro picado                                                           ║
> ║  • Sal, pimienta                                                             ║
> ║  • Aceite (opcional)                                                         ║
> ║                                                                               ║
> ║  Preparación:                                                                 ║
> ║  1. Escurrir bien el chocho desamargado                                      ║
> ║  2. Encurtir cebolla en limón y sal por 15 min                               ║
> ║  3. Mezclar todos los ingredientes                                           ║
> ║  4. Reposar 30 min en refrigeración                                          ║
> ║  5. Servir con maíz tostado o chifles                                        ║
> ║                                                                               ║
> ║  ──────────────────────────────────────────────────────────────────────────  ║
> ║                                                                               ║
> ║  RECETA 3: COLADA DE CAÑIHUACO (Bebida nutritiva caliente)                    ║
> ║  ═════════════════════════════════════════════════════════                    ║
> ║  Ingredientes:                                                                ║
> ║  • 100g cañihuaco (cañihua tostada y molida)                                 ║
> ║  • 1 litro de agua o leche                                                   ║
> ║  • Panela o miel al gusto                                                    ║
> ║  • Canela (opcional)                                                         ║
> ║                                                                               ║
> ║  Preparación:                                                                 ║
> ║  1. Disolver cañihuaco en un poco de agua fría                               ║
> ║  2. Hervir el resto del agua con canela                                      ║
> ║  3. Añadir la mezcla de cañihuaco revolviendo                                ║
> ║  4. Cocinar a fuego lento 5 min sin dejar de mover                           ║
> ║  5. Endulzar al gusto                                                        ║
> ║  6. Servir caliente                                                          ║
> ║                                                                               ║
> ║  Nota: Alta en hierro, ideal para niños y embarazadas                        ║
> ║                                                                               ║
> ║  ──────────────────────────────────────────────────────────────────────────  ║
> ║                                                                               ║
> ║  RECETA 4: MOTE CON CHICHARRÓN DE CUY (Festivo, alto en calorías)            ║
> ║  ════════════════════════════════════════════════════════════════            ║
> ║  Ingredientes:                                                                ║
> ║  • 500g mote (maíz pelado, precocido)                                        ║
> ║  • 1 cuy entero (1-1.2 kg)                                                   ║
> ║  • Manteca de cerdo o aceite                                                 ║
> ║  • Ajo, comino, sal                                                          ║
> ║                                                                               ║
> ║  Preparación:                                                                 ║
> ║  1. Hervir mote hasta que esté suave (2-3 horas si está seco)                ║
> ║  2. Limpiar cuy, sazonar con ajo, comino, sal                                ║
> ║  3. Freír en abundante manteca hasta dorar                                   ║
> ║  4. Servir mote con presas de cuy                                            ║
> ║  5. Acompañar con ají y encurtido de cebolla                                 ║
> ║                                                                               ║
> ║  ──────────────────────────────────────────────────────────────────────────  ║
> ║                                                                               ║
> ║  RECETA 5: PINOL DE MACHICA (Alimento de emergencia/viaje)                    ║
> ║  ═════════════════════════════════════════════════════════                    ║
> ║  Ingredientes:                                                                ║
> ║  • 200g harina de cebada tostada (machica)                                   ║
> ║  • 50g harina de quinua o amaranto                                           ║
> ║  • Panela rallada al gusto                                                   ║
> ║  • Canela molida                                                             ║
> ║                                                                               ║
> ║  Preparación:                                                                 ║
> ║  1. Mezclar todos los ingredientes en seco                                   ║
> ║  2. Consumir directamente o con un poco de agua                              ║
> ║  3. Almacenar en recipiente hermético                                        ║
> ║                                                                               ║
> ║  Uso: Alimento de emergencia, viajes largos, trabajo en altura              ║
> ║  Duración: Varios meses si está bien sellado                                 ║
> ║                                                                               ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```
---
## 7.0 SIMULADOR SPAG - INTRODUCCIÓN

> [!abstract]+ Propósito del Simulador
> 
> El **SPAG (Sistema de Planificación Agrícola de Granos Andinos)** es una herramienta digital integrada que permite:
> 
> 1. **Planificar** la producción según área disponible y composición familiar
> 2. **Simular** escenarios de siembra y cosecha
> 3. **Registrar** datos reales de producción día a día
> 4. **Comparar** resultados reales vs. proyectados
> 5. **Consultar** el protocolo completo en formato e-book
> 6. **Exportar** reportes en PDF y datos en CSV

### 7.1 Código HTML del Simulador SPAG

El siguiente código HTML contiene el simulador completo. Para usarlo:

1. Copiar todo el código en un archivo llamado simulador_plantas_sierra.html
2. Abrir con cualquier navegador web moderno
3. Funciona offline (no requiere internet después de cargar)


### 7.2 📱 Funcionalidades del Simulador

> [!tip]+ 🎯 Módulos Principales del SPAG
> 
> |Módulo|Icono|Función|Datos de Entrada|Salida|
> |---|---|---|---|---|
> |**Planificador**|📊|Calcular producción esperada|Zona, altitud, área, familia|kg por cultivo, cobertura|
> |**Calendario**|📅|Visualizar ciclo agrícola|Mes actual|Siembras, cosechas, alertas|
> |**Registros**|📋|Documentar actividades|Fecha, cultivo, cantidad|Historial, totales|
> |**Protocolo**|📖|Consulta técnica|Navegación por índice|Contenido PC-4.6|

> [!example]+ 📐 Ejemplo de Cálculo del Simulador
> 
> **Datos de entrada:**
> 
> - Zona: Chimborazo
> - Altitud: 3200 msnm
> - Familia: 5 personas
> - Área total: 5000 m²
> - % para granos: 50%
> - Riego: Bueno
> 
> **Resultados calculados:**
> 
> |Cultivo|Área (m²)|Producción (kg)|
> |---|---|---|
> |🌾 Quinua|750|124|
> |🫘 Chocho|625|83|
> |🌽 Maíz|625|172|
> |🌿 Amaranto|300|50|
> |❄️ Cañihua|200|18|
> |**TOTAL**|**2500**|**447 kg**|
> 
> **Cobertura:** 89% de necesidades (500 kg/año para 5 personas)

> [!note]+ 🎨 Imagen: Dashboard del Simulador en Uso
> 
>  ![](Pasted%20image%2020260115213318.png)
---
## 8.0 🐛 MANEJO INTEGRADO DE PLAGAS Y ENFERMEDADES

> [!quote]+ 🌿 Principio Ancestral  
> _"Mana tukuy kurukunaka mana allichu"_  
> **"No todos los insectos son malos"**  
> — Sabiduría agrícola Kichwa

> [!abstract]+ 🎯 Filosofía del Control Integrado Andino
> 
> El manejo de plagas en la chakra andina se basa en **PREVENCIÓN**:
> 
> |Principio|Descripción|Icono|
> |---|---|---|
> |**Diversidad**|Policultivo confunde plagas|🌈|
> |**Suelo sano**|Nutrición = resistencia|🌱|
> |**Rotación**|Rompe ciclos de plagas|🔄|
> |**Enemigos naturales**|Proteger predadores|🐞|
> |**Intervención mínima**|Solo si daño significativo|⚖️|

> [!info]+ 📊 Pirámide del Manejo Integrado de Plagas
> 
> 
> 
> ```
>                           ╱╲
>                          ╱5 ╲  🧪 QUÍMICO (Solo emergencia)
>                         ╱────╲
>                        ╱  4   ╲  🦠 BIOLÓGICO (Bacillus, hongos)
>                       ╱────────╲
>                      ╱    3     ╲  🪤 MECÁNICO (Trampas, barreras)
>                     ╱────────────╲
>                    ╱      2       ╲  🌿 CULTURAL (Rotación, fechas)
>                   ╱────────────────╲
>                  ╱    B A S E       ╲  🛡️ PREVENCIÓN (Suelo, semilla sana)
>                 ╱════════════════════╲
> 
>   ⬆️ Subir de nivel SOLO cuando el anterior no es suficiente
> ```


### 8.1 🌾 Plagas de la QUINUA

> [!warning]+ ⚠️ MILDIU - Enfermedad #1 de la Quinua
> 
> **Nombre científico:** _Peronospora variabilis_
> 
> |Aspecto|Detalle|
> |---|---|
> |**Síntomas**|🍂 Manchas amarillas en haz, polvo gris en envés|
> |**Pérdidas**|⚠️ Hasta 100% si no se controla|
> |**Favorece**|💧 Humedad >80%, lluvias, 15-20°C|
> 
> **🛡️ Control Preventivo:**
> 
> - ✅ Variedades tolerantes (INIAP Tunkahuan)
> - ✅ Rotación mínima 3 años
> - ✅ Densidad adecuada (raleo)
> - ✅ Evitar encharcamientos
> 
> **💊 Control Curativo:**
> 
> - 🧪 Caldo bordelés: 100g cobre + 100g cal / 10L agua
> - 🌿 Extracto de cola de caballo
> - 🔥 Eliminar y quemar hojas afectadas

> [!danger]+ 🐛 Otras Plagas de Quinua
> 
> |Plaga|Daño|Control|
> |---|---|---|
> |🦋 **Polilla**|Larvas comen granos|Trampas de luz, Bt|
> |🐜 **Pulgones**|Succionan savia|Ajo-ají, jabón potásico|
> |🐦 **Pájaros**|Comen grano maduro|Espantapájaros, cintas|
> |🐛 **Kcona kcona**|Destruye panoja|Cosecha oportuna|

> [!note]+ 🎨 Imagen: Mildiu en Quinua
> 
>  ![](Pasted%20image%2020260115221450.png)



### 8.2 🫘 Plagas del CHOCHO

> [!danger]+ 🚨 ANTRACNOSIS - Principal Enemigo del Chocho
> 
> **Nombre científico:** _Colletotrichum sp._
> 
> |Aspecto|Detalle|
> |---|---|
> |**Síntomas**|🟤 Manchas hundidas marrón-oscuro en tallos y vainas|
> |**Origen**|🌱 Semilla infectada (principal fuente)|
> |**Favorece**|💧 Humedad alta + 18-25°C|
> 
> **🛡️ LA CLAVE ES LA SEMILLA SANA:**
> 
>  
> 
> ```
>   ┌─────────────────────────────────────────────────────┐
>   │  ✅ Usar semilla CERTIFICADA o de plantas sanas    │
>   │  ✅ Rotación mínima 4 años                          │
>   │  ✅ Eliminar residuos de cosecha anterior          │
>   │  ✅ Tratamiento: agua caliente 52°C x 10 min       │
>   │  ✅ Variedad tolerante: INIAP 451 Guaranguito      │
>   └─────────────────────────────────────────────────────┘
> ```

> [!warning]+ 🐛 Otras Plagas del Chocho
> 
> |Plaga|Daño|Control|
> |---|---|---|
> |🪰 **Mosca de la semilla**|Come semilla germinando|Sembrar más profundo|
> |🐛 **Barrenador del tallo**|Quiebra planta|Eliminar afectadas|
> |🐞 **Chinche**|Deforma granos|Extracto ajo-ají|


### 8.3 🌽 Plagas del MAÍZ

> [!danger]+ 🐛 GUSANO COGOLLERO - El Terror del Maíz
> 
> **Nombre científico:** _Spodoptera frugiperda_
> 
> |Característica|Detalle|
> |---|---|
> |**Identificación**|🐛 Larva verde-gris, cabeza con "Y" invertida|
> |**Daño**|🌽 Come hojas jóvenes, perfora mazorcas|
> |**Pérdidas**|⚠️ 20-70% si no se controla|
> 
> **🛡️ Control Integrado:**
> 
> |Método|Técnica|Icono|
> |---|---|---|
> |**Mecánico**|Revisar cada 2-3 días, eliminar larvas|👋|
> |**Cultural**|CENIZA en cogollo (repelente)|🔥|
> |**Biológico**|Bacillus thuringiensis (Bt) 2g/L|🦠|
> |**Asociación**|Sembrar con fréjol (confunde)|🌱|

> [!warning]+ 🪲 GORGOJO - Plaga de Almacén
> 
> **Ataca el maíz DESPUÉS de la cosecha**
> 
> **Control post-cosecha:**
> 
> - 🌡️ Secar muy bien (<13% humedad)
> - 🫙 Recipientes herméticos
> - 💨 Mezclar con ceniza (1 kg/10 kg maíz)
> - 🌿 Hojas de eucalipto entre el grano
> - ☀️ Exponer al sol cada 2-3 meses


### 8.4 🧪 Recetas de Preparados Orgánicos

> [!tip]+ 🔵 CALDO BORDELÉS (Fungicida Universal)
> 
> **Ingredientes:**
> 
> - 100g sulfato de cobre (piedra azul) 🔵
> - 100g cal viva o apagada ⚪
> - 10 litros de agua 💧
> - 2 recipientes plásticos (NO metal) 🪣
> 
> **Preparación:**
> 
>  
> 
> ```
>   1️⃣ Disolver cobre en 5L agua tibia (Recipiente A)
>   2️⃣ Disolver cal en 5L agua (Recipiente B)
>   3️⃣ Verter A sobre B (¡nunca al revés!)
>   4️⃣ Mezclar con palo de madera
>   5️⃣ Prueba del clavo: introducir 3 min
>       → Si se oxida: agregar más cal
>       → Si queda limpio: ✅ Listo
>   6️⃣ Colar antes de aplicar
> ```
> 
> **Uso:** Cada 10-15 días en época húmeda  
> **Válido para:** Mildiu, royas, manchas foliares  
> ⚠️ No aplicar en floración intensa

> [!tip]+ 🌶️ EXTRACTO DE AJO-AJÍ (Insecticida-Repelente)
> 
> **Ingredientes:**
> 
> - 100g de ajo (3 cabezas) 🧄
> - 50g de ají picante fresco 🌶️
> - 1 litro de agua 💧
> - 20g de jabón negro (rallado) 🧼
> 
> **Preparación:**
> 
>  
> 
> ```
>   1️⃣ Licuar ajo y ají con poco agua
>   2️⃣ Reposar 24 horas tapado
>   3️⃣ Colar muy bien
>   4️⃣ Agregar jabón disuelto
>   5️⃣ Completar a 1 litro
>   6️⃣ Para usar: 100ml en 1L agua
> ```
> 
> **Uso:** Contra pulgones, trips, ácaros, orugas pequeñas  
> ⚠️ Aplicar temprano AM o atardecer  
> ⚠️ Usar guantes, evitar contacto con ojos

> [!tip]+ 🌿 PURÍN DE ORTIGA (Fertilizante + Fortalecedor)
> 
> **Ingredientes:**
> 
> - 1 kg ortiga fresca 🌿
> - 10 litros agua (lluvia preferible) 💧
> - Recipiente plástico con tapa 🪣
> 
> **Preparación:**
> 
>  
> 
> ```
>   1️⃣ Picar ortiga (usar guantes)
>   2️⃣ Colocar en agua, tapar (no hermético)
>   3️⃣ Revolver cada 2-3 días
>   4️⃣ Fermentar 15-20 días
>   5️⃣ Listo cuando huele fuerte
>   6️⃣ Colar y guardar en oscuro
> ```
> 
> |Aplicación|Dilución|Uso|
> |---|---|---|
> |**Foliar**|1:20|Fortalecer hojas|
> |**Suelo**|1:10|Fertilizar|

> [!note]+ 🎨 Imagen: Preparación de Caldo Bordelés
> 
>  ![](Pasted%20image%2020260115213632.png)

---

## 9.0 ❄️ ESTRATEGIAS DE RESILIENCIA CLIMÁTICA

### 9.1 Manejo de Heladas

> [!danger]+ ❄️ PROTOCOLO ANTI-HELADAS (Período: Jun-Ago)
> 
> **FASE 1: PREDICCIÓN (24-72 horas antes)**
> 
> |Indicador|Señal|Nivel|
> |---|---|---|
> |☀️ Día despejado|Cielo muy azul|⚠️ ALERTA|
> |🌙 Noche despejada|Muchas estrellas|⚠️ ALERTA|
> |💨 Sin viento|Calma al atardecer|⚠️ ALERTA|
> |💧 Baja humedad|Aire seco|⚠️ ALERTA|
> |🌡️ Descenso rápido|Frío después del ocaso|⚠️ ALERTA|
> 
>  
> 
> ```
>   3+ indicadores = HELADA PROBABLE
>   5 indicadores = HELADA SEGURA → ACTIVAR PROTOCOLO
> ```

> [!warning]+ 🌙 FASE 2: PREPARACIÓN (Tarde anterior)
> 
> **💧 Riego Preventivo (Método más efectivo):**
> 
>  
> 
> ```
>   ┌─────────────────────────────────────────────────────┐
>   │  • Regar abundantemente el suelo (3-5 PM)           │
>   │  • El agua almacena calor durante el día           │
>   │  • Al congelarse libera calor (protege)            │
>   │  • Suelo húmedo = 2-3°C más cálido que seco       │
>   └─────────────────────────────────────────────────────┘
> ```
> 
> **🔥 Preparar materiales para humo:**
> 
> - Paja y rastrojos húmedos
> - Estiércol seco (arde lento)
> - Aserrín húmedo
> - Hojas verdes

> [!danger]+ 🔥 FASE 3: ACCIÓN NOCTURNA (3:00 - 6:00 AM)
> 
> **Método del Humo:**
> 
>  
> 
> ```
>         VIENTO FRÍO
>             ↓
>      🔥────────🔥────────🔥   ← Línea de fogatas
>             │
>      ┌──────┴──────┐
>      │   CULTIVO   │ ← Área protegida
>      │             │
>      └─────────────┘
> ```
> 
> |Paso|Acción|
> |---|---|
> |⏰ 3:00 AM|Iniciar fogatas|
> |🔥 Material|Paja HÚMEDA (humo, no llama)|
> |📏 Distancia|Cada 10-15 metros|
> |⏱️ Duración|Hasta que salga el sol|

> [!success]+ ☀️ FASE 4: EVALUACIÓN (Día siguiente)
> 
> **Esperar 24-48 horas para evaluar daño:**
> 
> |Nivel Daño|Síntoma|Acción|
> |---|---|---|
> |🟢 <25%|Hojas quemadas|Recupera solo, abonar|
> |🟡 25-50%|Marchitez parcial|Cuidar, evaluar en 1 semana|
> |🟠 50-75%|Daño severo|Evaluar si vale mantener|
> |🔴 >75%|Tallo dañado|Considerar resiembra|
> 
> **Tratamiento post-helada:**
> 
> - ❌ NO podar inmediatamente
> - ✅ Aplicar abono foliar a los 3-5 días
> - ✅ Mantener humedad del suelo
> - ✅ Podar partes muertas después de 2 semanas

> [!abstract]+ 🧊 Tolerancia de Cultivos a Heladas
> 
> |Cultivo|Tolerancia|Etapa Sensible|Resistencia|
> |---|---|---|---|
> |❄️ Cañihua|**-8°C**|Floración|⭐⭐⭐⭐⭐|
> |🌾 Quinua|-4°C a -6°C|Grano lechoso|⭐⭐⭐⭐|
> |🫘 Chocho|-4°C|Floración|⭐⭐⭐⭐|
> |🌿 Amaranto|-2°C|Plántula|⭐⭐|
> |🌽 Maíz|-2°C|Emergencia|⭐|


### 9.2 🌵 Manejo de Sequía

> [!warning]+ 🌵 PROTOCOLO ANTI-SEQUÍA (Período: Jul-Sep)
> 
> **ESTRATEGIAS PREVENTIVAS:**
> 
> |Estrategia|Detalle|Icono|
> |---|---|---|
> |**Cosecha de agua**|Reservorio 5,000-10,000 L|💧|
> |**Mulch**|Paja 5-10 cm reduce 50% evaporación|🌾|
> |**Siembra temprana**|Aprovechar lluvias Oct-Nov|📅|
> |**Cultivos tolerantes**|Chocho > Cañihua > Quinua|🌱|

> [!tip]+ 💧 Priorización de Riego (Agua Limitada)
> 
>  
> 
> ```
>   🔴 PRIORIDAD 1 (Regar siempre):
>      • Cultivos en FLORACIÓN
>      • Semilleros y plántulas
>      • Animales (cuyes, gallinas)
>   
>   🟡 PRIORIDAD 2 (Si hay agua):
>      • Llenado de grano
>      • Huerto familiar
>   
>   🟢 PRIORIDAD 3 (Pueden esperar):
>      • Etapa vegetativa
>      • Chocho (muy tolerante)
>      • Cañihua (extremadamente tolerante)
> ```

> [!abstract]+ 📊 Requerimientos Mínimos de Agua
> 
> |Cultivo|Mínimo/ciclo|Etapa Crítica|Tolerancia|
> |---|---|---|---|
> |🫘 Chocho|350 mm|Floración|⭐⭐⭐⭐⭐|
> |❄️ Cañihua|400 mm|Llenado|⭐⭐⭐⭐⭐|
> |🌾 Quinua|400 mm|Floración|⭐⭐⭐⭐|
> |🌿 Amaranto|450 mm|Floración|⭐⭐⭐|
> |🌽 Maíz|500 mm|Espigamiento|⭐⭐|


### 9.3 ⛈️ Manejo de Granizadas

> [!danger]+ ⛈️ PROTOCOLO ANTI-GRANIZO
> 
> **Señales de Alerta (15-60 min antes):**
> 
> |Señal|Descripción|Icono|
> |---|---|---|
> |Nubes oscuras|Desarrollo vertical|⛈️|
> |Temperatura|Descenso brusco|🌡️|
> |Viento|Fuerte y frío repentino|💨|
> |Color cielo|Verdoso|🟢|
> |Truenos|Fuertes y frecuentes|⚡|

> [!warning]+ 🛡️ Protección Inmediata
> 
> **Si tiene coberturas preparadas:**
> 
> - Cubrir cultivos más valiosos/sensibles
> - Priorizar: Quinua floración > Amaranto > Maíz
> - Usar: Lonas, plásticos, mallas, costales
> - Sujetar bien contra el viento
> 
> **Si NO tiene coberturas:**
> 
> - Proteger semilleros con baldes invertidos
> - ⚠️ Refugiarse (granizo es peligroso)
> - Aceptar pérdida parcial

> [!success]+ 📋 Evaluación Post-Granizada
> 
> |Daño|Pronóstico|Acción|
> |---|---|---|
> |🟢 Hojas perforadas (<30%)|RECUPERABLE|Abonar foliar|
> |🟡 Hojas destruidas (30-60%)|PARCIAL|Evaluar en 1 semana|
> |🟠 Tallo doblado (no roto)|POSIBLE|Aporcar para soporte|
> |🔴 Tallo roto|PÉRDIDA|Considerar resiembra|

> [!note]+ 🎨 Imagen: Protección contra Heladas
> 
>  ![](Pasted%20image%2020260115214108.png)

---

## 10.0 🦙 INTEGRACIÓN CON ANIMALES ANDINOS

### 10.1 El Ciclo Integrado

> [!abstract]+ 🔄 Sistema Integrado Chakra-Animal
> 
> 
> 
> ```mermaid
> flowchart TB
>     subgraph GRANOS["🌾 GRANOS ANDINOS"]
>         Q[Quinua]
>         C[Chocho]
>         M[Maíz]
>     end
>     
>     subgraph RESIDUOS["♻️ RESIDUOS"]
>         R1[Hojas y tallos]
>         R2[Grano pequeño]
>         R3[Rastrojos]
>     end
>     
>     subgraph ANIMALES["🐾 ANIMALES"]
>         CU[🐹 Cuyes]
>         GA[🐔 Gallinas]
>         OV[🐑 Ovejas]
>     end
>     
>     subgraph PRODUCTOS["📦 PRODUCTOS"]
>         P1[Carne/Huevos]
>         P2[Estiércol]
>     end
>     
>     subgraph FERTILIDAD["🌱 FERTILIDAD"]
>         CO[Compost]
>         SU[Suelo mejorado]
>     end
>     
>     GRANOS --> RESIDUOS
>     RESIDUOS --> ANIMALES
>     ANIMALES --> PRODUCTOS
>     P2 --> FERTILIDAD
>     FERTILIDAD --> GRANOS
>     
>     style GRANOS fill:#8fbc8f,stroke:#4a6a4a
>     style ANIMALES fill:#daa520,stroke:#8b6914
>     style FERTILIDAD fill:#6b8e6b,stroke:#3a5a3a
> ```


### 10.2 🐹 Cuyes - El Animal Perfecto

> [!tip]+ 🐹 Integración de Cuyes con Granos Andinos
> 
> **¿Por qué cuyes?**
> 
> |Ventaja|Detalle|Icono|
> |---|---|---|
> |**Proteína**|20% más que pollo|💪|
> |**Alimentación**|Residuos de granos|♻️|
> |**Estiércol**|Mejor abono para chakra|🌱|
> |**Reproducción**|4-5 crías cada 3 meses|🐣|
> |**Espacio**|Mínimo requerido|📐|
> |**Tradición**|5,000+ años andinos|🏺|

> [!info]+ 🥬 Alimentación con Productos de la Chakra
> 
> |Fuente|Uso|Cantidad/cuy/día|
> |---|---|---|
> |🌽 Hojas de maíz|Base de dieta|150-200g|
> |🌾 Hojas de quinua|Excelente forraje|100-150g|
> |🫘 Hojas de chocho|⚠️ Máximo 10%|Con precaución|
> |🌿 Tallos de amaranto|Ricos en proteína|Variable|
> |🌽 Maíz molido|Suplemento energético|10-20g|
> |🍀 Alfalfa|Ideal si hay|150-200g|
> 
> **Dieta diaria (cuy adulto 1 kg):**
> 
> - Forraje verde: 200-250g
> - Concentrado: 15-20g
> - Agua: Siempre disponible

> [!success]+ 📊 Producción de Estiércol (Cuyasa)
> 
> **Un cuy produce:**
> 
> - 30-40g estiércol fresco/día
> - 10-15 kg/año
> 
> **Con 20 cuyes reproductores:**
> 
>  
> 
> ```
>   ┌─────────────────────────────────────────┐
>   │  📊 200-300 kg estiércol/año           │
>   │  🌱 Suficiente para 100-150 m² chakra  │
>   │  ✅ "Frío" - puede usarse más fresco   │
>   └─────────────────────────────────────────┘
> ```

> [!example]+ 👨‍👩‍👧‍👦 Dimensionamiento para Familia de 5
> 
> **Objetivo:** 2 cuyes/semana para consumo
> 
> |Componente|Cantidad|
> |---|---|
> |🐹 Hembras reproductoras|15-20|
> |🐹 Machos reproductores|2-3|
> |📐 Espacio galpón|3-4 m²|
> |🐣 Producción anual|150-250 cuyes|
> |🍖 Carne disponible|80-160 kg/año|
> |💩 Estiércol producido|250 kg/año|


### 10.3 🐔 Gallinas y Otros Animales

> [!tip]+ 🐔 Gallinas Criollas en la Chakra
> 
> **Aportes:**
> 
> - 🥚 150-200 huevos/gallina/año
> - 🍗 Carne (ocasional)
> - 🐛 Control de plagas (comen insectos)
> - 💩 Gallinaza (rico en nitrógeno)
> 
> **Alimentación con granos:**
> 
> |Alimento|Cantidad/gallina/día|
> |---|---|
> |🌽 Maíz (grano)|50-80g|
> |🌾 Quinua (grano)|10-20g|
> |🌿 Amaranto|10-15g|
> |🫘 Chocho cocido|10-15g ⚠️ Solo desamargado|
> 
> **Dimensionamiento:**
> 
> - 6-10 gallinas + 1 gallo
> - 4-6 m² gallinero
> - 4-7 huevos/día en temporada alta

> [!info]+ 🐑 Ovejas y 🦙 Camélidos
> 
> **OVEJAS:**
> 
> - Carne, lana, estiércol
> - Pastoreo en lotes en DESCANSO
> - Control de malezas
> - 3-5 ovejas + 1 carnero mínimo
> - Requiere más espacio (páramo comunal)
> 
> **LLAMAS (zonas >3500 msnm):**
> 
> - Carga/transporte (30-40 kg)
> - Fibra y carne
> - TAKIA (estiércol): combustible + abono
> - Una llama = ~1000 kg takia/año
> - Más viable a nivel comunitario

> [!note]+ 🎨 Imagen: Sistema Integrado Chakra-Animal
> 
>  ![](Pasted%20image%2020260115215707.png)


### 10.4 📊 Balance del Sistema Integrado

> [!abstract]+ 🏠 Modelo Completo para Familia de 5
> 
> **COMPONENTE VEGETAL (8,000 m²):**
> 
> |Cultivo|Área (m²)|Producción (kg/año)|
> |---|---|---|
> |🌾 Quinua|1,200|180|
> |🫘 Chocho|1,000|120|
> |🌽 Maíz|900|225|
> |🥔 Papas|800|1,600|
> |🥕 Otros tubérculos|400|600|
> |🌿 Amaranto|300|45|
> |❄️ Cañihua|200|16|
> |🫛 Habas/fréjol|400|80|
> |🥬 Huerto|400|Variable|
> |🌿 Medicinales|200|Autoconsumo|
> |🌱 Descanso|1,200|Rotación|
> |🛤️ Caminos|1,000|-|
> 
> **COMPONENTE ANIMAL:**
> 
> |Animal|Cantidad|Producción Anual|
> |---|---|---|
> |🐹 Cuyes|20♀ + 3♂|150-200 cuyes, 250kg estiércol|
> |🐔 Gallinas|8♀ + 1♂|1,200-1,500 huevos, 150kg gallinaza|
> |🐑 Ovejas|3-5|Lana, 1-2 corderos, 500kg estiércol|

> [!success]+ 📈 Balance Nutricional Anual
> 
> |Nutriente|Necesidad|Producción|Cobertura|
> |---|---|---|---|
> |🔥 Calorías|3,650,000 kcal|~2,500,000|**68%** ✓|
> |💪 Proteína|71 kg|~85 kg|**120%** ✓✓|
> |🩸 Hierro|6.2 kg|~4.5 kg|73%|
> |🥚 Huevos|1,000 u|1,200-1,500|**120%** ✓✓|
> |🍖 Carne|100 kg|130-180 kg|**150%** ✓✓|
> 
>  
> 
> ```
>   ┌─────────────────────────────────────────────────────────┐
>   │  ✅ RESULTADO:                                          │
>   │  • Autosuficiente en PROTEÍNA (granos + animales)      │
>   │  • ~70% en CALORÍAS (complementar con tubérculos)      │
>   │  • Excedente para trueque/venta                        │
>   └─────────────────────────────────────────────────────────┘
> ```

### 10.5 Diagrama Visual del Sistema Integrado

> [!note]+ 🎨 IMAGEN: Sistema Chakra-Animal Integrado
> 
>  ![](Pasted%20image%2020260115215924.png)
---
## 11.0 ⚙️ PROCESAMIENTO POST-COSECHA DE GRANOS ANDINOS

> [!abstract]+ 🎯 Objetivos del Procesamiento
> 
> El procesamiento post-cosecha tiene tres objetivos principales:
> 
> |Objetivo|Descripción|Icono|
> |---|---|---|
> |**Conservación**|Reducir humedad para almacenamiento|💧➡️🌾|
> |**Seguridad**|Eliminar compuestos tóxicos|⚠️➡️✅|
> |**Palatabilidad**|Mejorar sabor y digestibilidad|😋|

> [!info]+ 📊 Flujo General de Procesamiento
> 
>   
> 
> ```
>   🌾 COSECHA
>       │
>       ▼
>   ┌──────────────────┐
>   │  ☀️ SECADO       │  3-7 días según clima
>   │  EN CAMPO        │  Formar parvas, proteger de lluvia
>   └────────┬─────────┘
>            │
>            ▼
>   ┌──────────────────┐
>   │  ⚙️ TRILLA       │  Separar grano de planta
>   │                  │  Manual o mecánica
>   └────────┬─────────┘
>            │
>            ▼
>   ┌──────────────────┐
>   │  💨 VENTEO       │  Eliminar paja, hojas, polvo
>   │  (Limpieza 1)    │
>   └────────┬─────────┘
>            │
>            ▼
>   ┌──────────────────┐
>   │  🔲 CRIBADO      │  Separar por tamaño
>   │  (Limpieza 2)    │  Eliminar piedras, tierra
>   └────────┬─────────┘
>            │
>   ┌────────┴─────────┬────────────────┬────────────────┐
>   │                  │                │                │
>   ▼                  ▼                ▼                ▼
>   ┌────────┐   ┌────────┐   ┌────────┐   ┌────────┐
>   │🌾QUINUA│   │🫘CHOCHO│   │🌽 MAÍZ │   │❄️CAÑIHUA│
>   │        │   │        │   │        │   │        │
>   │LAVADO  │   │DESAMAR-│   │SECADO  │   │TOSTADO │
>   │Saponin.│   │ GADO   │   │FINAL   │   │Cañihuaco│
>   └────────┘   └────────┘   └────────┘   └────────┘
>            │                  │
>            └─────────┬────────┘
>                      ▼
>             ┌──────────────────┐
>             │  📦 ALMACENAR    │  12-13% humedad
>             │  Hermético/Seco  │  Lugar fresco
>             └──────────────────┘
> ```


### 11.1 🌾 Procesamiento de QUINUA - Lavado de Saponinas

> [!warning]+ ⚠️ Las Saponinas - Por qué Lavar es Obligatorio
> 
> |Aspecto|Detalle|
> |---|---|
> |**¿Qué son?**|Compuestos amargos en la cáscara del grano|
> |**Función natural**|Proteger de aves e insectos|
> |**En humanos**|Sabor MUY amargo, irritan intestino|
> |**Contenido**|0-6% según variedad|
> 
> **Tipos de variedades:**
> 
> - 🟢 **Dulces** (<0.11%): Menos lavado necesario
> - 🟡 **Semi-amargas**: Lavado moderado
> - 🔴 **Amargas** (2-6%): Lavado exhaustivo obligatorio
> 
> 💡 **INIAP Tunkahuan** es variedad "dulce" con baja saponina

> [!tip]+ 🚿 Método de Lavado Tradicional (Paso a Paso)
> 
> **Materiales necesarios:**
> 
> - 🪣 Recipiente grande (balde, batea)
> - 💧 Agua limpia abundante (10-15 L por kg quinua)
> - 🥣 Colador o tela fina
> 
> ---
> 
> **PASO 1: Remojo inicial** 🕐
> 
>   
> 
> ```
>   ┌─────────────────────────────────────────────┐
>   │  • Colocar quinua en recipiente             │
>   │  • Agregar agua (3:1 agua:quinua)          │
>   │  • Dejar 10-15 minutos                      │
>   │  • Frotar suavemente con las manos         │
>   └─────────────────────────────────────────────┘
> ```
> 
> **PASO 2: Lavados sucesivos** 🔄
> 
>   
> 
> ```
>   ┌─────────────────────────────────────────────┐
>   │  • Escurrir agua jabonosa (espuma=saponinas)│
>   │  • Agregar agua limpia                      │
>   │  • Frotar y escurrir                        │
>   │  • REPETIR 7-10 VECES                       │
>   └─────────────────────────────────────────────┘
> ```
> 
> **PASO 3: Prueba de limpieza** ✅
> 
> |Verificación|Resultado Correcto|
> |---|---|
> |💧 Agua|Completamente CLARA|
> |🫧 Espuma|NO hace espuma al agitar|
> |👅 Sabor|Grano crudo NO amargo|
> 
> **PASO 4: Escurrido y secado** ☀️
> 
>   
> 
> ```
>   ┌─────────────────────────────────────────────┐
>   │  • Escurrir muy bien                        │
>   │  • Extender en capa fina al sol             │
>   │  • Secar hasta 12% humedad                  │
>   │  • Grano cruje, no se marca con uña        │
>   └─────────────────────────────────────────────┘
> ```

> [!success]+ ♻️ Usos del Agua de Lavado (¡No desperdiciar!)
> 
> Las saponinas tienen usos valiosos:
> 
> |Uso|Aplicación|
> |---|---|
> |🧺 **Jabón para ropa**|Lavar directamente|
> |💇 **Champú natural**|Cabello brillante|
> |🐛 **Insecticida**|Diluir 1:10 sobre plantas|
> |🧹 **Detergente**|Limpiar pisos|

> [!note]+ 🎨 Imagen: Proceso de Lavado de Quinua
> 
>   ![](Pasted%20image%2020260115221208.png)


### 11.2 🫘 Procesamiento de CHOCHO - Desamargado

> [!danger]+ 🚨 ADVERTENCIA CRÍTICA - PROCESO OBLIGATORIO
> 
>   
> 
> ```
>   ╔═══════════════════════════════════════════════════════════╗
>   ║  ⚠️⚠️⚠️ EL CHOCHO CRUDO ES TÓXICO ⚠️⚠️⚠️                ║
>   ╠═══════════════════════════════════════════════════════════╣
>   ║                                                           ║
>   ║  Contiene ALCALOIDES (lupanina, esparteína):              ║
>   ║  • 2-4% del peso seco                                     ║
>   ║  • NUNCA consumir sin desamargar                          ║
>   ║  • NUNCA dar a niños, ancianos o animales sin procesar   ║
>   ║                                                           ║
>   ╚═══════════════════════════════════════════════════════════╝
> ```
> 
> **Síntomas de intoxicación:**
> 
> |Nivel|Síntomas|
> |---|---|
> |🟡 **Leve**|Náuseas, vómitos, dolor abdominal, diarrea|
> |🔴 **Grave**|Debilidad muscular, dificultad respiratoria|
> |⚫ **Severo**|Alteraciones cardíacas, ¡puede ser fatal!|

> [!warning]+ 📅 Proceso de Desamargado (5-7 días)
> 
> ---
> 
> **DÍA 1-2: HIDRATACIÓN** 💧
> 
>   
> 
> ```
>   ┌─────────────────────────────────────────────────────────┐
>   │  ✅ Seleccionar granos (descartar dañados, partidos)   │
>   │  ✅ Recipiente plástico o cerámica (NO metal)          │
>   │  ✅ Cubrir con agua fría (3:1 agua:chocho)             │
>   │  ✅ Cambiar agua CADA 12 HORAS (mínimo 2 veces/día)    │
>   │  📏 Granos duplican su tamaño                          │
>   └─────────────────────────────────────────────────────────┘
> ```
> 
> ---
> 
> **DÍA 3: COCCIÓN** 🔥
> 
>   
> 
> ```
>   ┌─────────────────────────────────────────────────────────┐
>   │  1️⃣ Escurrir agua del remojo (DESECHAR - tóxica)       │
>   │  2️⃣ Olla grande con agua limpia                        │
>   │  3️⃣ Hervir durante 1 HORA MÍNIMO                       │
>   │  4️⃣ Agua se pondrá amarillenta/verdosa (alcaloides)   │
>   │  5️⃣ Escurrir y DESECHAR agua de cocción               │
>   │  💡 Opcional: sal en agua ayuda a extraer alcaloides   │
>   └─────────────────────────────────────────────────────────┘
> ```
> 
> ---
> 
> **DÍA 4-7: LAVADO EN AGUA CORRIENTE** 🌊
> 
> |Método|Descripción|Duración|
> |---|---|---|
> |🏞️ **En acequia**|Costal de malla sumergido en agua corriente|48-72 horas|
> |🏠 **En casa**|Cambiar agua 3-4 veces/día|3-4 días|
> 
>   
> 
> ```
>   MÉTODO ACEQUIA (Preferido):
>   ┌─────────────────────────────────────────────────────────┐
>   │  • Colocar chochos cocidos en costal de malla          │
>   │  • Sumergir en acequia de agua corriente               │
>   │  • Asegurar que agua fluya a través de granos          │
>   │  • Dejar 48-72 horas (mínimo 48h)                      │
>   │  • Mover ocasionalmente                                 │
>   └─────────────────────────────────────────────────────────┘
> ```

> [!success]+ ✅ Prueba Final de Desamargado
> 
>   
> 
> ```
>   ╔═══════════════════════════════════════════════════════════╗
>   ║  🔍 PRUEBA DE SABOR (obligatoria antes de consumir):     ║
>   ╠═══════════════════════════════════════════════════════════╣
>   ║                                                           ║
>   ║  1. Tomar UN grano del lote                               ║
>   ║  2. Morderlo y masticarlo lentamente                     ║
>   ║  3. Evaluar:                                              ║
>   ║                                                           ║
>   ║     ✅ LISTO: Sabor neutro/ligeramente dulce             ║
>   ║              SIN NINGUNA amargura                         ║
>   ║                                                           ║
>   ║     ❌ CONTINUAR: Cualquier rastro de amargura           ║
>   ║                   = más lavado necesario                  ║
>   ║                                                           ║
>   ║  ⚠️ Si hay CUALQUIER duda, lavar 24 horas más            ║
>   ║                                                           ║
>   ╚═══════════════════════════════════════════════════════════╝
> ```

> [!tip]+ 🧊 Conservación del Chocho Desamargado
> 
> El chocho desamargado es HÚMEDO - se daña rápido:
> 
> |Método|Duración|Notas|
> |---|---|---|
> |🧊 **Refrigeración**|5-7 días|En agua con sal|
> |❄️ **Congelación**|3-6 meses|Mejor opción|
> |🧂 **Salmuera**|2-4 semanas|Agua + 3% sal|
> |☀️ **Re-secado**|Varios meses|Pierde   ura|
> |📦 **Vacío**|2-3 semanas|Refrigerado|
> 
> **⚠️ Señales de chocho dañado (NO CONSUMIR):**
> 
> - 👃 Olor agrio o desagradable
> - 🤢   ura viscosa o babosa
> - 🔘 Cambio de color (grisáceo)
> - 🫧 Burbujas o fermentación

> [!note]+ 🎨 Imagen: Proceso de Desamargado del Chocho
> 
>   ![](Pasted%20image%2020260115220956.png)


### 11.3 ❄️ Procesamiento de CAÑIHUA - Tostado

> [!tip]+ 🔥 Preparación del CAÑIHUACO
> 
> **¿Qué es el Cañihuaco?**  
> Harina tostada de cañihua, lista para consumir directamente.  
> Producto tradicional alto-andino, muy nutritivo.
> 
> ---
> 
> **PASO 1: LIMPIEZA** 🧹
> 
> |Acción|Herramienta|
> |---|---|
> |Ventear|Eliminar paja y hojas|
> |Cernir|Malla fina (grano 1-1.5mm)|
> |Seleccionar|Quitar piedrecillas|
> |Lavar|Si necesario, secar después|
> 
> ---
> 
> **PASO 2: TOSTADO** 🔥
> 
>   
> 
> ```
>   ┌─────────────────────────────────────────────────────────┐
>   │  🍳 MATERIALES:                                         │
>   │  • Tiesto de barro (callana) o sartén gruesa           │
>   │  • Cuchara de madera para revolver                      │
>   │  • Fuego medio-bajo                                     │
>   │                                                         │
>   │  📋 PROCESO:                                            │
>   │  1️⃣ Calentar tiesto a fuego medio                      │
>   │  2️⃣ Añadir cañihua en capa fina (1-2 cm)               │
>   │  3️⃣ Revolver CONSTANTEMENTE (se quema fácil)           │
>   │  4️⃣ Tostar 5-8 minutos hasta que:                      │
>   │     → Color dorado uniforme                             │
>   │     → Aroma tostado (como nuez)                         │
>   │     → Algunos granos "revienten"                        │
>   │  5️⃣ Retirar inmediatamente                             │
>   │  6️⃣ Extender para enfriar                              │
>   │                                                         │
>   │  ⚠️ NO sobrecalentar: negro = amarga                   │
>   └─────────────────────────────────────────────────────────┘
> ```
> 
> ---
> 
> **PASO 3: MOLIENDA** ⚙️
> 
>   
> 
> ```
>   ┌─────────────────────────────────────────────────────────┐
>   │  • Dejar enfriar completamente                          │
>   │  • Moler en batán (piedra) o licuadora                 │
>   │  • Cernir para   ura uniforme                        │
>   │  • Residuo grueso se puede remoler                     │
>   └─────────────────────────────────────────────────────────┘
> ```

> [!success]+ 🥣 Usos del Cañihuaco
> 
> |Uso|Preparación|
> |---|---|
> |🥄 **Directo**|Mezclar con azúcar, comer a cucharadas|
> |☕ **Bebida**|Disolver en agua/leche caliente + panela|
> |🥣 **Mazamorra**|Cocinar con leche hasta espesar|
> |🍞 **Panificación**|Mezclar 20-30% con harina de trigo|
> |👶 **Papilla**|Excelente para destete (alto en hierro)|
> 
> **Almacenamiento:**
> 
> - 📦 Envase hermético
> - 🌑 Lugar fresco, seco, oscuro
> - ⏱️ Duración: 3-6 meses


### 11.4 📦 Almacenamiento a Largo Plazo

> [!abstract]+ 🎯 Condiciones Ideales de Almacenamiento
> 
> |Factor|Condición Ideal|Icono|
> |---|---|---|
> |**Humedad grano**|12-13% máximo|💧|
> |**Temperatura**|15-20°C (fresco)|🌡️|
> |**Humedad relativa**|<65%|💨|
> |**Luz**|Oscuridad|🌑|
> |**Ventilación**|Mínima|🔒|
> |**Plagas**|Protección total|🛡️|

> [!tip]+ 🔍 Pruebas de Humedad en Campo (Sin Instrumentos)
> 
> **MÉTODO DEL DIENTE:** 🦷
> 
>   
> 
> ```
>   ┌─────────────────────────────────────────────────────────┐
>   │  • Morder grano con dientes frontales                   │
>   │  • Si se QUIEBRA con sonido seco: ✅ LISTO (≤13%)      │
>   │  • Si se APLASTA o marca: ❌ Muy húmedo, secar más     │
>   └─────────────────────────────────────────────────────────┘
> ```
> 
> **MÉTODO DE LA UÑA:** 💅
> 
>   
> 
> ```
>   ┌─────────────────────────────────────────────────────────┐
>   │  • Presionar grano con la uña                           │
>   │  • Si NO deja marca: ✅ LISTO                          │
>   │  • Si deja marca hundida: ❌ Muy húmedo                │
>   └─────────────────────────────────────────────────────────┘
> ```
> 
> **MÉTODO DE LA SAL:** 🧂
> 
>   
> 
> ```
>   ┌─────────────────────────────────────────────────────────┐
>   │  • Mezclar grano con sal gruesa en frasco cerrado      │
>   │  • Agitar y dejar 10 minutos                           │
>   │  • Si sal se apelmaza: ❌ Grano muy húmedo             │
>   │  • Si sal permanece suelta: ✅ LISTO                   │
>   └─────────────────────────────────────────────────────────┘
> ```

> [!info]+ 🫙 Recipientes Recomendados
> 
> |Tipo|Ventajas|Precauciones|Icono|
> |---|---|---|---|
> |**Ollas de barro**|Tradicional, transpira poco|Sin fisuras|🏺|
> |**Bidones plásticos**|Herméticos, resistentes|Grado alimentario|🪣|
> |**Costales polipropileno**|Económico, apilable|Vulnerable roedores|🛍️|
> |**Silos metálicos**|Duraderos, anti-roedores|Puede condensar|🗄️|
> |**Frascos vidrio**|Herméticos, visibles|Frágiles|🫙|

> [!warning]+ 🐛 Protección contra Plagas de Almacén
> 
> **MÉTODOS NATURALES:**
> 
> |Método|Aplicación|Efecto|
> |---|---|---|
> |🔥 **Ceniza**|1 kg / 10 kg grano|Deseca insectos|
> |🏖️ **Arena fina**|Llenar espacios|Impide movimiento|
> |🌿 **Eucalipto**|Hojas entre capas|Repele por aroma|
> |🌿 **Marco**|Hojas secas|Repelente fuerte|
> |ite **Cal**|Espolvorear ligero|Deseca insectos|
> |☀️ **Sol**|Cada 2-3 meses, 3-4h|Mata huevos/larvas|
> 
> ⚠️ Lavar grano antes de consumir si usó ceniza o cal

> [!success]+ ⏱️ Duración del Almacenamiento
> 
> |Grano|Duración (condiciones ideales)|
> |---|---|
> |🌾 Quinua (seca, lavada)|2-3 años (hasta 10 si perfecta)|
> |🫘 Chocho (seco, crudo)|2-3 años|
> |🌽 Maíz (seco)|2-5 años (vigilar gorgojo)|
> |🌿 Amaranto (seco)|2-3 años|
> |❄️ Cañihua (seca)|2-3 años|
> |🥣 Cañihuaco (tostado)|3-6 meses (mejor fresco)|
> 
> ---
> 
> **🌱 RESERVA DE SEMILLAS - CRÍTICO:**
> 
>   
> 
> ```
>   ┌─────────────────────────────────────────────────────────┐
>   │  ✅ Guardar SIEMPRE 15-20% de cosecha como semilla     │
>   │  ✅ Seleccionar MEJORES granos                          │
>   │  ✅ Almacenar SEPARADO del grano de consumo             │
>   │  ✅ Etiquetar: Variedad, fecha, origen                  │
>   │  ✅ Renovar cada 2 años máximo                          │
>   └─────────────────────────────────────────────────────────┘
> ```

> [!note]+ 🎨 Imagen: Almacenamiento Tradicional de Granos
> 
>   ![](Pasted%20image%2020260115220800.png)

---

## 12.0 📋 SISTEMA DE REGISTROS

### 12.1 📊 Plantilla de Registro de Producción (NTR-4.6.1)

> [!abstract]+ 📝 Propósito del Registro
> 
> Los registros permiten:
> 
> |Función|Beneficio|Icono|
> |---|---|---|
> |**Documentar**|Historial de producción|📚|
> |**Analizar**|Identificar patrones|📊|
> |**Mejorar**|Optimizar decisiones|📈|
> |**Comparar**|Real vs planificado|⚖️|
> |**Planificar**|Próximos ciclos|🎯|

> [!tip]+ 📋 Plantilla: Datos Generales de la Chakra
> 
>   
> 
> ```
>   ╔═══════════════════════════════════════════════════════════════╗
>   ║              NTR-4.6.1 REGISTRO DE PRODUCCIÓN                 ║
>   ║                   Chakra de Granos Andinos                    ║
>   ╠═══════════════════════════════════════════════════════════════╣
>   ║                                                               ║
>   ║  📍 DATOS GENERALES                                           ║
>   ║  ──────────────────────────────────────────────────────────  ║
>   ║                                                               ║
>   ║  Propietario/Familia: _____________________________________  ║
>   ║  Comunidad/Sector: ________________________________________  ║
>   ║  Parroquia/Cantón: ________________________________________  ║
>   ║  Provincia: ___________________ Altitud: ___________ msnm   ║
>   ║  Área total chakra: ___________ m²                          ║
>   ║  Año agrícola: 20___ - 20___                                ║
>   ║                                                               ║
>   ╚═══════════════════════════════════════════════════════════════╝
> ```

> [!info]+ 🌱 Plantilla: Registro de Siembras
> 
> |Cultivo|Fecha Siembra|Área (m²)|Semilla (kg)|Variedad|Observaciones|
> |---|---|---|---|---|---|
> |🌾 Quinua|_**/**_/___|_______|_______|_______|_____________|
> |🫘 Chocho|_**/**_/___|_______|_______|_______|_____________|
> |🌽 Maíz|_**/**_/___|_______|_______|_______|_____________|
> |🌿 Amaranto|_**/**_/___|_______|_______|_______|_____________|
> |❄️ Cañihua|_**/**_/___|_______|_______|_______|_____________|

> [!info]+ ⚙️ Plantilla: Registro de Labores
> 
> |Fecha|Cultivo|Labor Realizada|Observaciones|
> |---|---|---|---|
> |_**/**_/___|_______|__________________________________|_______|
> |_**/**_/___|_______|__________________________________|_______|
> |_**/**_/___|_______|__________________________________|_______|
> |_**/**_/___|_______|__________________________________|_______|
> |_**/**_/___|_______|__________________________________|_______|
> 
> **Labores comunes:** Raleo, Deshierbe, Aporque, Riego, Fumigación, Abonado

> [!success]+ 🌾 Plantilla: Registro de Cosechas
> 
> |Cultivo|Fecha|Área (m²)|Producción (kg)|Rendimiento (kg/ha)|Destino|
> |---|---|---|---|---|---|
> |🌾 Quinua|_**/**_/___|_______|_______|_______|_______|
> |🫘 Chocho|_**/**_/___|_______|_______|_______|_______|
> |🌽 Maíz|_**/**_/___|_______|_______|_______|_______|
> |🌿 Amaranto|_**/**_/___|_______|_______|_______|_______|
> |❄️ Cañihua|_**/**_/___|_______|_______|_______|_______|
> 
> **Destino:** C=Consumo, V=Venta, S=Semilla, T=Trueque, A=Animales

> [!warning]+ ⛈️ Plantilla: Registro de Eventos Climáticos
> 
> |Fecha|Evento|Cultivo Afectado|Daño (%)|Acciones Tomadas|
> |---|---|---|---|---|
> |_**/**_/___|⬜ Helada ⬜ Granizo ⬜ Sequía|_______|___%|______________|
> |_**/**_/___|⬜ Helada ⬜ Granizo ⬜ Sequía|_______|___%|______________|
> |_**/**_/___|⬜ Helada ⬜ Granizo ⬜ Sequía|_______|___%|______________|

> [!danger]+ 🐛 Plantilla: Registro de Plagas/Enfermedades
> 
> |Fecha|Cultivo|Plaga/Enfermedad|Severidad|Control Aplicado|
> |---|---|---|---|---|
> |_**/**_/___|_______|________________|⬜L ⬜M ⬜A|______________|
> |_**/**_/___|_______|________________|⬜L ⬜M ⬜A|______________|
> |_**/**_/___|_______|________________|⬜L ⬜M ⬜A|______________|
> 
> **Severidad:** L=Leve, M=Moderada, A=Alta

> [!abstract]+ 📊 Plantilla: Resumen Anual
> 
>   
> 
> ```
>   ╔═══════════════════════════════════════════════════════════════╗
>   ║                    📊 RESUMEN ANUAL                           ║
>   ╠═══════════════════════════════════════════════════════════════╣
>   ║                                                               ║
>   ║  Producción total de granos: _________________ kg            ║
>   ║  Consumo familiar: _________________ kg                       ║
>   ║  Vendido/intercambiado: _________________ kg                  ║
>   ║  Reservado como semilla: _________________ kg                ║
>   ║  Para animales: _________________ kg                          ║
>   ║                                                               ║
>   ║  ──────────────────────────────────────────────────────────  ║
>   ║                                                               ║
>   ║  📝 Lecciones aprendidas este año:                           ║
>   ║  ____________________________________________________________ ║
>   ║  ____________________________________________________________ ║
>   ║  ____________________________________________________________ ║
>   ║                                                               ║
>   ║  🎯 Cambios para el próximo año:                              ║
>   ║  ____________________________________________________________ ║
>   ║  ____________________________________________________________ ║
>   ║                                                               ║
>   ╚═══════════════════════════════════════════════════════════════╝
> ```

---

## 13.0 📖 GLOSARIO DE TÉRMINOS

> [!info]+ 🌱 Términos Agrícolas
> 
> |Término|Definición|Icono|
> |---|---|---|
> |**Abono verde**|Cultivo que se incorpora al suelo para fertilizarlo|🌿|
> |**Aporque**|Acumular tierra alrededor de la base de las plantas|⛰️|
> |**Asociación**|Siembra de dos o más cultivos juntos|🤝|
> |**Barbecho**|Tierra en descanso sin cultivar|😴|
> |**Desahije/Raleo**|Eliminar plantas excedentes para espaciar|✂️|
> |**Deshierbe**|Eliminación de malezas|🧹|
> |**Escarda**|Remover superficialmente el suelo|🔧|
> |**Estiércol**|Excremento animal usado como abono|💩|
> |**Monocultivo**|Siembra de un solo cultivo (desaconsejado)|❌|
> |**Mulch**|Cobertura del suelo con material orgánico|🍂|
> |**Panoja**|Inflorescencia de quinua y amaranto|🌾|
> |**Policultivo**|Siembra de múltiples cultivos (recomendado)|✅|
> |**Rotación**|Alternancia de cultivos diferentes|🔄|
> |**Surco**|Línea excavada donde se siembran semillas|〰️|
> |**Trilla**|Separación del grano de la planta|⚙️|
> |**Venteo**|Limpieza del grano usando el viento|💨|

> [!tip]+ 🗣️ Términos Kichwa/Andinos
> 
> |Término|Significado|Uso|
> |---|---|---|
> |**Ayni**|Reciprocidad, intercambio de trabajo|Principio social|
> |**Callana**|Tiesto de barro para tostar|Procesamiento|
> |**Chakra**|Parcela agrícola tradicional|Sistema agrícola|
> |**Chuño**|Papa deshidratada por congelación|Conservación|
> |**Cuyasa**|Estiércol de cuy|Abono|
> |**Guacho**|Surco, línea de siembra|Siembra|
> |**Jatun Tamia**|Época de lluvias fuertes|Clima|
> |**Minka/Minga**|Trabajo comunitario|Organización|
> |**Pachamama**|Madre Tierra|Cosmovisión|
> |**Páramo**|Ecosistema de altura (>3500 msnm)|Geografía|
> |**Pirca**|Muro de piedra tradicional|Construcción|
> |**Raymi**|Festividad, celebración|Calendario|
> |**Rupay Pacha**|Tiempo seco, verano andino|Clima|
> |**Samay**|Descanso, reposo|Manejo|
> |**Sara**|Maíz en Kichwa|Cultivo|
> |**Sumak Kawsay**|Buen vivir|Filosofía|
> |**Taclla**|Arado de pie tradicional|Herramienta|
> |**Takia**|Estiércol de llama/alpaca|Abono/combustible|
> |**Tarpuy**|Siembra, acto de sembrar|Actividad|
> |**Tauri/Tarwi**|Nombre Kichwa del chocho|Cultivo|
> |**Uchilla Tamia**|Época de lluvias menores|Clima|
> |**Waru waru**|Sistema de camellones elevados|Técnica|
> |**Wiñay**|Crecimiento, desarrollo|Fenología|
> |**Yaku**|Agua|Recurso|

> [!warning]+ ⚗️ Términos de Procesamiento
> 
> |Término|Definición|
> |---|---|
> |**Alcaloides**|Compuestos tóxicos naturales (en chocho crudo)|
> |**Batán**|Piedra plana para moler granos|
> |**Cañihuaco**|Harina tostada de cañihua|
> |**Cernidor**|Tamiz para separar harina|
> |**Choclo**|Maíz tierno, mazorca fresca|
> |**Desamargado**|Eliminación de alcaloides del chocho|
> |**Escarificado**|Remoción mecánica de cáscara|
> |**Lupanina**|Principal alcaloide tóxico del chocho|
> |**Machica**|Harina de cebada tostada|
> |**Mote**|Maíz pelado y hervido|
> |**Nixtamalización**|Pelado del maíz con cal|
> |**Saponinas**|Compuestos amargos en cáscara de quinua|
> |**Tostado**|Calentar grano en seco|

> [!danger]+ 🌡️ Términos Climáticos
> 
> |Término|Definición|
> |---|---|
> |**Granizada**|Precipitación de hielo, muy dañina|
> |**Helada**|Descenso de temperatura bajo 0°C|
> |**Helada blanca**|Con escarcha visible|
> |**Helada negra**|Sin escarcha (más dañina)|
> |**Inversión térmica**|Aire frío atrapado abajo|
> |**Nevada**|Precipitación de nieve|
> |**Veranillo**|Período seco dentro de época lluviosa|
> |**Viento blanco**|Viento muy frío con helada|

> [!success]+ 🧬 Nombres Científicos
> 
> **Granos Andinos:**
> 
> |Nombre Común|Nombre Científico|
> |---|---|
> |🌾 Quinua|_Chenopodium quinoa_ Willd.|
> |🫘 Chocho/Tarwi|_Lupinus mutabilis_ Sweet|
> |🌿 Amaranto/Kiwicha|_Amaranthus caudatus_ L.|
> |❄️ Cañihua|_Chenopodium pallidicaule_ Aellen|
> |🌽 Maíz|_Zea mays_ L.|
> 
> **Tubérculos Complementarios:**
> 
> |Nombre Común|Nombre Científico|
> |---|---|
> |🥔 Papa|_Solanum tuberosum_ L.|
> |🟠 Oca|_Oxalis tuberosa_ Molina|
> |🟡 Melloco|_Ullucus tuberosus_ Caldas|
> |🟣 Mashua|_Tropaeolum tuberosum_ Ruiz & Pav.|
> 
> **Animales Andinos:**
> 
> |Nombre Común|Nombre Científico|
> |---|---|
> |🐹 Cuy|_Cavia porcellus_ L.|
> |🦙 Llama|_Lama glama_ L.|
> |🦙 Alpaca|_Vicugna pacos_ L.|

---

## 14.0 🔗 ÍNDICE DE NAVEGACIÓN Y CONEXIONES

> [!abstract]+ 🗺️ Mapa del Protocolo PC-4.6
> 
> 
> 
> ```mermaid
> flowchart TB
>     subgraph MAESTRO["📚 PC-4.6 GRANOS ANDINOS"]
>         P1["PARTE 1<br/>🎯 Introducción"]
>         P2["PARTE 2<br/>🔬 Marco Científico"]
>         P3["PARTE 3<br/>📅 Calendario"]
>         P4["PARTE 4<br/>💻 Simulador"]
>         P5["PARTE 5<br/>🛡️ Resiliencia"]
>         P6["PARTE 6<br/>⚙️ Procesamiento"]
>         
>         P1 --> P2 --> P3 --> P4 --> P5 --> P6
>     end
>     
>     subgraph NPE["📗 NOTAS PROCEDIMIENTO"]
>         N1["NPE-4.6.1<br/>🌾 Quinua"]
>         N2["NPE-4.6.2<br/>🌿 Amaranto"]
>         N3["NPE-4.6.3<br/>🫘 Chocho"]
>     end
>     
>     subgraph NTA["📘 NOTAS TÉCNICAS"]
>         T4["NTA-4.6.4<br/>⚙️ Procesamiento"]
>         T5["NTA-4.6.5<br/>🌽 Maíz"]
>         T6["NTA-4.6.6<br/>❄️ Cañihua"]
>         T7["NTA-4.6.7<br/>🌱 Chakra"]
>     end
>     
>     MAESTRO --> NPE
>     MAESTRO --> NTA
>     
>     style MAESTRO fill:#2d5a27,stroke:#1a3518
>     style NPE fill:#8fbc8f,stroke:#5a8a5a
>     style NTA fill:#6b8e6b,stroke:#4a6a4a
> ```

> [!info]+ 📑 Índice de Documentos PC-4.6
> 
> |Código|Título|Estado|Prioridad|
> |---|---|---|---|
> |**PC-4.6**|**Granos Andinos (Este documento)**|✅ Completo|🔴 CRÍTICA|
> |NPE-4.6.1|Cultivo de Quinua|📝 Pendiente|🟠 Alta|
> |NPE-4.6.2|Cultivo de Amaranto-Kiwicha|📝 Pendiente|🟡 Media|
> |NPE-4.6.3|Cultivo y Desamargado de Chocho|📝 Pendiente|🟠 Alta|
> |NTA-4.6.4|Procesamiento Post-Cosecha|📝 Pendiente|🟠 Alta|
> |NTA-4.6.5|Variedades de Maíz Andino|📝 Pendiente|🟡 Media|
> |NTA-4.6.6|Cultivo de Cañihua|📝 Pendiente|🟡 Media|
> |NTA-4.6.7|Sistema de Chakra Andina|📝 Pendiente|🟠 Alta|

> [!tip]+ 🔗 Conexiones con Otros Protocolos
> 
> **PROTOCOLOS SUPERIORES:**
> 
> |Código|Título|Relación|
> |---|---|---|
> |PC-4.0|Agricultura de Supervivencia|Marco general|
> 
> **PROTOCOLOS DE CULTIVO:**
> 
> |Código|Título|Relación|
> |---|---|---|
> |PC-4.1|Preparación de Suelos|Antes de establecer chakra|
> |PC-4.3|Control Integrado de Plagas|Manejo fitosanitario|
> |PC-4.4|Manejo del Agua|Riego y cosecha de agua|
> |PC-4.5|Semillas y Propagación|Conservación de semillas|
> |PC-4.7|Cultivos Tropicales|Zonas de transición|
> |PC-4.8|Conservación de Alimentos|Almacenamiento|
> 
> **PROTOCOLOS ANIMALES:**
> 
> |Código|Título|Relación|
> |---|---|---|
> |PC-5.3|Cría de Cuyes|Integración chakra-animal|
> |PC-5.4|Gallinas de Traspatio|Aves en la chakra|
> |PC-5.6|Camélidos Andinos|Zonas de altura|
> 
> **PROTOCOLOS DE APOYO:**
> 
> |Código|Título|Relación|
> |---|---|---|
> |PC-7.0|Salud Familiar|Nutrición con granos|
> |PC-8.0|Organización Comunitaria|Mingas, bancos de semillas|

---

## 15.0 ✨ CIERRE DEL PROTOCOLO

### 15.1 📊 Resumen Ejecutivo

> [!abstract]+ 📋 Síntesis del PC-4.6 Granos Andinos
> 
> **🎯 PROPÓSITO CUMPLIDO:**
> 
> Este protocolo establece un sistema completo para el cultivo, manejo y  
> procesamiento de los cinco granos andinos principales en la Sierra  
> Ecuatoriana, garantizando la seguridad alimentaria familiar.
> 
> ---
> 
> **✅ LOGROS CLAVE:**
> 
> |Componente|Estado|
> |---|---|
> |Marco científico (clima, suelos, altitudes)|✅|
> |Sistema de Chakra Andina|✅|
> |Calendario agrícola detallado|✅|
> |Cálculos de seguridad alimentaria|✅|
> |Simulador SPAG funcional|✅|
> |Protocolos de plagas y enfermedades|✅|
> |Estrategias de resiliencia climática|✅|
> |Integración con animales andinos|✅|
> |Procesamiento post-cosecha|✅|
> |Sistema de registros|✅|
> |Glosario completo|✅|
> 
> ---
> 
> **📏 MÉTRICAS DE REFERENCIA:**
> 
> |Parámetro|Valor|
> |---|---|
> |Área mínima granos|3,600 m²|
> |Área total chakra integrada|8,000 m² (0.8 ha)|
> |Producción anual granos|400-600 kg|
> |Cobertura proteica|80-120%|
> |Cobertura calórica|60-70%|
> |Cuyes recomendados|20 hembras + 3 machos|
> |Gallinas recomendadas|8-10 ponedoras|
> |Reserva de semillas|15-20% de cosecha|

### 15.2 ✅ Verificación de Completitud

> [!success]+ 📋 Lista de Verificación Final
> 
> |#|Sección|Contenido|Estado|
> |---|---|---|---|
> |1.0|Introducción|Propósito y alcance|✅|
> |2.0|Fundamento|Estrategia y zonas|✅|
> |3.0|Marco Científico|Clima, suelos, altitudes|✅|
> |4.0|Chakra|Sistema integrado|✅|
> |5.0|Calendario|12 meses detallados|✅|
> |5.2-5.4|Fichas|5 cultivos completos|✅|
> |6.0|Seguridad|Cálculos nutricionales|✅|
> |7.0|Simulador|SPAG código completo|✅|
> |8.0|Plagas|MIP y preparados|✅|
> |9.0|Resiliencia|Heladas, sequía, granizo|✅|
> |10.0|Animales|Cuyes, gallinas, otros|✅|
> |11.0|Procesamiento|Lavado, desamargado, tostado|✅|
> |12.0|Registros|Plantillas NTR|✅|
> |13.0|Glosario|Términos completos|✅|
> |14.0|Navegación|Índice y conexiones|✅|
> |15.0|Cierre|Resumen y mensaje|✅|

### 15.3 💚 Nota de Esperanza

> [!quote]+ 🌄 Mensaje Final
> 
> _"Ñukanchik allpamamata munashpaka, paypash ñukanchikta karankami"_
> 
> **"Si amamos a nuestra Madre Tierra, ella también nos alimentará"**
> 
> — Sabiduría Kichwa de los Andes

> [!success]+ 🌾 A Quien Cultiva los Granos Sagrados
> 
> Este protocolo llega a tus manos en un momento donde recuperar la  
> **soberanía alimentaria** no es solo una opción, sino una necesidad.
> 
> Los granos andinos que nuestros ancestros domesticaron hace más de  
> **8,000 años** contienen en sus semillas no solo nutrientes, sino  
> también la **memoria de generaciones** que supieron vivir en armonía  
> con estas montañas.
> 
> ---
> 
> 🌾 **La QUINUA** te da proteína completa sin necesidad de carne.
> 
> 🫘 **El CHOCHO** alimenta mientras sana la tierra.
> 
> 🌽 **El MAÍZ** es la base que sostiene festividades y días ordinarios.
> 
> 🌿 **El AMARANTO** fortalece la sangre con hierro.
> 
> ❄️ **La CAÑIHUA** prospera donde nada más crece.
> 
> ---
> 
> Juntos, estos cinco granos forman un sistema que ha alimentado  
> civilizaciones enteras. **Y pueden volver a hacerlo.**
> 
> No necesitas tecnología sofisticada ni insumos importados.  
> Necesitas **tierra, agua, semillas, conocimiento y trabajo**.  
> Todo esto está disponible aquí, en estas montañas que son nuestro hogar.
> 
> ---
> 
>   
> 
> ```
>   ┌─────────────────────────────────────────────────────────┐
>   │                                                         │
>   │  🌱 Cuando siembras un grano andino,                   │
>   │     siembras RESISTENCIA.                               │
>   │                                                         │
>   │  🌾 Cuando cosechas,                                   │
>   │     cosechas LIBERTAD.                                  │
>   │                                                         │
>   │  🌰 Cuando guardas semilla,                            │
>   │     guardas FUTURO.                                     │
>   │                                                         │
>   └─────────────────────────────────────────────────────────┘
> ```
> 
> ---
> 
> Que la **Pachamama** bendiga tu chakra, que las heladas respeten  
> tus cultivos, y que tu despensa esté siempre llena de los  
> **granos sagrados de los Andes**.
> 
> _Ama killa, ama llulla, ama shuwa_  
> (No seas ocioso, no seas mentiroso, no seas ladrón)
> 
> ---
> 
> **Proyecto Cassandra**  
> _Preparando familias y comunidades para un futuro incierto_
> 
> 📄 PC-4.6 Granos Andinos - Versión 1.0  
> 🏔️ Sierra Ecuatoriana, 2024

> [!note]+ 🎨 Imagen Final: Abundancia de la Cosecha Andina
> 
> ![](Pasted%20image%2020260115220523.png)
> ```

---

## 📜 FIN DEL PROTOCOLO PC-4.6 GRANOS ANDINOS

> [!abstract]+ 📚 Información del Documento
> 
> 
> 
> ```
>   ╔═══════════════════════════════════════════════════════════════╗
>   ║                                                               ║
>   ║                 PC-4.6 GRANOS ANDINOS                        ║
>   ║              PROTOCOLO MAESTRO COMPLETO                       ║
>   ║                                                               ║
>   ║                ════════════════════════                       ║
>   ║                                                               ║
>   ║                  Proyecto Cassandra                           ║
>   ║                Manual de Resiliencia                          ║
>   ║                                                               ║
>   ║                    Versión 1.0                                ║
>   ║                    Enero 2024                                 ║
>   ║                                                               ║
>   ║                ════════════════════════                       ║
>   ║                                                               ║
>   ║           "Jatun Pachamamapi tarpunami                        ║
>   ║            ñukanchik kawsay"                                  ║
>   ║                                                               ║
>   ║           "Sembrar en la gran Madre Tierra                    ║
>   ║            es nuestra vida"                                   ║
>   ║                                                               ║
>   ║                ════════════════════════                       ║
>   ║                                                               ║
>   ║                   🌾 🫘 🌽 🌿 ❄️                              ║
>   ║                                                               ║
>   ╚═══════════════════════════════════════════════════════════════╝
> ```

---

> [!tip]+ 🧭 Navegación
> 
> **← Anterior:** [[PC-4.5 Semillas y Propagación]]
> 
> **↑ Superior:** [[PC-4.0 Agricultura de Supervivencia]]
> 
> **→ Siguiente:** [[PC-4.7 Cultivos Tropicales de Subsistencia]]
> 
> ---
> 
> **📚 Notas Relacionadas:**
> 
> - [[NPE-4.6.1 Cultivo de Quinua]]
> - [[NPE-4.6.2 Cultivo de Amaranto-Kiwicha]]
> - [[NPE-4.6.3 Cultivo y Desamargado de Chocho-Tarwi]]
> - [[NTA-4.6.4 Procesamiento Post-Cosecha]]
> - [[NTA-4.6.5 Variedades de Maíz Andino]]
> - [[NTA-4.6.6 Cultivo de Cañihua]]
> - [[NTA-4.6.7 Sistema de Chakra Andina]]
> 
> ---
> 
> **🔗 Protocolos Complementarios:**
> 
> - [[PC-5.3 Cría de Cuyes]]
> - [[PC-4.4 Manejo del Agua]]
> - [[PC-4.3 Control Integrado de Plagas]]

---

_Protocolo desarrollado para el Proyecto Cassandra_  
_Preparando comunidades para un futuro resiliente_ 🌱

---

**FIN DEL DOCUMENTO PC-4.6**

