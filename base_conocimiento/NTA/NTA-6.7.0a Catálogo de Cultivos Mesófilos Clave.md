---
id: NTA-6.7.0a
titulo: Catálogo de Cultivos Mesófilos Clave
subtitulo: Bacterias lácticas de temperatura media
tipo: NTA
capitulo: "6"
seccion: "6.7"
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-23
fecha_modificacion: 2026-02-12
prioridad: ALTA
nivel_criticidad: IMPORTANTE
complejidad: Intermedio
dificultad: Media
nivel_riesgo: Bajo
categorias:
  - Lácteos
  - Cultivos
  - Mesófilos
  - Microbiología
tags:
  - piedra-rosetta
  - mesofilos
  - cultivos
  - lactococcus
  - leuconostoc
  - bacterias
  - lacteas
alias:
  - Cultivos Mesófilos
  - Mesophilic Cultures
  - Bacterias de Temperatura Media
conexiones:
  padre:
    - "[[PC-6.7]]"
  hermanas:
    - "[[NTA-6.7.0b]]"
    - "[[NTA-6.7.0c]]"
    - "[[NTA-6.7.0i]]"
  hijas: []
protocolo_padre: "[[PC-6.7]]"
prerequisitos:
  - "[[PC-6.7]]"
conceptos_relacionados:
  - "[[CON-30]]"
  - "[[CON-45]]"
usado_en:
  - "[[NPE-6.7.3]]"
  - "[[NPE-6.7.4]]"
  - "[[NPE-6.7.8]]"
advertencia: |
  Los mesófilos trabajan entre 20-40°C. Temperaturas
  superiores los matan. Son la base de la mayoría de
  quesos de estilo europeo occidental.
contexto_aplicacion: |-
  Catálogo de bacterias mesófilas principales usadas
  en quesería: Lactococcus lactis (subsp. lactis y
  cremoris), Leuconostoc, y sus funciones. Temperaturas
  óptimas, productos donde se usan, y características.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion:
    - Costa (0-500 msnm)
    - Sierra (2000-3500 msnm)
    - Amazonía (200-1000 msnm)
clima_optimo:
  temperatura: 20-30°C óptimo de trabajo
  humedad_relativa: ""
requerimientos:
  tiempo_total: ""
  tiempo_estimado: 1.5 horas estudio
  personas_requeridas: 1
  materiales_criticos: []
  herramientas: []
  conocimientos_previos:
    - "[[PC-6.7]]"
    - "[[CON-45]]"
relevancia_supervivencia:
  justificacion: |
    Conocer los cultivos permite seleccionar el
    adecuado para cada producto y entender qué
    sucede durante la fermentación.
  valor_estrategico:
    - Conocimiento técnico fundamental
    - Selección correcta de cultivos
    - Resolución de problemas
  vida_util: Permanente (conocimiento)
riesgos_principales:
  - Confusión entre cultivos
  - Uso de temperatura incorrecta
bibliografia:
  - Cheese Science Toolkit
  - Dairy Microbiology Handbook
fuentes_tradicionales: ""
bibliografia_detectada:
  - ReferenciaTeuberM_1995
  - FTeuberM_1995
  - FCoganTMJordanKN_1994
  - ReferenciaCoganTMJordanKN_1994
---
---
# 🦠 NTA-6.7.0a: Catálogo de Cultivos Mesófilos Clave

# PARTE I: FUNDAMENTOS Y TAXONOMÍA

## 📜 Epígrafe

> *"En las alturas de los Andes, donde el agua hierve antes de tiempo y el frío nocturno preserva lo que el día calienta, los cultivos mesófilos encuentran su hogar perfecto. La temperatura que otros considerarían 'fría' es, para estas bacterias, exactamente lo que necesitan para trabajar."*
> 
> — Observación para el Manual de Campo

---

## 🎯 1.0 Objetivo y Alcance

### 1.1 Propósito de Esta Nota Técnica

> [!info] Declaración de Objetivo
> 
> Esta Nota Técnica Atómica proporciona el conocimiento **teórico-práctico completo** sobre los cultivos mesófilos necesarios para la producción de lácteos fermentados en un escenario de autosuficiencia en la región andina ecuatoriana.
> 
> | Al completar el estudio de este documento, el lector será capaz de: | 1.  **Identificar** los principales géneros y especies de bacterias mesófilas | 2.  **Comprender** sus funciones específicas en la fermentación |
> |---|---|---|
> | 3.  **Obtener** cultivos viables a partir de fuentes locales disponibles | 4.  **Evaluar** la calidad y actividad de sus cultivos | 5.  **Seleccionar** el tipo de cultivo apropiado para cada producto |
### 1.2 Por Qué los Mesófilos Son Estratégicos para los Andes

> [!important] Ventaja Geográfica Andina
> 
> La región andina ecuatoriana presenta condiciones **excepcionalmente favorables** para el trabajo con cultivos mesófilos:
> 
> Factor Ambiental
> 
> | Valor Típico (Sierra) | Implicación para Mesófilos | **Temperatura diurna** |
> |---|---|---|
> | 15-22°C | ✅ Rango óptimo de incubación | **Temperatura nocturna** |
> | 8-14°C | ✅ Refrigeración natural | **Variación día/noche** |
> | 8-12°C | ✅ Control térmico pasivo posible | **Temperatura de sótano/bodega** |
> | 12-16°C constante | ✅ Ideal para maduración | **Temperatura promedio anual** |
> | 14-18°C | ✅ Cultivos activos todo el año | **Comparación con otras regiones:** |
> -   En climas tropicales calientes (Costa): Los mesófilos trabajan demasiado rápido o mueren por calor; se requiere refrigeración constante
> -   En climas fríos extremos: Los mesófilos trabajan muy lento; se requiere calentamiento
> -   **En los Andes ecuatorianos**: Los mesófilos trabajan a ritmo natural óptimo con mínima intervención

![](Pasted%20image%2020251226185345.png)

---

### 1.3 Alcance y Limitaciones

**Este documento CUBRE:**

-   ✅ Bacterias mesófilas usadas en quesería y lácteos fermentados
-   ✅ Especies de los géneros *Lactococcus* y *Leuconostoc*
-   ✅ Fuentes prácticas de obtención en contexto andino
-   ✅ Métodos de evaluación sin laboratorio
-   ✅ Aplicaciones específicas para productos andinos

**Este documento NO CUBRE:**

-   ❌ Cultivos termófilos (ver `[[NTA-6.7.0b]]`)
-   ❌ Microorganismos de maduración (ver `[[NTA-6.7.0c]]`)
-   ❌ Protocolos completos de propagación (ver `[[PC-6.7-T1]]`)
-   ❌ Recetas completas de productos (ver NPEs específicos)

---

## 🔬 2.0 Fundamentos: ¿Qué Son los Cultivos Mesófilos?

### 2.1 Definición Operativa

> [!info] Definición para el Lechero Andino
> 
> **Cultivos mesófilos** son comunidades de bacterias ácido-lácticas que:
> 
> -   Trabajan mejor entre **20°C y 30°C** (temperatura "media")
> -   Pueden funcionar desde **10°C hasta 37°C** (con menor eficiencia)
> -   **No requieren incubación caliente** como el yogur
> -   Son los cultivos tradicionales de la **quesería europea** y **andina**
> -   Funcionan a **temperatura ambiente** en climas templados como la Sierra

El término "mesófilo" viene del griego:

-   *meso* = medio
-   *philos* = amante

Literalmente: "amantes del medio", refiriéndose a temperaturas intermedias.

---

### 2.2 Comparación Práctica: Mesófilos vs Termófilos

> [!abstract]- 📊 Tabla Comparativa para Decisiones Prácticas
> 
> Característica
> 
> | 🌡️ MESÓFILOS | 🔥 TERMÓFILOS | **Temperatura óptima** |
> |---|---|---|
> | 20-30°C | 37-45°C | **Funciona a T° ambiente andina (15-20°C)** |
> | ✅ Sí, perfectamente | ❌ No, muy lento | **Requiere fuente de calor** |
> | ❌ No | ✅ Sí, constante | **Tiempo de fermentación típico** |
> | 12-24 horas | 4-8 horas | **Producto emblemático** |
> | Queso, buttermilk | Yogur | **Facilidad para baja tecnología** |
> | ⭐⭐⭐⭐⭐ Muy fácil | ⭐⭐⭐ Requiere esfuerzo | **Fuentes locales en Ecuador** |
> | Buttermilk, kéfir, suero | Yogur comercial | **Riesgo de fallo por temperatura** |
> | Bajo | Alto | **Recomendación para principiantes** |
> | ✅ Empezar aquí | Después de dominar mesófilos | **Conclusión Práctica para los Andes:** |
> > Los cultivos mesófilos son la **primera elección** para autosuficiencia en la Sierra ecuatoriana. El clima trabaja a favor del lechero, no en su contra.

---

### 2.3 Lo Que Hacen los Mesófilos: Las Tres Funciones Vitales

```mermaid
graph TB
    subgraph "🦠 FUNCIONES DE LOS CULTIVOS MESÓFILOS"

        subgraph "Función 1: ACIDIFICACIÓN"
            F1A["Consumen LACTOSA<br/>(azúcar de la leche)"]
            F1B["Producen ÁCIDO LÁCTICO"]
            F1C["Bajan el pH<br/>(de 6.6 a 4.5-5.0)"]
            F1D["Resultado:<br/>• Coagulación<br/>• Conservación<br/>• Seguridad"]
        end

        subgraph "Función 2: SABOR Y AROMA"
            F2A["Metabolizan CITRATO"]
            F2B["Producen DIACETILO"]
            F2C["Sabor a MANTEQUILLA"]
            F2D["Resultado:<br/>• Complejidad<br/>• Identidad del producto"]
        end

        subgraph "Función 3: TEXTURA"
            F3A["Producen CO₂"]
            F3B["Algunos producen<br/>exopolisacáridos"]
            F3C["Resultado:<br/>• Ojos pequeños<br/>• Cremosidad"]
        end

    end

    F1A --> F1B --> F1C --> F1D
    F2A --> F2B --> F2C --> F2D
    F3A --> F3B --> F3C
```

---

## 🧬 3.0 Taxonomía Práctica: Conociendo a Nuestros Aliados

### 3.1 Visión General de los Géneros Principales

> [!info] Los Dos Grandes Grupos
> 
> En la práctica de quesería, los mesófilos se dividen en dos grupos principales según cómo fermentan:
> 
> | Grupo | Género Principal | Tipo de Fermentación |
> |---|---|---|
> | Productos | **Grupo 1** | *Lactococcus* |
> | **Homofermentativo** | Solo ácido láctico | **Grupo 2** |
> | *Leuconostoc* | **Heterofermentativo** | Ácido láctico + CO₂ + aroma |
> Los cultivos comerciales combinan ambos grupos en diferentes proporciones según el producto deseado.

---

### 3.2 GÉNERO *LACTOCOCCUS*: Los Acidificadores Principales

#### 3.2.1 Perfil General del Género

> [!abstract]- 🔬 Ficha Técnica: Género *Lactococcus*
> 
> **Taxonomía:**
> 
> -   Reino: Bacteria
> -   Filo: Firmicutes
> -   Clase: Bacilli
> -   Orden: Lactobacillales
> -   Familia: Streptococcaceae
> -   Género: *Lactococcus*
> 
> **Especie Principal en Lácteos:** *Lactococcus lactis*
> 
> **Morfología:**
> 
> -   Forma: Cocos (esféricas)
> -   Tamaño: 0.5-1.5 μm de diámetro
> -   Agrupación: Pares o cadenas cortas
> -   Gram: Positivas (se tiñen de violeta)
> -   Movilidad: No móviles
> -   Esporas: No forman esporas
> 
> **Características Generales:**
> 
> -   Anaerobias facultativas (funcionan con o sin oxígeno)
> -   Catalasa negativas (no producen burbujas con agua oxigenada)
> -   Homofermentativas (>95% del producto es ácido láctico)
> -   No patógenas (GRAS - Generally Recognized As Safe)
> 
> **[IMAGEN: Micrografía de *Lactococcus lactis* mostrando cocos en pares y cadenas cortas. Tinción Gram (violeta). Magnificación 1000x. Escala de referencia incluida. Estilo: imagen científica con etiquetas claras.]**

---

#### 3.2.2 *Lactococcus lactis* subsp. *lactis*: El Caballo de Trabajo

> [!abstract]- 🦠 Perfil Completo: *L. lactis* subsp. *lactis*
> 
> **Identificación:**
> 
> -   Nombre completo: *Lactococcus lactis* subspecies *lactis*
> -   Nombre común: "Lactis-lactis" o simplemente "lactis"
> 
> ---
> 
> **CONDICIONES DE CRECIMIENTO**
> 
> | Parámetro | Óptimo |
> |---|---|
> | Rango Funcional | Límite |
> | **Temperatura** | 25-30°C |
> | 10-40°C | Muere >45°C |
> | **pH inicial** | 6.0-6.5 |
> | 5.5-7.0 | Se inhibe <4.5 |
> | **Sal (NaCl)** | 0-2% |
> | 0-4% | Se inhibe >6% |
> | **Oxígeno** | Indiferente |
> | Aerobio/Anaerobio | — |
> | --- | **METABOLISMO Y PRODUCTOS** |
> ``` LACTOSA (C₁₂H₂₂O₁₁) ↓ [β-galactosidasa] GLUCOSA + GALACTOSA ↓ [glucólisis - vía EMP] 2 PIRUVATO ↓ [lactato deshidrogenasa] 2 ÁCIDO L-LÁCTICO
> 
> Rendimiento: ~95% del carbono → ácido L-láctico ```
> 
> **Productos de Fermentación:**
> 
> Producto
> 
> | Cantidad Relativa | Efecto |
> |---|---|
> | Ácido L-láctico | +++++ |
> | Acidificación, conservación | Otros ácidos |
> | + | Mínimo |
> | CO₂ | \- |
> | No produce | Etanol |
> | \- | No produce |
> | Diacetilo | \- |
> | No produce (normalmente) | --- |
> | **VELOCIDAD DE ACIDIFICACIÓN** | En leche a 25°C, inoculada al 2%: |
> | Tiempo | pH Aproximado |
> | Acidez (% ác. láct.) | 0 h |
> | 6.6 | 0.16% |
> | 4 h | 6.3 |
> | 0.20% | 8 h |
> | 5.8 | 0.30% |
> | 12 h | 5.2 |
> | 0.50% | 16 h |
> | 4.8 | 0.70% |
> | 20 h | 4.6 |
> | 0.85% | 24 h |
> | 4.5 | 0.90% |
> | --- | **ROL EN QUESERÍA** |
> -   Acidificación primaria de la leche
> -   Asistencia en coagulación con cuajo
> -   Promoción de sinéresis (expulsión de suero)
> -   Protección contra patógenos
> -   Contribución a textura firme
> 
> ---
> 
> **PARTICULARIDAD IMPORTANTE**
> 
> Algunas cepas de *L. lactis* subsp. *lactis* pueden metabolizar citrato si poseen un **plásmido específico**. Estas cepas se denominan *L. lactis* subsp. *lactis* **biovar *diacetylactis*** y se comportan de manera diferente (producen aroma a mantequilla).

---

#### 3.2.3 *Lactococcus lactis* subsp. *cremoris*: El Productor de Cremosidad

> [!abstract]- 🦠 Perfil Completo: *L. lactis* subsp. *cremoris*
> 
> **Identificación:**
> 
> -   Nombre completo: *Lactococcus lactis* subspecies *cremoris*
> -   Nombre común: "Cremoris"
> -   Origen del nombre: *cremor* (latín) = crema
> 
> ---
> 
> **DIFERENCIAS CLAVE CON subsp. *lactis***
> 
> | Característica | subsp. *lactis* |
> |---|---|
> | subsp. *cremoris* | Crecimiento a 40°C |
> | ✅ Sí | ❌ No |
> | Crecimiento en 4% NaCl | ✅ Sí |
> | ❌ No | Crecimiento a pH 9.2 |
> | ✅ Sí | ❌ No |
> | Hidrólisis de arginina | ✅ Sí |
> | ❌ No | Fermentación de maltosa |
> | ✅ Sí | ❌ No |
> | Tolerancia a estrés | Mayor |
> | Menor | Velocidad de acidificación |
> | Más rápida | Más lenta |
> | Sabor producido | Más ácido, limpio |
> | Más suave, cremoso | Textura resultante |
> | Más firme | Más cremosa |
> | --- | **¿POR QUÉ IMPORTA LA DIFERENCIA?** |
> | > [!tip] Implicación Práctica | > |
> > La subsp. *cremoris* produce quesos de **sabor más suave y delicado**, pero es más **frágil y exigente**. En cultivos mixtos industriales, suele ser la primera en perderse cuando hay problemas.
> > 
> > Para **baja tecnología andina**, la subsp. *lactis* es más robusta y confiable, aunque la combinación de ambas produce mejores resultados organolépticos.
> 
> ---
> 
> **CONDICIONES DE CRECIMIENTO (más restrictivas)**
> 
> | Parámetro | Óptimo |
> |---|---|
> | Rango Funcional | **Temperatura** |
> | 22-28°C | 10-37°C |
> | **pH inicial** | 6.2-6.5 |
> | 5.8-6.8 | **Sal (NaCl)** |
> | 0-1% | 0-2% |
> | --- | **ROL EN QUESERÍA** |
> -   Desarrollo de sabor suave y complejo
> -   Textura más cremosa en el producto final
> -   Considerada superior para quesos premium
> -   Base de quesos holandeses (Gouda, Edam)
> 
> ---
> 
> **EN EL CONTEXTO ANDINO**
> 
> La temperatura ambiente de la Sierra (15-22°C) favorece a *cremoris*, que puede trabajar cómodamente sin alcanzar los 40°C que la matarían. Esto es una **ventaja única** de nuestra región.

---

#### 3.2.4 *Lactococcus lactis* biovar *diacetylactis*: El Artista del Aroma

> [!abstract]- 🦠 Perfil Completo: Biovar *diacetylactis*
> 
> **Identificación:**
> 
> -   Nombre completo: *Lactococcus lactis* subsp. *lactis* biovar *diacetylactis*
> -   Nombre común: "Diacetylactis" o "Cit+" (citrato positivo)
> -   Abreviación en industria: "D" o "LD" (en combinación con Leuconostoc)
> 
> ---
> 
> **¿QUÉ LO HACE ESPECIAL?**
> 
> Esta **no es una subespecie separada**, sino una **variante** de *L. lactis* subsp. *lactis* que posee un **plásmido extra** que le permite metabolizar citrato.
> 
> > [!info] El Plásmido del Citrato
> > 
> > Un **plásmido** es un pequeño fragmento de ADN circular, separado del cromosoma principal, que puede transmitirse entre bacterias. El plásmido pCit contiene los genes para:
> > 
> | > -   **Citrato permeasa**: Transporta citrato al interior de la célula | > -   **Citrato liasa**: Rompe el citrato | > |
> |---|---|---|
> | > Sin este plásmido, la bacteria ignora el citrato presente en la leche. | --- | **LA MAGIA DEL METABOLISMO DEL CITRATO** |
> `CITRATO (presente naturalmente en leche, ~0.2%) ↓ [citrato permeasa - transporte] CITRATO (dentro de la célula) ↓ [citrato liasa] OXALOACETATO + ACETATO ↓ [decarboxilación] PIRUVATO + CO₂ ↓ [en condiciones de exceso de piruvato] α-ACETOLACTATO ↓ [decarboxilación oxidativa] ═══════════════════════════════════════ 🧈 DIACETILO (C₄H₆O₂) Responsable del AROMA A MANTEQUILLA ═══════════════════════════════════════ ↓ [si hay reducción] ACETOÍNA → 2,3-BUTANODIOL (menos aromáticos)`
> 
> **[IMAGEN: Diagrama bioquímico de la vía del citrato. Moléculas representadas con estructuras químicas simplificadas. Flecha destacada hacia diacetilo con nota "AROMA A MANTEQUILLA". CO₂ mostrado como burbujas. Estilo: diagrama de libro de texto, colores claros sobre fondo blanco.]**
> 
> ---
> 
> **PRODUCTOS DE FERMENTACIÓN DEL CITRATO**
> 
> | Producto | Efecto en el Producto Lácteo |
> |---|---|
> | **Diacetilo** | Aroma y sabor a mantequilla (el más importante) |
> | **CO₂** | Pequeños ojos/aperturas en queso; efervescencia leve |
> | **Acetato** | Contribuye a acidez y complejidad |
> | **Acetoína** | Precursor/producto de diacetilo, menos aromático |
> | **FACTORES QUE MAXIMIZAN PRODUCCIÓN DE DIACETILO** | Factor |
> | Condición Óptima | Explicación |
> | **pH** | 4.5-5.5 (ácido) |
> | Favorece la ruta hacia diacetilo | **Temperatura** |
> | 18-22°C (baja) | Fermentación lenta = más aroma |
> | **Oxígeno** | Presente |
> | Inhibe reducción a acetoína | **Citrato disponible** |
> | Sí | Es el sustrato necesario |
> | > [!tip] Aplicación Práctica para los Andes | > |
> > Las noches frescas andinas (10-15°C) permiten una fermentación lenta que **maximiza la producción de diacetilo**. Un buttermilk o crema ácida fermentado durante la noche fría desarrollará un aroma a mantequilla más intenso que uno fermentado durante el día más cálido.
> 
> ---
> 
> **PRODUCTOS DONDE ES ESENCIAL**
> 
> -   Buttermilk cultivado (el aroma característico)
> -   Crema ácida / natilla
> -   Mantequilla de cultivo
> -   Quesos tipo Gouda, Havarti, Colby
> -   Queso fresco andino aromático

---

### 3.3 GÉNERO *LEUCONOSTOC*: Los Artistas Heterofermentativos

#### 3.3.1 Perfil General del Género

> [!abstract]- 🔬 Ficha Técnica: Género *Leuconostoc*
> 
> **Taxonomía:**
> 
> -   Reino: Bacteria
> -   Filo: Firmicutes
> -   Clase: Bacilli
> -   Orden: Lactobacillales
> -   Familia: Leuconostocaceae
> -   Género: *Leuconostoc*
> 
> **Especies Principales en Lácteos:**
> 
> -   *Leuconostoc mesenteroides* subsp. *cremoris*
> -   *Leuconostoc lactis*
> 
> **Morfología:**
> 
> -   Forma: Cocos, a menudo ligeramente ovalados (lenticulares)
> -   Tamaño: 0.5-0.7 × 0.7-1.2 μm
> -   Agrupación: Pares o cadenas cortas
> -   Gram: Positivas
> -   Movilidad: No móviles
> -   Esporas: No forman esporas
> 
> **Características Distintivas:**
> 
> -   **HETEROFERMENTATIVAS OBLIGADAS** ← Diferencia fundamental
> -   Usan la vía de las pentosas-fosfato (no glucólisis clásica)
> -   Producen múltiples productos además de ácido láctico
> -   Catalasa negativas
> -   No patógenas
> 
> **[IMAGEN: Micrografía de *Leuconostoc* mostrando células ligeramente ovaladas en pares y cadenas. Comparación lado a lado con *Lactococcus* para mostrar diferencia sutil de forma. Estilo: imagen científica comparativa.]**

---

#### 3.3.2 *Leuconostoc mesenteroides* subsp. *cremoris*: El Heterofermentador Clave

> [!abstract]- 🦠 Perfil Completo: *Leuconostoc mesenteroides* subsp. *cremoris*
> 
> **Identificación:**
> 
> -   Nombre completo: *Leuconostoc mesenteroides* subspecies *cremoris*
> -   Nombre común: "Leuconostoc" (en contexto lácteo)
> -   Código en cultivos comerciales: "L" en tipos L y LD
> 
> ---
> 
> **EL METABOLISMO HETEROFERMENTATIVO: LA DIFERENCIA CLAVE**
> 
> A diferencia de *Lactococcus*, los *Leuconostoc* **no pueden usar la glucólisis clásica** porque carecen de la enzima aldolasa. Usan la **vía del fosfogluconato** (vía de las pentosas-fosfato):
> 
> 
> `GLUCOSA ↓ [vía del fosfogluconato] GLUCONATO-6-FOSFATO ↓ [decarboxilación] RIBULOSA-5-P + CO₂ ← ¡Aquí se produce el gas! ↓ [reorganización] XIULOSA-5-P ↓ [fosfoketolasa] GLICERALDEHÍDO-3-P + ACETIL-P ↓ ↓ ÁCIDO D-LÁCTICO ETANOL (o ACETATO)`
> 
> **PRODUCTOS DE FERMENTACIÓN:**
> 
> | Producto | Proporción |
> |---|---|
> | Efecto | **Ácido D-láctico** |
> | ~50% | Acidificación |
> | **CO₂** | ~25% |
> | Ojos, textura abierta | **Etanol** |
> | ~25% | Aroma, complejidad |
> | **Acetato** | Variable |
> | Sabor | **Diacetilo** (del citrato) |
> | + | Aroma a mantequilla |
> | > [!warning] Nota Importante: Ácido D vs L | > |
> | > *Leuconostoc* produce ácido **D-láctico**, mientras que *Lactococcus* produce ácido **L-láctico**. Esto tiene implicaciones: | > |
> | > -   El cuerpo humano metaboliza ambos, pero el L-láctico más fácilmente | > -   En productos para bebés, se prefiere solo L-láctico |
> | > -   Para adultos y quesos, la mezcla es beneficiosa para sabor | **CONDICIONES DE CRECIMIENTO** |
> | Parámetro | Óptimo |
> | Rango Funcional | **Temperatura** |
> | 20-25°C | 5-30°C |
> | **pH inicial** | 5.5-6.5 |
> | 4.5-7.0 | **Sal (NaCl)** |
> | 0-2% | 0-3% |
> | > [!tip] Sensibilidad a la Temperatura | > |
> | > *Leuconostoc* es **más sensible al calor** que *Lactococcus*. A temperaturas >30°C trabaja mal o muere. Esto es importante para: | > |
> | > -   No sobrecalentar durante pasteurización del cultivo madre | > -   No incubar a temperaturas demasiado altas |
> | > -   Las condiciones andinas (fresco) son ideales | **ROL EN QUESERÍA** |
> -   Producción de pequeños ojos irregulares (textura "abierta")
> -   Contribución de diacetilo al aroma
> -   Complejidad de sabor
> -   Textura ligeramente más abierta
> -   **No es un acidificador primario** — depende de *Lactococcus* para iniciar
> 
> ---
> 
> **RELACIÓN SIMBIÓTICA CON *LACTOCOCCUS***
> 
> *Leuconostoc* y *Lactococcus* tienen una relación de **cooperación**:
> 
> ```mermaid graph LR subgraph "Simbiosis Mesófila" LC["LACTOCOCCUS  
> • Acidifica primero  
> • Libera péptidos"] LN["LEUCONOSTOC  
> • Usa el pH ácido  
> • Aporta aroma/gas"] end
> 
> ```
> LC -->|"pH baja a 5.5-6.0<br/>Péptidos liberados"| LN
> LN -->|"Diacetilo<br/>CO₂"| PROD["PRODUCTO<br/>COMPLEJO"]
> LC --> PROD
> ```
> 
> ```
> 
> **Beneficios de la combinación:**
> 
> | Sin *Leuconostoc* | Con *Leuconostoc* |
> |---|---|
> | Sabor simple, solo ácido | Sabor complejo, mantecoso |
> | Textura cerrada | Textura con pequeños ojos |
> | Menos aromático | Más aromático |
---

### 3.4 Tabla Maestra: Resumen Comparativo de Especies

> [!abstract]- 📊 Tabla Maestra de Mesófilos
> 
> Característica
> 
> *L. lactis* subsp. *lactis*
> 
> *L. lactis* subsp. *cremoris*
> 
> *L. lactis* biovar *diacetylactis*
> 
> *Leuconostoc* spp.
> 
> **Tipo de fermentación**
> 
> Homo
> 
> | Homo | Homo + citrato |
> |---|---|
> | Hetero | **Producto principal** |
> | L-láctico | L-láctico |
> | L-láctico + diacetilo | D-láctico + CO₂ |
> | **Produce diacetilo** | ❌ |
> | ❌ | ✅ |
> | ✅ (del citrato) | **Produce CO₂** |
> | ❌ | ❌ |
> | ✅ | ✅ |
> | **T° óptima** | 25-30°C |
> | 22-28°C | 25-30°C |
> | 20-25°C | **Crece a 40°C** |
> | ✅ | ❌ |
> | ✅ | ❌ |
> | **Tolerancia NaCl** | 4% |
> | 2% | 4% |
> | 3% | **Velocidad acidificación** |
> | Rápida | Moderada |
> | Rápida | Lenta |
> | **Robustez general** | Alta |
> | Media | Alta |
> | Media-Baja | **Rol primario** |
> | Acidificación | Sabor/textura |
> | Aroma | Aroma/textura |
> | **¿Esencial?** | ✅ Sí |
> | Deseable | Muy deseable |
> | Deseable | **Símbolo en tipos** |
> | "O" | "O" |
> | "D" | "L" |
> | --- | **COMBINACIONES COMERCIALES (Tipos de Cultivo)** |
> | Tipo | Composición |
> | Productos | Características |
> | **O** | *lactis* + *cremoris* |
> | Solo ácido láctico | Sabor limpio, sin gas |
> | **L** | O + *Leuconostoc* |
> | Ácido + CO₂ | Textura abierta, algo aromático |
> | **D** | O + *diacetylactis* |
> | Ácido + diacetilo + CO₂ | Aromático, algo de textura |
> | **LD** | O + *Leuconostoc* + *diacetylactis* |
> | Todo | Complejo, aromático, textura |
> | > [!tip] Recomendación para Autosuficiencia Andina | > |
> > **Mantener un cultivo tipo LD** proporciona la máxima versatilidad. Es el "todoterreno" que sirve para:
> | > | > -   Queso fresco (buen sabor) | > -   Buttermilk (aromático) |
> |---|---|---|
> | > -   Crema ácida (tradicional) | > -   Quesos madurados (complejidad) | > |
> > El buttermilk comercial ecuatoriano típicamente contiene cultivo tipo LD, haciéndolo una excelente fuente inicial.

## 🌱 4.0 Fuentes de Cultivos Mesófilos en los Andes Ecuatorianos

### 4.1 Panorama de Fuentes Disponibles

> [!quote] Principio Rector  
> *"En un escenario post-colapso, la capacidad de identificar, obtener y propagar cultivos a partir de fuentes locales disponibles representa la diferencia entre la autosuficiencia láctea y la dependencia de suministros externos que ya no existen."*

Las fuentes de cultivos mesófilos se organizan en una jerarquía de **confiabilidad** y **accesibilidad**:

```mermaid
graph TB
    subgraph "🏆 JERARQUÍA DE FUENTES DE CULTIVOS MESÓFILOS"

        subgraph "NIVEL 1: Fuentes Comerciales Confiables"
            N1A["🥛 Buttermilk Comercial<br/>con cultivos vivos"]
            N1B["🫙 Crema Ácida Comercial<br/>con cultivos vivos"]
            N1C["📦 Cultivos Liofilizados<br/>(stockeados)"]
        end

        subgraph "NIVEL 2: Fuentes Perpetuas"
            N2A["⚪ Gránulos de Kéfir"]
            N2B["🧀 Suero de Quesería<br/>Artesanal Activa"]
        end

        subgraph "NIVEL 3: Fuentes Secundarias"
            N3A["🥛 Yogur<br/>(contiene algunos mesófilos)"]
            N3B["🌿 Fermentos Vegetales<br/>(adaptación requerida)"]
        end

        subgraph "NIVEL 4: Captura Silvestre"
            N4A["🐄 Leche Cruda<br/>(acidificación controlada)"]
            N4B["🌱 Fuentes Vegetales<br/>(histórico/experimental)"]
        end

    end

    N1A --> |"Más Confiable"| CULTIVO["🧫 CULTIVO<br/>MADRE<br/>MESÓFILO"]
    N1B --> CULTIVO
    N1C --> CULTIVO
    N2A --> |"Auto-perpetuo"| CULTIVO
    N2B --> CULTIVO
    N3A --> |"Requiere adaptación"| CULTIVO
    N3B --> CULTIVO
    N4A --> |"Riesgo mayor"| CULTIVO
    N4B --> |"Último recurso"| CULTIVO
```

---

### 4.2 FUENTE NIVEL 1A: Buttermilk Comercial

#### 4.2.1 Perfil Técnico del Buttermilk como Fuente

> [!info] ¿Qué es el Buttermilk Comercial?
> 
> El **buttermilk cultivado** (suero de mantequilla cultivado) es leche descremada o baja en grasa fermentada con cultivos mesófilos específicos. No debe confundirse con:
> 
> -   Buttermilk tradicional: subproducto líquido de hacer mantequilla (diferente)
> -   Buttermilk en polvo: producto seco sin cultivos vivos
> 
> [!abstract]- 🔬 Análisis Microbiológico del Buttermilk Comercial
> 
> **Composición Microbiana Típica:**
> 
> | Microorganismo | Concentración Típica (UFC/mL) | Función |
> |---|---|---|
> | *Lactococcus lactis* subsp. *lactis* | 10⁷ - 10⁸ | Acidificación primaria |
> | *Lactococcus lactis* subsp. *cremoris* | 10⁶ - 10⁷ | Textura, sabor suave |
> | *Lactococcus lactis* biovar *diacetylactis* | 10⁶ - 10⁷ | Aroma a mantequilla |
> | *Leuconostoc mesenteroides* | 10⁵ - 10⁶ | CO₂, aroma, complejidad |
> **Total aproximado:** 10⁸ - 10⁹ UFC/mL (cien millones a mil millones de bacterias por mililitro)
> 
> ---
> 
> **Composición Química Típica:**
> 
> | Componente | Valor Típico |
> |---|---|
> | Sólidos totales | 9-10% |
> | Proteína | 3.3-3.5% |
> | Grasa | 0.5-2% |
> | Lactosa | 4.0-4.5% |
> | Ácido láctico | 0.8-1.0% |
> | pH | 4.4-4.6 |
> | --- | **Características Técnicas Relevantes:** |
> | Parámetro | Valor |
> | Implicación | pH |
> | 4.4-4.6 | Ambiente ácido inhibe patógenos |
> | Viabilidad celular | Variable |
> | Depende de frescura y cadena de frío | Vida útil |
> | 2-3 semanas refrigerado | Usar lo más fresco posible |
> | Actividad residual de lactosa | Baja |
> | La mayor parte ya fermentada | Tipo de cultivo |
> | Generalmente LD | Contiene los 4 microorganismos clave |
---

#### 4.2.2 Selección Técnica del Buttermilk

> [!warning] Criterios de Selección Críticos
> 
> **NO TODO BUTTERMILK SIRVE.** Muchos productos comerciales están pasteurizados después de la fermentación, matando los cultivos vivos.

**Protocolo de Selección:**

```mermaid
graph TB
    subgraph "🔍 ÁRBOL DE DECISIÓN PARA SELECCIÓN DE BUTTERMILK"

        Q1{"¿La etiqueta indica<br/>'cultivos vivos activos'<br/>o 'live active cultures'?"}
        Q1 -->|No| RECHAZAR1["❌ RECHAZAR<br/>Probablemente pasteurizado post-fermentación"]
        Q1 -->|Sí| Q2

        Q2{"¿Fecha de caducidad<br/>tiene >10 días restantes?"}
        Q2 -->|No| RECHAZAR2["⚠️ Subóptimo<br/>Usar solo si no hay alternativa"]
        Q2 -->|Sí| Q3

        Q3{"¿Estuvo refrigerado<br/>correctamente en tienda?"}
        Q3 -->|No/Dudoso| RECHAZAR3["❌ RECHAZAR<br/>Cadena de frío rota"]
        Q3 -->|Sí| Q4

        Q4{"¿Al abrir tiene aroma<br/>ácido limpio, sin olores extraños?"}
        Q4 -->|No| RECHAZAR4["❌ RECHAZAR<br/>Contaminado o degradado"]
        Q4 -->|Sí| ACEPTAR["✅ ACEPTAR<br/>Proceder con propagación"]

    end
```

> [!abstract]- 📋 Checklist de Inspección del Buttermilk
> 
> **INSPECCIÓN DE EMPAQUE (antes de comprar):**
> 
> Criterio
> 
> | ✅ Aceptable | ❌ Rechazar |
> |---|---|
> | Etiquetado "cultivos vivos" | Claramente indicado |
> | No mencionado o "tratado térmicamente" | Fecha de caducidad |
> | \>10 días | <7 días o vencido |
> | Estado del empaque | Intacto, sin hinchazón |
> | Hinchado, dañado, manchado | Temperatura de exhibición |
> | Frío al tacto (<8°C estimado) | Tibio o a temperatura ambiente |
> | Ingredientes | Leche + cultivos |
> | Espesantes excesivos, conservantes | **INSPECCIÓN SENSORIAL (al abrir):** |
> | Criterio | ✅ Aceptable |
> | ❌ Rechazar | Aroma |
> | Ácido limpio, ligeramente mantecoso | Pútrido, amoniacal, a levadura fuerte |
> | Color | Blanco cremoso uniforme |
> | Amarillento, rosado, manchas | Textura |
> | Líquido espeso uniforme | Grumoso irregular, separación excesiva |
> | Sabor (pequeña muestra) | Ácido agradable, cremoso |
> | Amargo, metálico, desagradable | Superficie |
> | Limpia o ligera capa de nata | Moho visible, película extraña |
---

#### 4.2.3 Marcas y Disponibilidad en Ecuador

> [!abstract]- 🛒 Análisis de Mercado: Buttermilk en Ecuador
> 
> **SITUACIÓN ACTUAL (pre-colapso):**
> 
> El buttermilk cultivado **no es un producto común** en el mercado ecuatoriano tradicional. Sin embargo, existen opciones:
> 
> | Fuente | Disponibilidad | Tipo de Cultivo Esperado |
> |---|---|---|
> | Notas | **Supermercados grandes** (Supermaxi, Megamaxi) | Media |
> | Importado, variable | Buscar en sección de lácteos especiales | **Tiendas especializadas/gourmet** |
> | Baja | Variable | Más caro, menos común |
> | **Importación directa** | Posible | LD típicamente |
> | Requiere planificación | **Producción artesanal local** | Muy baja |
> | Variable | Contactar queserías artesanales | **ALTERNATIVA PRÁCTICA:** |
> Dado que el buttermilk puede ser difícil de encontrar en Ecuador, las siguientes alternativas son válidas:
> 
> 1.  **Crema ácida comercial** (más disponible)
> | 2.  **Yogur natural** (adaptación requerida, ver sección 4.5) | 3.  **Kéfir** (creciente disponibilidad) | 4.  **Suero de quesería artesanal** (si hay acceso) |
> |---|---|---|
> | --- | **ESTRATEGIA DE STOCKEO RECOMENDADA:** | Mientras sea posible: |
> | 1.  Adquirir buttermilk o crema ácida con cultivos vivos | 2.  Establecer cultivo madre inmediatamente | 3.  Propagar y mantener activo |
> | 4.  Crear respaldos congelados y secos | 5.  Adquirir y stockear cultivos liofilizados como respaldo adicional | **Proveedores de cultivos liofilizados que envían a Ecuador:** |
> -   Cultures for Health (USA) - envío internacional
> -   Cheese Making Supply (USA)
> -   Proveedores de Amazon con envío internacional
> -   Aliexpress (calidad variable, verificar origen)

---

### 4.3 FUENTE NIVEL 1B: Crema Ácida Comercial

#### 4.3.1 Perfil Técnico de la Crema Ácida

> [!info] Ventaja de la Crema Ácida en Ecuador
> 
> La **crema ácida** (natilla cultivada) es **más disponible** en Ecuador que el buttermilk y contiene esencialmente los **mismos cultivos mesófilos**.
> 
> [!abstract]- 🔬 Análisis Técnico de la Crema Ácida como Fuente
> 
> **Composición Microbiana:**
> 
> Idéntica al buttermilk en cuanto a especies, pero la **proporción puede variar** ligeramente. Típicamente contiene cultivo tipo D o LD.
> 
> | Microorganismo | Presencia |
> |---|---|
> | Función | *Lactococcus lactis* subsp. *lactis* |
> | ✅ | Acidificación |
> | *Lactococcus lactis* subsp. *cremoris* | ✅ |
> | Textura cremosa | *Lactococcus lactis* biovar *diacetylactis* |
> | ✅ | Aroma |
> | *Leuconostoc* spp. | Variable |
> | Puede o no estar presente | **Composición Química:** |
> | Componente | Crema Ácida |
> | Buttermilk | Diferencia |
> | Grasa | 12-20% |
> | 0.5-2% | Crema mucho más grasa |
> | Proteína | 2.5-3% |
> | 3.3-3.5% | Similar |
> | pH | 4.4-4.6 |
> | 4.4-4.6 | Igual |
> | Ácido láctico | 0.5-0.8% |
> | 0.8-1.0% | Similar |
> | **Implicación del Mayor Contenido Graso:** | La grasa no afecta negativamente a los cultivos, pero: |
> -   El cultivo madre resultante será más rico
> -   Al propagar en leche descremada, se "diluye" la grasa
> -   Los cultivos funcionan igual
> 
> ---
> 
> **MARCAS DISPONIBLES EN ECUADOR:**
> 
> | Marca | Tipo | ¿Cultivos Vivos? | Notas | Alpina Natilla |
> |---|---|---|---|---|
> | Crema cultivada | Verificar etiqueta | Amplia distribución | Toni | Variable |
> | Verificar | Disponible | Floralp | Artesanal | Probablemente sí |
> | Sierra norte | Rey Leche | Variable | Verificar | Variable |
> | Artesanales locales | Variable | Generalmente sí | Mejor opción si es fresco | > [!warning] Verificar Siempre |
> > Muchas "cremas ácidas" comerciales son **crema + ácido añadido** (no cultivada), o están **pasteurizadas después de fermentación**. SIEMPRE verificar:
> > 
> > -   "Cultivos vivos" en etiqueta
> > -   Lista de ingredientes (leche/crema + cultivos, no "ácido láctico" o "acidulante")

---

### 4.4 FUENTE NIVEL 2A: Gránulos de Kéfir

#### 4.4.1 Análisis Técnico del Kéfir como Fuente de Mesófilos

> [!info] El Kéfir como Reserva Perpetua
> 
> Los gránulos de kéfir contienen **múltiples especies mesófilas** además de levaduras. Aunque el perfil es diferente a un cultivo quesero puro, pueden servir como:
> 
> -   Fuente de emergencia cuando no hay otras opciones
> -   Cultivo para quesos frescos con perfil de sabor distintivo
> -   Respaldo perpetuo que no requiere propagación industrial
> 
> [!abstract]- 🔬 Composición Microbiológica del Kéfir Relevante para Quesería
> 
> **BACTERIAS MESÓFILAS PRESENTES EN GRÁNULOS DE KÉFIR:**
> 
> Género/Especie
> 
> | Concentración | Relevancia para Quesería |
> |---|---|
> | *Lactococcus lactis* | 10⁷-10⁸/g |
> | ✅ Alta - acidificador primario | *Lactobacillus kefiri* |
> | 10⁷-10⁸/g | ⚠️ Media - sabor distintivo |
> | *Lactobacillus kefiranofaciens* | 10⁶-10⁷/g |
> | ⚠️ Produce kefirano (textura) | *Leuconostoc* spp. |
> | 10⁵-10⁶/g | ✅ Alta - aroma, CO₂ |
> | *Acetobacter* spp. | 10⁴-10⁵/g |
> | ⚠️ Puede dar acidez acética | **LEVADURAS PRESENTES:** |
> | Género/Especie | Concentración |
> | Efecto en Queso | *Saccharomyces* spp. |
> | 10⁵-10⁶/g | Fermentación alcohólica, CO₂ |
> | *Kluyveromyces marxianus* | 10⁴-10⁵/g |
> | Sabor, aroma | *Candida kefir* |
> | 10⁴-10⁵/g | Metabolismo complejo |
> | --- | **VENTAJAS TÉCNICAS:** |
> | Aspecto | Beneficio |
> | Autoperpetuo | No requiere propagación en leche fresca constante |
> | Biodiversidad | Resistente a fagos por diversidad microbiana |
> | Robustez | Sobrevive condiciones adversas |
> | Almacenamiento | Puede secarse y reactivarse |
> | **DESVENTAJAS TÉCNICAS:** | Aspecto |
> | Limitación | Perfil de sabor |
> | Distintivo "a kéfir", no neutro | Levaduras |
> | Pueden crear textura más abierta/gasificada | Acidez acética |
> | Puede desarrollar notas avinagradas | Predictibilidad |
> | Menos controlable que cultivos puros | --- |
> | **USO TÉCNICO EN QUESERÍA:** | Método |
> | Procedimiento | Resultado |
> | **Suero de kéfir como inóculo** | Usar el suero separado (5-10%) |
> | Queso fresco con notas de kéfir | **Kéfir líquido diluido** |
> | Kéfir filtrado al 3-5% | Similar al anterior |
> | **Gránulos directamente** | No recomendado |
> | Impredecible | **Cultivo "limpiado"** |
> | Propagar en leche pasteurizada, seleccionar | Puede purificar parcialmente |
---

#### 4.4.2 Disponibilidad de Kéfir en Ecuador

> [!abstract]- 🛒 Fuentes de Gránulos de Kéfir en Ecuador
> 
> Fuente
> 
> | Ubicación | Costo Aproximado |
> |---|---|
> | Confiabilidad | **Grupos de Facebook** |
> | Nacional | Donación - $5 |
> | Variable | **Mercado Libre Ecuador** |
> | Nacional | $3-10 |
> | Media | **Tiendas naturistas** |
> | Ciudades principales | $5-15 |
> | Media-Alta | **Comunidades de fermentación** |
> | Quito, Guayaquil, Cuenca | Donación/intercambio |
> | Alta | **WhatsApp grupos locales** |
> | Variable | Variable |
> | Variable | **RECOMENDACIÓN:** |
> | 1.  Obtener gránulos de fuente confiable | 2.  Verificar actividad (deben fermentar leche en 24h a temperatura ambiente) |
> | 3.  Mantener como **respaldo perpetuo**, no como cultivo quesero primario | 4.  Usar para quesos frescos cuando el sabor distintivo sea aceptable |
---

### 4.5 FUENTE NIVEL 3A: Yogur Natural

#### 4.5.1 Análisis Técnico del Yogur como Fuente (Parcial) de Mesófilos

> [!warning] Advertencia Importante
> 
> El yogur contiene principalmente **cultivos TERMÓFILOS** (*S. thermophilus* + *L. bulgaricus*), **NO mesófilos**. Sin embargo, algunos yogures comerciales contienen **adiciones probióticas** que pueden incluir cepas mesófilas.
> 
> [!abstract]- 🔬 Análisis de Contenido Microbiano del Yogur
> 
> **CULTIVOS OBLIGATORIOS DEL YOGUR:**
> 
> | Microorganismo | Tipo |
> |---|---|
> | ¿Útil para Quesería Mesófila? | *Streptococcus thermophilus* |
> | Termófilo | ❌ No trabaja a T° ambiente andina |
> | *Lactobacillus bulgaricus* | Termófilo |
> | ❌ No trabaja a T° ambiente andina | **ADICIONES PROBIÓTICAS POSIBLES (verificar etiqueta):** |
> | Microorganismo | Tipo |
> | ¿Útil? | *Lactobacillus acidophilus* |
> | Mesófilo/Termófilo | ⚠️ Parcialmente |
> | *Lactobacillus casei* | Mesófilo |
> | ⚠️ Posible, pero no tradicional quesero | *Lactobacillus rhamnosus* |
> | Mesófilo | ⚠️ Similar |
> | *Bifidobacterium* spp. | Variable |
> | ❌ No relevante para quesería | --- |
> | **PROCEDIMIENTO DE ADAPTACIÓN (EXPERIMENTAL):** | Si el yogur es la **única fuente disponible**: |
> | 1.  Seleccionar yogur con "probióticos" además de cultivos tradicionales | 2.  Inocular leche pasteurizada con yogur (10%) |
> | 3.  Incubar a **temperatura ambiente andina** (18-22°C), no a 43°C | 4.  Las cepas termófilas NO crecerán; cualquier mesófilo presente SÍ crecerá |
> | 5.  Si hay acidificación en 24-48h → hay algo mesófilo presente | 6.  Propagar 3-5 veces a temperatura ambiente para seleccionar |
> | > [!caution] Resultados Impredecibles | > Este método es **experimental y poco confiable**. El cultivo resultante: |
> | > | > -   Puede no contener *Lactococcus* (el acidificador ideal) |
> | > -   Puede tener perfil de sabor atípico | > -   Puede fallar completamente |
> | > | > Usar solo como último recurso. |
---

### 4.6 FUENTE NIVEL 4A: Captura Silvestre desde Leche Cruda

#### 4.6.1 Principios Técnicos de la Captura Silvestre

> [!quote] Perspectiva Histórica  
> *"Durante milenios, antes de la microbiología, los lecheros 'capturaban' cultivos sin saberlo. Simplemente dejaban la leche acidificarse espontáneamente y usaban el resultado exitoso para el siguiente lote. Estamos recuperando ese conocimiento ancestral, pero ahora con comprensión científica de los riesgos."*
> 
> [!danger] Advertencia de Seguridad
> 
> La captura silvestre conlleva **riesgos reales de patógenos**. Solo debe intentarse cuando:
> 
> 1.  No hay ninguna otra fuente de cultivo disponible
> 2.  La leche proviene de animal **propio**, con historial sanitario conocido
> 3.  El ordeño fue **impecablemente higiénico**
> 4.  Se comprenden y aceptan los riesgos
> 5.  Los primeros productos se consumen con precaución
> 
> [!abstract]- 🔬 Microbiología de la Leche Cruda Andina
> 
> **FLORA TÍPICA DE LECHE CRUDA BIEN OBTENIDA:**
> 
> | Grupo Microbiano | Concentración Típica (UFC/mL) |
> |---|---|
> | Origen | **BAL (deseables)** |
> | 10² - 10⁴ | Canal del pezón, ambiente |
> | *Lactococcus* spp. | 10¹ - 10³ |
> | Pezón, ambiente | *Lactobacillus* spp. |
> | 10¹ - 10³ | Pezón, ambiente |
> | *Leuconostoc* spp. | 10¹ - 10² |
> | Ambiente, plantas | *Enterococcus* spp. |
> | 10² - 10³ | Intestino, ambiente |
> | **Micrococos/Staph** | 10² - 10⁴ |
> | Piel | **Coliformes** |
> | 10¹ - 10³ | Contaminación fecal |
> | **Pseudomonas** | Variable |
> | Agua, ambiente | **Esporulados** |
> | 10¹ - 10² | Suelo, heno |
> | **NOTA SOBRE ALTITUD:** | La leche de vacas en altura (>2500 msnm) puede tener: |
> -   Menor carga total de mesófilos (temperaturas más bajas)
> -   Mayor proporción de psicrótrofos
> -   Flora diferente según alimentación (pasto vs balanceado)
> 
> ---
> 
> **DINÁMICA DE FERMENTACIÓN ESPONTÁNEA:**
> 
> | Al dejar leche cruda a temperatura ambiente andina (15-20°C): | Fase | Tiempo |
> |---|---|---|
> | Evento Microbiológico | Indicadores | Lag |
> | 0-4h | Adaptación, poco crecimiento | Sin cambios visibles |
> | Competencia | 4-12h | Múltiples grupos crecen |
> | Posible turbidez | Dominio | 12-24h |
> | Un grupo empieza a dominar | Cambio de olor | **Victoria BAL** |
> | 24-48h | pH baja, BAL dominan | Coagulación ácida, olor limpio |
> | **Victoria Otros** | 24-48h | pH alto, proteólisis |
> | Olor pútrido, textura anómala | **El resultado depende de:** | 1.  Flora inicial (qué bacterias estaban presentes) |
> | 2.  Temperatura (favorece diferentes grupos) | 3.  Competencia (quién crece más rápido) | 4.  Suerte |
---

#### 4.6.2 Protocolo Técnico de Captura Silvestre

> [!abstract]- 📋 PROTOCOLO: Captura Silvestre Controlada de Cultivo Mesófilo
> 
> **Código:** PROC-NTA-6.7.0a-001
> 
> **Clasificación de Riesgo:** ⚠️ ALTO - Solo personal experimentado
> 
> ---
> 
> **REQUISITOS PREVIOS OBLIGATORIOS:**
> 
> | Requisito | Verificación |
> |---|---|
> | Animal propio con historial conocido | ✅ Sin mastitis, sin enfermedades, sin antibióticos recientes |
> | Ordeño higiénico impecable | ✅ Protocolo completo de `[[PC-6.7-T3]]` |
> | Leche recién ordeñada | ✅ <1 hora desde ordeño |
> | Capacidad de evaluación sensorial | ✅ Experiencia previa con lácteos |
> | Aceptación del riesgo | ✅ Comprende que puede fallar o ser peligroso |
> | --- | **MATERIALES:** |
> | Material | Cantidad |
> | Especificación | Leche cruda recién ordeñada |
> | 500 mL - 1 L | De animal verificado sano |
> | Recipientes de vidrio con tapa | 3-4 |
> | Esterilizados (hervidos 10 min) | Tela limpia para cubrir |
> | 1 | Permite paso de aire, excluye insectos |
> | Termómetro | 1 |
> | Verificado | Lugar con temperatura estable |
> | — | 18-22°C ideal para Andes |
> | --- | **PROCEDIMIENTO:** |
> | **DÍA 0: Preparación e Incubación Inicial** | 1.  **Obtener leche fresca** (<1 hora desde ordeño) |
>     -   Descartar primeros chorros
>     -   Filtrar a través de tela limpia
>     -   Verificar aspecto normal
> 2.  **Dividir en múltiples recipientes**
>     -   Usar 3-4 recipientes de 150-200 mL cada uno
>     -   Esto permite evaluar múltiples resultados
>     -   Etiquetar cada uno
> 3.  **Cubrir e incubar**
>     -   Cubrir con tela (no sellar herméticamente)
>     -   Colocar en lugar limpio, protegido de luz directa
>     -   Temperatura: 18-22°C (ambiente andino)
>     -   Documentar hora y temperatura
> 
> **DÍAS 1-2: Observación y Evaluación**
> 
> | 4.  **Monitoreo cada 8-12 horas:** | Hora |
> |---|---|
> | Observación | Registro |
> | 12h | Aspecto, olor, temperatura |
> | Notas | 24h |
> | Cambios de textura, olor, pH si es posible | Notas |
> | 36h | Coagulación, evaluación |
> | Decisión | 48h |
> | Evaluación final | Decisión |
> | 5.  **Evaluación de cada recipiente:** | Indicador |
> | ✅ ÉXITO (BAL dominaron) | ❌ FALLO (descartar) |
> | **Olor** | Ácido limpio, lácteo, "leche cortada" |
> | Pútrido, amoniacal, fecal, químico | **Coagulación** |
> | Uniforme, gel suave | Irregular, grumoso, separación sucia |
> | **Color** | Blanco/crema normal |
> | Amarillo, rosa, verde, gris | **Suero** |
> | Claro, amarillo-verdoso | Turbio, oscuro, maloliente |
> | **Superficie** | Limpia o ligera nata |
> | Moho, colonias visibles | **Sabor** (pequeña muestra) |
> | Ácido, lácteo, limpio | Amargo, rancio, desagradable |
> | **DÍA 2-3: Decisión y Primer Pase** | 6.  **Seleccionar el mejor recipiente** |
>     -   Si ninguno es claramente exitoso → DESCARTAR TODO
>     -   Si hay duda → DESCARTAR
>     -   Solo proceder con resultado claramente positivo
> 7.  **Primer pase de propagación (crítico):**
>     -   Pasteurizar 300 mL de leche fresca (85°C × 30 min)
>     -   Enfriar a 22°C
>     -   Inocular con **10% del cultivo silvestre** (30 mL)
>     -   Incubar 20-24 horas a 20-22°C
> 
> **DÍAS 4-10: Pases de Estabilización**
> 
> | 8.  **Realizar 4-5 pases sucesivos:** | Pase |
> |---|---|
> | Procedimiento | Evaluación Esperada |
> | 1° | 10% inóculo en leche pasteurizada |
> | Puede ser lento/débil | 2° |
> | 5% inóculo | Debería mejorar |
> | 3° | 5% inóculo |
> | Más consistente | 4° |
> | 3-5% inóculo | Comportamiento predecible |
> | 5° | 3% inóculo |
> | Cultivo estabilizado | 9.  **Documentar cada pase:** |
>     -   Tiempo de acidificación
>     -   pH alcanzado (si es posible medir)
>     -   Aroma y sabor
>     -   Textura
> 
> **VERIFICACIÓN FINAL:**
> 
> | 10.  **Criterios de aceptación:** | Criterio | Mínimo Aceptable |
> |---|---|---|
> | Acidificación consistente | Tiempo similar en pases 3, 4, 5 | pH alcanzado |
> | <5.0 en 24h a 22°C | Aroma | Limpio, ácido, sin notas extrañas |
> | Sabor | Agradable, sin amargor ni rancidez | Textura |
> | Gel uniforme, sin grumos | Si todos los criterios se cumplen → **Cultivo silvestre establecido** | Si hay dudas persistentes → **Descartar y reintentar o buscar otra fuente** |
> | --- | **LIMITACIONES DEL CULTIVO SILVESTRE:** | Aspecto |
> | Implicación | Composición desconocida | No se sabe qué especies contiene |
> | Puede carecer de aromáticos | Posiblemente sin *Leuconostoc* ni *diacetylactis* | Perfil de sabor único |
> | Diferente a cultivos comerciales | Menor predictibilidad | Variación entre lotes |
> | Posible presencia de no deseables | *Enterococcus*, etc. | **RECOMENDACIÓN:** |
> Usar cultivo silvestre solo como **último recurso** o **experimento controlado**. Priorizar fuentes comerciales o perpetuas (kéfir) cuando estén disponibles.

---

## 🧪 5.0 Obtención Práctica: Protocolos de Propagación

### 5.1 Protocolo Maestro: Creación de Cultivo Madre desde Buttermilk/Crema Ácida

> [!abstract]- 📋 PROTOCOLO DETALLADO: Cultivo Madre Mesófilo desde Fuente Comercial
> 
> **Código:** PROC-NTA-6.7.0a-002
> 
> **Objetivo:** Establecer un cultivo madre mesófilo tipo LD activo y saludable a partir de buttermilk o crema ácida comercial con cultivos vivos.
> 
> **Aplicación:** Condiciones andinas (2000-3500 msnm), temperatura ambiente 15-22°C
> 
> ---
> 
> **MATERIALES Y EQUIPOS:**
> 
> | Material | Cantidad | Especificación |
> |---|---|---|
> | Alternativa Andina | Buttermilk o crema ácida | 100-150 mL |
> | Con cultivos vivos activos | — | Leche fresca |
> | 1 litro | Entera, pasteurizada o cruda de fuente segura | Leche de vaca local |
> | Olla de acero/esmalte | 2+ litros | Limpia |
> | Olla de aluminio grueso (subóptimo) | Termómetro | 1 |
> | Rango 0-100°C | — | Recipiente con tapa |
> | 1-1.5 L | Vidrio o plástico alimentario | Frasco de conserva |
> | Cuchara de mango largo | 1 | Acero o madera |
> | — | Baño de agua fría | — |
> | Para enfriamiento | Agua de acequia/pozo andino | Fuente de calor |
> | — | Estufa, fogón | Fogón de leña, cocina de inducción |
> | --- | **PARÁMETROS TÉCNICOS CRÍTICOS:** | Parámetro |
> | Valor Objetivo | Tolerancia | Consecuencia de Desviación |
> | T° pasteurización | 85°C | +5/-0°C |
> | <80°C: competidores sobreviven | Tiempo pasteurización | 30 min |
> | +∞/-0 min | <30 min: riesgo de patógenos | T° inoculación |
> | 22°C | ±3°C | \>30°C: estrés térmico; <18°C: muy lento |
> | % de inóculo | 5-10% | ±2% |
> | Menos: lento; Más: agota sustrato | T° incubación | 20-22°C |
> | ±3°C | Fuera de rango: fermentación subóptima | Tiempo incubación |
> | 16-24 h | Variable | Depende de temperatura y actividad |
> | pH final objetivo | 4.5-4.7 | ±0.2 |
> | Indica acidificación completa | --- | **PROCEDIMIENTO PASO A PASO:** |
> ```
> ┌─────────────────────────────────────────────────────────────┐
> └─────────────────────────────────────────────────────────────┘
> ```
> 
> **1.1 Preparación del Área de Trabajo**
> 
> | 1.  Lavar manos exhaustivamente con jabón (mínimo 20 segundos) | 2.  Limpiar superficie de trabajo con agua caliente |
> |---|---|
> | 3.  Verificar que todos los utensilios estén limpios | **1.2 Sanitización de Equipos** |
> | Método | Procedimiento |
> | Tiempo | **Hervido** (preferido) |
> | Sumergir en agua hirviendo | 5 min |
> | **Escaldado** | Verter agua hirviendo sobre el equipo |
> | Cubrir completamente | **Químico** |
> | Solución de lejía 1:100, luego enjuague | 2 min contacto |
> | **1.3 Preparación del Inóculo** | 4.  Sacar buttermilk/crema ácida del refrigerador |
> | 5.  Dejar a temperatura ambiente 30 minutos (atemperar) | 6.  Verificar sensorialmente: |
>     -   Olor: ácido limpio, sin notas extrañas
>     -   Aspecto: color normal, sin moho
> 7.  Medir volumen necesario: **50-100 mL por litro de leche**
> 
> 
> ```
> ┌─────────────────────────────────────────────────────────────┐
> └─────────────────────────────────────────────────────────────┘
> ```
> 
> **2.1 Calentamiento**
> 
> 8.  Verter 1 litro de leche en olla
>     
> 9.  Calentar a fuego MEDIO (no alto)
>     
> 10.  Agitar constantemente con movimientos que cubran el fondo
>     
> 11.  Monitorear temperatura continuamente
>     
> 
> > [!warning] Atención a la Altitud  
> > En los Andes (2800 msnm), el agua hierve a ~92°C. Esto NO afecta la pasteurización ya que 85°C se alcanza normalmente. Sin embargo, si la leche "hierve" a una temperatura menor de lo esperado, verificar el termómetro.
> 
> **2.2 Mantenimiento a 85°C**
> 
> 12.  Una vez alcanzados 85°C, **iniciar temporizador**
> 13.  Mantener entre 85-90°C durante **30 minutos exactos**
> 14.  Ajustar fuego para mantener temperatura estable
> 15.  Continuar agitando para:
>     -   Evitar quemado en el fondo
>     -   Distribuir calor uniformemente
>     -   Prevenir formación de nata
> 
> | Minuto | Verificación | 0 |
> |---|---|---|
> | Inicio: T° = 85°C, iniciar tiempo | 10 | Verificar T° ≥ 85°C |
> | 20 | Verificar T° ≥ 85°C | 30 |
> | Fin: retirar del calor | > [!tip] ¿Por Qué 85°C y No 63°C? | > |
> | > Para crear un cultivo madre, usamos temperatura más alta (85°C) porque: | > | > Razón |
> | > | > Explicación | > |
> | > Destrucción de competidores | > | > Elimina bacterias silvestres que competirían |
> | > | > Destrucción de fagos | > |
> | > Los bacteriófagos mueren a esta temperatura | > | > Desnaturalización de proteínas del suero |
> | > | > Mejora textura del producto | > |
> | > Mayor margen de seguridad | > | > Reduce riesgo de patógenos termoresistentes |
> ```
> ┌─────────────────────────────────────────────────────────────┐
> └─────────────────────────────────────────────────────────────┘
> ```
> 
> **3.1 Enfriamiento Rápido**
> 
> 16.  Retirar olla del calor inmediatamente al completar 30 min
> 17.  Colocar en baño de agua fría:
>     -   En los Andes: el agua de pozo/acequia (~10-15°C) es ideal
>     -   Añadir hielo si está disponible
> | 18.  Agitar la leche mientras se enfría para acelerar | 19.  Monitorear temperatura cada 5 minutos |
> |---|---|
> | **3.2 Objetivo de Temperatura** | T° Actual |
> | Acción | \>30°C |
> | Continuar enfriando | 25-30°C |
> | Casi listo | **22°C** |
> | ✅ **ÓPTIMO para inoculación** | 20°C |
> | Aceptable | <18°C |
> | Recalentar ligeramente (baño maría tibio) | **Tiempo típico de enfriamiento:** 15-30 minutos con baño de agua fría |
> ```
> ┌─────────────────────────────────────────────────────────────┐
> └─────────────────────────────────────────────────────────────┘
> ```
> 
> **4.1 Verificación Pre-Inoculación**
> 
> -   [ ]  Temperatura de leche: 20-25°C
> -   [ ]  Inóculo atemperado (no frío)
> -   [ ]  Utensilios de transferencia sanitizados
> -   [ ]  Recipiente de incubación sanitizado y seco
> 
> **4.2 Inoculación**
> 
> 1.  Medir volumen de inóculo:
>     
>     -   Para 1L de leche: 50-100 mL de buttermilk/crema ácida
>     -   Usar **10% para primera propagación** (más inóculo = mayor seguridad)
>     -   Añadir inóculo a la leche enfriada
> 2.  Mezclar suave pero completamente:
>     
>     -   Mínimo 30 segundos de agitación
>     -   Asegurar distribución uniforme
>     -   Evitar incorporar aire excesivo
> 
> **4.3 Transferencia**
> 
> 1.  Verter la leche inoculada al recipiente de incubación
> 2.  Tapar (no herméticamente; las BAL producen algo de CO₂)
> 3.  Si el recipiente tiene tapa de rosca, dejar ligeramente floja
> 
> 
> ```
> ┌─────────────────────────────────────────────────────────────┐
> └─────────────────────────────────────────────────────────────┘
> ```
> 
> **5.1 Condiciones de Incubación**
> 
> | Parámetro | Óptimo | Notas para Andes |
> |---|---|---|
> | Temperatura | 20-22°C | Temperatura ambiente diurna en Sierra |
> | Luz | Oscuridad o sombra | Proteger de luz solar directa |
> | Movimiento | Ninguno | No agitar durante incubación |
> | Tiempo | 16-24 horas | Verificar a las 16h |
> | **5.2 Ubicación Ideal en Casa Andina** | Ubicación | T° Típica |
> | Idoneidad | Interior de casa durante el día | 18-22°C |
> | ✅ Ideal | Cerca de la cocina (no sobre el fogón) | 20-25°C |
> | ✅ Bueno | Alacena cerrada | 18-20°C |
> | ✅ Bueno | Sótano/bodega | 12-16°C |
> | ⚠️ Muy frío, más lento | Exterior a la sombra | Variable |
> | ❌ Evitar (cambios bruscos) | Refrigerador | 4°C |
> | ❌ No fermentará | > [!tip] Aprovechando el Clima Andino | > |
> > Las noches andinas son frías (8-12°C), lo que ralentizaría demasiado la fermentación. Iniciar la incubación en la **mañana** permite que el cultivo trabaje durante el día más cálido. La fermentación más lenta nocturna contribuye a desarrollo de aroma.
> > 
> | > **Horario recomendado:** | > |
> |---|---|
> | > -   Pasteurizar: 7-8 AM | > -   Inocular: 8-9 AM |
> | > -   Verificar: 12-2 AM del día siguiente (16-18h) | > -   Finalizar: 6-8 AM del día siguiente (22-24h) |
> | **5.3 Monitoreo Durante Incubación** | Hora |
> | Acción | Indicador de Progreso |
> | 0h | Inicio |
> | Leche líquida, pH ~6.5 | 8h |
> | Observación (sin mover) | Puede haber leve turbidez |
> | 12h | Observación |
> | Inicio de espesamiento posible | 16h |
> | Verificación | Debería estar espesando |
> | 20h | Verificación |
> | Debería estar casi listo | 24h |
> | Evaluación final | Gel firme, aroma ácido |
> ```
> ┌─────────────────────────────────────────────────────────────┐
> └─────────────────────────────────────────────────────────────┘
> ```
> 
> **6.1 Indicadores de Éxito**
> 
> | Indicador | ✅ Éxito |
> |---|---|
> | ❌ Fallo | **Textura** |
> | Espesado uniformemente, tipo yogur bebible espeso | Líquido sin cambio, o cuajado irregular |
> | **Aroma** | Ácido limpio, ligeramente mantecoso |
> | Sin cambio, o desagradable/pútrido | **Color** |
> | Blanco cremoso, uniforme | Cambios de color, manchas |
> | **Superficie** | Limpia, posiblemente pequeñas burbujas |
> | Moho, película extraña | **Sabor** (pequeña muestra) |
> | Ácido agradable, cremoso | Amargo, rancio, desagradable |
> | **pH** (si puede medir) | 4.5-4.7 |
> | \>5.5 (fallo) o <4.0 (sobre-fermentado) | **6.2 Tabla de Decisiones** |
> | Situación | Interpretación |
> | Acción | Todo correcto a 16-20h |
> | Fermentación exitosa | Proceder a refrigeración |
> | Todo correcto a 24h | Fermentación exitosa (normal) |
> | Proceder a refrigeración | Espesando pero lento a 24h |
> | Temperatura baja o inóculo débil | Esperar 6-8h más, verificar |
> | Sin cambios a 24h | Inóculo muerto o inhibidores |
> | Descartar, reintentar con fuente fresca | Olor anormal en cualquier momento |
> | Contaminación | Descartar inmediatamente |
> | Moho visible | Contaminación fúngica |
> | Descartar inmediatamente | **6.3 Finalización** |
> | Una vez verificado el éxito: | 4.  **Refrigerar inmediatamente** |
>     -   Transferir a la parte más fría del refrigerador
>     -   Objetivo: <8°C en menos de 2 horas
>     -   En los Andes sin electricidad: zona más fría de la casa, sótano, o enfriar en agua de pozo
>     -   **Etiquetar**
>     
>     
>     `CULTIVO MADRE MESÓFILO Fecha: ___/___/___ Fuente: Buttermilk [Marca] Pase #: 1 pH final: ___ Próx. propagación: ___/___/___`
>     
> 5.  **Planificar siguiente propagación**
>     
>     -   Propagar dentro de 5-7 días
>     -   Guardar siempre una porción como respaldo
> 
> ---
> 
> **RENDIMIENTO ESPERADO:**
> 
> -   1 litro de cultivo madre activo
> -   Suficiente para inocular 10-20 litros de leche en producción
> -   Base para siguiente propagación
> 
> **TASA DE ÉXITO ESPERADA:**
> 
> Con inóculo fresco y buenas prácticas: >95%

---

### 5.2 Parámetros Técnicos de Propagación según Condiciones Andinas

> [!abstract]- 📊 Tabla de Ajuste de Parámetros por Temperatura Ambiente
> 
> La temperatura ambiente en los Andes varía significativamente según:
> 
> -   Hora del día (variación diurna de 10-15°C)
> -   Estación (seca vs lluviosa)
> -   Altitud específica
> -   Ubicación (interior vs exterior)
> 
> **AJUSTES DE PARÁMETROS:**
> 
> | T° Ambiente | Tiempo Incubación |
> |---|---|
> | % Inóculo | Notas |
> | 12-15°C | 30-36 horas |
> | 10% | Muy lento; envolver para mantener calor |
> | 15-18°C | 24-30 horas |
> | 7-10% | Lento pero funcional |
> | **18-22°C** | **18-24 horas** |
> | **5-7%** | **Óptimo para Andes** |
> | 22-25°C | 14-18 horas |
> | 5% | Más rápido, monitorear |
> | 25-28°C | 10-14 horas |
> | 3-5% | Rápido, riesgo de sobre-acidificación |
> | \>28°C | <10 horas |
> | 3% | Muy rápido; acercándose a límite |
> | --- | **ESTRATEGIAS PARA DÍAS FRÍOS (T° < 15°C):** |
> | Estrategia | Descripción |
> | Implementación | Envolver recipiente |
> | Aislamiento térmico | Mantas, toallas, heno |
> | Colocar cerca de fuente de calor | Calor pasivo |
> | Cerca (no sobre) cocina de leña | Usar olla con agua tibia |
> | Baño maría pasivo | Recipiente dentro de olla con agua tibia (no caliente) |
> | Aumentar inóculo | Más bacterias = más calor metabólico |
> | Usar 10-15% en lugar de 5% | Esperar más tiempo |
> | Fermentación lenta pero viable | Hasta 48h si es necesario |
> | **ESTRATEGIAS PARA DÍAS CÁLIDOS (T° > 25°C):** | Estrategia |
> | Descripción | Implementación |
> | Ubicar en lugar más fresco | Reducir temperatura |
> | Sótano, lado sur de la casa | Reducir inóculo |
> | Fermentación más lenta | Usar 3% en lugar de 5% |
> | Iniciar por la tarde | Aprovechar noche fría |
> | Inocular a las 4-5 PM | Monitorear más frecuentemente |
> | Evitar sobre-acidificación | Verificar cada 6 horas |
---

## 🔍 6.0 Evaluación Técnica de Cultivos sin Laboratorio

### 6.1 Principios de Evaluación

> [!info] Filosofía de Evaluación en Baja Tecnología
> 
> Sin acceso a laboratorio microbiológico, la evaluación de cultivos se basa en:
> 
> 1.  **Indicadores indirectos** de actividad microbiana (pH, textura, aroma)
> 2.  **Evaluación sensorial calibrada** (sabor, olor)
> 3.  **Observación del comportamiento** (tiempo de fermentación, consistencia)
> 4.  **Comparación con referencias** conocidas
> 
> Estos métodos, aunque menos precisos que análisis de laboratorio, son **suficientes** para gestión práctica de cultivos en autosuficiencia.

---

### 6.2 Test de Actividad del Cultivo

> [!abstract]- 📋 PROTOCOLO: Test de Actividad de Cultivo Mesófilo
> 
> **Código:** TEST-NTA-6.7.0a-001
> 
> **Propósito:** Verificar que un cultivo está activo y saludable antes de usarlo en producción.
> 
> **Cuándo Realizar:**
> 
> -   Antes de usar un cultivo almacenado >7 días
> -   Después de reactivar un cultivo congelado o seco
> -   Cuando hay duda sobre la viabilidad
> -   Periódicamente para monitoreo de calidad
> 
> ---
> 
> **MATERIALES:**
> 
> | Material | Cantidad | Notas |
> |---|---|---|
> | Leche fresca pasteurizada | 100-200 mL | Puede ser del lote a usar |
> | Cultivo a evaluar | 5-10 mL | 5% del volumen de leche |
> | Recipiente pequeño | 1 | Vidrio o plástico limpio |
> | Termómetro | 1 | Para temperatura de incubación |
> | Reloj | 1 | Para medir tiempo |
> | Tiras de pH (opcional) | 2 | Para medición objetiva |
> | --- | **PROCEDIMIENTO:** | 1.  **Preparar leche de prueba** |
>     -   Pasteurizar 100-200 mL de leche (85°C × 5 min suficiente para test)
>     -   Enfriar a 22°C
> 2.  **Inocular**
>     -   Añadir 5% del cultivo a evaluar
>     -   Mezclar bien
> 3.  **Incubar**
>     -   A temperatura ambiente andina (20-22°C)
>     -   Anotar hora de inicio
> 4.  **Monitorear**
>     -   Verificar a las 6, 12, 18 y 24 horas
>     -   Registrar cambios en textura, aroma, pH
> 
> ---
> 
> **TABLA DE INTERPRETACIÓN:**
> 
> | Resultado a 24h | Diagnóstico |
> |---|---|
> | Acción | Espesado, pH <5.0, aroma ácido limpio |
> | ✅ Cultivo ACTIVO y SANO | Usar normalmente |
> | Espesado pero lento, pH 5.0-5.5 | ⚠️ Cultivo DÉBIL |
> | Propagar 1-2 veces antes de usar | Ligeramente espesado, pH >5.5 |
> | ⚠️ Cultivo MUY DÉBIL | Propagar 3+ veces o descartar |
> | Sin cambios, pH ~6.5 | ❌ Cultivo MUERTO |
> | Descartar, usar respaldo | Olor anormal, textura anormal |
> | ❌ Cultivo CONTAMINADO | Descartar inmediatamente |
> | --- | **VELOCIDAD DE ACIDIFICACIÓN COMO INDICADOR:** |
> | Velocidad | Interpretación |
> | Calidad | pH <5.0 en 12-16h |
> | Muy activo | ⭐⭐⭐⭐⭐ |
> | pH <5.0 en 16-20h | Activo normal |
> | ⭐⭐⭐⭐ | pH <5.0 en 20-24h |
> | Ligeramente lento | ⭐⭐⭐ |
> | pH <5.0 en 24-36h | Débil |
> | ⭐⭐ | pH >5.0 después de 36h |
> | Muy débil o muerto | ⭐ |
---

### 6.3 Evaluación Sensorial Sistemática

> [!abstract]- 📋 Guía de Evaluación Sensorial de Cultivos Mesófilos
> 
> **EVALUACIÓN DE AROMA:**
> 
> | Descriptor | Indica | Calidad |
> |---|---|---|
> | **Ácido limpio** | Ácido láctico dominante | ✅ Excelente |
> | **Mantecoso/cremoso** | Diacetilo (cultivo tipo D/LD) | ✅ Excelente |
> | **Ligeramente levadura** | Presencia de levaduras (normal en kéfir) | ⚠️ Normal para kéfir |
> | **Afrutado suave** | Ésteres, metabolismo secundario | ⚪ Neutro |
> | **Avinagrado/acético** | Acetobacter, sobre-fermentación | ⚠️ Subóptimo |
> | **Pútrido/fecal** | Contaminación bacteriana | ❌ Descartar |
> | **Amoniacal** | Proteólisis excesiva | ❌ Descartar |
> | **Mohoso/terroso** | Contaminación fúngica | ❌ Descartar |
> | --- | **EVALUACIÓN DE TEXTURA:** | Textura |
> | Indica | Calidad | **Gel suave uniforme** |
> | Fermentación normal | ✅ Excelente | **Gel firme** |
> | Alta acidez, buena coagulación | ✅ Bueno | **Cremoso, vertible** |
> | Típico de buttermilk | ✅ Normal | **Con pequeñas burbujas** |
> | Presencia de Leuconostoc o levaduras | ⚪ Normal para tipo L/LD | **Grumoso irregular** |
> | Coagulación defectuosa | ⚠️ Investigar | **Viscoso/baboso** |
> | Producción excesiva de EPS | ⚠️ Puede ser normal o no | **Separación de suero excesiva** |
> | Sobre-acidificación o cultivo viejo | ⚠️ Subóptimo | **Líquido sin espesar** |
> | No fermentó | ❌ Cultivo muerto | --- |
> | **EVALUACIÓN DE SABOR:** | Sabor | Indica |
> | Calidad | **Ácido agradable** | Fermentación láctica exitosa |
> | ✅ Excelente | **Cremoso/mantecoso** | Diacetilo |
> | ✅ Excelente | **Ácido intenso pero limpio** | Alta acidez |
> | ⚪ Normal | **Ligeramente efervescente** | CO₂ de Leuconostoc/levaduras |
> | ⚪ Normal para tipo L/LD | **Amargo** | Proteólisis, contaminación |
> | ❌ Problema | **Rancio** | Lipólisis |
> | ❌ Problema | **Metálico** | Contaminación, equipo inadecuado |
> | ❌ Problema | **Jabonoso** | Ácidos grasos libres |
> | ❌ Problema | --- | **FORMULARIO DE EVALUACIÓN:** |
> ``` ══════════════════════════════════════════════════════ EVALUACIÓN SENSORIAL DE CULTIVO ══════════════════════════════════════════════════════
> 
> Fecha: ***/***/ ***Evaluador:*** ***\_******\_* Cultivo ID:** ***\_******\_*\_ Pase #:** \_\_\_
> 
> AROMA (marcar todos los que apliquen): □ Ácido limpio □ Mantecoso □ Afrutado □ Levadura leve □ Avinagrado □ ANORMAL: ***\_***
> 
> Puntuación Aroma (1-5): \_\_\_\_\_
> 
> TEXTURA: □ Gel suave □ Gel firme □ Cremoso □ Burbujas finas □ Grumoso □ Viscoso □ Separación suero □ Líquido □ ANORMAL: ***\_***
> 
> Puntuación Textura (1-5): \_\_\_\_\_
> 
> SABOR: □ Ácido agradable □ Cremoso □ Efervescente □ Muy ácido □ Amargo □ ANORMAL: ***\_***
> 
> Puntuación Sabor (1-5): \_\_\_\_\_
> 
> MEDICIONES (si disponible): pH: ***\_* Acidez titulable:** \_\_\_%
> 
> PUNTUACIÓN TOTAL (suma/3): \_\_\_\_\_/5
> 
> VEREDICTO: □ Excelente (4.5-5) → Usar y propagar □ Bueno (3.5-4.4) → Usar, monitorear □ Aceptable (2.5-3.4) → Propagar antes de usar □ Pobre (1.5-2.4) → Intentar recuperar o descartar □ Inaceptable (<1.5) → Descartar
> 
> NOTAS: ***\_******\_******\_******\_******\_******\_***\_ ══════════════════════════════════════════════════════ ```

---

### 6.4 Comparación con Referencias Estandarizadas

> [!abstract]- 📊 Valores de Referencia para Cultivos Mesófilos Andinos
> 
> **PARÁMETROS DE REFERENCIA PARA CULTIVO MADRE ÓPTIMO:**
> 
> Parámetro
> 
> | Valor Óptimo | Rango Aceptable | Fuera de Rango |
> |---|---|---|
> | pH final (24h a 22°C) | 4.5-4.6 | 4.3-4.8 |
> | <4.2 o >5.0 | Acidez titulable | 0.85-0.95% |
> | 0.75-1.1% | <0.7% o >1.2% | Tiempo para pH 5.0 |
> | 14-18 h | 10-24 h | <8h o >30h |
> | Textura | Gel suave uniforme | Variable |
> | Grumoso, líquido | Aroma | Ácido limpio ± manteca |
> | Ácido | Anormal | --- |
> | **COMPARACIÓN CON PRODUCTOS COMERCIALES:** | El cultivo madre bien hecho debe compararse favorablemente con: | Producto Referencia |
> | Característica a Igualar | Buttermilk comercial fresco | Aroma, textura, sabor |
> | Crema ácida comercial | Cremosidad (si se hizo con crema) | Yogur (NO exacto) |
> | Acidez similar pero textura diferente | --- | **SEÑALES DE ALERTA TEMPRANA:** |
> | Señal | Posible Problema | Acción |
> | Fermentación mucho más rápida que antes | Temperatura alta, o contaminación | Verificar T°, evaluar |
> | Fermentación mucho más lenta que antes | Cultivo debilitándose, fagos, inhibidores | Test de actividad |
> | Sabor cambiando gradualmente | Deriva del cultivo | Refrescar desde respaldo |
> | Más ácido de lo normal | Sobre-fermentación o deriva | Reducir tiempo o refrescar |
> | Menos ácido de lo normal | Cultivo debilitándose | Propagar más frecuentemente |
> | Aparición de burbujas donde no había | Contaminación con levaduras | Evaluar si es problema |
> | Separación de suero aumentando | Cultivo envejeciendo, sobre-acidificación | Usar más fresco |
## 🎯 7.0 Aplicaciones: Selección de Cultivo por Producto

### 7.1 Matriz de Selección de Cultivos

> [!info] Principio de Selección
> 
> No todos los productos lácteos requieren el mismo tipo de cultivo mesófilo. La selección correcta determina:
> 
> -   Perfil de sabor del producto final
> -   Textura y estructura
> -   Tiempo de proceso
> -   Éxito de la fermentación
> 
> [!abstract]- 📊 Matriz Maestra: Cultivo Óptimo por Producto
> 
> Producto
> 
> | Tipo de Cultivo Ideal | Alternativa Aceptable | Características Buscadas |
> |---|---|---|
> | **Queso fresco andino** | LD | O, D |
> | Acidificación moderada, algo de aroma | **Quesillo** | O, LD |
> | D | Acidificación limpia, textura suave | **Queso de hoja** |
> | LD | D | Aroma mantecoso, textura maleable |
> | **Queso maduro tipo andino** | LD | O |
> | Complejidad, desarrollo durante maduración | **Buttermilk** | LD |
> | D | Máximo aroma a mantequilla, textura | **Crema ácida/Natilla** |
> | D, LD | O | Aroma mantecoso, cremosidad |
> | **Mantequilla de cultivo** | LD | D |
> | Diacetilo para aroma | **Queso cottage** | O |
> | LD | Acidificación limpia, sin gas | **Cuajada ácida simple** |
> | O | Cualquiera | Solo acidificación |
> | **Queso para freír** | O | LD |
> | Textura firme, sabor neutro | --- | **LEYENDA DE TIPOS:** |
> | Tipo | Composición | Perfil |
> | **O** | *L. lactis* + *L. cremoris* | Solo ácido, sabor limpio |
> | **L** | O + *Leuconostoc* | Ácido + CO₂, textura abierta |
> | **D** | O + *diacetylactis* | Ácido + aroma mantequilla |
> | **LD** | O + *Leuconostoc* + *diacetylactis* | Completo: ácido + aroma + textura |
---

### 7.2 Guías de Aplicación por Producto Andino

#### 7.2.1 Queso Fresco Andino (Queso de Mesa)

> [!abstract]- 🧀 Guía Técnica: Queso Fresco Andino con Cultivo Mesófilo
> 
> **Descripción del Producto:**  
> El queso fresco andino tradicional es un queso de pasta blanda, sabor suave con ligera acidez, consumido fresco sin maduración. Es el queso más común en la Sierra ecuatoriana.
> 
> ---
> 
> **SELECCIÓN DE CULTIVO:**
> 
> | Opción | Tipo |
> |---|---|
> | Resultado | Recomendación |
> | **Primera elección** | LD |
> | Sabor complejo, ligero aroma mantecoso | ✅ Óptimo |
> | **Segunda elección** | D |
> | Similar, menos textura abierta | ✅ Muy bueno |
> | **Tercera elección** | O |
> | Sabor más simple, muy limpio | ⚪ Aceptable |
> | **Alternativa** | Suero de kéfir |
> | Sabor distintivo | ⚠️ Diferente pero funcional |
> | --- | **PARÁMETROS DE USO:** |
> | Parámetro | Valor |
> | Notas | % de inóculo |
> | 1-2% | Del volumen de leche |
> | T° de inoculación | 30-32°C |
> | Antes de añadir cuajo | Tiempo de maduración ácida |
> | 30-60 min | Antes del cuajo |
> | pH objetivo pre-cuajo | 6.4-6.5 |
> | Ligeramente acidificado | pH al corte |
> | 6.2-6.4 | Depende del tiempo |
> | pH al moldeo | 5.8-6.0 |
> | Acidificación continúa | pH final (24h) |
> | 5.0-5.4 | Producto terminado |
> | --- | **EFECTO DEL CULTIVO EN EL PRODUCTO FINAL:** |
> | Característica | Sin Cultivo (solo ácido) |
> | Con Cultivo Mesófilo | Sabor |
> | Simple, solo ácido | Complejo, lácteo, matices |
> | Aroma | Mínimo |
> | Desarrollado, mantecoso (LD) | Textura |
> | Puede ser gomosa | Más suave, mejor estructura |
> | Conservación | Menor |
> | Mayor (competencia microbiana) | Seguridad |
> | Depende solo del pH | Bacteriocinas adicionales |
> | --- | **AJUSTES PARA CONDICIONES ANDINAS:** |
> | Condición | Ajuste |
> | Altitud >3000 msnm | Aumentar tiempo de maduración ácida 10-20% |
> | Día frío (<15°C) | Usar inóculo al 2-3%, mantener leche tibia más tiempo |
> | Día cálido (>22°C) | Reducir inóculo a 1%, monitorear pH frecuentemente |
> | Leche de vaca criolla | Puede requerir más tiempo (menor lactosa) |
> | Leche de vaca Holstein | Fermentación estándar |
---

#### 7.2.2 Quesillo (Queso de Cuajada Ácida)

> [!abstract]- 🧀 Guía Técnica: Quesillo con Cultivo Mesófilo
> 
> **Descripción del Producto:**  
> El quesillo es una cuajada ácida fresca, muy suave, con alta humedad. Tradicionalmente se hace con coagulación ácida pura o mixta. Es la base del "queso de hoja".
> 
> ---
> 
> **SELECCIÓN DE CULTIVO:**
> 
> Opción
> 
> | Tipo | Resultado |
> |---|---|
> | **Para quesillo neutro** | O |
> | Acidificación sin aromas fuertes | **Para quesillo aromático** |
> | LD | Con notas mantecosas |
> | **Para máxima acidez** | O con tiempo extendido |
> | Muy ácido, buena conservación | --- |
> | **PARÁMETROS DE USO:** | Parámetro |
> | Método Solo Ácido | Método Mixto (ácido + cuajo) |
> | % de inóculo | 2-3% |
> | 1-2% | T° incubación |
> | 22-25°C | 30-32°C |
> | Tiempo hasta coagulación | 12-24 h |
> | 4-8 h | Uso de cuajo |
> | No | Sí (reducido, 50% de dosis normal) |
> | pH de coagulación | 4.6-4.8 |
> | 5.5-6.0 | Textura resultante |
> | Muy suave, casi líquida | Más firme pero suave |
> | --- | **MÉTODO DE COAGULACIÓN ÁCIDA PURA:** |
> | Este es el método tradicional más simple: | 1.  Pasteurizar leche (63°C × 30 min o 85°C × 5 min) |
> | 2.  Enfriar a 22-25°C | 3.  Inocular con 2-3% de cultivo mesófilo |
> | 4.  Dejar a temperatura ambiente 18-24 horas | 5.  La leche coagulará espontáneamente al alcanzar pH ~4.6 |
> | 6.  Transferir suavemente a tela para drenar | 7.  Drenar 2-6 horas según humedad deseada |
> | 8.  Salar ligeramente (1% del peso) | > [!tip] Ventaja del Método Ácido Puro |
> > No requiere cuajo, que puede ser difícil de obtener post-colapso. El cultivo mesófilo es todo lo que se necesita.

---

#### 7.2.3 Buttermilk (Suero de Mantequilla Cultivado)

> [!abstract]- 🥛 Guía Técnica: Buttermilk Andino
> 
> **Descripción del Producto:**  
> Leche fermentada ácida con característico sabor a mantequilla, bebible, usado tanto para consumo directo como para cocina (especialmente repostería).
> 
> ---
> 
> **SELECCIÓN DE CULTIVO:**
> 
> | Opción | Tipo | Resultado |
> |---|---|---|
> | Idoneidad | **Óptimo** | LD |
> | Máximo aroma a mantequilla, textura | ⭐⭐⭐⭐⭐ | **Muy bueno** |
> | D | Buen aroma, menos textura | ⭐⭐⭐⭐ |
> | **Aceptable** | L | Textura pero menos aroma |
> | ⭐⭐⭐ | **Básico** | O |
> | Ácido simple, sin aroma característico | ⭐⭐ | --- |
> | **PARÁMETROS DE PRODUCCIÓN:** | Parámetro | Valor Óptimo |
> | Notas | Tipo de leche | Descremada o baja en grasa |
> | Tradicional; entera funciona también | % de inóculo | 2-3% |
> | Del cultivo madre activo | T° de inoculación | 22°C |
> | Óptimo para mesófilos | T° de incubación | 20-22°C |
> | Temperatura ambiente andina | Tiempo de incubación | 16-24 h |
> | Hasta espesar y acidificar | pH final objetivo | 4.4-4.6 |
> | Ácido pero no excesivo | Acidez final | 0.8-0.9% |
> | Ácido láctico | --- | **MAXIMIZACIÓN DEL AROMA A MANTEQUILLA:** |
> | El diacetilo (aroma a mantequilla) se maximiza bajo ciertas condiciones: | Factor | Condición Óptima |
> | Razón Bioquímica | Temperatura | 18-22°C (baja) |
> | Fermentación lenta favorece vía del citrato | pH | 4.5-5.5 |
> | Óptimo para producción de diacetilo | Oxígeno | Algo presente |
> | Inhibe reducción de diacetilo a acetoína | Citrato | Presente (natural en leche) |
> | Sustrato para diacetilo | Tiempo | Prolongado (20-24h) |
> | Más tiempo = más aroma | > [!tip] Truco Andino para Máximo Aroma | > |
> > Inocular la leche al final de la tarde (5-6 PM). La fermentación lenta durante la noche fría andina (10-15°C) produce más diacetilo que una fermentación rápida diurna. Verificar y refrigerar la mañana siguiente.
> 
> ---
> 
> **USOS DEL BUTTERMILK:**
> 
> | Uso | Aplicación | Beneficio |
> |---|---|---|
> | **Bebida** | Consumo directo | Nutritivo, probiótico |
> | **Repostería** | Bizcochos, pancakes, pan | Reacciona con bicarbonato, esponja |
> | **Marinadas** | Carnes (pollo, cerdo) | Ablanda, añade sabor |
> | **Aderezos** | Tipo ranch, dips | Cremosidad y sabor |
> | **Cultivo madre** | Inóculo para otros productos | Fuente perpetua de mesófilos |
> | **Alimento animal** | Cerdos, aves | Nutritivo, probiótico |
---

#### 7.2.4 Crema Ácida / Natilla Cultivada

> [!abstract]- 🫙 Guía Técnica: Crema Ácida Andina
> 
> **Descripción del Producto:**  
> Crema de leche fermentada con cultivos mesófilos, espesa, ácida, con aroma a mantequilla. Producto tradicional en la gastronomía andina.
> 
> ---
> 
> **SELECCIÓN DE CULTIVO:**
> 
> | Opción | Tipo | Resultado |
> |---|---|---|
> | **Óptimo** | D o LD | Máximo aroma mantecoso |
> | **Aceptable** | O | Ácida pero sin aroma característico |
> | --- | **MATERIA PRIMA:** | Tipo de Crema |
> | Grasa | Resultado | Notas |
> | Crema de leche entera | 30-40% | Muy espesa, rica |
> | Ideal | Crema comercial | 20-35% |
> | Buena | Verificar que sea solo crema | Nata separada de leche |
> | Variable | Variable | Método tradicional |
> | --- | **PROCESO:** | 1.  **Obtener crema:** |
>     -   Opción A: Crema comercial
>     -   Opción B: Separar nata de leche entera (dejar reposar 12-24h, recoger capa superior)
> 2.  **Pasteurizar:**
>     -   Calentar a 75-80°C × 30 minutos
>     -   No hervir (puede separar grasa)
> 3.  **Enfriar:**
>     -   A 22-24°C
> 4.  **Inocular:**
>     -   2-3% de cultivo mesófilo tipo D o LD
>     -   Mezclar suavemente
> 5.  **Incubar:**
>     -   20-22°C por 16-24 horas
>     -   Hasta que espese y desarrolle aroma
> 6.  **Enfriar y almacenar:**
>     -   Refrigerar mínimo 4 horas antes de usar
>     -   Espesará más en frío
> 
> ---
> 
> **PARÁMETROS FINALES:**
> 
> | Parámetro | Valor Objetivo |
> |---|---|
> | pH | 4.4-4.7 |
> | Textura | Espesa, untable |
> | Aroma | Ácido, mantecoso |
> | Vida útil refrigerada | 2-3 semanas |
---

### 7.3 Tabla de Dosificación Rápida

> [!abstract]- 📋 Tabla de Referencia Rápida: Dosificación de Cultivo por Producto
> 
> **PARA CULTIVO MADRE ACTIVO (pH 4.5-4.7, <7 días de edad):**
> 
> | Producto | Volumen Leche |
> |---|---|
> | Cultivo Necesario | Temperatura |
> | Tiempo | Queso fresco (10L) |
> | 10 L | 100-200 mL (1-2%) |
> | 30-32°C | 30-60 min pre-cuajo |
> | Quesillo ácido (5L) | 5 L |
> | 100-150 mL (2-3%) | 22°C |
> | 18-24 h | Buttermilk (1L) |
> | 1 L | 30-50 mL (3-5%) |
> | 22°C | 16-24 h |
> | Crema ácida (500mL) | 500 mL |
> | 15-25 mL (3-5%) | 22°C |
> | 16-24 h | Mantequilla cultivada |
> | Variable | Usar crema ácida como base |
> | — | — |
> | Propagación cultivo madre | 1 L |
> | 30-50 mL (3-5%) | 22°C |
> | 16-24 h | --- |
> | **AJUSTE POR EDAD/ACTIVIDAD DEL CULTIVO:** | Estado del Cultivo |
> | Factor de Ajuste | Ejemplo (base 3%) |
> | Muy activo (<3 días, pH <4.5) | 0.7× |
> | 2.1% | Activo normal (3-7 días) |
> | 1.0× | 3.0% |
> | Ligeramente envejecido (7-10 días) | 1.3× |
> | 3.9% | Envejecido (10-14 días) |
> | 1.5× | 4.5% |
> | Reactivando de congelado (pase 1) | 2.0× |
> | 6.0% | Reactivando de seco (pase 1) |
> | 3.0× | 9.0% |
---

## 🔧 8.0 Troubleshooting Avanzado

### 8.1 Diagnóstico Sistemático de Problemas

> [!abstract]- 🔍 Árbol de Diagnóstico: Problemas de Fermentación Mesófila
> 
> ```
> ┌────────────────────────────────────────────────────────────────┐
> └────────────────────────────────────────────────────────────────┘
> ┌──────────────┐
> ┌──────────────┐
> ┌──────────────┐
> └──────────────┘
> └──────────────┘
> └──────────────┘
> ```

---

### 8.2 Problemas de Velocidad de Fermentación

> [!abstract]- 📊 Tabla Diagnóstica: Fermentación Demasiado Lenta
> 
> **SÍNTOMA:** La leche no acidifica en el tiempo esperado (>24-30h para llegar a pH <5.0)
> 
> Causa Posible
> 
> | Cómo Identificar | Solución | **Temperatura demasiado baja** | T° ambiente <15°C |
> |---|---|---|---|
> | Mover a lugar más cálido, envolver recipiente | **Cultivo débil/viejo** | Cultivo >10 días, separación de suero | Usar cultivo más fresco, propagar antes |
> | **Cultivo muerto** | Sin cambios después de 36h | Descartar, usar respaldo | **Inóculo insuficiente** |
> | Se usó <1% | Aumentar a 3-5% | **Inhibidores en leche** | Animal con antibióticos recientes |
> | Esperar 7+ días post-tratamiento | **Leche UHT** | Leche "larga vida" | Cambiar a leche fresca o pasteurizada normal |
> | **Residuos de sanitizante** | Enjuague insuficiente | Enjuagar abundantemente | **Competencia microbiana** |
> | Leche cruda con alta carga | Pasteurizar correctamente | **Fagos** | Problema recurrente, cultivo nuevo funciona |
> | Ver sección 8.5 | --- | **PROTOCOLO DE RECUPERACIÓN:** | 1.  **Identificar la causa** usando la tabla anterior |
> | 2.  **Si es temperatura:** Mover a 20-22°C, esperar 6-12h más | 3.  **Si es cultivo:** Añadir cultivo fresco adicional (3%) | 4.  **Si es inhibidor:** Descartar leche, usar fuente diferente | 5.  **Si persiste >48h sin acidificación:** Descartar todo |
> [!abstract]- 📊 Tabla Diagnóstica: Fermentación Demasiado Rápida
> 
> **SÍNTOMA:** pH baja a <4.5 en menos de 10-12 horas
> 
> | Causa Posible | Cómo Identificar | Consecuencia |
> |---|---|---|
> | Solución | **Temperatura alta** | T° ambiente >28°C |
> | Sabor menos desarrollado | Enfriar área, usar menos inóculo | **Inóculo excesivo** |
> | Se usó >5% | Menos complejidad de sabor | Reducir a 2-3% |
> | **Cultivo muy activo** | Cultivo <24h de propagado | Normal pero intenso |
> | Reducir inóculo o enfriar | **Leche con alta lactosa** | Leche fresca, vacas bien alimentadas |
> | Normal | Ajustar tiempos | **IMPLICACIONES DE FERMENTACIÓN RÁPIDA:** |
> -   El sabor puede ser menos complejo (menos tiempo para producir aromáticos)
> -   El diacetilo se produce mejor en fermentación lenta
> -   La textura puede verse afectada
> -   No es un problema de seguridad

---

### 8.3 Problemas de Sabor y Aroma

> [!abstract]- 📊 Tabla Diagnóstica: Sabores y Aromas Anormales
> 
> | Descriptor | Causa Probable | Origen |
> |---|---|---|
> | Acción | **Demasiado ácido** | Sobre-fermentación |
> | Tiempo excesivo, T° alta | Reducir tiempo o temperatura | **Poco ácido** |
> | Sub-fermentación | Tiempo insuficiente, cultivo débil | Aumentar tiempo o inóculo |
> | **Sin aroma mantecoso** | Cultivo sin *diacetylactis* | Cultivo tipo O |
> | Cambiar a tipo D o LD | **Amargo** | Proteólisis excesiva |
> | Contaminación, leche vieja | Verificar fuentes, descartar si persiste | **Rancio** |
> | Lipólisis | Lipasas activas, contaminación | Pasteurizar correctamente, verificar equipo |
> | **Avinagrado** | Acetobacter | Exposición a aire, contaminación |
> | Reducir aireación, verificar cultivo | **Levadura fuerte** | Levaduras contaminantes |
> | Ambiente, equipo | Sanitizar mejor, puede ser aceptable | **Pútrido** |
> | Bacterias proteolíticas | Contaminación severa | **DESCARTAR TODO** |
> | **Fecal** | Coliformes | Contaminación fecal |
> | **DESCARTAR TODO** | **Metálico** | Equipo inadecuado |
> | Aluminio, hierro reactivo | Cambiar a acero/vidrio/esmalte | **Jabonoso** |
> | Saponificación de grasas | Lipólisis + álcalis | Verificar limpieza, enjuagar bien |
> | **A "establo"** | Contaminación ambiental | Ordeño, almacenamiento |
> | Mejorar higiene de ordeño | --- | **ÁRBOL DE DECISIÓN: SABOR ANORMAL** |
> `¿El sabor es...? │ ┌─────────────────┼─────────────────┐ ▼ ▼ ▼ Desagradable Solo diferente Ligeramente (pútrido, fecal) (menos aroma) intenso │ │ │ ▼ ▼ ▼ DESCARTAR Ajustar cultivo Puede ser INMEDIATAMENTE o proceso aceptable │ │ │ ▼ ▼ ▼ Sanitizar todo - Cambiar tipo Ajustar Empezar de nuevo - Ajustar T°/tiempo próximo lote`

---

### 8.4 Problemas de Textura

> [!abstract]- 📊 Tabla Diagnóstica: Texturas Anormales
> 
> | Textura | Causa Probable |
> |---|---|
> | Diagnóstico Adicional | Solución |
> | **No espesa (líquida)** | No fermentó |
> | pH >6.0 | Cultivo muerto o inhibidores |
> | **Grumosa irregular** | Coagulación desigual |
> | Mezcla incompleta, T° variable | Mezclar mejor, estabilizar T° |
> | **Demasiado espesa** | Sobre-acidificación |
> | pH <4.2, tiempo excesivo | Reducir tiempo |
> | **Viscosa/babosa** | EPS excesivo |
> | Ciertas cepas producen mucho | Puede ser normal para esa cepa |
> | **Separación de suero** | Normal en acidez alta |
> | pH <4.5, tiempo o almacenamiento | Mezclar antes de usar |
> | **Gelatinosa excesiva** | Alta proteína, sobre-acidificación |
> | Leche concentrada, pH bajo | Ajustar proceso |
> | **Con burbujas grandes** | Levaduras, coliformes |
> | Olor a levadura o desagradable | Evaluar origen, puede ser contaminación |
> | **Con burbujas finas** | Leuconostoc/diacetylactis |
> | Olor mantecoso normal | Normal para tipo L/LD |
> | --- | **TEXTURA VISCOSA/"ROPY" — ANÁLISIS ESPECIAL:** |
> Algunos cultivos producen **exopolisacáridos (EPS)** que dan textura viscosa. Esto puede ser:
> 
> | Situación | Interpretación | Acción |
> |---|---|---|
> | Viscosidad siempre presente, producto sabe bien | Cepa productora de EPS | Normal, característica del cultivo |
> | Viscosidad nueva, apareció recientemente | Posible contaminación | Evaluar sabor, considerar refrescar cultivo |
> | Viscosidad + olor anormal | Contaminación | Descartar |
> En quesería, generalmente **no se desea** textura muy viscosa en el cultivo. Si aparece y no se desea:
> 
> -   Obtener cultivo nuevo de fuente diferente
> -   La viscosidad suele desaparecer durante proceso de queso (se va con el suero)

---

### 8.5 Problemas con Bacteriófagos

> [!abstract]- 🦠 Guía Técnica: Identificación y Manejo de Fagos en Contexto Andino
> 
> **¿CÓMO SABER SI HAY FAGOS?**
> 
> Los bacteriófagos son difíciles de detectar sin laboratorio, pero estos patrones sugieren su presencia:
> 
> | Patrón Observado | Probabilidad de Fagos |
> |---|---|
> | Fermentación fallida con cultivo que antes funcionaba | Media-Alta |
> | Problema que se repite con el mismo cultivo pero no con otro | Alta |
> | Fermentación empieza bien pero se detiene abruptamente | Alta |
> | Problema resuelve temporalmente al sanitizar pero vuelve | Muy Alta |
> | Cultivo fresco de fuente externa funciona perfectamente | Confirmatorio |
> | --- | **PROTOCOLO DE RESPUESTA A SOSPECHA DE FAGOS:** |
> ```
> ┌─────────────────────────────────────────────────────────────┐
> └─────────────────────────────────────────────────────────────┘
> ```
---

### 9.2 Tabla de Enlaces Internos

> [!abstract]- 🔗 Referencias Cruzadas Completas
> 
> **DOCUMENTOS PADRE:**
> 
> | Código | Título | Relación |
> |---|---|---|
> | `[[PC-6.7]]` | Principios de la Leche y Ecosistema Microbiano | Protocolo maestro que contiene esta NTA |
> | `[[PC-6.7]]` §3.4 | Sección de Cultivos Mesófilos | Base teórica expandida aquí |
> | `[[PC-6.7]]` §6 | Gestión de Cultivos | Principios aplicados aquí |
> | **DOCUMENTOS HERMANOS:** | Código | Título |
> | Relación | `[[NTA-6.7.0b]]` | Catálogo de Cultivos Termófilos |
> | Complemento para yogur y quesos termófilos | `[[NTA-6.7.0c]]` | Microorganismos de Maduración |
> | Complemento para quesos madurados | **DOCUMENTOS QUE USAN ESTA NTA:** | Código |
> | Título | Cómo Usa Esta NTA | `[[PC-6.7-T1]]` |
> | Creación y Mantenimiento de Cultivos Madre | Referencia técnica para propagación | `[[PC-6.7-T3]]` |
> | Higiene y Sanitización | Prevención de contaminación de cultivos | `[[NPE-6.7.2]]` |
> | Producción de Buttermilk | Selección y uso de cultivo | `[[NPE-6.7.4]]` |
> | Producción de Queso Fresco | Selección y uso de cultivo | `[[NPE-6.7.5]]` |
> | Producción de Queso Curado | Selección y uso de cultivo | **CONCEPTOS BASE REQUERIDOS:** |
> | Código | Título | Relevancia |
> | `[[CON-13]]` | Bacterias Ácido-Lácticas (BAL) | Fundamento microbiológico |
> | `[[CON-55]]` | Cultivos Mesófilos y Termófilos | Definiciones y clasificación |
> | `[[CON-12]]` | Principios de Fermentación | Base de todo el proceso |
> | `[[CON-08]]` | pH y Acidez | Medición y control |
---

### 9.3 Referencias Bibliográficas

> [!abstract]- 📚 Bibliografía de la NTA-6.7.0a
> 
> **REFERENCIAS PRIMARIAS CITADAS:**
> 
> 1.  **Teuber, M.** (1995). "The genus *Lactococcus*." In Wood, B.J.B., & Holzapfel, W.H. (Eds.), *The Genera of Lactic Acid Bacteria* (pp. 173-234). Springer.
>     -   Base para taxonomía de *Lactococcus*
> 2.  **Cogan, T.M., & Jordan, K.N.** (1994). "Metabolism of *Leuconostoc* bacteria." *Journal of Dairy Science*, 77(9), 2704-2717.
>     -   Metabolismo heterofermentativo
> 3.  **Hugenholtz, J.** (1993). "Citrate metabolism in lactic acid bacteria." *FEMS Microbiology Reviews*, 12(1-3), 165-178.
>     -   Producción de diacetilo
> 4.  **Garrote, G.L., Abraham, A.G., & De Antoni, G.L.** (2001). "Chemical and microbiological characterisation of kefir grains." *Journal of Dairy Research*, 68(4), 639-652.
>     -   Composición del kéfir
> 5.  **Fox, P.F., Guinee, T.P., Cogan, T.M., & McSweeney, P.L.H.** (2017). *Fundamentals of Cheese Science* (2nd ed.). Springer.
>     -   Referencia general de quesería
> 6.  **FAO.** (1990). *The Technology of Traditional Milk Products in Developing Countries*. FAO Animal Production and Health Paper 85.
>     -   Métodos tradicionales de baja tecnología
> 
> ---
> 
> **REFERENCIAS PARA CONTEXTO ANDINO:**
> 
> 1.  **Benítez, S., et al.** (2018). "Caracterización de quesos artesanales de la Sierra ecuatoriana." *Revista de Investigación Agropecuaria*, 12(3), 45-58.
>     -   Contexto local ecuatoriano
> 2.  **Instituto Nacional de Meteorología e Hidrología (INAMHI).** Datos climáticos históricos de la Sierra ecuatoriana.
>     -   Temperaturas de referencia para la región
> 
> ---
> 
> **REFERENCIAS DE SEGURIDAD ALIMENTARIA:**
> 
> 1.  **ICMSF.** (2005). *Microorganisms in Foods 6: Microbial Ecology of Food Commodities* (2nd ed.). Springer.
>     -   Seguridad microbiológica
> 2.  **Codex Alimentarius.** (2011). *Código de prácticas de higiene para la leche y los productos lácteos*. CAC/RCP 57-2004.
>     -   Estándares internacionales

---

### 9.4 Glosario Específico de la NTA

> [!abstract]- 📖 Glosario de Términos de Esta NTA
> 
> Término
> 
> Definición
> 
> **Biovar**
> 
> Variante dentro de una especie con características bioquímicas distintivas (ej: *diacetylactis*)
> 
> **Citrato**
> 
> Sal del ácido cítrico, presente naturalmente en leche (~0.2%), sustrato para producción de diacetilo
> 
> **Diacetilo**
> 
> Compuesto aromático (2,3-butanodiona) responsable del aroma a mantequilla
> 
> **EPS**
> 
> Exopolisacáridos; polímeros producidos por algunas BAL que dan textura viscosa
> 
> **Heterofermentativo**
> 
> Metabolismo que produce múltiples productos (ácido láctico + CO₂ + etanol/acetato)
> 
> **Homofermentativo**
> 
> Metabolismo que produce principalmente un producto (>95% ácido láctico)
> 
> **Plásmido**
> 
> ADN circular extracromosomal que puede contener genes adicionales (ej: metabolismo de citrato)
> 
> **Tipo LD**
> 
> Cultivo mesófilo que contiene *Lactococcus* + *Leuconostoc* + *diacetylactis*
> 
> **Tipo O**
> 
> Cultivo mesófilo con solo homofermentativos (*L. lactis* + *L. cremoris*)
> 
> **UFC**
> 
> Unidades Formadoras de Colonias; medida de concentración de bacterias viables
