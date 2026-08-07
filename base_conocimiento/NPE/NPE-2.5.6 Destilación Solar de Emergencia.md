---
id: NPE-2.5.6
titulo: Destilación Solar de Emergencia
subtitulo: Obtención de agua pura mediante evaporación solar
tipo: Nota de Procedimiento Especializado
capitulo: "2"
seccion: "2.5"
version: 1.0-Piedra_Rosetta
estado: Pendiente
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-01-28
prioridad: MEDIA
nivel_criticidad: ÚTIL
complejidad: Intermedio
dificultad: Media
nivel_riesgo: Bajo
categorias:
  - Potabilización
  - Destilación
  - Solar
  - Emergencia
tags:
  - piedra-rosetta
  - destilacion
  - solar
  - emergencia
  - evaporacion
  - condensacion
alias:
  - Solar Still
  - Destilador Solar
  - Emergency Distillation
conexiones:
  padre:
    - "[[PC-2.5]]"
  hermanas:
    - "[[NPE-2.5.1]]"
    - "[[NPE-2.5.2]]"
    - "[[NPE-2.5.3]]"
    - "[[NPE-2.5.4]]"
    - "[[NPE-2.5.5]]"
    - "[[NPE-2.5.7]]"
  hijas: []
protocolo_padre: "[[PC-2.5]]"
prerequisitos: []
conceptos_relacionados:
  - "[[CON-81]]"
usado_en:
  - "[[PC-2.5]]"
  - "[[PC-14.2 Obtención de Agua en Entornos Críticos]]"
advertencia: |
  La producción de destiladores solares es BAJA (0.5-2 litros/día).
  Este es un método de EMERGENCIA, no para uso diario de un grupo.
  Útil principalmente para agua de mar o agua muy contaminada.
contexto_aplicacion: |
  Construcción de destiladores solares de emergencia para obtener
  agua pura de fuentes contaminadas, agua de mar, o incluso
  vegetación húmeda. Incluye diseño de pozo con plástico y
  destilador de caja.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion:
    - Zonas costeras (agua de mar)
    - Zonas con alta radiación solar
clima_optimo:
  temperatura: Sol intenso aumenta producción
requerimientos:
  tiempo_total: 1-2 horas construcción
  tiempo_estimado: Producción continua pero lenta
  personas_requeridas: 1
  materiales_criticos:
    - Plástico transparente
    - Recipiente de recolección
    - Material para cavar (pozo solar)
  herramientas:
    - Pala
  conocimientos_previos: []
relevancia_supervivencia:
  justificacion: |
    La destilación produce agua 100% pura independientemente
    de la fuente. Es el único método que funciona con agua
    de mar o agua químicamente contaminada.
  valor_estrategico:
    - Funciona con cualquier agua
    - Elimina sales y químicos
    - Método de último recurso
  vida_util: El plástico dura semanas-meses
riesgos_principales:
  - Producción insuficiente
  - Plástico dañado
  - Contaminación del recipiente
bibliografia:
  - Solar Still Design (Survival Manuals)
fuentes_tradicionales: ""
bibliografia_detectada:
---

# 🌡️ NPE-2.5.6: DESTILACIÓN SOLAR DE EMERGENCIA

## El Alambique del Cielo — Cuando el Sol Purifica lo Impuro

> [!quote]- 📜 VOZ DEL PRACTICANTE
> *"Cuando el río ya no sirve, cuando la lluvia trae veneno del volcán, cuando el pozo sabe a petróleo — entonces recuerdas que el sol puede hacer lo que ningún filtro puede: separar el agua pura de todo lo demás. Es lento, sí. Pero cuando es tu única opción, un litro de agua destilada es un litro de vida. El sol convierte el agua sucia en nubes dentro de tu destilador, y las nubes llueven agua pura en tu recipiente."*
> — Adaptado de testimonios de comunidades afectadas por contaminación petrolera, Sucumbíos, Ecuador

---

> [!summary]- 📑 Contenido de Esta Nota
> ```toc
> min_depth: 1
> max_depth: 3
> ```
---

## 📌 RESUMEN RÁPIDO

> [!info]- ⚡ EN 30 SEGUNDOS
>
> **¿Qué es?** Purificación del agua por evaporación solar y condensación — el agua se evapora dejando contaminantes atrás, y el vapor se condensa como agua pura.
>
> **¿Para qué?** Obtener agua segura cuando HAY CONTAMINACIÓN QUÍMICA que otros métodos no eliminan: petróleo, metales pesados, sal de mar, pesticidas, ceniza volcánica.
>
> **¿Cuánto produce?** - 0.5-2 litros por día por metro cuadrado - Suficiente para supervivencia, NO para uso regular
>
> **¿Qué necesito?** - Plástico transparente o vidrio - Recipiente oscuro para el agua sucia - Recipiente para recolectar agua pura - Lugar con sol directo 6+ horas

---

## 🔬 CIENCIA DE LA DESTILACIÓN SOLAR

> [!abstract]- 🔬 CÓMO FUNCIONA LA DESTILACIÓN (Expandir)
>
> ### EL PRINCIPIO FUNDAMENTAL
>
> La destilación aprovecha que el agua se evapora pero los contaminantes NO:
>
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║ PROCESO DE DESTILACIÓN SOLAR                                               ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ ☀️ SOL                                                                      ║
> ║ │││                                                                        ║
> ║ ▼▼▼                                                                        ║
> ║ ┌──────────────────────────────────────┐                                    ║
> ║ ╱ Cubierta transparente (plástico/vidrio)╲                                 ║
> ║ ╱──────────────────────────────────────────╲                               ║
> ║ ╱ ☁️ Vapor de agua ☁️                       ╲                              ║
> ║ ╱ (H₂O puro) ↗                              ╲                             ║
> ║ ╱ ↗ ↗ ↗ ↗                                   ╲                            ║
> ║ ╱ EVAPORACIÓN                                ╲                           ║
> ║ ║                                            ║                           ║
> ║ ═══════════════════════════════════════════════════                      ║
> ║ ║                                            ║                           ║
> ║ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░                      ║ ← Agua contamin.
> ║ ║ ░░ Pb ░░ Hg ░░ As ░░ NaCl ░░ Petróleo ░░ Bacteria ░ ║ (metales, sal,  ║
> ║ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ ║ petróleo...)     ║
> ║ ╚═══════════════════════════════════════════════════╝                      ║
> ║                                                                              ║
> ║ LOS CONTAMINANTES QUEDAN ATRÁS                                             ║
> ║ (no pueden evaporarse)                                                     ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ CONDENSACIÓN                                                               ║
> ║                                                                              ║
> ║ ╱─────────────────────────────────────────────────╲                       ║
> ║ ╱ 💧 💧 💧 💧 💧 💧 💧 💧 💧 💧                    ╲                      ║
> ║ ╱ ╲ ╲ ╲ ╲ ╲ ╲ ╲ ╲ ╲╲                             ║
> ║ ╱ ↘ ↘ ↘ ↘ ↘ ↘ ↘ ↘                              ╲                     ║
> ║ ║                                               ║                         ║
> ║ ║ El vapor toca la superficie FRÍA              ║                         ║
> ║ ║ y se convierte en gotas de agua PURA          ║                         ║
> ║ ║                                               ║                         ║
> ║ ║                                               ║                         ║
> ║ 💧 💧 💧                                        ║                         ║
> ║ ↓ ↓ ↓                                           ║                         ║
> ║ ┌───────────────┐                               ║                         ║
> ║ │ AGUA PURA │ ← Recolección                    ║                         ║
> ║ │ (destilada) │                                ║                         ║
> ║ └───────────────┘                               ║                         ║
> ║                                                 ║                         ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```
>
> ### LOS TRES PASOS DEL CICLO
>
> ```mermaid
> flowchart LR
> A["☀️ CALENTAMIENTO<br/>Sol calienta agua<br/>contaminada"] --> B["💨 EVAPORACIÓN<br/>Agua se convierte<br/>en vapor (H₂O puro)"]
> B --> C["❄️ CONDENSACIÓN<br/>Vapor toca superficie<br/>fría, forma gotas"]
> C --> D["💧 RECOLECCIÓN<br/>Gotas se juntan<br/>y escurren"]
> D --> E["✅ AGUA PURA<br/>Sin contaminantes"]
>
> style A fill:#FFD700
> style B fill:#87CEEB
> style C fill:#B0E0E6
> style D fill:#90EE90
> style E fill:#98FB98
> ```
>
> ### ¿POR QUÉ LOS CONTAMINANTES NO SE EVAPORAN?
>
> | Sustancia | Punto de Ebullición | ¿Se evapora con el agua? |
> | :--- | :--- | :--- |
> | **Agua (H₂O)** | 100°C | ✅ Sí — es lo que queremos |
> | **Sal (NaCl)** | 1,465°C | ❌ No — queda atrás |
> | **Plomo (Pb)** | 1,749°C | ❌ No — queda atrás |
> | **Mercurio (Hg)** | 357°C | ❌ No\* — la mayoría queda |
> | **Arsénico (As)** | 614°C | ❌ No — queda atrás |
> | **Petróleo crudo** | >300°C | ❌ No — queda atrás |
> | **Bacterias** | Mueren <100°C | ✅ Mueren y quedan atrás |
> | **Algunos pesticidas** | Variable | ⚠️ Algunos pueden pasar |
>
> ```
> VISUALIZACIÓN DE SEPARACIÓN:
>
> AGUA ORIGINAL:                    DESPUÉS DE DESTILACIÓN:
>
> ┌─────────────────┐               ┌─────────────────┐
> │ ░░░░░░░░░░░░░░░ │               │                 │
> │ ░░ Pb ░░ Hg ░░░ │               │   AGUA PURA     │   +    ┌─────────┐
> │ ░░░ As ░░ NaCl░ │      →        │   (destilada)   │        │ Pb Hg   │
> │ ░░ Petróleo ░░░ │               │   Sin minerales │        │ As NaCl │
> │ ░░░░░░░░░░░░░░░ │               │   Sin sal       │        │Petróleo │
> └─────────────────┘               └─────────────────┘        └─────────┘
>  Agua contaminada                  Vapor condensado          Residuo
>                                                             (descartar)
> ```
>
> ### FACTORES QUE AFECTAN LA PRODUCCIÓN
>
> | Factor | Más producción | Menos producción |
> | :--- | :--- | :--- |
> | **Radiación solar** | Sol fuerte, cielo despejado | Nublado, lluvia |
> | **Temperatura ambiente** | Calor (>30°C) | Frío (<15°C) |
> | **Diferencia térmica** | Grande (interior caliente, exterior frío) | Pequeña |
> | **Área del destilador** | Mayor superficie | Menor superficie |
> | **Color del recipiente** | Negro (absorbe calor) | Claro (refleja) |
> | **Inclinación** | Óptima para condensado | Horizontal (gotea mal) |
> | **Sellado** | Hermético (no escapa vapor) | Fugas (pierde vapor) |
> | **Profundidad del agua** | Poca (2-5 cm, calienta rápido) | Mucha (lento) |

---

## 🌍 CUÁNDO USAR DESTILACIÓN — ÁRBOL DE DECISIÓN

> [!danger]- 🌳 ¿NECESITO DESTILACIÓN? — DIAGRAMA DE DECISIÓN (Expandir)
>
> La destilación es el método de **ÚLTIMO RECURSO** para contaminación química, pero el **ÚNICO EFECTIVO** en esos casos.
>
> ```mermaid
> flowchart TB
> start{{"¿Qué tipo de<br/>contaminación tiene<br/>el agua?"}}
>
> bio["Solo BIOLÓGICA<br/>(bacterias, virus,<br/>parásitos)"]
> quim["QUÍMICA<br/>(metales, petróleo,<br/>pesticidas)"]
> sal["SAL / AGUA DE MAR"]
> mixta["MIXTA<br/>(biológica + química)"]
> desc["DESCONOCIDA<br/>o sospechosa"]
>
> start --> bio
> start --> quim
> start --> sal
> start --> mixta
> start --> desc
>
> bio --> metodo_bio["Usar otros métodos:<br/>• Hervido (NPE-2.5.4)<br/>• SODIS (NPE-2.5.3)<br/>• Cloración (NPE-2.5.5)<br/>• Filtración (NPE-2.5.1/2)"]
>
> quim --> dest1["✅ DESTILACIÓN<br/>es el método indicado<br/>(esta NPE)"]
>
> sal --> dest2["✅ DESTILACIÓN<br/>para desalinizar<br/>(esta NPE)"]
>
> mixta --> dest3["✅ DESTILACIÓN<br/>elimina ambos tipos<br/>(esta NPE)"]
>
> desc --> preg{{"¿Hay industria,<br/>minería, petróleo<br/>cerca de la fuente?"}}
>
> preg -->|SÍ| dest4["✅ DESTILACIÓN<br/>por precaución"]
> preg -->|NO| metodo_bio
>
> style dest1 fill:#90EE90
> style dest2 fill:#90EE90
> style dest3 fill:#90EE90
> style dest4 fill:#90EE90
> style metodo_bio fill:#FFFFE0
> ```
>
> ### INDICADORES DE CONTAMINACIÓN QUÍMICA EN ECUADOR
>
> | Señal de Alerta | Probable Contaminante | Ubicación Típica |
> | :--- | :--- | :--- |
> | **Olor a petróleo/gasolina** | Hidrocarburos | Amazonía norte, refinerías |
> | **Brillo aceitoso en superficie** | Petróleo, aceites | Zonas petroleras, mecánicas |
> | **Color amarillo/naranja** | Hierro, manganeso, azufre | Zonas mineras, volcánicas |
> | **Agua de río color lechoso** | Mercurio de minería | Portovelo, Zaruma, Nambija |
> | **Peces muertos** | Tóxicos diversos | Industrial, minera, agrícola |
> | **Espuma persistente** | Detergentes, químicos | Urbano, industrial |
> | **Cerca de volcán activo con ceniza** | Fluoruros, sulfatos | Tungurahua, Sangay, Cotopaxi |
> | **Sabor metálico fuerte** | Metales pesados | Minería, tuberías viejas |
> | **Olor a huevos podridos** | Sulfuro de hidrógeno | Volcánico, aguas termales |

> [!example]- 🖼️ IMAGEN 1: Aplicaciones por Región de Ecuador (Expandir)
>
> ![](Pasted%20image%2020260107163213.png)

---

## ⚠️ ANTES DE EMPEZAR

### Advertencias Críticas

> [!danger]- 🔴 LEE ESTO PRIMERO — LIMITACIONES IMPORTANTES
>
> **⚠️ LIMITACIONES DE PRODUCCIÓN:**
>
> | Realidad | Implicación |
> | :--- | :--- |
> | **0.5-2 L/día/m²** máximo | Un destilador de 1m² produce 1-2 litros/día |
> | **Necesidad mínima: 2-3 L/persona/día** | Necesitas 1-2 m² por persona para sobrevivir |
> | **No funciona de noche** | Solo produce con sol directo |
> | **Días nublados: casi nada** | Tener método de respaldo |
>
> ```
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ ⚠️ LA DESTILACIÓN SOLAR ES PARA:                               │
> │                                                                 │
> │ ✅ Supervivencia cuando NO hay otra opción                     │
> │ ✅ Complemento a otros métodos                                 │
> │ ✅ Situaciones de contaminación química                        │
> │                                                                 │
> │ ❌ NO ES PARA:                                                 │
> │                                                                 │
> │ ❌ Producción masiva de agua                                   │
> │ ❌ Uso diario regular de una familia                           │
> │ ❌ Cuando hay alternativas más productivas                     │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> **⚠️ COMPUESTOS QUE PUEDEN PASAR:**
>
> | Compuesto | Punto Ebullición | ¿Pasa al destilado? |
> | :--- | :--- | :--- |
> | Agua | 100°C | ✅ Sí (es lo deseado) |
> | Metanol | 65°C | ⚠️ Sí (si está presente) |
> | Algunos pesticidas volátiles | Variable | ⚠️ Posiblemente |
> | Compuestos orgánicos volátiles | <100°C | ⚠️ Algunos pueden pasar |
>
> **Si sospechas presencia de solventes o químicos muy volátiles:** - Ventilar el destilador - Descartar los primeros 50-100 mL del destilado - Combinar con carbón activado post-destilación [[NPE-2.5.7 Producir Carbón Activado y Utilizarlo en Filtración de Agua]]

---

### Prerrequisitos

> [!warning]- ✅ VERIFICA QUE TIENES (Expandir)
>
> ### 📦 MATERIALES SEGÚN TIPO DE DESTILADOR
>
> **Para Destilador de Pozo (Más Simple):** - [ ] Plástico transparente: 1.5 × 1.5 metros mínimo - [ ] Recipiente de recolección (taza, botella cortada) - [ ] Piedra pequeña para peso - [ ] Pala para cavar - [ ] Vegetación fresca O agua contaminada
>
> **Para Destilador de Caja (Más Productivo):** - [ ] Caja o bandeja poco profunda (madera, metal, plástico) - [ ] Vidrio o plástico transparente para tapa inclinada - [ ] Recipiente oscuro/negro para el agua - [ ] Canal de recolección (manguera, canaleta) - [ ] Sellador (cinta, silicona, barro) - [ ] Recipiente de almacenamiento
>
> **Para Destilador con Alambique Improvisado (Mayor Producción):** - [ ] Olla grande con tapa (10-20 L) - [ ] Tubo o manguera resistente al calor - [ ] Recipiente de condensación - [ ] Fuente de calor (sol concentrado o fuego) - [ ] Material de sellado
>
> ### 🌤️ CONDICIONES AMBIENTALES
>
> - [ ] Acceso a sol directo mínimo 4-6 horas/día
> - [ ] Espacio para instalar destilador
> - [ ] Fuente de agua a destilar (cualquier tipo)
>
> ### 📊 EXPECTATIVAS REALISTAS DE PRODUCCIÓN
>
> | Tipo de Destilador | Área | Producción/día (sol fuerte) |
> | :--- | :--- | :--- |
> | Pozo solar | 0.5 m² | 0.25-0.5 L |
> | Pozo solar | 1 m² | 0.5-1 L |
> | Caja solar simple | 0.5 m² | 0.5-1 L |
> | Caja solar | 1 m² | 1-2 L |
> | Caja solar optimizada | 1 m² | 2-3 L |
> | Alambique solar | Variable | 2-5 L |

---

### 🔄 Alternativas por Nivel de Recursos

> [!abstract]- 📊 MATRIZ DE ALTERNATIVAS ALFA/BETA/GAMMA (Expandir)
>
> | Elemento | 🔵 Alfa (Ideal) | 🟡 Beta (Limitado) | 🔴 Gamma (Primitivo) |
> | :--- | :--- | :--- | :--- |
> | **Cubierta transparente** | Vidrio templado 4mm | Plástico acrílico/policarbonato | Plástico transparente grueso |
> | **Recipiente de agua** | Bandeja metálica negra | Olla pintada de negro | Piedras oscuras, tierra húmeda |
> | **Canal de recolección** | Canaleta de aluminio | Manguera cortada, tubo PVC | Hoja de plástico enrollada |
> | **Estructura** | Marco de aluminio/acero | Marco de madera tratada | Ramas, caña, adobe |
> | **Sellado** | Silicona alimentaria | Cinta de ducto, masilla | Barro, arcilla húmeda |
> | **Aislamiento** | Espuma, poliestireno | Cartón, papel arrugado | Hojas secas, paja |
> | **Recipiente final** | Botella de vidrio oscuro | Botella plástica limpia | Calabaza, recipiente de barro |
> | **Inclinación** | Estructura ajustable | Piedras/ladrillos fijos | Montículo de tierra |
>
> ---
>
> ### 🎯 RECOMENDACIÓN POR SITUACIÓN
>
> | Situación | Tipo Recomendado | Por qué |
> | :--- | :--- | :--- |
> | **Emergencia inmediata** | Pozo solar (Gamma) | Rápido, materiales mínimos |
> | **Supervivencia 1-2 semanas** | Caja solar simple (Beta) | Balance producción/esfuerzo |
> | **Asentamiento semi-permanente** | Caja solar optimizada (Alfa) | Mayor producción sostenida |
> | **Comunidad/grupo grande** | Múltiples destiladores | Escalar producción |
> | **Costa/isla sin agua dulce** | Caja solar + pozo solar | Redundancia crítica |
> | **Contaminación petrolera** | Caja solar + pre-separación | Aceite flota, separar primero |

---

## 🌡️ PRODUCCIÓN ESTIMADA POR REGIÓN DE ECUADOR

> [!info]- 📊 RENDIMIENTO POR ZONA GEOGRÁFICA (Expandir)
>
> ### FACTORES REGIONALES
>
> | Región | Radiación Solar | Temperatura | Producción Estimada/m²/día |
> | :--- | :--- | :--- | :--- |
> | **Costa norte (Esmeraldas)** | Alta | Alta (28-32°C) | 1.5-2.5 L (época seca) |
> | **Costa central (Manabí, Guayas)** | Muy alta | Alta (28-34°C) | 2.0-3.0 L (época seca) |
> | **Costa sur (El Oro)** | Alta | Alta (26-32°C) | 1.5-2.5 L |
> | **Galápagos** | Muy alta | Moderada-Alta | 2.0-3.0 L |
> | **Sierra valles secos (Chota, Guayllabamba)** | Muy alta | Moderada (18-25°C) | 1.5-2.5 L |
> | **Sierra ciudades (Quito, Cuenca)** | Alta | Moderada (15-22°C) | 1.0-1.8 L |
> | **Sierra páramos** | Muy alta UV pero frío | Baja (5-15°C) | 0.5-1.0 L |
> | **Amazonía** | Moderada (nubosidad) | Alta (25-32°C) | 0.5-1.5 L |
>
> ### VARIACIÓN ESTACIONAL
>
> | Época | Costa | Sierra | Amazonía |
> | :--- | :--- | :--- | :--- |
> | **Época seca (Jun-Nov)** | ⭐ Óptima | Buena | Mejor |
> | **Época lluviosa (Dic-May)** | Reducida 50% | Variable | Muy reducida |
> | **Transición** | Variable | Variable | Moderada |
>
> ```
> MAPA DE RENDIMIENTO RELATIVO:
>
>                COLOMBIA
>     ────────────────────────────────
>                     │
>        ESMERALDAS   │    CARCHI
>          ⭐⭐       │     ⭐⭐
>     ──────────────────────────────
>                     │
>        MANABÍ       │ PICHINCHA    │ NAPO/ORELLANA
>         ⭐⭐⭐      │  ⭐⭐        │     ⭐
>     ──────────────────────────────
>        GUAYAS       │ CHIMBORAZO  │ PASTAZA
>         ⭐⭐⭐      │   ⭐⭐       │     ⭐
>     ──────────────────────────────
>        EL ORO       │   AZUAY     │ ZAMORA
>         ⭐⭐        │   ⭐⭐      │     ⭐
>     ────────────────────────────────
>                PERÚ
>
> LEYENDA:
> ⭐⭐⭐ = 2-3 L/m²/día (excelente)
> ⭐⭐  = 1-2 L/m²/día (bueno)
> ⭐    = 0.5-1 L/m²/día (limitado)
> ```

> [!example]- 🖼️ IMAGEN 2: Construcción de Pozo Solar (Expandir)
>
> ![](Pasted%20image%2020260107161504.png)

---

### Fase 2: DESTILADOR DE CAJA SOLAR (Nivel Beta — Semi-permanente)

> [!note] ⏱️ Tiempo de construcción: 2-4 horas
>
> **Producción:** 1-3 litros/día/m²
>
> **Ideal para:** Asentamiento temporal, mayor producción, situación prolongada

---

#### 📐 PASO 2.1: Principio del Destilador de Caja

> [!abstract]- 🔬 DISEÑO Y FUNCIONAMIENTO DE LA CAJA SOLAR (Expandir)
>
> El destilador de caja es más eficiente que el pozo porque:
>
> - Mejor sellado (menos pérdida de vapor)
> - Recipiente oscuro absorbe más calor
> - Inclinación controlada para recolección
> - Puede rellenarse fácilmente con agua contaminada
>
> ```
> DIAGRAMA DEL DESTILADOR DE CAJA:
>
>                          ☀️ SOL
>                          │││
>                          ▼▼▼
>
>     ╔════════════════════════════════════════════╗
>     ║    Cubierta de vidrio/plástico inclinada   ║
>     ║  ╱─────────────────────────────────────────╲
>     ║ ╱  💧 💧 💧   (gotas se forman y escurren)  ╲
>     ║╱    ↘   ↘   ↘   ↘   ↘   ↘   ↘   ↘   ↘      ╲
>     ╠════════════════════════════════════════════════╣
>     ║      ↓   ↓   ↓   ↓   ↓   ↓   ↓   ↓   ↓       ║
>     ║  ┌──────────────────────────────────────────┐ ║
>     ║  │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │ ║ ← Agua contaminada
>     ║  │ ▓▓▓▓▓▓▓▓▓▓ BANDEJA NEGRA ▓▓▓▓▓▓▓▓▓▓▓▓▓ │ ║   en recipiente
>     ║  │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │ ║   oscuro/negro
>     ║  └──────────────────────────────────────────┘ ║
>     ║    Aislamiento térmico (aire, espuma, paja)   ║
>     ╚═══════════════════════════════════════════════╝
>          │                                       │
>          │                                       │
>          ▼                                       ▼
>     ┌────────┐                            (estructura
>     │ Canal  │                             de soporte)
>     │ recol. │
>     └────┬───┘
>          │
>          ▼
>     ┌─────────┐
>     │  AGUA   │
>     │  PURA   │
>     └─────────┘
>
>
> VISTA LATERAL:
>
>                Entrada de sol (óptima)
>                       ↓
>                      ╱│
>                     ╱ │
>     Cubierta ─────╱  │ 15-30°
>     inclinada    ╱   │  inclinación
>                 ╱    │
>     ═══════════╱═════╧══════════════
>     ║  Agua contaminada (2-5 cm)   ║
>     ║  en bandeja negra            ║
>     ╠══════════════════════════════╣
>     ║      Aislamiento             ║
>     ╚══════════════════════════════╝
>                 │
>          Canal de recolección
>                 │
>                 ▼
>          Recipiente final
> ```
>
> ### COMPONENTES CLAVE
>
> | Componente | Función | Material Ideal | Alternativa |
> | :--- | :--- | :--- | :--- |
> | **Cubierta** | Deja pasar sol, condensa vapor | Vidrio 4mm | Plástico grueso transparente |
> | **Bandeja** | Contiene agua, absorbe calor | Metal pintado negro | Plástico negro, olla oscura |
> | **Marco** | Estructura, soporta cubierta | Madera tratada | Caña, bambú, adobe |
> | **Aislamiento** | Evita pérdida de calor por abajo | Espuma, poliestireno | Paja, hojas secas, aire |
> | **Canal** | Recoge agua condensada | Aluminio, PVC | Manguera cortada, plástico |
> | **Sellador** | Evita escape de vapor | Silicona | Barro, cinta, cera |

---

#### 🔨 PASO 2.2: Construcción de la Caja Solar

> [!tip]- 📋 PROCEDIMIENTO PASO A PASO — CAJA SOLAR (Expandir)
>
> ### MATERIALES NECESARIOS
>
> | Material | Cantidad | Alternativas |
> | :--- | :--- | :--- |
> | Cubierta transparente | 60×80 cm mínimo | Vidrio de ventana, acrílico, plástico grueso |
> | Bandeja poco profunda | 50×70 cm × 5-10 cm alto | Lata de horno, bandeja metálica, madera forrada |
> | Pintura negra | Suficiente para bandeja | Hollín, carbón molido, lodo negro |
> | Madera para marco | 4 tablas de ~10 cm ancho | Caña, bambú, adobe, ladrillos |
> | Aislante | Para cubrir fondo/lados | Paja, hojas, cartón, espuma |
> | Canal de recolección | 50-70 cm largo | Manguera cortada, lata doblada |
> | Tubo/manguera de salida | 30-50 cm | Carrizo, bambú pequeño |
> | Sellador | Variable | Silicona, barro, cera, cinta |
> | Recipiente final | 2-5 litros | Botella, bidón, jarra |
>
> ---
>
> ### PASO 1: CONSTRUIR EL MARCO BASE
>
> ```
> ESTRUCTURA DEL MARCO:
>
> Vista desde arriba:
>
>     ┌───────────────────────────────────────┐
>     │                                       │
>     │   ┌───────────────────────────────┐   │
>     │   │                               │   │
>     │   │      Espacio para             │   │ ← Marco exterior
>     │   │      la bandeja               │   │   (tablas de madera
>     │   │                               │   │    o adobe)
>     │   │      50-70 cm                 │   │
>     │   │                               │   │
>     │   └───────────────────────────────┘   │
>     │                                       │
>     └───────────────────────────────────────┘
>                    60-80 cm
>
>
> Vista lateral mostrando inclinación:
>
>          Lado alto
>          (20-30 cm)
>             │
>             │
>     ┌───────┼───────────────────────────┐
>     │       │                           │───── Lado bajo
>     │       │                           │      (10-15 cm)
>     │       ├───────────────────────────┤
>     │       │      BASE (horizontal)    │
>     └───────┴───────────────────────────┘
>
> La inclinación debe:
> • Apuntar hacia el ECUADOR (Sur en Ecuador = hacia el Norte)
> • Ángulo de 15-30° (óptimo para condensación y escurrimiento)
> ```
>
> ---
>
> ### PASO 2: INSTALAR AISLAMIENTO
>
> ```
> CAPAS DE AISLAMIENTO:
>
> Vista en corte:
>
>     ╔═══════════════════════════════════════════════╗
>     ║                 MARCO                         ║
>     ║  ┌─────────────────────────────────────────┐  ║
>     ║  │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  ║ ← Aislante lateral
>     ║  │░░░┌─────────────────────────────────┐░░░│  ║   (paja, espuma)
>     ║  │░░░│                                 │░░░│  ║
>     ║  │░░░│      Espacio para bandeja      │░░░│  ║
>     ║  │░░░│                                 │░░░│  ║
>     ║  │░░░└─────────────────────────────────┘░░░│  ║
>     ║  │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  ║
>     ║  └─────────────────────────────────────────┘  ║
>     ║  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  ║ ← Aislante inferior
>     ╚═══════════════════════════════════════════════╝   (5-10 cm espesor)
>
>
> MATERIALES AISLANTES DISPONIBLES EN ECUADOR:
>
> ┌────────────────────────────────────────────────────────────────┐
> │                                                                │
> │  Costa:  Cáscara de coco, bagazo de caña, hojas de plátano    │
> │  Sierra: Paja de páramo, hojas secas, aserrín                 │
> │  Amazonía: Hojas grandes secas, fibra de palma                │
> │  Universal: Cartón, papel arrugado, ropa vieja                │
> │                                                                │
> └────────────────────────────────────────────────────────────────┘
> ```
>
> ---
>
> ### PASO 3: PREPARAR E INSTALAR LA BANDEJA
>
> ```
> BANDEJA NEGRA:
>
> 1. Si la bandeja no es negra, pintarla o ennegrecerla:
>
>    OPCIONES:
>    • Pintura negra mate (ideal)
>    • Hollín de fogata mezclado con aceite
>    • Carbón molido fino aplicado húmedo
>    • Lodo negro de río (renovar periódicamente)
>
> 2. La bandeja debe tener bordes de 5-10 cm:
>
>    ┌────────────────────────────────────────┐
>    │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│ ↑
>    │▓                                     ▓│ │ 5-10 cm
>    │▓                                     ▓│ │ profundidad
>    │▓       Superficie negra interior     ▓│ ↓
>    │▓                                     ▓│
>    │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
>    └────────────────────────────────────────┘
>
> 3. Colocar la bandeja sobre el aislamiento
>    dentro del marco:
>
>     ║  │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│  ║
>     ║  │░░░┌─────────────────────────────┐░░░│  ║
>     ║  │░░░│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│░░░│  ║
>     ║  │░░░│▓▓▓▓▓▓ BANDEJA NEGRA ▓▓▓▓▓▓▓│░░░│  ║ ← Bandeja sobre
>     ║  │░░░│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│░░░│  ║   aislante
>     ║  │░░░└─────────────────────────────┘░░░│  ║
> ```
>
> ---
>
> ### PASO 4: INSTALAR CANAL DE RECOLECCIÓN
>
> ```
> UBICACIÓN DEL CANAL:
>
> El canal va en el borde BAJO del destilador
> (donde escurrirán las gotas):
>
> Vista lateral:
>
>          Lado alto
>             │
>     ╱───────┼──────────────────────────────╲
>    ╱        │     Cubierta inclinada        ╲
>   ╱  💧  💧 │  💧  💧  💧  💧  💧  💧  💧  ╲
>  ╱    ↘  ↘ │ ↘  ↘  ↘  ↘  ↘  ↘  ↘  ↘  ↘    ╲
> ╱──────────┴─────────────────────────────────┬╲
> ║                                            │║
> ║  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  ║│ ← Canal aquí
> ║  ▓▓▓▓▓▓▓▓▓▓▓▓ BANDEJA ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  ║└──── (borde bajo)
> ╚════════════════════════════════════════════╝
>                                               │
>                                          ┌────┴────┐
>                                          │  Tubo   │
>                                          │  salida │
>                                          └────┬────┘
>                                               ▼
>                                          ┌─────────┐
>                                          │  AGUA   │
>                                          │  PURA   │
>                                          └─────────┘
>
>
> DISEÑO DEL CANAL:
>
> Opción A: Manguera cortada longitudinalmente
>
>     ╭─────────────────────────────────────╮
>     │             Medio tubo              │
>     ╰──────────────────────────────────┬──╯
>                                        │
>                                     Salida
>
> Opción B: Lata o aluminio doblado
>
>     ┌──╮                            ╭──┐
>     │  └────────────────────────────┘  │
>     │         Canal en "U"             ├──── Salida
>     └──────────────────────────────────┘
> ```
>
> ---
>
> ### PASO 5: INSTALAR CUBIERTA Y SELLAR
>
> ```
> INSTALACIÓN DE LA CUBIERTA:
>
> 4. Colocar vidrio/plástico sobre el marco
>    con la inclinación correcta:
>
>          Lado alto (15-20 cm más alto)
>                      │
>                      │
>     ╔════════════════╧══════════════════════════╗
>     ║   ╱───────────────────────────────────────╲║
>     ║  ╱   VIDRIO o PLÁSTICO TRANSPARENTE       ║╲
>     ║ ╱                                          ║ ╲ Lado bajo
>     ║╱  (inclinación 15-30°)                     ║──╲───
>     ╠════════════════════════════════════════════╣
>     ║       BANDEJA CON AGUA                     ║
>
> 5. Sellar TODOS los bordes:
>
>     OPCIONES DE SELLADO:
>
>     ┌────────────────────────────────────────────────────┐
>     │                                                    │
>     │  • Silicona (ideal si está disponible)            │
>     │  • Masilla de vidriería                           │
>     │  • Cinta de ducto/americana (temporal)            │
>     │  • Barro mezclado con paja (tradicional)          │
>     │  • Cera de abeja derretida                        │
>     │  • Arcilla húmeda (renovar cuando seca)           │
>     │                                                    │
>     └────────────────────────────────────────────────────┘
>
> 6. Verificar hermeticidad:
>
>    • No debe haber huecos visibles
>    • No debe entrar agua de lluvia
>    • No debe escapar vapor (verificar en operación)
> ```
>
> ---
>
> ### PASO 6: PUESTA EN MARCHA
>
> ```
> OPERACIÓN INICIAL:
>
> 7. AÑADIR AGUA CONTAMINADA:
>    • Verter 2-5 cm de profundidad en la bandeja
>    • Más profundo = más agua pero calienta más lento
>    • Menos profundo = calienta rápido pero se agota pronto
>
>    Nivel óptimo: 3-4 cm
>
> 8. ORIENTAR CORRECTAMENTE:
>
>    En Ecuador (línea ecuatorial):
>    • Inclinación puede apuntar Norte o Sur
>    • Ideal: Perpendicular al sol de mediodía
>    • Si es fijo: apuntar ligeramente al Norte
>
> 9. CICLO DE OPERACIÓN:
>
>    MAÑANA (7-8 AM):
>    └─→ Verificar nivel de agua en bandeja
>        Rellenar si está bajo (<1 cm)
>
>    MEDIO DÍA:
>    └─→ Máxima producción
>        Gotas visibles en cubierta
>
>    TARDE-NOCHE:
>    └─→ Recolectar agua destilada
>        Vaciar recipiente de recolección
>
>    CADA 3-7 DÍAS:
>    └─→ Limpiar bandeja de residuos acumulados
>        (sales, sedimentos, contaminantes)
> ```
>

---

> [!example]- 🖼️ IMAGEN 3: Destilador de Caja Solar Completo (Expandir)
>
> ![](Pasted%20image%2020260107161611.png)

---

> [!example]- 🖼️ IMAGEN 4: Comparación de Tres Tipos de Destiladores (Expandir)
>
> ![](Pasted%20image%2020260107161708.png)

---

### Fase 3: ALAMBIQUE SOLAR IMPROVISADO (Nivel Alfa — Mayor Producción)

> [!note] ⏱️ Tiempo de construcción: 4-8 horas
>
> **Producción:** 2-5 litros/día (con calor solar concentrado o fuego auxiliar)
>
> **Ideal para:** Necesidad de mayor volumen, situación prolongada, contaminación severa

---

#### 📐 PASO 3.1: Principio del Alambique

> [!abstract]- 🔬 DISEÑO Y FUNCIONAMIENTO DEL ALAMBIQUE (Expandir)
>
> El alambique añade un elemento clave: **CONDENSADOR SEPARADO**
>
> ```
> DIAGRAMA DEL ALAMBIQUE IMPROVISADO:
>
>                ☀️ SOL (o fuego auxiliar)
>                │││
>                ▼▼▼
>          ┌───────────────┐
>          │               │
>          │  ☁️ Vapor    │ ← Tapa/cubierta de olla
>          │   ↑   ↑      │   con orificio de salida
>          │   ↑   ↑      │
>          ├───┴───┴──────┤
>          │▓▓▓▓▓▓▓▓▓▓▓▓▓▓│ ← Agua contaminada
>          │▓▓▓▓▓▓▓▓▓▓▓▓▓▓│   hirviendo/evaporando
>          │▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
>          └───────────────┘
>                 │
>                 │ Tubo de vapor
>                 │ (sale caliente)
>                 ▼
>     ┌───────────────────────────────────┐
>     │                                   │
>     │  ═══════════════════════════════  │ ← CONDENSADOR
>     │  ║  Tubo dentro de agua fría  ║  │   (tubo en agua
>     │  ═══════════════════════════════  │   fría o al aire)
>     │          (el vapor se enfría)     │
>     └───────────────────────────────────┘
>                 │
>                 │ Tubo de salida
>                 │ (sale líquido frío)
>                 ▼
>            ┌─────────┐
>            │  AGUA   │
>            │  PURA   │
>            │  💧💧💧  │
>            └─────────┘
>
>
> VENTAJA: El condensador separado es más eficiente
>          porque puede enfriarse mejor que una
>          cubierta expuesta al sol
> ```
>
> ### FUENTES DE CALOR
>
> | Fuente | Ventaja | Desventaja | Producción |
> | :--- | :--- | :--- | :--- |
> | **Solo sol** | Sin combustible | Lento, variable | 2-3 L/día |
> | **Sol concentrado (espejo)** | Más rápido | Requiere espejos | 3-5 L/día |
> | **Fuego de leña** | Muy rápido | Consume combustible | 5-10+ L/día |
> | **Sol + fuego respaldo** | Flexible | Más complejo | Variable |
>
> ### MATERIALES PARA CONDENSADOR
>
> | Material | Eficiencia | Disponibilidad |
> | :--- | :--- | :--- |
> | **Tubo de cobre** | Excelente | Media |
> | **Tubo de acero inox** | Muy buena | Media |
> | **Tubo de aluminio** | Buena | Media |
> | **Manguera de jardín** | Aceptable | Alta |
> | **Carrizo/bambú hueco** | Limitada | Alta |

---

#### 🔨 PASO 3.2: Construcción del Alambique Improvisado

> [!tip]- 📋 PROCEDIMIENTO — ALAMBIQUE CON OLLA (Expandir)
>
> ### MATERIALES NECESARIOS
>
> | Componente | Material | Alternativas |
> | :--- | :--- | :--- |
> | **Evaporador** | Olla grande con tapa (10-20 L) | Lata grande, bidón metálico |
> | **Tubo de vapor** | Tubo de cobre/acero 1-2 cm diám. | Manguera resistente al calor |
> | **Condensador** | Tubo en espiral dentro de recipiente con agua fría | Tubo largo en sombra |
> | **Sellador** | Masa de pan, arcilla, silicona resistente al calor | Trapo húmedo enrollado |
> | **Recipiente enfriador** | Balde, olla grande | Cualquier recipiente |
> | **Soporte** | Trípode, piedras | Bloques, ladrillos |
>
> ---
>
> ### PASO 1: PREPARAR EL EVAPORADOR
>
> ```
> MODIFICAR LA TAPA DE LA OLLA:
>
> 1. Hacer un orificio en la tapa para el tubo de vapor:
>
>    Vista desde arriba de la tapa:
>
>            ╭───────────────────────╮
>           ╱                         ╲
>          │                           │
>          │     ○ ← Orificio para    │
>          │         tubo de vapor     │
>          │         (1-2 cm diámetro) │
>          │                           │
>           ╲                         ╱
>            ╰───────────────────────╯
>
> 2. Insertar el tubo de vapor en el orificio:
>
>    Vista lateral:
>
>                Tubo de vapor
>                     │
>                     │
>       ══════════════╪═══════════════  ← Tapa
>                     │
>          ▒▒▒▒▒▒▒▒▒▒▒│▒▒▒▒▒▒▒▒▒▒▒  ← Sellador alrededor
>                     │                  del tubo
>       ──────────────┴───────────────
>
> 3. Sellar con:
>    • Masa de harina (pan crudo) - temporal
>    • Arcilla húmeda - renovable
>    • Silicona resistente al calor - permanente
>    • Trapo mojado enrollado - emergencia
> ```
>
> ---
>
> ### PASO 2: CONSTRUIR EL CONDENSADOR
>
> ```
> OPCIÓN A: SERPENTÍN EN AGUA FRÍA (Más Eficiente)
>
> 4. Enrollar tubo en forma de espiral:
>
>       Vista desde arriba:
>
>          ╭───────────╮
>         ╱   ╭─────╮   ╲
>        │   ╱       ╲   │
>        │  │   ╭─╮   │  │    ← Espiral de 4-6 vueltas
>        │  │   │ │   │  │
>        │   ╲  ╰─╯  ╱   │
>         ╲   ╰─────╯   ╱
>          ╰───────────╯
>              │
>            Salida
>
> 5. Colocar espiral dentro de recipiente con agua fría:
>
>       Vista lateral:
>
>          Entrada de vapor (caliente)
>                │
>                ▼
>          ┌───────────────────────────┐
>          │  ~~~~  Agua fría ~~~~     │
>          │                           │
>          │    ═══════════════════    │ ← Serpentín
>          │    ║   ═══════════  ║    │   sumergido
>          │    ║   ║         ║  ║    │
>          │    ║   ═══════════  ║    │
>          │    ═══════════════════    │
>          │                      │    │
>          └──────────────────────┼────┘
>                                 │
>                                 ▼
>                           Salida de agua
>                           destilada (fría)
>
> 6. Cambiar el agua fría periódicamente
>    o hacer flujo continuo si hay fuente
>
> ───────────────────────────────────────────────
>
> OPCIÓN B: TUBO LARGO AL AIRE (Más Simple)
>
> Si no tienes recipiente de enfriamiento:
>
>       Vapor caliente ───→ Tubo largo (2-3 metros)
>                           expuesto al aire en sombra
>                           │
>                           │ El tubo irradia calor
>                           │ al ambiente
>                           │
>                           ▼
>                     Agua destilada
>
> Menos eficiente pero funciona si:
> • Tubo es de metal (conduce calor)
> • Tubo está en sombra y brisa
> • Tubo es largo (>2 metros)
> ```
>
> ---
>
> ### PASO 3: ENSAMBLAR EL SISTEMA
>
> ```
> MONTAJE COMPLETO:
>
>                     ☀️ (o fuego)
>                     │
>                ┌────┴────┐
>                │  TAPA   │──────────────────────┐
>                │  ═══○═══│                      │
>                ├─────────┤                      │
>                │▓▓▓▓▓▓▓▓▓│                      │
>                │▓ AGUA ▓│ ← Olla con agua     │ Tubo de vapor
>                │▓CONTAM.▓│   contaminada        │ (conectado
>                │▓▓▓▓▓▓▓▓▓│                      │ herméticamente)
>                └─────────┘                      │
>                     │                          │
>                  Fuente                        │
>                  de calor                      │
>                  (sol/fuego)                   │
>                                                │
>                                       ┌────────┘
>                                       │
>                                       ▼
>                          ┌───────────────────────────┐
>                          │  ~~~~  Agua fría ~~~~     │
>                          │    ═══════════════════    │
>                          │    ║   ═══════════  ║    │ ← Condensador
>                          │    ═══════════════════    │
>                          └─────────────────┬─────────┘
>                                            │
>                                            ▼
>                                      ┌─────────┐
>                                      │  AGUA   │
>                                      │  PURA   │
>                                      └─────────┘
> ```
>
> ---
>
> ### PASO 4: OPERACIÓN
>
> ```
> PROCESO DE DESTILACIÓN:
>
> 7. LLENAR la olla con agua contaminada (50-70% capacidad)
>    ⚠️ Nunca llenar completamente - necesita espacio para vapor
>
> 8. SELLAR la tapa herméticamente
>    Verificar que solo escape vapor por el tubo
>
> 9. CALENTAR:
>    • Con sol concentrado (espejos/lentes)
>    • O con fuego controlado debajo
>
> 10. CUANDO HIERVA:
>    • Vapor sale por el tubo
>    • Pasa por el condensador
>    • Sale como agua líquida destilada
>
> 11. MANTENER ritmo constante:
>    • Calor suficiente para hervir suavemente
>    • No tan fuerte que salpique al tubo
>    • Rellenar agua cuando baja mucho el nivel
>
> 12. RECOLECTAR el agua destilada
>
> PRECAUCIONES:
> ┌─────────────────────────────────────────────────────────┐
> │                                                         │
> │  ⚠️ El sistema está CALIENTE y bajo presión leve       │
> │  ⚠️ Nunca destapar mientras hierve                     │
> │  ⚠️ Mantener sellado para que vapor vaya al tubo       │
> │  ⚠️ Si usa fuego, vigilar constantemente               │
> │                                                         │
> └─────────────────────────────────────────────────────────┘
> ```
>

---

> [!example]- 🖼️ IMAGEN 5: Alambique Solar Improvisado (Expandir)
>
> ![](Pasted%20image%2020260107162837.png)

---

### Fase 4: OPERACIÓN Y OPTIMIZACIÓN

> [!note] ⏱️ Tiempo: Continuo durante horas de sol

---

#### ⚙️ PASO 4.1: Optimización de Producción

> [!abstract]- 📋 TÉCNICAS PARA AUMENTAR PRODUCCIÓN (Expandir)
>
> ### FACTORES QUE AUMENTAN PRODUCCIÓN
>
> ```mermaid
> flowchart TB
> subgraph AUMENTAR["🔺 AUMENTAR"]
>     A1["Radiación solar<br/>recibida"]
>     A2["Temperatura del<br/>agua"]
>     A3["Área de<br/>evaporación"]
>     A4["Eficiencia del<br/>condensador"]
> end
>
> subgraph REDUCIR["🔻 REDUCIR"]
>     R1["Pérdida de<br/>vapor (fugas)"]
>     R2["Pérdida de calor<br/>(aislamiento)"]
>     R3["Profundidad del<br/>agua (menor)"]
>     R4["Re-evaporación del<br/>condensado"]
> end
>
> AUMENTAR --> MAS["📈 MÁS<br/>PRODUCCIÓN"]
> REDUCIR --> MAS
>
> style MAS fill:#90EE90
> ```
>
> ### TÉCNICAS ESPECÍFICAS
>
> | Técnica | Mejora Esperada | Cómo Implementar |
> | :--- | :--- | :--- |
> | **Reflectores** | +30-50% | Colocar espejos/aluminio que dirijan más luz al destilador |
> | **Pintura negra** | +20-30% | Asegurar que bandeja sea completamente negra mate |
> | **Mejor sellado** | +10-20% | Eliminar todas las fugas de vapor |
> | **Aislamiento inferior** | +15-25% | Añadir más aislante bajo la bandeja |
> | **Agua poco profunda** | +10-20% | Mantener 2-3 cm en vez de 5+ cm |
> | **Inclinación óptima** | +5-15% | Ajustar ángulo de cubierta a 15-25° |
> | **Limpieza de cubierta** | +10-20% | Limpiar polvo/gotas del exterior del vidrio |
> | **Condensador más frío** | +20-40% | Cambiar agua fría frecuentemente o sombra |
>
> ### USO DE REFLECTORES
>
> ```
> REFLECTORES PARA AUMENTAR RADIACIÓN:
>
>           ☀️ SOL
>           │││
>    ╱──────┴┴┴──────╲
>   ╱    Reflector    ╲
>  ╱      (espejo o    ╲
> ╱       aluminio)     ╲
> ─────────────╲──────────
>               ╲
>                ╲   Rayos adicionales
>                 ╲  reflejados al
>                  ╲ destilador
>                   ↓
>          ╔═══════════════════╗
>          ║                   ║
>          ║    DESTILADOR    ║
>          ║                   ║
>          ╚═══════════════════╝
>
> MATERIALES PARA REFLECTORES:
>
> • Espejos rotos pegados en cartón
> • Papel aluminio sobre cartón
> • Latas aplastadas y alisadas
> • Techos de zinc pulidos
> • CDs/DVDs viejos pegados
> ```
>

---

> [!example]- 🖼️ IMAGEN 6: Optimización con Reflectores (Expandir)
>
> ![](Pasted%20image%2020260107163047.png)

## 🔧 TROUBLESHOOTING

> [!warning]- 🔧 SI ALGO SALE MAL — GUÍA DE SOLUCIÓN DE PROBLEMAS (Expandir)
>
> ### TABLA DE DIAGNÓSTICO RÁPIDO
>
> | Problema | Causa Probable | Solución |
> | :--- | :--- | :--- |
> | **No produce nada** | Sin sol suficiente, fugas de vapor, cubierta opaca | Verificar sellado, limpiar cubierta, esperar día soleado |
> | **Producción muy baja** | Poca radiación, agua muy profunda, cubierta sucia | Optimizar inclinación, reducir nivel agua, limpiar vidrio |
> | **Gotas no escurren al canal** | Inclinación insuficiente, cubierta horizontal | Aumentar ángulo a 20-30°, verificar que gotas escurran |
> | **Agua destilada tiene sabor** | Plástico inadecuado, residuos en recipiente | Usar plástico alimentario, limpiar todo el sistema |
> | **Agua destilada turbia** | Salpicaduras, arrastre de gotas | Reducir calor, aumentar distancia agua-cubierta |
> | **Cubierta empañada opaca** | Vapor no condensa bien, diferencia térmica baja | Limpiar interior, mejorar enfriamiento exterior |
> | **Fugas de vapor** | Sellado deficiente | Reforzar sellado con barro, silicona o cinta |
> | **Recipiente de recolección vacío** | Canal mal posicionado, tubo obstruido | Verificar alineación, limpiar canal/tubo |
> | **El plástico se rompe** | Sol muy intenso, material delgado | Usar plástico más grueso, vidrio si es posible |
> | **Moho/algas en el sistema** | Humedad residual, poca limpieza | Limpiar y secar completamente, exponer al sol |
>
> ---
>
> ### PROBLEMA: NO PRODUCE O PRODUCE MUY POCO
>
> ```mermaid
> flowchart TB
> start{{"Destilador no<br/>produce agua"}}
>
> sol{{"¿Hay sol<br/>directo?"}}
> sellado{{"¿Está bien<br/>sellado?"}}
> cubierta{{"¿Cubierta está<br/>limpia y clara?"}}
> agua{{"¿Hay agua en<br/>la bandeja/pozo?"}}
> canal{{"¿El canal recoge<br/>las gotas?"}}
>
> start --> sol
>
> sol -->|NO| sol_fix["☁️ Esperar día<br/>soleado o usar<br/>reflectores"]
> sol -->|SÍ| sellado
>
> sellado -->|NO| sell_fix["🔧 Sellar todas<br/>las fugas con<br/>barro/cinta/silicona"]
> sellado -->|SÍ| cubierta
>
> cubierta -->|NO| cub_fix["🧹 Limpiar cubierta<br/>exterior e interior"]
> cubierta -->|SÍ| agua
>
> agua -->|NO| agua_fix["💧 Añadir agua<br/>contaminada o<br/>vegetación fresca"]
> agua -->|SÍ| canal
>
> canal -->|NO| canal_fix["📐 Ajustar inclinación<br/>verificar canal<br/>no obstruido"]
> canal -->|SÍ| otro["🔍 Verificar:<br/>• Profundidad agua (2-4cm)<br/>• Color bandeja (negro)<br/>• Hora del día (10-15h)"]
>
> style sol_fix fill:#FFFFE0
> style sell_fix fill:#FFFFE0
> style cub_fix fill:#FFFFE0
> style agua_fix fill:#FFFFE0
> style canal_fix fill:#FFFFE0
> style otro fill:#E0E0E0
> ```
>
> ---
>
> ### PROBLEMA: AGUA DESTILADA TIENE MAL SABOR U OLOR
>
> ```
> DIAGNÓSTICO DE SABOR/OLOR:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ SABOR/OLOR A PLÁSTICO:                                         │
> │ ───────────────────────                                        │
> │ Causa: Plástico inadecuado o muy nuevo                        │
> │ Solución:                                                      │
> │ • Usar plástico grado alimentario                             │
> │ • "Curar" el plástico nuevo dejándolo al sol 2-3 días vacío  │
> │ • Cambiar a vidrio si es posible                              │
> │                                                                 │
> │ SABOR QUÍMICO/EXTRAÑO:                                         │
> │ ─────────────────────                                          │
> │ Causa: Compuestos volátiles del agua original                 │
> │ Solución:                                                      │
> │ • Descartar primeros 50-100 mL del destilado                  │
> │ • Ventilar más el sistema                                      │
> │ • Post-filtrar con carbón activado [[NPE-2.5.7]]              │
> │                                                                 │
> │ SABOR "PLANO" O INSÍPIDO:                                      │
> │ ─────────────────────────                                      │
> │ Causa: Normal — el agua destilada no tiene minerales          │
> │ Solución:                                                      │
> │ • Añadir pizca muy pequeña de sal limpia                      │
> │ • Mezclar con agua mineral si hay                             │
> │ • Esto es normal, no es un problema                           │
> │                                                                 │
> │ OLOR A PODRIDO:                                                │
> │ ───────────────                                                │
> │ Causa: Materia orgánica descompuesta, algas, bacterias        │
> │ Solución:                                                      │
> │ • Limpiar TODO el sistema exhaustivamente                     │
> │ • Desinfectar con agua clorada y enjuagar                     │
> │ • Dejar secar al sol antes de reusar                          │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> ---
>
> ### PROBLEMA: AGUA DESTILADA SALE TURBIA
>
> ```
> CAUSAS DE TURBIDEZ EN EL DESTILADO:
>
> 1. SALPICADURAS / ARRASTRE:
>
>    Agua hierve muy fuerte y salpica gotas contaminadas
>    que llegan a la cubierta/condensador
>
>    SOLUCIÓN:
>    ┌─────────────────────────────────────────────────────────────┐
>    │  • Reducir intensidad del calor                            │
>    │  • Aumentar distancia entre agua y cubierta                │
>    │  • Usar deflector sobre el agua (placa con agujeros)       │
>    └─────────────────────────────────────────────────────────────┘
>
> 2. CONDENSADOR CONTAMINADO:
>
>    El tubo o canal tiene residuos que contaminan el destilado
>
>    SOLUCIÓN:
>    ┌─────────────────────────────────────────────────────────────┐
>    │  • Limpiar canal y tubos con agua limpia                   │
>    │  • Verificar que no haya residuos del agua contaminada     │
>    │  • Enjuagar sistema antes de recolectar                    │
>    └─────────────────────────────────────────────────────────────┘
>
> 3. RECIPIENTE DE RECOLECCIÓN SUCIO:
>
>    El recipiente final tiene contaminantes
>
>    SOLUCIÓN:
>    ┌─────────────────────────────────────────────────────────────┐
>    │  • Lavar recipiente con agua destilada o hervida           │
>    │  • Usar recipiente de vidrio limpio                        │
>    │  • No tocar interior con manos                             │
>    └─────────────────────────────────────────────────────────────┘
> ```
>
> ---
>
> ### MANTENIMIENTO PERIÓDICO
>
> | Frecuencia | Tarea | Por qué |
> | :--- | :--- | :--- |
> | **Diario** | Verificar nivel de agua, ajustar orientación | Mantener producción óptima |
> | **Cada 3-5 días** | Limpiar residuos de bandeja | Evitar acumulación de sales/contaminantes |
> | **Semanal** | Limpiar cubierta interior y exterior | Mantener transmisión de luz |
> | **Semanal** | Verificar sellado | Evitar pérdida de vapor |
> | **Mensual** | Limpieza profunda de todo el sistema | Prevenir moho, residuos |
> | **Cada 3-6 meses** | Reemplazar plástico (si no es vidrio) | El plástico se degrada con UV |

> [!example]- 🖼️ IMAGEN 7: Diagrama de Troubleshooting (Expandir)
>
> ![](Pasted%20image%2020260107164634.png)

---

## ✅ VERIFICACIÓN FINAL

> [!success]- 📋 CHECKLIST DE CALIDAD — PROCESO COMPLETO (Expandir)
>
> ### ANTES DE CONSTRUIR
>
> **Evaluación de necesidad:**
>
> - [ ] Confirmado que hay contaminación QUÍMICA (no solo biológica)
> - [ ] Otros métodos no son suficientes (hervido, cloro, filtros)
> - [ ] O se necesita desalinizar agua de mar
> - [ ] Materiales necesarios disponibles
> - [ ] Ubicación con sol directo identificada
>
> **Planificación:**
>
> - [ ] Tipo de destilador seleccionado según recursos
> - [ ] Producción esperada calculada
> - [ ] Sistema de almacenamiento preparado
>
> ---
>
> ### DURANTE LA CONSTRUCCIÓN
>
> **Para Pozo Solar:**
>
> - [ ] Ubicación con máximo sol, sin sombras
> - [ ] Pozo excavado con profundidad adecuada (40-60 cm)
> - [ ] Fuente de humedad colocada (vegetación/agua)
> - [ ] Recipiente de recolección centrado
> - [ ] Plástico extendido y sellado herméticamente
> - [ ] Piedra creando punto bajo sobre recipiente
>
> **Para Caja Solar:**
>
> - [ ] Marco con inclinación correcta (15-30°)
> - [ ] Aislamiento instalado (fondo y lados)
> - [ ] Bandeja negra en posición
> - [ ] Canal de recolección en borde bajo
> - [ ] Cubierta transparente instalada
> - [ ] Sellado hermético en todos los bordes
> - [ ] Tubo de salida conectado a recipiente
>
> **Para Alambique:**
>
> - [ ] Olla modificada con tubo de vapor
> - [ ] Sellado hermético de tapa
> - [ ] Condensador instalado (serpentín o tubo largo)
> - [ ] Sistema de enfriamiento funcional
> - [ ] Recipiente de recolección conectado
> - [ ] Fuente de calor preparada
>
> ---
>
> ### DURANTE LA OPERACIÓN
>
> - [ ] Destilador orientado hacia el sol
> - [ ] Nivel de agua adecuado (2-5 cm en bandeja)
> - [ ] Sin fugas de vapor visibles
> - [ ] Gotas formándose en la cubierta
> - [ ] Gotas escurriendo hacia el canal/recipiente
> - [ ] Agua destilada llegando al recipiente final
> - [ ] Producción registrada
>
> ---
>
> ### VERIFICACIÓN DEL AGUA DESTILADA
>
> ```
> PRUEBAS DE CALIDAD DEL DESTILADO:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ 1. VISUAL:                                                     │
> │    ☐ Clara, transparente (no turbia)                          │
> │    ☐ Sin partículas flotando                                  │
> │    ☐ Sin color anormal                                        │
> │                                                                 │
> │ 2. OLFATO:                                                     │
> │    ☐ Sin olor (o muy leve)                                    │
> │    ☐ No huele a plástico fuerte                               │
> │    ☐ No huele a químicos                                      │
> │    ☐ No huele a podrido                                       │
> │                                                                 │
> │ 3. SABOR (pequeño sorbo):                                     │
> │    ☐ Sabor "plano" o neutro (normal para destilada)           │
> │    ☐ Sin sabor químico                                        │
> │    ☐ Sin sabor a plástico                                     │
> │    ☐ Sin sabor salado (si era agua de mar)                    │
> │                                                                 │
> │ 4. PRUEBA DE SAL (si era agua de mar):                        │
> │    ☐ Evaporar una gota en superficie oscura                   │
> │    ☐ No debe quedar residuo blanco de sal                     │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> ---
>
> ### CRITERIOS DE ÉXITO
>
> ```
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ ✅ LA DESTILACIÓN FUE EXITOSA SI:                              │
> │                                                                 │
> │ 1. El sistema produce agua de forma consistente                │
> │ (aunque sea poca cantidad)                                     │
> │                                                                 │
> │ 2. El agua destilada es CLARA, sin olor ni sabor               │
> │ anormal                                                        │
> │                                                                 │
> │ 3. Si era agua de mar, ya NO es salada                         │
> │                                                                 │
> │ 4. La producción está dentro de lo esperado:                   │
> │ • Pozo solar: 0.25-1 L/día                                     │
> │ • Caja solar: 1-3 L/día/m²                                     │
> │ • Alambique: 2-5 L/día                                         │
> │                                                                 │
> │ 5. Nadie presenta síntomas después de consumir                 │
> │ (indicador a largo plazo)                                      │
> │                                                                 │
> │ ⚠️ NOTA SOBRE AGUA DESTILADA:                                 │
> │                                                                 │
> │ El agua destilada es muy pura pero no tiene minerales.         │
> │ Para consumo prolongado (>1 semana):                           │
> │ • Añadir pizca muy pequeña de sal limpia                       │
> │ • O mezclar con pequeña cantidad de agua mineral               │
> │ • O complementar minerales con la alimentación                 │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> **Si cumples todos los puntos, el agua está libre de contaminantes químicos y biológicos.** ✅

---

## 📝 REGISTRO

> [!note]- 📋 PLANTILLA DE REGISTRO PARA DESTILACIÓN SOLAR (Expandir)
>
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                                                                              ║
> ║ REGISTRO DE DESTILACIÓN SOLAR — NPE-2.5.6                                 ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ INFORMACIÓN DEL SISTEMA                                                    ║
> ║ ────────────────────────                                                    ║
> ║ Tipo de destilador: ☐ Pozo solar ☐ Caja solar ☐ Alambique                 ║
> ║ Área del destilador: _______ m²                                            ║
> ║ Fecha de construcción: ___/___/___                                         ║
> ║ Ubicación: _________________________________________________               ║
> ║ Fuente de agua contaminada: ____________________________________           ║
> ║ Tipo de contaminación: ☐ Sal ☐ Petróleo ☐ Metales ☐ Otro: ______           ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ REGISTRO DIARIO DE PRODUCCIÓN                                              ║
> ║ ──────────────────────────────                                              ║
> ║                                                                              ║
> ║ Fecha │ Clima │ Horas sol │ Producción │ Calidad │ Observaciones           ║
> ║ │ │ directas │ (mL) │ │                                              ║
> ║ ─────────┼────────┼───────────┼────────────┼─────────┼───────────────────   ║
> ║ __/__/__ │☐☀️☐⛅☐☁️│ ___ h │ ____ │☐✅ ☐⚠️ │ __________________        ║
> ║ __/__/__ │☐☀️☐⛅☐☁️│ ___ h │ ____ │☐✅ ☐⚠️ │ __________________        ║
> ║ __/__/__ │☐☀️☐⛅☐☁️│ ___ h │ ____ │☐✅ ☐⚠️ │ __________________        ║
> ║ __/__/__ │☐☀️☐⛅☐☁️│ ___ h │ ____ │☐✅ ☐⚠️ │ __________________        ║
> ║ __/__/__ │☐☀️☐⛅☐☁️│ ___ h │ ____ │☐✅ ☐⚠️ │ __________________        ║
> ║ __/__/__ │☐☀️☐⛅☐☁️│ ___ h │ ____ │☐✅ ☐⚠️ │ __________________        ║
> ║ __/__/__ │☐☀️☐⛅☐☁️│ ___ h │ ____ │☐✅ ☐⚠️ │ __________________        ║
> ║                                                                              ║
> ║ Promedio semanal: _______ mL/día                                           ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ MANTENIMIENTO REALIZADO                                                    ║
> ║ ────────────────────────                                                    ║
> ║                                                                              ║
> ║ Fecha │ Actividad │ Próximo │ Firma                                        ║
> ║ ─────────┼─────────────────────────────────────────┼────────────┼────────   ║
> ║ __/__/__ │ ☐ Limpieza bandeja ☐ Limpieza cubierta│ __/__/__ │ _______   ║
> ║ │ ☐ Verificar sellado ☐ Cambiar plástico │ │                   ║
> ║ ─────────┼─────────────────────────────────────────┼────────────┼────────   ║
> ║ __/__/__ │ ☐ Limpieza bandeja ☐ Limpieza cubierta│ __/__/__ │ _______   ║
> ║ │ ☐ Verificar sellado ☐ Cambiar plástico │ │                   ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ CONTROL DE CALIDAD DEL DESTILADO                                           ║
> ║ ─────────────────────────────────                                           ║
> ║                                                                              ║
> ║ Fecha │ Visual │ Olor │ Sabor │ Prueba sal │ Resultado                    ║
> ║ ─────────┼────────┼───────┼───────┼────────────┼─────────────────────────   ║
> ║ __/__/__ │ ☐Clara │☐Ninguno│☐Neutro│ ☐Sin residuo│ ☐✅Apto ☐❌Rechazar    ║
> ║ │ ☐Turbia│☐Leve │☐Raro │ ☐Con residuo│                                  ║
> ║ ─────────┼────────┼───────┼───────┼────────────┼─────────────────────────   ║
> ║ __/__/__ │ ☐Clara │☐Ninguno│☐Neutro│ ☐Sin residuo│ ☐✅Apto ☐❌Rechazar    ║
> ║ │ ☐Turbia│☐Leve │☐Raro │ ☐Con residuo│                                  ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ NOTAS Y MEJORAS IMPLEMENTADAS                                              ║
> ║ ──────────────────────────────                                              ║
> ║ _________________________________________________________________________ ║
> ║ _________________________________________________________________________ ║
> ║ _________________________________________________________________________ ║
> ║                                                                              ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

---

## 📚 RESUMEN EJECUTIVO

> [!abstract]- 📊 RESUMEN EN UNA PÁGINA — PARA IMPRIMIR (Expandir)
>
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                                                                              ║
> ║ NPE-2.5.6: DESTILACIÓN SOLAR — RESUMEN EJECUTIVO                           ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ ¿QUÉ ES?                                                                    ║
> ║ Purificación por evaporación y condensación solar. El agua se evapora       ║
> ║ dejando TODOS los contaminantes atrás, y el vapor se condensa puro.         ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ ÚNICO MÉTODO QUE ELIMINA CONTAMINANTES QUÍMICOS:                           ║
> ║ ┌──────────────────────────────────────────────────────────────────────┐   ║
> ║ │ ✅ Sales (agua de mar) ✅ Metales pesados (Pb, Hg, As)              │   ║
> ║ │ ✅ Petróleo/hidrocarburos ✅ Pesticidas (mayoría)                   │   ║
> ║ │ ✅ Ceniza volcánica ✅ Bacterias, virus, parásitos                 │   ║
> ║ └──────────────────────────────────────────────────────────────────────┘   ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ TRES TIPOS DE DESTILADORES:                                                ║
> ║                                                                              ║
> ║ │ TIPO │ MATERIALES │ TIEMPO │ PRODUCCIÓN │ PARA QUÉ │                    ║
> ║ ├───────────────┼─────────────┼───────────┼───────────────┼──────────────┤   ║
> ║ │ Pozo solar │ Mínimos │ 30-60 min │ 0.25-1 L/día │ Emergencia │          ║
> ║ │ Caja solar │ Moderados │ 2-4 horas │ 1-3 L/día/m² │ Semi-perman. │      ║
> ║ │ Alambique │ Más │ 4-8 horas │ 2-5 L/día │ Mayor prod. │              ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ CUÁNDO USAR DESTILACIÓN:                                                   ║
> ║                                                                              ║
> ║ ✅ Contaminación petrolera (Amazonía norte)                                ║
> ║ ✅ Contaminación minera (mercurio, cianuro)                                ║
> ║ ✅ Agua de mar (Galápagos, costa, náufragos)                               ║
> ║ ✅ Ceniza volcánica en el agua                                             ║
> ║ ✅ Cuando NO hay otra opción                                               ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ LIMITACIONES IMPORTANTES:                                                  ║
> ║                                                                              ║
> ║ ❌ Producción MUY BAJA (supervivencia, no uso regular)                     ║
> ║ ❌ Requiere sol directo (no funciona días nublados)                        ║
> ║ ❌ Algunos volátiles pueden pasar (desechar primeros 50mL)                 ║
> ║ ❌ Agua destilada sin minerales (añadir pizca de sal si uso prolongado)    ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ FACTORES DE ÉXITO:                                                         ║
> ║                                                                              ║
> ║ │ FACTOR │ ÓPTIMO │ MEJORA PRODUCCIÓN │                                    ║
> ║ ├──────────────────┼───────────────────────┼───────────────────┤            ║
> ║ │ Sellado │ Hermético │ +10-20% │                                          ║
> ║ │ Color bandeja │ Negro mate │ +20-30% │                                   ║
> ║ │ Reflectores │ Espejos/aluminio │ +30-50% │                              ║
> ║ │ Profundidad agua │ 2-4 cm │ +10-20% │                                    ║
> ║ │ Inclinación │ 15-30° │ +5-15% │                                         ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ PRODUCCIÓN ESPERADA EN ECUADOR (1 m², sol fuerte):                         ║
> ║                                                                              ║
> ║ • Costa (época seca): 2-3 L/día                                            ║
> ║ • Sierra valles: 1.5-2.5 L/día                                             ║
> ║ • Galápagos: 2-3 L/día                                                     ║
> ║ • Amazonía: 0.5-1.5 L/día (mucha nubosidad)                                ║
> ║                                                                              ║
> ║ ⚠️ PARA SUPERVIVENCIA: Necesitas ~1-2 m² por persona                       ║
> ║                                                                              ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

---

> [!example]- 🖼️ IMAGEN 8: Proceso Completo de Destilación — Póster Resumen (Expandir)
>
> ![](Pasted%20image%2020260107164305.png)

---

## 🔗 NAVEGACIÓN

⬅️ Anterior

🏠 Protocolo Padre

➡️ Siguiente

[[NPE-2.5.5 Cloración con Hipoclorito Casero]]

[[PC-2.5 Potabilización de Agua - Métodos Múltiples]]

[[NPE-2.5.7 Carbón Activado - Producción y Uso en Filtración]]

---

> [!quote] 📜 CIERRE — VOZ DEL PRACTICANTE
> *"En el Oriente, hemos visto lo que el petróleo hace al agua. Los ríos brillan con colores que no deberían tener, los peces mueren, y la gente enferma de cosas que no tienen nombre. Los filtros no sirven, el cloro no sirve, hervir no sirve. Pero el sol sí sirve. El mismo sol que calienta la selva puede separar el agua del veneno. Es lento, sí — un litro por día, dos litros si tienes suerte. Pero un litro de agua pura es un litro de vida cuando todo lo demás está envenenado. Construye tu destilador antes de que lo necesites. Cuando lo necesites, ya será demasiado tarde para construirlo."*
>
> — Promotor de salud comunitaria, Sucumbíos, Ecuador

---

## 📊 TABLA DE REFERENCIA RÁPIDA — PARA IMPRIMIR

> [!tip]- 📋 TARJETA DE REFERENCIA (Expandir para imprimir)
>
> ```
> ╔═══════════════════════════════════════════════════════════════════╗
> ║                                                                   ║
> ║ DESTILACIÓN SOLAR — REFERENCIA RÁPIDA                           ║
> ║ (Recortar y guardar)                                             ║
> ║                                                                   ║
> ╠═══════════════════════════════════════════════════════════════════╣
> ║                                                                   ║
> ║ CUÁNDO USAR:                                                     ║
> ║ ☐ Agua con petróleo/aceite                                       ║
> ║ ☐ Agua con metales pesados (minería)                             ║
> ║ ☐ Agua de mar (desalinizar)                                      ║
> ║ ☐ Agua con ceniza volcánica                                      ║
> ║ ☐ Contaminación química desconocida                              ║
> ║                                                                   ║
> ║ ─────────────────────────────────────────────────────────────    ║
> ║                                                                   ║
> ║ PRODUCCIÓN ESPERADA (1 m², sol fuerte):                          ║
> ║ • Pozo solar: 0.5-1 litro/día                                    ║
> ║ • Caja solar: 1-3 litros/día                                     ║
> ║ • Alambique: 2-5 litros/día                                      ║
> ║                                                                   ║
> ║ ─────────────────────────────────────────────────────────────    ║
> ║                                                                   ║
> ║ PARA OPTIMIZAR:                                                  ║
> ║ ✓ Bandeja NEGRA                                                  ║
> ║ ✓ Cubierta LIMPIA y transparente                                 ║
> ║ ✓ Sellado HERMÉTICO                                              ║
> ║ ✓ Agua POCO profunda (2-4 cm)                                    ║
> ║ ✓ REFLECTORES si es posible                                      ║
> ║ ✓ Inclinación 15-30°                                             ║
> ║                                                                   ║
> ║ ─────────────────────────────────────────────────────────────    ║
> ║                                                                   ║
> ║ VERIFICAR DESTILADO:                                             ║
> ║ ☐ Claro (no turbio)                                              ║
> ║ ☐ Sin olor                                                       ║
> ║ ☐ Sabor neutro/plano                                             ║
> ║ ☐ Sin residuo de sal (si era agua de mar)                        ║
> ║                                                                   ║
> ║ ─────────────────────────────────────────────────────────────    ║
> ║                                                                   ║
> ║ ⚠️ RECORDAR:                                                     ║
> ║ • Desechar primeros 50mL (pueden tener volátiles)                ║
> ║ • Agua destilada no tiene minerales                              ║
> ║ • Para uso prolongado: añadir pizca de sal                       ║
> ║ • Limpiar sistema cada 3-7 días                                  ║
> ║                                                                   ║
> ╚═══════════════════════════════════════════════════════════════════╝
> ```

---

**FIN DE NPE-2.5.6: DESTILACIÓN SOLAR DE EMERGENCIA**

---

*Documento desarrollado para el Manual de Supervivencia Post-Guerra — Sistema Piedra Rosetta*  
*Versión 1.0 — Enero 2026*  
*Para uso en Ecuador y Región Andina*