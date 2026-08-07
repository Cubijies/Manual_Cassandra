---
id: PC-2.1
titulo: Análisis del Balance Hídrico del Sitio
subtitulo: Evaluación de entradas, salidas y almacenamiento de agua
tipo: Protocolo de Campo
capitulo: "2"
seccion: "2.1"
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-02-10
prioridad: CRÍTICA
nivel_criticidad: VITAL
complejidad: Intermedio
dificultad: Media
nivel_riesgo: Bajo
categorias:
  - Gestión del Agua
  - Hidrología
  - Planificación
  - Diagnóstico
tags:
  - piedra-rosetta
  - protocolo-campo
  - agua
  - balance-hidrico
  - precipitacion
  - escorrentia
  - infiltracion
alias:
  - Water Balance Analysis
  - Balance Hídrico
  - Análisis de Agua del Sitio
conexiones:
  padre:
    - "[[PC-0.1]]"
  hermanas:
    - "[[PC-2.2]]"
    - "[[PC-2.3]]"
    - "[[PC-2.4]]"
    - "[[PC-2.5]]"
  hijas:
    - "[[NTR-2.1.1]]"
    - "[[NTAG-2.1]]"
protocolo_padre: ""
prerequisitos:
  - "[[PC-0.1]]"
  - "[[PC-1.1]]"
conceptos_relacionados:
  - "[[CON-14]]"
  - "[[CON-15]]"
  - "[[CON-16]]"
  - "[[CON-18]]"
usado_en:
  - "[[PC-2.2]]"
  - "[[PC-2.3]]"
  - "[[PC-3.2]]"
advertencia: |
  El balance hídrico varía dramáticamente entre estaciones.
  Un análisis completo requiere datos de al menos un año,
  idealmente incluyendo años con El Niño/La Niña.
con o_aplicacion: |
  Protocolo para evaluar el ciclo del agua en un sitio:
  precipitación (cuánta entra), evapotranspiración (cuánta sale),
  escorrentía (cuánta se pierde), e infiltración (cuánta se
  almacena). Base para diseño de sistemas de captación y riego.
ambito_geografico:
  zona_primaria: Ecuador
  zonas_aplicacion:
    - Costa ecuatoriana (déficit estacional)
    - Sierra ecuatoriana (variable por valle)
    - Amazonía ecuatoriana (exceso frecuente)
clima_optimo: {}
requerimientos:
  tiempo_total: Mínimo 1 año de observación
  tiempo_estimado: 1 hora semanal de registro
  personas_requeridas: 1
  materiales_criticos:
    - Pluviómetro (o improvisado)
    - Cuaderno de registro
  herramientas:
    - Recipientes de medición
  conocimientos_previos:
    - "[[PC-0.1]]"
relevancia_supervivencia:
  justificacion: |
    El agua es el factor limitante más común en agricultura.
    Conocer el balance hídrico permite diseñar sistemas que
    capturan excesos para usar en déficits.
  valor_estrategico:
    - Base para diseño de captación
    - Planificación de riego
    - Selección de cultivos
    - Prevención de problemas hídricos
  vida_util: Actualizar datos anualmente
riesgos_principales:
  - Período de observación muy corto
  - No considerar variabilidad interanual
  - Ignorar microclimas del sitio
bibliografia:
  - FAO - Crop Evapotranspiration
  - Water Harvesting (Lancaster)
fuentes_tradicionales: Conocimiento de ciclos hídricos de agricultores locales
bibliografia_detectada:
  - Beeson_1946
  - ZrcherE_2001
---
---
- [CONEXIONES ESTRATÉGICAS](#CONEXIONES%20ESTRAT%C3%89GICAS)
- [CONCEPTOS CLAVE](#CONCEPTOS%20CLAVE)
- [BIBLIOGRAFÍA DE REFERENCIA](#BIBLIOGRAF%C3%8DA%20DE%20REFERENCIA)
	- [**Capítulo 2: El Agua - Captura, Almacenamiento y Riego Eficiente**](#**Cap%C3%ADtulo%202:%20El%20Agua%20-%20Captura,%20Almacenamiento%20y%20Riego%20Eficiente**)
- [Para asentamientos post-conflicto sin tecnología moderna](#Para%20asentamientos%20post-conflicto%20sin%20tecnolog%C3%ADa%20moderna)
- [🎯 INICIO AQUÍ (primeras 72h)](#%F0%9F%8E%AF%20INICIO%20AQU%C3%8D%20(primeras%2072h))
- [📖 PARTE 1 - FUNDAMENTOS VITALES](#%F0%9F%93%96%20PARTE%201%20-%20FUNDAMENTOS%20VITALES)
	- [🎯 La Regla de Oro del Agua](#%F0%9F%8E%AF%20La%20Regla%20de%20Oro%20del%20Agua)
	- [🧠 Las 3 Preguntas Maestras](#%F0%9F%A7%A0%20Las%203%20Preguntas%20Maestras)
	- [🌍 El Ciclo Natural del Agua (Versión Simple)](#%F0%9F%8C%8D%20El%20Ciclo%20Natural%20del%20Agua%20(Versi%C3%B3n%20Simple))
- [🚨 PARTE 2 - MODO EMERGENCIA (Días 1-14)](#%F0%9F%9A%A8%20PARTE%202%20-%20MODO%20EMERGENCIA%20(D%C3%ADas%201-14))
	- [📍 DÍA 1: Localizar Agua (Primeras 6 horas)](#%F0%9F%93%8D%20D%C3%8DA%201:%20Localizar%20Agua%20(Primeras%206%20horas))
		- [🚩 Señales de PELIGRO INMEDIATO](#%F0%9F%9A%A9%20Se%C3%B1ales%20de%20PELIGRO%20INMEDIATO)
		- [🔍 Método de Exploración Sistemática](#%F0%9F%94%8D%20M%C3%A9todo%20de%20Exploraci%C3%B3n%20Sistem%C3%A1tica)
	- [🪣 DÍA 2-3: Almacenamiento de Emergencia](#%F0%9F%AA%A3%20D%C3%8DA%202-3:%20Almacenamiento%20de%20Emergencia)
		- [🅰️ Opción A: CON Recipientes Disponibles](#%F0%9F%85%B0%EF%B8%8F%20Opci%C3%B3n%20A:%20CON%20Recipientes%20Disponibles)
		- [🅱️ Opción B: SIN Recipientes (Construcción de Cisterna de Emergencia)](#%F0%9F%85%B1%EF%B8%8F%20Opci%C3%B3n%20B:%20SIN%20Recipientes%20(Construcci%C3%B3n%20de%20Cisterna%20de%20Emergencia))
		- [🧮 Cálculo de Necesidades](#%F0%9F%A7%AE%20C%C3%A1lculo%20de%20Necesidades)
	- [🔥 DÍA 4-7: Potabilización (Hacer el Agua Bebible)](#%F0%9F%94%A5%20D%C3%8DA%204-7:%20Potabilizaci%C3%B3n%20(Hacer%20el%20Agua%20Bebible))
		- [🔥 Método 1: HERVIDO (El Más Seguro)](#%F0%9F%94%A5%20M%C3%A9todo%201:%20HERVIDO%20(El%20M%C3%A1s%20Seguro))
		- [🪨 Método 2: FILTRACIÓN + Hervido (Máxima Seguridad)](#%F0%9F%AA%A8%20M%C3%A9todo%202:%20FILTRACI%C3%93N%20+%20Hervido%20(M%C3%A1xima%20Seguridad))
			- [🛠️ Construcción de Filtro de Emergencia (5 minutos)](#%F0%9F%9B%A0%EF%B8%8F%20Construcci%C3%B3n%20de%20Filtro%20de%20Emergencia%20(5%20minutos))
		- [☀️ Método 3: Desinfección Solar (SODIS) - Sin Fuego](#%E2%98%80%EF%B8%8F%20M%C3%A9todo%203:%20Desinfecci%C3%B3n%20Solar%20(SODIS)%20-%20Sin%20Fuego)
	- [📊 Comparativa de Métodos de Potabilización](#%F0%9F%93%8A%20Comparativa%20de%20M%C3%A9todos%20de%20Potabilizaci%C3%B3n)
- [🔧 PARTE 3 - ESTABILIZACIÓN (Semanas 2-4)](#%F0%9F%94%A7%20PARTE%203%20-%20ESTABILIZACI%C3%93N%20(Semanas%202-4))
	- [📏 SEMANA 1: Medición Real de tu Situación](#%F0%9F%93%8F%20SEMANA%201:%20Medici%C3%B3n%20Real%20de%20tu%20Situaci%C3%B3n)
		- [🌧️ Medición de Lluvia (Pluviómetro Casero)](#%F0%9F%8C%A7%EF%B8%8F%20Medici%C3%B3n%20de%20Lluvia%20(Pluvi%C3%B3metro%20Casero))
		- [💧 Medición de Consumo Real](#%F0%9F%92%A7%20Medici%C3%B3n%20de%20Consumo%20Real)
		- [⚖️ Balance Hídrico (¿Sobra o Falta?)](#%E2%9A%96%EF%B8%8F%20Balance%20H%C3%ADdrico%20(%C2%BFSobra%20o%20Falta?))


---
# PC-2.1: Análisis del Balance Hídrico del Sitio

## CONEXIONES ESTRATÉGICAS

- **Protocolo Predecesor:** [Protocolo de Campo PC-1-5 Producción y Aplicación de Biocarbón (Biochar)]
- **Protocolos Sucesores:** [Protocolo de Campo PC-2-2 Sistemas de Captación y Almacenamiento en Tanques (SCAT)], [Protocolo de Campo PC-2-3 Diseño e Implementación de Zanjas de Infiltración a Nivel (Swales)]
- **Depende de:** Observaciones iniciales del terreno.
- **Habilita:** Decisiones sobre enmiendas, selección de cultivos, estrategias de riego.

## CONCEPTOS CLAVE

- [[Textura del Suelo]]
- [[Estructura del Suelo]]
- [[Materia Orgánica del Suelo (MOS)]]
- [[Triángulo de Textura del Suelo]]

## BIBLIOGRAFÍA DE REFERENCIA

- **Libro Principal:** Lowenfels, Jeff & Lewis, Wayne. *Las raíces de mi jardín (Teaming with Microbes)*. (Ediciones Omega).
- **Libro Complementario:** Seymour, John. *El Horticultor Autosuficiente*. (Blume).

---
### **Capítulo 2: El Agua - Captura, Almacenamiento y Riego Eficiente**

**Introducción al Capítulo:**
En un escenario de colapso, el agua corriente municipal deja de ser una garantía. La dependencia de sistemas centralizados de bombeo y purificación es una vulnerabilidad existencial. Este capítulo aborda la gestión del agua desde una perspectiva de autonomía y resiliencia, basándose en los principios de la permacultura: trabajar con la gravedad, ralentizar y extender los flujos, y maximizar la eficiencia de cada gota. El objetivo es transformar el sitio de un simple consumidor de agua a un captador y gestor activo de sus propios recursos hídricos. Aprenderemos a ver los tejados no como cubiertas, sino como superficies de captación; las pendientes no como problemas, sino como motores de distribución; y el riego no como una tarea de inundación, sino como una aplicación precisa y estratégica de un recurso invaluable.

---
# 💧 PROTOCOLO INTEGRAL DE GESTIÓN DEL AGUA

## Para asentamientos post-conflicto sin tecnología moderna

---

> [!quote] 📜 Sabiduría Ancestral  
> _"El agua que guardas hoy es la vida que proteges mañana. El conocimiento que transmites hoy es la supervivencia de tu pueblo por generaciones."_

---
>[!tip]- 💡 SIMULADOR HÍDRICO (HERRAMIENTA COMPLEMENTARIA)
>Este simulador es un archivo **HTML autónomo y OPCIONAL** que funciona como calculadora de balance hídrico y registro digital de agua. **Funciona 100% OFFLINE** una vez descargado, guardando los datos en tu navegador localmente.
>
>### 🎯 Funciones Principales
>
>| Característica | Propósito Clave |
>| :--- | :--- |
>| **Simulador** | Calcular viabilidad del sistema (Captación vs. Consumo) **ANTES** de construir. |
>| **Registro Contable** | Llevar contabilidad diaria de entradas/salidas de agua (Lluvia, Consumo, Nivel). |
>| **Dashboard** | Mostrar Indicadores Clave (KPIs) para ver la "salud" del sistema en tiempo real. |
>| **Comparación** | Detectar desviaciones entre la simulación inicial y la realidad registrada. |
>| **Plantillas** | Generar copias imprimibles para registro **MANUAL** si hay fallo eléctrico. |
>
>### 🚀 Flujo de Uso Rápido (INICIO)
>
>1.  **Paso 1: Descargar** el archivo [[sistema_registro_PC-2.1.html]] y abrirlo en cualquier navegador moderno.
>2.  **Paso 2: Simular** en la pestaña "🎯 Simulador" (ingresar personas, lluvia anual, área de techo).
>3.  **Paso 3: Registrar** diariamente en "📝 Registro Contable" la lluvia captada y el agua consumida.
>4.  **Paso 4: Revisar** las alertas y KPIs en "📊 Dashboard".
>5.  **Paso 5: Backup** Mensual obligatorio exportando el archivo JSON (y guardar en USB/papel).
>
>### ⚠️ Cuándo USAR vs. Cuándo NO USAR
>
>[!success] ✅ **USO IDEAL (Fase de Planificación y Estabilidad)**
>
>* Fase de planificación inicial (antes de construir infraestructura).
>* Asentamiento estable con electricidad (incluso intermitente).
>* Optimización del sistema y enseñanza con ejemplos calculados.
>
>[!danger] 🔥 **CUÁNDO SALTAR AL PROTOCOLO MANUAL (Crisis Total)**
>
>* ❌ Sin electricidad por más de 7 días.
>* ❌ Sin dispositivos funcionales.
>* ❌ En movimiento constante o prioridad en supervivencia inmediata.
>* *En estos casos, usa las **Plantillas de Papel** y el **Protocolo Manual**.*
>
>### 🔐 Seguridad y Backup (CRÍTICO)
>
>* **Privacidad:** Los datos son 100% locales (se guardan en tu navegador). **NADA se sube a internet.**
>* **Riesgo:** Los datos se pierden si borras la caché o formateas el dispositivo.
>* **Solución (Plan 3-2-1):**
>    * 3 copias (Navegador, JSON digital, Plantilla impresa).
>   * Frecuencia Mínima: **Backup JSON Mensual** a USB o nube.
>
>### 🧮 Fórmulas Clave (Lo que calcula el simulador)
>
>```text
>1. Captación (L) = Área Techo (m²) × Precipitación (mm) × Eficiencia (%)
>2. Consumo Anual = Personas × L/día × 365 (más animales y riego)
>3. Balance = Captación - Consumo (Define el éxito de tu sistema)
>4. Días de Autonomía = Almacenamiento Total (L) ÷ Consumo Diario (L/día)
---
## 🎯 INICIO AQUÍ (primeras 72h)
├─ 📖 Parte 1: Fundamentos
├─ 🚨 Parte 2: Emergencia (1-14 días)
├─ 🔧 Parte 3: Estabilización (1 mes)
├─ 🏗️ Parte 4: Construcción (3-12 meses)
├─ 🌾 Parte 5: Infraestructura Avanzada
├─ 📊 Parte 6: Casos Reales
├─ ⚠️ Parte 7: Problemas y Soluciones
├─ 📅 Parte 8: Calendarios
├─ 🔨 Parte 9: Herramientas Caseras
├─ ❌ Parte 10: Errores Fatales
└─ ✅ Parte 11: Principios Universales


---

## 📖 PARTE 1 - FUNDAMENTOS VITALES

> [!danger] ⏰ URGENCIA VITAL  
> **Sin agua limpia:**
> 
> - 3 días → Muerte por deshidratación
> - 1 semana → Enfermedades graves
> - 1 mes → Colapso del asentamiento
> 
> **Este protocolo puede salvar tu vida. Lee primero las secciones marcadas con 🚨**

---

### 🎯 La Regla de Oro del Agua

> [!tip] 💧 CANTIDADES PARA MEMORIZAR
> 
> **Por persona, por día:**
> 
> |Escenario|Cantidad|Usos|
> |---|---|---|
> |🔴 **Crisis extrema**|5 litros|1L beber + 2L cocinar + 2L higiene mínima|
> |🟡 **Supervivencia básica**|10 litros|2L beber + 3L cocinar + 5L higiene|
> |🟢 **Condiciones normales**|15-20 litros|3L beber + 4L cocinar + 8-13L higiene completa|
> |⚪ **Confort pre-crisis**|50-150 litros|(No asumas que volverás a esto pronto)|
> 
> **Multiplica por:**
> 
> - Número de personas
> - Animales (gallina: 0.3L, cabra: 5L, vaca: 30L)
> - Cultivos (ver tablas específicas)

---

### 🧠 Las 3 Preguntas Maestras

> [!example] 🔍 EVALUACIÓN INICIAL (Responde ANTES de actuar)
> 
> **1️⃣ ¿Cuánta agua cae del cielo aquí?**
> 
> - Observa: ¿Llueve todo el año o solo temporadas?
> - Pregunta a ancianos: "¿Cuál fue el año más seco que recuerdas?"
> - Marca en calendario: meses de lluvia vs sequía
> 
> **2️⃣ ¿Cuánta agua REALMENTE usamos?**
> 
> - Cuenta CADA recipiente que llenas en 1 día
> - Multiplica por 7 días
> - Multiplica por número de personas + animales
> - **No adivines, CUENTA**
> 
> **3️⃣ ¿Cuándo falta y cuándo sobra?**
> 
> - Identifica meses críticos
> - Identifica meses de abundancia
> - Diseña para los meses críticos, NO para el promedio

---

### 🌍 El Ciclo Natural del Agua (Versión Simple)

text

```
☁️ LLUVIA CAE
    ↓
    ├─→ 🏠 Cae en TECHO
    │      ↓
    │   [PUEDES CAPTAR] → 🪣 Tanques
    │
    ├─→ 🛤️ Cae en CAMINO/PATIO
    │      ↓
    │   [PUEDES CAPTAR] → 💧 Canales
    │
    └─→ 🌱 Cae en TIERRA
           ↓
           ├─→ Se infiltra (BUENO - alimenta acuíferos)
           ├─→ Se evapora (MALO - pérdida)
           └─→ Corre ladera abajo (REGULAR - erosión pero captable)

TU MISIÓN:
✅ Capturar antes que toque el suelo
✅ Almacenar en múltiples puntos
✅ Infiltrar en tu terreno (no dejar escapar)
✅ Usar eficientemente
```

---

## 🚨 PARTE 2 - MODO EMERGENCIA (Días 1-14)

> [!danger] 🎯 OBJETIVO ÚNICO  
> **NO MORIR DE SED.**
> 
> Todo lo demás es secundario. Cultivos, higiene, confort → pueden esperar.  
> Agua potable → NO puede esperar.

---

### 📍 DÍA 1: Localizar Agua (Primeras 6 horas)

> [!warning] ⚡ PRIORIDADES DE BÚSQUEDA
> 
> Busca en ESTE ORDEN (no cambies):
> 
> |Prioridad|Fuente|Señales|Distancia máxima|Calidad esperada|
> |---|---|---|---|---|
> |🥇 **1ª**|Manantial natural|Agua brotando de roca/tierra, vegetación verde permanente, tierra mojada|500m|🟢 Generalmente buena|
> |🥈 **2ª**|Pozo existente|Agujero circular, piedras apiladas, cuerda desgastada, cubo viejo|1km|🟡 Verificar antes de beber|
> |🥉 **3ª**|Río/arroyo|Agua corriendo, piedras lisas, sonido de agua, rastros de animales|2km|🟡 Filtrar y hervir|
> |**4ª**|Lago/estanque|Agua estancada, aves acuáticas, plantas acuáticas|Donde encuentres|🔴 SIEMPRE hervir|
> |**5ª**|Rocío/niebla|Hierba mojada al amanecer, tela absorbe humedad|En tu terreno|🟢 Generalmente limpia|
> |**6ª**|Lluvia directa|Nubes, pon recipientes|En tu terreno|🟢 Limpia si techo está limpio|

---

#### 🚩 Señales de PELIGRO INMEDIATO

> [!danger] ☠️ NO BEBAS SIN TRATAR SI VES:
> 
> **Señales visuales:**
> 
> - ❌ Color verde intenso (algas tóxicas)
> - ❌ Color marrón muy oscuro (materia orgánica en descomposición)
> - ❌ Color rojizo (hierro alto o contaminación)
> - ❌ Película iridiscente flotando (aceite/combustible)
> - ❌ Espuma persistente (químicos/detergentes)
> 
> **Señales olfativas:**
> 
> - ❌ Olor a huevos podridos (sulfuro - tóxico)
> - ❌ Olor a químicos/gasolina
> - ❌ Olor a animal muerto
> 
> **Señales contextuales:**
> 
> - ❌ Animales muertos cerca (en 20 metros)
> - ❌ Zona de combate reciente
> - ❌ Cerca de letrinas/basureros (menos de 50 metros)
> - ❌ Aguas abajo de zona industrial/militar
> 
> **Si encuentras CUALQUIERA:** Marca como "emergencia extrema" - requiere hervido 10 minutos + filtración

---

#### 🔍 Método de Exploración Sistemática

> [!example] 📋 PROTOCOLO DE BÚSQUEDA (1 persona, 2-4 horas)
> 
> **Materiales:**
> 
> - Bastón/palo largo
> - Cuerda (si hay)
> - Recipiente pequeño para probar
> - Tela blanca (para verificar claridad)
> 
> **Procedimiento:**
> 
> text
> 
> ```
> 1. OBSERVA EL TERRENO (15 min)
>    - Posiciónate en punto alto
>    - Busca vegetación más verde
>    - Escucha sonido de agua
>    - Observa vuelo de pájaros (van al agua amanecer/atardecer)
> 
> 2. SIGUE LAS SEÑALES (30-90 min)
>    - Vegetación verde → camina hacia ella
>    - Terreno bajo → agua acumula ahí
>    - Grietas en roca → puede haber infiltración
>    - Huellas de animales → siguen al agua
> 
> 3. VERIFICA LA FUENTE (15 min)
>    - ¿Agua corriente o estancada?
>    - ¿Clara o turbia?
>    - ¿Olor normal o extraño?
>    - ¿Vida acuática presente? (buen signo generalmente)
> 
> 4. PRUEBA INICIAL (10 min)
>    - Toma muestra en recipiente
>    - Deja reposar 5 min
>    - Observa sedimentos
>    - Huele de cerca
>    - NO bebas todavía
> 
> 5. MARCA LA UBICACIÓN (10 min)
>    - Construye montículo de piedras
>    - Marca camino con ramas/piedras
>    - Memoriza referencias: "Árbol grande → 50 pasos norte → roca blanca → manantial"
> ```

---

### 🪣 DÍA 2-3: Almacenamiento de Emergencia

> [!tip] 🎯 META MÍNIMA  
> **Almacena agua para 3-7 días AHORA**
> 
> **Cálculo rápido:**
> 
> - Número de personas: ___
> - × 5 litros/día (crisis)
> - × 3 días (mínimo)
> - = ___ litros necesarios
> 
> **Ejemplo:** 5 personas × 5L × 3 días = **75 litros mínimo**
> 
> **Ideal:** × 7 días = **175 litros**

---

#### 🅰️ Opción A: CON Recipientes Disponibles

> [!success] ✅ SI TIENES RECIPIENTES (cualquier cosa que retenga agua)
> 
> **Recipientes utilizables:**
> 
> |Objeto|Capacidad aprox|Ventajas|Desventajas|Preparación|
> |---|---|---|---|---|
> |Botella plástica 2L|2 litros|Fácil transportar, transparente (SODIS)|Poca capacidad|Lavar bien, quitar etiqueta|
> |Bidón/garrafa 20L|20 litros|Buen tamaño, resistente|Pesado cuando lleno|Lavar, verificar que no haya tenido químicos|
> |Barril metálico|50-200 litros|Gran capacidad, durable|Óxido posible, pesado|Limpiar óxido, recubrir interior si es posible|
> |Olla de barro|10-50 litros|Natural, mantiene fresca|Frágil, porosa (pierde agua)|Sellar grietas con arcilla|
> |Balde plástico|10-20 litros|Común, resistente|Necesita tapa|Lavar, conseguir tapa o improvisar|
> |Tina/bañera|100-300 litros|Enorme capacidad|Inmóvil, ocupa espacio|Limpiar bien, cubrir completamente|
> |Neumático + plástico|50-100 litros|Improvisado, gratis|Puede contaminar|Lavar neumático, forrar con plástico grueso|
> 
> **Protocolo de limpieza (OBLIGATORIO):**
> 
> text
> 
> ```
> 1. Vacía completamente
> 2. Friega con arena/tierra (abrasivo natural)
> 3. Enjuaga 3 veces con agua disponible
> 4. Si es posible: hierve agua y enjuaga interior
> 5. Deja secar al sol 2-4 horas (UV mata bacterias)
> 6. Marca con piedra/pintura: "SOLO AGUA"
> ```

---

#### 🅱️ Opción B: SIN Recipientes (Construcción de Cisterna de Emergencia)

> [!warning] ⚠️ SI NO TIENES NADA (construcción 4-8 horas, 2 personas)
> 
> **Cisterna improvisada en tierra:**
> 
> **Materiales necesarios:**
> 
> - Pala/pico
> - Arcilla (busca tierra pegajosa que se moldea)
> - Piedra plana grande (para tapa)
> - Ramas/madera (opcional, para refuerzo)
> 
> **Paso a paso:**
> 
> text
> 
> ```
> PASO 1: Ubicación (15 min)
> ├─ Busca: Terreno bajo (donde el agua baja naturalmente)
> ├─ Evita: Cerca de letrinas (mínimo 30m), bajo árboles grandes (raíces rompen)
> └─ Marca: Círculo de 1.5m diámetro con palo/piedras
> 
> PASO 2: Excavación (3-5 horas, 2 personas)
> ├─ Profundidad: 1 metro (o hasta donde puedas)
> ├─ Forma: Cilindro o cono invertido
> ├─ Paredes: Lo más lisas posible
> └─ Fondo: Plano y compactado
> 
> PASO 3: Impermeabilización (2-3 horas + secado)
> ├─ Busca arcilla pura (se pega a los dedos cuando mojada)
> ├─ Moja arcilla hasta consistencia de plastilina
> ├─ Aplica capa de 10cm en fondo
> ├─ Pisotea fuerte (compacta bien)
> ├─ Aplica capa de 10cm en paredes
> ├─ Alisa con manos mojadas
> ├─ DEJA SECAR 24-48 horas
> └─ Aplica segunda capa (repite)
> 
> PASO 4: Refuerzo (opcional, 1 hora)
> ├─ Coloca ramas en cruz sobre la cisterna
> ├─ Pon más ramas perpendiculares
> ├─ Cubre con tierra (dejando agujero de acceso)
> └─ Protege de derrumbes
> 
> PASO 5: Tapa (30 min)
> ├─ Piedra plana grande sobre agujero
> ├─ O tabla de madera
> ├─ Pon piedras encima (que no se vuele)
> └─ SIEMPRE mantén tapado (evaporación + contaminación)
> ```
> 
> **Capacidad esperada:**
> 
> - Diámetro 1.5m × profundidad 1m = **~1,800 litros**
> - Diámetro 2m × profundidad 1m = **~3,000 litros**
> 
> **Duración:**
> 
> - Arcilla bien compactada: 6-12 meses
> - Requiere mantenimiento: revisar grietas cada 2 meses

---

#### 🧮 Cálculo de Necesidades

> [!example] 📊 TABLA DE DECISIÓN RÁPIDA
> 
> **¿Cuánto necesito almacenar AHORA?**
> 
> |Personas|3 días (crisis)|7 días (seguro)|14 días (ideal)|
> |---|---|---|---|
> |1|15 L|35 L|70 L|
> |2|30 L|70 L|140 L|
> |3|45 L|105 L|210 L|
> |4|60 L|140 L|280 L|
> |5|75 L|175 L|350 L|
> |10|150 L|350 L|700 L|
> |20|300 L|700 L|1,400 L|
> 
> **Añade para animales:**
> 
> - Gallina: +0.3L × número × días
> - Conejo: +0.6L × número × días
> - Cabra: +5L × número × días
> - Cerdo: +8L × número × días
> - Vaca: +30L × número × días
> 
> **Añade para cultivos de subsistencia:**
> 
> - 10m² huerto: +20L/día
> - 50m² huerto: +100L/día
> - 100m² huerto: +200L/día

---

### 🔥 DÍA 4-7: Potabilización (Hacer el Agua Bebible)

> [!danger] ☠️ ADVERTENCIA VITAL  
> **El agua que "se ve limpia" puede matarte.**
> 
> Bacterias, virus, parásitos → invisibles al ojo  
> Síntomas aparecen en 6-48 horas  
> Diarrea severa → deshidratación → muerte en 2-4 días
> 
> **NO ARRIESGUES. SIEMPRE TRATA EL AGUA.**

---

#### 🔥 Método 1: HERVIDO (El Más Seguro)

> [!success] ✅ MÉTODO PRINCIPAL - APRENDE ESTO PRIMERO
> 
> **Efectividad:** Mata 99.9% bacterias, virus, parásitos  
> **Costo:** Solo necesitas fuego  
> **Tiempo:** 10-15 minutos total
> 
> **Protocolo paso a paso:**
> 
> text
> 
> ```
> 1. PREPARACIÓN (2 min)
>    ├─ Olla/recipiente metálico limpio
>    ├─ Fuego fuerte (leña seca)
>    └─ Agua a tratar (filtrada antes si está muy turbia)
> 
> 2. CALENTAMIENTO (5-8 min)
>    ├─ Pon agua en olla
>    ├─ Coloca sobre fuego fuerte
>    ├─ Espera hasta ver burbujas grandes
>    └─ (No solo burbujas pequeñas en el fondo)
> 
> 3. HERVIDO REAL (5 min mínimo)
>    ├─ Cuando veas burbujas GRANDES saltando
>    ├─ Cuenta 5 minutos (300 segundos)
>    ├─ Mantén fuego fuerte (no dejes que pare de hervir)
>    └─ Si estás en altura >2000m → 10 minutos
> 
> 4. ENFRIAMIENTO (variable)
>    ├─ Retira del fuego
>    ├─ DEJA LA TAPA puesta (no contamines otra vez)
>    ├─ Espera hasta temperatura bebible
>    └─ Transfiere a recipiente limpio
> 
> 5. ALMACENAMIENTO
>    ├─ Recipiente LIMPIO (hervido antes también)
>    ├─ Tapa bien cerrada
>    ├─ Usa en 24 horas (después vuelve a hervir)
>    └─ NO mezcles hervida con no-hervida
> ```
> 
> **Señales de éxito:**
> 
> - ✅ Burbujas GRANDES rompiendo la superficie
> - ✅ Vapor saliendo abundantemente
> - ✅ Movimiento violento del agua
> 
> **Errores comunes:**
> 
> - ❌ "Calentar" no es hervir (debe burbujear)
> - ❌ Hervir 1-2 minutos (insuficiente)
> - ❌ Dejar sin tapa al enfriar (se contamina otra vez)

---

#### 🪨 Método 2: FILTRACIÓN + Hervido (Máxima Seguridad)

> [!tip] 🎯 PARA AGUA MUY SUCIA (río, estanque, charco)
> 
> **Por qué filtrar ANTES de hervir:**
> 
> - Sedimentos bloquean el calor → hervido ineficiente
> - Materia orgánica protege bacterias del calor
> - Agua turbia necesita más tiempo de hervido
> 
> **Proceso combinado:**
> 
> text
> 
> ```
> AGUA SUCIA
>    ↓
> [FILTRO] (ver construcción abajo)
>    ↓
> AGUA CLARA (pero aún peligrosa)
>    ↓
> [HERVIR 5 minutos]
>    ↓
> AGUA SEGURA ✅
> ```

---

##### 🛠️ Construcción de Filtro de Emergencia (5 minutos)

> [!example] 🔧 FILTRO BÁSICO 3-CAPAS
> 
> **Materiales:**
> 
> - Botella plástica grande (2L) O balde con agujero en fondo
> - Piedras tamaño puño (5-7 unidades)
> - Grava/piedras pequeñas (2-3 puñados)
> - Arena (4-5 puñados) - mientras más fina, mejor
> - Tela/trapo limpio (opcional, mejora)
> 
> **Construcción:**
> 
> text
> 
> ```
>      [AGUA SUCIA] ← viertes aquí
>           ↓
>      ═════════════
>      [Tela/trapo] ← retiene hojas, ramas
>      ─────────────
>      [Arena fina] ← 5cm de altura
>      ─────────────
>      [Grava] ← 5cm de altura
>      ─────────────
>      [Piedras grandes] ← 5cm
>      ═════════════
>           ↓
>      [Agujero 5mm]
>           ↓
>      [RECIPIENTE] ← agua filtrada (aún hervir)
> ```
> 
> **Paso a paso:**
> 
> 1. **Prepara el contenedor (2 min)**
>     - Botella: corta fondo, haz 3-5 agujeros pequeños en tapa
>     - Balde: haz agujero 5mm en centro del fondo
>     - Invierte (boca abajo)
> 2. **Capa 1 - Piedras grandes (1 min)**
>     - Lava piedras con agua
>     - Pon en el fondo (cerca de agujero salida)
>     - Altura: ancho de 2 dedos
> 3. **Capa 2 - Grava (1 min)**
>     - Lava grava
>     - Pon sobre piedras grandes
>     - Altura: ancho de 2 dedos
> 4. **Capa 3 - Arena (1 min)**
>     - Lava arena (enjuaga 2-3 veces)
>     - Pon sobre grava
>     - Altura: ancho de 3 dedos
>     - Esta es la capa MÁS IMPORTANTE
> 5. **Opcional: Tela superior (30 seg)**
>     - Tela limpia sobre arena
>     - Retiene hojas, insectos grandes
> 6. **Activación (primera vez)**
>     - Vierte 2-3 litros de agua
>     - Deja correr (desecha esta agua)
>     - Limpia el sistema
> 
> **Uso:**
> 
> - Vierte agua LENTAMENTE (no hagas agujeros en arena)
> - Velocidad: 2-5 litros por hora (lento = mejor)
> - Si el flujo para: arena está bloqueada, quita capa superior y reemplaza
> 
> **Mantenimiento:**
> 
> - Cada 20-30 litros: lava la arena
> - Cada 100 litros: reemplaza arena completamente
> 
> **Efectividad:**
> 
> - ✅ Quita: sedimentos, hojas, insectos, parásitos grandes
> - ⚠️ NO quita: bacterias, virus (por eso HIERVES después)

---

#### ☀️ Método 3: Desinfección Solar (SODIS) - Sin Fuego

> [!warning] ⚠️ MÉTODO DE EMERGENCIA (cuando NO puedes hacer fuego)
> 
> **Principio:** Rayos UV del sol + calor matan bacterias  
> **Efectividad:** 90-95% (menos que hervir, pero mejor que nada)  
> **Tiempo:** 6-48 horas dependiendo del sol
> 
> **Requisitos obligatorios:**
> 
> - ☀️ Sol directo (NO funciona días nublados/lluviosos)
> - Botellas plásticas TRANSPARENTES (no oscuras)
> - Agua relativamente clara (si está turbia, filtra antes)
> 
> **Protocolo:**
> 
> text
> 
> ```
> 1. PREPARACIÓN
>    ├─ Botellas plásticas transparentes (1-2L)
>    ├─ Quita etiquetas (deja pasar UV)
>    ├─ Lava botellas bien
>    └─ Llena con agua (deja 1cm aire arriba)
> 
> 2. AGITACIÓN (oxigenación - mejora efectividad)
>    ├─ Tapa botella
>    ├─ Agita fuerte 20 segundos
>    └─ Oxígeno ayuda a matar bacterias
> 
> 3. EXPOSICIÓN
>    ├─ Pon botellas en superficie REFLECTIVA
>    │  (Metal corrugado, chapa, techo claro)
>    ├─ Orientación: máxima luz solar
>    ├─ NO bajo árboles/sombra
>    └─ Horizontales (más superficie expuesta)
> 
> 4. TIEMPO DE EXPOSICIÓN
>    ├─ Sol fuerte (sin nubes): 6 horas mínimo
>    ├─ Sol medio (nubes ligeras): 12 horas
>    ├─ Sol débil (muy nublado): 48 horas
>    └─ Si llueve: NO FUNCIONA (empieza de nuevo)
> 
> 5. VERIFICACIÓN
>    ├─ Agua debe estar CALIENTE al tacto
>    ├─ Botella debe estar caliente
>    └─ Si está fría: sigue expuesta más tiempo
> 
> 6. ALMACENAMIENTO
>    ├─ Deja enfriar SIN abrir
>    ├─ Marca botella: "SODIS [fecha]"
>    ├─ Bebe en 2 días
>    └─ Mantén tapada hasta consumir
> ```
> 
> **Ventajas:**
> 
> - ✅ No necesita combustible
> - ✅ Gratis
> - ✅ Fácil
> 
> **Desventajas:**
> 
> - ❌ Lento (6+ horas)
> - ❌ Depende del clima
> - ❌ No funciona con agua muy turbia
> - ❌ Menos efectivo que hervir
> 
> **Cuándo usar:**
> 
> - Crisis de combustible
> - Clima muy seco (sin leña)
> - Niños/ancianos (menos trabajo)
> - Complemento (no reemplazo de hervido)

---

### 📊 Comparativa de Métodos de Potabilización

> [!note]- 📋 TABLA COMPARATIVA (click para expandir)
> 
> |Método|Efectividad|Costo|Tiempo|Dificultad|Cuándo usar|
> |---|---|---|---|---|---|
> |**Hervido**|99.9%|Leña/combustible|15 min|Fácil|SIEMPRE que sea posible|
> |**Filtro + Hervido**|99.99%|Leña + materiales filtro|30 min|Media|Agua muy sucia|
> |**SODIS**|90-95%|Gratis|6-48h|Muy fácil|Sin combustible|
> |**Cloro**|95-99%|Necesita cloro|30 min|Fácil|Si tienes cloro (post-crisis temprana)|
> |**Yodo**|95-98%|Necesita yodo|30 min|Fácil|Si tienes yodo (corto plazo)|
> |**Filtro solo**|60-80%|Materiales|10 min|Media|Pre-tratamiento, NO confíes solo en esto|
> |**Nada**|0%|Gratis|0 min|Muy fácil|NUNCA (riesgo mortal)|
> 
> **Recomendación general:**
> 
> 1. Filtra SI el agua está turbia
> 2. SIEMPRE hierve (excepto lluvia directa de techo limpio)
> 3. SODIS solo como emergencia sin combustible

---

## 🔧 PARTE 3 - ESTABILIZACIÓN (Semanas 2-4)

> [!info] 🎯 OBJETIVO  
> **Tener agua limpia ANTES de que se agote la reserva de emergencia**
> 
> Ahora que sobreviviste 1-2 semanas, necesitas un sistema que funcione MESES.

---

### 📏 SEMANA 1: Medición Real de tu Situación

> [!tip] 🧮 "Lo que no se mide, no se puede mejorar"
> 
> **Vas a responder 3 preguntas con DATOS REALES:**
> 
> 1. ¿Cuánta lluvia cae aquí?
> 2. ¿Cuánta agua usamos realmente?
> 3. ¿Sobra o falta?

---

#### 🌧️ Medición de Lluvia (Pluviómetro Casero)

> [!example] 🛠️ CONSTRUCCIÓN EN 5 MINUTOS
> 
> **Materiales:**
> 
> - Frasco/botella de vidrio con lados RECTOS (no curvos)
> - Regla o palo marcado
> - Piedra/peso (opcional)
> - Lápiz/carbón para marcar
> 
> **Construcción:**
> 
> text
> 
> ```
>    |  | ← botella recta
>    |  |
>    |~~| ← marca "0" en el fondo
>    |  |
>    |  |
>    ====
> ```
> 
> **Instalación:**
> 
> 1. Ubica zona ABIERTA
>     - NO bajo árboles
>     - NO cerca de paredes/techos
>     - Espacio abierto 2m × 2m mínimo
> 2. Fija al suelo
>     - Entierra parcialmente
>     - O pon piedras alrededor (que no se caiga con viento)
>     - Nivel (no inclinado)
> 3. Marca escala
>     - Cada 1cm de altura = 10mm de lluvia
>     - Marca con líneas: 1cm, 2cm, 3cm...
> 
> **Uso diario:**
> 
> text
> 
> ```
> CADA MAÑANA (misma hora, ej: 7:00 AM):
> 
> 4. Revisa nivel de agua
> 5. Mide con regla/dedo
> 6. Anota en papel/madera:
>    "Día 1: 5mm"
>    "Día 2: 0mm" (no llovió)
>    "Día 3: 12mm"
> 
> 7. Vacía el frasco (empieza de nuevo)
> 
> 8. Suma semanal:
>    "Semana 1: 5+0+12+3+0+8+2 = 30mm"
> ```
> 
> **Interpretación:**
> 
> |mm/semana|mm/mes|Categoría|Acción|
> |---|---|---|---|
> |<10|<40|🔴 Sequía severa|Crisis - raciona agua YA|
> |10-25|40-100|🟡 Sequía moderada|Alerta - reduce cultivos|
> |25-50|100-200|🟢 Normal seco|Captura toda el agua posible|
> |50-100|200-400|🟢 Normal húmedo|Bueno - llena cisternas|
> |>100|>400|🔵 Muy húmedo|Excelente - infiltra excedente|

---

#### 💧 Medición de Consumo Real

> [!example] 📊 AUDITORÍA DE AGUA (7 días seguidos)
> 
> **Método simple (sin instrumentos):**
> 
> text
> 
> ```
> MATERIALES:
> - 1 recipiente "patrón" (tu unidad de medida)
>   Ejemplo: Balde de 10 litros
> - Papel/madera/pared para marcar
> - Carbón/lápiz
> 
> PROCEDIMIENTO (7 días seguidos):
> 
> DÍA 1:
> ├─ MAÑANA (7:00 AM)
> │  └─ Marca nivel de tanque principal
> │     (Ejemplo: "3 dedos del borde")
> │
> ├─ TODO EL DÍA
> │  └─ Usa agua NORMALMENTE
> │     (No cambies hábitos - queremos dato REAL)
> │
> └─ NOCHE (7:00 PM)
>    └─ Marca nuevo nivel
>       (Ejemplo: "5 dedos del borde")
>       Diferencia: 2 dedos = aproximadamente X litros
> 
> Cuenta cada BALDE que llenaste:
> - Cocina: 2 baldes
> - Beber: 1 balde
> - Limpieza: 1 balde
> - Animales: 1 balde
> - Riego: 5 baldes
> TOTAL DÍA 1: 10 baldes × 10L = 100 litros
> 
> REPITE 7 DÍAS:
> Día 1: 100L
> Día 2: 95L
> Día 3: 110L
> Día 4: 100L
> Día 5: 90L
> Día 6: 105L
> Día 7: 100L
> ───────────
> TOTAL SEMANA: 700L
> PROMEDIO DIARIO: 700 ÷ 7 = 100 litros/día
> ```
> 
> **Desglose recomendado (anota separado):**
> 
> |Uso|Litros/día|% del total|Prioridad en crisis|
> |---|---|---|---|
> |Beber (humanos)|10-15|10-15%|🔴 CRÍTICO|
> |Cocinar|15-20|15-20%|🔴 CRÍTICO|
> |Higiene mínima|20-30|20-30%|🟡 IMPORTANTE|
> |Animales|10-20|10-20%|🟡 IMPORTANTE|
> |Riego subsistencia|30-40|30-40%|🟢 REDUCIBLE|
> |Otros (limpieza, etc)|10-15|10-15%|⚪ ELIMINABLE|
> 
> **En crisis:** Corta de abajo hacia arriba (Otros → Riego → Higiene completa)

---

#### ⚖️ Balance Hídrico (¿Sobra o Falta?)

> [!warning] 🔍 CÁLCULO CRÍTICO
> 
> **Ahora cruzas los dos datos:**
> 
> text
> 
> ```
> ENTRA (de la lluvia):
> ─────────────────────
> Ejemplo:
> - Techo: 50 m²
> - Lluvia medida: 40mm/mes (promedio primeros 30 días)
> 
> Agua captable = 50m² × 0.040m = 2,000 litros/mes
> (PERO... pérdidas por evaporación, salpicado, etc = 30%)
> Realista = 2,000 × 0.7 = 1,400 litros/mes
> 
> 
> SALE (consumo medido):
> ─────────────────────
> - 100 litros/día × 30 días = 3,000 litros/mes
> 
> 
> BALANCE:
> ─────────────────────
> Entra: 1,400 L/mes
> Sale:  3,000 L/mes
> ─────────────────────
> DÉFICIT: -1,600 L/mes ❌
> 
> Porcentaje de cobertura: 1,400 ÷ 3,000 = 47%
> 
> INTERPRETACIÓN:
> 🔴 CRISIS GRAVE
> Solo cubres 47% de necesidades con lluvia
> Necesitas URGENTE:
> 1. Reducir consumo 50% (especialmente riego)
> 2. Aumentar captación (más área)
> 3. Buscar fuente adicional (pozo, manantial)
> ```
> 
> **Escenarios posibles:**
> 
> |Balance|Significado|Acción inmediata|
> |---|---|---|
> |**Déficit >50%**|🔴 Crisis extrema|Reduce consumo YA + busca otra fuente|
> |**Déficit 20-50%**|🟡 Insostenible|Optimiza consumo + expande captación|
> |**Déficit 0-20%**|🟢 Ajustable|Pequeñas mejoras + almacenamiento|
> |**Balance neutro**|🟢 Sostenible|Mantén + prepara para sequía|
> |**Excedente**|🔵 Abundancia|Expande producción + infiltra|

---

