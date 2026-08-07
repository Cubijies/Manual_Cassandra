---
id: NPE-2.5.5
titulo: Cloración del Agua con Hipoclorito Casero
subtitulo: El Guardián Invisible — Protección que Permanece
tipo: Nota de Procedimiento Específico
version: 1.0-Piedra_Rosetta
estado: Validado
prioridad: CRÍTICA
tiempo_estimado: 5-10 minutos preparación + 30-60 minutos contacto
dificultad: Baja
nivel_riesgo: Medio
capitulo: 2
volumen: I
tags:
  - procedimiento-especifico
  - piedra-rosetta
  - agua
  - potabilizacion
  - desinfeccion
  - cloracion
  - hipoclorito
  - lejia
  - cloro
  - blanqueador
  - sodio
  - calcio
  - quimico
  - residual
  - proteccion
  - bacterias
  - virus
  - colera
  - tifoidea
  - disenteria
  - giardia
  - emergencia
  - supervivencia
  - ecuador
  - andes
  - almacenamiento
  - tanques
alias:
  - Cloración del Agua
  - Desinfección con Cloro
  - Purificación con Lejía
  - Tratamiento con Hipoclorito
  - Blanqueador para Agua
  - Cloro para Potabilizar
  - Lejía para Agua
fecha_creacion: 2026-01-07
fecha_modificacion: 2026-01-28
protocolo_padre: "[[PC-2.5 Potabilización de Agua - Métodos Múltiples]]"
conexiones:
  - "[[NTA-2.5.1 Indicadores de Calidad de Agua (Visual, Olfativo, Biológico)]]"
  - "[[NPE-2.5.1 Filtración con Arena y Grava (Filtro Biosand)]]"
  - "[[NPE-2.5.2 Filtración con Cerámica (Filtro de Vela)]]"
  - "[[NPE-2.5.3 Desinfección Solar (SODIS)]]"
  - "[[NPE-2.5.4 Hervido Eficiente con Estufa Rocket]]"
  - "[[PC-2.4 Almacenamiento Seguro de Agua]]"
requisitos_previos:
  - Agua clara (turbidez <5 NTU ideal, <10 NTU aceptable)
  - Fuente de hipoclorito (lejía comercial o fabricación casera)
  - Método de medición (gotero, jeringa, cuchara)
  - Conocimiento de concentración del producto
  - Pre-filtración si agua turbia [[NPE-2.5.1]] o [[NPE-2.5.2]]
bibliografia:
  - WHO - Guidelines for Drinking-water Quality, 4th Edition (2011)
  - CDC - Emergency Disinfection of Drinking Water (2020)
  - EPA - Emergency Disinfection of Drinking Water
  - UNICEF - Household Water Treatment and Safe Storage
  - Lantagne, D. - Sodium Hypochlorite Dosage for Household Water Treatment
  - "MSF - Essential Drugs and Medical Supplies: Water Treatment"
  - OPS/OMS - Guía para la Cloración del Agua en Situaciones de Emergencia
  - SENAGUA Ecuador - Normas de Calidad de Agua Potable
eficacia_documentada:
  bacterias:
    e_coli: 99.99%+ en 30 minutos con 0.5 mg/L cloro residual
    vibrio_cholerae: 99.99%+ en 10 minutos
    salmonella: 99.99%+ en 30 minutos
    shigella: 99.99%+ en 30 minutos
  virus:
    hepatitis_a: 99.9%+ en 30 minutos
    rotavirus: 99.9%+ en 30 minutos
    norovirus: 99%+ en 30 minutos
    poliovirus: 99.9%+ en 30 minutos
  protozoos:
    giardia: 99%+ en 60 minutos (quistes vulnerables)
    cryptosporidium: RESISTENTE - cloro NO es efectivo
    amebas: 99%+ en 60 minutos (formas vegetativas)
  huevos_helmintos: Parcialmente efectivo, mejor con pre-filtración
ventajas:
  - Protección RESIDUAL (sigue desinfectando durante almacenamiento)
  - Muy económico y ampliamente disponible
  - Rápido (30-60 minutos)
  - Fácil de aplicar
  - Efectivo contra bacterias y virus
  - Puede tratar grandes volúmenes
  - No requiere combustible ni electricidad
  - Sabor indica que hay protección
limitaciones:
  - NO efectivo contra Cryptosporidium
  - Eficacia reducida en agua turbia (materia orgánica consume cloro)
  - Sabor/olor puede ser rechazado
  - Requiere dosificación correcta (subdosis = no protege, sobredosis = tóxico)
  - Pierde potencia con el tiempo (especialmente en calor)
  - Puede formar subproductos si hay mucha materia orgánica
  - Requiere fuente de hipoclorito
con o_ecuador:
  productos_disponibles:
    cloro_liquido:
      - nombre: Clorox, Ajax, Magia Blanca (lejías comerciales)
        concentracion: 3-6% hipoclorito de sodio
        disponibilidad: Supermercados, tiendas, farmacias
      - nombre: Hipoclorito de sodio industrial
        concentracion: 10-12%
        disponibilidad: Ferreterías, químicas
    cloro_granulado:
      - nombre: HTH (High Test Hypochlorite)
        concentracion: 65-70% hipoclorito de calcio
        disponibilidad: Distribuidores de piscinas, ferreterías grandes
      - nombre: Cloro para piscinas
        concentracion: Variable, verificar etiqueta
        disponibilidad: Ferreterías, tiendas de piscinas
    alternativas_emergencia:
      - nombre: Electrólisis de sal (fabricación casera)
        descripcion: Producir hipoclorito con sal, agua y electricidad
        viabilidad: Ver sección de fabricación casera
  agua_tipica_ecuador:
    sierra:
      caracteristicas: Generalmente baja en materia orgánica
      dosis_tipica: 2-4 gotas de lejía 5% por litro
    costa:
      caracteristicas: Puede tener más materia orgánica
      dosis_tipica: 4-6 gotas, pre-filtrar primero
    amazonia:
      caracteristicas: Alta materia orgánica, color natural
      dosis_tipica: Necesita pre-filtración obligatoria
bibliografia_detectada:
  - Beeson_1946
  - ZrcherE_2001
  - MonterosCetalPapasNativasdelEcuadorINIAP_2011
  - MamaniMElChuoPreparacinUsoyAlmacenamiento_1978
---

# 💧 NPE-2.5.5: CLORACIÓN DEL AGUA CON HIPOCLORITO CASERO

## El Guardián Invisible — Protección que Permanece

> [!quote]- 📜 VOZ DEL PRACTICANTE
> *"El cloro tiene un superpoder que ningún otro método tiene: sigue trabajando después de que lo aplicas. El agua hervida está limpia en el momento que la hierves, pero puede contaminarse después. El agua clorada está protegida por horas, incluso días. Ese olor a piscina que algunos rechazan es el olor de la protección. Aprende a amarlo — ese olor significa que estás a salvo."*
> — Técnico de agua de MSF, después del terremoto de Pedernales, Ecuador, 2016

---

> [!summary]- 📑 Contenido de Esta Nota
>
> toc
> min_depth: 1
> max_depth: 3

---

> [!example]- 🖼️ 📍 IMAGEN 1: PORTADA
>
> ![](Pasted%20image%2020260107125809.png)

---

## 📌 RESUMEN RÁPIDO

> [!info]- ⚡ EN 30 SEGUNDOS
>
> **¿Qué es?** Desinfección del agua usando compuestos de cloro (hipoclorito de sodio o calcio) que destruyen bacterias y virus, y dejan protección residual contra recontaminación.
>
> **¿Para qué?** Producir agua segura que PERMANECE segura durante almacenamiento — ideal para tanques, bidones y reservas de agua.
>
> **¿Cuánto toma?** - Preparación: 5 minutos - Tiempo de contacto: 30-60 minutos antes de beber
>
> **¿Qué necesito?** - Fuente de cloro (lejía, hipoclorito, HTH) - Método de medición (gotero, jeringa) - Agua clara (pre-filtrar si turbia) - Recipiente limpio

---

## 🧬 CIENCIA DE LA CLORACIÓN

> [!abstract]- 🔬 CÓMO EL CLORO MATA PATÓGENOS (Expandir)
>
> ### MECANISMO DE ACCIÓN
>
> El cloro disuelto en agua forma **ácido hipocloroso (HOCl)**, una molécula pequeña que penetra las células de los microorganismos y las destruye desde adentro.
>
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║ PROCESO DE DESINFECCIÓN CON CLORO                                            ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ PASO 1: FORMACIÓN DEL AGENTE ACTIVO                                          ║
> ║ ────────────────────────────────────                                         ║
> ║                                                                              ║
> ║ Hipoclorito de sodio (NaOCl) + Agua (H₂O)                                    ║
> ║ │                                                                           ║
> ║ ▼                                                                           ║
> ║ ┌─────────────────────────────────────────┐                                 ║
> ║ │                                         │                                 ║
> ║ │ HOCl (Ácido Hipocloroso) ← ACTIVO       │                                 ║
> ║ │ +                                       │                                 ║
> ║ │ OCl⁻ (Ion Hipoclorito) ← Menos activo   │                                 ║
> ║ │                                         │                                 ║
> ║ └─────────────────────────────────────────┘                                 ║
> ║                                                                              ║
> ║ El HOCl es ~100 veces más efectivo que el OCl⁻                               ║
> ║ La proporción depende del pH del agua:                                       ║
> ║ • pH 6-7: Mayormente HOCl (mejor)                                            ║
> ║ • pH 8+: Mayormente OCl⁻ (peor)                                              ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ PASO 2: ATAQUE A LOS PATÓGENOS                                               ║
> ║ ───────────────────────────────                                              ║
> ║                                                                              ║
> ║ HOCl                                                                         ║
> ║ │                                                                           ║
> ║ ▼                                                                           ║
> ║ ┌───────────────────────────────────────────────────────────┐               ║
> ║ │                                                           │               ║
> ║ │ 1. PENETRA la membrana celular                            │               ║
> ║ │ (molécula pequeña, sin carga, pasa fácil)                 │               ║
> ║ │                                                           │               ║
> ║ │ 2. OXIDA las proteínas internas                           │               ║
> ║ │ (enzimas dejan de funcionar)                              │               ║
> ║ │                                                           │               ║
> ║ │ 3. DAÑA el ADN/ARN                                        │               ║
> ║ │ (no puede reproducirse)                                   │               ║
> ║ │                                                           │               ║
> ║ │ 4. DESTRUYE la membrana desde adentro                     │               ║
> ║ │ (célula se desintegra)                                    │               ║
> ║ │                                                           │               ║
> ║ └───────────────────────────────────────────────────────────┘               ║
> ║                                                                              ║
> ║ │                                                                           ║
> ║ ▼                                                                           ║
> ║ 💀 PATÓGENO MUERTO                                                           ║
> ║                                                                              ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```
>
> ### EL CONCEPTO DE CLORO RESIDUAL
>
> ```
> LA VENTAJA ÚNICA DEL CLORO:
>
> ┌─────────────────────────────────────────────────────────────────────────┐
> │                                                                         │
> │  CLORO AÑADIDO = CLORO CONSUMIDO + CLORO RESIDUAL                      │
> │                                                                         │
> │  Cloro consumido:                                                       │
> │  • Mata patógenos presentes                                            │
> │  • Reacciona con materia orgánica                                      │
> │  • Se "gasta" en la desinfección                                       │
> │                                                                         │
> │  Cloro residual:                                                        │
> │  • Lo que SOBRA después de la desinfección                             │
> │  • SIGUE ACTIVO en el agua                                             │
> │  • PROTEGE contra recontaminación                                      │
> │  • Es lo que da el "olor a cloro"                                      │
> │                                                                         │
> │  ════════════════════════════════════════════════════════════════════  │
> │                                                                         │
> │  ESTO ES LO QUE HACE AL CLORO ÚNICO:                                   │
> │                                                                         │
> │  • Hervido: Mata patógenos → agua puede recontaminarse                 │
> │  • SODIS: Mata patógenos → agua puede recontaminarse                   │
> │  • CLORO: Mata patógenos → SIGUE PROTEGIENDO                           │
> │                                                                         │
> │  Por eso el cloro es ideal para:                                        │
> │  • Agua almacenada (tanques, bidones)                                  │
> │  • Situaciones donde higiene de manejo es dudosa                       │
> │  • Tratamiento de grandes volúmenes                                    │
> │                                                                         │
> └─────────────────────────────────────────────────────────────────────────┘
> ```
>
> ### CLORO RESIDUAL OBJETIVO
>
> | Cloro Residual | Significado | Acción |
> | :--- | :--- | :--- |
> | **0 mg/L** | Sin protección, cloro se agotó | ❌ Redosar o usar otro método |
> | **0.1-0.2 mg/L** | Protección mínima, límite inferior | ⚠️ Aceptable pero bajo |
> | **0.2-0.5 mg/L** | **RANGO IDEAL** | ✅ Perfecto |
> | **0.5-1.0 mg/L** | Protección buena, sabor perceptible | ✅ Aceptable |
> | **1.0-2.0 mg/L** | Sabor fuerte, aún seguro | ⚠️ Alto pero seguro |
> | **>2.0 mg/L** | Sabor muy fuerte, puede irritar | ⚠️ Dejar reposar o diluir |
> | **>4.0 mg/L** | Puede causar irritación gástrica | ❌ Diluir antes de beber |

> [!example]- 🖼️ 📍 IMAGEN 2: MECANISMO DE ACCIÓN DEL CLORO
>
> ![](Pasted%20image%2020260107125937.png)

---

### ⚠️ LIMITACIÓN CRÍTICA: CRYPTOSPORIDIUM

> [!danger]- 🔴 EL CLORO NO MATA CRYPTOSPORIDIUM
>
> ```
> ┌─────────────────────────────────────────────────────────────────────────────┐
> │                                                                             │
> │ ⚠️ ADVERTENCIA CRÍTICA ⚠️                                                  │
> │                                                                             │
> │ El parásito Cryptosporidium es RESISTENTE al cloro en dosis normales.       │
> │                                                                             │
> │ • Sus quistes tienen una pared gruesa que el cloro no penetra              │
> │ • Se necesitarían dosis TAN ALTAS que serían tóxicas para humanos          │
> │ • Es causa común de diarrea en agua "tratada" con solo cloro                │
> │                                                                             │
> │ ═══════════════════════════════════════════════════════════════════════     │
> │                                                                             │
> │ SI SOSPECHAS CRYPTOSPORIDIUM (agua de ganado, heces en fuente):             │
> │                                                                             │
> │ ✅ HERVIR (100% efectivo)                                                   │
> │ ✅ FILTRAR con cerámica <1 micra + clorar (muy efectivo)                   │
> │ ✅ SODIS prolongado (efectivo)                                              │
> │ ❌ Solo clorar (NO EFECTIVO)                                                │
> │                                                                             │
> │ COMBINACIÓN RECOMENDADA EN ZONAS DE RIESGO:                                 │
> │ Filtración (NPE-2.5.1 o 2.5.2) + Cloración (esta NPE)                       │
> │                                                                             │
> └─────────────────────────────────────────────────────────────────────────────┘
> ```

---

## ⚠️ ANTES DE EMPEZAR

### Advertencias Críticas

> [!danger]- 🔴 LEE ESTO PRIMERO — SEGURIDAD Y LIMITACIONES
>
> **☠️ PELIGROS DEL CLORO:**
>
> | Riesgo | Prevención |
> | :--- | :--- |
> | **Sobredosis severa (>10 mg/L)** | Seguir dosificación exacta, nunca "a ojo" |
> | **Mezclar con ácidos/amoníaco** | ⚠️ NUNCA mezclar cloro con vinagre, limpiadores, orina → Gases tóxicos |
> | **Contacto con ojos** | Usar con cuidado, lavar inmediatamente si salpica |
> | **Ingesta de cloro concentrado** | Mantener fuera de alcance de niños, NUNCA beber sin diluir |
> | **Cloro degradado (sin efecto)** | Verificar fecha, almacenar en oscuridad y frío |
>
> **⚠️ LIMITACIONES DE LA CLORACIÓN:**
>
> | Limitación | Qué hacer |
> | :--- | :--- |
> | NO mata Cryptosporidium | Pre-filtrar O hervir si hay riesgo |
> | NO funciona en agua turbia | Pre-filtrar OBLIGATORIO si turbidez >10 NTU |
> | NO elimina químicos | Usar destilación/carbón activado |
> | Sabor puede ser rechazado | Dejar reposar destapado 30 min para disipar |
> | Pierde potencia con tiempo | Verificar concentración, almacenar bien |
>
> **🔴 REGLA DE ORO:**
>
> ```
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ "DEMASIADO POCO = NO PROTEGE"                                  │
> │ "DEMASIADO = PUEDE DAÑAR"                                      │
> │ "JUSTO LA MEDIDA = PROTECCIÓN PERFECTA"                        │
> │                                                                 │
> │ La dosificación correcta NO es opcional.                        │
> │ Aprende a medir con precisión.                                 │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```

---

### Prerrequisitos

> [!warning]- ✅ VERIFICA QUE TIENES (Expandir)
>
> ### 📦 MATERIALES ESENCIALES
>
> **Fuente de cloro (una de las siguientes):**
>
> - [ ] Lejía líquida comercial (Clorox, Ajax, etc.) — verificar concentración
> - [ ] Hipoclorito de sodio industrial
> - [ ] HTH granulado (hipoclorito de calcio)
> - [ ] Tabletas de cloro para agua
> - [ ] Sistema de electrólisis casera (ver sección fabricación)
>
> **Herramientas de medición:**
>
> - [ ] Gotero (idealmente calibrado)
> - [ ] Jeringa (sin aguja) — 5-10 mL
> - [ ] Cucharas medidoras
> - [ ] Recipiente graduado
>
> **Para verificar cloro residual (opcional pero recomendado):**
>
> - [ ] Kit de prueba de cloro (DPD o OTO) — ferreterías, piscinas
> - [ ] Papel indicador de cloro
> - [ ] O método sensorial (ver sección verificación)
>
> **Agua a tratar:**
>
> - [ ] Turbidez <10 NTU (clara, puedes ver a través)
> - [ ] Pre-filtrada si es necesario
> - [ ] Sin sospecha de contaminación química
>
> ### 🧪 IDENTIFICAR CONCENTRACIÓN DE TU CLORO
>
> ```
> LEE LA ETIQUETA DE TU PRODUCTO:
>
> ┌─────────────────────────────────────────────────────────────┐
> │                                                             │
> │ LEJÍA COMERCIAL (Clorox, Ajax, etc.)                       │
> │                                                             │
> │ Busca en la etiqueta:                                      │
> │ • "Hipoclorito de sodio: X%"                               │
> │ • "Cloro activo: X%"                                       │
> │ • "Sodium Hypochlorite: X%"                                │
> │                                                             │
> │ Concentraciones típicas:                                   │
> │ ┌────────────────────────────────────────────────────┐     │
> │ │ Lejía doméstica estándar    │ 3-6% (típico 5%)    │     │
> │ │ Lejía "ultra" o concentrada │ 6-8%                │     │
> │ │ Hipoclorito industrial      │ 10-12%              │     │
> │ └────────────────────────────────────────────────────┘     │
> │                                                             │
> │ ⚠️ SI NO DICE LA CONCENTRACIÓN:                           │
> │ Asumir 5% para lejía doméstica normal                      │
> │ Hacer prueba de olor en agua tratada para verificar        │
> │                                                             │
> └─────────────────────────────────────────────────────────────┘
>
> ┌─────────────────────────────────────────────────────────────┐
> │                                                             │
> │ HTH / CLORO GRANULADO                                      │
> │                                                             │
> │ Busca en el empaque:                                       │
> │ • "Hipoclorito de calcio: X%"                              │
> │ • "Available chlorine: X%"                                 │
> │ • "Ca(OCl)₂: X%"                                           │
> │                                                             │
> │ Concentraciones típicas:                                   │
> │ ┌────────────────────────────────────────────────────┐     │
> │ │ HTH de alta calidad         │ 65-70%              │     │
> │ │ Cloro para piscinas         │ 40-70% (variable)   │     │
> │ │ Cloro industrial            │ 25-65%              │     │
> │ └────────────────────────────────────────────────────┘     │
> │                                                             │
> └─────────────────────────────────────────────────────────────┘
> ```

> [!example]- 🖼️ 📍 IMAGEN 3: CONCEPTO DE CLORO RESIDUAL
>
> ![](Pasted%20image%2020260107154434.png)

---

### 🔄 Alternativas por Nivel de Recursos

> [!abstract]- 📊 MATRIZ DE ALTERNATIVAS ALFA/BETA/GAMMA (Expandir)
>
> | Elemento | 🔵 Alfa (Ideal) | 🟡 Beta (Limitado) | 🔴 Gamma (Primitivo) |
> | :--- | :--- | :--- | :--- |
> | **Fuente de cloro** | Lejía comercial con concentración conocida | HTH granulado de piscinas | Electrólisis casera de sal |
> | **Medición** | Jeringa graduada + gotero calibrado | Gotero estándar con conteo | Cucharas calibradas manualmente |
> | **Verificación residual** | Kit DPD con comparador de color | Papel indicador de cloro | Método sensorial (olor/sabor) |
> | **Almacenamiento cloro** | Botella oscura, refrigerado | Botella original, lugar fresco | Producción fresca frecuente |
> | **Pre-filtración** | Filtro cerámico [[NPE-2.5.2]] | Filtro de arena [[NPE-2.5.1]] | Sedimentación + tela |
> | **Recipiente de agua** | Tanque con tapa y grifo | Bidón con tapa | Cualquier recipiente tapado |
>
> ---
>
> ### 📋 PRODUCTOS DISPONIBLES EN ECUADOR
>
> | Producto | Dónde conseguir | Concentración típica | Costo aproximado |
> | :--- | :--- | :--- | :--- |
> | **Clorox/Ajax (lejía)** | Supermercados, tiendas | 5-6% | $1-2 / litro |
> | **Lejía genérica** | Tiendas de barrio | 3-5% | $0.50-1 / litro |
> | **HTH granulado** | Ferreterías, piscinas | 65-70% | $5-15 / kg |
> | **Cloro líquido industrial** | Químicas, ferreterías grandes | 10-12% | $3-8 / galón |
> | **Tabletas potabilizadoras** | Farmacias, camping stores | Dosificadas | $5-15 / caja |
> | **Sal para electrólisis** | Cualquier tienda | N/A | $0.50-1 / kg |

---

## 📊 TIPOS DE CLORO Y SUS CARACTERÍSTICAS

> [!info]- 📋 COMPARATIVA DE FUENTES DE CLORO (Expandir)
>
> ### TABLA COMPARATIVA
>
> | Característica | Lejía Líquida (NaOCl) | HTH Granulado (Ca(OCl)₂) | Electrólisis Casera |
> | :--- | :--- | :--- | :--- |
> | **Concentración** | 3-12% | 40-70% | 0.5-1% (diluido) |
> | **Forma** | Líquido | Polvo/gránulos | Líquido |
> | **Estabilidad** | Pierde 50% en 6 meses | Estable 1-2 años si seco | Usar en 24-48h |
> | **Facilidad de uso** | Muy fácil (directo) | Requiere disolución | Requiere equipo |
> | **Disponibilidad** | Muy alta | Media | Autosuficiente |
> | **Costo** | Bajo | Medio | Muy bajo (solo sal+electricidad) |
> | **Almacenamiento** | Oscuro, fresco, <6 meses | Seco, sellado, años | No almacenable |
> | **Riesgo de sobredosis** | Medio | Alto (muy concentrado) | Bajo |
>
> ### DIAGRAMA DE DECISIÓN: QUÉ CLORO USAR
>
> ```mermaid
> flowchart TB
> start{{"¿Qué tienes<br/>disponible?"}}
> lejia["LEJÍA LÍQUIDA<br/>(Clorox, Ajax, etc.)"]
> hth["HTH GRANULADO<br/>(cloro de piscinas)"]
> nada["NO TENGO<br/>CLORO COMERCIAL"]
>
> usar_lejia["Usar directamente<br/>Ver tabla de dosis<br/>por concentración"]
> disolver_hth["Preparar SOLUCIÓN MADRE<br/>7g HTH en 1L agua<br/>= ~5% solución"]
> electrolisis["FABRICAR con<br/>electrólisis de sal<br/>(ver sección)"]
>
> verificar["¿Tienes<br/>electricidad<br/>y sal?"]
>
> hervir["Usar otro método:<br/>HERVIDO (NPE-2.5.4)<br/>SODIS (NPE-2.5.3)"]
>
> start --> lejia
> start --> hth
> start --> nada
>
> lejia --> usar_lejia
> hth --> disolver_hth
> nada --> verificar
>
> verificar -->|SÍ| electrolisis
> verificar -->|NO| hervir
>
> usar_lejia --> FIN["Aplicar según<br/>tabla de dosis"]
> disolver_hth --> FIN
> electrolisis --> FIN
>
> style FIN fill:#90EE90
> style hervir fill:#FFFFE0
> ```
>
> ### PREPARACIÓN DE SOLUCIÓN MADRE CON HTH
>
> Si tienes HTH granulado (65-70%), prepara una "solución madre" al 1% para facilitar la dosificación:
>
> ```
> PREPARACIÓN DE SOLUCIÓN MADRE 1%:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ INGREDIENTES:                                                  │
> │ • 15 gramos de HTH (65-70%)                                   │
> │ • 1 litro de agua limpia                                      │
> │                                                                 │
> │ PROCEDIMIENTO:                                                 │
> │ 1. Medir 15g de HTH (≈ 1 cucharada sopera rasa)               │
> │ 2. Añadir a 1 litro de agua                                   │
> │ 3. Mezclar bien hasta disolver completamente                  │
> │ 4. Dejar reposar 30 min (puede quedar sedimento blanco)       │
> │ 5. Usar el líquido claro, no el sedimento                     │
> │                                                                 │
> │ RESULTADO: Solución ~1% de cloro activo                       │
> │                                                                 │
> │ DOSIS: 3-6 gotas por litro de agua a tratar                   │
> │        (similar a lejía comercial al 5%)                      │
> │                                                                 │
> │ VIDA ÚTIL: 1-2 semanas en recipiente oscuro y tapado          │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
>
> ⚠️ PRECAUCIÓN:
> • HTH en polvo es muy concentrado y corrosivo
> • Usar guantes y evitar inhalar
> • Almacenar en lugar seco, lejos de ácidos
> • Nunca mezclar HTH seco directamente al agua de consumo
> ```

> [!example]- 🖼️ 📍 IMAGEN 4: TIPOS DE CLORO DISPONIBLES
>
> ![](Pasted%20image%2020260107154748.png)

## 📋 PROCEDIMIENTO

### Fase 1: PREPARACIÓN Y DOSIFICACIÓN

> [!note] ⏱️ Tiempo estimado: 5-10 minutos

---

#### 📊 PASO 1.1: Tablas Maestras de Dosificación

> [!danger]- 📋 TABLA DE DOSIS SEGÚN CONCENTRACIÓN DE CLORO — MEMORIZAR (Expandir)
>
> ### TABLA PRINCIPAL: GOTAS POR LITRO DE AGUA CLARA
>
> **Para agua CLARA (turbidez <10 NTU, puedes ver a través):**
>
> | Concentración del Cloro | Gotas por 1 Litro | Gotas por 5 Litros | Gotas por 20 Litros |
> | :--- | :--- | :--- | :--- |
> | **1%** (solución madre casera) | 10 gotas | 50 gotas (1 cucharadita) | 200 gotas (4 cucharaditas) |
> | **3%** (lejía diluida) | 3-4 gotas | 15-20 gotas | 60-80 gotas |
> | **4%** (lejía económica) | 2-3 gotas | 12-15 gotas | 48-60 gotas |
> | **5%** (lejía estándar) | **2 gotas** | **10 gotas** | **40 gotas** |
> | **6%** (lejía Clorox típica) | 2 gotas | 8-10 gotas | 32-40 gotas |
> | **8%** (lejía concentrada) | 1-2 gotas | 6-8 gotas | 24-32 gotas |
> | **10%** (hipoclorito industrial) | 1 gota | 5 gotas | 20 gotas |
> | **12%** (hipoclorito industrial) | 1 gota | 4 gotas | 16 gotas |
>
> ```
> ╔═══════════════════════════════════════════════════════════════════════╗
> ║                                                                       ║
> ║ 🎯 REGLA FÁCIL DE RECORDAR PARA LEJÍA ESTÁNDAR (5-6%):               ║
> ║                                                                       ║
> ║ ┌─────────────────────────────────────────────────────────────┐     ║
> ║ │                                                             │     ║
> ║ │ 2 GOTAS POR LITRO → Agua clara                             │     ║
> ║ │ 4 GOTAS POR LITRO → Agua algo turbia                       │     ║
> ║ │                                                             │     ║
> ║ │ Esperar 30-60 minutos antes de beber                       │     ║
> ║ │                                                             │     ║
> ║ └─────────────────────────────────────────────────────────────┘     ║
> ║                                                                       ║
> ╚═══════════════════════════════════════════════════════════════════════╝
> ```
>
> ---
>
> ### TABLA PARA AGUA TURBIA O CONTAMINADA
>
> **Para agua TURBIA (turbidez 10-30 NTU) — DOBLAR LA DOSIS:**
>
> | Concentración del Cloro | Gotas por 1 Litro | Gotas por 5 Litros | Gotas por 20 Litros |
> | :--- | :--- | :--- | :--- |
> | **1%** | 20 gotas | 100 gotas | 400 gotas |
> | **3%** | 6-8 gotas | 30-40 gotas | 120-160 gotas |
> | **5%** (lejía estándar) | **4 gotas** | **20 gotas** | **80 gotas** |
> | **6%** | 3-4 gotas | 16-20 gotas | 64-80 gotas |
> | **10%** | 2 gotas | 10 gotas | 40 gotas |
>
> > [!warning] ⚠️ AGUA MUY TURBIA (>30 NTU)
> >
> > **NO clorar directamente.** Pre-filtrar primero usando:
> >
> > - [[NPE-2.5.1 Filtración con Arena y Grava]]
> > - [[NPE-2.5.2 Filtración con Cerámica]]
> > - Sedimentación 2-24 horas
> > - Tela doblada 8+ capas
>
> ---
>
> ### TABLA PARA VOLÚMENES GRANDES (Tanques, Cisternas)
>
> **Usando lejía al 5%:**
>
> | Volumen | Agua Clara | Agua Turbia | Notas |
> | :--- | :--- | :--- | :--- |
> | 100 litros | 2 mL (½ cucharadita) | 4 mL (1 cucharadita) | Tanque pequeño |
> | 200 litros | 4 mL (1 cucharadita) | 8 mL (2 cucharaditas) | Tanque familiar |
> | 500 litros | 10 mL (2 cucharaditas) | 20 mL (4 cucharaditas) | Tanque mediano |
> | 1000 litros (1 m³) | 20 mL (4 cucharaditas) | 40 mL (8 cucharaditas) | Cisterna |
> | 5000 litros | 100 mL (½ taza) | 200 mL (1 taza) | Reservorio comunitario |
>
> ```
> CONVERSIONES ÚTILES:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ 1 gota estándar     ≈  0.05 mL                                 │
> │ 20 gotas            ≈  1 mL                                    │
> │ 1 cucharadita (5mL) ≈  100 gotas                               │
> │ 1 cucharada (15mL)  ≈  300 gotas                               │
> │ 1 tapita de lejía   ≈  5-10 mL (verificar tamaño)              │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> ---
>
> ### TABLA DE DOSIS CON HTH GRANULADO (65-70%)
>
> **HTH es MUY CONCENTRADO — Usar con extrema precaución:**
>
> | Volumen de Agua | HTH Directo (gramos) | Mejor: Usar Solución Madre 1% |
> | :--- | :--- | :--- |
> | 20 litros | 0.04 g (impreciso) | 40 gotas de solución 1% |
> | 100 litros | 0.2 g (punta de cuchillo) | 1 cucharadita de sol. 1% |
> | 1000 litros | 2 g (½ cucharadita rasa) | 10 cucharaditas de sol. 1% |
> | 10,000 litros | 20 g (4 cucharaditas) | Solución directa |
>
> > [!tip] 💡 RECOMENDACIÓN
> >
> > Siempre preparar SOLUCIÓN MADRE al 1% con HTH (15g/L).  
> > Es más seguro y preciso que usar HTH directo.

> [!example]- 🖼️ 📍 IMAGEN 5: TABLA VISUAL DE DOSIFICACIÓN
>
> ![](Pasted%20image%2020260107155245.png)

---

#### 🧪 PASO 1.2: Calibración de Goteros y Medidores

> [!abstract]- 📋 CÓMO CALIBRAR TUS HERRAMIENTAS DE MEDICIÓN (Expandir)
>
> ### EL PROBLEMA DE LAS "GOTAS"
>
> No todas las gotas son iguales:
>
> ```
> VARIACIÓN EN TAMAÑO DE GOTAS:
>
> Gotero de farmacia    Botella de lejía     Tapa perforada
> (gotas pequeñas)      (gotas medianas)     (gotas grandes)
>
>       │                    │                     │
>       ●                    ●                     ●
>     0.03 mL             0.05 mL               0.1 mL
>
> Una "gota" puede variar de 0.03 a 0.1 mL
> Esto significa que la dosis puede variar 3x
>
> SOLUCIÓN: Calibrar TU gotero específico
> ```
>
> ### PROCEDIMIENTO DE CALIBRACIÓN
>
> ```
> CALIBRAR TU GOTERO:
>
> MATERIALES:
> • Tu gotero o botella de lejía
> • Jeringa de 5-10 mL (de farmacia)
> • Vaso pequeño
>
> PROCEDIMIENTO:
>
> 1. Contar exactamente 20 gotas de tu gotero
>    en el vaso
>
>       │ │
>       │●│ ← Gotas cayendo
>       │ │
>        ↓
>    ┌─────────┐
>    │ ● ● ● ● │
>    │ ● ● ● ● │ ← Contar: 1, 2, 3... 20
>    └─────────┘
>
> 2. Aspirar el líquido con la jeringa
>
> 3. Leer el volumen en mL
>
>    ┌──────────────────────────────────┐
>    │  Si 20 gotas = 1.0 mL           │
>    │  → Tus gotas son estándar (0.05) │
>    │  → Usar tabla normal             │
>    │                                  │
>    │  Si 20 gotas = 0.6 mL           │
>    │  → Tus gotas son pequeñas       │
>    │  → Aumentar cantidad 1.5x        │
>    │                                  │
>    │  Si 20 gotas = 2.0 mL           │
>    │  → Tus gotas son grandes        │
>    │  → Reducir cantidad a la mitad  │
>    └──────────────────────────────────┘
>
> 4. Anotar tu factor de corrección
>    para usarlo siempre
> ```
>
> ### TABLA DE AJUSTE SEGÚN CALIBRACIÓN
>
> | Si 20 gotas miden: | Tus gotas son: | Factor de ajuste |
> | :--- | :--- | :--- |
> | 0.5-0.7 mL | Pequeñas | Usar 1.5x las gotas indicadas |
> | 0.8-1.2 mL | Estándar | Usar dosis normal |
> | 1.3-1.7 mL | Grandes | Usar 0.75x las gotas indicadas |
> | 1.8-2.5 mL | Muy grandes | Usar 0.5x las gotas indicadas |
>
> ### ALTERNATIVA: USAR JERINGA
>
> ```
> MÉTODO MÁS PRECISO — JERINGA:
>
> Comprar jeringa de insulina o de 5mL en farmacia
> (sin aguja, solo el cuerpo de la jeringa)
>
> ┌─────────────────────────────────────┐
> │                                     │
> │ CONVERSIÓN PARA LEJÍA 5%:          │
> │                                     │
> │ 0.1 mL = 2 gotas  → 1 litro agua   │
> │ 0.5 mL            → 5 litros agua  │
> │ 1.0 mL            → 10 litros agua │
> │ 2.0 mL            → 20 litros agua │
> │                                     │
> └─────────────────────────────────────┘
>
> La jeringa elimina la variabilidad de las gotas
> ```

---

### Fase 2: APLICACIÓN DEL CLORO

> [!note] ⏱️ Tiempo estimado: 2-5 minutos + 30-60 minutos de espera

---

#### 💧 PASO 2.1: Procedimiento de Cloración Paso a Paso

> [!tip]- 📋 PROCEDIMIENTO COMPLETO DE CLORACIÓN (Expandir)
>
> ### DIAGRAMA DE FLUJO DEL PROCESO
>
> ```mermaid
> flowchart TB
> A["1️⃣ EVALUAR<br/>el agua"] --> B{{"¿Agua clara?<br/>(<10 NTU)"}}
>
> B -->|SÍ| C["2️⃣ CALCULAR<br/>dosis según tabla"]
> B -->|NO| PRE["PRE-FILTRAR<br/>primero"]
> PRE --> B
>
> C --> D["3️⃣ MEDIR<br/>cloro con gotero/jeringa"]
> D --> E["4️⃣ AÑADIR<br/>cloro al agua"]
> E --> F["5️⃣ MEZCLAR<br/>bien (30 seg)"]
> F --> G["6️⃣ ESPERAR<br/>30-60 minutos"]
> G --> H["7️⃣ VERIFICAR<br/>cloro residual"]
>
> H --> I{{"¿Huele a cloro<br/>suavemente?"}}
> I -->|SÍ| J["✅ AGUA LISTA<br/>para consumo"]
> I -->|NO| K["Añadir más cloro<br/>esperar 15 min más"]
> K --> H
>
> style J fill:#90EE90
> style PRE fill:#FFFFE0
> ```
>
> ---
>
> ### PASO A PASO DETALLADO
>
> **PASO 1: Evaluar el agua**
>
> ```
> PRUEBA VISUAL RÁPIDA:
>
>      ┌───────┐
>      │       │     ← Llenar vaso o botella
>      │ ░░░░░ │        transparente
>      │ ░░░░░ │
>      └───────┘
>          │
>          ▼
>      ┌───────────────────────────────────────────────────┐
>      │  O DE PRUEBA - ¿Puedes leer esto a través    │
>      │ del agua? Si puedes leer claramente, el agua    │
>      │ está suficientemente clara para clorar.          │
>      └───────────────────────────────────────────────────┘
>
> ✅ Puedes leer → Clorar directamente
> ⚠️ Apenas legible → Clorar con dosis doble
> ❌ No puedes leer → Pre-filtrar primero
> ```
>
> **PASO 2: Calcular dosis**
>
> ```
> EJEMPLO PARA LEJÍA AL 5%:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ Tengo: 10 litros de agua CLARA                                │
> │ Lejía: 5% (Clorox estándar)                                   │
> │                                                                 │
> │ Tabla dice: 2 gotas por litro (agua clara)                    │
> │                                                                 │
> │ Cálculo: 10 litros × 2 gotas = 20 GOTAS                       │
> │                                                                 │
> │ O usando jeringa: 10 litros × 0.1 mL = 1.0 mL                 │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> **PASO 3: Medir el cloro**
>
> ```
> TÉCNICA CORRECTA DE GOTEO:
>
> CORRECTO:                    INCORRECTO:
>
>     ┌─┐                          ┌─┐
>     │ │                          │ │
>     │ │ ← Vertical              │ │╲ ← Inclinado
>     │ │                          │ │ ╲
>     └●┘                          └─┘
>      │                            ╲
>      ▼ Gota cae limpia             ╲ Gotas irregulares
>      ●
>
> • Mantener gotero VERTICAL
> • Contar cada gota en voz alta
> • No apretar muy fuerte (gotas consistentes)
> ```
>
> **PASO 4: Añadir cloro al agua**
>
> ```
> TÉCNICA DE ADICIÓN:
>
>      Gotero
>       │ │
>       │●│
>       │ │
>        ↓
> ┌─────────────────────┐
> │ ░░░░░░░●░░░░░░░░░░░ │ ← Dejar caer en el centro
> │ ░░░░░░░░░░░░░░░░░░░ │   del recipiente
> │ ░░░░░░░░░░░░░░░░░░░ │
> │ ░░░░░░░░░░░░░░░░░░░ │
> └─────────────────────┘
>
> ⚠️ No tocar el gotero con el agua
>    (evitar contaminación del cloro)
> ```
>
> **PASO 5: Mezclar bien**
>
> ```
> TÉCNICAS DE MEZCLADO:
>
> RECIPIENTE PEQUEÑO (1-20L):    TANQUE GRANDE:
>
> ┌─────────────────┐            ┌─────────────────────┐
> │      ↻          │            │                     │
> │    ╱   ╲        │            │    ===○===          │ ← Palo largo
> │   │     │       │            │       │             │   para mezclar
> │    ╲   ╱        │            │       ▼             │
> │      ↺          │            │    ↻     ↺          │
> └─────────────────┘            │   ╱         ╲       │
>   Revolver con cuchara         │  │     ↓     │      │
>   o agitar recipiente          │   ╲         ╱       │
>   por 30 segundos              │      ↻   ↺          │
>                                └─────────────────────┘
>
> Objetivo: Distribuir el cloro UNIFORMEMENTE
> en todo el volumen de agua
> ```
>
> **PASO 6: Tiempo de contacto**
>
> ```
> TIEMPOS DE ESPERA REQUERIDOS:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ AGUA CLARA + Temperatura ambiente (>20°C):                     │
> │ ════════════════════════════════════════                       │
> │                                                                 │
> │      ⏱️ 30 MINUTOS mínimo                                      │
> │                                                                 │
> │ ─────────────────────────────────────────────────────────      │
> │                                                                 │
> │ AGUA TURBIA o Temperatura fría (<15°C):                        │
> │ ════════════════════════════════════════                       │
> │                                                                 │
> │      ⏱️ 60 MINUTOS mínimo                                      │
> │                                                                 │
> │ ─────────────────────────────────────────────────────────      │
> │                                                                 │
> │ PÁRAMOS / Agua muy fría (<10°C):                               │
> │ ════════════════════════════════                               │
> │                                                                 │
> │      ⏱️ 2 HORAS recomendado                                    │
> │      (el frío reduce eficacia del cloro)                       │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
>
> DURANTE LA ESPERA:
> • Mantener recipiente TAPADO
> • No usar el agua
> • Dejar en lugar sombreado (UV degrada cloro)
> ```

> [!example]- 🖼️ 📍 IMAGEN 6: TÉCNICA CORRECTA DE GOTEO
>
> ![](Pasted%20image%2020260107155536.png)

---

#### 🔍 PASO 2.2: Verificación de Cloro Residual

> [!warning]- 📋 MÉTODOS PARA VERIFICAR QUE EL CLORO FUNCIONÓ (Expandir)
>
> ### ¿POR QUÉ VERIFICAR?
>
> ```
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ Después del tiempo de contacto, DEBE quedar cloro residual:    │
> │                                                                 │
> │ ✅ SI hay cloro residual (0.2-1.0 mg/L):                       │
> │ • Todo el cloro necesario para matar patógenos fue usado        │
> │ • Y SOBRÓ para proteger el agua                                 │
> │ • Agua SEGURA                                                   │
> │                                                                 │
> │ ❌ SI NO hay cloro residual (0 mg/L):                           │
> │ • El cloro se agotó reaccionando con materia orgánica          │
> │ • Puede que NO haya matado todos los patógenos                  │
> │ • Agua INSEGURA — añadir más cloro                              │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> ### MÉTODO 1: PRUEBA DEL OLOR (Sin equipo)
>
> ```
> PRUEBA SENSORIAL DE CLORO:
>
> 1. Después del tiempo de contacto, abrir el recipiente
>
> 2. Acercar nariz a unos 10 cm y oler suavemente
>
>        👃
>        │
>        │  ~10 cm
>        │
>     ┌──────┐
>     │~~~~~~│ ← Superficie del agua
>     │      │
>     └──────┘
>
> 3. Interpretar el olor:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ 👃 NO huele a nada                                             │
> │    → ❌ Sin cloro residual                                     │
> │    → Añadir la mitad de la dosis original y esperar 15 min    │
> │                                                                 │
> │ 👃 Olor MUY SUAVE a cloro/piscina                             │
> │    → ✅ PERFECTO (0.2-0.5 mg/L probable)                       │
> │    → Agua lista para consumir                                  │
> │                                                                 │
> │ 👃 Olor MODERADO a cloro                                       │
> │    → ✅ BIEN (0.5-1.0 mg/L probable)                           │
> │    → Agua segura, sabor notable pero aceptable                │
> │                                                                 │
> │ 👃 Olor FUERTE a cloro                                         │
> │    → ⚠️ EXCESO (>1.0 mg/L probable)                           │
> │    → Seguro pero desagradable                                  │
> │    → Dejar reposar destapado 30 min o diluir                  │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> ### MÉTODO 2: PRUEBA DEL SABOR (Sin equipo)
>
> ```
> PRUEBA DE SABOR — SOLO SI PASÓ PRUEBA DE OLOR:
>
> 4. Si el agua huele a cloro (aunque sea suave),
>    tomar un PEQUEÑO sorbo
>
> 5. Evaluar:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ 👅 Sabor normal, casi no perceptible                           │
> │    → ✅ Cloro residual bajo (0.2-0.3 mg/L)                     │
> │    → Ideal para consumo                                        │
> │                                                                 │
> │ 👅 Sabor ligeramente a cloro/piscina                           │
> │    → ✅ Cloro residual adecuado (0.3-0.5 mg/L)                 │
> │    → Normal, seguro                                            │
> │                                                                 │
> │ 👅 Sabor notable a cloro, pero bebible                         │
> │    → ✅ Cloro residual alto (0.5-1.0 mg/L)                     │
> │    → Seguro, puede dejar reposar para reducir                 │
> │                                                                 │
> │ 👅 Sabor muy fuerte, desagradable                              │
> │    → ⚠️ Exceso de cloro (>1.0 mg/L)                           │
> │    → Dejar reposar destapado 1-2 horas                        │
> │    → O añadir más agua sin tratar para diluir                 │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> ### MÉTODO 3: KIT DE PRUEBA DPD/OTO (Con equipo)
>
> ```
> USO DE KIT COMPARADOR DE CLORO:
>
> Estos kits se consiguen en:
> • Tiendas de piscinas
> • Ferreterías grandes
> • Distribuidores de químicos
> • Farmacias (a veces)
>
> TIPOS:
> ┌────────────────────────────────────────────────────────────────┐
> │                                                                │
> │ OTO (Ortotolidina) — Más común, más barato                    │
> │ • Color amarillo = cloro total                                │
> │ • Fácil de usar                                               │
> │ • Menos preciso                                               │
> │                                                                │
> │ DPD (Dietil-p-fenilendiamina) — Más preciso                   │
> │ • Color rosado/magenta = cloro libre                          │
> │ • Diferencia cloro libre vs combinado                         │
> │ • Preferido para agua potable                                 │
> │                                                                │
> └────────────────────────────────────────────────────────────────┘
>
> PROCEDIMIENTO TÍPICO:
>
> 6. Llenar cubeta del kit con agua tratada
>
>    ┌─────┐
>    │░░░░░│ ← Hasta la marca
>    │░░░░░│
>    └─────┘
>
> 7. Añadir gotas del reactivo (según instrucciones)
>
>    ┌─────┐
>    │░░●░░│ ← Reactivo
>    │░░░░░│
>    └─────┘
>
> 8. Tapar y agitar
>
> 9. Comparar color con la escala del kit
>
>    ESCALA DE COLOR (DPD):
>
>    Sin color   Rosa pálido   Rosa medio   Rosa fuerte   Magenta
>       │            │             │             │           │
>       ▼            ▼             ▼             ▼           ▼
>    ┌─────┐     ┌─────┐       ┌─────┐       ┌─────┐     ┌─────┐
>    │     │     │░░░░░│       │▒▒▒▒▒│       │▓▓▓▓▓│     │█████│
>    └─────┘     └─────┘       └─────┘       └─────┘     └─────┘
>     0 mg/L     0.2 mg/L     0.5 mg/L      1.0 mg/L    2.0 mg/L
>
>     ❌         ✅            ✅            ✅           ⚠️
>   Redosar    IDEAL         BIEN          BIEN        ALTO
> ```
>
> ### ESCALA DE CLORO RESIDUAL Y ACCIONES
>
> | Cloro Residual | Significado | Acción |
> | :--- | :--- | :--- |
> | **0 mg/L** | Sin protección | ❌ Añadir más cloro, esperar 15 min |
> | **0.1 mg/L** | Límite inferior | ⚠️ Aceptable para consumo inmediato |
> | **0.2-0.5 mg/L** | **RANGO IDEAL** | ✅ Perfecto para consumo y almacenamiento |
> | **0.5-1.0 mg/L** | Buena protección | ✅ Seguro, sabor perceptible |
> | **1.0-2.0 mg/L** | Protección alta | ⚠️ Seguro, sabor fuerte — dejar reposar |
> | **>2.0 mg/L** | Exceso | ⚠️ Diluir o dejar reposar destapado 1-2h |

> [!example]- 🖼️ 📍 IMAGEN 7: ESCALA DE VERIFICACIÓN DE CLORO RESIDUAL
>
> ![](Pasted%20image%2020260107155809.png)

---

### Fase 3: SITUACIONES ESPECIALES

> [!note] ⏱️ Tiempos variables según situación

---

#### 🏠 PASO 3.1: Cloración de Tanques y Reservorios

> [!abstract]- 📋 TRATAMIENTO DE GRANDES VOLÚMENES (Expandir)
>
> ### CLORACIÓN DE TANQUES DOMÉSTICOS
>
> ```
> PROCESO PARA TANQUE DE AGUA (200-1000L):
>
>                ┌──────────────────┐
>                │ ENTRADA DE AGUA  │
>                │       ↓          │
> ┌──────────────┼──────────────────┼──────────────┐
> │              │                  │              │
> │              ▼                  │              │
> │    ┌────────────────────┐       │              │
> │    │                    │       │              │
> │    │    ● ← Punto de    │       │              │
> │    │      adición de    │       │              │
> │    │      cloro         │       │              │
> │    │                    │       │              │
> │    │   ░░░░░░░░░░░░░░░  │       │              │
> │    │   ░░░░░░░░░░░░░░░  │       │ ← Tanque     │
> │    │   ░░░░░░░░░░░░░░░  │       │   elevado    │
> │    │   ░░░░░░░░░░░░░░░  │       │              │
> │    └────────────────────┘       │              │
> │              │                  │              │
> │              ▼                  │              │
> │         SALIDA A CASA          │              │
> └────────────────────────────────────────────────┘
>
> PROCEDIMIENTO:
>
> 1. MEDIR volumen del tanque (Largo × Ancho × Alto en metros × 1000 = Litros)
>
> 2. CALCULAR dosis:
>    • Lejía 5%: 2 mL por cada 100 litros (agua clara)
>    • Lejía 5%: 4 mL por cada 100 litros (agua turbia)
>
> 3. AÑADIR cloro preferiblemente cuando el tanque se está llenando
>    (el flujo de entrada ayuda a mezclar)
>
> 4. SI el tanque ya está lleno:
>    • Añadir cloro por la tapa superior
>    • Mezclar con palo largo si es posible
>    • Esperar 2-4 horas antes de usar
>
> 5. VERIFICAR cloro residual en la salida
> ```
>
> ### TABLA DE DOSIS PARA TANQUES COMUNES
>
> | Tamaño Tanque | Lejía 5% (agua clara) | Lejía 5% (agua turbia) |
> | :--- | :--- | :--- |
> | 200 L (típico doméstico) | 4 mL (1 cucharadita) | 8 mL (2 cucharaditas) |
> | 500 L | 10 mL (2 cucharaditas) | 20 mL (4 cucharaditas) |
> | 1000 L (1 m³) | 20 mL (4 cucharaditas) | 40 mL (3 cucharadas) |
> | 2500 L | 50 mL (3 cucharadas) | 100 mL (½ taza) |
> | 5000 L | 100 mL (½ taza) | 200 mL (1 taza) |
>
> ### SUPERCLORACIÓN (Limpieza de Tanques Contaminados)
>
> ```
> CUÁNDO SUPERCLORAR:
>
> • Tanque nuevo (antes de primer uso)
> • Después de reparación
> • Después de contaminación visible (animal muerto, inundación)
> • Olor o sabor anormal persistente
> • Cada 6-12 meses como mantenimiento
>
> PROCEDIMIENTO DE SUPERCLORACIÓN:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ DOSIS: 50 mg/L de cloro (10× la dosis normal)                  │
> │                                                                 │
> │ Para lejía 5%:                                                 │
> │ • 100 mL por cada 100 litros de agua                           │
> │ • (1 taza por cada 100 litros)                                 │
> │                                                                 │
> │ PROCEDIMIENTO:                                                  │
> │ 1. Vaciar tanque si está muy sucio, fregar paredes             │
> │ 2. Llenar con agua                                             │
> │ 3. Añadir cloro en dosis alta                                  │
> │ 4. Mezclar bien                                                │
> │ 5. Dejar actuar 12-24 HORAS                                    │
> │ 6. VACIAR COMPLETAMENTE                                        │
> │ 7. Enjuagar 1-2 veces                                          │
> │ 8. Llenar con agua fresca y clorar normalmente                 │
> │                                                                 │
> │ ⚠️ El agua de supercloración NO ES PARA BEBER                 │
> │    Puede usarse para desinfectar pisos, letrinas, etc.        │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```

> [!example]- 🖼️ 📍 IMAGEN 8: CLORACIÓN DE TANQUES
>
> ![](Pasted%20image%2020260107160246.png)

---

#### 🆘 PASO 3.2: Cloración de Emergencia Post-Desastre

> [!danger]- 📋 PROTOCOLO DE EMERGENCIA (Expandir)
>
> ### ESCENARIOS DE EMERGENCIA EN ECUADOR
>
> | Emergencia | Riesgo Específico | Prioridad Cloración |
> | :--- | :--- | :--- |
> | **Terremoto** | Rotura de tuberías, mezcla agua/aguas negras | 🔴 CRÍTICA |
> | **Inundación** | Contaminación fecal generalizada | 🔴 CRÍTICA |
> | **Erupción volcánica** | Ceniza contamina fuentes, química + biológica | 🟠 ALTA + filtrar |
> | **Deslizamiento** | Turbiedad extrema, contaminación | 🟠 ALTA + sedimentar primero |
> | **Epidemia** | Agua puede ser vector de contagio | 🔴 CRÍTICA |
>
> ### DOSIS DE EMERGENCIA (Cuando Hay Duda)
>
> ```
> ╔═══════════════════════════════════════════════════════════════════════╗
> ║                                                                       ║
> ║ EN EMERGENCIA, CUANDO NO PUEDES EVALUAR BIEN EL AGUA:                ║
> ║                                                                       ║
> ║ ┌───────────────────────────────────────────────────────────────┐   ║
> ║ │                                                               │   ║
> ║ │ DUPLICAR LA DOSIS NORMAL                                      │   ║
> ║ │                                                               │   ║
> ║ │ Lejía 5%: 4 gotas por litro (en vez de 2)                    │   ║
> ║ │                                                               │   ║
> ║ │ TIEMPO DE CONTACTO: 60 minutos mínimo                        │   ║
> ║ │                                                               │   ║
> ║ └───────────────────────────────────────────────────────────────┘   ║
> ║                                                                       ║
> ║ El sabor será más fuerte, pero es mejor que enfermarse.             ║
> ║ Si el sabor es insoportable, dejar reposar destapado 30 min.       ║
> ║                                                                       ║
> ╚═══════════════════════════════════════════════════════════════════════╝
> ```
>
> ### ÁRBOL DE DECISIÓN POST-DESASTRE
>
> ```mermaid
> flowchart TB
> start{{"EMERGENCIA<br/>¿Cómo está el agua?"}}
>
> clara["Agua clara<br/>(sin cambio visible)"]
> turbia["Agua turbia<br/>pero transparente"]
> muy_turbia["Agua muy turbia<br/>o con olor"]
> contaminada["Contaminación<br/>visible/conocida"]
>
> start --> clara
> start --> turbia
> start --> muy_turbia
> start --> contaminada
>
> clara --> A1["Clorar dosis DOBLE<br/>4 gotas/L lejía 5%<br/>Esperar 60 min"]
> turbia --> A2["Sedimentar 2h<br/>Luego clorar DOBLE<br/>Esperar 60 min"]
> muy_turbia --> A3["Sedimentar 12-24h<br/>Filtrar con tela<br/>Luego clorar DOBLE"]
> contaminada --> A4["HERVIR preferible<br/>O pre-filtrar +<br/>superclorar"]
>
> A1 --> VER["Verificar olor a cloro<br/>antes de consumir"]
> A2 --> VER
> A3 --> VER
> A4 --> VER
>
> VER --> OK{{"¿Huele a<br/>cloro?"}}
> OK -->|SÍ| SAFE["✅ SEGURA<br/>para consumo"]
> OK -->|NO| MAS["Añadir más cloro<br/>esperar 30 min"]
> MAS --> VER
>
> style SAFE fill:#90EE90
> style contaminada fill:#F08080
> ```
>
> ### SEÑALES DE AGUA NO APTA PARA CLORACIÓN
>
> ```
> ❌ NO CLORAR, USAR OTRO MÉTODO SI:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ • Olor a químicos (gasolina, solventes, pesticidas)            │
> │   → Usar DESTILACIÓN                                           │
> │                                                                 │
> │ • Color anormal persistente (amarillo, verde, negro)           │
> │   → Puede ser contaminación química o biológica severa         │
> │   → HERVIR + FILTRAR o buscar otra fuente                      │
> │                                                                 │
> │ • Cerca de volcán activo con caída de ceniza                   │
> │   → Filtrar + clorar (o hervir)                                │
> │   → La ceniza tiene químicos que el cloro no elimina           │
> │                                                                 │
> │ • Animales muertos en la fuente                                │
> │   → Buscar OTRA fuente                                         │
> │   → O superclorar + hervir después                             │
> │                                                                 │
> │ • Inundación con aguas negras visibles                         │
> │   → HERVIR es más seguro que solo clorar                      │
> │   → O clorar + hervir (doble barrera)                          │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```

## 🔬 FABRICACIÓN CASERA DE HIPOCLORITO

> [!info] 💡 ¿CUÁNDO FABRICAR CLORO CASERO?
>
> Esta sección es para cuando:
>
> - No hay cloro comercial disponible
> - El suministro comercial se agotó
> - Estás en una situación de aislamiento prolongado
> - Quieres autosuficiencia completa

---

### Método 1: ELECTRÓLISIS DE SAL (Más Práctico)

> [!abstract]- 📋 FABRICACIÓN DE HIPOCLORITO POR ELECTRÓLISIS (Expandir)
>
> ### PRINCIPIO CIENTÍFICO
>
> ```
> REACCIÓN QUÍMICA:
>
> Sal (NaCl) + Agua (H₂O) + Electricidad
>                    │
>                    ▼
> ┌──────────────────────────────────────────────────────┐
> │                                                      │
> │   En el CÁTODO (polo -):                            │
> │   2H₂O + 2e⁻ → H₂ (gas) + 2OH⁻                     │
> │                                                      │
> │   En el ÁNODO (polo +):                             │
> │   2Cl⁻ → Cl₂ (gas) + 2e⁻                           │
> │                                                      │
> │   El cloro gas se disuelve y reacciona:             │
> │   Cl₂ + 2OH⁻ → OCl⁻ + Cl⁻ + H₂O                    │
> │                                                      │
> │   RESULTADO FINAL: Hipoclorito de sodio (NaOCl)     │
> │   = El mismo ingrediente activo de la lejía         │
> │                                                      │
> └──────────────────────────────────────────────────────┘
> ```
>
> ### MATERIALES NECESARIOS
>
> | Material | Especificación | Dónde conseguir |
> | :--- | :--- | :--- |
> | **Sal** | Sal de cocina (NaCl), sin yodo preferible | Cualquier tienda |
> | **Agua** | Agua limpia (no necesita ser potable) | Cualquier fuente |
> | **Electrodos** | Grafito (mejor) o acero inoxidable | Pilas viejas, cubiertos |
> | **Fuente de corriente** | 12V DC (cargador, batería de carro, panel solar) | Ferreterías, carros |
> | **Cables** | Cable eléctrico con pinzas o conexiones | Ferreterías |
> | **Recipiente** | Vidrio o plástico (NO metal) | Cualquier envase |
>
> ### OBTENCIÓN DE ELECTRODOS
>
> ```
> OPCIÓN 1: GRAFITO DE PILAS (Mejor opción)
>
> Las pilas de carbón-zinc contienen barras de grafito:
>
>      ┌─────────────┐
>      │    (+)      │
>      │   ┌───┐     │
>      │   │███│ ← Barra de grafito (centro)
>      │   │███│
>      │   │███│
>      │   └───┘     │
>      │    (-)      │
>      └─────────────┘
>        Pila tipo D
>
> EXTRACCIÓN:
> 1. Usar pilas AGOTADAS tipo D (grandes) o C
> 2. Con cuidado, abrir la cubierta metálica
> 3. Extraer la barra negra del centro
> 4. Limpiar con agua
> 5. Se necesitan 2 barras (una por polo)
>
> ⚠️ No usar pilas alcalinas (no tienen grafito)
> ⚠️ Usar guantes, el contenido es corrosivo
>
>
> OPCIÓN 2: ACERO INOXIDABLE
>
> ┌─────────────────────────────────────────────────────────┐
> │ Cucharas/tenedores de acero inoxidable funcionan       │
> │ PERO se degradan más rápido que el grafito             │
> │                                                         │
> │ ⚠️ NO usar acero normal (herrumbre contamina)          │
> │ ⚠️ NO usar aluminio (reacciona peligrosamente)         │
> │ ⚠️ NO usar cobre (contamina el agua)                   │
> └─────────────────────────────────────────────────────────┘
> ```
>
> ### DIAGRAMA DEL SISTEMA
>
> ```
> SISTEMA DE ELECTRÓLISIS CASERA:
>
>                Fuente de 12V DC
>                (cargador, batería)
>                ┌─────────────┐
>                │   (+) (-)   │
>                └──┬─────┬────┘
>                   │     │
>        Cable rojo │     │ Cable negro
>        (positivo) │     │ (negativo)
>                   │     │
>                ┌──┴─────┴──┐
>                │  ○     ○  │ ← Burbujas
>                │ (+)   (-) │   (hidrógeno
>                │  │     │  │    y cloro)
>                │  │     │  │
>                │  ▼     ▼  │
>                │  █     █  │ ← Electrodos
>                │  █     █  │   (grafito)
>                │  █     █  │
>                │           │
>                │ ░░░░░░░░░ │ ← Solución de
>                │ ░░░SAL░░░ │   agua salada
>                │ ░░░░░░░░░ │   (3-5% sal)
>                └───────────┘
>                Recipiente de
>                vidrio o plástico
>
> SEPARACIÓN ENTRE ELECTRODOS: 2-5 cm
> (muy cerca = cortocircuito, muy lejos = ineficiente)
> ```
>
> ### PROCEDIMIENTO PASO A PASO
>
> **PASO 1: Preparar la solución salina**
>
> ```
> CONCENTRACIÓN IDEAL: 3-5% de sal
>
> Para hacer 1 litro:
> ┌─────────────────────────────────────────────────────────┐
> │                                                         │
> │ • 30-50 gramos de sal (2-3 cucharadas soperas)         │
> │ • 1 litro de agua                                      │
> │ • Mezclar hasta disolver completamente                 │
> │                                                         │
> └─────────────────────────────────────────────────────────┘
>
> ⚠️ Demasiada sal no mejora el resultado
> ⚠️ Usar agua limpia (puede tener algo de turbiedad)
> ```
>
> **PASO 2: Montar el sistema**
>
> ```
> 6. Colocar solución salina en recipiente no metálico
>
> 7. Insertar electrodos separados 2-5 cm, sin tocarse
>
> 8. Conectar cables a fuente de 12V:
>    • Positivo (+) → Generará cloro (ánodo)
>    • Negativo (-) → Generará hidrógeno (cátodo)
>
> 9. Asegurar conexiones (pinzas cocodrilo funcionan bien)
> ```
>
> **PASO 3: Electrólisis**
>
> ```
> PROCESO:
>
> Tiempo 0 min:          Tiempo 5 min:           Tiempo 30+ min:
>
> ┌───────────┐          ┌───────────┐           ┌───────────┐
> │  █     █  │          │  °█   █°  │           │ °°°█ █°°° │
> │  █     █  │          │ °°█   █°° │           │°°°°█ █°°°°│
> │  █     █  │    →     │ °°█   █°° │     →     │°°°°█ █°°°°│
> │           │          │ °        °│           │° ° ° ° ° °│
> │ ░░░░░░░░░ │          │ ░░░░░░░░░ │           │ ░░░░░░░░░ │
> └───────────┘          └───────────┘           └───────────┘
> Sin burbujas           Burbujas               Burbujas
>                        apareciendo            abundantes
>                                               Olor a cloro
>
> DURACIÓN: 30-60 minutos para 1 litro
>
> SEÑALES DE QUE ESTÁ FUNCIONANDO:
> ✓ Burbujas en ambos electrodos
> ✓ Olor a cloro (piscina) cada vez más fuerte
> ✓ Solución puede volverse ligeramente turbia
> ```
>
> **PASO 4: Terminar y almacenar**
>
> ```
> 10. Cuando el olor a cloro sea FUERTE, desconectar
>
> 11. Retirar electrodos
>
> 12. Dejar reposar 10 minutos (el cloro gas se disuelve)
>
> 13. Transferir a botella OSCURA con tapa
>
> 14. Etiquetar con fecha y "CLORO CASERO ~0.5-1%"
>
> RESULTADO TÍPICO:
> ┌─────────────────────────────────────────────────────────┐
> │                                                         │
> │ Concentración: 0.5-1.0% de hipoclorito de sodio        │
> │ (mucho más diluido que lejía comercial)                │
> │                                                         │
> │ DOSIS: 8-16 gotas por litro de agua                    │
> │ (4× más que lejía comercial al 5%)                     │
> │                                                         │
> │ VIDA ÚTIL: 1-2 semanas (se degrada rápido)             │
> │ Almacenar en oscuridad y fresco                        │
> │                                                         │
> └─────────────────────────────────────────────────────────┘
> ```
>
> ### TABLA DE DOSIS PARA CLORO CASERO (~0.5-1%)
>
> | Volumen de Agua | Agua Clara | Agua Turbia |
> | :--- | :--- | :--- |
> | 1 litro | 8-10 gotas | 16-20 gotas |
> | 5 litros | 40-50 gotas (1 cucharadita) | 80-100 gotas (2 cucharaditas) |
> | 20 litros | 4 cucharaditas | 8 cucharaditas |
> | 100 litros | 20 cucharaditas (100 mL) | 40 cucharaditas (200 mL) |
>
> ### PRECAUCIONES DE SEGURIDAD
>
> ```
> ⚠️ PELIGROS Y PREVENCIÓN:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ GAS CLORO:                                                     │
> │ • Se produce durante la electrólisis                           │
> │ • VENTILAR bien el área                                        │
> │ • Trabajar al aire libre si es posible                         │
> │ • No inhalar directamente sobre el recipiente                  │
> │                                                                 │
> │ GAS HIDRÓGENO:                                                 │
> │ • Es inflamable/explosivo                                      │
> │ • NO tener llamas cerca durante el proceso                     │
> │ • Se dispersa rápidamente al aire libre                        │
> │                                                                 │
> │ ELECTRICIDAD:                                                  │
> │ • No tocar los electrodos mientras están conectados           │
> │ • Mantener conexiones alejadas del agua                        │
> │ • Usar fuente de 12V (segura), no 110V de la casa             │
> │                                                                 │
> │ SALPICADURAS:                                                  │
> │ • La solución es irritante para ojos y piel                   │
> │ • Usar gafas y guantes si es posible                          │
> │ • Lavar inmediatamente si hay contacto                        │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> ### FUENTES DE 12V DC EN EMERGENCIA
>
> | Fuente | Capacidad | Duración Típica | Notas |
> | :--- | :--- | :--- | :--- |
> | **Batería de carro** | 12V, 40-80 Ah | Muchas horas | Excelente, muy común |
> | **Batería de moto** | 12V, 5-15 Ah | 2-4 horas | Buena para uso moderado |
> | **Cargador de laptop** | 19V (demasiado alto) | — | ❌ No usar directamente |
> | **Panel solar 12V** | Variable | Luz solar | Ideal para autosuficiencia |
> | **8 pilas D en serie** | 12V, 1.5V × 8 | 1-2 horas | Emergencia |
> | **Cargador de carro USB** | 12V entrada | — | Conectar antes del USB |

> [!example]- 🖼️ 📍 IMAGEN 9: SISTEMA DE ELECTRÓLISIS CASERA
>
> ![](Pasted%20image%2020260107160526.png)

---

### Método 2: LEJÍA DE CENIZA (Método Ancestral)

> [!warning]- 📋 LEJÍA DE CENIZA — MÉTODO ALTERNATIVO (Expandir)
>
> ### IMPORTANTE: ESTO NO ES CLORO
>
> ```
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ ⚠️ ACLARACIÓN CRÍTICA:                                          │
> │                                                                 │
> │ La lejía de ceniza NO es hipoclorito de sodio/calcio.          │
> │ Es HIDRÓXIDO DE POTASIO (KOH) o "potasa cáustica".             │
> │                                                                 │
> │ FUNCIONA como desinfectante porque:                            │
> │ • Tiene pH muy alto (>12)                                      │
> │ • El pH alto destruye patógenos                                │
> │                                                                 │
> │ LIMITACIONES:                                                  │
> │ • Menos efectivo que el cloro                                  │
> │ • No deja residual protector                                   │
> │ • Puede afectar el sabor                                       │
> │ • Concentración difícil de controlar                           │
> │                                                                 │
> │ USAR SOLO SI: No hay absolutamente ninguna otra opción         │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> ### PROCEDIMIENTO BÁSICO
>
> ```
> MATERIALES: • Ceniza de madera DURA (no de papel, cartón o plástico) • Agua limpia • Recipiente no metálico • Tela para filtrar
>
> PROCESO:
>
> 1. RECOLECTAR ceniza de leña (mejor de madera dura)
>    • Evitar ceniza de papel, cartón, basura
>    • Ceniza blanca/gris, completamente fría
>
> 2. MEZCLAR ceniza con agua
>    • Proporción: 1 parte ceniza : 4 partes agua
>    • Ejemplo: 1 taza ceniza + 4 tazas agua
>
> 3. REVOLVER bien y dejar reposar 12-24 horas
>
> 4. FILTRAR el líquido claro a través de tela
>    • El líquido claro es la "lejía de ceniza"
>    • Descartar el sedimento
>
> 5. PROBAR el pH (si tienes tiras):
>    • pH 11-13 = Adecuado para desinfección
>    • pH <10 = Demasiado diluido
>
> DOSIS APROXIMADA:
> • 1-2 cucharadas de lejía de ceniza por litro de agua
> • Esperar 30-60 minutos
> • El agua puede tener sabor jabonoso
> ```
>
> ### COMPARACIÓN CON CLORO
>
> | Característica | Hipoclorito (Cloro) | Lejía de Ceniza |
> | :--- | :--- | :--- |
> | Efectividad | Muy alta | Moderada |
> | Residual protector | Sí | No |
> | Sabor resultante | Cloro leve | Jabonoso/alcalino |
> | Control de dosis | Fácil | Difícil |
> | Disponibilidad | Requiere compra o electrólisis | Solo ceniza |
> | Seguridad | Tóxico si exceso | Menos tóxico |
> | **Recomendación** | **PREFERIDO** | Solo emergencia extrema |

---

## 🔧 TROUBLESHOOTING

> [!warning]- 🔧 SI ALGO SALE MAL — GUÍA DE SOLUCIÓN DE PROBLEMAS (Expandir)
>
> ### TABLA DE DIAGNÓSTICO RÁPIDO
>
> | Problema | Causa Probable | Solución |
> | :--- | :--- | :--- |
> | **No huele a cloro después de 30 min** | Cloro consumido por materia orgánica, dosis muy baja | Añadir la misma dosis de nuevo, esperar 15 min más |
> | **Olor a cloro demasiado fuerte** | Sobredosis | Dejar reposar destapado 30-60 min, o diluir con agua sin tratar |
> | **Sabor muy desagradable** | Exceso de cloro o agua con muchos minerales | Dejar reposar, filtrar con carbón activado |
> | **Agua turbia después de clorar** | Reacción con hierro/manganeso, o floculación | Normal si agua tenía minerales; dejar sedimentar y decantar |
> | **Color amarillo/marrón** | Reacción con hierro o materia orgánica | No es peligroso; pre-filtrar mejor la próxima vez |
> | **Personas se enferman** | Dosis insuficiente, Cryptosporidium, recontaminación | Aumentar dosis, verificar residual, considerar hervir |
> | **Cloro no hace efecto** | Producto degradado, concentración menor a esperada | Verificar fecha, hacer prueba de olor del producto |
>
> ---
>
> ### PROBLEMA: EL CLORO SE "GASTÓ" MUY RÁPIDO
>
> ```mermaid
> flowchart TB
> start{{"No hay cloro residual<br/>después del tiempo<br/>de contacto"}}
>
> causa1["¿Agua muy<br/>turbia/orgánica?"]
> causa2["¿Dosis<br/>muy baja?"]
> causa3["¿Cloro<br/>degradado?"]
>
> start --> causa1
> causa1 -->|SÍ| sol1["Pre-filtrar antes<br/>de clorar"]
> causa1 -->|NO| causa2
>
> causa2 -->|SÍ| sol2["Aumentar dosis<br/>o doblarla"]
> causa2 -->|NO| causa3
>
> causa3 -->|SÍ| sol3["Usar cloro fresco<br/>verificar almacenamiento"]
> causa3 -->|NO| sol4["Añadir más cloro<br/>y esperar"]
>
> sol1 --> FIN["Repetir proceso<br/>con agua clara"]
> sol2 --> FIN
> sol3 --> FIN
> sol4 --> FIN
>
> style FIN fill:#90EE90
> ```
>
> ---
>
> ### PROBLEMA: SABOR/OLOR MUY FUERTE
>
> ```
> OPCIONES PARA REDUCIR SABOR A CLORO:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ OPCIÓN 1: DEJAR REPOSAR DESTAPADO                              │
> │ ─────────────────────────────────                               │
> │ • Dejar recipiente abierto 30-60 minutos                       │
> │ • El cloro se evapora gradualmente                             │
> │ • No dejar más de 2 horas (pierde protección)                  │
> │                                                                 │
> │ OPCIÓN 2: AIREAR                                                │
> │ ─────────                                                       │
> │ • Verter de un recipiente a otro varias veces                  │
> │ • El aire ayuda a disipar el cloro                             │
> │                                                                 │
> │ OPCIÓN 3: DILUIR                                                │
> │ ───────────                                                     │
> │ • Añadir agua sin tratar (hervida) para diluir                 │
> │ • Solo si el cloro estaba muy alto                             │
> │                                                                 │
> │ OPCIÓN 4: CARBÓN ACTIVADO                                       │
> │ ────────────────────────                                        │
> │ • Pasar por filtro de carbón activado                          │
> │ • Remueve cloro pero también la protección                     │
> │ • Consumir INMEDIATAMENTE después                              │
> │                                                                 │
> │ OPCIÓN 5: VITAMINA C                                            │
> │ ─────────────────                                               │
> │ • Una pizca de ácido ascórbico neutraliza el cloro             │
> │ • Disponible en farmacias o jugo de limón                      │
> │ • Pierde protección residual                                   │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> ---
>
> ### PROBLEMA: PERSONAS SE ENFERMAN DESPUÉS DE BEBER
>
> ```
> ANÁLISIS SISTEMÁTICO:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ 1. ¿EL AGUA TENÍA CLORO RESIDUAL?                              │
> │    ├─ NO → Dosis insuficiente, redosar                         │
> │    └─ SÍ → Continuar análisis                                  │
> │                                                                 │
> │ 2. ¿EL AGUA ESTABA CLARA ANTES DE CLORAR?                      │
> │    ├─ NO → Turbiedad protegió patógenos                        │
> │    │       Pre-filtrar obligatorio                              │
> │    └─ SÍ → Continuar análisis                                  │
> │                                                                 │
> │ 3. ¿PUDO SER CRYPTOSPORIDIUM?                                  │
> │    (Fuente cercana a ganado, heces animales)                   │
> │    ├─ SÍ → Cloro NO mata Cryptosporidium                       │
> │    │       Necesita HERVIDO o filtración <1 micra              │
> │    └─ NO → Continuar análisis                                  │
> │                                                                 │
> │ 4. ¿HUBO RECONTAMINACIÓN?                                      │
> │    (Manos sucias, recipiente sucio, almacenamiento abierto)    │
> │    ├─ SÍ → Mejorar higiene de manejo                           │
> │    └─ NO → Continuar análisis                                  │
> │                                                                 │
> │ 5. ¿LA ENFERMEDAD ES REALMENTE POR EL AGUA?                    │
> │    (Alimentos, contacto persona a persona)                     │
> │    └─ Considerar otras fuentes de infección                    │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
>
> ACCIÓN INMEDIATA SI HAY DUDA:
> • Cambiar a HERVIDO como método principal
> • Hervido + Cloración para doble protección
> • Buscar otra fuente de agua
> ```
>
> ---
>
> ### PROBLEMA: CLORO COMERCIAL PARECE NO FUNCIONAR
>
> ```
> VERIFICAR CALIDAD DEL CLORO:
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ PRUEBA DEL OLOR:                                               │
> │ ────────────────                                                │
> │ Abrir la botella de lejía y oler (con cuidado):                │
> │                                                                 │
> │ • Olor fuerte a cloro → Probablemente activo                   │
> │ • Olor débil → Degradado, aumentar dosis ×2                    │
> │ • Sin olor → Completamente degradado, descartar                │
> │                                                                 │
> │ CAUSAS DE DEGRADACIÓN:                                         │
> │ ──────────────────────                                          │
> │ • Almacenamiento prolongado (>6 meses)                         │
> │ • Exposición a calor                                           │
> │ • Exposición a luz solar                                       │
> │ • Envase mal cerrado                                           │
> │ • Producto de mala calidad/diluido                             │
> │                                                                 │
> │ REGLA DEL TIEMPO:                                               │
> │ ─────────────────                                               │
> │ La lejía pierde aproximadamente:                               │
> │ • 20% de potencia en 3 meses                                   │
> │ • 50% de potencia en 6 meses                                   │
> │ • 80% de potencia en 1 año                                     │
> │                                                                 │
> │ Si el cloro tiene >6 meses, DOBLAR la dosis                    │
> │ Si tiene >1 año, CUADRUPLICAR o descartar                      │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```

---

## ✅ VERIFICACIÓN FINAL

> [!success]- 📋 CHECKLIST DE CALIDAD — PROCESO COMPLETO (Expandir)
>
> ### ANTES DE CLORAR
>
> **Agua:**
>
> - [ ] Turbidez evaluada (clara = <10 NTU)
> - [ ] Pre-filtrada si era necesario
> - [ ] Sin sospecha de contaminación química
> - [ ] Volumen medido o estimado
>
> **Cloro:**
>
> - [ ] Concentración conocida (revisar etiqueta)
> - [ ] Producto fresco (<6 meses ideal)
> - [ ] Olor fuerte al abrir (verificar actividad)
>
> **Herramientas:**
>
> - [ ] Gotero o jeringa calibrado
> - [ ] Recipiente limpio para el agua
> - [ ] Cronómetro o reloj para tiempo de contacto
>
> ---
>
> ### DURANTE LA CLORACIÓN
>
> - [ ] Dosis calculada según tabla y condición del agua
> - [ ] Cloro medido con precisión (contar gotas)
> - [ ] Cloro añadido al agua (no al revés)
> - [ ] Agua mezclada bien (30 segundos)
> - [ ] Recipiente tapado durante espera
> - [ ] Tiempo de contacto respetado (30-60 min)
>
> ---
>
> ### DESPUÉS DE CLORAR
>
> - [ ] Cloro residual verificado (olor suave presente)
> - [ ] Si no hay olor, redosificado y esperado más tiempo
> - [ ] Recipiente de almacenamiento limpio y con tapa
> - [ ] Fecha y hora de tratamiento registradas
> - [ ] Almacenamiento en lugar fresco y oscuro
>
> ---
>
> ### CRITERIOS DE ÉXITO
>
> ```
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │ ✅ LA CLORACIÓN FUE EXITOSA SI:                                │
> │                                                                 │
> │ 1. El agua tenía BAJA TURBIDEZ antes de clorar                 │
> │ (o fue pre-filtrada)                                           │
> │                                                                 │
> │ 2. La DOSIS fue correcta según concentración del cloro         │
> │ y calidad del agua                                              │
> │                                                                 │
> │ 3. El TIEMPO DE CONTACTO fue respetado                         │
> │ (30-60 minutos mínimo)                                         │
> │                                                                 │
> │ 4. Hay CLORO RESIDUAL detectable después del tiempo            │
> │ (olor suave a cloro = 0.2-0.5 mg/L)                            │
> │                                                                 │
> │ 5. El agua se ALMACENÓ CORRECTAMENTE                           │
> │ (recipiente limpio, tapado, oscuro)                            │
> │                                                                 │
> │ 6. Nadie presenta síntomas gastrointestinales                  │
> │ (indicador a largo plazo)                                      │
> │                                                                 │
> │ 7. El sabor es aceptable para la familia                       │
> │ (si no, ajustar dosis o dejar reposar)                         │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> **Si cumples todos los puntos, el agua está protegida.** ✅

---

## 📝 REGISTRO

> [!note]- 📋 PLANTILLA DE REGISTRO PARA CLORACIÓN (Expandir)
>
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                                                                              ║
> ║ REGISTRO DE TRATAMIENTO POR CLORACIÓN — NPE-2.5.5                           ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ INFORMACIÓN DEL CLORO UTILIZADO                                             ║
> ║ ────────────────────────────────                                             ║
> ║ Producto: _______________________ Concentración: _____%                     ║
> ║ Fecha de compra: ___/___/___ Lote: _____________                            ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ REGISTRO DIARIO DE CLORACIÓN                                               ║
> ║ ─────────────────────────────                                                ║
> ║                                                                              ║
> ║ Fecha │Litros│Turbie-│ Dosis │ Tiempo │ Residual │ Resultado                ║
> ║ │ │ dad │(gotas) │contacto│ (olor) │                                    ║
> ║ ─────────┼──────┼───────┼────────┼────────┼──────────┼───────────────────   ║
> ║ __/__/__ │ ____ │☐Clara │ ______ │ ___min │☐Suave   │☐✅Bien ☐⚠️Redosar ║
> ║ │ │☐Turbia│ │ │☐Fuerte │                                    ║
> ║ │ │ │ │ │☐Ninguno │                                    ║
> ║ ─────────┼──────┼───────┼────────┼────────┼──────────┼───────────────────   ║
> ║ __/__/__ │ ____ │☐Clara │ ______ │ ___min │☐Suave   │☐✅Bien ☐⚠️Redosar ║
> ║ │ │☐Turbia│ │ │☐Fuerte │                                    ║
> ║ │ │ │ │ │☐Ninguno │                                    ║
> ║ ─────────┼──────┼───────┼────────┼────────┼──────────┼───────────────────   ║
> ║ __/__/__ │ ____ │☐Clara │ ______ │ ___min │☐Suave   │☐✅Bien ☐⚠️Redosar ║
> ║ │ │☐Turbia│ │ │☐Fuerte │                                    ║
> ║ │ │ │ │ │☐Ninguno │                                    ║
> ║ ─────────┼──────┼───────┼────────┼────────┼──────────┼───────────────────   ║
> ║ __/__/__ │ ____ │☐Clara │ ______ │ ___min │☐Suave   │☐✅Bien ☐⚠️Redosar ║
> ║ │ │☐Turbia│ │ │☐Fuerte │                                    ║
> ║ │ │ │ │ │☐Ninguno │                                    ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ CONTROL DE INVENTARIO DE CLORO                                             ║
> ║ ───────────────────────────────                                              ║
> ║                                                                              ║
> ║ Fecha compra │ Cantidad │ Stock actual │ Próxima compra │ Notas            ║
> ║ ─────────────┼──────────┼──────────────┼────────────────┼────────────────   ║
> ║ ___/___/___ │ ______mL │ ______mL │ ___/___/___ │ _______________      ║
> ║ ___/___/___ │ ______mL │ ______mL │ ___/___/___ │ _______________      ║
> ║                                                                              ║
> ║ ⚠️ Alerta: Si stock <500 mL, reabastecer pronto                            ║
> ║ ⚠️ Recordar: Cloro pierde potencia después de 6 meses                       ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ REGISTRO DE CLORACIÓN DE TANQUES (mensual)                                 ║
> ║ ───────────────────────────────────────────                                  ║
> ║                                                                              ║
> ║ Fecha │ Tanque │ Volumen │ Dosis │ Residual │ Próximo                       ║
> ║ │ │ (L) │ (mL) │ después │ tratamiento                                    ║
> ║ ─────────┼────────┼─────────┼──────────┼──────────┼───────────────────║
> ║ __/__/__ │ ______ │ _______ │ ________ │ ________ │ __/__/__             ║
> ║ __/__/__ │ ______ │ _______ │ ________ │ ________ │ __/__/__             ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ INDICADOR DE SALUD FAMILIAR                                                ║
> ║ ────────────────────────────                                                 ║
> ║                                                                              ║
> ║ Mes/Año │ Casos de │ Casos de │ Aceptación │ Observaciones                 ║
> ║ │ diarrea │ vómito │ del sabor │                                          ║
> ║ ────────┼──────────┼──────────┼────────────┼──────────────────────────────   ║
> ║ ___/__ │ ___ │ ___ │ ☐Sí ☐No │ ______________________________║
> ║ ___/__ │ ___ │ ___ │ ☐Sí ☐No │ ______________________________║
> ║ ___/__ │ ___ │ ___ │ ☐Sí ☐No │ ______________________________║
> ║                                                                              ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

## 📚 RESUMEN EJECUTIVO

> [!abstract]- 📊 RESUMEN EN UNA PÁGINA — PARA IMPRIMIR (Expandir)
>
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║                                                                              ║
> ║ NPE-2.5.5: CLORACIÓN DEL AGUA — RESUMEN EJECUTIVO                          ║
> ║                                                                              ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║                                                                              ║
> ║ ¿QUÉ ES?                                                                   ║
> ║ Desinfección del agua con hipoclorito (cloro), que mata patógenos y        ║
> ║ deja PROTECCIÓN RESIDUAL contra recontaminación durante almacenamiento.    ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ EFICACIA:                                                                  ║
> ║ • Bacterias: 99.99%+ • Virus: 99.9%+ • Giardia: 99%+                      ║
> ║ ⚠️ Cryptosporidium: RESISTENTE — necesita hervido o filtración            ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ VENTAJA ÚNICA: PROTECCIÓN RESIDUAL                                         ║
> ║ ┌──────────────────────────────────────────────────────────────────────┐   ║
> ║ │ El cloro SIGUE PROTEGIENDO el agua durante horas/días después de    │   ║
> ║ │ aplicarlo. Ideal para tanques, bidones, almacenamiento prolongado.  │   ║
> ║ └──────────────────────────────────────────────────────────────────────┘   ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ DOSIS RÁPIDA — LEJÍA AL 5% (Clorox, Ajax estándar):                       ║
> ║ ┌──────────────────────────────────────────────────────────────────────┐   ║
> ║ │                                                                      │   ║
> ║ │ AGUA CLARA: 2 gotas por litro │ 10 gotas por 5 litros │             ║
> ║ │ AGUA TURBIA: 4 gotas por litro │ 20 gotas por 5 litros │             ║
> ║ │                                                                      │   ║
> ║ │ ESPERAR: 30-60 minutos antes de beber │                              ║
> ║ │ VERIFICAR: Debe oler SUAVEMENTE a cloro │                            ║
> ║ │                                                                      │   ║
> ║ └──────────────────────────────────────────────────────────────────────┘   ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ PROCESO EN 5 PASOS:                                                       ║
> ║                                                                              ║
> ║ 1. EVALUAR turbidez del agua (pre-filtrar si turbia)                      ║
> ║ 2. CALCULAR dosis según tabla y concentración del cloro                   ║
> ║ 3. MEDIR con gotero/jeringa y AÑADIR al agua                              ║
> ║ 4. MEZCLAR bien y ESPERAR 30-60 minutos tapado                            ║
> ║ 5. VERIFICAR olor a cloro residual antes de consumir                      ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ CLORO RESIDUAL — CÓMO SABER SI FUNCIONÓ:                                  ║
> ║                                                                              ║
> ║ │ Sin olor │ ❌ Redosar, no hay protección                               ║
> ║ │ Olor muy suave │ ✅ PERFECTO (0.2-0.5 mg/L)                            ║
> ║ │ Olor moderado │ ✅ BIEN (0.5-1.0 mg/L)                                 ║
> ║ │ Olor muy fuerte │ ⚠️ Exceso — dejar reposar destapado 30 min         ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ ❌ NO HACE: ✅ SÍ HACE:                                                    ║
> ║ • Matar Cryptosporidium • Matar bacterias, virus, Giardia                 ║
> ║ • Eliminar químicos • Proteger durante almacenamiento                     ║
> ║ • Funcionar en agua muy turbia • Tratar grandes volúmenes                 ║
> ║ • Mejorar sabor • Funcionar rápido (30-60 min)                            ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ FUENTES DE CLORO:                                                         ║
> ║ • Lejía comercial (5-6%): Supermercados, tiendas — $1-2/litro             ║
> ║ • HTH granulado (65-70%): Ferreterías, piscinas — $5-15/kg                ║
> ║ • Electrólisis casera: Sal + agua + 12V DC — Autosuficiente               ║
> ║                                                                              ║
> ║ ═══════════════════════════════════════════════════════════════════════     ║
> ║                                                                              ║
> ║ COMBINACIÓN RECOMENDADA PARA MÁXIMA SEGURIDAD:                            ║
> ║ Pre-filtrar (NPE-2.5.1 o 2.5.2) + Clorar (esta NPE)                        ║
> ║ = Elimina Crypto + bacterias + virus + protección residual                ║
> ║                                                                              ║
> ║ ⚠️ ALMACENAR CLORO: Oscuro, fresco, <6 meses (pierde potencia)            ║
> ║                                                                              ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

---

> [!example]- 🖼️ 📍 IMAGEN 10: RESUMEN DEL PROCESO COMPLETO
>
> ![](Pasted%20image%2020260107160742.png)

---

## 🔗 NAVEGACIÓN

⬅️ Anterior

🏠 Protocolo Padre

➡️ Siguiente

[[NPE-2.5.4 Hervido Eficiente con Estufa Rocket]]

[[PC-2.5 Potabilización de Agua - Métodos Múltiples]]

[[NPE-2.5.6 Destilación Solar de Emergencia]]

---

> [!quote] 📜 CIERRE — VOZ DEL PRACTICANTE
> *"El cloro es el guardián silencioso. No lo ves trabajar, pero está ahí, protegiendo el agua mientras duermes, mientras trabajas, mientras tus hijos juegan. Otros métodos limpian el agua en el momento, pero el cloro sigue vigilando. Ese olor que algunos rechazan es el olor de la seguridad. Cuando huelas tu agua y percibas ese toque sutil a piscina, sonríe — significa que tu familia está protegida. Aprende a usar el cloro correctamente, ni mucho ni poco, y tendrás un aliado que nunca te abandona."*
>
> — Técnico de agua potable, Ministerio de Salud del Ecuador

---

## 📊 TABLA RÁPIDA DE REFERENCIA — PARA IMPRIMIR Y PEGAR EN COCINA

> [!tip]- 📋 TARJETA DE REFERENCIA RÁPIDA (Expandir para imprimir)
>
> ```
> ╔═══════════════════════════════════════════════════════════════════╗
> ║                                                                   ║
> ║ CLORACIÓN DE AGUA — REFERENCIA RÁPIDA                           ║
> ║ (Recortar y pegar en cocina)                                     ║
> ║                                                                   ║
> ╠═══════════════════════════════════════════════════════════════════╣
> ║                                                                   ║
> ║ LEJÍA AL 5-6% (Clorox, Ajax, lejía normal)                       ║
> ║                                                                   ║
> ║ ┌─────────────────────────────────────────────────────────┐     ║
> ║ │                                                         │     ║
> ║ │ AGUA CLARA:                                            │     ║
> ║ │ • 1 litro = 2 gotas                                    │     ║
> ║ │ • 5 litros = 10 gotas (½ cucharadita)                  │     ║
> ║ │ • 20 litros = 40 gotas (2 cucharaditas)                │     ║
> ║ │                                                         │     ║
> ║ │ AGUA TURBIA:                                           │     ║
> ║ │ • DUPLICAR la dosis anterior                            │     ║
> ║ │ • (O mejor: filtrar primero)                           │     ║
> ║ │                                                         │     ║
> ║ └─────────────────────────────────────────────────────────┘     ║
> ║                                                                   ║
> ║ ⏱️ ESPERAR: 30-60 minutos (tapado)                              ║
> ║                                                                   ║
> ║ 👃 VERIFICAR: Debe oler suave a cloro                           ║
> ║ • Sin olor = añadir más                                         ║
> ║ • Olor suave = ✅ PERFECTO                                     ║
> ║ • Olor muy fuerte = dejar reposar destapado                     ║
> ║                                                                   ║
> ║ ⚠️ IMPORTANTE:                                                  ║
> ║ • Pre-filtrar si agua está turbia                               ║
> ║ • Cloro NO mata Cryptosporidium (hervir si hay ganado cerca)    ║
> ║ • Almacenar cloro en lugar oscuro y fresco                      ║
> ║                                                                   ║
> ╚═══════════════════════════════════════════════════════════════════╝
> ```

---

**FIN DE NPE-2.5.5: CLORACIÓN DEL AGUA CON HIPOCLORITO CASERO**

---

*Documento desarrollado para el Manual de Supervivencia Post-Guerra — Sistema Piedra Rosetta*  
*Versión 1.0 — Enero 2026*  
*Para uso en Ecuador y Región Andina*