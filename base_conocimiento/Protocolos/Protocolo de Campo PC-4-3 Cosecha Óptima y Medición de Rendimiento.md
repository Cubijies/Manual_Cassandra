---
id: PC-4.3
titulo: Cosecha Óptima y Medición de Rendimiento
subtitulo: Técnicas de recolección y registro de producción
tipo: Protocolo de Campo
capitulo: "4"
seccion: "4.3"
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-02-11
prioridad: ALTA
nivel_criticidad: IMPORTANTE
complejidad: Básico
dificultad: Baja
nivel_riesgo: Bajo
categorias:
  - Ciclo de Cultivo
  - Cosecha
  - Rendimiento
  - Registro
tags:
  - piedra-rosetta
  - protocolo-campo
  - cosecha
  - rendimiento
  - recoleccion
  - registro
  - medicion
alias:
  - Harvest Techniques
  - Cosecha Óptima
  - Medición de Producción
conexiones:
  padre:
    - "[[PC-4.2]]"
  hermanas:
    - "[[PC-4.1]]"
    - "[[PC-4.2]]"
  hijas:
    - "[[NTAG-4.3]]"
protocolo_padre: ""
prerequisitos:
  - "[[PC-4.2]]"
conceptos_relacionados:
  - "[[PC-5.1]]"
  - "[[PC-6.0]]"
usado_en:
  - "[[PC-5.1]]"
  - "[[PC-6.0]]"
advertencia: |
  El momento de cosecha afecta sabor, nutrición, y capacidad
  de almacenamiento. Cosechar demasiado temprano o tarde
  reduce calidad significativamente.
contexto_aplicacion: |
  Técnicas para determinar el momento óptimo de cosecha de
  diferentes cultivos, métodos de recolección que no dañan
  plantas ni frutos, y sistema de registro de rendimientos
  para mejorar planificación futura.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion: []
clima_optimo: {}
requerimientos:
  tiempo_total: Variable según cultivo
  tiempo_estimado: 30 min - 2 horas por cosecha
  personas_requeridas: 1
  materiales_criticos:
    - Recipientes de recolección
    - Cuaderno de registro
    - Balanza (opcional pero útil)
  herramientas:
    - Tijeras/cuchillo de cosecha
  conocimientos_previos: []
relevancia_supervivencia:
  justificacion: |
    Una cosecha bien hecha maximiza la producción y la calidad.
    El registro de rendimientos permite mejorar la planificación
    y verificar si se están alcanzando las metas alimentarias.
  valor_estrategico:
    - Máxima calidad de cosecha
    - Datos para planificación
    - Identificación de cultivos más productivos
  vida_util: Por ciclo de cultivo
riesgos_principales:
  - Cosecha en momento incorrecto
  - Daño durante recolección
  - No registrar rendimientos
  - Pérdida por demora en cosecha
bibliografia:
  - Harvest to Table
  - The Vegetable Gardener's Bible (Smith)
fuentes_tradicionales: ""
bibliografia_detectada:
  - ThunM_2003
---

---

# PC-4.3 Cosecha Óptima y Medición de Rendimiento

## CONEXIONES ESTRATÉGICAS

- **Protocolo Predecesor:** [[Protocolo de Campo PC-4-2 Mantenimiento del Cultivo y Gestión del Acolchado]]
- **Protocolos Sucesores:** [[Protocolo de Campo PC-5-1 Selección de Plantas y Principios de Guardado de Semillas]], [[Protocolo de Campo PC-5-2 Cosecha, Procesamiento y Almacenamiento de Semillas]],
- **Depende de:** Observaciones iniciales del terreno.
- **Habilita:** Decisiones sobre enmiendas, selección de cultivos, estrategias de riego.

## CONCEPTOS CLAVE

- [[Notas Atómicas/Textura del Suelo]]
- [[Notas Atómicas/Estructura del Suelo]]
- [[../../Plan de Supervivencia Final/Materia Orgánica del Suelo (MOS)]]
- [[../../Plan de Supervivencia Final/Materia Orgánica del Suelo (MOS)]]
- [[Notas Atómicas/Triángulo de Textura del Suelo]]

## BIBLIOGRAFÍA DE REFERENCIA

- **Libro Principal:** Lowenfels, Jeff & Lewis, Wayne. *Las raíces de mi jardín (Teaming with Microbes)*. (Ediciones Omega).
- **Libro Complementario:** Seymour, John. *El Horticultor Autosuficiente*. (Blume).

---
# 📊 Protocolo de Campo PC-4.3: Cosecha Óptima y Medición de Rendimiento

<details>
<summary>❗️ <strong>CARACTERÍSTICAS PRINCIPALES DEL SISTEMA INTEGRADO — Resumen ejecutivo</strong></summary>

> [!danger] **🎯 CARACTERÍSTICAS PRINCIPALES DEL SISTEMA INTEGRADO**
>
> **Resumen:** Sistema autónomo de gestión, simulación y registro en un único archivo HTML/JavaScript diseñado para uso offline, sincronización bidireccional y exportación/importación segura de datos.

---

### 1. Sistema general
**✨ Sistema completo en un solo archivo**
- Simulador **PC-4.3** con 4 sub-pestañas (sub-tabs) funcionales.
- **Sistema de registros** con 5 sub-pestañas completas para captura y edición.
- **Centro de sincronización** bidireccional (simulador ↔ registros).
- Implementado en **HTML + JavaScript (vanilla)**, sin dependencias externas.
- Diseñado para operar **completamente offline**.

### 2. Sincronización
**🔄 Sincronización bidireccional inteligente**
- **Modos de operación (3):**
  1. **Modo Simulación** — datos teóricos de planificación.
  2. **Modo Real** — datos provenientes de registros de campo.
  3. **Modo Híbrido** — combinación y ponderación configurable.
- Indicador visual en tiempo real del modo activo.
- Mapeo automático y reconciliación de campos entre estructuras de datos.
- Validación de suficiencia de datos (umbral recomendado: **mínimo 7 días**).

### 3. Persistencia y almacenamiento
**💾 Persistencia de datos**
- Uso de `localStorage` con namespaces diferenciados:
  - `simulador_` → datos teóricos.
  - `registros_`  → datos reales.
  - `sync_`       → configuración y metadatos de sincronización.
- Mecanismos diseñados para **evitar conflictos** entre sistemas.
- Exportación multi-formato: **JSON**, **CSV**, **TXT**, **HTML**.
- Importación con validación de estructura y contenido.

### 4. Visualización y análisis
**📊 Dashboard en tiempo real**
- KPIs dinámicos calculados automáticamente.
- Comparativas mensuales y análisis de tendencias.
- Gráficos y tablas de comparación (renderizados en cliente).

### 5. Funcionalidades avanzadas
**🎯 Funcionalidades avanzadas**
- Registros editables con interfaz intuitiva.
- Plantillas descargables y configurables para impresión.
- Biblioteca de **fórmulas documentadas** integradas.
- Protocolos operativos y de emergencia documentados.
- Calendario personalizable (ej.: calendario de cosecha).

### 6. Seguridad y validación
**🔐 Seguridad y validación**
- Confirmaciones para operaciones críticas (ej.: sincronizaciones masivas, reseteo).
- Validación previa en la sincronización (consistencia y sufiencia).
- Alertas automáticas por datos insuficientes o inconsistencias.
- Backup completo en formato **JSON** con versión temporal.

---

## Instrucciones de uso (resumidas)
1. Copiar todo el código HTML/JS en un archivo `sistema.html`.  
2. Abrir `sistema.html` en un navegador compatible (Chrome, Firefox, Edge).  
3. Iniciar en **Modo Simulación** para planificación teórica.  
4. Empezar a **añadir registros** reales a medida que se obtienen datos de campo.  
5. Ejecutar sincronización cuando se alcance el umbral de datos (≥ 7 días).  
6. Comparar resultados entre simulación y datos reales.  
7. Exportar periódicamente para backup y análisis externo.

> **Nota:** El diseño contempla operación offline y está pensado para entornos con conectividad limitada o nula (por ejemplo, escenarios de contingencia).

---

> **➡️ [[sistema_registro_PC-4.3.html]]** 

> [!quote] **💭 Filosofía del Protocolo**  
> _“Medir es saber. Saber es sobrevivir. Lo que se cosecha con conocimiento, se multiplica con sabiduría.”_  
> Este protocolo adapta conocimiento ancestral a procedimientos replicables y validados para la soberanía alimentaria en contextos de autosuficiencia.

</details>

---

## 📑 Índice de Navegación Rápida

```
🎯 FUNDAMENTOS
├─ 1.0 Objetivo y Contexto Crítico
├─ 2.0 Base Científica (Fisiología + Economía Calórica)
└─ 3.0 Herramientas Fabricables

⚙️ EJECUCIÓN
├─ 4.0 Protocolos de Cosecha por Tipo
├─ 5.0 Sistema de Medición Sin Electricidad
└─ 6.0 Registro y Documentación

🛡️ CONSERVACIÓN
├─ 7.0 Técnicas de Curado
├─ 8.0 Almacenamiento Sin Refrigeración
└─ 9.0 Emergencias y Contingencias

📈 ANÁLISIS
├─ 10.0 Cálculo de Autosuficiencia
├─ 11.0 Mejora Continua
└─ 12.0 Transmisión Generacional

📚 RECURSOS
└─ 13.0 Anexos, Tablas y Casos Prácticos
```

---

## 🎯 1.0 OBJETIVO OPERATIVO EXPANDIDO

> [!success] 🌟 **Meta Principal**
> Establecer un sistema **completo, resiliente y transmisible** de cosecha, medición y registro que funcione **sin electricidad, sin combustibles, sin tecnología moderna**, mientras se maximiza la supervivencia familiar y comunitaria.

### 1.1 Las Cuatro Columnas del Sistema
```
┌─────────────────────────────────────────────────┐
│  🏛️ LAS CUATRO COLUMNAS DE LA COSECHA ÓPTIMA    │
├─────────────────────────────────────────────────┤
│                                                 │
│  ┌────────┐  ┌────────┐  ┌────────┐  ┌──────┐   │
│  │MOMENTO │  │TÉCNICA │  │MEDICIÓN│  │TRANS-│   │
│  │ÓPTIMO  │→ │CORRECTA│→ │PRECISA │→ │MISIÓN│   │
│  └────────┘  └────────┘  └────────┘  └──────┘   │
│      ↓            ↓           ↓          ↓      │
│  Máxima      Mínimo      Datos      Conocim.    │
│  Nutrición    Daño      Replicables Perpetuo    │
│                                                 │
└─────────────────────────────────────────────────┘
```

> [!tip] ✨ **Por Qué Este Protocolo Es Diferente**
> - **NO asume acceso a electricidad, internet o tiendas**
> - Diseñado para ser **transmitido oralmente** si es necesario
> - Combina **sabiduría ancestral + ciencia moderna**
> - Incluye **fabricación de herramientas desde cero**
> - Con **métricas de supervivencia**, no solo de jardinería

### 1.2 Contexto de Crisis: Los Tres Niveles

> [!warning]- 📉 **NIVEL 1: Crisis Moderada** (Haz clic para expandir)
> **Situación**: Economía colapsada, escasez de productos, inflación extrema
> 
> **Recursos Disponibles**:
> - ✅ Electricidad intermitente
> - ✅ Herramientas básicas de ferretería
> - ✅ Algunos insumos comerciales
> 
> **Adaptaciones del Protocolo**:
> - Usa balanzas digitales si están disponibles
> - Complementa con registros en papel
> - Almacena herramientas mientras sean accesibles

> [!danger]- 🔥 **NIVEL 2: Crisis Severa** (Haz clic para expandir)
> **Situación**: Guerra, saqueos, interrupción de cadenas de suministro
> 
> **Recursos Disponibles**:
> - ❌ Sin electricidad confiable
> - ⚠️ Herramientas deben fabricarse o adaptarse
> - ⚠️ Semillas y materiales escasos
> 
> **Adaptaciones del Protocolo**:
> - **Prioriza cultivos calóricos** (papa, maíz, frijol)
> - Sistema de medición volumétrica (sin balanzas)
> - Cosecha nocturna si hay peligro
> - Múltiples escondites de alimentos

> [!danger]- ☢️ **NIVEL 3: Colapso Total** (Haz clic para expandir)
> **Situación**: Post-guerra nuclear, colapso civilizatorio, escenario Mad Max
> 
> **Recursos Disponibles**:
> - ❌ Cero tecnología
> - ❌ Sin acceso a mercados
> - ✅ Solo conocimiento y recursos naturales
> 
> **Adaptaciones del Protocolo**:
> - Fabricación de **todas las herramientas** desde recursos naturales
> - Sistema de marcas/muescas para registro (analfabetismo)
> - Semillas = máxima prioridad (supervivencia generacional)
> - Conocimiento oral y ritual

---

## 🧬 2.0 FUNDAMENTO TEÓRICO EXPANDIDO

> [!note] 📚 **Base Científica**
> La cosecha óptima no es intuición, es **fisiología vegetal aplicada**. Entender el "por qué" permite adaptar el "cómo" a cualquier situación.

### 2.1 Fisiología de la Planta: Cuándo Cosechar

#### 🌱 Tabla Maestra de Madurez Óptima

> [!example]- 🍅 **CULTIVOS DE FRUTO** (Tomates, Calabacines, Pepinos)
> 
> | CULTIVO | SEÑAL VISUAL | PRUEBA FÍSICA | DÍAS FLORACIÓN | ⚠️ CONSECUENCIA RETRASO |
> |---------|--------------|---------------|----------------|------------------------|
> | **🍅 Tomate** | Color uniforme profundo | Presión leve cede | 40-60 días | Agrietamiento, pudrición, pérdida sabor |
> | **🥒 Pepino** | 15-25 cm, verde oscuro uniforme | Firme pero no duro | 8-12 días | Amargor, semillas grandes, interior esponjoso |
> | **Calabacín** | 15-20 cm, piel brillante | Uña penetra piel fácil | 4-7 días | Textura correosa, semillas grandes |
> | **🫑 Pimiento** | Color pleno (verde/rojo según tipo) | Paredes firmes y gruesas | 60-90 días | Arrugamiento, ablandamiento |
> | **🍆 Berenjena** | Piel brillante, color intenso | Presión suave deja marca leve | 16-24 días | Sabor amargo, semillas duras |
> 
> > [!tip] 💡 **Regla de Oro de Frutos**
> > Si tienes duda sobre el tamaño, **probablemente ya está listo**. Los frutos que se pasan pierden 50-80% de su valor culinario.

> [!example]- 🥕 **CULTIVOS DE RAÍZ** (Zanahorias, Remolachas, Papas)
> 
> | CULTIVO | SEÑAL VISUAL | PRUEBA FÍSICA | DÍAS SIEMBRA | ⚠️ CONSECUENCIA RETRASO |
> |---------|--------------|---------------|--------------|------------------------|
> | **🥔 Papa Nueva** | Primeras flores | Piel se pela fácil al frotar | 60-70 días | N/A - consumo inmediato |
> | **🥔 Papa Almacenamiento** | 80% follaje seco/amarillo | Piel NO se pela al frotar | 90-120 días | Susceptible a plagas de suelo |
> | **🥕 Zanahoria** | Hombros 2-3 cm diámetro visibles | Raíz 2-3 cm diámetro | 70-80 días | Centro leñoso, sabor amargo |
> | **Remolacha** | Raíz 5-8 cm diámetro | Color intenso | 50-70 días | Textura fibrosa |
> | **🧅 Cebolla** | Follaje doblado 50-70% | Cuello delgado | 100-120 días | Cuello grueso (mala conservación) |
> | **🧄 Ajo** | 50-70% follaje amarillo | Bulbo con dientes definidos | 240-270 días | Bulbos se abren (pérdida 50% vida útil) |
> 
> > [!danger] ⚠️ **Error Fatal #1: Cosechar Papas Demasiado Temprano**
> > Las papas para almacenamiento con piel inmadura pierden 40-60% de su peso en el primer mes. **SIEMPRE esperar a que la piel no se pele al frotar.**

> [!example]- 🥬 **CULTIVOS DE HOJA** (Lechugas, Espinacas, Acelgas)
> 
> | CULTIVO | COSECHA ÚNICA | COSECHA CONTINUA | SEÑAL DE FIN |
> |---------|---------------|------------------|--------------|
> | **🥬 Lechuga** | Cabeza firme (0.2-0.4 kg) | Hojas exteriores cada 5-7 días | Tallo central alargado |
> | **Espinaca** | Planta completa (0.1-0.2 kg) | Hojas grandes exteriores | Tallo floral |
> | **Acelga** | N/A (siempre continua) | Hojas exteriores semanales | Raramente espiga |
> | **🥬 Kale** | N/A (siempre continua) | Hojas bajas cada 7-10 días | Resistente, casi no espiga |
> | **Rúcula** | 20-30 días (planta entera) | Hojas cada 7 días | Espiga rápido (30-40 días) |
> 
> > [!success] 🎯 **Multiplicador de Rendimiento**
> > Cosecha continua = **300-400% más producción** que cosecha única. Una lechuga bien gestionada produce 0.6-1.2 kg durante 8-12 semanas vs 0.2-0.4 kg una sola vez.

> [!example]- 🌽 **CEREALES Y LEGUMBRES SECAS** (Maíz, Frijoles, Trigo)
> 
> | CULTIVO | SEÑAL DE MADUREZ | PRUEBA GRANO | DÍAS SIEMBRA | SECADO ADICIONAL |
> |---------|------------------|--------------|--------------|------------------|
> | **🌽 Maíz fresco** | Barba seca, líquido lechoso | Grano libera líquido blanco | 60-80 días | No requiere |
> | **🌽 Maíz seco** | Vaina marrón, grano duro | Uña NO marca el grano | 100-120 días | 3-6 semanas colgado |
> | **Frijol seco** | Vainas marrones, hojas caídas | Semillas suenan al agitar vaina | 90-110 días | 2-4 semanas en manojos |
> | **Garbanzo** | Vainas marrones, planta seca | Grano duro | 90-110 días | 2-3 semanas |
> | **Lenteja** | Vainas marrones, semillas sueltas | N/A | 80-100 días | 1-2 semanas |
> 
> > [!tip] 💡 **Truco Ancestral: Prueba del Mordisco**
> > En granos secos, muerde una semilla. Si se aplasta = necesita más secado. Si se parte limpia = listo para almacenamiento.

### 2.2 El Principio de Cosecha Continua: Matemática Hormonal

> [!info] 🧪 **La Ciencia Detrás del Milagro**
> 
> Las plantas tienen un "objetivo": reproducirse. Cuando produces frutos/semillas, la planta libera hormonas (auxinas) que dicen "misión cumplida, deja de producir flores". 
> 
> **Al cosechar el fruto, interrumpes esa señal.** La planta "cree" que falló en reproducirse y produce MÁS flores para intentarlo de nuevo.

#### 📊 Comparativa: Cosecha Única vs Continua
```
┌─────────────────────────────────────────────────────────────┐
│         🌱 FRIJOL: ESTRATEGIA DE COSECHA                   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  SIN COSECHA CONTINUA:                                      │
│  ┌────┐  ┌────┐  ┌────┐  [FIN]                              │
│  │ 🌸 │→ │ 🫛 │→ │ 🫛 │→  12 vainas = 0.15 kg                │
│  └────┘  └────┘  └────┘                                     │
│   3 floraciones totales                                     │
│                                                             │
│  ─────────────────────────────────────────────────────────  │
│                                                             │
│  CON COSECHA CONTINUA (cada 2 días):                        │
│  ┌────┐  ┌────┐  ┌────┐  ┌────┐  ┌────┐  ┌────┐             │
│  │ 🌸 │→ │✂️🫛│→ │ 🌸 │→ │✂️🫛│→ │ 🌸 │→ │✂️🫛│ ...         │
│  └────┘  └────┘  └────┘  └────┘  └────┘  └────┘             │
│   8-10 floraciones = 35-40 vainas = 0.45 kg                 │
│                                                             │
│  ✨ INCREMENTO: +200% (3x más producción!)                 │
│                                                             │
└─────────────────────────────────────────────────────────────┘
````

> [!success]- 🎯 **Cultivos con Máximo Beneficio de Cosecha Continua** (Haz clic)
> 
> |CULTIVO|INCREMENTO RENDIMIENTO|FRECUENCIA ÓPTIMA|TEMPORADA|
> |---|---|---|---|
> |**🫛 Frijol verde**|+200-300%|Cada 2-3 días|6-8 semanas|
> |**🥒 Pepino**|+250-400%|Diario en verano|8-10 semanas|
> |**Calabacín**|+300-500%|Diario en pico|8-12 semanas|
> |**🍅 Tomate (indeterminado)**|+150-200%|2-3 veces/semana|12-16 semanas|
> |**🌶️ Chile**|+100-150%|Semanal|16-24 semanas|
> |**🥬 Lechuga**|+300-400%|Semanal (hojas)|8-12 semanas|
> |**🫑 Pimiento**|+80-120%|2 veces/semana|12-20 semanas|

> [!danger] ⚠️ **Error Fatal #2: Dejar Frutos "Porque Están Grandes"** Un calabacín de 40 cm tiene **CERO valor culinario** y detiene la producción de la planta. Al dejarlo:
> 
> - Pierdes 1 fruto pasado (incomible)
> - Pierdes 10-15 frutos futuros (la planta deja de florecer)
> - **Pérdida total: 80-90% del rendimiento potencial**

### 2.3 Economía Calórica del Huerto: La Tabla de Supervivencia

> [!danger] 🆘 **CONTEXTO DE CRISIS** En un escenario post-colapso, **no todos los alimentos son iguales**. Un adulto necesita ~2,000 kcal/día. Una familia de 4 = 8,000 kcal/día = **2,920,000 kcal/año**.
> 
> Esta tabla responde: _"¿Qué cultivos me dan más días de vida por metro cuadrado?"_

#### 📊 Tabla Maestra: Densidad Calórica por Cultivo

> [!example]- 🔥 **NIVEL CRÍTICO: Cultivos de Supervivencia** (>3,000 kcal/m²)
> 
> |CULTIVO|kg/m²|kcal/kg|**kcal/m²**|🍽️ DÍAS ADULTO|👨‍👩‍👧‍👦 DÍAS FAMILIA 4|NOTAS|
> |---|---|---|---|---|---|---|
> |**🌽 Maíz seco**|1.5-2.5|3,650|**5,475-9,125**|2.7-4.5|0.7-1.1|⭐⭐⭐⭐⭐ MÁXIMA PRIORIDAD|
> |**🥔 Papa**|6-9|770|**4,620-6,930**|2.3-3.4|0.6-0.9|⭐⭐⭐⭐⭐ BASE ALIMENTARIA|
> |**🍠 Batata**|5-8|860|**4,300-6,880**|2.1-3.4|0.5-0.9|⭐⭐⭐⭐⭐ SUPERIOR A PAPA|
> |**🫘 Frijol seco**|0.4-0.7|3,410|**1,364-2,387**|0.7-1.2|0.2-0.3|⭐⭐⭐⭐ PROTEÍNA CRÍTICA|
> |**🌾 Trigo**|0.4-0.6|3,400|**1,360-2,040**|0.7-1.0|0.2-0.3|⭐⭐⭐⭐ REQUIERE MOLIENDA|
> |**🌰 Calabaza invierno**|4-7|260|**1,040-1,820**|0.5-0.9|0.1-0.2|⭐⭐⭐ ALMACENAMIENTO 6-12 MESES|
> 
> > [!success] 🎯 **Estrategia de Supervivencia** Dedica **60-70% de tu superficie** a estos cultivos. Son tu seguro de vida.

> [!info]- 💚 **NIVEL MODERADO: Cultivos Complementarios** (500-3,000 kcal/m²)
> 
> |CULTIVO|kg/m²|kcal/kg|**kcal/m²**|🍽️ DÍAS ADULTO|VALOR ADICIONAL|
> |---|---|---|---|---|---|
> |**🥕 Zanahoria**|4-6|410|**1,640-2,460**|0.8-1.2|Vitamina A (visión), almacenamiento 4-8 meses|
> |**🧅 Cebolla**|4-6|400|**1,600-2,400**|0.8-1.2|Base culinaria, antibiótico natural|
> |**🧄 Ajo**|1.5-2.5|1,490|**2,235-3,725**|1.1-1.9|Antibiótico, conservante, almacenamiento 8-12 meses|
> |**Remolacha**|5-7|430|**2,150-3,010**|1.1-1.5|Hojas comestibles (bonus), azúcar|
> |**🌻 Girasol (semillas)**|0.2-0.4|5,840|**1,168-2,336**|0.6-1.2|Aceite, proteína|
> 
> > [!tip] 💡 **Función Estratégica** Estos cultivos aportan **variedad nutricional, vitaminas y minerales críticos**. Previenen deficiencias y mantienen la moral.

> [!warning]- 🥗 **NIVEL BAJO: Cultivos Nutricionales** (<500 kcal/m²)
> 
> |CULTIVO|kg/m²|kcal/kg|**kcal/m²**|VALOR REAL|
> |---|---|---|---|---|
> |**🍅 Tomate**|8-15|180|**1,440-2,700**|Vitamina C (anti-escorbuto), licopeno, moral|
> |**🥬 Lechuga**|2.5-4|150|**375-600**|Vitaminas A/K, fibra, variedad|
> |**🥒 Pepino**|7-12|160|**1,120-1,920**|Hidratación, vitaminas, frescura|
> |**Espinaca**|2-4|230|**460-920**|Hierro, ácido fólico|
> |**🫑 Pimiento**|4-7|310|**1,240-2,170**|Vitamina C masiva (>naranja)|
> 
> > [!quote] 💭 **Filosofía de Balance** "No solo de calorías vive el hombre." Estos cultivos previenen enfermedades por deficiencia (escorbuto, ceguera nocturna, anemia). Dedica 20-30% de tu espacio a ellos.

#### 🧮 Calculadora de Autosuficiencia

> [!example]- 📊 **CASO PRÁCTICO: Familia Robledo (4 personas)** (Haz clic)
> 
> **NECESIDAD DIARIA**: 4 personas × 2,000 kcal = **8,000 kcal/día**
> 
> **HUERTO ACTUAL (50 m²)**:
> 
> ```
> ┌─────────────────────────────────────────────────────┐
> │  CULTIVO    │  m²  │  kg/m² │  kcal/kg │  TOTAL   │
> ├─────────────┼──────┼────────┼──────────┼──────────┤
> │ 🥔 Papa     │  12  │   6.0  │   770    │  55,440  │
> │ 🌽 Maíz     │  15  │   0.2  │  3,650   │  10,950  │
> │ 🫘 Frijol   │   8  │   0.5  │  3,410   │  13,640  │
> │ 🍅 Veg.Mix  │  15  │  1,500 kcal/m²    │  22,500  │
> ├─────────────┴──────┴────────┴──────────┼──────────┤
> │                          TOTAL ANUAL:  │ 102,530  │
> └────────────────────────────────────────┴──────────┘
> ```
> 
> **ANÁLISIS**:
> 
> - **Días de autosuficiencia**: 102,530 ÷ 8,000 = **12.8 días**
> - **Para 1 año**: 2,920,000 ÷ 102,530 = **28.5 huertos de 50 m²**
> - **Superficie real necesaria**: **1,425 m²** (0.14 hectáreas)
> 
> > [!danger] 🆘 **Conclusión Crítica** La familia Robledo necesita **expandir su huerto 28 veces** o aceptar que solo cubre el 3.5% de sus necesidades calóricas anuales.
> > 
> > **En un escenario post-colapso, necesitan 1,500 m² como MÍNIMO.**

> [!tip]- 🧮 **Calculadora Rápida: ¿Cuánto Terreno Necesito?**
> 
> **FÓRMULA BÁSICA**:
> 
> ```
> m² necesarios = (Personas × 730,000 kcal/año) / (Rendimiento promedio kcal/m²)
> ```
> 
> **TRES ESCENARIOS**:
> 
> |MODELO|DISTRIBUCIÓN|kcal/m²|m² POR PERSONA|m² FAMILIA 4|
> |---|---|---|---|---|
> |**100% Papas**|Solo papas|5,500|133|**530**|
> |**Mixto Balanceado**|40% papa, 30% maíz, 20% frijol, 10% veg|4,800|152|**608**|
> |**Realista Post-Colapso**|Con pérdidas 25%, mal clima|3,600|203|**812**|
> 
> > [!success] 🎯 **Recomendación Final** Para una familia de 4 en escenario post-colapso: **800-1,200 m²** de cultivo intensivo, rotativo y bien gestionado.

---

## 🛠️ 3.0 MATERIALES Y HERRAMIENTAS (Versión Post-Colapso)

> [!danger] 🆘 **PRINCIPIO DE AUTOSUFICIENCIA TOTAL** Este capítulo asume que **NO tienes acceso a ferreterías, tiendas ni mercados**. Todo debe ser:
> 
> - Fabricado con recursos locales
> - Reparable con habilidades básicas
> - Reemplazable sin dependencia externa

### 3.1 Herramientas de Cosecha: Fabricación Casera

> [!example]- 🔪 **Cuchillo de Cosecha** (Herramienta #1 Crítica)
> 
> **OPCIÓN A: Desde Acero Reciclado** ⭐ RECOMENDADO
> 
> **Materiales**:
> 
> - 1 trozo de acero (30-40 cm): hoja de sierra vieja, resorte de auto, lima gastada
> - 1 mango de madera (10-15 cm): roble, fresno, algarrobo
> - Piedra de afilar o ladrillo roto
> - Fuego (carbón o leña)
> 
> **Proceso**:
> 
> 1. **Forja básica**:
>     - Calienta el acero al rojo vivo
>     - Golpea con martillo/piedra pesada para dar forma de cuchilla (15-20 cm)
>     - Enfría lentamente en arena (temple)
> 2. **Afilado**:
>     - Frota contra piedra en ángulo 20-25° durante 30-60 minutos
>     - Prueba: debe cortar papel limpiamente
> 3. **Mango**:
>     - Talla un mango en madera dura
>     - Inserta la espiga del cuchillo
>     - Asegura con cordel + resina de pino derretida
> 
> **OPCIÓN B: Sílex Tallado** (Edad de Piedra)
> 
> **Materiales**:
> 
> - 1 piedra de sílex, obsidiana o cuarzo (8-12 cm)
> - 1 piedra redonda de río (martillo)
> - Cuero o madera para proteger manos
> 
> **Proceso**:
> 
> 1. Golpea el borde del sílex con piedra redonda
> 2. Cada golpe desprende lascas, formando filo
> 3. Finaliza con percusión fina (golpes pequeños)
> 4. **Filo resultante**: Más afilado que acero, pero frágil
> 
> **Vida útil**: 1-2 temporadas, luego re-afilar o reemplazar
> 
> > [!warning] ⚠️ **Seguridad** El sílex tallado es extremadamente afilado. Envuelve el lado sin filo con tela gruesa. Úsalo como última opción.

> [!example]- ✂️ **Tijeras de Podar Improvisadas** (continuación)
> 
> **OPCIÓN A: Dos Cuchillas con Bisagra**
> 
> **Materiales**:
> 
> - 2 hojas de metal afiladas (15-20 cm)
> - 1 tornillo/clavo/alambre grueso (pivote)
> - 2 mangos de madera
> - Resorte de bicicleta viejo (opcional, para apertura automática)
> 
> **Proceso**:
> 
> 1. Perfora un agujero en cada hoja (a 1/3 de la base)
> 2. Superpón las hojas y atraviesa con tornillo/clavo
> 3. Ajusta para que corten limpiamente sin trabarse
> 4. Añade mangos de madera
> 5. (Opcional) Instala resorte entre los mangos para apertura automática
> 
> **OPCIÓN B: Cuchillo con Corte en "V"**
> 
> **Materiales**:
> 
> - 1 tabla de madera dura (30×10×2 cm)
> - 1 cuchilla de metal afilada
> 
> **Proceso**:
> 
> 1. Talla una muesca en "V" profunda en la tabla (8-10 cm)
> 2. Incrusta la cuchilla en el vértice del "V"
> 3. **Uso**: Coloca el tallo en la "V", presiona hacia abajo con la cuchilla
> 
> **Vida útil**: 3-10 años (metal) | Requiere afilado cada 2-3 semanas de uso intensivo

> [!example]- ⚒️ **Horca de Cavar** (Para Papas y Raíces)
> 
> **OPCIÓN A: Metal Forjado** ⭐ RECOMENDADO
> 
> **Materiales**:
> 
> - 3-4 varillas de acero (30-40 cm cada una): barras de refuerzo, alambre grueso
> - 1 mango de madera (120-150 cm)
> - Alambre para atar
> - Fuego para forja
> 
> **Proceso**:
> 
> 1. **Forja las puntas**:
>     - Calienta los extremos de las varillas al rojo
>     - Afílalas golpeando en ángulo
>     - Curva ligeramente las puntas hacia adentro
> 2. **Ensambla**:
>     - Ata las 3-4 varillas juntas en la parte superior
>     - Inserta en una abertura en el mango
>     - Asegura con alambre y resina
>     - Separa las puntas 5-8 cm entre sí
> 3. **Refuerza**:
>     - Envuelve la unión con más alambre
>     - Aplica resina de pino caliente
> 
> **OPCIÓN B: Madera Endurecida al Fuego** (Primitivo)
> 
> **Materiales**:
> 
> - 1 rama gruesa con 3-4 bifurcaciones naturales (1.2-1.5 m)
> - Fuego de carbón
> 
> **Proceso**:
> 
> 1. Selecciona una rama con horquilla de 3-4 puntas
> 2. Corta cada punta a 30-40 cm
> 3. **Endurecimiento al fuego**:
>     - Pasa cada punta sobre brasas (NO llama) durante 5-10 minutos
>     - La madera se torna marrón oscuro y dura
>     - Deja enfriar completamente
> 4. Afila las puntas con cuchillo o piedra
> 
> **Vida útil**:
> 
> - Metal: 5-20 años
> - Madera: 1-2 temporadas (se desgasta y rompe)
> 
> > [!danger] ⚠️ **Error Fatal #3: Usar Pala en Vez de Horca** La pala **corta los tubérculos**, destruyendo 20-40% de la cosecha. La horca los levanta intactos. **NUNCA uses pala para cosechar papas.**

> [!example]- 🧤 **Guantes de Trabajo**
> 
> **OPCIÓN A: Cuero Reciclado**
> 
> **Materiales**:
> 
> - Cuero viejo: chaquetas, cinturones, asientos de auto
> - Aguja gruesa
> - Hilo resistente (cáñamo, tendón animal, alambre fino)
> 
> **Patrón Básico**:
> 
> ```
>      ┌─────┐
>      │ 🖐️  │  ← Traza tu mano con dedos separados
>      │     │     Añade 1 cm de margen
>      └─────┘
> 
> Corta 2 piezas (palma y dorso)
> Cose por los bordes
> Deja muñeca abierta
> ```
> 
> **OPCIÓN B: Tela de Capas Múltiples**
> 
> **Materiales**:
> 
> - 6-8 capas de tela gruesa (lona, mezclilla)
> - Hilo resistente
> 
> **Proceso**:
> 
> 1. Corta el mismo patrón 6-8 veces
> 2. Apila las capas y cose juntas
> 3. Refuerza las puntas de los dedos con doble costura
> 
> **Vida útil**: 1-3 temporadas
> 
> > [!tip] 💡 **Impermeabilización Casera** Frota los guantes con cera de abeja derretida o grasa animal. Los hace resistentes al agua y más duraderos.

> [!example]- 🧺 **Cestas de Cosecha**
> 
> **OPCIÓN A: Mimbre/Sauce Trenzado** ⭐ RECOMENDADO
> 
> **Materiales**:
> 
> - Ramas flexibles: sauce, mimbre, junco, vid (50-100 ramas de 60-120 cm)
> - Agua para remojar
> 
> **Proceso Básico**:
> 
> 1. **Prepara las varas**:
>     - Corta ramas de 0.5-1 cm de grosor
>     - Remoja en agua 24-48 horas (las hace flexibles)
> 2. **Base circular**:
>     - Cruza 6-8 varas gruesas formando una estrella
>     - Teje varas delgadas alrededor en espiral
>     - Diámetro: 30-40 cm
> 3. **Paredes**:
>     - Inserta varas verticales cada 5 cm en el borde de la base
>     - Teje horizontalmente entre las verticales
>     - Altura: 20-30 cm
> 4. **Asa**:
>     - Curva 2-3 varas gruesas de un lado al otro
>     - Teje alrededor del asa para reforzar
> 
> **OPCIÓN B: Madera Clavada (Más Rápida)**
> 
> **Materiales**:
> 
> - Tablones delgados (0.5-1 cm grosor)
> - Clavos o cordel
> 
> **Proceso**:
> 
> 1. Corta tablones: 4 para los lados (30×20 cm), 1 para la base (30×30 cm)
> 2. Clava o ata los lados a la base
> 3. Añade un mango de madera en la parte superior
> 
> **Capacidad**: 10-20 litros **Vida útil**: 5-10 años (mimbre) | 2-5 años (madera)
> 
> > [!tip] 💡 **Renovación de Cestas** Las cestas de mimbre pueden repararse reemplazando varas rotas. Una cesta bien cuidada puede durar décadas.

### 3.2 Sistema de Medición Sin Electricidad

> [!danger] 🔴 **CONTEXTO CRÍTICO** Sin balanzas, **no puedes medir con precisión tu rendimiento**. Sin medición, no puedes mejorar. Este sistema te da precisión suficiente para agricultura de supervivencia **usando solo recursos naturales**.

#### ⚖️ Opción A: Balanza Romana (Steelyard)

> [!example]- ⚖️ **Balanza Romana: Construcción Paso a Paso**
> 
> **Capacidad**: 0.5 - 50 kg | **Precisión**: ±5-10%
> 
> **MATERIALES**:
> 
> - 1 palo recto de madera dura (150-200 cm × 5 cm diámetro)
> - 1 cuerda resistente (cáñamo, nylon reciclado, cuero trenzado)
> - 1 gancho metálico o curva de madera
> - 1 peso móvil (piedra de 1-2 kg)
> - Cuchillo para tallar marcas
> 
> **CONSTRUCCIÓN DETALLADA**:
> 
> **PASO 1: Encontrar el Punto de Equilibrio Natural**
> 
> ```
>       ┌────────────────────────────────┐
>       │                                │
>       ▼                                ▼
>   [Extremo corto]  [FULCRO]  [Extremo largo]
>       15-20 cm        ●        180-185 cm
>                       ↑
>                   [Suspensión]
> 
> Apoya el palo sobre tu dedo índice
> Deslízalo hasta que se equilibre horizontalmente
> Marca este punto con un cuchillo (tu fulcro)
> ```
> 
> **PASO 2: Crear el Sistema de Suspensión**
> 
> 1. Talla una muesca circular profunda (1 cm) en el punto de equilibrio
> 2. Envuelve cordel firmemente alrededor (7-10 vueltas)
> 3. Crea un lazo superior (asa) para colgar
> 4. **Prueba**: Cuelga la balanza, debe quedar horizontal
> 
> **PASO 3: Instalar el Gancho de Carga (Extremo Corto)**
> 
> 1. Perfora un agujero o talla muesca profunda en el extremo corto
> 2. Inserta gancho de metal o curva de madera
> 3. Asegura con cordel envuelto + resina de pino
> 4. **Este gancho sostendrá lo que quieres pesar**
> 
> **PASO 4: Crear la Pesa Móvil**
> 
> 1. Ata una piedra de 1-2 kg con cordel (debe poder deslizarse)
> 2. Crea un lazo que rodee el brazo largo sin apretar
> 3. **Debe poder moverse libremente** pero con fricción suficiente para no caer
> 
> **PASO 5: CALIBRACIÓN (EL PASO MÁS IMPORTANTE)**
> 
> > [!warning] ⚠️ **La Precisión Depende de la Calibración**
> 
> **Pesas de Referencia con Agua (1 litro = 1 kg)**:
> 
> 4. **Calibrar 1 kg**:
>     - Llena un recipiente con exactamente 1 litro de agua
>     - Cuélgalo del gancho de carga
>     - Desliza la pesa móvil hacia el extremo largo hasta equilibrar
>     - **Marca con cuchillo**: "1 kg"
> 5. **Calibrar 2, 3, 5, 10 kg**:
>     - Repite con 2, 3, 5, 10 litros de agua
>     - Marca cada posición de equilibrio
> 6. **Interpolar Marcas Intermedias**:
>     - Entre 1 kg y 2 kg, divide la distancia en 4 partes (0.25 kg cada una)
>     - Marca 1.25 kg, 1.5 kg, 1.75 kg, 2 kg
>     - Repite para otros rangos
> 
> **VERIFICACIÓN**:
> 
> - Usa múltiples recipientes de agua para verificar
> - Si 5 recipientes de 1 litro marcan 5 kg ± 0.3 kg → **CALIBRACIÓN EXITOSA**
> 
> **USO EN EL CAMPO**:
> 
> ```
> 1. Cuelga la balanza de una rama robusta
> 2. Cuelga la cosecha del gancho
> 3. Desliza la pesa hasta equilibrar
> 4. Lee el peso en la marca más cercana
> ```
> 
> **MANTENIMIENTO**:
> 
> - Verifica calibración mensualmente
> - Protege de la humedad (deforma la madera)
> - Reemplaza el cordel si muestra desgaste
> - Re-calibra después de cualquier reparación

#### ⚖️ Opción B: Balanza de Brazos Iguales

> [!example]- ⚖️ **Balanza de Brazos Iguales: Construcción Simple**
> 
> **Capacidad**: 0.1 - 20 kg | **Precisión**: ±3-8%
> 
> **MATERIALES**:
> 
> - 1 tabla o palo recto (60-80 cm)
> - 2 recipientes iguales (cestas, cubos, bolsas)
> - 1 cuchillo afilado o piedra en forma de cuña (fulcro)
> - 1 tabla base estable
> - Set de pesas de referencia (piedras calibradas)
> 
> **CONSTRUCCIÓN**:
> 
> **PASO 1: Crear el Brazo**
> 
> ```
>    [Cesta 1]                    [Cesta 2]
>        │                            │
>        ↓                            ↓
>    ────────────────●────────────────
>                    ↑
>                [Fulcro]
>         ←─── 30 cm ───●─── 30 cm ───→
> ```
> 
> 1. Marca el centro exacto del palo/tabla (30-40 cm de cada extremo)
> 2. Talla una muesca en "V" invertida en el centro inferior
> 3. Ata cordeles en cada extremo para colgar las cestas
> 
> **PASO 2: Crear el Fulcro (Punto de Apoyo)**
> 
> 4. Coloca un cuchillo afilado (filo hacia arriba) sobre la tabla base
> 5. **Alternativa**: Usa una piedra en forma de cuña afilada
> 6. Apoya la muesca en "V" del brazo sobre el filo del cuchillo
> 7. **Debe balancearse libremente sin fricción**
> 
> **PASO 3: Calibrar las Cestas**
> 
> 8. Cuelga ambas cestas vacías
> 9. Si un lado se hunde, añade lastre pequeño al otro lado
> 10. **Las cestas vacías deben equilibrarse perfectamente**
> 
> **PASO 4: Crear Pesas de Referencia**
> 
> **Sistema de Agua Sellada**:
> 
> - Llena recipientes herméticos (botellas, vejigas) con cantidades exactas de agua
> - Sella muy bien (no debe evaporarse)
> - **Pesas estándar**: 100g, 250g, 500g, 1kg, 2kg, 5kg
> 
> **Sistema de Piedras Calibradas**:
> 
> 1. Usa las pesas de agua para calibrar piedras
> 2. Marca cada piedra con su peso
> 3. Guarda en lugar seco
> 4. **Ventaja**: Las piedras no se evaporan ni degradan
> 
> **USO**:
> 
> ```
> 1. Coloca la cosecha en una cesta
> 2. Añade pesas calibradas en la otra cesta hasta equilibrar
> 3. Suma el peso de las pesas = peso de la cosecha
> ```
> 
> **PRECISIÓN**:
> 
> - Con pesas de 100g: Puedes medir ±50-100g
> - Con pesas de 500g: ±250-500g
> 
> > [!tip] 💡 **Sistema de Pesas Fraccionarias** Crea un set completo:
> > 
> > - 1×5kg, 1×2kg, 2×1kg, 2×500g, 4×250g, 4×100g Con esto puedes medir cualquier peso de 100g a 20kg en incrementos de 100g

#### 📏 Opción C: Medición Volumétrica (Sin Balanza)

> [!info] 📦 **Cuando No Tienes NINGUNA Balanza** En situaciones extremas, puedes estimar peso por volumen. La precisión es menor (±15-25%) pero es mejor que nada.

> [!example]- 📏 **Tabla de Conversión Volumen → Peso**
> 
> **USANDO CUBO ESTÁNDAR DE 10 LITROS**:
> 
> |CULTIVO|10 LITROS =|NOTAS|
> |---|---|---|
> |**🥔 Papas**|6-7 kg|Depende del tamaño, apilamiento|
> |**🍅 Tomates**|5-6 kg|Más espacio vacío entre frutos|
> |**🥕 Zanahorias**|5-6 kg|Similar a tomates|
> |**🫘 Frijol seco**|7-8 kg|Poco espacio vacío, densas|
> |**🌽 Maíz desgranado**|7-8 kg|Granos compactos|
> |**🧅 Cebollas**|5-6 kg|Depende del tamaño|
> |**🍠 Batatas**|6-7 kg|Similar a papas|
> |**🥬 Lechugas**|2-3 kg|Mucho espacio vacío|
> |**🥒 Pepinos**|5-6 kg|Similar a tomates|
> |**Calabacín**|5-6 kg|Similar a pepinos|
> 
> **MÉTODO DE USO**:
> 
> 1. Llena tu cubo de 10 litros con la cosecha
> 2. Cuenta cuántos cubos llenas
> 3. Multiplica por el peso de la tabla
> 4. **Ejemplo**: 3 cubos de papas = 3 × 6.5 kg = **19.5 kg**
> 
> > [!warning] ⚠️ **Limitaciones**
> > 
> > - La precisión varía según cómo apiles (ajustado vs holgado)
> > - Frutos pequeños empaquetan mejor que grandes
> > - Usa este método solo cuando no tengas balanza

> [!example]- 🖐️ **Sistema de Medidas Corporales** (Última Opción)
> 
> **CALIBRA TU PROPIO CUERPO**:
> 
> |UNIDAD CORPORAL|MEDIDA TÍPICA|USO|
> |---|---|---|
> |**1 palma** (ancho de mano)|8-10 cm|Medir diámetro de frutos|
> |**1 palmo** (pulgar a meñique)|18-22 cm|Longitud de calabacines, pepinos|
> |**1 codo** (codo a punta dedos)|40-45 cm|Espaciado entre plantas|
> |**1 paso** (zancada)|70-80 cm|Medir bancales, distancias|
> |**2 manos ahuecadas**|~250 ml|Volumen de granos|
> |**1 brazada** (brazo extendido)|~90-100 cm|Medir profundidad de hoyos|
> 
> **CALIBRACIÓN INICIAL**:
> 
> 1. Mide cada unidad de tu cuerpo con una regla **UNA VEZ**
> 2. Anótalo en tu cuaderno de campo (contraportada)
> 3. Enseña estas medidas a toda la familia
> 4. **Ejemplo**: "Mi palmo = 20 cm. Calabacín óptimo = 1 palmo"
> 
> **USO EN EL CAMPO**:
> 
> - "Esta zanahoria mide 2 palmas de largo (40 cm) → lista para cosechar"
> - "Este bancal mide 12 pasos de largo (9 metros)"
> 
> > [!tip] 💡 **Estandarización Familiar** Usa siempre la misma persona para medir. Si "Juan" tiene un palmo de 22 cm, todos los registros deben usar el palmo de Juan para consistencia.

---
## ⚙️ 4.0 PROCEDIMIENTO DE EJECUCIÓN: PROTOCOLOS DE COSECHA

> [!danger] 🎯 **PRINCIPIO FUNDAMENTAL** La técnica de cosecha puede **hacer o destruir** el 50% del valor de tu cultivo:
> 
> - ✅ **Cosecha correcta**: Máxima nutrición, mínimo daño, larga vida de almacenamiento
> - ❌ **Cosecha incorrecta**: Pérdida nutricional, daño físico, pudrición rápida, propagación de enfermedades

### 4.1 CULTIVOS DE FRUTO Y HOJA

#### 🫛 A. FRIJOLES Y GUISANTES (Protocolo Ultra-Detallado)

> [!info]- 🫛 **FRIJOLES: El Cultivo de Cosecha Continua por Excelencia**
> 
> **Ventana de Cosecha**: 12-15 días después de cada floración
> 
> **IDENTIFICACIÓN DEL PUNTO ÓPTIMO**:
> 
> ```
> DEMASIADO TEMPRANO        PERFECTO ✓         DEMASIADO TARDE
>       │                      │                     │
>    Vaina fina            Vaina llena          Vaina amarilla
>   Semillas no           Color verde          Semillas visibles
>    palpables            brillante            a través
>       │                 Flexible              │
>       ▼                      ▼                 ▼
>    [🟢|  ]              [🟢|●●]              [🟡|●●●]
>                                             
> ❌ Pierdes 40%        ✅ 100% valor        ❌ Vaina dura
>    del rendimiento      nutricional          Incomible
> ```
> 
> **TÉCNICA DE COSECHA PASO A PASO**:
> 
> 1. **⏰ MOMENTO DEL DÍA**:
>     - ✅ **MEJOR**: Media mañana (rocío evaporado, no calor extremo)
>     - ⚠️ **EVITAR**: Con rocío (propaga enfermedades) o mediodía caluroso (estrés)
> 2. **🔍 INSPECCIÓN**:
>     - Busca vainas con aspecto gordo pero aún flexible
>     - Color verde brillante sin manchas amarillas
>     - Al tocar, sientes los granos pero la vaina no está tensa
> 3. **✋ SUJECIÓN**:
>     
>     ```
>     Mano NO dominante: Sujeta el tallo principal FIRMENTE
>                        (evita que la planta se mueva)
>            
>            🌱 ← Tallo
>             │
>             ├─🫛 ← Vaina a cosechar
>             │
>     Mano dominante: Pellizca la base de la vaina
>                    con pulgar + índice
>     ```
>     
> 4. **🎯 EXTRACCIÓN**:
>     - Pellizca la base de la vaina (donde se une al tallo)
>     - **Tirón corto, seco y hacia ARRIBA** (no jalón fuerte)
>     - Sentirás un "clic" cuando se separe correctamente
> 5. **✅ SEÑAL DE TÉCNICA CORRECTA**:
>     - La vaina se separa limpiamente
>     - El tallo principal NO se mueve
>     - La rama NO se dobla
> 6. **❌ SEÑAL DE TÉCNICA INCORRECTA**:
>     - El tallo principal se mueve o la planta se inclina
>     - La rama se dobla o rompe
>     - **Estás tirando demasiado fuerte** → reduce la fuerza
> 
> **FRECUENCIA DE COSECHA**:
> 
> |TEMPERATURA|FRECUENCIA|RAZÓN|
> |---|---|---|
> |**Verano (>25°C)**|Cada 2 días|Desarrollo rápido, vainas se pasan en 3-4 días|
> |**Primavera/Otoño (15-25°C)**|Cada 3-4 días|Desarrollo más lento|
> |**Clima fresco (<15°C)**|Cada 5-7 días|Desarrollo lento|
> 
> **INDICADORES DE GESTIÓN**:
> 
> ```
> ┌────────────────────────────────────────────────────┐
> │  AUTOEVALUACIÓN: ¿Estoy Cosechando Bien?          │
> ├────────────────────────────────────────────────────┤
> │                                                    │
> │  ✅ BUENA GESTIÓN:                                 │
> │     • 80-90% de vainas en punto óptimo            │
> │     • Pocas vainas pasadas (<10%)                 │
> │     • Planta sigue floreciendo activamente        │
> │     • Rendimiento: 0.3-0.5 kg por planta          │
> │                                                    │
> │  ❌ GESTIÓN DEFICIENTE:                            │
> │     • 50% o más de vainas amarillentas/duras     │
> │     • Planta dejó de florecer prematuramente      │
> │     • Rendimiento: 0.1-0.2 kg por planta          │
> │     • PÉRDIDA: 60-70% del potencial               │
> │                                                    │
> └────────────────────────────────────────────────────┘
> ```
> 
> **RENDIMIENTO ESPERADO**:
> 
> |GESTIÓN|DURACIÓN COSECHA|PESO POR PLANTA|OBSERVACIONES|
> |---|---|---|---|
> |**Excelente**|6-8 semanas|0.4-0.5 kg|Cosecha cada 2 días, sin retrasos|
> |**Buena**|5-7 semanas|0.3-0.4 kg|Cosecha cada 3 días, pocos retrasos|
> |**Regular**|4-5 semanas|0.2-0.3 kg|Cosecha irregular, algunos retrasos|
> |**Mala**|3-4 semanas|0.1-0.2 kg|Cosecha esporádica, muchas vainas pasadas|

> [!tip]- 💡 **TRUCO AVANZADO: Señales de que la Planta Necesita Cosecha URGENTE**
> 
> 1. **Vainas "colgando pesadas"**: Cuando las vainas cuelgan notablemente hacia abajo, están en su punto máximo
> 2. **Color verde OSCURO**: El verde brillante empieza a oscurecerse ligeramente
> 3. **Textura cerosa**: Al pasar el dedo, la vaina se siente ligeramente cerosa (no opaca)
> 
> **Si ves manchas amarillas en las vainas, YA ESTÁS TARDE.** Cosecharlas inmediatamente aunque estén pasadas (evita que la planta deje de producir).

#### 🥒 B. CALABACÍN Y PEPINO (Vigilancia Diaria Crítica)

> [!danger]- 🥒 **REGLA DE ORO ABSOLUTA**
> 
> ## "Si tienes dudas sobre el tamaño, YA ESTÁ PASADO"
> 
> Los calabacines y pepinos crecen **exponencialmente**:
> 
> - Día 1: 8 cm → perfecto
> - Día 2: 15 cm → perfecto
> - Día 3: 25 cm → aceptable
> - Día 4: 40 cm → **PASADO** (textura esponjosa, semillas grandes)
> - Día 5: 60 cm → **INCOMIBLE** (solo sirve para compost)

> [!example]- 🥒 **PROTOCOLO DE COSECHA: CALABACÍN**
> 
> **PUNTO ÓPTIMO**:
> 
> - **Tamaño**: 15-20 cm de largo
> - **Grosor**: Similar a tu muñeca (5-7 cm diámetro)
> - **Piel**: Brillante, sin marcas, color uniforme
> - **Prueba**: Uña penetra la piel con presión media
> 
> **TÉCNICA DE CORTE**:
> 
> ```
>           🥒 Calabacín
>            │
>            │ ← 2-3 cm de tallo
>            │    (dejar "tapón")
>     ┌──────┴──────┐
>     │   Planta    │
>     └─────────────┘
> 
> ✂️ Corta aquí (ángulo 45°)
>    NO arranques nunca
> ```
> 
> **PASO A PASO**:
> 
> 1. **Herramienta**: Cuchillo afilado (o tijeras)
>     - ❌ **NUNCA arranques con las manos** (daña la planta severamente)
> 2. **Punto de corte**:
>     - 2-3 cm del fruto (deja un "tapón" de tallo)
>     - **Razón**: Este tapón sella el fruto, previene pudrición
> 3. **Ángulo**: 45 grados
>     - **Razón**: El agua no se acumula en el corte, previene infecciones

> [!example]- 🥒 **PROTOCOLO DE COSECHA: CALABACÍN** (continuación)
> 
> 4. **Ángulo**: 45 grados (continuación)
>     
>     ```
>     CORTE CORRECTO (45°)      CORTE INCORRECTO (90°)
>          ✅                          ❌
>          /                           |
>         /                            |
>     ┌──/─┐                       ┌───┐
>     │    │                       │💧 │ ← Agua acumula
>     └────┘                       └───┘    = pudrición
>     
>     El agua escurre             El agua se queda
>     ```
>     
> 5. **Momento del día**:
>     - ✅ **MEJOR**: Mañana después de que se evapore el rocío
>     - ⚠️ **EVITAR**: Con rocío (propaga enfermedades) o lluvia
> 6. **Manejo post-corte**:
>     - Coloca en cesta suavemente (no lances)
>     - Mantén a la sombra
>     - Procesa/consume dentro de 3-7 días
> 
> **SEÑAL DE ALARMA: El Calabacín Gigante**
> 
> Si encuentras un calabacín de **40+ cm**:
> 
> ```
> ┌─────────────────────────────────────────┐
> │  ⚠️ PROTOCOLO DE EMERGENCIA:            │
> │                                         │
> │  1. ✂️ Coseche INMEDIATAMENTE           │
> │     (aunque esté pasado y no sirva)    │
> │                                         │
> │  2. ¿Por qué?                          │
> │     La planta cree que "cumplió su     │
> │     misión" y DEJA DE PRODUCIR         │
> │                                         │
> │  3. Solución:                          │
> │     Al quitarlo, la planta "reinicia"  │
> │     y produce nuevas flores            │
> │                                         │
> │  4. Destino del calabacín gigante:     │
> │     • Compost (mejor opción)           │
> │     • Alimento para animales           │
> │     • Zapallitos rellenos (si no está  │
> │       muy esponjoso)                   │
> │                                         │
> └─────────────────────────────────────────┘
> ```
> 
> **MATEMÁTICA DE LA VIGILANCIA**:
> 
> |FRECUENCIA COSECHA|RENDIMIENTO|DURACIÓN|OBSERVACIONES|
> |---|---|---|---|
> |**Diaria**|10-15 kg/m²|10-12 semanas|⭐⭐⭐⭐⭐ ÓPTIMO|
> |**Cada 2 días**|8-12 kg/m²|8-10 semanas|⭐⭐⭐⭐ BUENO|
> |**Cada 3 días**|5-8 kg/m²|6-8 semanas|⭐⭐⭐ ACEPTABLE|
> |**Semanal**|2-4 kg/m²|4-6 semanas|⭐ MALO|
> 
> **PÉRDIDA POR FALTA DE VIGILANCIA**: 50-80% del rendimiento potencial
> 
> > [!danger] ⚠️ **Error Fatal #4: "Lo dejo crecer más"** Un calabacín de 25+ cm tiene:
> > 
> > - Textura esponjosa (80% agua, 20% fibra)
> > - Semillas grandes y duras
> > - Sabor insípido
> > - **Y DETIENE la producción de la planta**
> > 
> > **Cosecha cuando esté en 15-20 cm o pierdes TODO.**

> [!example]- 🥒 **PROTOCOLO: PEPINOS**
> 
> **PUNTO ÓPTIMO**:
> 
> - **Tamaño**: 15-25 cm (según variedad)
> - **Color**: Verde oscuro uniforme (sin amarillo)
> - **Forma**: Cilíndrica, sin deformaciones
> - **Textura**: Firme, piel tersa sin arrugas
> 
> **DIFERENCIAS POR VARIEDAD**:
> 
> |TIPO|TAMAÑO ÓPTIMO|DÍAS DESDE FLORACIÓN|
> |---|---|---|
> |**Pepino de ensalada**|15-20 cm|8-10 días|
> |**Pepino para encurtir**|8-12 cm|6-8 días|
> |**Pepino armenio**|30-40 cm|12-15 días|
> 
> **TÉCNICA**: Idéntica a calabacín (corte 45° con cuchillo)
> 
> **SEÑALES DE SOBRE-MADUREZ**:
> 
> - Color verde claro o amarillento
> - Piel arrugada o manchada
> - Al cortar, semillas grandes y centro hueco
> - **Sabor**: Amargo (cucurbitacina aumenta)
> 
> > [!tip] 💡 **Truco de Sabor** Si un pepino tiene sabor amargo:
> > 
> > - Corta 2-3 cm de ambos extremos
> > - Frota los extremos entre sí en círculos (sale una espuma blanca)
> > - Enjuaga → **80% del amargor se va**

#### 🍅 C. TOMATES (Protocolo de Maduración)

> [!info]- 🍅 **TOMATES: El Cultivo de Paciencia y Observación**
> 
> Los tomates son únicos: pueden madurar **en la planta O fuera de ella**. Conocer esto te da flexibilidad estratégica.

> [!example]- 🍅 **SISTEMA DE CLASIFICACIÓN POR COLOR**
> 
> |ETAPA|DESCRIPCIÓN|COLOR|¿CUÁNDO COSECHAR?|VIDA POST-COSECHA|
> |---|---|---|---|---|
> |**1. Verde Inmaduro**|Tamaño <50% final|Verde oscuro|❌ NUNCA|No madura|
> |**2. Verde Maduro**|Tamaño completo|Blanco-verdoso|⚠️ Solo si hay helada inminente|2-4 semanas interior|
> |**3. Virando**|Primeros cambios|10-30% rosado|⚠️ Si amenaza tormenta/plaga|1-2 semanas|
> |**4. Rosado**|Medio maduro|30-60% rojo-rosado|✅ IDEAL para cosecha|7-10 días|
> |**5. Rojo Claro**|Casi maduro|60-90% rojo|✅ Para consumo próximo|5-7 días|
> |**6. Rojo Maduro**|Completamente maduro|100% rojo profundo|✅ Consumo inmediato|3-5 días|
> |**7. Sobre-Maduro**|Muy blando|Rojo oscuro, arrugado|❌ Salsa/conserva HOY|1-2 días|
> 
> ```
> PROGRESIÓN VISUAL:
> 
> 1️⃣  2️⃣  3️⃣  4️⃣  5️⃣  6️⃣  7️⃣
> 🟢  🟢  🟡  🟠  🔴  🔴  🟤
>  │   │   │   │   │   │   │
>  NO  SÍ* SÍ* SÍ✓ SÍ✓ SÍ✓ ⚠️
>      │   │   │   │   │
>      └───┴───┴───┴───┴─── VENTANA ÓPTIMA
>          (Etapas 2-6)
> 
> * Solo en emergencia
> ✓ Cosecha normal
> ⚠️ Urgente
> ```
> 
> **TÉCNICA DE COSECHA**:
> 
> 1. **Sujeción**:
>     - Sostén el tomate con **TODA la mano** (no pinces con dedos)
>     - Los tomates se magullan fácilmente
> 2. **Giro**:
>     
>     ```
>         🍅 Tomate
>          │
>          ↻ Giro suave hacia arriba
>          │
>     ─────┴─────
>       Cáliz se queda
>       en la planta ✓
>     ```
>     
>     - Gira suavemente hacia arriba y hacia ti
>     - Se debe separar limpiamente en la articulación
> 3. **✅ SEÑAL CORRECTA**:
>     - Se separa fácilmente con giro suave
>     - El cáliz (estrella verde) se queda en la planta
>     - No hay rasgadura ni fuerza
> 4. **❌ SEÑAL INCORRECTA**:
>     - Tienes que tirar con fuerza → **NO está maduro**
>     - Se rasga el tallo → Estás usando demasiada fuerza
>     - Espera 2-3 días más

> [!example]- 🍅 **MANEJO DE TOMATES VERDES: Protocolo Fin de Temporada**
> 
> **SITUACIÓN**: Se acerca la primera helada y tienes 50+ tomates verdes en la planta
> 
> **PROTOCOLO DE SALVAMENTO**:
> 
> 1. **CLASIFICACIÓN EN PLANTA**:
>     
>     ```
>     ┌─────────────────────────────────────┐
>     │  TAMAÑO Y DESTINO:                  │
>     ├─────────────────────────────────────┤
>     │                                     │
>     │  >5 cm diámetro → Maduración       │
>     │                   interior ✅       │
>     │                                     │
>     │  3-5 cm → Posible maduración       │
>     │          (50% éxito) ⚠️             │
>     │                                     │
>     │  <3 cm → Salsa verde/relish        │
>     │         (no madurarán) ❌           │
>     │                                     │
>     └─────────────────────────────────────┘
>     ```
>     
> 2. **COSECHA**:
>     - Coseche TODOS los tomates >3 cm (incluso pequeños)
>     - Use la técnica de giro (no tire)
>     - Maneje con cuidado (no golpee)
> 3. **MÉTODO DE MADURACIÓN SIN ELECTRICIDAD**: **Opción A: Papel Periódico** ⭐ RECOMENDADO
>     
>     ```
>     1. Envuelve cada tomate individualmente
>        en 2-3 hojas de periódico
>     
>     2. Coloca en caja de cartón
>        (No más de 2 capas de profundidad)
>     
>     3. Ubicación:
>        • Lugar OSCURO (la luz ralentiza maduración)
>        • FRESCO (15-20°C es ideal)
>        • SECO (humedad causa moho)
>     
>     4. Revisa cada 3-4 días:
>        • Retira los maduros
>        • Desecha los podridos INMEDIATAMENTE
>     
>     5. Tiempo de maduración:
>        Verde maduro → Rojo: 2-4 semanas
>        Virando → Rojo: 1-2 semanas
>     ```
>     
>     **Opción B: Método de la Bolsa**
>     
>     ```
>     6. Coloca 5-10 tomates en bolsa de papel
>     7. Añade 1 manzana o plátano maduro
>        (liberan etileno = gas de maduración)
>     8. Cierra la bolsa (no sellar, dejar circular aire)
>     9. Revisa cada 2-3 días
>     10. Maduración: 30-50% más rápida
>     ```
>     
>     **Opción C: Planta Completa Colgada**
>     
>     ```
>     11. Si hay MUCHOS tomates verdes,
>        arranca la planta completa (con raíces)
>     
>     12. Cuelga boca abajo en lugar fresco y oscuro
>     
>     13. Los tomates seguirán madurando lentamente
>        usando los nutrientes de la planta
>     
>     14. Cosecha conforme maduren
>     
>     15. Ventaja: Menos manipulación = menos daño
>     ```
>     
> 
> **TASA DE ÉXITO ESPERADA**:
> 
> |ETAPA INICIAL|% QUE MADURA|TIEMPO|SABOR|
> |---|---|---|---|
> |Verde maduro|90-95%|2-4 semanas|70-80% del sabor normal|
> |Virando|95-100%|1-2 semanas|90-95% del sabor normal|
> |Rosado|100%|7-10 días|100% del sabor normal|
> 
> > [!tip] 💡 **Truco de Abuela: Caja con Manzanas** Coloca los tomates verdes en una caja con 2-3 manzanas maduras. Las manzanas liberan etileno natural que acelera la maduración. Revisa cada 2 días.

> [!example]- 🍅 **RENDIMIENTO ESPERADO POR PLANTA**
> 
> |TIPO DE TOMATE|DURACIÓN COSECHA|kg POR PLANTA|MANEJO|
> |---|---|---|---|
> |**Determinado** (crece hasta X altura, produce todo junto)|4-6 semanas|4-8 kg|Ideal para conservas en cantidad|
> |**Indeterminado** (crece indefinido, produce escalonado)|10-16 semanas|8-15 kg|Ideal para cosecha continua fresca|
> |**Cherry** (frutos pequeños)|12-20 semanas|3-6 kg|Alta frecuencia, bajo peso individual|
> 
> **PLANIFICACIÓN ESTRATÉGICA**:
> 
> - **Para consumo fresco continuo**: 80% indeterminados
> - **Para conservas/salsas**: 50% determinados, 50% indeterminados
> - **Post-colapso**: 70% determinados (cosecha única más fácil de proteger/procesar)

#### 🥬 D. LECHUGAS Y HOJAS VERDES (Método de Cosecha Continua)

> [!success]- 🥬 **EL MILAGRO MULTIPLICADOR: Cosecha Continua**
> 
> Una lechuga mal gestionada produce **0.2-0.4 kg UNA VEZ**.
> 
> La misma lechuga bien gestionada produce **0.6-1.2 kg durante 8-12 semanas**.
> 
> **Multiplicador: 3-4x más producción en el mismo espacio.**

> [!example]- 🥬 **MÉTODO "CORTAR Y VOLVER A CRECER"**
> 
> **CULTIVOS APLICABLES**:
> 
> - ✅ Lechuga de hoja (no cabeza)
> - ✅ Espinaca
> - ✅ Acelga
> - ✅ Kale (col rizada)
> - ✅ Rúcula
> - ✅ Mostaza
> - ✅ Berza
> 
> **PRINCIPIO**:
> 
> ```
>         🥬 Planta de lechuga
>          │
>          │  [Punto de crecimiento]
>          ●  ← ¡NUNCA TOQUES ESTO!
>         ╱│╲
>        ╱ │ ╲
>       ╱  │  ╲
>      🍃 🍃 🍃 ← Hojas exteriores
>                 (COSECHAR ESTAS)
>     ┌───┴───┐
>     └───────┘
>       Raíces
>       (dejar intactas)
> ```
> 
> **TÉCNICA DETALLADA**:
> 
> 1. **REGLA DEL 1/3**:
>     - Nunca quites más del 33% de la masa foliar en una cosecha
>     - **Razón**: La planta necesita hojas para fotosíntesis
>     - Si quitas >50%, la planta se estresa y espiga (forma tallo floral = fin)
> 2. **SELECCIÓN DE HOJAS**:
>     
>     ```
>     ❌ NO cosechar:          ✅ SÍ cosechar:
>     
>     Centro (hojas jóvenes)   Exterior (hojas maduras)
>             │                        │
>             ▼                        ▼
>          🌱🌱🌱                    🍃🍃🍃
>           🌱🌱                      🍃🍃
>            🌱                        🍃
>                              
>     Deja estas crecer         Toma solo estas
>     ```
>     
> 3. **TÉCNICA DE CORTE**:
>     - **Opción A: Cuchillo afilado**
>         - Corta en la base del pecíolo (tallo de la hoja)
>         - Ángulo 45°
>         - Limpio y rápido
>     - **Opción B: Arranque manual**
>         - Sujeta el pecíolo en la base
>         - Tirón seco hacia abajo y afuera
>         - **No gires ni tuerzas**
> 4. **MANTÉN EL CORAZÓN INTACTO**:
>     - El punto de crecimiento central (cogollo) debe permanecer **siempre**
>     - Es de donde salen las nuevas hojas
>     - Si lo dañas, la planta muere o espiga inmediatamente
> 
> **CALENDARIO DE COSECHA**:
> 
> |SEMANA|EDAD PLANTA|ACCIÓN|HOJAS POR PLANTA|
> |---|---|---|---|
> |**3-4**|Joven|Primera cosecha ligera|2-3 hojas|
> |**5**|Establecida|Cosecha ligera|3-4 hojas|
> |**6-12**|Productiva|Cosecha regular cada 5-7 días|4-6 hojas|
> |**13+**|Madura|Monitorear espigado|3-5 hojas|
> 
> **SEÑALES DE FIN DE CICLO**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  ⚠️ LA PLANTA ESTÁ ESPIGANDO:               │
> │                                             │
> │       🌸 ← Tallo floral                     │
> │        │                                    │
> │        │   (Se alarga 20-40 cm             │
> │        │    en 2-3 días)                   │
> │       🥬                                    │
> │      /│\                                    │
> │     / │ \                                   │
> │                                             │
> │  ACCIÓN:                                    │
> │  • Coseche toda la planta HOY              │
> │  • Hojas se vuelven amargas en 48 horas    │
> │  • Reemplace con nueva siembra             │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> **FACTORES QUE CAUSAN ESPIGADO PREMATURO**:
> 
> - ☀️ Calor excesivo (>28°C)
> - 🌙 Días muy largos (verano)
> - 💧 Estrés hídrico (falta de agua)
> - 🥬 Cosecha excesiva (>50% hojas)
> 
> **COMPARATIVA: Cosecha Única vs Continua**
> 
> |MÉTODO|COSECHAS|PESO TOTAL|DURACIÓN|EFICIENCIA|
> |---|---|---|---|---|
> |**Única** (cabeza completa)|1 vez|0.2-0.4 kg|1 día|⭐⭐|
> |**Continua** (hojas exteriores)|6-10 veces|0.6-1.2 kg|6-10 semanas|⭐⭐⭐⭐⭐|
> 
> **RENDIMIENTO POR m²**:
> 
> - Cosecha única: 2.5-4 kg/m² (12-16 plantas)
> - Cosecha continua: **7-12 kg/m²** (mismas plantas)
> 
> > [!success] 🎯 **Conclusión** La cosecha continua **triplica o cuadruplica** tu producción sin necesitar más espacio ni insumos. Es puro conocimiento aplicado.

---

### 4.2 CULTIVOS DE RAÍZ (Protocolo Completo)

> [!info] 🥔 **PRINCIPIO FUNDAMENTAL DE RAÍCES** Los cultivos de raíz son tu **seguro de supervivencia**:
> 
> - Alta densidad calórica
> - Almacenamiento 4-12 meses sin refrigeración
> - Toleran cosecha retrasada mejor que frutos
> 
> **PERO**: La técnica de cosecha determina 60-80% de su vida de almacenamiento.

#### 🥔 A. PAPAS: EL CULTIVO DE SUPERVIVENCIA

> [!danger]- 🥔 **PAPAS: Las Tres Cosechas**
> 
> La papa NO es una cosecha única. Tiene **3 momentos estratégicos**:
> 
> |TIPO|CUÁNDO|SEÑALES|USO|ALMACENAMIENTO|
> |---|---|---|---|---|
> |**Papas Nuevas**|8-10 semanas|Primeras flores abren|Consumo fresco inmediato|1-2 semanas|
> |**Papas Jóvenes**|12-15 semanas|Follaje aún verde, flores marchitas|Consumo en 1 mes|3-4 semanas|
> |**Papas de Almacenamiento**|16-20 semanas|Follaje 80% seco/amarillo|Almacenamiento invernal|**4-8 meses**|
> 
> ```
> LÍNEA TEMPORAL DE LA PAPA:
> 
> Siembra    Flores    Papas     Papas      Papas
>   │          │       Nuevas   Jóvenes   Almacenamiento
>   ▼          ▼         ▼         ▼           ▼
>   0─────8─────10────12────15────16────20 semanas
>   │          │        │         │           │
>   🌱        🌸       🥔        🥔          🥔
>                    (piel      (piel      (piel
>                     frágil)    firme)     dura)
> ```

> [!example]- 🥔 **PROTOCOLO DE COSECHA PARA ALMACENAMIENTO** (El Más Importante)
> 
> **Este protocolo determina si tus papas duran 1 mes o 8 meses.**
> 
> ---
> 
> ## **FASE 1: PREPARACIÓN (7-10 días antes)**
> 
> **DÍA -10 a -7**:
> 
> 1. **DEJE DE REGAR completamente**
>     - Razón: Suelo seco = piel más dura + menos pudrición
>     - Las papas están maduras, ya no necesitan agua
> 2. **Corte el follaje a 10 cm del suelo**
>     
>     - Solo si el follaje AÚN está verde (>30%)
>     - Si ya está 80% seco, déjelo natural
>     - Use tijeras o machete
>     
>     ```
>     Antes del corte:      Después del corte:
>          🌿                     │ 10 cm
>          🌿                     ├────
>         🌿🌿                   💚💚
>        🌿🌿🌿                 🥔🥔🥔
>       ───────                ───────
>         Suelo                   Suelo
>     ```
>     
> 3. **Espere 7-10 días**
>     - Durante este tiempo, la piel se endu​rece **dentro del suelo**
>     - Este paso es CRÍTICO y NO se puede saltar
>     - **Señal de listo**: Piel no se pela al frotar con pulgar
> 
> ---
> 
> ## **FASE 2: EXCAVACIÓN (Día D)**
> 
> **CONDICIONES IDEALES**:
> 
> - ✅ Suelo SECO (no ha llovido en 2-3 días)
> - ✅ Día NUBLADO (no sol intenso ni calor)
> - ✅ Temperatura 15-20°C
> - ❌ NUNCA en lluvia o con suelo empapado
> - ❌ NUNCA en día muy caluroso (>30°C)
> 
> **HERRAMIENTAS**:
> 
> - ✅ **HORCA DE CAVAR** (obligatorio)
> - ❌ **NUNCA PALA** (corta los tubérculos)
> 
> **TÉCNICA PASO A PASO**:
> 
> ```
> VISTA SUPERIOR:
> 
>     [Follaje cortado]
>           │
>           ●  ← Centro de la planta
>          ╱│╲
>         ╱ │ ╲
>        🥔🥔🥔 ← Papas (20-30 cm bajo tierra)
>       
>      ↓                    ↓
>   25-30 cm            25-30 cm
>      ↓                    ↓
>    [Aquí]              [Aquí]
>    ⚒️                   ⚒️
>    Inserta              Inserta
>    horca                horca
> ```
> 
> **PASO 1: Posicionamiento**
> 
> - Inserta la horca a **25-30 cm** del tallo muerto
> - Si insertas más cerca, perforarás las papas
> - Si insertas más lejos, no las levantarás
> 
> **PASO 2: Profundidad**
> 
> - Clava la horca a **25-30 cm de profundidad**
> - Las papas suelen estar a 15-25 cm
> - Mejor pasarte de profundidad que quedarte corto
> 
> **PASO 3: Palanca**
> 
> - Haz palanca suavemente hacia atrás
> - El suelo se levanta y se afloja
> - **NO sacudas** la horca violentamente
> - **NO golpees** los terrones contra la horca
> 
> **PASO 4: Recolección Manual**
> 
> - Cava con las MANOS o con los dedos
> - Busca papas sueltas en el suelo removido
> - Revisa un radio de 40-50 cm alrededor de cada planta
> - **Pérdida aceptable**: <5% de papas perdidas/cortadas
> 
> **PASO 5: Sacudir NO Lavar**
> 
> - Sacude suavemente el exceso de tierra con las manos
> - Usa un cepillo suave si es necesario
> - ❌ **NUNCA LAVES LAS PAPAS**
> - **Razón**: El agua elimina la capa protectora natural
> - La tierra seca protege durante el almacenamiento
> 
> ---
> 
> ## **FASE 3: CURADO (CRÍTICO para almacenamiento)**
> 
> **Este proceso multiplica la vida de almacenamiento por 5-10x.**
> 
> **CONDICIONES IDEALES**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  🌡️ Temperatura: 13-18°C                    │
> │  💧 Humedad: 85-95%                         │
> │  🌑 Luz: OSCURIDAD TOTAL                    │
> │  💨 Ventilación: BUENA (aire circula)       │
> │  ⏱️ Duración: 10-14 días                    │
> └─────────────────────────────────────────────┘
> ```
> 
> **CONFIGURACIÓN**:
> 
> ```
> CUARTO DE CURADO (vista lateral):
> 
>  [Techo]
>     │
>     ├─ Ventana con malla (aire entra)
>     │
>     ├─ OSCURO (tapado con tela negra)
>     │
>     ├─ Estante rejilla
>     │  🥔🥔🥔🥔🥔 ← Papas en 1 capa
>     │  ║║║║║║║║
>     │
>     ├─ Estante rejilla
>     │  🥔🥔🥔🥔🥔
>     │  ║║║║║║║║
>     │
>    [Piso] (con ventilación desde abajo)
> ```
> 
> **INSTRUCCIONES**:
> 
> 1. **Extienda las papas en 1 sola capa**
>     - No apile (necesitan aire alrededor)
>     - Separación 2-3 cm entre papas
>     - Use estantes con rejilla (no superficies sólidas)
> 2. **Ubicación**:
>     - Bodega, sótano, cuarto interior fresco

> [!example]- 🥔 **PROTOCOLO DE COSECHA PARA ALMACENAMIENTO** (continuación)
> 
> 2. **Ubicación** (continuación):
>     - Bodega, sótano, cuarto interior fresco
>     - **OSCURIDAD ABSOLUTA** (la luz produce solanina = verde = tóxico)
>     - Si no hay cuarto oscuro, cubra con tela negra/cartón
> 3. **Control de Temperatura**:
>     - **Muy caliente (>20°C)**: Abre ventanas en la noche, cierra de día
>     - **Muy frío (<10°C)**: Cierra ventanas, añade botellas con agua tibia
> 4. **Control de Humedad**:
>     - **Muy seca (<70%)**: Coloca recipientes con agua en el piso
>     - **Muy húmeda (>95%)**: Aumenta ventilación
> 
> **INDICADORES SIN INSTRUMENTOS**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  SEÑALES FÍSICAS:                           │
> │                                             │
> │  Demasiado seco:                            │
> │  • Papas se arrugan ligeramente            │
> │  • Piel se siente seca al tacto            │
> │                                             │
> │  Demasiado húmedo:                         │
> │  • Condensación en paredes                 │
> │  • Papas se sienten húmedas                │
> │                                             │
> │  CORRECTO:                                 │
> │  • Papas firmes                            │
> │  • Piel seca pero no arrugada              │
> │  • Aire fresco (no huele a moho)           │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> 5. **SEÑAL DE CURADO COMPLETO** (10-14 días):
>     - **Prueba del Pulgar**: Frota la piel con tu pulgar
>     - ✅ Si la piel NO se pela → **CURADO COMPLETO**
>     - ❌ Si la piel se pela → **Necesita más tiempo**
>     - Los cortes pequeños deben estar secos y cicatrizados
> 
> ---
> 
> ## **FASE 4: CLASIFICACIÓN**
> 
> **Después del curado, clasifica TODAS las papas**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  📦 CLASE A - ALMACENAMIENTO LARGO          │
> │     (4-8 meses)                             │
> │                                             │
> │  Características:                           │
> │  ✅ Completamente intactas                  │
> │  ✅ Piel dura (no se pela)                  │
> │  ✅ Sin cortes ni magulladuras              │
> │  ✅ Tamaño mediano-grande (>5 cm)           │
> │  ✅ Sin manchas verdes                      │
> │                                             │
> │  Destino: → Bodega principal               │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  📦 CLASE B - CONSUMO EN 1-2 MESES          │
> │                                             │
> │  Características:                           │
> │  ⚠️ Pequeños cortes o rozaduras            │
> │  ⚠️ Magulladuras leves                     │
> │  ⚠️ Tamaño muy pequeño (<5 cm)             │
> │                                             │
> │  Destino: → Área separada, usar primero    │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  📦 CLASE C - CONSUMO INMEDIATO             │
> │     (Esta semana)                           │
> │                                             │
> │  Características:                           │
> │  ⚠️ Cortadas durante cosecha               │
> │  ⚠️ Magulladuras moderadas                 │
> │  ⚠️ Partes blandas (cortar)                │
> │                                             │
> │  Destino: → Cocina, procesamiento urgente   │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  🗑️ DESCARTAR                               │
> │                                             │
> │  Características:                           │
> │  ❌ Podridas (olor, textura blanda)        │
> │  ❌ >30% verde (solanina = tóxico)         │
> │  ❌ Muy dañadas                            │
> │                                             │
> │  Destino: → Compost (NO alimentar animales)│
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> > [!danger] ⚠️ **Error Fatal #5: Mezclar Clases** Una papa podrida (Clase C/Descartar) en tu almacenamiento Clase A puede infectar 20-50 papas en 2-3 semanas.
> > 
> > **Inspecciona TODAS las papas y separa estrictamente.**

> [!example]- 🥔 **DATOS DE RENDIMIENTO ESPERADO**
> 
> |DENSIDAD SIEMBRA|PLANTAS/m²|kg/m²|TUBÉRCULOS/m²|PESO/TUBÉRCULO|
> |---|---|---|---|---|
> |**Baja**|4|3-5|20-30|100-170 g|
> |**Media** ⭐ RECOMENDADO|5-6|5-7|35-50|100-140 g|
> |**Alta**|7-8|6-9|50-80|75-120 g|
> 
> **FACTORES QUE AFECTAN RENDIMIENTO**:
> 
> - 🌱 **Fertilidad del suelo**: +40-60% con compost abundante
> - 💧 **Riego constante**: +30-50% con riego regular
> - 🌞 **Sol pleno**: 6-8 horas mínimo
> - 🥔 **Calidad de semilla**: Semilla certificada vs guardada
> - 🦠 **Control de plagas**: Escarabajo puede reducir 30-50%
> 
> **CÁLCULO DE SUPERVIVENCIA**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  NECESIDAD ANUAL (1 ADULTO):                │
> │                                             │
> │  Consumo diario: 1 kg papa/día              │
> │  Consumo anual: 365 kg                      │
> │                                             │
> │  SUPERFICIE NECESARIA:                      │
> │  Rendimiento esperado: 6 kg/m²              │
> │  Sin pérdidas: 365 ÷ 6 = 61 m²              │
> │  Con pérdidas 20%: 61 × 1.25 = 76 m²        │
> │                                             │
> │  ∴ SUPERFICIE POR PERSONA: 75-80 m²         │
> │                                             │
> │  ─────────────────────────────────────────  │
> │                                             │
> │  FAMILIA DE 4 PERSONAS:                     │
> │  75 m² × 4 = 300 m² dedicados a papa        │
> │                                             │
> │  O en huerto mixto:                         │
> │  40% del huerto = papas                     │
> │  → Huerto total: 750 m²                     │
> │                                             │
> └─────────────────────────────────────────────┘
> ```

> [!tip]- 💡 **TRUCOS AVANZADOS DE PAPA**
> 
> **1. Cosecha Escalonada**:
> 
> - Planta cada 2-3 semanas (marzo-mayo)
> - Cosecha papas nuevas de las tempranas mientras las tardías maduran
> - Extiende tu temporada 3-4 meses
> 
> **2. Aporque (Hilling)**:
> 
> - Cuando las plantas tienen 20-25 cm, apila tierra alrededor del tallo
> - Cubre 10-15 cm del tallo
> - **Resultado**: +30-50% más papas (se forman en el tallo enterrado)
> - Repetir cada 2-3 semanas
> 
> **3. Test de Madurez Sin Cavar**:
> 
> - Escava suavemente con la mano al lado de 1 planta
> - Extrae 1 papa para inspeccionar la piel
> - Si está dura → toda la parcela está lista
> - Si está suave → espera 1-2 semanas más
> 
> **4. Prevención de Verdeamiento**:
> 
> - Durante el crecimiento, asegúrate de que NO haya papas expuestas
> - Si ves papas saliendo del suelo, cúbrelas con tierra
> - Las papas verdes son TÓXICAS (contienen solanina)

#### 🥕 B. ZANAHORIAS, REMOLACHAS, NABOS

> [!example]- 🥕 **PROTOCOLO DE COSECHA: RAÍCES LARGAS**
> 
> **INDICADORES DE MADUREZ**:
> 
> |CULTIVO|SEÑAL VISUAL|DIÁMETRO|DÍAS SIEMBRA|
> |---|---|---|---|
> |**🥕 Zanahoria**|Hombros 2-3 cm visibles en superficie|2-3 cm|70-80|
> |**Remolacha**|Raíz sobresale 30-50% del suelo|5-8 cm|50-70|
> |**Nabo**|Raíz visible completamente|6-10 cm|40-60|
> |**Rábano**|Parte superior roja visible|2-4 cm|25-35|
> 
> **PREPARACIÓN 24 HORAS ANTES**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  ⏱️ 24 HORAS ANTES DE COSECHAR:             │
> │                                             │
> │  RIEGUE PROFUNDAMENTE                       │
> │                                             │
> │  ¿Por qué?                                  │
> │  • El suelo blando facilita la extracción  │
> │  • Reduce raíces rotas en 60-80%           │
> │  • Menos daño = más almacenamiento         │
> │                                             │
> │  Cantidad: 2-3 cm de agua                   │
> │  (empapa 20-30 cm de profundidad)           │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> **DÍA DE COSECHA**:
> 
> **PASO 1: Afloje el Suelo**
> 
> ```
>       [Zanahoria]
>            │
>      ──────●────── Superficie
>            │
>            │  ← 10 cm
>            │
>       [Horca]
>         ⚒️
>    Inserta a 10 cm
>    de la hilera
> ```
> 
> - Inserta horca de cavar a 10 cm de la hilera
> - Profundidad: 20-25 cm (más que la raíz)
> - Haz palanca para aflojar (NO levantes)
> - Muévete a lo largo de toda la hilera
> 
> **PASO 2: Extracción Manual**
> 
> - Toma las HOJAS en la base (no las puntas)
> - Si tomas las puntas, se rompen y pierdes la zanahoria
> - Tira con firmeza pero SIN torcer
> - Movimiento: Recto hacia arriba
> 
> **PASO 3: Señales de Técnica**
> 
> ```
> ✅ CORRECTO:              ❌ INCORRECTO:
> 
>      🥕                        🥬
>      │                         │ (hojas se rompen)
>  Zanahoria sale              ═══ (raíz queda
>  completa con                    enterrada)
>  un tirón suave
> ```
> 
> **Si NO sale con tirón suave**:
> 
> - NO fuerces más
> - Afloja más el suelo con la horca
> - Intenta de nuevo
> - **Forzar rompe la raíz** → pérdida total
> 
> **PASO 4: Preparación INMEDIATA** (Crítico)
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  ⚠️ HÁGALO INMEDIATAMENTE (0-15 minutos):   │
> │                                             │
> │  CORTE LAS HOJAS                            │
> │                                             │
> │       🥬🥬🥬  ← Hojas                        │
> │        ✂️  ← Cortar 2-3 cm del hombro      │
> │       ═══                                   │
> │        🥕  ← Raíz (almacenar)               │
> │                                             │
> │  ¿Por qué es CRÍTICO?                       │
> │                                             │
> │  • Las hojas SIGUEN transpirando           │
> │  • Extraen agua de la raíz                 │
> │  • Pérdida de peso: 15-30% en 24 horas     │
> │  • La raíz se arruga y pierde calidad      │
> │                                             │
> │  Si NO puedes cortar inmediatamente:       │
> │  → Coloca en sombra y cubre con tela       │
> │     húmeda (máximo 2-3 horas)              │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> **PASO 5: Limpieza**
> 
> - ❌ **NO LAVES** con agua
> - ✅ Sacude el exceso de tierra
> - ✅ Usa cepillo suave si es necesario
> - **Razón**: La capa de tierra seca protege durante almacenamiento
> 
> **PASO 6: Clasificación**
> 
> |CLASE|CARACTERÍSTICAS|DESTINO|VIDA ÚTIL|
> |---|---|---|---|
> |**A**|Enteras, sin daños, forma regular|Almacenamiento principal|4-8 meses|
> |**B**|Bifurcadas, forma irregular, pequeños cortes|Consumo 1-2 meses|1-2 meses|
> |**C**|Rotas, cortadas, dañadas|Consumo esta semana|7-14 días|
> |**Descartar**|Podridas, muy dañadas|Compost|-|

> [!example]- 🥕 **MÉTODOS DE ALMACENAMIENTO SIN ELECTRICIDAD**
> 
> **OPCIÓN A: Bodega Subterránea con Arena** ⭐ MEJOR
> 
> ```
> CAJA DE ALMACENAMIENTO (vista lateral):
> 
>  ┌───────────────────────────────┐
>  │ Arena húmeda (5 cm)          │
>  ├───────────────────────────────┤
>  │  🥕  🥕  🥕  🥕  🥕          │ ← Capa de zanahorias
>  ├───────────────────────────────┤
>  │ Arena húmeda (3-5 cm)        │
>  ├───────────────────────────────┤
>  │  🥕  🥕  🥕  🥕  🥕          │ ← Otra capa
>  ├───────────────────────────────┤
>  │ Arena húmeda (3-5 cm)        │
>  ├───────────────────────────────┤
>  │  🥕  🥕  🥕  🥕  🥕          │
>  ├───────────────────────────────┤
>  │ Arena húmeda (5 cm)          │
>  └───────────────────────────────┘
> ```
> 
> **Proceso**:
> 
> 1. Consigue arena limpia (arena de río, construcción)
> 2. Humedece la arena ligeramente (no empapada)
> 3. Capa de 5 cm de arena en el fondo de caja de madera
> 4. Coloca zanahorias sin que se toquen entre sí
> 5. Cubre con 3-5 cm de arena
> 6. Repite hasta llenar (máximo 4-5 capas)
> 7. Tapa la caja (permite ventilación)
> 
> **Condiciones**:
> 
> - Temperatura: 0-4°C
> - Humedad: 90-95%
> - Ubicación: Bodega, sótano
> 
> **Vida útil**: 4-8 meses
> 
> **Verificación**: Revisa mensualmente, retira cualquier raíz podrida
> 
> ---
> 
> **OPCIÓN B: Clamp Exterior** (Sin bodega)
> 
> ```
> CLAMP (vista lateral):
> 
>           Tierra (15-20 cm)
>         ╱──────────────────╲
>        ╱  Paja (10-15 cm)   ╲
>       ╱  🥕🥕🥕🥕🥕🥕🥕🥕🥕  ╲
>      ╱   Arena húmeda       ╲
>     ╱    (entre raíces)      ╲
>    ╱─────────────────────────╲
>   Paja base (10 cm)
>  ═══════════════════════════════
>         Suelo drenado
> ```
> 
> **Construcción**:
> 
> 1. Elije ubicación: Terreno alto (drena agua), lado norte
> 2. Base: 10 cm de paja seca
> 3. Apila zanahorias en forma de cono (altura 60-80 cm)
> 4. Entre las zanahorias, echa arena húmeda
> 5. Cubre con 10-15 cm de paja
> 6. Cubre con 15-20 cm de tierra
> 7. Deja tubo de ventilación en la cima (atado de paja)
> 
> **Condiciones**: Temperatura 0-5°C, Humedad 85-95%
> 
> **Vida útil**: 3-6 meses
> 
> **Acceso**: Para sacar zanahorias, abre un lado, toma lo que necesites, vuelve a cerrar
> 
> ---
> 
> **OPCIÓN C: En Tierra con Mantillo** (Más Simple)
> 
> **Proceso**:
> 
> 8. Deja las zanahorias EN EL BANCAL (no coseches)
> 9. Cubre con 30-40 cm de paja, hojas secas, o mantillo
> 10. Marca la ubicación (se "pierde" bajo la nieve)
> 11. Cosecha según necesites durante el invierno
> 
> **Condiciones**:
> 
> - Solo viable si tu clima no tiene heladas severas (<-10°C)
> - Protege de ratones/topo con malla
> 
> **Vida útil**: 2-4 meses
> 
> **Ventajas**:
> 
> - Mínimo trabajo
> - Zanahorias se mantienen ultra-frescas
> 
> **Desventajas**:
> 
> - Acceso difícil si nieva mucho
> - Riesgo de plagas

> [!tip]- 💡 **TRUCOS DE ALMACENAMIENTO**
> 
> **1. Indicador de Humedad de Arena**:
> 
> - Toma un puñado de arena
> - Aprieta en tu mano
> - ✅ **Correcto**: Se forma una bola, pero se desmorona al tocarla
> - ❌ **Muy seca**: No forma bola
> - ❌ **Muy húmeda**: Gotea agua
> 
> **2. Prevención de Moho**:
> 
> - Nunca uses arena sucia o con materia orgánica
> - Si aparece moho, retira las raíces afectadas inmediatamente
> - Reemplaza la arena si está muy contaminada
> 
> **3. Método de la Caja de Cartón** (Emergencia):
> 
> - Si no tienes arena, usa aserrín seco o turba
> - No es tan efectivo pero funciona 2-3 meses
> - Humedece ligeramente el material

#### 🧄 C. AJO Y CEBOLLAS: Cultivos de Seguridad Alimentaria

> [!info] 🧄 **Por Qué Ajo y Cebolla Son CRÍTICOS**
> 
> - Almacenamiento: 6-12 meses sin refrigeración
> - Base culinaria universal
> - Propiedades antibióticas naturales
> - Conservantes naturales para otros alimentos
> - Fáciles de cultivar, alto valor por espacio

> [!example]- 🧄 **PROTOCOLO COMPLETO: AJO**
> 
> **SEÑALES DE COSECHA**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  📅 MOMENTO EXACTO DE COSECHA:              │
> │                                             │
> │  ✅ 50-70% del follaje amarillo/doblado    │
> │  ✅ Hojas inferiores secas y marrones      │
> │  ✅ Hojas superiores AÚN verdes (3-5)      │
> │  ✅ Días desde plantación: 240-270 días    │
> │                                             │
> │  VISUAL:                                    │
> │                                             │
> │      🟡🟡🟡  ← Hojas secas (50-70%)         │
> │       🟢🟢   ← Hojas verdes (3-5)          │
> │        │                                    │
> │     ═══●═══  ← Bulbo bajo tierra           │
> │      🧄🧄🧄                                 │
> │                                             │
> │  ⏰ CALENDARIO (plantado en octubre):       │
> │  → Cosechar en JUNIO-JULIO                 │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> > [!danger] ⚠️ **Errores Fatales de Timing**
> > 
> > **Cosechar DEMASIADO TEMPRANO** (follaje >70% verde):
> > 
> > - Bulbos pequeños (no llegaron a tamaño completo)
> > - Dientes no totalmente formados
> > - Piel delgada → vida útil reducida 50%
> > 
> > **Cosechar DEMASIADO TARDE** (follaje 100% seco):
> > 
> > - La envoltura exterior se abre
> > - Los dientes se separan
> > - Vida útil reducida 60-70%
> > - Mayor susceptibilidad a enfermedades

> [!example]- 🧄 **TÉCNICA DE COSECHA: AJO** (continuación)
> 
> **PASO A PASO**:
> 
> **1. NO tire de las hojas**
> 
> ```
> ❌ INCORRECTO:           ✅ CORRECTO:
> 
>     🟡                      🟡
>      │                       │
>   Tiras aquí             Dejas las hojas
>      ↓                    intactas
>     ═══                      │
>    💔🧄                     ═══
>  (Hojas se rompen,        ⚒️←
>   pierdes el bulbo)      (Usas horca)
> ```
> 
> - Las hojas se rompen fácilmente
> - El bulbo queda enterrado y se pierde
> 
> **2. Use horca de cavar**:
> 
> - Inserta a 10-15 cm del bulbo
> - Profundidad: 15-20 cm
> - Levanta el suelo suavemente
> - **No sacudas ni golpees**
> 
> **3. Extracción**:
> 
> - Con el suelo aflojado, levanta el bulbo con las manos
> - Incluye raíces y hojas intactas
> - **El ajo completo debe salir como una unidad**
> 
> **4. Sacudida suave**:
> 
> - Sacude el exceso de tierra
> - **NO laves, NO golpees contra nada**
> - Las raíces y hojas deben permanecer
> 
> ---
> 
> ## **CURADO DEL AJO: EL PROCESO MÁS CRÍTICO**
> 
> > [!danger] 🔴 **ADVERTENCIA** El curado determina si tu ajo dura 2 meses o 12 meses. **NO saltes este paso.**
> 
> **FASE 1: SECADO INICIAL (1-2 semanas)**
> 
> ```
> CONFIGURACIÓN DE SECADO:
> 
>  [Techo con sombra]
>        │
>        ├─ AIRE CIRCULA (ventilación cruzada)
>        │
>        │   🧄  🧄  🧄
>        │   │   │   │  ← Ajos colgados
>        │   │   │   │     o extendidos
>        │   │   │   │
>        │
>   [Piso] (elevado, no directo al suelo)
> 
> ✅ CONDICIONES:
> • Sombra (NO sol directo)
> • Ventilación excelente
> • Temperatura: 25-30°C
> • Protegido de lluvia
> ```
> 
> **Métodos de Colgado**:
> 
> **Opción A: Manojos**
> 
> - Ate 6-8 bulbos juntos por las hojas
> - Cuelgue de una cuerda o viga
> - Separación 15-20 cm entre manojos
> 
> **Opción B: Rejillas**
> 
> - Extienda sobre estantes con rejilla
> - 1 sola capa
> - Espacio entre bulbos para circulación
> 
> **Opción C: Atado a Escalera**
> 
> - Ate cada bulbo a los peldaños de una escalera horizontal
> - Excelente ventilación
> 
> **Progreso Esperado (1-2 semanas)**:
> 
> - Las hojas se secan progresivamente
> - Color: Verde → amarillo → marrón
> - Textura: Suave → quebradiza
> - El cuello (unión bulbo-tallo) empieza a secarse
> 
> ---
> 
> **FASE 2: CURADO COMPLETO (2-4 semanas adicionales)**
> 
> **Transición**:
> 
> - Después de las primeras 1-2 semanas, mueve a lugar más fresco
> - Temperatura: 15-20°C
> - Mantén buena ventilación
> - Oscuridad preferible (pero no crítica en esta etapa)
> 
> **SEÑALES DE FINALIZACIÓN** (3-4 semanas totales):
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  ✅ CURADO COMPLETO CUANDO:                 │
> │                                             │
> │  1. Cuello (unión bulbo-tallo):            │
> │     • Completamente seco                   │
> │     • Delgado como un lápiz                │
> │     • Se siente papeloso al tacto          │
> │                                             │
> │  2. Piel del bulbo:                        │
> │     • Papelosa y crujiente                 │
> │     • Color blanco brillante (o morado)    │
> │     • Varias capas protectoras             │
> │                                             │
> │  3. Raíces:                                │
> │     • Completamente secas                  │
> │     • Quebradizas (se rompen fácilmente)   │
> │                                             │
> │  4. Prueba física:                         │
> │     • Agita el bulbo cerca de tu oído      │
> │     • Los dientes deben sonar "sueltos"    │
> │     • (Están bien definidos y separados)   │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> ---
> 
> **FASE 3: PREPARACIÓN PARA ALMACENAMIENTO**
> 
> **Opción A: Cortar (Almacenamiento en cajas)**
> 
> ```
> 1. Corta las raíces:
>    ✂️ A 0.5-1 cm del bulbo
>    (Deja un pequeño "tocón")
> 
> 2. Corta el tallo:
>    ✂️ A 2-3 cm sobre el bulbo
>    (Deja un "cuello" corto)
> 
> Resultado:
>       2-3 cm
>        │
>    ════●════  ← Bulbo limpio
>        │
>      1 cm
> ```
> 
> **Opción B: Trenzar (Almacenamiento decorativo)**
> 
> ```
> Si dejaste el tallo completo (sin cortar):
> 
> 1. Agrupa 3 bulbos con sus tallos
> 2. Trenza los tallos como cabello
> 3. Añade más bulbos conforme trenzas
> 4. Al final, forma un lazo para colgar
>
> Resultado:
>       [Lazo para colgar]
>            │
>            ○
>           ╱│╲
>         🧄 🧄 🧄
>           ╱│╲
>         🧄 🧄 🧄
>           ╱│╲
>         🧄 🧄 🧄
>            │
>       (Trenza continúa)
> 
> Ventajas:
> • Decorativo
> • Fácil acceso
> • Ventilación excelente
> • Tradición ancestral
> ```
> 
> ---
> 
> ## **ALMACENAMIENTO FINAL**
> 
> **CONDICIONES IDEALES**:
> 
> ```
> 🌡️ Temperatura: 13-18°C (NO refrigerar)
> 💧 Humedad: 60-70% (relativamente seco)
> 🌑 Luz: OSCURIDAD (previene brotación)
> 💨 Ventilación: Buena circulación
> ```
> 
> **Métodos**:
> 
> |MÉTODO|VIDA ÚTIL|VENTAJAS|DESVENTAJAS|
> |---|---|---|---|
> |**Trenzas colgadas**|8-12 meses|Decorativo, acceso fácil|Requiere espacio vertical|
> |**Redes/mallas colgadas**|8-10 meses|Simple, ventilación|Menos estético|
> |**Cajas con ventilación**|6-10 meses|Compacto, protegido|Revisar más frecuentemente|
> |**Canastas de mimbre**|6-9 meses|Bonito, ventilación|Ocupa espacio|
> 
> **INSPECCIÓN MENSUAL**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  📅 CADA MES, REVISA:                       │
> │                                             │
> │  ❌ Bulbos BLANDOS:                         │
> │     → Retirar inmediatamente               │
> │     → Usar en cocina esta semana           │
> │                                             │
> │  ❌ Bulbos BROTANDO:                        │
> │     → Usar pronto (aún comestible)         │
> │     → O plantar (nueva cosecha!)           │
> │                                             │
> │  ❌ Moho/Olor:                              │
> │     → Descartar                            │
> │     → Inspeccionar bulbos cercanos         │
> │                                             │
> │  ✅ Bulbos FIRMES y SECOS:                  │
> │     → Dejar en almacenamiento              │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> ---
> 
> ## **RENDIMIENTO Y NECESIDADES**
> 
> **Por m²**:
> 
> - Densidad: 25-30 bulbos/m²
> - Peso promedio: 40-80 g/bulbo
> - **Rendimiento total**: 1.0-2.4 kg/m²
> 
> **Necesidad familiar**:
> 
> ```
> Familia de 4 personas:
> Consumo semanal: 6-8 dientes (1 bulbo)
> Consumo anual: 52 bulbos = 2-4 kg
> 
> Con pérdidas 20%: 62 bulbos necesarios
> 
> SUPERFICIE NECESARIA:
> • Rendimiento bajo (25 bulbos/m²): 2.5 m²
> • Rendimiento medio (30 bulbos/m²): 2.1 m²
> • Con margen de seguridad: 3-4 m²
> 
> ∴ 3-5 m² de ajo = suficiente para familia de 4
> ```
> 
> > [!success] 🎯 **Conclusión** El ajo es uno de los cultivos con **MEJOR relación espacio/valor**:
> > 
> > - Solo 3-5 m² alimentan una familia todo el año
> > - Almacenamiento fácil (sin refrigeración)
> > - Múltiples usos (culinario, medicinal, conservante)
> > - Prioridad ALTA en huerto de supervivencia

> [!example]- 🧅 **PROTOCOLO: CEBOLLAS** (Similar a Ajo)
> 
> **SEÑALES DE COSECHA**:
> 
> - Follaje doblado/caído en 50-70%
> - Cuello (unión bulbo-tallo) delgado y suave
> - Días desde siembra: 100-120 días
> 
> **TÉCNICA**: Idéntica al ajo (horca, afloje, levante)
> 
> **CURADO**:
> 
> - Más simple que ajo (2-3 semanas total)
> - Extender en lugar seco, ventilado, sombra
> - Temperatura: 25-30°C
> - Señal de listo: Cuello seco, piel papelosa
> 
> **PREPARACIÓN**:
> 
> - Corta raíces a 1 cm
> - Corta tallo a 2-3 cm (o trenza)
> - **NO quites la piel exterior**
> 
> **ALMACENAMIENTO**:
> 
> - Temperatura: 0-10°C (más frío que ajo)
> - Humedad: 65-70%
> - Vida útil: 4-8 meses (según variedad)
> 
> **Variedades por almacenamiento**:
> 
> - **Dulces** (Vidalia): 1-2 meses
> - **Amarillas**: 4-6 meses
> - **Rojas**: 3-5 meses
> - **Blancas de almacenamiento**: 6-10 meses ⭐

---

### 4.3 COSECHA DE CULTIVOS DE GRANO (Cereales)

> [!danger] 🌾 **AÑADIDO CRÍTICO** El protocolo original omitió los CEREALES. En post-colapso, **los granos son ESENCIALES**:
> 
> - Máxima densidad calórica (3,400-3,650 kcal/kg)
> - Almacenamiento: 1-5 años si se secan correctamente
> - Base de la civilización humana (trigo, maíz, arroz)
> 
> **Sin granos, la autosuficiencia es casi imposible.**

#### 🌽 A. MAÍZ (El Grano Americano)

> [!example]- 🌽 **MAÍZ: Las Dos Cosechas**
> 
> El maíz tiene dos propósitos completamente diferentes:
> 
> |TIPO|USO|COSECHA|ALMACENAMIENTO|CALORÍAS|
> |---|---|---|---|---|
> |**Maíz Fresco (Choclo)**|Consumo inmediato|20-25 días post-floración|1-3 días|860 kcal/kg|
> |**Maíz Seco (Grano)**|Almacenamiento largo|100-120 días|1-5 años|3,650 kcal/kg|
> 
> **En supervivencia, PRIORIZA EL MAÍZ SECO** (4x más calorías, almacenamiento años)

> [!example]- 🌽 **PROTOCOLO: MAÍZ FRESCO (Elote/Choclo)**
> 
> **SEÑALES DE MADUREZ**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  INSPECCIÓN DE MAZORCA:                     │
> │                                             │
> │  1. BARBA (estigmas):                       │
> │     ✅ Secos y marrones (NO verdes)         │
> │                                             │
> │  2. VAINA (hojas):                          │
> │     ✅ Color verde oscuro                   │
> │     ✅ Tacto firme al apretar               │
> │                                             │
> │  3. PRUEBA DEL GRANO:                       │
> │     • Pela ligeramente la vaina            │
> │     • Pincha un grano con la uña           │
> │     • Líquido que sale:                    │
> │       ✅ LECHOSO (blanco) = PERFECTO        │
> │       ⚠️ ACUOSO (claro) = muy temprano     │
> │       ❌ PASTOSO (grueso) = pasándose      │
> │                                             │
> │  4. DÍAS DESDE FLORACIÓN:                   │
> │     20-25 días                              │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> **TÉCNICA DE COSECHA**:
> 
> ```
>        🌽 Mazorca
>         │
>         │  ← Agarra aquí
>    ─────┴───── Planta
>    
> 1. Agarra la mazorca firmemente
> 2. Giro hacia abajo + tirón
> 3. La mazorca se separa limpiamente
> ```
> 
> **POST-COSECHA**:
> 
> - Consume dentro de 24-48 horas (conversión rápida azúcar→almidón)
> - Mantén refrigerado si es posible
> - Si no hay frío: Cocina y consume inmediatamente

> [!example]- 🌽 **PROTOCOLO: MAÍZ SECO (Grano de Almacenamiento)** ⭐ CRÍTICO
> 
> **Este es el maíz que te mantiene vivo en invierno.**
> 
> **FASE 1: MADURACIÓN EN PLANTA**
> 
> **NO coseches hasta que**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  ✅ SEÑALES DE MADUREZ COMPLETA:            │
> │                                             │
> │  1. VAINA (hojas externas):                │
> │     • Completamente seca y marrón          │
> │     • Papelosa al tacto                    │
> │                                             │
> │  2. GRANO:                                 │
> │     • Duro (la uña NO lo marca)            │
> │     • Color amarillo/blanco profundo       │
> │     • Se desprende fácilmente              │
> │                                             │
> │  3. PLANTA:                                │
> │     • Hojas secas y marrones               │
> │     • Tallo seco                           │
> │                                             │
> │  4. HUMEDAD DEL GRANO:                     │
> │     • 13-15% (prueba: al morder se parte,  │
> │       no se aplasta)                       │
> │                                             │
> │  5. DÍAS DESDE SIEMBRA:                    │
> │     • 100-120 días                         │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> **Decisión de Cosecha**:
> 
> |ESCENARIO|ACCIÓN|
> |---|---|
> |**Clima seco, sin heladas inminentes**|Dejar en planta hasta 100% seco|
> |**Amenaza de helada fuerte**|Cosechar aunque grano no esté 100% seco, secar colgado|
> |**Lluvia persistente**|Cosechar, secar bajo techo inmediatamente|
> |**Aves/plagas atacando**|Cosechar, terminar secado bajo protección|
> 
> **TÉCNICA DE COSECHA**:
> 
> **Opción A: Mazorcas Solas**
> 
> - Arranque cada mazorca (giro + tirón)
> - Ventaja: Deja el tallo para compost
> - Desventaja: Más trabajo
> 
> **Opción B: Planta Completa**
> 
> - Corte toda la planta a nivel del suelo
> - Ventaja: Más rápido, secado adicional en planta
> - Desventaja: Más volumen para almacenar
> 
> ---
> 
> **FASE 2: SECADO ADICIONAL** (CRÍTICO)
> 
> **Incluso si la mazorca parece seca, necesitas 3-6 semanas más de secado controlado.**
> 
> **Método de Colgado**:
> 
> ```
> CONFIGURACIÓN:
> 
>  [Techo protegido de lluvia]
>        │
>        │   🌽  🌽  🌽  🌽
>        │    │   │   │   │  ← Mazorcas colgadas
>        │    │   │   │   │     por las hojas
>        │    │   │   │   │
>        │   
>        │   VENTILACIÓN EXCELENTE
>        │   
>   [Piso elevado]
> 
> Condiciones:
> • Bajo techo (no lluvia)
> • Ventilación cruzada
> • Temperatura: 20-30°C
> • Protegido de roedores
> ```
> 
> **Proceso**:
> 
> 1. Si cosechaste mazorcas solas: Ate 2-3 juntas por las hojas
> 2. Cuelgue de vigas, cuerdas, o clavos
> 3. Separación: 20-30 cm entre grupos (circulación de aire)
> 4. **Duración**: 3-6 semanas
> 
> **SEÑAL DE SECADO COMPLETO**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  ✅ LISTO CUANDO:                           │
> │                                             │
> │  1. Grano EXTREMADAMENTE duro               │
> │     • No se abolla con la uña              │
> │     • Al morder, se PARTE limpiamente      │
> │     • No se aplasta                        │
> │                                             │
> │  2. Grano se DESPRENDE fácilmente           │
> │     • Al frotar, se separa sin esfuerzo    │
> │                                             │
> │  3. Humedad del grano: 10-13%              │
> │     (prueba: grano crujiente al morder)    │
> │                                             │
> │  4. Vaina completamente quebradiza          │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> ---
> 
> **FASE 3: DESGRANADO** (Separación del grano)
> 
> **Sin Herramientas Modernas**:
> 
> **Método A: Mazorca contra Mazorca** ⭐ RECOMENDADO
> 
> ```
> 1. Toma 2 mazorcas secas
> 2. Frota una contra la otra sobre un recipiente
> 3. Los granos caen fácilmente
> 4. Rendimiento: 5-8 mazorcas/minuto
> ```
> 
> **Método B: Golpeo Manual**
> 
> ```
> 1. Coloca la mazorca en un saco de tela gruesa
> 2. Golpea con un palo sobre superficie dura
> 3. Los granos se separan
> 4. Vacía en recipiente, separa cascarillas
> ```
> 
> **Método C: Golpe contra Borde**
> 
> ```
> 1. Sostén la mazorca verticalmente
> 2. Golpea contra el borde de un cubo
> 3. Gira la mazorca y repite
> 4. Los granos saltan al cubo
> ```
> 
> **Método D: Desgranador Manual (Herramienta)**
> 
> ```
> Construcción:
> 
> 1. Tabla de madera con agujero circular
>    (diámetro ligeramente < mazorca)
> 
> 2. Empuja la mazorca a través del agujero
> 
> 3. Los granos se desprenden al forzar
> 
>     [Mazorca]
>        │
>        ↓
>    ┌───○───┐  ← Agujero
>    │       │
>    └───────┘
>        │
>        ↓
>     🌽🌽🌽  ← Granos caen
> ```
> 
> **Rendimiento de Desgranado**:
> 
> - Manual (persona experimentada): 10-15 kg/hora
> - Principiante: 5-8 kg/hora
> 
> ---
> 
> **FASE 4: LIMPIEZA (Aventado)**
> 
> **Objetivo**: Separar granos de cascarillas y basura
> 
> **Técnica Ancestral del Aventado**:
> 
> ```
> 1. Espera un día con brisa suave (5-15 km/h)
> 
> 2. Coloca una lona en el suelo
> 
> 3. Llena un recipiente con granos + cascarillas
> 
> 4. Desde altura de 1.5-2 metros, VIERTE lentamente
> 
> 5. La brisa lleva las cascarillas ligeras
>    Los granos pesados caen directo a la lona
> 
>         [Recipiente]
>              │
>              ↓ Granos + cascarilla
>           🌬️ Viento →
>              ↓
>         🌽🌽🌽 (granos caen)
>       ═══════════
>          [Lona]
> ```
> 
> **Sin Viento**:
> 
> - Usa un ventilador manual (abanico grande)
> - O sopla suavemente mientras viertes
> - Menos eficiente pero funciona
> 
> ---
> 
> **FASE 5: ALMACENAMIENTO FINAL**
> 
> **CONDICIONES CRÍTICAS**:
> 
> ```
> 🌡️ Temperatura: 10-15°C (fresco)
> 💧 Humedad: <14% EN EL GRANO (crucial)
> 🐀 Protección: A prueba de roedores
> 🌑 Luz: Oscuridad (previene degradación)
> 💨 Ventilación: Moderada (no sellado hermético)
> ```
> 
> **Contenedores**:
> 
> |OPCIÓN|VIDA ÚTIL|VENTAJAS|DESVENTAJAS|
> |---|---|---|---|
> |**Bidones metálicos**|3-5 años|Roedores no entran|Puede condensar humedad|
> |**Tinajas de cerámica**|2-4 años|Tradicional, respira|Frágil|
> |**Sacos de tela (en bodega)**|1-2 años|Económico|Vulnerable a plagas|
> |**Cajas de madera (con tapa)**|2-3 años|Fácil construcción|Ratones pueden roer|
> 
> **Protección contra Plagas**:
> 
> - Añade hojas de laurel entre los granos (repelente natural)
> - Capa de ceniza en el fondo (absorbe humedad, repele insectos)
> - Inspección mensual obligatoria
> 
> **Señales de Problema**:
> 
> ```
> ❌ Moho visible → Grano muy húmedo, secar inmediatamente
> ❌ Olor rancio → Degradación, consumir pronto
> ❌ Gorgojos/insectos → Infestation, trata o descarta
> ❌ Granos blandos → Humedad entró, re-secar
> ```
> 
> ---
> 
> ## **RENDIMIENTO Y NECESIDADES**
> 
> **Por m²**:
> 
> - Plantas por m²: 4-6 (plantación en bloques densos)
> - Mazorcas por planta: 1-2
> - Peso grano seco por mazorca: 100-150 g
> - **Rendimiento total**: 0.4-0.9 kg/m² (grano seco)
> - **Rendimiento realista promedio**: 0.5-0.7 kg/m²
> 
> **Cálculo de Autosuficiencia**:
> 
> ```
> Familia de 4:
> Consumo deseado: 500 g maíz/día = 182.5 kg/año
> 
> Rendimiento: 0.6 kg/m² (promedio)
> 
> Superficie necesaria: 182.5 ÷ 0.6 = 304 m²
> 
> Con pérdidas 20%: 304 × 1.25 = 380 m²
> 
> ∴ NECESITAS ~400 m² de maíz para autosuficiencia
> ```
> 
> **En Modelo Mixto**:
> 
> - 30% del huerto = maíz
> - Para 400 m² de maíz → Huerto total: 1,333 m²

> [!tip]- 💡 **TRUCOS CRÍTICOS DE MAÍZ**
> 
> **1. Plantación en Bloques (NO Hileras)**
> 
> ```
> ❌ HILERA (mala polinización):
> 
> 🌽 🌽 🌽 🌽 🌽 🌽
> 
> Polinización por viento: 40-60%
> → 20-40% de mazorcas vacías o parciales
> 
> ✅ BLOQUE (buena polinización):
> 
> 🌽 🌽 🌽 🌽
> 🌽 🌽 🌽 🌽
> 🌽 🌽 🌽 🌽
> 🌽 🌽 🌽 🌽
> 
> Polinización: 90-95%
> → <5% mazorcas vacías
> ```
> 
> - **Mínimo**: Bloque de 4×4 (16 plantas)
> - **Ideal**: 6×6 o más grande
> 
> **2. Prueba de Humedad Sin Instrumentos**:
> 
> ```
> Muerde un grano seco:
> 
> ✅ Se PARTE limpio → Listo (10-13% humedad)
> ❌ Se APLASTA → Necesita más secado (>15%)
> ⚠️ Se DESMORONA → Muy seco (<8%, riesgo de romperse)
> ```
> 
> **3. Selección de Semillas**:
> 
> - Durante la cosecha, MARCA las 10-20 mejores plantas:
>     - Primera en madurar
>     - Mazorcas más grandes
>     - Resistió plagas/enfermedades
> - Guarda esas mazorcas COMPLETAS para semilla
> - **No desgranes** hasta la próxima siembra
> - Almacenamiento: Colgadas, frescas, secas

#### 🫘 B. FRIJOLES/LEGUMBRES PARA GRANO SECO

> [!info] 🫘 **FRIJOLES SECOS: Proteína de Supervivencia**
> 
> - Proteína completa (con maíz): 21.3 g/100g
> - Almacenamiento: 2-5 años
> - Fijan nitrógeno en el suelo (mejoran fertilidad)
> - Calorías: 3,410 kcal/kg
> 
> **En modelo de supervivencia: 20% de tu superficie debe ser legumbres secas.**

> [!example]- 🫘 **SEÑALES DE MADUREZ**
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  ✅ COSECHA CUANDO:                         │
> │                                             │
> │  1. VAINAS:                                │
> │     • 90-95% completamente secas           │
> │     • Color marrón/beige                   │
> │     • Papelosas y quebradizas              │
> │                                             │
> │  2. SEMILLAS DENTRO:                       │
> │     • Duras al presionar                   │
> │     • Al agitar la vaina, SUENAN           │
> │       (semillas sueltas dentro)            │
> │                                             │
> │  3. PLANTA:                                │
> │     • Hojas amarillas o caídas             │
> │     • Tallo seco y quebradizo              │
> │                                             │
> │  4. DÍAS DESDE SIEMBRA:                    │
> │     • 90-110 días (según variedad)         │
> │                                             │
> │  VISUAL:                                   │
> │                                             │
> │      🟤🟤🟤  ← Vainas secas                 │
> │       ╱│╲                                  │
> │      ╱ │ ╲   ← Hojas caídas               │
> │     ────┴────                              │
> │        Raíz                                │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> **Timing Crítico**:
> 
> - ⏰ **NO esperes al 100% seco** si amenaza lluvia
> - Mejor: Cosechar al 90% y terminar secado bajo techo
> - La lluvia en vainas secas causa moho/germinación = pérdida total

> [!example]- 🫘 **TÉCNICA DE COSECHA**
> 
> **PASO 1: Arranque de Plantas Completas**
> 
> ```
> NO cortes las vainas individualmente
> (demasiado trabajo)
> 
> ✅ Arranca la PLANTA COMPLETA:
> 
>        🟤🟤🟤  ← Vainas
>         ╱│╲
>        ╱ │ ╲
>       ────●────  ← Agarra aquí
>           │
>          Raíz
> 
> 1. Agarra la base del tallo
> 2. Tirón firme hacia arriba
> 3. La planta sale con raíces
> 4. Sacude el exceso de tierra
> ```
> 
> **Condiciones Ideales**:
> 
> - Día seco (sin rocío ni lluvia)
> - Mañana o tarde (no calor extremo)
> 
> **PASO 2: Formación de Manojos**
> 
> ```
> 1. Agrupa 10-15 plantas
> 2. Ata por los tallos con cordel
> 3. Crea manojos manejables (3-5 kg cada uno)
> 
>       🟤🟤🟤🟤🟤
>        ╲ │ │ │ ╱
>         ╲│ │ │╱
>          ═════  ← Atado
>           │││
>         Tallos
> ```
> 
> ---
> 
> **FASE 2: SECADO FINAL** (2-4 semanas)
> 
> **Método de Colgado** ⭐ RECOMENDADO
> 
> ```
> CONFIGURACIÓN:
> 
>  [Techo protegido]
>        │
>        │  🟤  🟤  🟤  🟤  🟤
>        │   │   │   │   │   │  ← Manojos colgados
>        │  🫘  🫘  🫘  🫘  🫘     boca abajo
>        │
>        │  VENTILACIÓN EXCELENTE
>        │
>   [Lona en el piso] ← Atrapa semillas que caen
> ```
> 
> **Ubicación**:
> 
> - Bajo techo (garaje, granero, cobertizo)
> - Ventilación cruzada obligatoria
> - Protegido de lluvia y humedad
> - Temperatura: 20-30°C
> 
> **Duración**: 2-4 semanas
> 
> **SEÑAL DE SECADO COMPLETO**:
> 
> ```
> ✅ Vainas tan secas que se rompen al tocar
> ✅ Semillas extremadamente duras
> ✅ Al agitar, las semillas suenan claramente
> ✅ Humedad del grano: 10-14%
> ```
> 
> ---
> 
> **FASE 3: TRILLA** (Separación del Grano)
> 
> **Sin Máquinas Modernas**:
> 
> **Método A: Golpeo en Saco** ⭐ SIMPLE Y EFECTIVO
> 
> ```
> 1. Mete los manojos secos en un saco de tela gruesa
> 
> 2. Cierra el saco firmemente
> 
> 3. Colócalo sobre superficie dura (piso de cemento, tabla)
> 
> 4. Golpea con un palo/vara durante 5-10 minutos
>    (Las vainas se rompen, las semillas se liberan)
> 
> 5. Abre el saco y vacía en recipiente grande
> 
> 6. Separa manualmente los restos de vainas grandes
> ```
> 
> **Método B: Pisoteo** (Para cantidades grandes)
> 
> ```
> 1. Extiende una lona grande
> 
> 2. Coloca los manojos secos encima (1 capa)
> 
> 3. Cubre con otra lona
> 
> 4. PISOTEA sobre las vainas durante 10-15 minutos
>    • Usa botas
>    • Camina/salta repetidamente
>    • Las vainas se rompen bajo el peso
> 
> 5. Retira la lona superior
> 
> 6. Recoge los frijoles
> 
> 7. Repite con siguiente lote
> ```
> 
> **Rendimiento de Trilla**:
> 
> - Método de saco: 5-8 kg/hora
> - Método de pisoteo: 10-15 kg/hora (más rápido pero más trabajo físico)
> 
> ---
> 
> **FASE 4: AVENTADO** (Limpieza)
> 
> **Objetivo**: Separar frijoles de cascarillas y restos de vainas
> 
> ```
> TÉCNICA TRADICIONAL:
> 
> 1. Día con brisa suave
> 
> 2. Lona extendida en el suelo
> 
> 3. Desde altura de 1.5-2 m, VIERTE los frijoles + basura
> 
> 4. El viento lleva las cascarillas ligeras
>    Los frijoles pesados caen a la lona
> 
>         [Recipiente]
>              │
>              ↓ Frijoles + cascarilla
>           🌬️ Viento →  (cascarilla vuela)
>              ↓
>         🫘🫘🫘 (frijoles caen)
>       ═══════════
>          [Lona]
> 
> 5. Repite 2-3 veces hasta que queden solo frijoles limpios
> ```
> 
> **Alternativa sin Viento**:
> 
> - Usa un ventilador manual grande
> - Sopla mientras viertes (menos eficiente)
> - Limpieza manual final: Pasa los frijoles por un tamiz
> 
> ---
> 
> **FASE 5: CLASIFICACIÓN Y ALMACENAMIENTO**
> 
> **Clasificación Manual**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  CLASIFICA TUS FRIJOLES:                    │
> │                                             │
> │  ✅ CLASE A (Almacenamiento largo):         │
> │     • Frijoles enteros, sin daño            │
> │     • Tamaño uniforme                       │
> │     • Sin manchas ni decoloración           │
> │     → Contenedor principal                  │
> │                                             │
> │  ⚠️ CLASE B (Consumo próximo):             │
> │     • Frijoles rotos/partidos               │
> │     • Manchas leves                         │
> │     • Tamaño irregular                      │
> │     → Usar primero (6-12 meses)             │
> │                                             │
> │  🌱 SEMILLA (Próxima siembra):              │
> │     • Los más grandes y perfectos           │
> │     • De las mejores plantas                │
> │     • 10-15% de tu cosecha                  │
> │     → Almacenamiento especial               │
> │                                             │
> │  ❌ DESCARTAR:                               │
> │     • Frijoles con agujeros (gorgojos)      │
> │     • Mohosos o podridos                    │
> │     • Deformes o arrugados                  │
> │     → Compost                               │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> **TRATAMIENTO PRE-ALMACENAMIENTO** (Opcional pero recomendado)
> 
> **Congelación (si disponible)**:
> 
> - Congela los frijoles 48-72 horas
> - Mata cualquier huevo de gorgojo
> - Luego almacena normalmente
> 
> **Secado Solar Adicional**:
> 
> - Extiende en bandejas al sol 2-3 días
> - Reduce humedad final a <10%
> - Mejora conservación
> 
> **ALMACENAMIENTO FINAL**:
> 
> **Condiciones Ideales**:
> 
> ```
> 🌡️ Temperatura: 10-15°C
> 💧 Humedad del grano: <14%
> 🐀 Protección: Hermético (contra insectos)
> 🌑 Luz: Oscuridad
> ```
> 
> **Contenedores**:
> 
> |TIPO|VIDA ÚTIL|MÉTODO|
> |---|---|---|
> |**Frascos de vidrio herméticos**|3-5 años|Llena hasta el tope, tapa hermética|
> |**Bidones metálicos**|3-5 años|Con tapa sellada, capa de ceniza en fondo|
> |**Tinajas de cerámica**|2-4 años|Con tapa, lugar fresco|
> |**Sacos de tela (en bodega)**|1-2 años|Cuelga del techo (anti-roedores)|
> 
> **Protección Natural contra Gorgojos**:
> 
> ```
> Añade a los frijoles almacenados:
> 
> • 2-3 dientes de ajo (repelente)
> • Hojas de laurel (1 cada 2 kg)
> • Capa de ceniza (2 cm en el fondo)
> • Granos de pimienta negra
> 
> Inspección: Cada 2-3 meses
> ```
> 
> ---
> 
> ## **RENDIMIENTO Y NECESIDADES**
> 
> **Por m²**:
> 
> - Plantas por m²: 9-12 (frijol arbusto) o 4-6 (frijol trepador)
> - Rendimiento: **0.4-0.7 kg/m²** (grano seco)
> - Promedio realista: 0.5 kg/m²
> 
> **Cálculo Familiar**:
> 
> ```
> Familia de 4:
> Consumo recomendado: 50-70 kg frijoles secos/año
> (140-190 g/día → 1 comida con frijoles/día)
> 
> Rendimiento promedio: 0.5 kg/m²
> 
> Superficie necesaria: 60 kg ÷ 0.5 = 120 m²
> 
> Con pérdidas 20%: 120 × 1.25 = 150 m²
> 
> ∴ NECESITAS ~150 m² de frijoles secos
> ```
> 
> **Combinación Sinérgica**:
> 
> ```
> MODELO "TRES HERMANAS" (Ancestral):
> 
> 🌽 MAÍZ (60% superficie)
>  │
>  │  🫘 FRIJOL TREPADOR (20%)
>  │   │ (crece en el tallo del maíz)
>  │   │
> 🎃 CALABAZA (20%)
>    (cubre el suelo, retiene humedad)
> 
> Ventajas:
> • Maíz = soporte natural para frijol
> • Frijol = fija nitrógeno (fertiliza maíz)
> • Calabaza = suprime malezas
> • Proteína completa (maíz + frijol)
> • Máxima eficiencia de espacio
> ```

> [!tip]- 💡 **TRUCOS DE FRIJOLES SECOS**
> 
> **1. Test de Dureza (Secado Suficiente)**:
> 
> ```
> Muerde un frijol seco:
> 
> ✅ Se PARTE con dificultad → Perfecto (10-12% humedad)
> ❌ Se APLASTA un poco → Necesita más secado (>14%)
> 🦷 Te DUELE el diente → Muy seco (<8%, pero OK)
> ```
> 
> **2. Prevención de Gorgojos**:
> 
> - El gorgojo pone huevos en el campo (antes de cosechar)
> - **Congelación 72h mata los huevos** (si tienes congelador)
> - Sin congelador: Consumir en primer año
> 
> **3. Frijoles Dañados = Harina**:
> 
> - Los frijoles rotos/partidos (Clase B) se conservan peor
> - **Solución**: Muele en harina de frijol
> - Usa mortero/piedras de moler
> - Almacenamiento: 6-12 meses
> - Uso: Pan, tortillas, espesante

---

## 🔬 5.0 SISTEMA DE MEDICIÓN Y REGISTRO

> [!quote] 💭 **Principio Fundamental** _"Lo que no se mide, no se puede mejorar. En supervivencia, la mejora continua es la diferencia entre subsistir y prosperar."_

### 5.1 REGISTRO DIARIO DE COSECHA

> [!example]- 📝 **PLANTILLA SIMPLIFICADA** (Papel y Lápiz)
> 
> ```
> ╔═══════════════════════════════════════════════╗
> ║  REGISTRO DIARIO DE COSECHA                  ║
> ║  TEMPORADA: _______  AÑO: _______            ║
> ╠═══════════════════════════════════════════════╣
> ║                                               ║
> ║  FECHA: ___/___/___    DÍA DE LA SEMANA: ___ ║
> ║  CLIMA: ☀️ ⛅ ☁️ 🌧️ (rodea uno)            ║
> ║                                               ║
> ╟───────────────────────────────────────────────╢
> ║  CULTIVO    │  CANTIDAD  │  NOTAS            ║
> ╟─────────────┼────────────┼───────────────────╢
> ║             │            │                   ║
> ║  _________  │  ____ kg   │  _______________  ║
> ║             │            │                   ║
> ╟─────────────┼────────────┼───────────────────╢
> ║             │            │                   ║
> ║  _________  │  ____ kg   │  _______________  ║
> ║             │            │                   ║
> ╟─────────────┼────────────┼───────────────────╢
> ║             │            │                   ║
> ║  _________  │  ____ kg   │  _______________  ║
> ║             │            │                   ║
> ╟─────────────┼────────────┼───────────────────╢
> ║                                               ║
> ║  TOTAL DEL DÍA: ________ kg                  ║
> ║                                               ║
> ║  OBSERVACIONES GENERALES:                     ║
> ║  ________________________________________     ║
> ║  ________________________________________     ║
> ║                                               ║
> ╚═══════════════════════════════════════════════╝
> ```
> 
> **EJEMPLO COMPLETADO**:
> 
> ```
> ╔═══════════════════════════════════════════════╗
> ║  REGISTRO DIARIO DE COSECHA                  ║
> ║  TEMPORADA: Verano  AÑO: 2025                ║
> ╠═══════════════════════════════════════════════╣
> ║                                               ║
> ║  FECHA: 15/Julio/2025   DÍA: Martes          ║
> ║  CLIMA: ☀️ (soleado, calor)                  ║
> ║                                               ║
> ╟───────────────────────────────────────────────╢
> ║  CULTIVO    │  CANTIDAD  │  NOTAS            ║
> ╟─────────────┼────────────┼───────────────────╢
> ║  Tomate     │  2.3 kg    │  Primera gran     ║
> ║             │            │  cosecha. Rojos.  ║
> ╟─────────────┼────────────┼───────────────────╢
> ║  Frijol     │  0.8 kg    │  Cosecha          ║
> ║  verde      │            │  continua normal  ║
> ╟─────────────┼────────────┼───────────────────╢
> ║  Calabacín  │  1.5 kg    │  5 unidades.      ║
> ║             │            │  Tamaño perfecto  ║
> ╟─────────────┼────────────┼───────────────────╢
> ║                                               ║
> ║  TOTAL DEL DÍA: 4.6 kg                       ║
> ║                                               ║
> ║  OBSERVACIONES:                               ║
> ║  Encontré 2 calabacines pasados (40 cm),     ║
> ║  los retiré. Revisar mañana temprano.        ║
> ║                                               ║
> ╚═══════════════════════════════════════════════╝
> ```

> [!tip]- 💡 **CONSEJOS DE REGISTRO DIARIO**
> 
> **¿Cuándo Registrar?**
> 
> - ✅ INMEDIATAMENTE después de pesar
> - NO esperes al final del día (olvidarás detalles)
> 
> **¿Qué Incluir en Notas?**
> 
> - Problemas observados (plagas, enfermedades)
> - Clima inusual (helada, tormenta, calor extremo)
> - Cambios en técnica aplicados
> - Primera/última cosecha de temporada
> 
> **¿Dónde Guardar el Cuaderno?**
> 
> - Caja impermeable cerca del área de pesaje
> - **NUNCA lo dejes en el campo** (se moja/pierde)
> - Copia de seguridad mensual en segundo cuaderno

### 5.2 REGISTRO SEMANAL CONSOLIDADO

> [!success] 📊 **REDUCIR LA FATIGA DE REGISTRO**
> 
> El registro diario es ideal, pero en supervivencia puede ser exhaustivo. El registro semanal es un balance entre precisión y practicidad.

> [!example]- 📅 **PLANTILLA SEMANAL**
> 
> ```
> ╔═══════════════════════════════════════════════════════════╗
> ║       REGISTRO SEMANAL DE COSECHA                        ║
> ║  SEMANA: ___  MES: ________  AÑO: _____                  ║
> ╠═══════════════════════════════════════════════════════════╣
> ║                                                           ║
> ║  CULTIVO    │ LUN │ MAR │ MIÉ │ JUE │ VIE │ SÁB │ DOM  ║
> ╟─────────────┼─────┼─────┼─────┼─────┼─────┼─────┼──────╢
> ║             │     │     │     │     │     │     │      ║
> ║  _________  │ ___ │ ___ │ ___ │ ___ │ ___ │ ___ │ ___  ║
> ║             │     │     │     │     │     │     │      ║
> ╟─────────────┼─────┼─────┼─────┼─────┼─────┼─────┼──────╢
> ║             │     │     │     │     │     │     │      ║
> ║  _________  │ ___ │ ___ │ ___ │ ___ │ ___ │ ___ │ ___  ║
> ║             │     │     │     │     │     │     │      ║
> ╟─────────────┼─────┼─────┼─────┼─────┼─────┼─────┼──────╢
> ║             │     │     │     │     │     │     │      ║
> ║  TOTAL DÍA  │ ___ │ ___ │ ___ │ ___ │ ___ │ ___ │ ___  ║
> ║             │     │     │     │     │     │     │      ║
> ╟─────────────┴─────┴─────┴─────┴─────┴─────┴─────┴──────╢
> ║                                                           ║
> ║  TOTAL SEMANAL: __________ kg                            ║
> ║                                                           ║
> ║  OBSERVACIONES DE LA SEMANA:                             ║
> ║  _______________________________________________________  ║
> ║  _______________________________________________________  ║
> ║                                                           ║
> ╚═══════════════════════════════════════════════════════════╝
> ```
> 
> **EJEMPLO COMPLETADO**:
> 
> ```
> ╔═══════════════════════════════════════════════════════════╗
> ║       REGISTRO SEMANAL DE COSECHA                        ║
> ║  SEMANA: 3  MES: Julio  AÑO: 2025                        ║
> ╠═══════════════════════════════════════════════════════════╣
> ║                                                           ║
> ║  CULTIVO    │ LUN │ MAR │ MIÉ │ JUE │ VIE │ SÁB │ DOM  ║
> ╟─────────────┼─────┼─────┼─────┼─────┼─────┼─────┼──────╢
> ║  Tomate     │ 2.3 │ 1.8 │ 2.5 │ 1.9 │ 3.1 │ 2.7 │ 3.4  ║
> ╟─────────────┼─────┼─────┼─────┼─────┼─────┼─────┼──────╢
> ║  Frijol     │ 0.8 │  -  │ 1.2 │  -  │ 1.1 │ 0.9 │  -   ║
> ╟─────────────┼─────┼─────┼─────┼─────┼─────┼─────┼──────╢
> ║  Calabacín  │ 1.5 │ 2.1 │ 1.8 │ 2.3 │ 1.7 │ 1.9 │ 2.2  ║
> ╟─────────────┼─────┼─────┼─────┼─────┼─────┼─────┼──────╢
> ║  Lechuga    │ 0.4 │ 0.5 │ 0.6 │ 0.5 │ 0.7 │ 0.6 │ 0.5  ║
> ╟─────────────┼─────┼─────┼─────┼─────┼─────┼─────┼──────╢
> ║             │     │     │     │     │     │     │      ║
> ║  TOTAL DÍA  │ 5.0 │ 4.4 │ 6.1 │ 4.7 │ 6.6 │ 6.1 │ 6.1  ║
> ║             │     │     │     │     │     │     │      ║
> ╟─────────────┴─────┴─────┴─────┴─────┴─────┴─────┴──────╢
> ║                                                           ║
> ║  TOTAL SEMANAL: 39.0 kg                                  ║
> ║                                                           ║
> ║  OBSERVACIONES:                                          ║
> ║  Tomates aumentando producción. Frijoles: cosecha cada  ║
> ║  2-3 días suficiente. Calabacín necesita revisión        ║
> ║  DIARIA (varios se pasaron jueves). Lechuga: buena      ║
> ║  cosecha continua, sin espigado aún.                     ║
> ║                                                           ║
> ╚═══════════════════════════════════════════════════════════╝
> ```

### 5.3 REGISTRO DE RENDIMIENTO POR BANCAL (Anual)

> [!example]- 🗺️ **ANÁLISIS DE RENDIMIENTO POR BANCAL**
> 
> **Objetivo**: Identificar qué bancales producen más y por qué.
> 
> ```
> ╔═══════════════════════════════════════════════════════════╗
> ║  ANÁLISIS DE RENDIMIENTO POR BANCAL - AÑO: ____          ║
> ╠═══════════════════════════════════════════════════════════╣
> ║                                                           ║
> ║ BANCAL │ CULTIVO   │ SUP. │ REND.  │ kg/m² │ kcal/m²    ║
> ║        │           │ (m²) │ TOTAL  │       │            ║
> ╟────────┼───────────┼──────┼────────┼───────┼────────────╢
> ║        │           │      │        │       │            ║
> ║  ___   │  ______   │ ____ │ ____ kg│ _____ │ ______     ║
> ║        │           │      │        │       │            ║
> ╟────────┼───────────┼──────┼────────┼───────┼────────────╢
> ║        │           │      │        │       │            ║
> ║  TOTALES:          │ ____ │ ____ kg│  AVG: │ TOTAL:     ║
> ║                    │      │        │ _____ │ ______     ║
> ╟────────────────────┴──────┴────────┴───────┴────────────╢
> ║                                                           ║
> ║  NOTAS DE ANÁLISIS:                                      ║
> ║  _______________________________________________________  ║
> ║  _______________________________________________________  ║
> ║                                                           ║
> ║  CAMBIOS PARA PRÓXIMO AÑO:                               ║
> ║  _______________________________________________________  ║
> ║  _______________________________________________________  ║
> ║                                                           ║
> ╚═══════════════════════════════════════════════════════════╝
> ```
> 
> [!example]- 🗺️ **ANÁLISIS DE RENDIMIENTO POR BANCAL** (continuación)
> 
> ```
> ╔═══════════════════════════════════════════════════════════╗
> ║  ANÁLISIS DE RENDIMIENTO POR BANCAL - AÑO: 2025          ║
> ╠═══════════════════════════════════════════════════════════╣
> ║                                                           ║
> ║ BANCAL │ CULTIVO   │ SUP. │ REND.  │ kg/m² │ kcal/m²    ║
> ╟────────┼───────────┼──────┼────────┼───────┼────────────╢
> ║  B-N1  │ Tomate    │  8   │  96 kg │ 12.0  │  2,160     ║
> ╟────────┼───────────┼──────┼────────┼───────┼────────────╢
> ║  B-N2  │ Frijol    │  10  │  28 kg │  2.8  │    952     ║
> ║        │ verde     │      │        │       │            ║
> ╟────────┼───────────┼──────┼────────┼───────┼────────────╢
> ║  B-N3  │ Calabacín │   6  │  42 kg │  7.0  │  1,820     ║
> ╟────────┼───────────┼──────┼────────┼───────┼────────────╢
> ║  B-N4  │ Papa      │  12  │  78 kg │  6.5  │  5,005     ║
> ╟────────┼───────────┼──────┼────────┼───────┼────────────╢
> ║  B-N5  │ Maíz      │  15  │ 3.2 kg │  0.21 │    767     ║
> ║        │ (seco)    │      │        │       │            ║
> ╟────────┼───────────┼──────┼────────┼───────┼────────────╢
> ║  B-S1  │ Zanahoria │   8  │  36 kg │  4.5  │  1,845     ║
> ╟────────┼───────────┼──────┼────────┼───────┼────────────╢
> ║  B-S2  │ Cebolla   │   5  │  22 kg │  4.4  │  1,760     ║
> ╟────────┼───────────┼──────┼────────┼───────┼────────────╢
> ║  B-S3  │ Lechuga   │   4  │  11 kg │  2.8  │    420     ║
> ║        │ (continua)│      │        │       │            ║
> ╟────────┴───────────┼──────┼────────┼───────┼────────────╢
> ║      TOTALES:      │  68  │ 316 kg │  4.6  │  14,729    ║
> ╟────────────────────┴──────┴────────┴───────┴────────────╢
> ║                                                           ║
> ║  ANÁLISIS:                                               ║
> ║                                                           ║
> ║  ⭐ MEJOR RENDIMIENTO:                                    ║
> ║  • B-N1 (Tomate): 12 kg/m² - Tutoreo vertical funcionó  ║
> ║    excelente. Repetir técnica.                           ║
> ║  • B-N3 (Calabacín): 7 kg/m² - Cosecha diaria clave     ║
> ║                                                           ║
> ║  ⚠️ BAJO RENDIMIENTO:                                     ║
> ║  • B-N5 (Maíz): Solo 0.21 kg/m² - PROBLEMA GRAVE        ║
> ║    Causa identificada: Plantación en hileras (mala       ║
> ║    polinización). 40% mazorcas vacías/parciales.         ║
> ║                                                           ║
> ║  • B-S3 (Lechuga): 2.8 kg/m² - Regular                  ║
> ║    Causa: Espigado prematuro por calor julio-agosto.     ║
> ║                                                           ║
> ║  CAMBIOS PARA 2026:                                      ║
> ║  1. Maíz: Plantar en bloques densos 5×5 (NO hileras)    ║
> ║  2. Lechuga: Siembra primavera + otoño (evitar verano)  ║
> ║  3. Papa: Aumentar área a 18 m² (necesitamos más)       ║
> ║  4. Añadir: Frijol seco para proteína (10 m²)           ║
> ║                                                           ║
> ╚═══════════════════════════════════════════════════════════╝
> ```

### 5.4 SISTEMA DE MARCAS EN ESTACAS (Registro Visual)

> [!info] 🪵 **PARA COMUNIDADES ANALFABETAS O CONSERVACIÓN DE PAPEL**
> 
> En escenarios post-colapso severo:
> 
> - El papel puede escasear
> - No todos saben leer/escribir
> - Las herramientas de escritura se agotan
> 
> **Solución ancestral**: Sistema de muescas en madera

> [!example]- 🪓 **MÉTODO DE MUESCAS EN ESTACAS**
> 
> **MATERIALES**:
> 
> - Estacas de madera dura (40-60 cm largo × 5-8 cm ancho)
> - Una por cultivo principal
> - Cuchillo afilado
> - Ubicación: Clavadas cerca del área de almacenamiento
> 
> **SISTEMA DE MARCAS**:
> 
> ```
> ╔═══════════════════════════════════════════════╗
> ║  CÓDIGO DE MUESCAS:                          ║
> ╠═══════════════════════════════════════════════╣
> ║                                               ║
> ║  │  ← Muesca horizontal = 1 UNIDAD           ║
> ║     (Define tu unidad: 5 kg, 1 cubo, etc.)   ║
> ║                                               ║
> ║  ╱  ← Muesca diagonal = 5 UNIDADES            ║
> ║                                               ║
> ║  V  ← Muesca en V profunda = FIN DE MES      ║
> ║     (Cierre de cuenta)                        ║
> ║                                               ║
> ║  X  ← Cruz = FIN DE TEMPORADA                ║
> ║                                               ║
> ╚═══════════════════════════════════════════════╝
> ```
> 
> **EJEMPLO VISUAL (Estaca de PAPA)**:
> 
> ```
>     ESTACA "PAPA"
>     (1 muesca = 5 kg)
>     
>     │  ← 5 kg  ]
>     │  ← 5 kg  ]  Semana 1
>     │  ← 5 kg  ]  (15 kg)
>     V  ← Fin semana
>     │  ← 5 kg  ]
>     │  ← 5 kg  ]  Semana 2
>     │  ← 5 kg  ]  (15 kg)
>     │  ← 5 kg  ]
>     V  ← Fin semana
>     ╱  ← 25 kg ]
>     ╱  ← 25 kg ]  Semana 3-4
>     │  ← 5 kg  ]  (55 kg)
>     V  ← Fin mes (Total: 85 kg)
>     
>     ... continúa ...
> ```
> 
> **USO EN LA PRÁCTICA**:
> 
> 1. **Al cosechar**: Haz una muesca por cada unidad cosechada
> 2. **Fin de semana/mes**: Muesca especial (V)
> 3. **Lectura**: Cuenta las muescas entre dos "V"
> 4. **Transferencia**: Al final de temporada, transcribe a cuaderno (si existe)
> 
> **VENTAJAS**:
> 
> - No requiere alfabetización
> - No usa recursos escasos (papel/tinta)
> - Dura años (la madera preserva)
> - Visual e intuitivo
> 
> **DESVENTAJAS**:
> 
> - Menos precisión que escritura
> - No permite notas descriptivas
> - Puede degradarse con clima extremo

### 5.5 CALENDARIO DE COSECHA PERPETUO

> [!example]- 📅 **TABLA DE VENTANAS DE COSECHA** (Clima Templado)
> 
> **Referencia rápida para planificación anual**
> 
> ```
> ╔═══════════════════════════════════════════════════════════╗
> ║  CALENDARIO DE COSECHA - HEMISFERIO NORTE                ║
> ║  (Ajustar según tu clima local)                          ║
> ╠═══════════════════════════════════════════════════════════╣
> ║                                                           ║
> ║  CULTIVO      │ SIEMBRA │ COSECHA │ DURACIÓN │ PICO      ║
> ╟───────────────┼─────────┼─────────┼──────────┼───────────╢
> ║  Lechuga      │ Mar-Abr │ May-Jun │ 4-6 sem  │ Sem 2-3   ║
> ║  (primavera)  │         │         │          │           ║
> ╟───────────────┼─────────┼─────────┼──────────┼───────────╢
> ║  Frijol verde │ Abr-May │ Jun-Ago │ 6-8 sem  │ Jul-Ago   ║
> ╟───────────────┼─────────┼─────────┼──────────┼───────────╢
> ║  Tomate       │ Feb-Mar*│ Jul-Sep │ 12-16sem │ Agosto    ║
> ║               │transplant│        │          │           ║
> ╟───────────────┼─────────┼─────────┼──────────┼───────────╢
> ║  Calabacín    │ Abr-May │ Jun-Sep │ 8-12 sem │ Jul-Ago   ║
> ╟───────────────┼─────────┼─────────┼──────────┼───────────╢
> ║  Pepino       │ Abr-May │ Jun-Ago │ 8-10 sem │ Julio     ║
> ╟───────────────┼─────────┼─────────┼──────────┼───────────╢
> ║  Papa         │ Mar-Abr │ Jul-Ago │ 1-2 sem  │ Única     ║
> ║  (almacén)    │         │         │          │           ║
> ╟───────────────┼─────────┼─────────┼──────────┼───────────╢
> ║  Zanahoria    │ Mar-Jul │ Jun-Oct │ Continuo │ Sep-Oct   ║
> ╟───────────────┼─────────┼─────────┼──────────┼───────────╢
> ║  Maíz (seco)  │ Abr-May │ Ago-Sep │ 2-3 sem  │ Sept      ║
> ╟───────────────┼─────────┼─────────┼──────────┼───────────╢
> ║  Frijol (seco)│ May-Jun │ Sep-Oct │ 2-3 sem  │ Sept      ║
> ╟───────────────┼─────────┼─────────┼──────────┼───────────╢
> ║  Ajo          │ Oct-Nov │ Jun-Jul │ 2-3 sem  │ Julio     ║
> ╟───────────────┼─────────┼─────────┼──────────┼───────────╢
> ║  Cebolla      │ Mar-Abr │ Jul-Ago │ 2-3 sem  │ Agosto    ║
> ╟───────────────┼─────────┼─────────┼──────────┼───────────╢
> ║  Calabaza     │ Abr-May │ Sep-Oct │ 3-4 sem  │ Octubre   ║
> ║  (invierno)   │         │         │          │           ║
> ╟───────────────┼─────────┼─────────┼──────────┼───────────╢
> ║  Lechuga      │ Ago-Sep │ Oct-Nov │ 4-6 sem  │ Octubre   ║
> ║  (otoño)      │         │         │          │           ║
> ╚═══════════════════════════════════════════════════════════╝
> ```
> 
> **GRÁFICO VISUAL DE COSECHAS**:
> 
> ```
> MES:  E  F  M  A  M  J  J  A  S  O  N  D
>       │  │  │  │  │  │  │  │  │  │  │  │
> Papa  │  │  │  │  │  │▓▓▓▓▓▓│  │  │  │  │  Cosecha única
> Toma  │  │  │  │  │  │▓▓▓▓▓▓▓▓▓▓│  │  │  │  Continua larga
> Frij  │  │  │  │  │  │▓▓▓▓▓▓▓▓│  │  │  │  │  Continua media
> Cala  │  │  │  │  │  │▓▓▓▓▓▓▓▓▓▓│  │  │  │  │  Continua larga
> Zana  │  │  │  │  │  │▓▓▓▓▓▓▓▓▓▓▓▓│  │  │  │  Continua muy larga
> Maíz  │  │  │  │  │  │  │  │▓▓▓▓│  │  │  │  Corta, intensa
> Ajo   │  │  │  │  │  │▓▓│  │  │  │  │  │  Muy corta
> Cala  │  │  │  │  │  │  │  │  │▓▓▓▓│  │  │  Corta, otoño
> 
> ▓▓▓ = Período activo de cosecha
> ```
> 
> **USO ESTRATÉGICO**:
> 
> > [!tip] 💡 **Planificación Anti-Hambruna**
> > 
> > **Problema**: Si todos tus cultivos cosechan en julio-agosto, tendrás:
> > 
> > - Abundancia en verano
> > - Hambruna en invierno-primavera
> > 
> > **Solución**: Planifica cosechas ESCALONADAS:
> > 
> > ```
> > PRIMAVERA (Mar-Jun):
> > • Lechugas, rábanos, espinacas
> > • Papas nuevas (consumo fresco)
> > 
> > VERANO (Jul-Ago):
> > • Tomates, calabacines, frijoles verdes
> > • (PROCESAR para conservas)
> > 
> > OTOÑO (Sep-Oct):
> > • Maíz seco, frijoles secos
> > • Papas almacenamiento, calabazas
> > • Zanahorias, remolachas
> > • (ALMACENAMIENTO invernal)
> > 
> > INVIERNO (Nov-Feb):
> > • Consumo de almacenados
> > • Lechugas bajo túnel (si clima permite)
> > ```

---

## 🛡️ 6.0 TÉCNICAS DE CONSERVACIÓN POST-COSECHA

> [!danger] 🔴 **EXPANSIÓN CRÍTICA** El protocolo original mencionaba conservación brevemente. En supervivencia, **es TAN importante como cultivar**.
> 
> **Un cultivo mal conservado = cultivo perdido**

### 6.1 CURADO: La Técnica Multiplicadora

> [!quote] 💭 **Definición** **Curado** = Proceso controlado de secado y cicatrización que multiplica por 5-10x la vida de almacenamiento de cultivos de raíz y bulbo.

> [!example]- 🌡️ **TABLA MAESTRA DE CURADO**
> 
> |CULTIVO|TEMPERATURA|HUMEDAD|DURACIÓN|SEÑAL COMPLETITUD|
> |---|---|---|---|---|
> |**🥔 Papa**|13-18°C|85-95%|10-14 días|Piel no se pela al frotar|
> |**🍠 Batata**|27-32°C|85-90%|4-7 días|Piel firme, cortes cicatrizados|
> |**🧄 Ajo**|25-30°C|60-70%|3-4 semanas|Cuello seco, piel papelosa|
> |**🧅 Cebolla**|25-30°C|60-70%|2-4 semanas|Cuello delgado y seco|
> |**🎃 Calabaza**|27-32°C|70-80%|7-10 días|Piel dura (uña no penetra)|
> |**Zapallo**|20-25°C|70-80%|10-20 días|Tallo seco y corchoso|
> 
> > [!danger] ⚠️ **Sin Curado = Pérdida 60-80%** Una papa sin curar dura 2-4 semanas. Una papa curada dura 6-8 meses.
> > 
> > **El curado es OBLIGATORIO, no opcional.**

> [!example]- 🏗️ **CONSTRUCCIÓN DE CUARTO DE CURADO SIN ELECTRICIDAD**
> 
> **DISEÑO BÁSICO**:
> 
> ```
>     [CUARTO DE CURADO - Vista Lateral]
> 
>     ┌─────────────────────────────────────┐
>     │ Techo (aislado con paja/tierra)     │
>     ├─────────────────────────────────────┤
>     │                                     │
>     │  ┌──────┐  Ventana alta (salida)   │
>     │  │ 💨   │  ← Aire caliente sale    │
>     │  └──────┘                           │
>     │                                     │
>     │   ╔═══╗  ╔═══╗  ╔═══╗              │
>     │   ║🥔🥔║  ║🥔🥔║  ║🥔🥔║ ← Estantes │
>     │   ║║║║║║  ║║║║║║  ║║║║║║   rejilla  │
>     │   ╚═══╝  ╚═══╝  ╚═══╝              │
>     │                                     │
>     │   ╔═══╗  ╔═══╗  ╔═══╗              │
>     │   ║🥔🥔║  ║🥔🥔║  ║🥔🥔║              │
>     │   ║║║║║║  ║║║║║║  ║║║║║║              │
>     │   ╚═══╝  ╚═══╝  ╚═══╝              │
>     │                                     │
>     │  ┌──────┐                           │
>     │  │ 💨   │  ← Aire fresco entra     │
>     │  └──────┘  Ventana baja (entrada)  │
>     │                                     │
>     ├─────────────────────────────────────┤
>     │ Piso elevado (drenaje)              │
>     └─────────────────────────────────────┘
> 
>     VISTA SUPERIOR:
>     
>     ┌─────────────────┐
>     │  🚪             │
>     │  Puerta    💨   │  ← Ventana entrada
>     │                 │
>     │  [Estantes]     │
>     │  [Estantes]     │
>     │  [Estantes]     │
>     │                 │
>     │           💨    │  ← Ventana salida
>     └─────────────────┘
>     
>     Dimensiones recomendadas: 2×3 m (suficiente familia 4)
> ```
> 
> **MATERIALES NECESARIOS**:
> 
> - Paredes: Madera, adobe, piedra, tierra apisonada
> - Techo: Vigas + 50 cm de tierra/paja (aislamiento)
> - Ventanas: 2 (alta y baja, con malla anti-roedores)
> - Puerta: Doble (cámara de aire, opcional)
> - Estantes: Rejilla de madera (no superficies sólidas)
> 
> **CONTROL DE TEMPERATURA SIN TERMÓMETRO**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  SEÑALES FÍSICAS:                           │
> │                                             │
> │  🥶 DEMASIADO FRÍO (<10°C):                │
> │     • Condensación visible en paredes      │
> │     • Paredes frías al tacto               │
> │     → ACCIÓN: Cerrar ventanas, añadir      │
> │       botellas con agua tibia              │
> │                                             │
> │  🔥 DEMASIADO CALIENTE (>20°C):            │
> │     • Superficie de cultivos tibia         │
> │     • Aire se siente cálido                │
> │     → ACCIÓN: Abrir ventanas en noche,     │
> │       cerrar de día                        │
> │                                             │
> │  ✅ TEMPERATURA CORRECTA (13-18°C):        │
> │     • Paredes/aire fresco al tacto         │
> │     • No hay condensación                  │
> │     • Cultivos secos pero no arrugados     │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> **CONTROL DE HUMEDAD**:
> 
> |PROBLEMA|SEÑAL|SOLUCIÓN|
> |---|---|---|
> |**Muy seca (<70%)**|Cultivos se arrugan|Coloca recipientes con agua en el piso|
> |**Muy húmeda (>95%)**|Condensación, cultivos húmedos|Aumenta ventilación, reduce densidad|
> |**✅ Correcta (85-95%)**|Cultivos firmes, aire fresco|Mantener|

### 6.2 ALMACENAMIENTO DE RAÍCES: La Bodega Subterránea

> [!success] 🏛️ **PRINCIPIO ANCESTRAL** La tierra mantiene temperatura estable (8-12°C) y alta humedad (85-95%) sin ninguna energía. **Es el refrigerador de la naturaleza.**

> [!example]- 🕳️ **OPCIÓN A: Bodega Excavada (Permanente)**
> 
> **CONSTRUCCIÓN COMPLETA**:
> 
> ```
> [BODEGA SUBTERRÁNEA - Corte Transversal]
> 
>  Superficie del terreno
>  ═══════════════════════════════════════
>                │
>         ┌──────┴──────┐  ← Rampa descendente
>         │   🚪       │    con puerta doble
>         │            │
>     ════╬════════════╬════  Nivel -0.5 m
>         ║            ║
>         ║  🪜       ║  ← Escalera
>         ║            ║
>     ════╬════════════╬════  Nivel -1.5 m
>         ║            ║
>         ║  📦  📦   ║  ← Área almacenamiento
>         ║  🥔  🥕   ║
>         ║  📦  📦   ║
>         ║            ║
>         ║    💨💨    ║  ← Tubos ventilación
>         ╚════════════╝
>     
>     Profundidad total: 1.5-2 m
>     Dimensiones: 2×3 m (6 m²)
>     Capacidad: 500-800 kg de cultivos
> ```
> 
> **PASOS DE CONSTRUCCIÓN**:
> 
> 1. **UBICACIÓN**:
>     - Terreno alto (drena agua)
>     - Lado norte (más fresco)
>     - Lejos de árboles grandes (raíces dañan)
> 2. **EXCAVACIÓN**:
>     - Profundidad: 1.5-2 m (bajo línea de helada)
>     - Ancho: 2 m | Largo: 3 m
>     - Paredes ligeramente inclinadas hacia dentro (estabilidad)
> 3. **PAREDES**:
>     - **Opción A**: Madera (duración 10-20 años)
>     - **Opción B**: Piedra seca (duración 50+ años)
>     - **Opción C**: Tierra apisonada (duración indefinida, menos estable)
>     - **Opción D**: Adobe/ladrillo (duración 30-50 años)
> 4. **TECHO**:
>     
>     ```
>     Capa 5: Tierra (30-50 cm) ← Aislamiento
>     Capa 4: Plástico/lona ← Impermeabilización
>     Capa 3: Paja/hojas (10 cm) ← Aislamiento
>     Capa 2: Tablones madera ← Estructura
>     Capa 1: Vigas gruesas ← Soporte
>     ```
>     
> 5. **ENTRADA**:
>     - Rampa descendente (45°)
>     - **Puerta doble** (cámara de aire de 50 cm)
>     - Razón: Mantiene temperatura estable
> 6. **VENTILACIÓN** (CRÍTICO):
>     
>     ```
>     [Tubo ALTO - Salida]
>          │
>          │ 💨 Aire caliente sale
>          ↑
>     
>     [Interior Bodega]
>          
>          ↓
>          │ 💨 Aire fresco entra
>          │
>     [Tubo BAJO - Entrada]
>     
>     • Tubo alto: 10-15 cm diámetro, llega al techo
>     • Tubo bajo: 10-15 cm diámetro, 30 cm del piso
>     • Material: PVC, bambú, lata enrollada
>     • Con malla anti-roedores
>     ```
>     
> 7. **PISO**:
>     - Tierra apisonada
>     - Capa de grava (5-10 cm) para drenaje
>     - Opcional: Tablones elevados
> 
> **INTERIOR - ORGANIZACIÓN**:
> 
> ```
> [Vista Frontal Interior]
> 
>     Pared                              Pared
>       │                                  │
>       │  [Estante madera]                │
>       │   🥔🥔🥔🥔🥔                     │
>       │   ▓▓▓▓▓▓▓▓▓▓                     │
>       │                                  │
>       │  [Cajas con arena]               │
>       │   🥕│🥕│🥕                       │
>       │   ═══════════                    │
>       │                                  │
>       │  [Sacos colgados]                │
>       │   🧄🧄🧄🧄                       │
>       │    ││││││                        │
>       │                                  │
>       └──────────────────────────────────┘
> ```
> 
> - **Papas**: Estantes de madera (no apilar >30 cm)
> - **Zanahorias/Remolachas**: Cajas con arena húmeda
> - **Ajos/Cebollas**: Sacos de malla colgados
> - **Calabazas**: Piso sobre paja
> 
> **MANTENIMIENTO**:
> 
> ```
> ✅ INSPECCIÓN SEMANAL:
> • Retira CUALQUIER cultivo podrido inmediatamente
> • Verifica condensación (exceso humedad)
> • Chequea que tubos de ventilación no estén bloqueados
> • Registra temperatura (mano al tacto)
> 
> ✅ MENSUAL:
> • Remueve cultivos que empiezan a brotar
> • Verifica que no hay entrada de roedores
> • Añade/quita humedad según necesidad
> ```

> [!example]- ⛰️ **OPCIÓN B: Clamp Temporal** (continuación)
> 
> ```
> [CLAMP - Vista Lateral]
> 
>                Tubo ventilación
>                      │
>              ┌───────┴───────┐
>             ╱  Tierra 15-20cm ╲
>            ╱   Paja 10-15 cm   ╲
>           ╱  🥔🥔🥔🥔🥔🥔🥔🥔🥔   ╲
>          ╱   Arena/Paja entre    ╲
>         ╱    (opcional)            ╲
>        ╱─────────────────────────────╲
>       Paja base (10 cm)
>      ════════════════════════════════
>           Suelo bien drenado
> 
>     Dimensiones:
>     • Base: 100-150 cm diámetro
>     • Altura: 60-80 cm (forma cónica)
>     • Capacidad: 100-200 kg
> ```
> 
> **CONSTRUCCIÓN PASO A PASO**:
> 
> 1. **UBICACIÓN**:
>     - Punto ALTO del terreno (agua drena naturalmente)
>     - Lado norte o bajo árboles (sombra)
>     - Protegido de vientos fuertes
> 2. **BASE** (Día 1):
>     
>     ```
>     a) Limpia el área (1.5×1.5 m)
>     b) Extiende 10 cm de paja seca
>        (aislamiento del suelo)
>     c) Opcional: Capa de ramas para drenaje
>     ```
>     
> 3. **APILAMIENTO** (Día 1):
>     
>     ```
>     a) Apila papas/raíces en forma de CONO
>        
>        Vista superior:     Vista lateral:
>             ●                   ╱\
>            ●●●                 ╱  \
>           ●●●●●               ╱    \
>          ●●●●●●●             ╱      \
>         ●●●●●●●●●           ╱________\
>        
>     b) Altura máxima: 80 cm
>        (Si es más alto, se comprime el centro)
>     
>     c) Entre capas (opcional):
>        • Arena húmeda (zanahorias/remolachas)
>        • Paja seca (papas)
>     ```
>     
> 4. **PRIMERA COBERTURA** (Día 1):
>     
>     ```
>     Cubre con 10-15 cm de PAJA seca
>     
>     • Cubre uniformemente
>     • Deja el pico sin cubrir (tubo irá ahí)
>     • La paja aísla y permite respiración
>     ```
>     
> 5. **TUBO DE VENTILACIÓN** (Día 1):
>     
>     ```
>     a) Inserta tubo/atado de paja en el pico
>        (10-15 cm diámetro)
>     
>     b) Debe sobresalir 20-30 cm
>     
>     c) Función: Permite escape de calor/humedad
>        excesiva, previene pudrición
>     
>          ┌──────┐
>          │ TUBO │ ← 20-30 cm sobre el clamp
>          │      │
>     ─────┴──────┴─────
>        [Clamp]
>     ```
>     
> 6. **SEGUNDA COBERTURA** (Día 2-3):
>     
>     ```
>     Cubre con 15-20 cm de TIERRA
>     
>     • Usa tierra del lugar
>     • Compacta ligeramente (no mucho)
>     • Deja el tubo libre
>     • La tierra protege de heladas
>     ```
>     
> 7. **MARCADO** (Día 3):
>     
>     ```
>     Coloca estaca alta con bandera/cinta
>     
>     Razón: Con nieve, el clamp se "pierde"
>     ```
>     
> 
> **ACCESO**:
> 
> ```
> Cuando necesites cultivos:
> 
> 8. Abre UN LADO del clamp
>    (excava tierra + paja en sección pequeña)
> 
> 9. Extrae lo que necesites
> 
> 10. Vuelve a CERRAR inmediatamente
>    (re-cubre con paja + tierra)
> 
> ⚠️ NO abras todo el clamp a la vez
>    (se arruina la temperatura)
> ```
> 
> **VIDA ÚTIL**: 3-6 meses (dependiendo clima)
> 
> **VENTAJAS**:
> 
> - Construcción 1-2 horas
> - Sin excavación
> - Usa materiales gratuitos
> 
> **DESVENTAJAS**:
> 
> - Menos duradero que bodega
> - Difícil acceso con nieve profunda
> - Susceptible a roedores (usar malla)

### 6.3 SECADO SOLAR (Tomates, Hierbas, Chiles)

> [!example]- ☀️ **CONSTRUCCIÓN DE SECADOR SOLAR SIMPLE**
> 
> **DISEÑO BÁSICO**:
> 
> ```
> [SECADOR SOLAR - Vista Lateral]
> 
>     Vidrio/Plástico transparente
>     (captura calor solar)
>           ╱
>          ╱
>         ╱
>        ╱____________________
>       │ 🍅 🍅 🍅 🍅 🍅 🍅 │ ← Malla/Bandeja
>       │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │
>       │                    │
>       │  [Flujo de aire]   │
>       │       ↑  ↑  ↑      │
>       └────────────────────┘
>            30-45° inclinación
> 
> [Vista Superior]
> 
>     ┌────────────────────┐
>     │ [Vidrio/Plástico]  │
>     ├────────────────────┤
>     │ 🍅 🍅 🍅 🍅 🍅 🍅  │ ← Alimentos en 1 capa
>     │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │   (no superponer)
>     │                    │
>     │ [Malla fina]       │
>     └────────────────────┘
>       1-2 m largo
> ```
> 
> **MATERIALES**:
> 
> - Marco de madera (1×2 m)
> - Malla fina o tela mosquitera (bandeja)
> - Vidrio viejo o plástico transparente grueso (tapa)
> - 4 patas/soporte para inclinación 30-45°
> - Malla adicional (protección contra insectos)
> 
> **CONSTRUCCIÓN**:
> 
> 1. **MARCO BASE**:
>     
>     ```
>     Crea un marco rectangular (1×2 m)
>     con madera de 5×5 cm
>     ```
>     
> 2. **BANDEJA**:
>     
>     ```
>     Clava malla fina o tela mosquitera
>     en el marco (tensa, sin arrugas)
>     
>     Función: Sostiene alimentos, permite
>     circulación de aire por debajo
>     ```
>     
> 3. **TAPA**:
>     
>     ```
>     Marco separado con vidrio/plástico
>     
>     • Debe cerrar bien (pero no hermético)
>     • Deja ranuras de 1-2 cm en extremos
>       (escape de humedad)
>     • Bisagras opcionales para fácil acceso
>     ```
>     
> 4. **SOPORTE**:
>     
>     ```
>     4 patas de diferente altura para crear
>     inclinación 30-45° hacia el sol
>     
>     Lado alto: 50-60 cm
>     Lado bajo: 30-40 cm
>     ```
>     
> 5. **PROTECCIÓN**:
>     
>     ```
>     Malla fina adicional BAJO la bandeja
>     (doble protección contra insectos)
>     ```
>     
> 
> **USO - PROTOCOLO DE SECADO**:
> 
> **PREPARACIÓN DE ALIMENTOS**:
> 
> |ALIMENTO|PREPARACIÓN|GROSOR|TIEMPO SECADO|
> |---|---|---|---|
> |**🍅 Tomates**|Rodajas 0.5-1 cm|Uniforme|2-5 días|
> |**🌶️ Chiles**|Enteros pequeños o mitades|-|3-7 días|
> |**🌿 Hierbas**|Hojas sueltas|Capa fina|1-3 días|
> |**🍎 Manzanas**|Rodajas 0.5 cm|Uniforme|2-4 días|
> |**🍌 Plátanos**|Rodajas 1 cm|Uniforme|3-6 días|
> 
> **PROCESO**:
> 
> 6. **Corta** los tomates/frutas en rodajas uniformes
> 7. **Dispón** sobre la malla:
>     
>     ```
>     ✅ CORRECTO:         ❌ INCORRECTO:
>     
>     🍅  🍅  🍅           🍅🍅🍅
>        🍅  🍅              🍅🍅
>     🍅  🍅  🍅           🍅🍅🍅
>     
>     Separadas            Superpuestas
>     (secan uniformemente) (se pudren)
>     ```
>     
> 8. **Cubre** con la tapa de vidrio/plástico
> 9. **Orienta** hacia el sol:
>     - Lado alto apuntando al norte (hemisferio norte)
>     - Reorienta a mediodía si es posible
> 10. **Voltea** los alimentos una vez al día
>     - Mejora uniformidad del secado
> 
> **SEÑAL DE SECADO COMPLETO**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  TOMATES SECOS - PRUEBA DE COMPLETITUD:     │
> │                                             │
> │  ✅ Textura CORREOSA (no crujiente)         │
> │     • Se doblan sin romperse               │
> │     • No gotean líquido al presionar       │
> │                                             │
> │  ✅ Color ROJO OSCURO (casi marrón)         │
> │                                             │
> │  ✅ No se PEGAN entre sí                    │
> │                                             │
> │  ✅ Humedad visible: CERO                   │
> │                                             │
> │  ❌ Si aún están blandos → más tiempo       │
> │  ❌ Si están duros como cartón → muy secos  │
> │     (pero aún usables)                      │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> **ALMACENAMIENTO**:
> 
> ```
> Opción A: Frascos de vidrio herméticos
> • Llena hasta el tope
> • Sella bien
> • Oscuridad
> • Vida útil: 8-12 meses
> 
> Opción B: En aceite (tomates)
> • Coloca tomates secos en frasco
> • Cubre completamente con aceite de oliva
> • Añade ajo/hierbas (opcional)
> • Sella
> • Vida útil: 6-10 meses
> 
> Opción C: Bolsas selladas en lugar seco
> • Bolsas de papel/tela
> • Lugar oscuro y seco
> • Vida útil: 4-6 meses
> ```

### 6.4 FERMENTACIÓN (Conservación Anaerobia)

> [!info] 🫙 **PRINCIPIO ANCESTRAL** Las bacterias lácticas preservan vegetales **sin refrigeración, sin vinagre, sin cocción**. Solo sal + tiempo.

> [!example]- 🥒 **RECETA BÁSICA: SALMUERA UNIVERSAL**
> 
> **CONCENTRACIÓN ESTÁNDAR**: 2-3% sal
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  FÓRMULA SIMPLE:                            │
> │                                             │
> │  Por cada 1 kg de vegetales:                │
> │  • 1 litro de agua                          │
> │  • 20-30 g de sal (2-3%)                    │
> │                                             │
> │  SIN BALANZA:                               │
> │  • 1 cucharada sopera rasa = ~15 g          │
> │  • 2 cucharadas = ~30 g                     │
> │  • Por cada litro: 2 cucharadas de sal      │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> **TIPO DE SAL**:
> 
> - ✅ Sal marina sin aditivos
> - ✅ Sal de roca pura
> - ❌ NO sal yodada (inhibe fermentación)
> - ❌ NO sal con anti-aglomerantes
> 
> **AGUA**:
> 
> - ✅ Agua de pozo/manantial (natural)
> - ✅ Agua hervida y enfriada (si es clorada)
> - ❌ NO agua directa del grifo (cloro mata bacterias)

> [!example]- 🥬 **PROCESO COMPLETO: CHUCRUT (Repollo Fermentado)**
> 
> **INGREDIENTES**:
> 
> - 1 kg de repollo
> - 20 g de sal (2%)
> - Opcional: semillas de eneldo, bayas de enebro
> 
> **PASO A PASO**:
> 
> 1. **PREPARACIÓN DEL REPOLLO**:
>     
>     ```
>     a) Retira hojas externas dañadas
>     b) Corta en juliana fina (3-5 mm)
>     c) Coloca en recipiente grande
>     ```
>     
> 2. **SALADO**:
>     
>     ```
>     a) Espolvorea la sal sobre el repollo
>     b) MASAJEA vigorosamente 5-10 minutos
>        (El repollo libera líquido, se ablanda)
>     c) Señal correcta: El repollo nada en su jugo
>     ```
>     
> 3. **EMPAQUETADO**:
>     
>     ```
>     [Fermentador - Corte Transversal]
>     
>     ┌─────────────────┐
>     │ [Tela/Malla]    │ ← Permite salida gases
>     ├─────────────────┤
>     │  [Peso]         │ ← Mantiene sumergido
>     │   🪨🪨          │
>     ├─────────────────┤
>     │ [Plato/Disco]   │ ← Presiona el repollo
>     ├─────────────────┤
>     │💧💧💧💧💧💧💧💧│ ← Líquido cubre TODO
>     │ 🥬🥬🥬🥬🥬🥬 │ ← Repollo sumergido
>     │ 🥬🥬🥬🥬🥬🥬 │
>     │ 🥬🥬🥬🥬🥬🥬 │
>     └─────────────────┘
>     [Recipiente: cerámica, vidrio, madera]
>     
>     a) Empaca firmemente en fermentador
>        (Presiona fuerte, elimina burbujas aire)
>     
>     b) Coloca plato/disco limpio encima
>     
>     c) Peso sobre el plato (piedra limpia, 
>        jarra con agua, etc.)
>     
>     d) CRÍTICO: El repollo debe estar
>        COMPLETAMENTE SUMERGIDO en líquido
>        (Contacto con aire = moho)
>     ```
>     
> 4. **COBERTURA**:
>     
>     ```
>     Cubre con tela limpia (permite gases salir)
>     NO sellar herméticamente
>     ```
>     
> 5. **FERMENTACIÓN**:
>     
>     ```
>     Ubicación: Temperatura ambiente (18-24°C)
>     
>     CRONOLOGÍA:
>     
>     Día 1-2: Sin cambios visibles
>     Día 3-5: Empiezan burbujas (CO₂)
>              Olor ligeramente ácido
>     Día 5-7: Fermentación activa
>              Muchas burbujas, olor fuerte
>     Día 7-10: Fermentación disminuye
>               Sabor ácido desarrollado
>     Día 10+: Listo para consumo
>     ```
>     
> 6. **MANTENIMIENTO DIARIO**:
>     
>     ```
>     ✅ Revisa que el repollo esté sumergido
>        (Si no, añade salmuera 2%)
>     
>     ✅ Retira cualquier espuma superficial
>        (Normal, no es moho)
>     
>     ✅ Verifica que el peso no se haya movido
>     
>     ❌ Si ves MOHO (puntos blancos/verdes):
>        • Retira la capa superior completa
>        • El resto suele estar bien
>        • Si moho penetró profundo, descarta
>     ```
>     
> 7. **PRUEBA DE SABOR**:
>     
>     ```
>     Día 5: Prueba pequeña cantidad
>     
>     ¿Sabor ácido agradable? → Listo o casi
>     ¿Aún sabe a repollo crudo? → Más tiempo
>     ¿Demasiado ácido? → Fermentó de más
>        (Aún comestible, úsalo cocido)
>     ```
>     
> 8. **ALMACENAMIENTO FINAL**:
>     
>     ```
>     Cuando el sabor sea de tu agrado:
>     
>     a) Transfiere a frascos más pequeños
>     b) Cubre con el líquido de fermentación
>     c) Tapa bien
>     d) Almacena en lugar FRESCO (bodega)
>     e) Vida útil: 4-8 meses
>     
>     Nota: La fermentación continúa (muy lenta)
>           en almacenamiento frío
>     ```
>     

> [!example]- 🥒 **VARIACIONES: Otros Vegetales Fermentados**
> 
> |VEGETAL|PREPARACIÓN|CONCENTRACIÓN SAL|TIEMPO|NOTAS|
> |---|---|---|---|---|
> |**Pepinos**|Enteros o mitades|3-5%|3-7 días|Añadir hojas de roble (mantiene crujiente)|
> |**Zanahorias**|Palitos o rodajas|2-3%|5-10 días|Combinar con jengibre|
> |**Remolachas**|Cubos o rodajas|2-3%|7-14 días|Líquido se torna rojo intenso|
> |**Judías verdes**|Enteras|3-4%|5-7 días|Fermentación rápida|
> |**Rábanos**|Rodajas|2-3%|3-5 días|Sabor picante aumenta|
> |**Coliflor**|Floretes|2-3%|5-7 días|Añadir cúrcuma (color)|
> 
> **MEZCLA "KIMCHI SIMPLE"** (Variante sin chile):
> 
> ```
> • Repollo (70%)
> • Zanahoria (15%)
> • Rábano (10%)
> • Ajo picado (5%)
> • Sal 2.5%
> • Fermentar 7-10 días
> ```

> [!tip]- 💡 **RESOLUCIÓN DE PROBLEMAS EN FERMENTACIÓN**
> 
> |PROBLEMA|CAUSA|SOLUCIÓN|
> |---|---|---|
> |**Moho blanco/verde**|Contacto con aire|Remueve capa superior, asegura sumersión total|
> |**Olor pútrido** (no ácido)|Contaminación|Descarta, esteriliza recipiente mejor|
> |**Demasiado salado**|Exceso de sal|Enjuaga antes de consumir|
> |**No fermenta** (7+ días sin burbujas)|Agua clorada o sal yodada|Usa agua hervida/sal pura, reinicia|
> |**Textura blanda/viscosa**|Temperatura muy alta|Reduce temp a 18-22°C|
> |**Sabor amargo**|Fermentación excesiva|Aún comestible, usa cocido|

---

## 🚨 7.0 PROTOCOLOS DE EMERGENCIA Y ADAPTACIÓN

> [!danger] 🆘 **CONTEXTO DE CRISIS EXTREMA** En guerra, conflicto o colapso, la cosecha puede convertirse en operación peligrosa. Estos protocolos pueden salvar vidas.

### 7.1 COSECHA BAJO ASEDIO O CONFLICTO

> [!example]- 🌙 **PROTOCOLO DE COSECHA NOCTURNA**
> 
> **SITUACIÓN**: Acceso limitado al huerto, peligro de fuego cruzado, saqueo inminente
> 
> **PREPARACIÓN (Período Seguro Previo)**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  FASE DE PREPARACIÓN (hacer CON LUZ):       │
> │                                             │
> │  1. Mapea rutas de entrada/salida           │
> │     • Sin exposición a líneas de fuego     │
> │     • Múltiples opciones de escape         │
> │                                             │
> │  2. Pre-posiciona sacos/cestas              │
> │     • En borde del huerto                  │
> │     • Ocultos bajo follaje                 │
> │                                             │
> │  3. Memoriza ubicación exacta cultivos      │
> │     • Practica con ojos cerrados           │
> │     • Cuenta pasos desde referencias       │
> │                                             │
> │  4. Prepara escondites múltiples            │
> │     • NO todo en un lugar                  │
> │     • Distribuye el riesgo                 │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> **EJECUCIÓN NOCTURNA**:
> 
> **Momento óptimo**: Luna nueva o noche muy oscura
> 
> ```
> PRIORIDADES (Orden estricto):
> 
> ┌─────────────────────────────────────────────┐
> │  PRIORIDAD 1 - MÁXIMA (Cosechar PRIMERO):   │
> │  • Papas ya curadas                         │
> │  • Batatas                                  │
> │  • Cebollas/Ajos curados                    │
> │  • Granos secos (maíz, frijoles)            │
> │                                             │
> │  Razón: Máxima densidad calórica,           │
> │         largo almacenamiento                │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  PRIORIDAD 2 - ALTA (Si hay tiempo):        │
> │  • Frijoles secos sin trillar               │
> │  • Calabazas de invierno                    │
> │  • Zanahorias/Remolachas                    │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  PRIORIDAD 3 - BAJA (Solo si es seguro):    │
> │  • Tomates verdes                           │
> │  • Calabacines                              │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  IGNORAR COMPLETAMENTE:                     │
> │  • Lechugas y hojas                         │
> │  • Tomates maduros                          │
> │  • Pepinos                                  │
> │                                             │
> │  Razón: Bajo valor calórico, perecederos    │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> **TÉCNICA**:
> 
> 1. **SILENCIO ABSOLUTO**:
>     - No hables
>     - Usa señales manuales preestablecidas
>     - Camina despacio (crujidos delatan)
> 2. **SIN LUZ**:
>     - ❌ NO uses linternas (te hacen objetivo)
>     - Trabaja por tacto y memoria
>     - Si es absolutamente necesario: Luz roja muy tenue bajo tela
> 3. **EXTRACCIÓN RÁPIDA**:
>     - Papas: Uso horca, **NO laves** (ruido de agua)
>     - Granos: Arranca plantas completas (trillarás después)
>     - Mínimo ruido de herramientas
> 4. **TRANSPORTE**:
>     - Viajes cortos y frecuentes (no te sobrecargues)
>     - Rutas alternadas (no uses la misma cada vez)
>     - **Tiempo máximo en huerto: 2 horas/noche**
> 5. **OCULTAMIENTO**:
>     
>     ```
>     Distribuye la cosecha en MÚLTIPLES escondites:
>     
>     • 40% → Bodega principal
>     • 30% → Escondite secundario
>     • 20% → Escondite terciario
>     • 10% → Mantén visible (señuelo)
>     
>     Razón: Si encuentran un escondite,
>            no pierdes todo
>     ```
>     

### 7.2 COSECHA EN CONDICIONES DE ENFERMEDAD/PANDEMIA

> [!example]- 🏥 **PROTOCOLO DE TRANSFERENCIA DE EMERGENCIA**
> 
> **PROBLEMA**: Operador principal enfermo/aislado, pero la cosecha no puede detenerse
> 
> **DOCUMENTACIÓN CRÍTICA** (Preparar AHORA, antes de emergencia):
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  📋 KIT DE EMERGENCIA DE COSECHA            │
> │     (Carpeta impermeable, ubicación conocida)│
> ├─────────────────────────────────────────────┤
> │                                             │
> │  1. MAPA DEL HUERTO                         │
> │     • Dibujo simple con cultivos marcados  │
> │     • Escala aproximada                    │
> │     • Referencias visuales claras          │
> │                                             │
> │  2. LISTA DE PRIORIDADES SEMANAL            │
> │     Semana 1 Jul: Tomates cada 3 días      │
> │     Semana 2 Jul: Tomates + Frijoles       │
> │     etc.                                    │
> │                                             │
> │  3. INSTRUCCIONES DE 1 PÁGINA POR CULTIVO   │
> │     TOMATE:                                │
> │     - Punto: Color rojo uniforme           │
> │     - Técnica: Giro suave hacia arriba     │
> │     - Almacenar: Sombra, 3-5 días          │
> │                                             │
> │  4. UBICACIÓN DE HERRAMIENTAS               │
> │     • Horca: Cobertizo, pared izquierda    │
> │     • Balanza: Bajo mesa de trabajo        │
> │     • Cestas: Colgadas en ganchos          │
> │                                             │
> │  5. CONTACTO DE APOYO                       │
> │     • Vecino con experiencia               │
> │     • Familiar con conocimientos básicos   │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> **ENTRENAMIENTO PREVENTIVO**:
> 
> ```
> REGLA: Todo adulto debe hacer una
> "cosecha supervisada completa" al menos
> 1 vez por temporada
> 
> PROTOC
> ```
>
> OLO DE ENTRENAMIENTO:
>
> Adulto 1 (Experto): Demuestra + Supervisa Adulto 2 (Aprendiz): Ejecuta
> 
> Cubrir: • 5-7 cultivos principales • Punto óptimo de cosecha • Técnica correcta • Pesaje y registro • Almacenamiento básico
> 
> Duración: 2-3 horas Repetir: Principio de cada temporada
> 
> ```
> 
> **DELEGACIÓN POR EDAD** (Ejemplo familia):
> ```
> 
> SI OPERADOR PRINCIPAL CAE:
> 
> Laura (14 años): • Cosecha tomates y frijoles • Conoce puntos óptimos • Entrenada en técnica
> 
> Elena (12 años): • Supervisa y verifica • Usa checklist de prioridades • Registra pesos

Reintentar

Claude aún no tiene la capacidad de ejecutar el código que genera.

MQ

Continuar

> [!example]- 🏥 **PROTOCOLO DE TRANSFERENCIA DE EMERGENCIA** (continuación)
> 
> **DELEGACIÓN POR EDAD** (Ejemplo familia):
> 
> ```
> SI OPERADOR PRINCIPAL CAE:
> 
> Laura (14 años):
> • Cosecha tomates y frijoles
> • Conoce puntos óptimos
> • Entrenada en técnica
> 
> Elena (12 años):
> • Supervisa y verifica
> • Usa checklist de prioridades
> • Registra pesos
> 
> Miguel Jr. (10 años):
> • Transporta cestas
> • Ayuda con pesaje
> • Aprende observando
> 
> Adulto Secundario (cónyuge):
> • Toma decisiones finales
> • Consulta documentación
> • Coordina equipo
> ```
> 
> **SISTEMA DE VERIFICACIÓN**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  CHECKLIST DIARIO (para no-expertos):       │
> │                                             │
> │  □ Revisar lista de prioridades de la semana│
> │  □ Cosechar cultivos marcados como urgentes │
> │  □ Verificar punto de madurez (ver guía)    │
> │  □ Pesar y registrar en cuaderno            │
> │  □ Almacenar según instrucciones            │
> │  □ Reportar problemas/dudas                 │
> │                                             │
> │  SI HAY DUDA:                               │
> │  → Es mejor cosechar temprano que tarde     │
> │  → Consultar vecino/contacto de apoyo       │
> │  → NO dejar que se pase (pérdida total)     │
> │                                             │
> └─────────────────────────────────────────────┘
> ```

### 7.3 RECUPERACIÓN POST-DESASTRE

> [!example]- 💥 **EVALUACIÓN INMEDIATA (Primeras 24 horas)**
> 
> **SITUACIÓN**: El huerto ha sido parcialmente destruido (bombardeo, inundación, saqueo, tormenta)
> 
> **PROTOCOLO DE SALVAMENTO**:
> 
> ```
> ╔═══════════════════════════════════════════════╗
> ║  PRIORIDADES EN ORDEN (Primeras 24h):        ║
> ╠═══════════════════════════════════════════════╣
> ║                                               ║
> ║  PRIORIDAD #1: SEMILLAS                       ║
> ║  ⏱️ URGENCIA: MÁXIMA                          ║
> ║                                               ║
> ║  • Localiza plantas marcadas para semilla    ║
> ║  • Cosechar frutos/vainas aunque no maduros  ║
> ║  • Secar rápidamente (sol directo/fuego)     ║
> ║                                               ║
> ║  Razón: Las semillas = supervivencia         ║
> ║         generacional. Un fruto perdido       ║
> ║         = 1 comida. Semillas perdidas =      ║
> ║         NO más ese cultivo.                  ║
> ║                                               ║
> ╟───────────────────────────────────────────────╢
> ║  PRIORIDAD #2: CULTIVOS DE RAÍZ INTACTOS      ║
> ║  ⏱️ URGENCIA: ALTA                            ║
> ║                                               ║
> ║  • Excava áreas no dañadas INMEDIATAMENTE    ║
> ║  • Aunque no estén maduros, cosechar ya      ║
> ║  • Curar lo mejor posible                    ║
> ║                                               ║
> ║  Razón: Papas/raíces bajo tierra pueden      ║
> ║         sobrevivir daño superficial, pero    ║
> ║         suelo removido acelera pudrición     ║
> ║                                               ║
> ╟───────────────────────────────────────────────╢
> ║  PRIORIDAD #3: PLANTAS DERRIBADAS            ║
> ║  ⏱️ URGENCIA: MEDIA                           ║
> ║                                               ║
> ║  • Tomates/calabazas derribados: Verificar  ║
> ║    si raíz está intacta                      ║
> ║  • Si raíz intacta: Re-enderezar y tutelar  ║
> ║  • Si raíz dañada: Cosechar todo inmediato  ║
> ║                                               ║
> ║  Razón: Plantas con raíz pueden recuperarse  ║
> ║         en 3-7 días. Sin raíz = muerte.      ║
> ║                                               ║
> ╟───────────────────────────────────────────────╢
> ║  PRIORIDAD #4: ALMACENAMIENTO DAÑADO         ║
> ║  ⏱️ URGENCIA: MEDIA                           ║
> ║                                               ║
> ║  • Inspecciona bodega/almacenamiento         ║
> ║  • Clasifica: Intacto / Dañado / Perdido    ║
> ║  • Dañado → Consumir/procesar en orden:      ║
> ║    1. Más dañado primero                     ║
> ║    2. Menos dañado después                   ║
> ║                                               ║
> └───────────────────────────────────────────────╘
> ```

> [!example]- 🌱 **SALVAMENTO DE SEMILLAS DE EMERGENCIA**
> 
> **Cuando los cultivos están inmaduros pero debes cosechar YA:**
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  TOMATES VERDES → SEMILLAS:                 │
> │                                             │
> │  1. Selecciona tomates >5 cm diámetro       │
> │  2. Córtalos y extrae semillas              │
> │  3. FERMENTACIÓN RÁPIDA:                    │
> │     • Semillas en agua 24-48h               │
> │     • La pulpa se separa                    │
> │     • Enjuaga las semillas                  │
> │  4. Seca al sol 2-3 días                    │
> │  5. Almacena en sobre de papel              │
> │                                             │
> │  Viabilidad: 50-70% (vs 90% con maduros)    │
> │  Pero 50% > 0% si pierdes todo              │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  FRIJOLES INMADUROS → SEMILLAS:             │
> │                                             │
> │  1. Cosechar vainas más desarrolladas       │
> │  2. Secar RÁPIDAMENTE (sol directo/fuego)  │
> │  3. Extraer semillas                        │
> │  4. Prueba de germinación:                  │
> │     • Remoja 5 semillas en agua tibia       │
> │     • Envuelve en tela húmeda               │
> │     • Si germinan en 3-7 días → viable     │
> │                                             │
> │  Viabilidad: 40-60%                         │
> │  Germinarán más lento que semillas maduras  │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  PAPAS DAÑADAS → "SEMILLA":                 │
> │                                             │
> │  1. Corta partes sanas (sin daño)           │
> │  2. Cada pieza debe tener 1-2 "ojos"        │
> │  3. Deja secar 24h (cicatrización)          │
> │  4. Planta INMEDIATAMENTE                   │
> │  5. O almacena en arena seca <10°C          │
> │                                             │
> │  Viabilidad: 70-85%                         │
> │  Cosecha en 90-120 días                     │
> │                                             │
> └─────────────────────────────────────────────┘
> ```
> 
> > [!quote] 💭 **PRINCIPIO FUNDAMENTAL** _"En crisis, salvar semillas es más importante que salvar alimento. El alimento te alimenta una vez; las semillas te alimentan generaciones."_

---

## 📊 8.0 ANÁLISIS DE RENDIMIENTO Y MEJORA CONTINUA

### 8.1 CÁLCULO DE AUTOSUFICIENCIA CALÓRICA

> [!example]- 🧮 **FÓRMULA MAESTRA DE AUTOSUFICIENCIA**
> 
> ```
> ╔═══════════════════════════════════════════════╗
> ║  FÓRMULA BÁSICA:                             ║
> ╠═══════════════════════════════════════════════╣
> ║                                               ║
> ║  Días de Autosuficiencia =                   ║
> ║                                               ║
> ║     Calorías Totales Producidas              ║
> ║  ─────────────────────────────────            ║
> ║   Necesidad Diaria Familiar                  ║
> ║                                               ║
> ╚═══════════════════════════════════════════════╝
> ```
> 
> **CASO PRÁCTICO: Familia Robledo (Año 2)**
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  FAMILIA: 4 personas                        │
> │  NECESIDAD DIARIA: 8,000 kcal/día           │
> │  HUERTO: 68 m² (Año 1) → 85 m² (Año 2)     │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  PRODUCCIÓN AÑO 2:                          │
> ├─────────────────────────────────────────────┤
> │                                             │
> │  BANCAL  │ CULTIVO │ kg/m² │ m²  │ kcal    │
> │  ────────┼─────────┼───────┼─────┼────────│
> │  B-N1    │ Tomate  │ 15.0  │  8  │  21,600│
> │          │(mejoró) │       │     │         │
> │  ────────┼─────────┼───────┼─────┼────────│
> │  B-N2    │ Frijol  │  3.2  │ 10  │  10,912│
> │          │(mejoró) │       │     │         │
> │  ────────┼─────────┼───────┼─────┼────────│
> │  B-N3    │Calabacín│  9.0  │  6  │  14,040│
> │          │(mejoró) │       │     │         │
> │  ────────┼─────────┼───────┼─────┼────────│
> │  B-N4    │ Papa    │  7.8  │ 18  │  54,054│
> │          │(+50% área)      │     │         │
> │  ────────┼─────────┼───────┼─────┼────────│
> │  B-N5    │ Maíz    │  0.65 │ 18  │  42,705│
> │          │(bloques)│       │(+3m²)         │
> │  ────────┼─────────┼───────┼─────┼────────│
> │  B-S1    │Zanahoria│  5.2  │  8  │  17,056│
> │  ────────┼─────────┼───────┼─────┼────────│
> │  B-S2    │ Cebolla │  5.0  │  5  │  10,000│
> │  ────────┼─────────┼───────┼─────┼────────│
> │  B-S3    │ Lechuga │  3.5  │  4  │   2,100│
> │  ────────┼─────────┼───────┼─────┼────────│
> │  NUEVO   │Frijol   │  0.52 │ 10  │  17,732│
> │  B-E1    │seco(new)│       │     │         │
> │  ────────┴─────────┴───────┼─────┼────────│
> │                  TOTALES:  │ 85  │190,199 │
> │                            │     │  kcal  │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  ANÁLISIS:                                  │
> │                                             │
> │  Días autosuficiencia: 190,199 ÷ 8,000     │
> │                      = 23.8 días            │
> │                                             │
> │  Vs Año 1: 12.8 días                        │
> │  MEJORA: +86% (casi el doble!)              │
> │                                             │
> │  Factores de mejora:                        │
> │  • Maíz en bloques: +210% rendimiento       │
> │  • Papa: +50% superficie                    │
> │  • Añadido frijol seco (proteína)           │
> │  • Técnicas mejoradas en otros cultivos     │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  META AÑO 3:                                │
> │  • Expandir a 120 m²                        │
> │  • Objetivo: 45-60 días autosuficiencia     │
> │  • Añadir batatas (alto rendimiento kcal)   │
> │                                             │
> └─────────────────────────────────────────────┘
> ```

### 8.2 MATRIZ DE COMPARACIÓN: Novato vs Experto

> [!example]- 📊 **TABLA COMPARATIVA DE HABILIDAD**
> 
> |MÉTRICA|NOVATO (Año 1)|COMPETENTE (Año 3)|EXPERTO (Año 5+)|
> |---|---|---|---|
> |**Rendimiento promedio**|40-60% potencial|70-85% potencial|85-100% potencial|
> |**Pérdida por cosecha tardía**|20-40%|5-10%|<3%|
> |**Daño en cosecha de raíces**|15-30%|5-10%|<2%|
> |**Precisión de registro**|±30%|±10%|±5%|
> |**Pérdida en almacenamiento**|30-50%|10-20%|<10%|
> |**Tiempo de cosecha (10m²)**|3-4 horas|1.5-2 horas|1 hora|
> |**Aprovechamiento cosecha continua**|40-60%|80-90%|95-100%|
> |**Identificación punto óptimo**|60-70% preciso|85-95% preciso|98-100% preciso|
> |**kg producidos por hora trabajo**|2-3 kg/hora|4-6 kg/hora|7-10 kg/hora|
> 
> **INTERPRETACIÓN**:
> 
> ```
> Un EXPERTO produce 2-3x más alimento que un NOVATO
> en la misma superficie y con el mismo tiempo.
> 
> La diferencia NO es suerte ni herramientas mejores.
> 
> Es CONOCIMIENTO ACUMULADO y PRÁCTICA DELIBERADA.
> ```

### 8.3 AUTOEVALUACIÓN ANUAL

> [!example]- 📋 **PLANTILLA DE AUTOEVALUACIÓN**
> 
> ```
> ╔═══════════════════════════════════════════════╗
> ║  AUTOEVALUACIÓN DE COSECHA - AÑO: ____       ║
> ╠═══════════════════════════════════════════════╣
> ║                                               ║
> ║  Califica cada criterio: 1 (pobre) a 5 (excelente)
> ║                                               ║
> ║  CRITERIO                            │ NOTA   ║
> ╟──────────────────────────────────────┼────────╢
> ║  1. Identifiqué correctamente el     │ [   ]  ║
> ║     punto óptimo de cosecha          │        ║
> ║                                      │        ║
> ║  2. Coseché con frecuencia adecuada  │ [   ]  ║
> ║     (sin retrasos significativos)    │        ║
> ║                                      │        ║
> ║  3. Minimicé daños en cultivos de    │ [   ]  ║
> ║     raíz (<5% dañados)               │        ║
> ║                                      │        ║
> ║  4. Curé correctamente los cultivos  │ [   ]  ║
> ║     de almacenamiento                │        ║
> ║                                      │        ║
> ║  5. Registré todas las cosechas sin  │ [   ]  ║
> ║     omisiones importantes            │        ║
> ║                                      │        ║
> ║  6. Almacené con pérdidas <15%       │ [   ]  ║
> ║                                      │        ║
> ║  7. Analicé datos y apliqué mejoras  │ [   ]  ║
> ║     basadas en resultados previos    │        ║
> ║                                      │        ║
> ║  8. Transmití conocimiento a otro    │ [   ]  ║
> ║     miembro de familia/comunidad     │        ║
> ║                                      │        ║
> ╟──────────────────────────────────────┼────────╢
> ║                          TOTAL:      │ [ /40] ║
> ╠═══════════════════════════════════════════════╣
> ║                                               ║
> ║  INTERPRETACIÓN:                              ║
> ║                                               ║
> ║  32-40 puntos: ⭐⭐⭐⭐⭐ EXPERTO              ║
> ║    → Enfócate en optimización fina           ║
> ║    → Enseña a otros                          ║
> ║                                               ║
> ║  24-31 puntos: ⭐⭐⭐⭐ COMPETENTE             ║
> ║    → Identifica áreas débiles específicas    ║
> ║    → Practica esas áreas intensivamente      ║
> ║                                               ║
> ║  16-23 puntos: ⭐⭐⭐ NOVATO AVANZADO          ║
> ║    → Requiere más práctica supervisada       ║
> ║    → Revisa el protocolo regularmente        ║
> ║                                               ║
> ║  <16 puntos: ⭐⭐ NOVATO                      ║
> ║    → Revisar protocolo completo              ║
> ║    → Buscar mentor/práctica intensiva        ║
> ║    → No desanimarse, todos empezamos aquí    ║
> ║                                               ║
> ╚═══════════════════════════════════════════════╝
> ```

---

## 👨‍👩‍👧‍👦 9.0 TRANSMISIÓN DE CONOCIMIENTO MULTIGENERACIONAL

> [!quote] 💭 **Filosofía Central** _"El conocimiento que muere con una persona es conocimiento perdido. El conocimiento transmitido es inmortal."_

### 9.1 SISTEMA DE APRENDIZAJE POR EDADES

> [!example]- 👶 **CURRÍCULO DE APRENDIZAJE FAMILIAR**
> 
> ```
> ╔═══════════════════════════════════════════════╗
> ║  EDAD 5-7 AÑOS: OBSERVACIÓN Y JUEGO          ║
> ╠═══════════════════════════════════════════════╣
> ║                                               ║
> ║  Habilidades:                                 ║
> ║  • Identificar cultivos por vista             ║
> ║  • Distinguir "listo" vs "no listo" (básico)  ║
> ║  • Cosechar vegetales SIMPLES supervisados:   ║
> ║    - Tomates cherry                           ║
> ║    - Guisantes en vaina                       ║
> ║    - Fresas                                   ║
> ║  • Transportar cestas ligeras                 ║
> ║                                               ║
> ║  Método: Gamificación                         ║
> ║  "¿Cuántos tomates rojos encuentras?"         ║
> ║  "Trae la cesta azul al papá"                 ║
> ║                                               ║
> ║  Tiempo: 15-30 minutos/día                    ║
> ║                                               ║
> ╟───────────────────────────────────────────────╢
> ║  EDAD 8-12 AÑOS: PARTICIPACIÓN ACTIVA         ║
> ╠═══════════════════════════════════════════════╣
> ║                                               ║
> ║  Habilidades:                                 ║
> ║  • Cosecha supervisada de 5-7 cultivos        ║
> ║  • Uso de herramientas básicas (cuchillo,     ║
> ║    tijeras, con supervisión)                  ║
> ║  • Reconocer punto óptimo (con verificación)  ║
> ║  • Registro simple (contar cubos/peso)        ║
> ║  • Clasificación básica (bueno/malo)          ║
> ║                                               ║
> ║  Método: Aprendiz con mentor                  ║
> ║  Adulto demuestra → Niño replica              ║
> ║  Adulto corrige → Niño mejora                 ║
> ║                                               ║
> ║  Tiempo: 30-60 minutos/día                    ║
> ║                                               ║
> ╟───────────────────────────────────────────────╢
> ║  EDAD 13-16 AÑOS: AUTONOMÍA CRECIENTE         ║
> ╠═══════════════════════════════════════════════╣
> ║                                               ║
> ║  Habilidades:                                 ║
> ║  • Cosecha independiente (verificación final) ║
> ║  • Toma decisiones sobre madurez              ║
> ║  • Registro completo y preciso                ║
> ║  • Uso de balanza y mediciones                ║
> ║  • Curado básico                              ║
> ║  • Identificación de problemas                ║
> ║                                               ║
> ║  Método: Responsabilidad parcial              ║
> ║  "Este bancal es tu responsabilidad"          ║
> ║  Adulto supervisa pero no interviene          ║
> ║  (excepto errores graves)                     ║
> ║                                               ║
> ║  Tiempo: 1-2 horas/día                        ║
> ║                                               ║
> ╟───────────────────────────────────────────────╢
> ║  EDAD 17+ AÑOS: OPERADOR COMPLETO             ║
> ╠═══════════════════════════════════════════════╣
> ║                                               ║
> ║  Habilidades:                                 ║
> ║  • Planificación de cosecha                   ║
> ║  • Análisis de rendimiento                    ║
> ║  • Proponer mejoras basadas en datos          ║
> ║  • Enseñar a menores                          ║
> ║  • Gestión de emergencias                     ║
> ║  • Fabricación/reparación de herramientas     ║
> ║                                               ║
> ║  Método: Mentor para próxima generación       ║
> ║  Asume rol de maestro, no solo ejecutor       ║
> ║                                               ║
> ║  Tiempo: Según necesidad (2-4 horas/día)      ║
> ║                                               ║
> ╚═══════════════════════════════════════════════╝
> ```

### 9.2 VERIFICACIÓN DE COMPETENCIA

> [!example]- ✅ **EXAMEN PRÁCTICO DE CERTIFICACIÓN**
> 
> **Un operador COMPETENTE debe ser capaz de:**
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  EXAMEN TEÓRICO (Oral o Escrito):           │
> │                                             │
> │  □ Nombrar 10+ cultivos y su punto óptimo   │
> │  □ Explicar por qué el curado es importante │
> │  □ Describir señales de sobre-madurez       │
> │  □ Calcular kg/m² mentalmente               │
> │  □ Identificar 5 errores fatales comunes    │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  EXAMEN PRÁCTICO:                           │
> │                                             │
> │  PRUEBA 1: Cosecha de Papas                 │
> │  ────────────────────────────────────       │
> │  Tarea: Cosechar 5 m² de papas              │
> │                                             │
> │  Evaluación:                                │
> │  □ Pérdidas <5% (cortes/daños)              │
> │  □ Técnica correcta (horca, no pala)        │
> │  □ Registro completo y preciso              │
> │  □ Curado iniciado correctamente            │
> │  □ Tiempo razonable (<2 horas para 5 m²)    │
> │                                             │
> │  ────────────────────────────────────       │
> │  RESULTADO: APROBADO / REPROBADO            │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  PRUEBA 2: Identificación de Madurez        │
> │  ────────────────────────────────────       │
> │  Tarea: Evaluar 20 cultivos mixtos          │
> │         (tomate, frijol, calabacín, etc.)   │
> │                                             │
> │  Evaluación:                                │
> │  □ Precisión >85% (17/20 correctos)         │
> │  □ Sin errores críticos (cosechar inmaduro) │
> │                                             │
> │  ────────────────────────────────────       │
> │  RESULTADO: APROBADO / REPROBADO            │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  PRUEBA 3: Enseñanza                        │
> │  ────────────────────────────────────       │
> │  Tarea: Enseñar a un aprendiz a cosechar    │
> │         tomates correctamente               │
> │                                             │
> │  Evaluación:                                │
> │  □ Explicación clara del punto óptimo       │
> │  □ Demostración de técnica correcta         │
> │  □ Corrección de errores del aprendiz       │
> │  □ Paciencia y claridad                     │
> │                                             │
> │  ────────────────────────────────────       │
> │  RESULTADO: APROBADO / REPROBADO            │
> │                                             │
> ├─────────────────────────────────────────────┤
> │  CERTIFICACIÓN FINAL:                       │
> │                                             │
> │  Aprobar las 3 pruebas =                    │
> │  OPERADOR CERTIFICADO                       │
> │                                             │
> │  Puede:                                     │
> │  • Operar independientemente                │
> │  • Entrenar a otros                         │
> │  • Tomar decisiones críticas                │
> │                                             │
> └─────────────────────────────────────────────┘
> ```

### 9.3 EL LIBRO DE CAMPO: Legado Familiar

> [!example]- 📖 **ESTRUCTURA DEL LIBRO DE CAMPO PERMANENTE**
> 
> **FORMATO**: Cuaderno de pasta dura, papel de calidad, 100-150 páginas
> 
> ```
> ╔═══════════════════════════════════════════════╗
> ║  📖 LIBRO DE CAMPO FAMILIAR                   ║
> ║     "Huerto [Apellido]"                       ║
> ║     Iniciado: [Año]                           ║
> ╠═══════════════════════════════════════════════╣
> ║                                               ║
> ║  SECCIÓN 1: DATOS DE RENDIMIENTO (Pág 1-30)  ║
> ║  ────────────────────────────────────────     ║
> ║  Tablas anuales pre-impresas:                 ║
> ║  • Año 1, Año 2, Año 3... hasta Año 30        ║
> ║  • Formato estándar (fácil comparar)          ║
> ║                                               ║
> ║  SECCIÓN 2: OBSERVACIONES POR CULTIVO (Pág 31-60) ║
> ║  ────────────────────────────────────────     ║
> ║  Una página por cultivo principal:            ║
> ║  • Papa: Variedades probadas, mejores,        ║
> ║
> ```

> [!example]- 📖 **ESTRUCTURA DEL LIBRO DE CAMPO PERMANENTE** (continuación)
> 
> ```
> ║  SECCIÓN 2: OBSERVACIONES POR CULTIVO (Pág 31-60) ║
> ║  ────────────────────────────────────────     ║
> ║  Una página por cultivo principal:            ║
> ║  • Papa: Variedades probadas, mejores,        ║
> ║    lecciones aprendidas                       ║
> ║  • Tomate: Técnicas de tutoreo, plagas,      ║
> ║    variedades resistentes                     ║
> ║  • Maíz: Configuración bloques, polinización ║
> ║  • etc.                                       ║
> ║                                               ║
> ║  SECCIÓN 3: DIAGRAMAS DE BANCALES (Pág 61-80) ║
> ║  ────────────────────────────────────────     ║
> ║  Mapa del huerto con rotaciones:              ║
> ║  • Año 1: Papa en B-N4, Tomate en B-N1       ║
> ║  • Año 2: Papa en B-S1, Tomate en B-N2       ║
> ║  • (Rotación de cultivos documentada)         ║
> ║                                               ║
> ║  SECCIÓN 4: CONSERVACIÓN (Pág 81-100)         ║
> ║  ────────────────────────────────────────     ║
> ║  Recetas y métodos:                           ║
> ║  • Salmuera de fermentación (fórmula exacta)  ║
> ║  • Tiempos de curado por cultivo              ║
> ║  • Configuración bodega (temperatura óptima)  ║
> ║  • Métodos de secado solar                    ║
> ║                                               ║
> ║  SECCIÓN 5: LECCIONES Y FRACASOS (Pág 101-120) ║
> ║  ────────────────────────────────────────     ║
> ║  Registro de errores y soluciones:            ║
> ║  • 2025: Maíz en hileras → 40% pérdida       ║
> ║    Solución: Bloques 5×5 en 2026             ║
> ║  • 2026: Papas cosechadas muy temprano       ║
> ║    Solución: Esperar follaje 80% seco        ║
> ║                                               ║
> ║  CONTRAPORTADA INTERIOR:                      ║
> ║  ────────────────────────────────────────     ║
> ║  Tabla de conversión rápida:                  ║
> ║  • 1 litro agua = 1 kg                        ║
> ║  • 10 litros papas ≈ 6.5 kg                   ║
> ║  • Mi palmo = ___ cm                          ║
> ║  • Mi paso = ___ cm                           ║
> ║  • 1 cubo estándar = ___ litros               ║
> ║                                               ║
> ╚═══════════════════════════════════════════════╝
> ```
> 
> **UBICACIÓN Y PROTECCIÓN**:
> 
> ```
> ┌─────────────────────────────────────────────┐
> │  ALMACENAMIENTO:                            │
> │                                             │
> │  • Caja impermeable (madera/metal)          │
> │  • Lugar seco y seguro                      │
> │  • Lejos de humedad y roedores              │
> │                                             │
> │  COPIA DE SEGURIDAD:                        │
> │  • Segundo cuaderno (copia anual)           │
> │  • Ubicación diferente                      │
> │  • Si se pierde el principal, backup        │
> │                                             │
> │  TRANSFERENCIA GENERACIONAL:                │
> │  • A los 50 años, operador principal        │
> │    comienza a entrenar al sucesor           │
> │  • Sucesor mantiene el libro durante 3 años │
> │    bajo supervisión                         │
> │  • A los 53 años, transferencia completa    │
> │  • Libro pasa a nueva generación            │
> │                                             │
> │  RITUAL DE TRANSFERENCIA:                   │
> │  "Este libro contiene el conocimiento de    │
> │   [X] generaciones. Es tu responsabilidad   │
> │   preservarlo, mejorarlo y transmitirlo."   │
> │                                             │
> └─────────────────────────────────────────────┘
> ```

---

## 📚 10.0 ANEXOS TÉCNICOS Y RECURSOS

### ANEXO A: Tabla de Densidad y Rendimiento Esperado

> [!example]- 📊 **TABLA MAESTRA COMPLETA**
> 
> |CULTIVO|PLANTAS/m²|REND. BAJO|REND. MEDIO|REND. ALTO|FACTOR LIMITANTE|
> |---|---|---|---|---|---|
> |**🥔 Papa**|4-6|3-4 kg/m²|5-7 kg/m²|8-10 kg/m²|Fertilidad del suelo|
> |**🍠 Batata**|2-3|3-5 kg/m²|5-8 kg/m²|9-12 kg/m²|Temperatura, suelo arenoso|
> |**🌽 Maíz (mazorcas)**|4-6|1.0-1.5 kg/m²|1.5-2.5 kg/m²|3-4 kg/m²|Polinización, agua|
> |**🌽 Maíz (grano seco)**|4-6|0.4 kg/m²|0.6 kg/m²|0.9 kg/m²|Polinización, agua|
> |**🫘 Frijol arbusto**|9-12|1.5-2 kg/m²|2.5-3.5 kg/m²|4-5 kg/m²|Nitrógeno, agua|
> |**🫘 Frijol seco**|9-12|0.3 kg/m²|0.5 kg/m²|0.7 kg/m²|Clima seco cosecha|
> |**🍅 Tomate**|2-3|6-8 kg/m²|10-14 kg/m²|16-20 kg/m²|Enfermedades, tutoreo|
> |**🥒 Pepino**|2-3|5-7 kg/m²|8-12 kg/m²|14-18 kg/m²|Polinización, plagas|
> |**Calabacín**|1-2|4-6 kg/m²|7-10 kg/m²|12-15 kg/m²|Polinizadores, vigilancia|
> |**🥕 Zanahoria**|60-100|2-3 kg/m²|4-6 kg/m²|7-9 kg/m²|Suelo suelto profundo|
> |**🧄 Ajo**|25-40|0.8-1.2 kg/m²|1.5-2.2 kg/m²|2.5-3.5 kg/m²|Variedad, plantación otoño|
> |**🧅 Cebolla**|25-50|2-3 kg/m²|4-6 kg/m²|7-9 kg/m²|Agua constante|
> |**🥬 Lechuga**|12-16|1.5-2 kg/m²|2.5-3.5 kg/m²|4-5 kg/m²|Calor (espiga), cosecha continua|
> |**🫑 Pimiento**|4-6|2-3 kg/m²|4-6 kg/m²|7-10 kg/m²|Temperatura, plagas|
> |**🎃 Calabaza**|0.5-1|3-5 kg/m²|5-8 kg/m²|10-15 kg/m²|Espacio, polinización|

### ANEXO B: Calendario de Trabajo Anual

> [!example]- 📅 **GRÁFICO VISUAL DE ACTIVIDADES**
> 
> ```
> ╔═══════════════════════════════════════════════════════════╗
> ║  CALENDARIO ANUAL DE COSECHA (Hemisferio Norte)         ║
> ╠═══════════════════════════════════════════════════════════╣
> ║                                                           ║
> ║  MES:  E  F  M  A  M  J  J  A  S  O  N  D               ║
> ║        │  │  │  │  │  │  │  │  │  │  │  │               ║
> ║  ──────┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼────           ║
> ║        │  │  │  │  │  │  │  │  │  │  │  │               ║
> ║  🥔 Papa│  │  │▓▓▓▓▓▓▓▓▓▓│  │  │  │  │  │  Única        ║
> ║        │  │  │  │  │  │  │  │  │  │  │  │               ║
> ║  🍅 Tom │  │  │  │  │  │▓▓▓▓▓▓▓▓▓▓│  │  │  │  Continua   ║
> ║        │  │  │  │  │  │  │  │  │  │  │  │               ║
> ║  🫘 Frij│  │  │  │  │  │▓▓▓▓▓▓▓▓│  │  │  │  │  Continua   ║
> ║        │  │  │  │  │  │  │  │  │  │  │  │               ║
> ║  Cala  │  │  │  │  │  │▓▓▓▓▓▓▓▓▓▓│  │  │  │  Continua   ║
> ║        │  │  │  │  │  │  │  │  │  │  │  │               ║
> ║  🥕 Zana│  │  │  │  │  │▓▓▓▓▓▓▓▓▓▓▓▓│  │  │  │  Continua   ║
> ║        │  │  │  │  │  │  │  │  │  │  │  │               ║
> ║  🧄 Ajo │  │  │  │  │  │▓▓│  │  │  │  │  │  Corta       ║
> ║        │  │  │  │  │  │  │  │  │  │  │  │               ║
> ║  🌽 Maíz│  │  │  │  │  │  │  │▓▓▓▓│  │  │  │  Corta       ║
> ║        │  │  │  │  │  │  │  │  │  │  │  │               ║
> ║  🎃 Cala│  │  │  │  │  │  │  │  │▓▓▓▓│  │  │  Corta       ║
> ║        │  │  │  │  │  │  │  │  │  │  │  │               ║
> ║  🥬 Lech│  │▓▓▓▓▓▓│  │  │  │  │  │  │▓▓▓▓│  │  2 temporadas║
> ║        │  │  │  │  │  │  │  │  │  │  │  │               ║
> ║  ▓▓▓ = Período activo de cosecha                         ║
> ║                                                           ║
> ╚═══════════════════════════════════════════════════════════╝
> ```

### ANEXO C: Señales de Problemas en Almacenamiento

> [!example]- ⚠️ **TABLA DE DIAGNÓSTICO**
> 
> |SÍNTOMA|CAUSA|ACCIÓN INMEDIATA|PREVENCIÓN FUTURA|
> |---|---|---|---|
> |**🟢 Papas verdes**|Exposición a luz|⚠️ DESECHAR (tóxicas - solanina)|Almacenar en oscuridad total|
> |**🌱 Papas brotando**|Temperatura >15°C|Cortar brotes, consumir pronto|Reducir temperatura de almacén|
> |**💧 Ajos blandos**|Exceso humedad|Secar al sol inmediatamente|Mejorar ventilación (60-70% humedad)|
> |**📉 Zanahorias arrugadas**|Baja humedad|Enterrar en arena húmeda|Aumentar humedad a 90-95%|
> |**🍄 Calabazas con moho**|Corte/daño en cosecha|Limpiar con vinagre, aislar|Dejar tallo más largo (10 cm)|
> |**🦠 Cebollas podridas**|Curado incompleto|Desechar afectadas, revisar resto|Curar 3-4 semanas completas|
> |**💀 Tomates secos agrietados**|Secado muy rápido|Terminar secado a la sombra|Secar más lento, menor temperatura|
> |**🐛 Gorgojos en frijoles**|Huevos antes de cosecha|Congelar 72h (si posible) o consumir rápido|Congelación preventiva|
> |**🧊 Cristales de hielo**|Temperatura <0°C|Mover a lugar más cálido|Verificar aislamiento de bodega|
> 
> > [!danger] ⚠️ **REGLA DE ORO DEL ALMACENAMIENTO** _"Una pieza podrida contamina 20. Inspeccione semanalmente y retire INMEDIATAMENTE cualquier cultivo dañado."_

### ANEXO D: Valores Nutricionales Detallados

> [!example]- 📊 **TABLA COMPLETA DE SUPERVIVENCIA**
> 
> |CULTIVO|kcal/100g|PROTEÍNA (g)|CARBOHIDRATOS (g)|GRASA (g)|FIBRA (g)|VITAMINA DESTACADA|
> |---|---|---|---|---|---|---|
> |**🥔 Papa**|77|2.0|17.0|0.1|2.2|Vitamina C (anti-escorbuto)|
> |**🍠 Batata**|86|1.6|20.1|0.1|3.0|Vitamina A (visión, inmunidad)|
> |**🌽 Maíz seco**|365|9.4|74.3|4.7|7.3|Niacina (B3)|
> |**🫘 Frijol seco**|341|21.3|62.4|1.5|15.5|Proteína + Hierro|
> |**🥕 Zanahoria**|41|0.9|9.6|0.2|2.8|Vitamina A (betacaroteno)|
> |**🍅 Tomate**|18|0.9|3.9|0.2|1.2|Vitamina C, Licopeno|
> |**🥬 Lechuga**|15|1.4|2.9|0.2|1.3|Vitamina K, Ácido fólico|
> |**🎃 Calabaza**|26|1.0|6.5|0.1|0.5|Carotenos|
> |**🧄 Ajo**|149|6.4|33.1|0.5|2.1|Alicina (antibiótico)|
> |**🧅 Cebolla**|40|1.1|9.3|0.1|1.7|Vitamina C, Quercetina|
> |**🥒 Pepino**|16|0.7|3.6|0.1|0.5|Hidratación (96% agua)|
> |**🫑 Pimiento**|31|1.0|6.0|0.3|2.1|Vitamina C (>>naranja)|
> 
> **COMBINACIONES SINÉRGICAS**:
> 
> ```
> MAÍZ + FRIJOL = PROTEÍNA COMPLETA
> (Los 9 aminoácidos esenciales)
> 
> PAPA + REPOLLO FERMENTADO = ANTI-ESCORBUTO
> (Previene escorbuto en invierno)
> 
> BATATA + VERDURAS DE HOJA = SALUD INTEGRAL
> (Calorías + Hierro + Vitamina A)
> ```