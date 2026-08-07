---
id: NTA-0.3.1
titulo: Tabla de Densidad Calórica y Nutricional de Cultivos de Subsistencia
subtitulo: Datos nutricionales y rendimientos para planificación alimentaria
tipo: Nota Técnica Ampliada
capitulo: "0"
seccion: "0.3"
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-02-10
fecha_modificacion: 2026-02-10
prioridad: ALTA
nivel_criticidad: IMPORTANTE
complejidad: Básico
dificultad: Baja
nivel_riesgo: Bajo
categorias:
  - Referencia Nutricional
  - Planificación Alimentaria
  - Cultivos
  - Datos
tags:
  - piedra-rosetta
  - nutricion
  - calorias
  - cultivos
  - rendimiento
  - tabla
  - datos
alias:
  - Crop Caloric Density
  - Tabla Nutricional de Cultivos
  - Rendimientos Calóricos
conexiones:
  padre:
    - "[[PC-0.3]]"
  hermanas:
    - "[[NTA-0.3.2]]"
  hijas: []
protocolo_padre: "[[PC-0.3]]"
prerequisitos: []
conceptos_relacionados:
  - "[[CON-69]]"
usado_en:
  - "[[PC-0.3]]"
  - "[[PC-4.1]]"
advertencia: |
  Los rendimientos varían significativamente según suelo, clima,
  y manejo. Usar datos locales cuando estén disponibles.
contexto_aplicacion: |
  Tabla de referencia con datos nutricionales (calorías, proteína,
  grasas, carbohidratos) y rendimientos típicos por hectárea
  de los principales cultivos de subsistencia. Permite calcular
  superficie requerida para diferentes objetivos nutricionales.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion: []
clima_optimo: {}
requerimientos:
  tiempo_total: ""
  tiempo_estimado: Consulta según necesidad
  personas_requeridas: 0
  materiales_criticos: []
  herramientas: []
  conocimientos_previos: []
relevancia_supervivencia:
  justificacion: |
    Los datos precisos de rendimiento y nutrición son esenciales
    para planificación realista de autosuficiencia alimentaria.
  valor_estrategico:
    - Base para cálculos de superficie
    - Selección de cultivos prioritarios
    - Planificación nutricional
  vida_util: Permanente (referencia)
riesgos_principales:
  - Datos no aplicables localmente
  - Rendimientos teóricos vs reales
bibliografia:
  - FAO - Food Composition Tables
  - USDA Nutrient Database
fuentes_tradicionales: ""
bibliografia_detectada:
  - ThunM_2003
---
---

# 🌾 NTA-0.3.1 EXPANDIDO: Protocolo de Cultivos de Supervivencia Post-Colapso

> [!abstract]- 📋 INFORMACIÓN DEL DOCUMENTO **Versión:** 2.0 Post-Colapso  
> **Fecha de Creación:** Octubre 2025  
> **Contexto de Aplicación:** Escenario sin electricidad, sin cadenas de suministro, sin tecnología moderna  
> **Nivel de Prioridad:** 🔴 CRÍTICO PARA SUPERVIVENCIA  
> **Audiencia:** Población general sin conocimientos previos de agricultura


> [!tip]+ 🖥️ HERRAMIENTA INTERACTIVA DISPONIBLE **¿Quieres planificar tu huerto de forma personalizada?**
> 
> Hemos creado un **SIMULADOR INTERACTIVO** basado en este protoc#### 🌾 Cosecha y Almacenamiento: [[simulador_planificador_de_huerto.html]]
>
>> [!example]+ ✂️ CUÁNDO Y CÓMO COSECHAR
> 
> **🔍 SEÑALES DE MADUREZ:**
> 
> - 70-120 días después de siembra (según variedad)
> - Parte superior (corona) de 2-3 cm de diámetro visible
> - **Cosecha antes de primera helada fuerte** (-5°C)
> 
> **✂️ MÉTODO:**
> 
> 1. Afloja la tierra alrededor con pala/azada
> 2. Tira de las hojas suavemente (no fuerces)
> 3. Si resiste, afloja más la tierra
> 
> **POST-COSECHA:**
> 
> 4. Corta las hojas (deja 1-2 cm)
> 5. **NO laves** (la tierra protege)
> 6. Deja secar en el campo 1-2 horas
>
> >[!tip]+ 📦 ALMACENAMIENTO EN BODEGA
> 
> **MÉTODO TRADICIONAL:**
> 
> 7. Coloca arena húmeda en caja de madera
> 8. Capa de zanahorias (sin tocarse)
> 9. Cubre con arena húmeda
> 10. Repite capas
> 11. Última capa: 5 cm de arena
> 
> **REQUISITOS:**
> 
> - 🌡️ Temperatura: 0-4°C
> - 💧 Humedad: 95% (muy alta)
> - 🌑 Oscuridad
> 
> **⏳ DURACIÓN:** 4-6 meses
> 
> **ALTERNATIVA SIN ARENA:**
> 
> - Deja las zanahorias en la tierra
> - Cubre con paja gruesa (30-40 cm)
> - Cosecha según necesites durante el invierno
> - **Funciona en climas sin heladas extremas (<-10°C)**

## 📑 ÍNDICE DE NAVEGACIÓN RÁPIDA

### 🎯 **SECCIONES PRINCIPALES**

|Sección|Prioridad|Ir a|
|---|---|---|
|**Objetivo y Contexto**|📘 INFO|[[#🎯 OBJETIVO Y CONTEXTO]]|
|**Ecuación de Supervivencia**|📘 INFO|[[#⚡ LA ECUACIÓN DE SUPERVIVENCIA]]|
|**Los Tres Pilares Macronutricionales**|📘 INFO|[[#🏗️ LOS TRES PILARES MACRONUTRICIONALES]]|
|**GRUPO 1: Cultivos de Fundación**|🔴 CRÍTICO|[[#🥇 GRUPO 1 CULTIVOS DE FUNDACIÓN]]|
|**GRUPO 2: Fortaleza Proteica**|🟠 IMPORTANTE|[[#🥈 GRUPO 2 FORTALEZA PROTEICA LEGUMINOSAS]]|
|**GRUPO 3: Escudo Vitamínico**|🟡 NECESARIO|[[#🥉 GRUPO 3 ESCUDO VITAMÍNICO PREVENCIÓN DE ENFERMEDADES]]|
|**Tablas Comparativas**|📊 ANÁLISIS|[[#📊 TABLAS COMPARATIVAS Y PLANIFICACIÓN COMPLETA]]|
|**Caso Práctico Completo**|🏡 EJEMPLO|[[#📚 CASO PRÁCTICO COMPLETO]]|
|**Conclusiones y Principios**|🎯 RESUMEN|[[#🎯 CONCLUSIONES Y PRINCIPIOS CLAVE]]|

### 🌾 **CULTIVOS INDIVIDUALES (ACCESO RÁPIDO)**

**🥇 GRUPO 1 - FUNDACIÓN (60-70% de superficie):**

- 🌻 [[#🌻 1 1 GIRASOL Helianthus annuus EL REY ABSOLUTO|Girasol]] - Rey de las calorías y grasas
- 🌽 [[#🌽 1 2 MAÍZ Zea mays EL REY DE LOS CARBOHIDRATOS|Maíz]] - Rey de los carbohidratos
- 🥔 [[#🥔 1 3 PAPA PATATA Solanum tuberosum LA CAMPEONA DE PRODUCTIVIDAD|Papa]] - Campeona de productividad
- 🍠 [[#🍠 1 4 BATATA CAMOTE Ipomoea batatas LA REINA DE CLIMAS CÁLIDOS|Batata]] - Reina de climas cálidos
- 🎃 [[#🎃 1 5 CALABAZA DE INVIERNO Cucurbita maxima moschata LA DOBLE AMENAZA|Calabaza]] - Doble amenaza (pulpa + semillas)

**🥈 GRUPO 2 - PROTEÍNAS (15-20% de superficie):**

- 🫘 [[#🫘 2 1 FRIJOL COMÚN Phaseolus vulgaris EL REY DE LA PROTEÍNA|Frijol]] - Rey de la proteína
- 🫘 [[#🫘 2 2 LENTEJA Lens culinaris LA REINA DE LA PROTEÍNA RÁPIDA|Lenteja]] - Reina de cocción rápida

**🥉 GRUPO 3 - VITAMINAS (20-30% de superficie):**

- 🧄 [[#🧄 3 1 AJO Allium sativum EL GUARDIÁN MEDICINAL|Ajo]] - Guardián medicinal
- 🥕 [[#🥕 3 2 ZANAHORIA Daucus carota LA GUARDIANA DE LA VISTA|Zanahoria]] - Guardiana de la vista

## 🎯 OBJETIVO Y CONTEXTO

> [!danger] ⚠️ ADVERTENCIA CRÍTICA Este documento está diseñado para escenarios de **colapso civilizatorio total**. Las reglas de la "nutrición moderna" NO APLICAN aquí. Si sigues dietas bajas en carbohidratos, evitas grasas, o priorizas "vegetales verdes frescos" por encima de cultivos calóricos, **MORIRÁS DE HAMBRE EN 2-3 MESES**.

### 🔍 ¿Para Quién es Este Protocolo?

Este manual es para ti si:

- ✅ Vives o planeas vivir en un escenario post-guerra
- ✅ No tienes acceso a electricidad confiable
- ✅ Los supermercados están cerrados o saqueados
- ✅ No hay cadenas de suministro funcionales
- ✅ Debes producir TODA tu comida manualmente
- ✅ No tienes conocimientos previos de agricultura

### 🎪 El Nuevo Paradigma: Del Supermercado a la Tierra

|Mundo Anterior (con tecnología)|Mundo Post-Colapso (sin tecnología)|
|:--|:--|
|🛒 Compras lo que quieres|🌱 Cultivas lo que te mantiene vivo|
|❄️ Refrigeración 24/7|🏚️ Bodegas subterráneas y secado al sol|
|🍕 Comida por placer|⚡ Comida como combustible|
|📱 Recetas en internet|🧠 Conocimiento en tu cabeza o en papel|
|🚜 Tractores y maquinaria|💪 Pala, azada y tus manos|
|🌈 30+ tipos de vegetales|🎯 5-7 cultivos que dominan el huerto|

---

## ⚡ LA ECUACIÓN DE SUPERVIVENCIA

> [!warning] 🧮 MATEMÁTICAS DE VIDA O MUERTE
> 
> ```
> ENERGÍA OBTENIDA (cultivos) > ENERGÍA GASTADA (trabajo físico)
> ```
> 
> Si esta ecuación no se cumple, estás en un **ciclo de inanición gradual**.

### 📊 Necesidades Calóricas Reales

> [!info]+ 🔢 ¿CUÁNTAS CALORÍAS NECESITAS REALMENTE?
> 
> |Perfil|Kcal/Día|Ejemplo de Actividad|
> |:--|:-:|:--|
> |👶 Niño 2-5 años|1,200-1,400|Juego normal|
> |👧 Niño 6-12 años|1,600-2,000|Escuela + ayuda ligera|
> |👨 Hombre sedentario|2,000-2,200|Trabajo de oficina (no aplicable post-colapso)|
> |👨‍🌾 Hombre trabajo físico moderado|2,800-3,200|Construcción, carpintería|
> |💪 Hombre trabajo físico intenso|3,500-4,500|Agricultura manual, minería|
> |👩 Mujer sedentaria|1,600-1,800|Trabajo de oficina|
> |👩‍🌾 Mujer trabajo físico moderado|2,200-2,600|Agricultura, artesanía pesada|
> |🤰 Mujer embarazada|+300-500|Segundo/tercer trimestre|
> |🤱 Mujer lactando|+500-700|Primeros 6 meses|
> 
> **IMPORTANTE:** En un escenario post-colapso, casi todos estarán en la categoría "trabajo físico intenso".

### 🚨 Ejemplo de Fracaso Calórico

> [!failure]- ❌ CASO REAL: LA MUERTE POR "HUERTO SALUDABLE"
> 
> **Familia de 4 personas** (2 adultos, 2 niños):
> 
> - Necesidades totales: ~10,000 kcal/día
> - **Su huerto:** 80% lechuga, tomate, pepino, rábanos
> 
> **PRODUCCIÓN DIARIA:**
> 
> - 2 kg de lechuga = 300 kcal
> - 1 kg de tomates = 180 kcal
> - 1 kg de pepinos = 150 kcal
> - **TOTAL: 630 kcal/día**
> 
> **RESULTADO:**
> 
> - Déficit de 9,370 kcal/día
> - Pérdida de peso: ~1 kg/semana por persona
> - Muerte por inanición: 8-12 semanas
> 
> **¿POR QUÉ FRACASARON?** Cultivaron "comida saludable moderna" en vez de "comida de supervivencia".

### ✅ Ejemplo de Éxito Calórico

> [!success]+ ✅ CASO REAL: EL HUERTO QUE FUNCIONA
> 
> **Misma familia de 4 personas:**
> 
> - Necesidades totales: ~10,000 kcal/día
> - **Su huerto:** 70% papa/maíz/girasol, 30% legumbres/vegetales
> 
> **PRODUCCIÓN DIARIA (promedio anual):**
> 
> - 3 kg de papa = 2,310 kcal
> - 800g de maíz seco = 2,920 kcal
> - 300g de frijoles secos = 1,020 kcal
> - 200g de semillas de girasol = 1,168 kcal
> - 1 kg de calabaza/zanahoria/otros = 350 kcal
> - **TOTAL: 7,768 kcal/día**
> 
> **RESULTADO:**
> 
> - Cubren el 78% de necesidades con cultivos
> - Complementan con: caza, pesca, huevos de gallinas, recolección silvestre
> - **SOBREVIVEN Y SE MANTIENEN SALUDABLES**

---

## 🏗️ LOS TRES PILARES MACRONUTRICIONALES

> [!note]+ 🏛️ LA TRINIDAD DE LA SUPERVIVENCIA Tu dieta debe distribuirse aproximadamente así:
> 
> ```
> 🍞 CARBOHIDRATOS: 60-70% (2,100-2,800 kcal)
> 🥜 GRASAS:         20-30% (700-1,200 kcal)
> 🫘 PROTEÍNAS:      10-20% (350-800 kcal)
> ```

### 🍞 PILAR 1: CARBOHIDRATOS COMPLEJOS

> [!tip]+ 💡 ¿POR QUÉ SON LA BASE?
> 
> - Son el **combustible directo** del músculo y cerebro
> - Se convierten en glucosa = Energía inmediata
> - Se almacenan como glucógeno en músculos e hígado
> - Son los **más fáciles de producir en masa**

**Fuentes Principales:**

- 🥔 **Tubérculos:** Papa, batata, yuca (si tu clima lo permite)
- 🌽 **Granos:** Maíz, trigo, arroz (si está disponible), avena
- 🎃 **Calabazas:** Carbohidratos + almacenamiento extremo

**Señales de Deficiencia:**

- 😰 Fatiga extrema al trabajar
- 🧠 Dificultad para concentrarse
- 💤 Sueño constante
- 🥶 Sensación permanente de frío
- 📉 Pérdida rápida de peso

### 🥜 PILAR 2: GRASAS

> [!tip]+ 💡 LA FUENTE DE ENERGÍA MÁS DENSA
> 
> - **1 gramo de grasa = 9 kcal** (vs. 4 kcal de carbohidratos/proteína)
> - Son **esenciales** para absorber vitaminas A, D, E, K
> - Permiten almacenar energía en tu cuerpo (grasa corporal = reserva de supervivencia)
> - Mantienen el sistema hormonal funcionando

**Fuentes Principales:**

- 🌻 **Semillas oleaginosas:** Girasol, calabaza
- 🥜 **Frutos secos:** Nueces, almendras (si tienes árboles)
- 🫒 **Aceites prensados:** Aceite de girasol casero

> [!danger] ⚠️ ADVERTENCIA: DÉFICIT DE GRASA Una dieta sin grasas en un escenario de supervivencia es **MORTAL**:
> 
> - Sistema inmune colapsa
> - Cabello y uñas se caen
> - Piel se agrieta y sangra
> - Hormonas sexuales dejan de producirse
> - En mujeres: Menstruación desaparece
> - **Muerte en 6-12 meses**

### 🫘 PILAR 3: PROTEÍNAS

> [!tip]+ 💡 EL CONSTRUCTOR Y REPARADOR
> 
> - Reparan tejido muscular dañado por trabajo físico
> - Construyen sistema inmune (anticuerpos son proteínas)
> - Producen enzimas y hormonas
> - **Sin proteína, tu cuerpo se "come a sí mismo"** (catabolismo muscular)

**Fuentes Principales:**

- 🫘 **Leguminosas:** Frijoles, lentejas, garbanzos, habas, guisantes
- 🌻 **Semillas:** Girasol, calabaza (tienen proteína completa)
- 🥚 **Animales (si es posible):** Huevos de gallinas, carne de caza/pesca

**Necesidades Diarias:**

- Hombre adulto: 50-70g de proteína/día
- Mujer adulta: 40-60g de proteína/día
- Niños: 20-40g (según edad)

> [!warning] 📉 SEÑALES DE DEFICIENCIA PROTEICA
> 
> - Músculos se reducen (brazos, piernas se ven "consumidos")
> - Heridas tardan semanas en sanar
> - Resfriados constantes
> - Caída masiva de cabello
> - Hinchazón de abdomen (kwashiorkor)
> - **Atención:** Si ves estos síntomas, estás en PELIGRO EXTREMO

---

## 🥇 GRUPO 1: CULTIVOS DE FUNDACIÓN

> [!danger] 🔴 PRIORIDAD MÁXIMA Estos cultivos deben ocupar el **60-70% de tu superficie total**. Sin ellos, no hay supervivencia posible.

### 🌻 1.1 GIRASOL (Helianthus annuus) - EL REY ABSOLUTO

> [!abstract] 📊 FICHA TÉCNICA NUTRICIONAL (100g de semillas secas)
> 
> |Nutriente|Cantidad|% Necesidad Diaria|
> |:--|:-:|:-:|
> |⚡ **Calorías**|**584 kcal**|19.5% (adulto)|
> |💪 **Proteína**|21g|42%|
> |🥜 **Grasa**|51g|-|
> |🍞 **Carbohidratos**|20g|-|
> |🧲 **Hierro**|5.2 mg|29%|
> |🦴 **Calcio**|78 mg|8%|

#### 🏆 Por Qué es el Cultivo #1

> [!success]+ ✅ VENTAJAS ESTRATÉGICAS
> 
> 1. **💥 DENSIDAD CALÓRICA EXTREMA**
>     - 584 kcal/100g = **6 veces más denso que la papa**
>     - 500g de semillas = 2,920 kcal = **UN DÍA COMPLETO** de energía
> 2. **🥜 FUENTE DE GRASA VITAL**
>     - 51g de grasa/100g
>     - Contiene ácidos grasos esenciales (Omega-6)
>     - Se puede **extraer aceite sin tecnología**
> 3. **💪 PROTEÍNA COMPLETA (para planta)**
>     - 21g de proteína/100g
>     - Contiene todos los aminoácidos esenciales
> 4. **🌱 FÁCIL DE CULTIVAR**
>     - Crece en casi cualquier suelo
>     - Tolera sequía moderada
>     - Resistente a plagas
>     - Una planta produce 1,000-3,000 semillas
> 5. **📦 ALMACENAMIENTO LARGO**
>     - 2-3 años en contenedores sellados
>     - No necesita refrigeración
>     - Ocupa poco espacio

#### 🌾 Guía de Cultivo Completa

> [!example]+ 📘 PASO A PASO: SIEMBRA
> 
> **🗓️ CUÁNDO PLANTAR:**
> 
> - Después de la última helada (primavera)
> - Suelo a mínimo 10°C
> 
> **🌱 PREPARACIÓN:**
> 
> 1. Labra el suelo 20-30 cm de profundidad
> 2. Añade compost o estiércol (si tienes)
> 3. Nivel la superficie
> 
> **🌻 SIEMBRA:**
> 
> - Profundidad: 2-3 cm
> - Distancia entre plantas: 30-45 cm
> - Distancia entre hileras: 60-75 cm
> - Semillas por hoyo: 2-3 (luego ralear a la mejor)
> 
> **📐 DENSIDAD:**
> 
> - 4-6 plantas por m²
> - 100 m² = 400-600 plantas
> 
> **💧 RIEGO:**
> 
> - Mantén húmedo hasta germinación (7-10 días)
> - Después: riega solo si no llueve por 2 semanas
> - **Crítico:** Riega bien durante la floración

> [!example]+ 🛡️ PROTECCIÓN Y MANTENIMIENTO
> 
> **🦅 PROBLEMA #1: PÁJAROS**
> 
> - Atacan las semillas maduras
> - **Solución:** Cubre las cabezas con tela de yute o malla cuando empiecen a madurar
> 
> **🌿 PROBLEMA #2: MALEZAS**
> 
> - Compiten por nutrientes
> - **Solución:** Deshierba manualmente las primeras 4-6 semanas
> - Después, el girasol es tan alto que sombrea las malezas
> 
> **🦗 PROBLEMA #3: INSECTOS**
> 
> - Pulgones ocasionales
> - **Solución:** Rocía con agua jabonosa (jabón natural + agua)

#### 🌾 Cosecha y Procesamiento

> [!example]+ ✂️ CUÁNDO Y CÓMO COSECHAR
> 
> **🔍 SEÑALES DE MADUREZ:**
> 
> - Pétalos caídos o secos
> - Parte posterior de la cabeza (verde → amarillo → marrón)
> - Semillas duras y oscuras
> - Pájaros empiezan a atacar
> 
> **✂️ MÉTODO DE COSECHA:**
> 
> 1. Corta el tallo 15-20 cm debajo de la cabeza
> 2. Deja 30 cm de tallo para manipular
> 3. **No cortes demasiado pronto** (semillas inmaduras no maduran después)
> 
> **🌬️ SECADO:**
> 
> 4. Cuelga las cabezas en lugar ventilado y seco
> 5. Protege de lluvia y pájaros
> 6. Seca 2-4 semanas (dependiendo de humedad)
> 7. **Test:** Las semillas se desprenden fácilmente al frotar

> [!example]+ 🫘 EXTRACCIÓN Y LIMPIEZA
> 
> **MÉTODO 1: FRICCIÓN MANUAL**
> 
> 8. Frota dos cabezas secas cara a cara
> 9. Las semillas caen solas
> 10. Tiempo: 5 minutos por cabeza
> 
> **MÉTODO 2: GOLPEO**
> 
> 11. Golpea la cabeza seca contra un balde
> 12. Más rápido pero más desorden
> 
> **🌬️ LIMPIEZA (AVENTADO):**
> 
> 13. Deja caer las semillas desde altura (~1 metro)
> 14. El viento se lleva la paja
> 15. Repite 2-3 veces
> 16. Elimina restos con las manos

#### 🥫 Almacenamiento Sin Tecnología

> [!tip]+ 📦 MÉTODOS DE ALMACENAMIENTO
> 
> **MÉTODO 1: CONTENEDORES SELLADOS**
> 
> - Frascos de vidrio con tapa hermética
> - Latas de metal con tapa ajustada
> - Botellas de vidrio oscuro
> - **Duración:** 2-3 años
> 
> **MÉTODO 2: SACOS DE TELA**
> 
> - Sacos de algodón o yute
> - Cuelga en lugar seco y oscuro
> - Protege de roedores (cajas elevadas)
> - **Duración:** 1-2 años
> 
> **MÉTODO 3: ENTERRADO (MÉTODO ANTIGUO)**
> 
> - Coloca semillas en vasijas de barro selladas
> - Entierra en lugar seco
> - **Duración:** 3-5 años
> 
> **🔑 REGLAS DE ORO:**
> 
> - ☀️ Oscuridad (luz = rancidez)
> - 💨 Lugar seco (<15% humedad)
> - ❄️ Fresco (ideal 10-15°C)
> - 🐀 Protegido de roedores

#### 🍴 Usos y Preparación

> [!tip]+ 🍳 FORMAS DE CONSUMO
> 
> **1. CONSUMO DIRECTO:**
> 
> - Tuesta en sartén de hierro 5-7 minutos
> - Mueve constantemente
> - **Saladas:** Agrega sal al final
> - **Rendimiento:** 100g = 584 kcal
> 
> **2. HARINA DE GIRASOL:**
> 
> - Muele en metate o mortero
> - Mezcla con harina de maíz para panes
> - **Mejora proteína del pan**
> 
> **3. EXTRACCIÓN DE ACEITE (SIN PRENSA):**
> 
> > [!example]- 🛢️ MÉTODO PRIMITIVO DE EXTRACCIÓN
> > 
> > **MATERIALES:**
> > 
> > - Semillas de girasol tostadas
> > - Olla grande
> > - Agua
> > - Fuego
> > - Paciencia
> > 
> > **PROCEDIMIENTO:**
> > 
> > 1. Tuesta 2 kg de semillas hasta que estén doradas
> > 2. Machaca/muele las semillas tostadas (no necesitas polvo fino)
> > 3. Hierve en 4 litros de agua por 30 minutos
> > 4. Deja reposar 2-3 horas
> > 5. El aceite flota en la superficie
> > 6. Recoge el aceite con cuchara o trapo limpio
> > 7. **Rendimiento:** 2 kg semillas → 200-400 ml de aceite
> > 
> > **USOS DEL ACEITE:**
> > 
> > - Cocinar (resistente a altas temperaturas)
> > - Conservar alimentos
> > - Lámpara de aceite (iluminación)
> > - Cuidado de la piel (heridas, quemaduras)

#### 🌱 Reproducibilidad y Selección

> [!tip]+ 🧬 GUARDANDO SEMILLAS PARA EL PRÓXIMO AÑO
> 
> **SELECCIÓN:**
> 
> 1. Marca las **5-10 mejores plantas** durante el crecimiento:
>     - Tallo más grueso
>     - Cabeza más grande
>     - Primera en florecer
>     - Sin enfermedades
> 2. Cosecha estas cabezas por separado
> 3. Etiqueta: "SEMILLA - NO COMER"
> 
> **ALMACENAMIENTO DE SEMILLA:**
> 
> - Seca completamente (4+ semanas)
> - Guarda en frasco hermético
> - Lugar fresco y oscuro
> - **Viabilidad:** 4-5 años
> 
> **CANTIDAD NECESARIA:**
> 
> - Para 100 m²: 200-300 semillas
> - Siempre guarda el doble (margen de seguridad)

#### 📊 Planificación de Superficie

> [!example]+ 📐 ¿CUÁNTO NECESITAS PLANTAR?
> 
> **CÁLCULO PARA 1 PERSONA:**
> 
> |Objetivo|Superficie|Producción Esperada|Calorías/Año|
> |:--|:-:|:-:|:-:|
> |Complemento ligero|20-30 m²|4-6 kg semillas|23,360-35,040 kcal|
> |Complemento medio|50-70 m²|10-14 kg semillas|58,400-81,760 kcal|
> |Fuente principal de grasa|100-150 m²|20-30 kg semillas|116,800-175,200 kcal|
> 
> **RECOMENDACIÓN REALISTA:**
> 
> - **50-80 m² de girasol** por persona adulta
> - Cubre el 100% de necesidades de grasa
> - Aporta 15-20% de calorías totales anuales

---

### 🌽 1.2 MAÍZ (Zea mays) - EL REY DE LOS CARBOHIDRATOS

> [!abstract] 📊 FICHA TÉCNICA NUTRICIONAL (100g de grano seco)
> 
> |Nutriente|Cantidad|% Necesidad Diaria|
> |:--|:-:|:-:|
> |⚡ **Calorías**|**365 kcal**|12.2%|
> |💪 **Proteína**|9g|18%|
> |🥜 **Grasa**|5g|-|
> |🍞 **Carbohidratos**|**74g**|-|
> |🧲 **Hierro**|2.7 mg|15%|
> |🥬 **Fibra**|7.3g|29%|

#### 🏆 Por Qué es Insustituible

> [!success]+ ✅ VENTAJAS ESTRATÉGICAS
> 
> 1. **🍞 REY DE LOS CARBOHIDRATOS**
>     - 74g de carbohidratos/100g = Combustible puro
>     - 500g de maíz = 1,825 kcal = 60% de necesidad diaria
> 2. **🚜 PRODUCTIVIDAD EXTREMA**
>     - 1,000 m² producen 300-800 kg de grano
>     - Una planta produce 1-3 mazorcas
>     - Una mazorca = 150-200g de grano seco
> 3. **⏳ ALMACENAMIENTO LEGENDARIO**
>     - Correctamente seco: **5-10 años**
>     - Se almacena entero (mazorca) o desgranado
>     - Resistente a insectos (con métodos tradicionales)
> 4. **🍴 VERSATILIDAD EXTREMA**
>     - Se come hervido (elote/choclo)
>     - Se muele en harina (tortillas, arepas, panes)
>     - Se fermenta (chicha, cerveza)
>     - Se tuesta (palomitas, cancha)
> 5. **🌱 FÁCIL DE REPRODUCIR**
>     - Guardas las mejores mazorcas
>     - Plantas el próximo año
>     - Variedades criollas duran generaciones

#### 🌾 Guía de Cultivo Completa

> [!example]+ 📘 PASO A PASO: SIEMBRA
> 
> **🗓️ CUÁNDO PLANTAR:**
> 
> - Después de última helada (suelo >10°C)
> - Necesita 90-120 días sin heladas
> 
> **🌱 PREPARACIÓN DEL SUELO:**
> 
> 1. Labra 25-30 cm de profundidad
> 2. Incorpora compost o estiércol (2-3 kg/m²)
> 3. El maíz es "hambriento" de nitrógeno
> 
> **🌽 SIEMBRA:**
> 
> - **Método 1: Hileras**
>     - Distancia entre plantas: 20-25 cm
>     - Distancia entre hileras: 75-90 cm
>     - Profundidad: 3-5 cm
> - **Método 2: "Tres Hermanas" (tradicional mesoamericano)**
>     - Maíz + Frijol + Calabaza en el mismo espacio
>     - Maíz = soporte para frijol
>     - Frijol = fija nitrógeno
>     - Calabaza = cubre suelo (menos malezas)
> 
> **🌱 GERMINACIÓN:**
> 
> - 5-10 días
> - Mantén suelo húmedo

> [!example]+ 🛡️ MANTENIMIENTO Y PROBLEMAS
> 
> **💧 RIEGO:**
> 
> - **CRÍTICO durante 3 fases:**
>     1. Germinación (primeros 10 días)
>     2. Floración (cuando aparecen las barbas/pelos)
>     3. Llenado de grano (2-3 semanas después de floración)
> - Si no llueve: riega profundo 1 vez/semana
> 
> **🌿 CONTROL DE MALEZAS:**
> 
> - Aporcar (acumular tierra alrededor del tallo) a los 30-40 días
> - Esto mata malezas Y fortalece la planta
> 
> **🦗 PLAGAS COMUNES:**
> 
> - **Gusano cogollero:** Come hojas jóvenes
>     - Solución: Aplicar ceniza de madera en el cogollo
> - **Gusano elotero:** Entra por la punta de la mazorca
>     - Prevención: Aplica unas gotas de aceite mineral en las barbas

#### 🌾 Cosecha y Procesamiento

> [!example]+ ✂️ CUÁNDO Y CÓMO COSECHAR
> 
> **PARA CONSUMO FRESCO (ELOTE/CHOCLO):**
> 
> - Barbas están marrones pero no secas
> - Grano lechoso al apretarlo
> - 70-90 días después de siembra
> 
> **PARA ALMACENAMIENTO (GRANO SECO):**
> 
> - Planta completamente seca y marrón
> - Hojas de la mazorca secas
> - Grano duro (no se hunde con la uña)
> - 110-140 días después de siembra
> 
> **✂️ MÉTODO:**
> 
> 1. Dobla la planta hacia abajo (facilita secado)
> 2. Espera 2-4 semanas adicionales
> 3. Corta las mazorcas
> 4. Lleva a un lugar techado y ventilado

> [!example]+ 🌬️ SECADO Y DESGRANE
> 
> **SECADO FINAL:**
> 
> 1. Extiende las mazorcas en lugar ventilado
> 2. Protege de lluvia y roedores
> 3. Seca 3-6 semanas adicionales
> 4. **Test de sequedad:** El grano se desprende fácilmente al torcer la mazorca
> 5. **Humedad ideal:** <14% (el grano "suena" al morder)
> 
> **DESGRANE (SEPARAR EL GRANO):**
> 
> - **Método 1: Manual**
>     - Frota dos mazorcas entre sí
>     - Los granos caen
>     - Lento pero no requiere herramientas
> - **Método 2: Desgranador improvisado**
>     - Tabla con agujero del tamaño de la mazorca
>     - Empuja la mazorca por el agujero
>     - Los granos se desprenden
>     - Mucho más rápido
> 
> **🌬️ LIMPIEZA (AVENTADO):**
> 
> - Deja caer el grano desde altura (1-1.5 metros)
> - El viento se lleva la paja y tusa
> - Hazlo en día ventoso
> - Repite 2-3 veces

#### 🥫 Almacenamiento Sin Tecnología

> [!tip]+ 📦 MÉTODOS DE ALMACENAMIENTO LARGO
> 
> **OPCIÓN 1: MAZORCA COMPLETA (MÁS SEGURO)**
> 
> - Las hojas naturales protegen el grano
> - Cuelga las mazorcas en "ristras" (amarradas)
> - Lugar seco, ventilado y oscuro
> - **Ventaja:** Menos ataques de insectos
> - **Desventaja:** Ocupa más espacio
> - **Duración:** 3-5 años
> 
> **OPCIÓN 2: GRANO DESGRANADO**
> 
> - Almacena en:
>     - Ollas de barro selladas con cera
>     - Toneles de madera (si tienes)
>     - Sacos de yute (más vulnerable)
> - **Duración:** 5-10 años (si está muy seco)
>

 **🐛 PROTECCIÓN CONTRA INSECTOS (GORGOJOS):**

> > [!warning]- ⚠️ MÉTODOS TRADICIONALES ANTI-INSECTOS
> > 
> > **MÉTODO 1: CENIZA**
> > 
> > - Mezcla 1 parte de ceniza de madera por 20 partes de maíz
> > - La ceniza sofoca los huevos de insectos
> > - **No tóxico para humanos**
> > - Lava antes de moler/cocinar
> > 
> > **MÉTODO 2: CAL AGRÍCOLA**
> > 
> > - Mezcla 1 parte de cal por 50 partes de maíz
> > - La cal eleva el pH; los insectos no sobreviven
> > - **Bonus:** Prepara el maíz para nixtamalización
> > 
> > **MÉTODO 3: HOJAS AROMÁTICAS**
> > 
> > - Intercala capas de maíz con hojas de:
> >     - Eucalipto
> >     - Laurel
> >     - Ruda
> >     - Ajenjo
> > - Los aceites repelen insectos
> > 
> > **MÉTODO 4: CONTENEDORES HERMÉTICOS**
> > 
> > - Ollas de barro selladas con cera de abeja
> > - Sin oxígeno, los gorgojos no se reproducen
> > - **El mejor método** pero requiere contenedores adecuados

#### 🍴 Procesamiento y Usos

> [!danger] ⚠️ ALERTA CRÍTICA: NIXTAMALIZACIÓN OBLIGATORIA
> 
> El maíz tiene un **secreto mortal**: Su niacina (Vitamina B3) está "encerrada" químicamente y **NO es bio-disponible**.
> 
> **SI COMES SOLO MAÍZ SIN NIXTAMALIZAR:**
> 
> - Desarrollarás **PELAGRA** en 2-4 meses
> - Síntomas: Las "4 D"
>     - **D**iarrea
>     - **D**ermatitis (piel se agrieta y sangra)
>     - **D**emencia (confusión mental severa)
>     - **D**eath (muerte)
> 
> **LA SOLUCIÓN:** Nixtamalización (proceso milenario descubierto en Mesoamérica)

> [!example]+ 🫕 PROCESO DE NIXTAMALIZACIÓN (PASO A PASO)
> 
> **MATERIALES NECESARIOS:**
> 
> - Maíz seco: 1 kg
> - Agua: 3 litros
> - Cal agrícola O ceniza de madera: 15-30g (1-2 cucharadas)
> - Olla grande
> - Fuego
> 
> **PROCEDIMIENTO:**
> 
> 1. **PREPARACIÓN:**
>     - Limpia el maíz (elimina granos dañados)
>     - Enjuaga con agua
> 2. **COCCIÓN:**
>     - Hierve 3 litros de agua
>     - Añade la cal o ceniza, disuelve bien
>     - Añade el maíz
>     - Hierve 30-60 minutos (hasta que la piel del grano se desprenda fácilmente)
>     - **Test:** Frota un grano entre los dedos; la piel debe salir
> 3. **REPOSO:**
>     - Apaga el fuego
>     - Deja reposar 8-12 horas (toda la noche)
>     - **IMPORTANTE:** No elimines el agua todavía
> 4. **LAVADO (CRÍTICO):**
>     - Escurre el agua alcalina
>     - Lava el maíz con agua limpia 4-6 veces
>     - Frota los granos entre las manos
>     - El agua debe salir transparente al final
>     - **Esto elimina la cal/ceniza y las pieles**
> 5. **RESULTADO:**
>     - Tienes "NIXTAMAL" (maíz procesado)
>     - Ahora la niacina es bio-disponible
>     - El maíz tiene olor característico (no es maíz crudo)
> 
> **USOS DEL NIXTAMAL:**
> 
> - Muele para hacer masa de tortillas
> - Consume hervido (pozole)
> - Muele y seca para harina instantánea

> [!tip]+ 🍴 FORMAS DE CONSUMO
> 
> **1. TORTILLAS / AREPAS:**
> 
> - Muele el nixtamal en metate o molino manual
> - Forma discos de masa
> - Cocina en comal (plancha de metal/barro) 2-3 min/lado
> - **Rendimiento:** 1 kg maíz → 2 kg masa → 20-30 tortillas
> 
> **2. ATOLE / MAZAMORRA:**
> 
> - Muele el nixtamal fino
> - Hierve con agua (1 parte masa, 6 partes agua)
> - Añade endulzante si tienes (miel, panela)
> - Bebida calórica y reconfortante
> 
> **3. TAMALES:**
> 
> - Masa de nixtamal + relleno (frijoles, vegetales, carne)
> - Envuelve en hojas de maíz o plátano
> - Cocina al vapor 1-2 horas
> - **Alta densidad calórica**
> 
> **4. PALOMITAS (del maíz seco sin nixtamalizar):**
> 
> - Calienta granos secos en sartén tapada
> - Explotan al calentarse
> - Snack ligero pero reconfortante
> 
> **5. CHICHA (BEBIDA FERMENTADA):**
> 
> - Hierve maíz con agua
> - Deja enfriar
> - Fermenta 2-5 días
> - **Resultado:** Bebida ligeramente alcohólica (2-4%)
> - **Valor:** Calorías + hidratación + moral

> [!tip]+ ⚙️ MOLIENDA SIN TECNOLOGÍA
> 
> **OPCIÓN 1: METATE (Método Mesoamericano)**
> 
> - **Materiales:** 2 piedras volcánicas
>     - Piedra base: 40x30 cm, plana
>     - Piedra rodante (mano): Cilíndrica, 30 cm largo
> - **Técnica:**
>     1. Coloca granos en la piedra base
>     2. Rueda la piedra cilíndrica con ambas manos
>     3. Movimiento de adelante hacia atrás
>     4. **Tiempo:** 500g de harina = 30-45 minutos
> - **Ventaja:** No requiere construcción, solo encontrar piedras adecuadas
> 
> **OPCIÓN 2: MORTERO Y MAJA**
> 
> - **Materiales:**
>     - Mortero: Piedra o madera ahuecada
>     - Maja: Palo pesado o piedra
> - **Técnica:** Golpea repetidamente
> - **Tiempo:** 500g = 60-90 minutos (más lento)
> 
> **OPCIÓN 3: MOLINO MANUAL (si puedes construir)**
> 
> - Dos piedras circulares con manivela
> - **Requiere:** Habilidad en carpintería/herrería
> - **Ventaja:** Mucho más rápido (500g = 10-15 minutos)

#### 🌱 Reproducibilidad y Selección

> [!tip]+ 🧬 GUARDANDO SEMILLAS (CRÍTICO PARA SOBREVIVIR)
> 
> **SELECCIÓN DE MAZORCAS SEMILLA:** Durante el crecimiento, marca las plantas con:
> 
> - ✅ Tallo más grueso y fuerte
> - ✅ 2-3 mazorcas (alta productividad)
> - ✅ Primera en madurar (ciclo corto)
> - ✅ Sin enfermedades
> - ✅ Mazorcas grandes, bien llenadas
> 
> **COSECHA DE SEMILLA:**
> 
> 1. Deja que estas plantas sequen completamente en pie
> 2. Cosecha las mazorcas
> 3. Seca 6-8 semanas adicionales
> 4. **NO desgrane**; guarda la mazorca completa
> 
> **ALMACENAMIENTO:**
> 
> - Cuelga en lugar seco, fresco, oscuro
> - Protege de roedores
> - **Etiqueta:** "SEMILLA AÑO 2026 - NO COMER"
> - **Viabilidad:** 2-4 años (mejor usar semilla de 1 año)
> 
> **CANTIDAD NECESARIA:**
> 
> - Para 1,000 m²: 4-6 kg de grano (8-12 mazorcas grandes)
>     
> - Siempre guarda el doble (margen de seguridad)
>     
> 
> > [!danger] ⚠️ NUNCA USES MAÍZ HÍBRIDO COMERCIAL
> > 
> > El maíz híbrido moderno (F1):
> > 
> > - Solo produce bien la primera generación
> > - Si guardas la semilla, la segunda cosecha es **30-70% menos productiva**
> > - Las plantas son desiguales e impredecibles
> > 
> > **BUSCA:**
> > 
> > - Variedades criollas / nativas / de polinización abierta
> > - Intercambia con agricultores tradicionales
> > - Estas semillas son **oro en escenario post-colapso**

#### 📊 Planificación de Superficie

> [!example]+ 📐 ¿CUÁNTO NECESITAS PLANTAR?
> 
> **PRODUCTIVIDAD ESPERADA:**
> 
> - Baja (suelo pobre, sin fertilizar): 200-300 kg/1,000 m²
> - Media (suelo normal, algo de compost): 400-600 kg/1,000 m²
> - Alta (suelo rico, bien fertilizado): 700-1,000 kg/1,000 m²
> 
> **CÁLCULO PARA 1 PERSONA:**
> 
> |Objetivo|Kg/Año|Superficie Necesaria|Calorías Anuales|
> |:--|:-:|:-:|:-:|
> |30% de calorías|110 kg|200-350 m²|401,500 kcal|
> |50% de calorías|180 kg|300-600 m²|657,000 kcal|
> |70% de calorías|250 kg|400-850 m²|912,500 kcal|
> 
> **RECOMENDACIÓN REALISTA:**
> 
> - **300-400 m² de maíz** por adulto
> - Cubre 40-50% de necesidades calóricas anuales
> - Complementa con papa/batata (30%) y girasol (10%)

---

### 🥔 1.3 PAPA / PATATA (Solanum tuberosum) - LA CAMPEONA DE PRODUCTIVIDAD

> [!abstract] 📊 FICHA TÉCNICA NUTRICIONAL (100g cruda)
> 
> |Nutriente|Cantidad|% Necesidad Diaria|
> |:--|:-:|:-:|
> |⚡ **Calorías**|**77 kcal**|2.6%|
> |💪 **Proteína**|2g|4%|
> |🥜 **Grasa**|0.1g|-|
> |🍞 **Carbohidratos**|**17g**|-|
> |🍊 **Vitamina C**|20 mg|33%|
> |🥬 **Fibra**|2.2g|9%|
> |⚡ **Potasio**|420 mg|12%|

#### 🏆 Por Qué Alimentó a Europa 300 Años

> [!success]+ ✅ LA PARADOJA DE LA PAPA
> 
> **Parece "poco densa" en calorías:**
> 
> - Solo 77 kcal/100g (vs 365 del maíz)
> - Parece inferior, ¿verdad? **¡ERROR!**
> 
> **PERO su productividad es INSANA:**
> 
> |Cultivo|Kcal/100g|Kg por 100m²|Calorías por 100m²|
> |:--|:-:|:-:|:-:|
> |Papa|77|200-400 kg|**154,000-308,000 kcal**|
> |Maíz|365|30-80 kg|109,500-292,000 kcal|
> |Frijol|340|10-25 kg|34,000-85,000 kcal|
> 
> **CONCLUSIÓN:** La papa produce **MÁS CALORÍAS POR M²** que casi cualquier otro cultivo.

> [!success]+ ✅ VENTAJAS ESTRATÉGICAS ÚNICAS
> 
> 1. **🚜 PRODUCTIVIDAD EXTREMA**
>     - De 1 kg de papas semilla → 5-10 kg de cosecha
>     - 100 m² producen 200-400 kg
>     - Una familia de 4 necesita 500-800 m² + complementos
> 2. **🛡️ CRECE BAJO TIERRA**
>     - Protegida de heladas tempranas
>     - Protegida de animales grandes
>     - Menos visible (seguridad en escenarios de saqueo)
> 3. **⚡ ENERGÍA INSTANTÁNEA**
>     - No requiere molienda
>     - Se cocina directamente
>     - Ahorro de tiempo y trabajo
> 4. **🍊 NUTRICIÓN COMPLETA**
>     - Vitamina C (previene escorbuto)
>     - Potasio (función muscular)
>     - Vitamina B6 (metabolismo)
>     - **Dato histórico:** Marinos irlandeses sobrevivieron meses solo con papas + algo de leche
> 5. **🌍 ADAPTABILIDAD**
>     - Crece desde nivel del mar hasta 4,000 m altitud
>     - Tolera suelos pobres (aunque produce menos)
>     - Ciclo corto (90-150 días)

#### 🌾 Guía de Cultivo Completa

> [!example]+ 📘 PREPARACIÓN Y SIEMBRA
> 
> **🗓️ CUÁNDO PLANTAR:**
> 
> - **Papas tempranas:** 2-4 semanas antes de última helada
> - **Papas principales:** Después de última helada
> - **Papas tardías (almacenamiento):** A mitad de temporada
> - Suelo a mínimo 7°C
> 
> **🌱 PREPARACIÓN DEL SUELO:**
> 
> 1. Labra 25-30 cm de profundidad
> 2. La papa prefiere suelo suelto (fácil de cavar)
> 3. Añade compost o estiércol bien descompuesto
> 4. **pH ideal:** 5.0-6.5 (ligeramente ácido)
> 
> **🥔 PREPARACIÓN DE LAS "SEMILLAS" (TUBÉRCULOS):**
> 
> > [!tip]- 💡 CÓMO PREPARAR LAS PAPAS SEMILLA
> > 
> > **OPCIÓN 1: Papas Pequeñas Completas**
> > 
> > - Usa papas del tamaño de un huevo
> > - Planta completas
> > - **Ventaja:** Menos riesgo de pudrición
> > 
> > **OPCIÓN 2: Papas Grandes Cortadas**
> > 
> > - Corta papas grandes en pedazos
> > - Cada pedazo debe tener 2-3 "ojos" (brotes)
> > - Peso mínimo: 40-50g por pedazo
> > - **CRÍTICO:** Deja secar los cortes 24-48 horas (forma "callo" protector)
> > 
> > **CANTIDAD DE SEMILLA:**
> > 
> > - 100 m²: 30-40 kg de papas semilla
> > - 1,000 m²: 300-400 kg de papas semilla
> > - **Regla:** 1 kg de semilla produce 5-10 kg de cosecha
> 
> **🌱 SIEMBRA:**
> 
> - **Profundidad:** 10-15 cm
> - **Distancia entre tubérculos:** 25-30 cm
> - **Distancia entre hileras:** 60-75 cm
> - **Orientación del corte:** Hacia arriba (los ojos apuntan arriba)
> 
> **DENSIDAD:**
> 
> - 4-5 plantas por m²
> - 100 m² = 400-500 plantas

> [!example]+ 🛡️ MANTENIMIENTO CRÍTICO
> 
> **🌱 APORQUE (CRÍTICO - NO OPCIONAL):**
> 
> > [!warning] ⚠️ ¿QUÉ ES APORCAR Y POR QUÉ ES VITAL?
> > 
> > **DEFINICIÓN:** Acumular tierra alrededor del tallo de la planta.
> > 
> > **¿POR QUÉ ES CRÍTICO?**
> > 
> > 1. **Las papas se forman en los tallos subterráneos**
> > 2. Si no hay tierra cubriendo el tallo, hay menos papas
> > 3. Las papas expuestas a luz se vuelven **VERDES = TÓXICAS** (solanina)
> > 4. Mata malezas
> > 5. Estabiliza la planta
> > 
> > **CUÁNDO APORCAR:**
> > 
> > - **Primera vez:** Cuando la planta tiene 15-20 cm de altura
> > - **Segunda vez:** 2-3 semanas después
> > - **Tercera vez (opcional):** Otras 2-3 semanas después
> > 
> > **CÓMO APORCAR:**
> > 
> > 1. Con azada o pala, acumula tierra desde los lados de la hilera
> > 2. Cubre el tallo hasta dejar solo 10 cm de hojas visibles
> > 3. Forma un "lomo" o montículo
> > 4. **No tengas miedo de enterrar la planta**; crecerá más fuerte
> 
> **💧 RIEGO:**
> 
> - **Fase crítica:** Durante la floración y formación de tubérculos
> - Si no llueve: riega profundo 1 vez/semana
> - **Señal de necesidad:** Hojas empiezan a marchitarse
> - **Evita:** Riego excesivo (pudre los tubérculos)
> 
> **🌿 CONTROL DE MALEZAS:**
> 
> - El aporque mata la mayoría de malezas
> - Deshierba manualmente si es necesario
> - **NO uses herbicidas químicos** (contaminan los tubérculos)

> [!example]+ 🐛 PLAGAS Y ENFERMEDADES
> 
> **🪲 PROBLEMA #1: ESCARABAJO DE LA PAPA (Leptinotarsa)**
> 
> - **Síntomas:** Adultos y larvas comen hojas
> - **Solución sin químicos:**
>     - Recoge adultos y larvas manualmente (revisar diario)
>     - Aplica ceniza de madera en las hojas
>     - Planta caléndula o tanaceto alrededor (repele)
> 
> **🍄 PROBLEMA #2: TIZÓN TARDÍO (Phytophthora)**
> 
> - **Síntomas:** Manchas marrones en hojas, se expanden rápidamente
> - **Esta fue la causa de la Gran Hambruna Irlandesa (1845-1852)**
> - **Prevención:**
>     - Planta variedades resistentes
>     - Evita riego sobre las hojas (riega al pie)
>     - Buena ventilación (espacio entre plantas)
>     - Rota cultivos (no plantes papas en el mismo lugar 2 años seguidos)
> - **Control:**
>     - Elimina plantas infectadas inmediatamente
>     - Quema las plantas (no las compostes)
>     - Aplica caldo bordelés (si tienes cobre y cal)
> 
> **🐛 PROBLEMA #3: GUSANOS ALAMBRE**
> 
> - **Síntomas:** Túneles en los tubérculos
> - **Prevención:**
>     - Rotar cultivos
>     - No plantar después de pasto/césped (ahí viven)

#### 🌾 Cosecha

> [!example]+ ✂️ CUÁNDO Y CÓMO COSECHAR
> 
> **🔍 SEÑALES DE MADUREZ:**
> 
> **PAPAS TEMPRANAS (consumo inmediato):**
> 
> - Plantas siguen verdes pero con flores
> - 70-90 días después de siembra
> - Piel se desprende fácil al frotar
> - **Uso:** Consumo fresco (no almacenan bien)
> 
> **PAPAS DE ALMACENAMIENTO:**
> 
> - Plantas completamente secas y muertas
> - 110-150 días después de siembra
> - Piel gruesa y firme
> - **Uso:** Almacenamiento invernal
> 
> **✂️ MÉTODO DE COSECHA:**
> 
> 1. **NO coseches si el suelo está mojado** (papas se pudren)
> 2. Espera 2 semanas después que las plantas mueran (piel se endurece)
> 3. Usa pala o azada, cava a 20 cm de distancia del tallo
> 4. Cava profundo (las papas pueden estar a 20-30 cm)
> 5. Revisa la tierra con las manos (siempre hay papas ocultas)
> 
> **🌞 POST-COSECHA INMEDIATA:**
> 
> 6. **NO laves las papas** (la tierra las protege)
> 7. Deja secar en el campo 2-4 horas (pero no al sol directo)
> 8. **Cura las papas:** Lugar oscuro, 13-15°C, alta humedad, 10-14 días
> 9. Esto cierra las heridas pequeñas y endurece la piel

#### 🥫 Almacenamiento (La Clave de la Supervivencia Invernal)

> [!tip]+ 📦 CONSTRUCCIÓN DE BODEGA SUBTERRÁNEA
> 
> **La papa NO se "seca" como el maíz. Necesita condiciones específicas.**
> 
> **REQUISITOS IDEALES:**
> 
> - 🌡️ Temperatura: 4-7°C (crítico)
> - 💧 Humedad: 85-90% (alta, pero no mojado)
> - 🌑 Oscuridad: 100% (la luz = papas verdes = venenosas)
> - 🌬️ Ventilación: Mínima (para evitar deshidratación)
> 
> **CONSTRUCCIÓN PRIMITIVA:**
> 
> > [!example]- 🏗️ BODEGA EXCAVADA (MÉTODO TRADICIONAL)
> > 
> > **MATERIALES:**
> > 
> > - Pala
> > - Paja o hierba seca
> > - Madera (opcional, para reforzar)
> > - Tierra
> > 
> > **CONSTRUCCIÓN:**
> > 
> > 1. **UBICACIÓN:**
> >     - Ladera de colina (drenaje natural)
> >     - Lado norte (más fresco)
> >     - Suelo que no se inunde
> > 2. **EXCAVACIÓN:**
> >     - Profundidad: 1.5-2 metros (bajo línea de helada)
> >     - Ancho: 2-3 metros
> >     - Largo: Según necesidad (3-5 metros para familia)
> >     - Techo abovedado (más estable)
> > 3. **AISLAMIENTO:**
> >     - Piso: Capa de grava (drenaje)
> >     - Paredes: Sin revestir (tierra natural mantiene humedad)
> >     - Techo: Refuerza con madera, cubre con 50-80 cm de tierra
> > 4. **VENTILACIÓN:**
> >     - Tubo de entrada (abajo, para aire fresco)
> >     - Tubo de salida (arriba, para aire caliente)
> >     - Ambos tubos con malla (anti-roedores)
> > 5. **PUERTA:**
> >     - Doble puerta (crea cámara de aire aislante)
> >     - Cierra bien (mantiene oscuridad y temperatura)
> 
> > [!example]- 🏗️ MÉTODO SIMPLE: MONTÍCULO DE TIERRA
> > 
> > Si no puedes excavar:
> > 
> > 1. Elige un lugar con buen drenaje
> > 2. Coloca papas en pila (no más de 1 m de altura)
> > 3. Cubre con 30 cm de paja
> > 4. Cubre la paja con 30-50 cm de tierra
> > 5. Forma un "techo" inclinado (para que lluvia escurra)
> > 6. Tubo de ventilación al centro
> > 
> > **Duración:** 3-5 meses (menos que bodega excavada)
> 
> **🔍 INSPECCIÓN Y MANTENIMIENTO:**
> 
> - Revisa cada 2-3 semanas
> - Elimina papas podridas inmediatamente
> - **Una papa podrida contagia a las demás**
> - Retira papas con brotes (úsalas primero)
> 
> **⏳ DURACIÓN:**
> 
> - En bodega bien construida: 6-8 meses
> - En montículo: 3-5 meses
> - **Objetivo:** Llegar hasta la próxima cosecha

> [!danger] ⚠️ PAPAS VERDES = VENENO
> 
> **SI UNA PAPA SE VUELVE VERDE:**
> 
> - Contiene **SOLANINA** (toxina)
> - **Síntomas de envenenamiento:**
>     - Náuseas, vómitos, diarrea
>     - Dolor de cabeza
>     - En casos graves: parálisis, muerte
> 
> **QUÉ HACER:**
> 
> - Si el verde es superficial: Pela grueso (5-10 mm)
> - Si está verde por dentro: **DESCARTA COMPLETAMENTE**
> - **No alimentes animales con papas verdes** (también se envenenan)

#### 🍴 Procesamiento y Conservación

> [!tip]+ 🍳 MÉTODOS DE CONSUMO
> 
> **1. COCCIÓN BÁSICA:**
> 
> - Hervida: 20-30 minutos
> - Asada en cenizas: 45-60 minutos
> - Al horno de barro: 40-50 minutos
> - **Come con piel** (contiene más nutrientes)
> 
> **2. PURÉ:**
> 
> - Hierve y machaca
> - Añade un poco del agua de cocción
> - **Sin leche/mantequilla:** Sigue siendo nutritivo
> 
> **3. PAPAS FRITAS (si tienes aceite):**
> 
> - Corta en rodajas
> - Fríe en aceite de girasol
> - **Alta densidad calórica**
> 
> **4. SOPA/GUISO:**
> 
> - Base perfecta para sopas con otros vegetales
> - Se espesa naturalmente (almidón)
> - Aprovecha el agua de cocción (nutrientes)

> [!tip]+ 🌾 CHUÑO: CONSERVACIÓN ANCESTRAL ANDINA
> 
> **¿QUÉ ES?** Papas deshidratadas que duran **AÑOS** sin refrigeración.
> 
> **PROCESO TRADICIONAL:**
> 
> > [!example]- 🏔️ MÉTODO ANDINO ORIGINAL (requiere heladas)
> > 
> > **REQUISITOS:**
> > 
> > - Noches con heladas (-5°C o menos)
> > - Días soleados
> > - Altitud alta (ideal pero no obligatorio)
> > 
> > **PROCEDIMIENTO (7-10 DÍAS):**
> > 
> > **DÍA 1-2: CONGELACIÓN NOCTURNA**
> > 
> > 1. Extiende papas pequeñas en el suelo
> > 2. Deja congelar durante la noche
> > 3. Al amanecer, las papas están congeladas sólidas
> > 
> > **DÍA 2-3: PISADO**
> > 
> > 4. Con pies descalzos, pisa las papas congeladas
> > 5. Esto rompe las células y exprime el agua
> > 6. Hazlo cuando aún están medio congeladas
> > 
> > **DÍA 3-7: SECADO DIURNO**
> > 
> > 7. Extiende las papas pisadas al sol
> > 8. Deja secar todo el día
> > 9. Por la noche, congela nuevamente
> > 10. Repite el ciclo: congela → pisa → seca
> > 
> > **DÍA 7-10: SECADO FINAL**
> > 
> > 11. Las papas están arrugadas, ligeras y duras
> > 12. Peso reducido en 75-80%
> > 13. Color: blanco-gris
> > 14. Textura: Como piedras ligeras
> > 
> > **RESULTADO:**
> > 
> > - 10 kg de papas frescas → 2-2.5 kg de chuño
> > - **Duración:** 5-20 años en lugar seco
> > - **Reconstitución:** Remoja 12-24 horas, hierve
> 
> > [!example]- 🌞 MÉTODO ADAPTADO (sin heladas intensas)
> > 
> > Si vives en clima más cálido:
> > 
> > **PAPAS DESHIDRATADAS SIMPLES:**
> > 
> > 1. Hierve las papas 15-20 minutos (medio cocidas)
> > 2. Pela y corta en rodajas finas (3-5 mm)
> > 3. Extiende en bandejas al sol
> > 4. Seca 3-5 días (deben quebrarse al doblar)
> > 5. Almacena en contenedores herméticos
> > 
> > **RESULTADO:**
> > 
> > - Duración: 1-2 años
> > - Peso reducido: 70-75%
> > - **Uso:** Remoja 30 min, hierve o fríe
> 
> **VALOR ESTRATÉGICO DEL CHUÑO:**
> 
> - Convierte alimento perecedero en imperecedero
> - Reduce peso y volumen para transporte
> - **Moneda de intercambio** en comunidades andinas
> - Comida de emergencia para viajes o inviernos duros

#### 🌱 Reproducibilidad

> [!tip]+ 🧬 GUARDANDO "SEMILLA" PARA EL PRÓXIMO AÑO
> 
> **SELECCIÓN DURANTE LA COSECHA:**
> 
> - Marca las plantas más productivas durante el crecimiento
> - Cosecha sus tubérculos por separado
> - Elige tubérculos:
>     - Tamaño mediano (como huevo de gallina)
>     - Sin daños ni enfermedades
>     - De plantas sanas y productivas
> 
> **ALMACENAMIENTO DE SEMILLA:**
> 
> - Guarda en bodega igual que papas de consumo
> - **Cantidad:** 30-40 kg por cada 100 m² que plantarás
> - Etiqueta: "SEMILLA 2026"
> 
> > [!warning] ⚠️ DEGENERACIÓN DE LA PAPA
> > 
> > **PROBLEMA:** Después de 3-5 generaciones plantando tus propias papas, la productividad baja 30-50%.
> > 
> > **CAUSA:** Acumulación de virus (transmitidos por pulgones)
> > 
> > **SOLUCIÓN:**
> > 
> > - Intercambia tubérculos semilla con comunidades vecinas cada 3-4 años
> > - Planta en rotación con otros cultivos
> > - Elimina plantas enfermas inmediatamente
> > - **Idealmente:** Busca "semilla certificada" de zonas altas (menos virus)

#### 📊 Planificación de Superficie

> [!example]+ 📐 ¿CUÁNTO NECESITAS PLANTAR?
> 
> **PRODUCTIVIDAD ESPERADA:**
> 
> - Baja: 150-200 kg por 100 m²
> - Media: 250-350 kg por 100 m²
> - Alta: 400-500 kg por 100 m²
> 
> **CONSUMO ANUAL POR PERSONA:**
> 
> - Consumo moderado (30% de calorías): 180 kg/año
> - Consumo alto (50% de calorías): 300 kg/año
> - Consumo extremo (70% de calorías): 400 kg/año
> 
> **CÁLCULO DE SUPERFICIE:**
> 
> |Personas|Kg Necesarios/Año|Superficie (productividad media)|
> |---|---|---|
> |1|200-250 kg|70-100 m²|
> |2|400-500 kg|140-200 m²|
> |4|800-1,000 kg|280-400 m²|
> |6|1,200-1,500 kg|420-600 m²|
> 
> **RECOMENDACIÓN REALISTA:**
> 
> - **100-150 m² por persona adulta**
> - Esto cubre 40-50% de calorías anuales
> - Complementa con maíz/batata (30%) y girasol (10%)
> 
> > [!tip] 💡 ESTRATEGIA: SIEMBRAS ESCALONADAS
> > 
> > No plantes todo al mismo tiempo:
> > 
> > - **Siembra 1 (primavera temprana):** 40% del área
> > - **Siembra 2 (primavera tardía):** 40% del área
> > - **Siembra 3 (verano):** 20% del área
> > 
> > **VENTAJAS:**
> > 
> > - Cosechas distribuidas en el tiempo
> > - Reduces riesgo de perder todo por plaga/clima
> > - Siempre tienes papas "nuevas" para comer

---

### 🍠 1.4 BATATA / CAMOTE (Ipomoea batatas) - LA REINA DE CLIMAS CÁLIDOS

> [!abstract] 📊 FICHA TÉCNICA NUTRICIONAL (100g cruda)
> 
> |Nutriente|Cantidad|% Necesidad Diaria|
> |---|---|---|
> |⚡ **Calorías**|**86 kcal**|2.9%|
> |💪 **Proteína**|1.6g|3%|
> |🥜 **Grasa**|0.1g|-|
> |🍞 **Carbohidratos**|**20g**|-|
> |🥕 **Vitamina A**|**14,187 UI**|284% (!)|
> |🍊 **Vitamina C**|2.4 mg|4%|
> |🥬 **Fibra**|3g|12%|

#### 🏆 Por Qué es Superior a la Papa en Ciertos Contextos

> [!success]+ ✅ VENTAJAS ESTRATÉGICAS
> 
> 1. **🔥 TOLERANCIA AL CALOR**
>     - Crece bien hasta 35-40°C
>     - La papa colapsa sobre 30°C
>     - **Perfecta para climas tropicales/subtropicales**
> 2. **💧 RESISTENCIA A LA SEQUÍA**
>     - Raíces profundas (1-2 metros)
>     - Sobrevive 2-3 semanas sin riego
>     - Ideal para regiones con lluvias irregulares
> 3. **⚡ MÁS DENSA EN CALORÍAS**
>     - 86 kcal vs 77 kcal de la papa
>     - 20g de carbohidratos vs 17g
>     - **12% más energía**
> 4. **🥕 BOMBA DE VITAMINA A**
>     - Variedades naranjas: 14,000+ UI de vitamina A
>     - **Previene ceguera nocturna** (xeroftalmia)
>     - Crítico en dietas de supervivencia pobres
>     - **Una batata mediana = 400% de necesidad diaria de Vit A**
> 5. **🌱 REPRODUCCIÓN MÁS FÁCIL**
>     - No se degenera como la papa
>     - Se reproduce por esquejes (tallos)
>     - **De 1 camote produces 10-20 plantas**
>     - Propagación infinita sin pérdida de productividad

#### 🌾 Guía de Cultivo Completa

> [!example]+ 📘 PREPARACIÓN Y SIEMBRA
> 
> **🗓️ CUÁNDO PLANTAR:**
> 
> - **Crítico:** Suelo a mínimo 18°C (mejor 21°C+)
> - Después de toda posibilidad de heladas
> - Necesita 100-150 días sin heladas
> - **Ideal:** Primavera tardía / inicio de verano
> 
> **🌱 PREPARACIÓN DEL SUELO:**
> 
> 1. Labra 20-30 cm de profundidad
> 2. La batata prefiere suelo suelto y arenoso
> 3. **No requiere suelo muy fértil** (crece en suelos pobres)
> 4. Forma camellones o lomos de 20-30 cm de altura
> 5. Distancia entre camellones: 90-100 cm
> 
> **🌿 OBTENCIÓN DE PLANTAS (ESQUEJES):**
> 
> > [!tip]- 🌱 MÉTODO 1: DE BATATA ALMACENADA
> > 
> > **SI TIENES BATATAS DEL AÑO ANTERIOR:**
> > 
> > 1. **BROTADO:**
> >     - Coloca batatas en lugar cálido (25-30°C)
> >     - En 3-4 semanas, brotan tallos (guías)
> >     - Los brotes crecen 20-30 cm
> > 2. **CORTE DE ESQUEJES:**
> >     - Corta los tallos brotados
> >     - Largo: 20-30 cm
> >     - Deja 4-6 hojas en el esqueje
> >     - **De 1 batata obtienes 10-20 esquejes**
> > 3. **ENRAIZAMIENTO (OPCIONAL):**
> >     - Coloca esquejes en agua 7-10 días
> >     - Aparecen raíces en los nudos
> >     - **O planta directamente** (más rápido)
> 
> > [!tip]- 🌱 MÉTODO 2: DE PLANTAS DEL AÑO ANTERIOR
> > 
> > Si tienes plantas creciendo:
> > 
> > 1. Corta guías (tallos) de 20-30 cm
> > 2. Usa la parte media o terminal
> > 3. Elimina hojas inferiores (deja 3-4 superiores)
> > 4. Planta directamente
> > 
> > **VENTAJA:**
> > 
> > - Propagación continua durante toda la temporada
> > - No necesitas almacenar batatas semilla
> 
> **🌱 PLANTACIÓN DE ESQUEJES:**
> 
> - Entierra 2/3 del esqueje
> - Deja solo 2-3 hojas fuera de la tierra
> - Distancia entre plantas: 30-40 cm
> - Riega inmediatamente después de plantar
> - **Tasa de éxito:** 80-95% (muy alta)

> [!example]+ 🛡️ MANTENIMIENTO
> 
> **💧 RIEGO:**
> 
> - **Primeras 2 semanas:** Mantén húmedo (esquejes están enraizando)
> - **Después:** Riega solo si no llueve por 2 semanas
> - La batata es muy tolerante a sequía
> - **Reducir riego 3-4 semanas antes de cosecha** (concentra azúcares)
> 
> **🌿 CONTROL DE MALEZAS:**
> 
> - Solo necesario las primeras 4-6 semanas
> - **Después, las guías cubren todo el suelo** = Supresión natural de malezas
> - Las guías se extienden 2-4 metros
> - **Ventaja:** Cultivo de bajo mantenimiento
> 
> **🦗 PLAGAS:**
> 
> - Menos plagas que la papa
> - **Problema ocasional:** Gusanos del suelo
> - **Control:** Rotación de cultivos
> - Las hojas pueden tener algunos insectos, pero rara vez afectan producción

#### 🌾 Cosecha

> [!example]+ ✂️ CUÁNDO Y CÓMO COSECHAR
> 
> **🔍 SEÑALES DE MADUREZ:**
> 
> - Hojas empiezan a amarillear
> - 100-150 días después de plantar (dependiendo clima)
> - **No hay prisa:** Puedes dejar en tierra hasta primera helada
> - **Cosecha antes de heladas** (se dañan a <10°C)
> 
> **✂️ MÉTODO:**
> 
> 1. Corta las guías (tallos) al nivel del suelo
> 2. Espera 1-2 días (endurece la piel)
> 3. Cava con cuidado usando pala o azada
> 4. **Las batatas se rompen fácil** = Cava con cuidado
> 5. Cava en círculo de 30-40 cm alrededor del centro
> 6. Revisa bien; algunas batatas están profundas (30-40 cm)
> 
> **🌞 POST-COSECHA:**
> 
> 1. **Curado (CRÍTICO para almacenamiento largo):**
>     - Lugar cálido: 28-32°C
>     - Humedad alta: 85-90%
>     - Duración: 7-10 días
>     - **Esto cicatriza heridas y endurece la piel**
> 2. Si no tienes lugar cálido: Seca al sol 3-4 horas
> 3. **NO laves** (la tierra protege)

#### 🥫 Almacenamiento

> [!tip]+ 📦 MÉTODOS DE ALMACENAMIENTO
> 
> **ALMACENAMIENTO FRESCO (4-6 MESES):**
> 
> **REQUISITOS:**
> 
> - 🌡️ Temperatura: 13-16°C (más cálido que papa)
> - 💧 Humedad: 85-90%
> - 🌑 Oscuridad
> - 🌬️ Buena ventilación
> 
> > [!warning] ⚠️ DIFERENCIAS CON LA PAPA
> > 
> > - La batata NO tolera temperaturas bajo 10°C
> > - Se pudre si está muy fría
> > - **No almacenes en bodega subterránea profunda** (muy fría)
> > - Mejor: Lugar fresco en la casa, sótano poco profundo
> 
> **MÉTODO SIMPLE:**
> 
> 1. Envuelve cada batata en papel periódico
> 2. Coloca en cajas de madera
> 3. Almacena en lugar fresco de la casa
> 4. Revisa mensualmente
> 5. Usa primero las que tengan daños
> 
> **DESHIDRATACIÓN (1-2 AÑOS):**
> 
> > [!example]- 🌞 BATATAS DESHIDRATADAS
> > 
> > **PROCESO:**
> > 
> > 1. Lava y pela las batatas
> > 2. Corta en rodajas de 0.5 cm
> > 3. **Opcional:** Blanquea (hierve 3-5 min) para mejor color
> > 4. Extiende en bandejas al sol
> > 5. Seca 3-5 días (hasta que se quiebren)
> > 6. Almacena en contenedores herméticos
> > 
> > **RESULTADO:**
> > 
> > - Peso reducido: 85%
> > - Duración: 1-2 años
> > - **Uso:** Rehidrata 30 min, cocina o come como chips
> > - Muy dulces (concentración de azúcares)

#### 🍴 Usos y Preparación

> [!tip]+ 🍳 FORMAS DE CONSUMO
> 
> **1. ASADA:**
> 
> - Entierra en cenizas calientes 45-60 min
> - O al horno de barro
> - **Resultado:** Sabor dulce, caramelizado
> - **Densidad calórica alta** (azúcares concentrados)
> 
> **2. HERVIDA:**
> 
> - 20-30 minutos
> - Come con piel (más nutrientes)
> - Usa el agua de cocción (contiene nutrientes)
> 
> **3. PURÉ / PAPILLA:**
> 
> - Hierve y machaca
> - Ideal para niños y ancianos
> - **Fácil de digerir**
> 
> **4. FRITA (si tienes aceite):**
> 
> - Corta en bastones
> - Fríe en aceite de girasol
> - **Muy alta densidad calórica**
> 
> **5. HOJAS COMESTIBLES:**
> 
> - **Dato poco conocido:** Las hojas jóvenes son comestibles
> - Hierve 5-10 minutos
> - Sabor similar a espinaca
> - Ricas en vitaminas y minerales
> - **Bonus:** Cosecha de hojas no afecta la producción de raíces

> [!success]+ 🥕 VALOR NUTRICIONAL ESPECIAL
> 
> **PREVENCIÓN DE CEGUERA NOCTURNA:**
> 
> En escenarios de supervivencia, la deficiencia de Vitamina A es común:
> 
> - Causa ceguera nocturna (xeroftalmia)
> - Debilita sistema inmune
> - En niños, puede causar ceguera permanente
> 
> **LA BATATA NARANJA ES LA SOLUCIÓN:**
> 
> - Una batata mediana (200g) = 28,000 UI de Vit A
> - Necesidad diaria: 5,000 UI (adulto)
> - **Una batata = 5-6 días de Vitamina A**
> - **En comunidades que adoptaron batata naranja, la ceguera infantil disminuyó 40-50%**

#### 🌱 Reproducibilidad

> [!tip]+ 🧬 PROPAGACIÓN INFINITA
> 
> **GUARDANDO "SEMILLA":**
> 
> **OPCIÓN 1: Batatas Completas**
> 
> - Selecciona las mejores: grandes, sin daños, de plantas productivas
> - Almacena separadas: "SEMILLA - NO COMER"
> - En primavera, brotan y produces esquejes
> - **1 batata → 10-20 esquejes → 10-20 plantas nuevas**
> 
> **OPCIÓN 2: Mantener Plantas Vivas**
> 
> - En climas sin heladas: Las plantas pueden vivir años
> - Cortas esquejes cuando necesitas
> - Propagación continua
> 
> **VENTAJA SOBRE LA PAPA:**
> 
> - **NO hay degeneración**
> - Puedes reproducir indefinidamente sin perder productividad
> - No necesitas intercambiar con otras comunidades

#### 📊 Planificación de Superficie

> [!example]+ 📐 ¿CUÁNTO NECESITAS PLANTAR?
> 
> **PRODUCTIVIDAD ESPERADA:**
> 
> - Baja: 100-150 kg por 100 m²
> - Media: 200-300 kg por 100 m²
> - Alta: 400-500 kg por 100 m²
> 
> **COMPARACIÓN CON PAPA:**
> 
> - Similar productividad
> - **Pero 12% más densa en calorías**
> - **Y mucho más Vitamina A**
> 
> **CÁLCULO DE SUPERFICIE:**
> 
> |Personas|Kg Necesarios/Año|Superficie (productividad media)|
> |---|---|---|
> |1|200-250 kg|70-100 m²|
> |2|400-500 kg|130-200 m²|
> |4|800-1,000 kg|260-400 m²|
> 
> **RECOMENDACIÓN REALISTA:**
> 
> - En climas cálidos: **Sustituye toda o casi toda la papa por batata**
> - **100-150 m² por persona adulta**
> - Ventaja adicional: Menos trabajo de mantenimiento que papa

> [!tip] 💡 ESTRATEGIA PARA CLIMAS MIXTOS
> 
> Si tu clima tiene inviernos fríos y veranos cálidos:
> 
> - **Papa en primavera** (tolera frío, cosecha antes del calor extremo)
> - **Batata en verano** (aprovecha el calor que mata a la papa)
> - **Resultado:** Dos cosechas de tubérculos en un año

---

### 🎃 1.5 CALABAZA DE INVIERNO (Cucurbita maxima/moschata) - LA DOBLE AMENAZA

> [!abstract] 📊 FICHA TÉCNICA NUTRICIONAL
> 
> **PULPA (100g cruda):**
> 
> |Nutriente|Cantidad|
> |---|---|
> |⚡ Calorías|34 kcal|
> |💪 Proteína|1g|
> |🥜 Grasa|0.1g|
> |🍞 Carbohidratos|8g|
> |🥕 Vitamina A|7,000 UI|
> |🍊 Vitamina C|9 mg|
> 
> **SEMILLAS (100g secas):**
> 
> |Nutriente|Cantidad|
> |---|---|
> |⚡ **Calorías**|**559 kcal**|
> |💪 **Proteína**|**30g**|
> |🥜 **Grasa**|**49g**|
> |🍞 Carbohidratos|11g|

#### 🏆 Por Qué está en el Grupo 1 (A Pesar de Pulpa Baja en Calorías)

> [!success]+ ✅ EL SECRETO: ES UN CULTIVO "2 EN 1"
> 
> **VENTAJA #1: PULPA (Almacenamiento Extremo)**
> 
> - Aunque solo tiene 34 kcal/100g...
> - Una calabaza pesa 2-10 kg
> - **Almacenamiento sin tecnología: 6-12 meses**
> - Funciona como "despensa viviente"
> 
> **VENTAJA #2: SEMILLAS (Tesoro Oculto)**
> 
> - Cada calabaza tiene 100-400 semillas
> - **Semillas = 559 kcal/100g** (igual que girasol)
> - **30g de proteína/100g** (¡más que la carne!)
> - 49g de grasa/100g
> 
> **EL CÁLCULO REAL:**
> 
> Una calabaza de 5 kg:
> 
> - Pulpa (4.5 kg): 1,530 kcal
> - Semillas (200g): **1,118 kcal**
> - **TOTAL: 2,648 kcal por calabaza**
> 
> 100 m² producen 20-30 calabazas = **50,000-80,000 kcal**

> [!success]+ ✅ MÁS VENTAJAS ESTRATÉGICAS
> 
> 1. **📦 ALMACENAMIENTO SIN ESFUERZO**
>     - No necesita bodega subterránea
>     - Solo lugar fresco y seco
>     - La cáscara dura la protege naturalmente
>     - **6-12 meses sin pudrirse**
> 2. **🌱 CULTIVO DE BAJO MANTENIMIENTO**
>     - Plantas una vez, olvidas
>     - Las guías cubren el suelo (suprimen malezas)
>     - Tolerante a sequía (raíces profundas)
>     - Pocas plagas serias
> 3. **🚜 PRODUCTIVIDAD MASIVA**
>     - Una planta produce 3-6 frutos
>     - Cada fruto: 2-10 kg
>     - **100 m² = 150-400 kg de calabaza**
> 4. **🌾 USO EFICIENTE DEL ESPACIO**
>     - Planta en los bordes del huerto
>     - Las guías se expanden sin estorbar otros cultivos
>     - **O:** Sistema "Tres Hermanas" (maíz + frijol + calabaza)

#### 🌾 Guía de Cultivo Completa

> [!example]+ 📘 PREPARACIÓN Y SIEMBRA
> 
> **🗓️ CUÁNDO PLANTAR:**
> 
> - Después de toda posibilidad de heladas
> - Suelo a mínimo 15°C (ideal 18-21°C)
> - Necesita 90-120 días sin heladas
> - **Timing crítico:** Debe madurar antes de heladas de otoño
> 
> **🌱 PREPARACIÓN DEL SUELO:**
> 
> 1. Labra el área de siembra (30-40 cm de profundidad)
> 2. La calabaza es "hambrienta" de nutrientes
> 3. Añade abundante compost o estiércol (3-5 kg/m²)
> 4. **Forma montículos** de 15-20 cm de altura, 50 cm de diámetro
> 5. Distancia entre montículos: 1.5-2 metros (las guías se expanden)
> 
> **🌱 SIEMBRA:**
> 
> - Semillas por montículo: 3-4
> - Profundidad: 2-3 cm
> - **Después de germinación:** Ralear a las 2 mejores plantas
> - Germinación: 7-10 días
> 
> **💧 RIEGO INICIAL:**
> 
> - Mantén húmedo hasta germinación
> - Después, la calabaza es muy tolerante a sequía

> [!example]+ 🛡️ MANTENIMIENTO (MÍNIMO)
> 
> **💧 RIEGO:**
> 
> - **Crítico:** Durante floración y formación de frutos
> - Si no llueve: Riega profundo 1 vez/semana
> - **Reducir riego** cuando frutos maduran (concentra azúcares)
> 
> **🌿 CONTROL DE MALEZAS:**
> 
> - Solo necesario las primeras 3-4 semanas
> - **Después:** Las hojas gigantes cubren todo = Supresión natural
> - **Ventaja:** Cultivo de muy bajo mantenimiento
> 
> **🐝 POLINIZACIÓN:**
> 
> - Calabazas necesitan polinización por insectos
> - **Si hay pocas abejas:** Poliniza manualmente
>     1. Identifica flores masculinas (tallo delgado) y femeninas (pequeño fruto en la base)
>     2. Corta flor masculina
>     3. Frota el polen en el centro de la flor femenina
>     4. Haz esto en la mañana
> 
> **🦗 PLAGAS:**
> 
> - **Barrenador de la guía:** Larva que come dentro del tallo
>     - Prevención: Cubre base del tallo con tierra
> - **Pulgones:** Ocasionales
>     - Control: Agua jabonosa
> - **General:** Las calabazas son resistentes

#### 🌾 Cosecha

> [!example]+ ✂️ CUÁNDO Y CÓMO COSECHAR
> 
> **🔍 SEÑALES DE MADUREZ:**
> 
> - Cáscara dura (no se hunde con la uña)
> - Color uniforme (naranja, verde, según variedad)
> - Tallo se seca y se vuelve marrón
> - Hojas de la planta empiezan a morir
> - Sonido "hueco" al golpear
> - 90-120 días después de siembra
> 
> **✂️ MÉTODO DE COSECHA:**
> 
> 1. **Corta con tijeras o cuchillo afilado**
> 2. **Deja 5-10 cm de tallo** (esto prolonga almacenamiento)
> 3. **NO arranques el tallo** (crea herida = pudrición)
> 4. **Maneja con cuidado** (golpes = pudrición futura)
> 5. **Cosecha antes de heladas** (se dañan a <5°C)
> 
> **🌞 CURADO (CRÍTICO):**
> 
> 6. Deja al sol 7-10 días
> 7. Voltea diariamente
> 8. **Esto endurece la cáscara** = Mejor almacenamiento
> 9. Si llueve: Lleva a lugar techado pero ventilado
> 10. **Test:** La cáscara debe ser muy dura (imposible marcar con uña)

#### 🥫 Almacenamiento (El Más Fácil de Todos)

> [!tip]+ 📦 ALMACENAMIENTO SIMPLE
> 
> **REQUISITOS MÍNIMOS:**
> 
> - 🌡️ Temperatura: 10-15°C (fresco, no frío)
> - 💧 Humedad: 50-70% (seco)
> - 🌬️ Ventilación: Buena circulación de aire
> - 🌑 Sin luz directa del sol
> 
> **MÉTODO:**
> 
> 1. Coloca en estantes de madera o piso elevado
> 2. **NO apiles** (deja espacio entre calabazas)
> 3. **NO toques el suelo de tierra** (absorbe humedad)
> 4. Revisa mensualmente
> 5. Elimina cualquiera que empiece a pudrirse
> 
> **LUGARES IDEALES:**
> 
> - Ático
> - Habitación no calefaccionada
> - Bodega superficial
> - Debajo de la cama (serio - funciona)
> 
> **⏳ DURACIÓN:**
> 
> - Variedades de cáscara muy dura: 10-12 meses
> - Variedades estándar: 6-8 meses
> - **Algunas calabazas duran hasta la próxima cosecha**
> 
> > [!success] ✅ VENTAJA ÚNICA La calabaza es el ÚNICO cultivo calórico que:
> > 
> > - Dura meses sin tecnología
> > - No necesita bodega especial
> > - No necesita procesamiento
> > - **Funciona como "conserva viviente"**

#### 🍴 Procesamiento y Usos

> [!tip]+ 🍳 USOS DE LA PULPA
> 
> **1. ASADA AL HORNO:**
> 
> - Corta en mitades
> - Retira semillas
> - Asa 45-60 minutos (en horno de barro o fogón)
> - Come directamente o haz puré
> 
> **2. SOPA/CREMA:**
> 
> - Hierve pulpa con agua
> - Tritura o machaca
> - **Muy reconfortante en invierno**
> - Se espesa naturalmente
> 
> **3. PURÉ:**
> 
> - Hierve o asa
> - Machaca
> - Mezcla con otros alimentos (papas, granos)
> - **Mejora sabor de preparaciones simples**
> 
> **4. DESHIDRATADA:**
> 
> - Corta en rodajas finas
> - Seca al sol 4-6 días
> - **Duración:** 1-2 años
> - Rehidrata para sopas
> 
> **5. SEMILLAS (Ver sección siguiente)**

> [!tip]+ 🌻 PROCESAMIENTO DE SEMILLAS (EL TESORO)
> 
> **EXTRACCIÓN Y LIMPIEZA:**
> 
> 1. Abre la calabaza
> 2. Saca las semillas con las manos
> 3. Separa de la pulpa fibrosa
> 4. Lava en agua (las semillas flotan, la pulpa se hunde)
> 5. Escurre
> 
> **SECADO:**
> 
> 6. Extiende en bandejas
> 7. Seca al sol 3-5 días
> 8. **Mueve diariamente** (evita moho)
> 9. **Test:** Deben quebrarse al doblar, no doblarse
> 
> **ALMACENAMIENTO:**
> 
> - Contenedores herméticos
> - Lugar fresco y oscuro
> - **Duración:** 1-2 años
> 
> **CONSUMO:**
> 
> > [!example]- 🍳 TOSTADO (MÉTODO PRINCIPAL)
> > 
> > 1. Calienta sartén de hierro
> > 2. Añade semillas secas (sin aceite)
> > 3. Tuesta 5-7 minutos, moviendo constantemente
> > 4. Cuando empiecen a "saltar" y oler a nuez = Listas
> > 5. **Opcional:** Añade sal al final
> > 
> > **RESULTADO:**
> > 
> > - Snack ultra-calórico
> > - 100g = 559 kcal + 30g proteína
> > - **Comparable al girasol pero más fácil de producir**
> 
> > [!tip]- 🥜 HARINA DE SEMILLAS DE CALABAZA
> > 
> > 1. Tuesta las semillas
> > 2. Muele en metate o mortero
> > 3. **Resultado:** Harina rica en proteína
> > 4. **Uso:** Mezcla con harina de maíz (mejora proteína del pan)
> > 5. Proporción: 1 parte semillas, 4 partes maíz
> 
> > [!success] 💪 VALOR NUTRICIONAL DE LAS SEMILLAS
> > 
> > **PROTEÍNA COMPLETA:**
> > 
> > - 30g de proteína/100g
> > - Contiene todos los aminoácidos esenciales
> > - **Calidad similar a la carne**
> > 
> > **MINERALES:**
> > 
> > - Zinc: 7.8 mg/100g (70% necesidad diaria)
> > - Magnesio: 550 mg/100g (138%)
> > - Hierro: 8.8 mg/100g (49%)
> > - Fósforo: 1,174 mg/100g (117%)
> > 
> > **BENEFICIOS EN SUPERVIVENCIA:**
> > 
> > - Previene anemia (hierro)
> > - Mejora sistema inmune (zinc)
> > - Salud de huesos (magnesio)
> > - **En poblaciones con dietas pobres en carne, las semillas de calabaza son CRÍTICAS**

#### 🌱 Reproducibilidad

> [!tip]+ 🧬 GUARDANDO SEMILLAS
> 
> **SELECCIÓN:**
> 
> - Marca las mejores calabazas durante el crecimiento:
>     - Primeras en madurar
>     - Más grandes
>     - Planta más vigorosa
> - Cosecha estas calabazas por separado
> 
> **EXTRACCIÓN DE SEMILLA:**
> 
> 1. Espera 2-3 meses después de cosecha (las semillas maduran más)
> 2. Abre, extrae y limpia
> 3. Seca completamente
> 4. **Guarda las semillas más grandes y gordas**
> 
> **ALMACENAMIENTO:**
> 
> - Contenedor hermético
> - Etiqueta: "SEMILLA 2026 - [VARIEDAD]"
> - Lugar fresco y oscuro
> - **Viabilidad:** 4-6 años
> 
> **CANTIDAD NECESARIA:**
> 
> - Para 100 m² (50-70 plantas): 100-150 semillas
> - Siempre guarda el doble (margen de seguridad)
> 
> > [!warning] ⚠️ CRUZAMIENTO ENTRE VARIEDADES
> > 
> > Las calabazas se cruzan fácilmente:
> > 
> > - Si plantas variedades diferentes cercanas, se cruzarán
> > - La segunda generación puede ser impredecible
> > 
> > **SOLUCIÓN:**
> > 
> > - Planta solo una variedad, O
> > - Separa variedades por 500+ metros, O
> > - Poliniza manualmente y cubre las flores

#### 📊 Planificación de Superficie

> [!example]+ 📐 ¿CUÁNTO NECESITAS PLANTAR?
> 
> **PRODUCTIVIDAD ESPERADA:**
> 
> - 3-5 plantas por cada 10 m²
> - Cada planta: 3-6 frutos
> - Cada fruto: 2-10 kg (promedio 4 kg)
> - **100 m² producen: 200-400 kg de calabaza**
> 
> **CALORÍAS TOTALES (incluyendo semillas):**
> 
> - 300 kg de calabaza = 102,000 kcal (pulpa) + 20,000 kcal (semillas)
> - **TOTAL: ~122,000 kcal por 100 m²**
> 
> **RECOMENDACIÓN REALISTA:**
> 
> - **50-100 m² de calabaza** por familia (4 personas)
> - No como cultivo calórico principal
> - Como complemento de almacenamiento largo
> - **Las semillas son el premio real**
> 
> > [!tip] 💡 ESTRATEGIA: CULTIVO DE BORDE
> > 
> > No desperdicies superficie principal en calabaza:
> > 
> > - Planta en los **bordes del huerto**
> > - Las guías se expanden hacia afuera
> > - Aprovecha cercas, muros, espacios no cultivables
> > - **O:** Sistema "Tres Hermanas" (maíz + frijol + calabaza)

---

## 🥈 GRUPO 2: FORTALEZA PROTEICA (LEGUMINOSAS)

> [!danger] 🟠 PRIORIDAD ALTA Estos cultivos deben ocupar el **15-20% de tu superficie**. Sin proteína vegetal, desarrollarás desnutrición proteica (kwashiorkor) en 3-6 meses.

> [!info]+ 🫘 ¿POR QUÉ LAS LEGUMINOSAS SON CRÍTICAS?
> 
> **PROTEÍNA VEGETAL:**
> 
> - Únicas plantas con proteína sustancial (20-26g/100g)
> - Calidad comparable a carne (contienen todos los aminoácidos esenciales)
> - **En dieta sin carne, las leguminosas son OBLIGATORIAS**
> 
> **COMPLEMENTO PERFECTO DEL MAÍZ:**
> 
> - Maíz es bajo en lisina (aminoácido esencial)
> - Leguminosas son altas en lisina
> - **Maíz + Frijol = Proteína completa**
> - Este descubrimiento alimentó civilizaciones mesoamericanas por milenios
> 
> **MEJORAN EL SUELO:**
> 
> - "Fijan" nitrógeno del aire en el suelo
> - Asociación simbiótica con bacterias Rhizobium
> - **Cultivo de leguminosas = Fertilización natural gratuita**
> - El siguiente cultivo en ese espacio produce 20-30% más
> 
> **ALMACENAMIENTO INDEFINIDO:**
> 
> - Secas correctamente, duran décadas
> - No pierden valor nutricional
> - No necesitan procesamiento especial

---

### 🫘 2.1 FRIJOL COMÚN (Phaseolus vulgaris) - EL REY DE LA PROTEÍNA

> [!abstract] 📊 FICHA TÉCNICA NUTRICIONAL (100g secos)
> 
> |Nutriente|Cantidad|% Necesidad Diaria|
> |---|---|---|
> |⚡ **Calorías**|**340 kcal**|11.3%|
> |💪 **Proteína**|**22g**|44%|
> |🥜 **Grasa**|1.5g|-|
> |🍞 **Carbohidratos**|60g|-|
> |🧲 **Hierro**|8.2 mg|46%|
> |🥬 **Fibra**|15g|60%|
> |🥬 **Folato**|394 mcg|99%|

#### 🏆 Por Qué es Insustituible

> [!success]+ ✅ VENTAJAS ESTRATÉGICAS
> 
> 1. **💪 BOMBA DE PROTEÍNA**
>     - 22g de proteína/100g
>     - 500g de frijoles secos = 110g de proteína = **Necesidad diaria doble**
>     - Calidad comparable a carne
> 2. **⚡ DENSIDAD CALÓRICA ALTA**
>     - 340 kcal/100g
>     - Similar al maíz
>     - **Aporta tanto energía como proteína**
> 3. **⏳ ALMACENAMIENTO ETERNO**
>     - Correctamente secos: **10-20 años**
>     - Pueden durar décadas si están protegidos
>     - **Son literalmente "dinero almacenado"**
> 4. **🌱 MEJORA EL SUELO**
>     - Fija 50-150 kg de nitrógeno/hectárea
>     - Después de cosechar, las raíces se descomponen = Fertilizante
>     - **Rotación maíz → frijol → maíz = Sistema sostenible**
> 5. **🧲 RICO EN HIERRO**
>     - 8.2 mg de hierro/100g
>     - **Previene anemia** (común en dietas pobres en carne)
>     - Crítico para mujeres embarazadas/lactando

#### 🌾 Guía de Cultivo Completa

> [!example]+ 📘 TIPOS DE FRIJOL Y CUÁNDO PLANTAR
> 
> **TIPOS PRINCIPALES:**
> 
> **1. FRIJOL DE MATA (ARBUSTO):**
> 
> - Planta compacta (40-60 cm altura)
> - No necesita soporte
> - Cosecha única (todas las vainas maduran juntas)
> - **Ciclo:** 60-90 días
> - **Mejor para:** Producción en masa para almacenar
> 
> **2. FRIJOL DE GUÍA (TREPADOR):**
> 
> - Planta trepadora (2-3 metros)
> - Necesita soporte (tutores, maíz en "Tres Hermanas")
> - Cosecha continua (vainas maduran escalonadas)
> - **Ciclo:** 70-100 días
> - **Mejor para:** Huertos pequeños (más producción por m²)
> 
> **🗓️ CUÁNDO PLANTAR:**
> 
> - Después de última helada (suelo >15°C)
> - **Los frijoles NO toleran heladas**
> - Pueden hacer 2 siembras:
>     - Primavera (cosecha verano)
>     - Verano (cosecha otoño antes de heladas)

> [!example]+ 🌱 PREPARACIÓN Y SIEMBRA
> 
> **PREPARACIÓN DEL SUELO:**
> 
> - Labra 20-25 cm
> - **NO añadas mucho fertilizante nitrogenado** (los frijoles producen su propio nitrógeno)
> - Puedes añadir compost o estiércol viejo
> - pH ideal: 6.0-7.0
> 
> **SIEMBRA:**
> 
> **Frijol de Mata:**
> 
> - Profundidad: 3-4 cm
> - Distancia entre plantas: 8-10 cm
> - Distancia entre hileras: 40-50 cm
> - **Densidad:** 20-25 plantas/m²
> 
> **Frijol de Guía:**
> 
> - Profundidad: 3-4 cm
> - Distancia entre plantas: 10-15 cm
> - Distancia entre hileras: 60-80 cm
> - **Instala tutores antes o inmediatamente después de siembra**
> - **Densidad:** 12-15 plantas/m²
> 
> **GERMINACIÓN:**
> 
> - 7-10 días
> - Mantén suelo húmedo (no empapado)

> [!example]+ 🛡️ MANTENIMIENTO
> 
> **💧 RIEGO:**
> 
> - **Evita riego excesivo** (causa pudrición de raíz)
> - **Crítico durante:** Floración y formación de vainas
> - Si no llueve: Riega moderadamente 1 vez/semana
> - **Reduce riego** cuando vainas maduran (para almacenamiento)
> 
> **🌿 CONTROL DE MALEZAS:**
> 
> - Importante las primeras 4-6 semanas
> - Después, las plantas cubren el suelo
> - **NO cultives profundo** (las raíces son superficiales)
> 
> **🐝 POLINIZACIÓN:**
> 
> - Los frijoles son **autopolinizantes**
> - No necesitan insectos
> - **Ventaja:** Guardar semilla es muy confiable

> [!example]+ 🐛 PLAGAS Y ENFERMEDADES
> 
> **🪲 GORGOJO DEL FRIJOL:**
> 
> - Ataca granos almacenados
> - **Prevención:** Ver sección de almacenamiento
> 
> **🍄 PUDRICIÓN DE RAÍZ:**
> 
> - Causada por exceso de agua
> - **Prevención:** Buen drenaje, no regar en exceso
> 
> **🦗 ÁFIDOS/PULGONES:**
> 
> - Ocasionales en hojas tiernas
> - **Control:** Agua jabonosa, o eliminar manualmente

#### 🌾 Cosecha

> [!example]+ ✂️ PARA ALMACENAMIENTO (FRIJOL SECO)
> 
> **🔍 SEÑALES DE MADUREZ:**
> 
> - Vainas completamente secas y marrones
> - Vainas crujen al tocar
> - Planta completamente seca
> - **Los granos deben estar duros** (no se hunden con la uña)
> - 80-100 días después de siembra
> 
> **✂️ MÉTODO TRADICIONAL:**
> 
> 1. **Arrancar plantas completas:**
>     - Arranca toda la planta (incluyendo raíz)
>     - Sacude para eliminar tierra suelta
> 2. **Secado adicional:**
>     - Cuelga en lugar ventilado y seco
>     - 2-3 semanas adicionales
>     - Protege de lluvia
> 3. **TRILLA (separar los granos):**
> 
> > [!example]- 🥾 MÉTODO 1: GOLPEO EN SACO
> > 
> > 1. Coloca plantas secas en saco de tela resistente
> > 2. Cierra el saco
> > 3. Golpea con palo o pisa con pies
> > 4. Los granos se separan de las vainas
> > 5. Tiempo: 10-15 minutos por cada 5 kg
> 
> > [!example]- 🪵 MÉTODO 2: GOLPEO EN LONA
> > 
> > 6. Extiende lona en el suelo
> > 7. Coloca plantas secas
> > 8. Golpea con palo flexible (vara, caña)
> > 9. Los granos saltan
> > 10. **Más rápido** pero más desorden
> 
> 4. **LIMPIEZA (AVENTADO):**
>     - Deja caer los granos desde altura (1-1.5 m)
>     - El viento se lleva la paja y cascarillas
>     - Hazlo en día ventoso
>     - Repite 2-3 veces hasta obtener granos limpios

> [!example]+ 🥗 PARA CONSUMO FRESCO (EJOTES/JUDÍAS VERDES)
> 
> **Si quieres consumir verde (antes de madurar):**
> 
> - Cosecha cuando vainas están tiernas (15-20 cm largo)
> - Todavía se pueden quebrar
> - 50-60 días después de siembra
> - **Come vaina completa** (hervida 10-15 min)
> 
> **NOTA:** Esto reduce producción de grano seco
> 
> - Solo haz esto con parte de la cosecha
> - La mayoría debe dejarse secar para almacenamiento

#### 🥫 Almacenamiento

> [!tip]+ 📦 ALMACENAMIENTO DE FRIJOLES SECOS
> 
> **SECADO FINAL CRÍTICO:**
> 
> 1. Extiende los granos en bandejas
> 2. Seca al sol 1-2 días adicionales
> 3. **Test de sequedad:** Muerde un grano; debe quebrarse limpiamente (no doblarse)
> 4. **Humedad ideal:** <12%
> 
> **MÉTODOS DE ALMACENAMIENTO:**
> 
> **OPCIÓN 1: CONTENEDORES HERMÉTICOS**
> 
> - Frascos de vidrio con tapa hermética
> - Ollas de barro selladas con cera
> - Botellas de vidrio
> - **Duración:** 10-20 años
> 
> **OPCIÓN 2: SACOS DE TELA**
> 
> - Sacos de algodón o yute
> - Cuelga en lugar seco y oscuro
> - **Más vulnerable a insectos**
> - **Duración:** 3-5 años
> 
> **🐛 PROTECCIÓN CONTRA GORGOJOS:**
> 
> > [!warning]- ⚠️ MÉTODOS ANTI-GORGOJO
> > 
> > **MÉTODO 1: CONGELACIÓN (si hace frío intenso):**
> > 
> > - Expone los frijoles a -18°C por 3-7 días
> > - Mata huevos y larvas
> > - Después almacena normalmente
> > 
> > **MÉTODO 2: CALOR SOLAR:**
> > 
> > - Extiende frijoles al sol intenso 2-3 días
> > - Temperatura >50°C mata larvas
> > - Mueve frecuentemente
> > 
> > **MÉTODO 3: CENIZA:**
> > 
> > - Mezcla 1 parte ceniza por 20 partes de frijoles
> > - La ceniza sofoca larvas
> > - Lava antes de cocinar
> > 
> > **MÉTODO 4: HOJAS AROMÁTICAS:**
> > 
> > - Intercala capas de frijoles con hojas de:
> >     - Eucalipto
> >     - Neem (si está disponible)
> >     - Laurel
> > - Los aceites repelen gorgojos
> > 
> > **MÉTODO 5: ACEITE VEGETAL:**
> > 
> > - Mezcla 1 cucharada de aceite por kg de frijoles
> > - Cubre los granos = Gorgojos no pueden poner huevos
> > - **Muy efectivo**
> > 
> > **INSPECCIÓN:**
> > 
> > - Revisa cada 2-3 meses
> > - Si ves gorgojos: Aplica uno de los métodos arriba inmediatamente

#### 🍴 Preparación y Consumo

> [!tip]+ 🍳 COCCIÓN BÁSICA
> 
> **REMOJO (OBLIGATORIO):**
> 
> 1. Lava los frijoles
> 2. Remoja en agua 8-12 horas (toda la noche)
> 3. **Esto reduce tiempo de cocción en 50%**
> 4. **Y mejora digestibilidad** (elimina oligosacáridos que causan gases)
> 5. Desecha el agua de remojo
> 
> **COCCIÓN:**
> 
> 6. Hierve en agua fresca (3 partes agua por 1 parte frijoles)
> 7. **Sin tapa** las primeras 10 minutos (libera sustancias indigestas)
> 8. Después, tapa y cocina a fuego lento
> 9. **Tiempo:** 1-2 horas (hasta que estén suaves)
> 10. **Añade sal solo al final** (la sal al inicio endurece los frijoles)
> 
> **CONSUMO:**
> 
> - Caldoso (sopa)
> - Refritos (machacados y fritos)
> - Puré
> - **Combina siempre con maíz/arroz** = Proteína completa

> [!success]+ 💡 COMBINACIONES ESTRATÉGICAS
> 
> **FRIJOLES + MAÍZ = MAGIA NUTRICIONAL:**
> 
> |Alimento|Lisina|Metionina|
> |---|---|---|
> |Maíz|❌ BAJO|✅ ALTO|
> |Frijoles|✅ ALTO|❌ BAJO|
> |**Maíz + Frijoles**|✅ **COMPLETO**|✅ **COMPLETO**|
> 
> **PROPORCIÓN IDEAL:**
> 
> - 2 partes maíz : 1 parte frijoles (en peso seco)
> - Ejemplo: 200g maíz + 100g frijoles = Comida completa
> 
> **ESTE DESCUBRIMIENTO:**
> 
> - Alimentó imperios mesoamericanos (Aztecas, Mayas)
> - Permite dieta vegetariana completa
> - **En escenario post-colapso sin carne, esta combinación es VITAL**

#### 🌱 Reproducibilidad

> [!tip]+ 🧬 GUARDANDO SEMILLAS
> 
> **SELECCIÓN:**
> 
> - Marca las mejores plantas durante el crecimiento:
>     - Más productivas (vainas más numerosas)
>     - Primeras en madurar
>     - Sin enfermedades
>     - Vainas más grandes y llenas
> - Deja que estas plantas sequen completamente en el campo
> 
> **COSECHA DE SEMILLA:**
> 
> - Cosecha por separado de los frijoles de consumo
> - Seca 2-3 semanas adicionales
> - **Selecciona los granos más grandes y perfectos**
> 
> **ALMACENAMIENTO:**
> 
> - Contenedor hermético
> - Etiqueta: "SEMILLA 2026 - [VARIEDAD]"
> - Lugar fresco, seco y oscuro
> - **Viabilidad:** 3-5 años (mejor usar de 1-2 años)
> 
> **CANTIDAD NECESARIA:**
> 
> - Para 100 m²: 2-3 kg de semilla
> - Siempre guarda el triple (margen de seguridad + intercambio)
> 
> > [!success] ✅ VENTAJA: AUTOPOLINIZACIÓN
> > 
> > - Los frijoles NO se cruzan entre variedades
> > - Puedes plantar varias variedades juntas
> > - La semilla guardada es 99% fiel a la planta madre
> > - **Muy confiable para reproducir**

#### 📊 Planificación de Superficie

> [!example]+ 📐 ¿CUÁNTO NECESITAS PLANTAR?
> 
> **PRODUCTIVIDAD ESPERADA:**
> 
> - Frijol de mata: 100-200 kg por 1,000 m²
> - Frijol de guía: 150-250 kg por 1,000 m²
> 
> **CONSUMO ANUAL POR PERSONA:**
> 
> - Moderado (15% de proteína de frijoles): 30-40 kg/año
> - Alto (30% de proteína de frijoles): 60-80 kg/año
> 
> **CÁLCULO DE SUPERFICIE:**
> 
> |Personas|Kg Necesarios/Año|Superficie (frijol de mata)|
> |---|---|---|
> |1|40 kg|250-400 m²|
> |2|80 kg|500-800 m²|
> |4|160 kg|1,000-1,600 m²|
> 
> **RECOMENDACIÓN REALISTA:**
> 
> - **300-400 m²** de frijoles por adulto
> - Esto cubre 50-70g de proteína diaria (toda la necesidad)
> - Complementa con semillas de girasol/calabaza para variedad

---

### 🫘 2.2 LENTEJA (Lens culinaris) - LA REINA DE LA PROTEÍNA RÁPIDA

> [!abstract] 📊 FICHA TÉCNICA NUTRICIONAL (100g secas)
> 
> |Nutriente|Cantidad|% Necesidad Diaria|
> |---|---|---|
> |⚡ **Calorías**|**352 kcal**|11.7%|
> |💪 **Proteína**|**26g**|52%|
> |🥜 **Grasa**|1g|-|
> |🍞 **Carbohidratos**|63g|-|
> |🧲 **Hierro**|7.5 mg|42%|
> |🥬 **Fibra**|11g|44%|
> |🥬 **Folato**|479 mcg|120%|

#### 🏆 Ventajas sobre el Frijol

> [!success]+ ✅ POR QUÉ INCLUIR LENTEJAS
> 
> 1. **💪 MÁS PROTEÍNA QUE EL FRIJOL**
>     - 26g vs 22g por 100g
>     - **La legumbre más rica en proteína**
> 2. **⚡ COCCIÓN MÁS RÁPIDA**
>     - No requiere remojo
>     - Cocina en 20-30 minutos (vs 1-2 horas del frijol)
>     - **Ahorro crítico de combustible**
> 3. **🌾 CICLO CORTO**
>     - 80-110 días (vs 90-100 del frijol)
>     - Permite dos cosechas en algunas zonas
> 4. **🥶 TOLERA FRÍO**
>     - Puede sembrarse en otoño (cosecha primavera)
>     - Aguanta heladas ligeras
>     - **Perfecta para climas fríos**
> 5. **🧲 HIERRO Y FOLATO EXTREMOS**
>     - Previene anemia mejor que cualquier otro cultivo
>     - Crítico para mujeres embarazadas (folato)

#### 🌾 Guía de Cultivo Completa

> [!example]+ 📘 PREPARACIÓN Y SIEMBRA
> 
> **🗓️ CUÁNDO PLANTAR:**
> 
> **SIEMBRA DE PRIMAVERA:**
> 
> - Muy temprano (4-6 semanas antes de última helada)
> - Suelo a 5-10°C (tolera frío)
> - Cosecha: Verano
> 
> **SIEMBRA DE OTOÑO (en climas templados):**
> 
> - 6-8 semanas antes de primera helada fuerte
> - Cosecha: Primavera siguiente
> - **Ventaja:** Aprovecha humedad invernal
> 
> **PREPARACIÓN DEL SUELO:**
> 
> - Labra 20 cm de profundidad
> - Suelo suelto y bien drenado
> - **pH:** 6.0-7.0
> - No requiere mucho fertilizante (fija nitrógeno)
> 
> **SIEMBRA:**
> 
> - Profundidad: 2-3 cm
> - Distancia entre plantas: 2-3 cm (muy denso)
> - Distancia entre hileras: 20-30 cm
> - **Densidad:** 80-100 plantas por m²
> - **Siembra al voleo también funciona** (método tradicional)

> [!example]+ 🛡️ MANTENIMIENTO (MÍNIMO)
> 
> **💧 RIEGO:**
> 
> - Las lentejas son **muy tolerantes a sequía**
> - Riego crítico solo durante floración
> - **Generalmente se cultivan sin riego** (solo lluvia)
> - Demasiada agua = Problemas de hongos
> 
> **🌿 CONTROL DE MALEZAS:**
> 
> - Importante las primeras 3-4 semanas
> - Las lentejas son pequeñas y crecen lento
> - **No compiten bien con malezas**
> - Después, forman cobertura densa
> 
> **🦗 PLAGAS:**
> 
> - Generalmente resistentes
> - Pulgones ocasionales
> - **Menos problemas que otros cultivos**

#### 🌾 Cosecha

> [!example]+ ✂️ CUÁNDO Y CÓMO COSECHAR
> 
> **🔍 SEÑALES DE MADUREZ:**
> 
> - Plantas amarillentas/marrones
> - Vainas secas y crujientes
> - Granos duros (no se hunden con la uña)
> - Hojas inferiores caídas
> - 80-110 días después de siembra
> 
> **✂️ MÉTODO:**
> 
> **PROBLEMA:** Las lentejas son plantas pequeñas (20-40 cm) y las vainas están cerca del suelo
> 
> **SOLUCIÓN TRADICIONAL:**
> 
> 1. **Arranca las plantas completas** (incluyendo raíz)
> 2. Sacude para eliminar tierra
> 3. Amarra en manojos pequeños
> 4. Cuelga a secar 2-3 semanas adicionales (bajo techo, ventilado)
> 
> **TRILLA:**
> 
> - Igual que frijoles: Golpea en saco o pisa
> - Las lentejas son pequeñas: **Ten cuidado de no perderlas**
> - Usa lona o tela en el piso
> 
> **LIMPIEZA:**
> 
> - Aventado (como frijoles)
> - **Más difícil** porque son muy pequeñas
> - Requiere día con viento moderado (no fuerte)

#### 🥫 Almacenamiento

> [!tip]+ 📦 IGUAL QUE FRIJOLES
> 
> - Contenedores herméticos
> - Lugar fresco, seco y oscuro
> - **Protección contra gorgojos:** Mismos métodos que frijoles
> - **Duración:** 10-20 años
> 
> **VENTAJA ADICIONAL:**
> 
> - Las lentejas son más pequeñas y densas
> - **Ocupan menos espacio** que frijoles para el mismo peso
> - 10 kg de lentejas caben en un frasco grande

#### 🍴 Preparación y Consumo

> [!tip]+ 🍳 COCCIÓN RÁPIDA (VENTAJA CRÍTICA)
> 
> **SIN REMOJO:**
> 
> 1. Lava las lentejas
> 2. Hierve en agua (2.5 partes agua por 1 parte lentejas)
> 3. **Tiempo:** 20-30 minutos
> 4. Están listas cuando están suaves
> 
> **AHORRO DE COMBUSTIBLE:**
> 
> - Frijoles: 1-2 horas de fuego
> - Lentejas: 20-30 minutos
> - **En escenario sin electricidad/gas, esto es CRÍTICO**
> - Menos madera/carbón = Más tiempo para otras tareas
> 
> **FORMAS DE CONSUMO:**
> 
> - Sopa espesa (guiso)
> - Puré
> - Mezcla con arroz/maíz
> - **Dal** (preparación india tradicional)

#### 🌱 Reproducibilidad

> [!tip]+ 🧬 GUARDANDO SEMILLAS
> 
> **Igual que frijoles:**
> 
> - Selecciona mejores plantas
> - Guarda en contenedor hermético
> - **Viabilidad:** 3-5 años
> - **Cantidad:** Para 100 m²: 3-4 kg de semilla

#### 📊 Planificación de Superficie

> [!example]+ 📐 ¿CUÁNTO NECESITAS PLANTAR?
> 
> **PRODUCTIVIDAD:**
> 
> - 80-150 kg por 1,000 m² (menor que frijoles)
> 
> **RECOMENDACIÓN:**
> 
> - **No sustituyas todos los frijoles por lentejas**
> - Planta 30-40% lentejas, 60-70% frijoles
> - **Razón:** Diversificación + ahorro de combustible para comidas diarias

---

## 🥉 GRUPO 3: ESCUDO VITAMÍNICO (PREVENCIÓN DE ENFERMEDADES)

> [!warning] 🟡 PRIORIDAD NECESARIA Estos cultivos deben ocupar el **20-30% de tu superficie**. Sin ellos, desarrollarás enfermedades por deficiencia en 3-12 meses.

> [!danger]+ ⚠️ ENFERMEDADES POR DEFICIENCIA (REALIDAD POST-COLAPSO)
> 
> Sin vitaminas y minerales, estas enfermedades aparecen:
> 
> |Deficiencia|Enfermedad|Síntomas|Tiempo hasta muerte|
> |---|---|---|---|
> |**Vitamina C**|Escorbuto|Encías sangrantes, dientes caídos, heridas no sanan|3-6 meses|
> |**Vitamina A**|Xeroftalmia|Ceguera nocturna → Ceguera permanente|6-18 meses|
> |**Hierro**|Anemia|Fatiga extrema, incapacidad de trabajar|6-12 meses|
> |**Vitamina B1**|Beriberi|Parálisis de piernas, insuficiencia cardíaca|2-4 meses|
> |**Niacina**|Pelagra|Demencia, diarrea, dermatitis, muerte|3-6 meses|
> 
> **TODAS ESTAS SE PREVIENEN CON LOS CULTIVOS CORRECTOS**

---

### 🧄 3.1 AJO (Allium sativum) - EL GUARDIÁN MEDICINAL

> [!abstract] 📊 FICHA TÉCNICA NUTRICIONAL (100g crudo)
> 
> |Nutriente|Cantidad|% Necesidad Diaria|
> |---|---|---|
> |⚡ **Calorías**|**149 kcal**|5%|
> |💪 **Proteína**|6.4g|13%|
> |🍞 **Carbohidratos**|33g|-|
> |🧲 **Manganeso**|1.7 mg|73%|
> |🦴 **Calcio**|181 mg|18%|

#### 🏆 Por Qué es Cultivo Prioritario

> [!success]+ ✅ VALOR DOBLE: ALIMENTO + MEDICINA
> 
> 1. **⚡ DENSIDAD CALÓRICA SORPRENDENTE**
>     - 149 kcal/100g
>     - Más denso que la mayoría de vegetales
>     - Se usa en pequeñas cantidades pero aporta energía
> 2. **💊 PROPIEDADES MEDICINALES (DOCUMENTADAS)**
>     - **Antibiótico natural:** Alicina combate bacterias
>     - **Antiviral:** Reduce resfriados y gripes
>     - **Antiparasitario:** Elimina parásitos intestinales
>     - **Mejora circulación:** Previene coágulos
>     - **En escenario sin antibióticos modernos, el ajo es VITAL**
> 3. **🥫 CONSERVANTE NATURAL**
>     - Permite preservar otros alimentos
>     - Encurtidos, conservas
>     - Añadido a almacenamientos = Repele insectos
> 4. **⏳ ALMACENAMIENTO LARGO**
>     - 6-12 meses colgado
>     - No necesita refrigeración
> 5. **🌱 FÁCIL DE CULTIVAR**
>     - Resistente a plagas (¡él mismo es repelente!)
>     - Pocas enfermedades
>     - Bajo mantenimiento

#### 🌾 Guía de Cultivo Completa

> [!example]+ 📘 PREPARACIÓN Y SIEMBRA
> 
> **🗓️ CUÁNDO PLANTAR:**
> 
> **SIEMBRA DE OTOÑO (MEJOR):**
> 
> - 4-6 semanas antes de primera helada fuerte
> - Octubre-Noviembre (hemisferio norte)
> - **El ajo necesita frío invernal para formar bulbos grandes**
> - Cosecha: Junio-Julio siguiente
> 
> **SIEMBRA DE PRIMAVERA (alternativa):**
> 
> - Muy temprano (así que hay algo de frío)
> - Bulbos serán más pequeños
> 
> **PREPARACIÓN DEL SUELO:**
> 
> - Labra 25-30 cm de profundidad
> - Suelo suelto, bien drenado (crítico)
> - **El ajo odia suelo empapado**
> - Añade compost
> - pH: 6.0-7.0
> 
> **SIEMBRA:**
> 
> 1. **Separa el bulbo en dientes** (no peles el diente)
> 2. **Usa solo los dientes más grandes** (externos)
> 3. Planta con la punta hacia arriba
> 4. Profundidad: 5 cm
> 5. Distancia entre dientes: 10-15 cm
> 6. Distancia entre hileras: 20-30 cm
> 7. **Densidad:** 25-30 plantas por m²

> [!example]+ 🛡️ MANTENIMIENTO
> 
> **💧 RIEGO:**
> 
> - Mantén húmedo (no empapado) durante crecimiento
> - **Crítico:** Detén riego 2-3 semanas antes de cosecha
> - Esto permite que los bulbos se curen naturalmente
> 
> **🌿 CONTROL DE MALEZAS:**
> 
> - **Muy importante** las primeras 8-10 semanas
> - El ajo crece lento y no compite bien
> - **Mulch (paja/hojas secas)** ayuda mucho
> 
> **🌸 CORTAR ESCAPOS (TALLOS FLORALES):**
> 
> - En primavera, el ajo produce un tallo floral (escapo)
> - **Córtalo cuando aparezca**
> - Esto redirige energía a formar bulbo más grande
> - **Bonus:** Los escapos son comestibles (sabor a ajo suave)
> 
> **🦗 PLAGAS:**
> 
> - Casi ninguna (el ajo repele plagas)
> - **Ventaja:** Planta ajo alrededor de otros cultivos = Protección

#### 🌾 Cosecha

> [!example]+ ✂️ CUÁNDO Y CÓMO COSECHAR
> 
> **🔍 SEÑALES DE MADUREZ:**
> 
> - Hojas inferiores (50-60%) están amarillas/secas
> - Hojas superiores todavía verdes
> - **NO esperes a que toda la planta esté seca** (el bulbo se abre y no almacena bien)
> - 8-9 meses después de siembra (otoño)
> 
> **✂️ MÉTODO:**
> 
> 1. **Deja de regar** 2-3 semanas antes
> 2. Suelo debe estar seco
> 3. **Afloja la tierra** con pala o azada
> 4. **Tira de las hojas** suavemente (no fuerces)
> 5. Sacude para eliminar tierra suelta
> 6. **NO laves** (la tierra protege)
> 
> **🌬️ CURADO (CRÍTICO PARA ALMACENAMIENTO):**
> 
> 1. **Cuelga en lugar ventilado** (bajo techo, sin lluvia)
> 2. Buena circulación de aire
> 3. Temperatura: 25-30°C (cálido)
> 4. **Duración:** 2-4 semanas
> 5. **Señal de listo:** Cuellos (parte del tallo) completamente secos
> 6. Las capas externas del bulbo están secas y papelosas

#### 🥫 Almacenamiento

> [!tip]+ 📦 MÉTODOS DE ALMACENAMIENTO
> 
> **MÉTODO 1: TRENZAS (TRADICIONAL):**
> 
> 1. Mientras el cuello aún es flexible
> 2. Trenza las hojas secas
> 3. Cuelga las trenzas
> 4. **Decorativo Y funcional**
> 
> **MÉTODO 2: RISTRAS:**
> 
> 1. Amarra 8-12 bulbos por sus cuellos
> 2. Cuelga en lugar fresco y seco
> 
> **MÉTODO 3: MALLA/RED:**
> 
> 1. Corta los tallos (deja 2-3 cm)
> 2. Guarda en bolsas de malla (circulación de aire)
> 3. Cuelga o coloca en estantes
> 
> **REQUISITOS:**
> 
> - 🌡️ Temperatura: 10-15°C
> - 💧 Humedad: 60-70% (seco)
> - 🌬️ Buena ventilación
> - 🌑 Oscuridad
> 
> **⏳ DURACIÓN:**
> 
> - Variedades de cuello duro: 8-12 meses
> - Variedades de cuello blando: 6-8 meses
> 
> > [!warning] ⚠️ INSPECCIÓN
> > 
> > - Revisa mensualmente
> > - Elimina bulbos blandos o con moho inmediatamente
> > - **Un bulbo podrido contagia a los demás**

#### 🍴 Usos Culinarios y Medicinales

> [!tip]+ 🍳 USOS ALIMENTARIOS
> 
> **CONSUMO DIARIO:**
> 
> - 1-2 dientes por persona por día
> - Añadir a guisos, sopas, salsas
> - **Mejora sabor de comidas simples** = Crítico para moral
> 
> **CONSERVANTE:**
> 
> - Añade ajo a encurtidos
> - Prolonga vida de conservas
> 
> **AJO ASADO:**
> 
> - Asa bulbos completos en cenizas
> - Sabor dulce y suave
> - Untable como mantequilla

> [!tip]+ 💊 USOS MEDICINALES (TRADICIONALES)
> 
> **PARA INFECCIONES:**
> 
> 1. Machaca 2-3 dientes
> 2. Mezcla con miel (si tienes)
> 3. Come 2-3 veces al día
> 4. **Efecto:** Antibiótico natural
> 
> **PARA RESFRIADOS:**
> 
> - Come ajo crudo
> - Inhala vapores de agua con ajo machacado
> 
> **PARA PARÁSITOS INTESTINALES:**
> 
> - Come 3-4 dientes crudos en ayunas
> - Repite por 3 días
> 
> **PARA HERIDAS (EXTERNO):**
> 
> - Machaca ajo
> - Aplica directamente en herida
> - **Arde pero desinfecta**
> - Cubre con tela limpia
> 
> > [!warning] ⚠️ PRECAUCIÓN
> > 
> > - El ajo crudo puede irritar el estómago
> > - Empieza con cantidades pequeñas
> > - Si causa dolor estomacal, consume cocido

#### 🌱 Reproducibilidad

> [!tip]+ 🧬 GUARDANDO "SEMILLA"
> 
> **SELECCIÓN:**
> 
> - Durante la cosecha, separa los bulbos más grandes
> - De las plantas más productivas
> - Sin enfermedades
> - **Guarda 10-15% de tu cosecha para replantar**
> 
> **ALMACENAMIENTO DE SEMILLA:**
> 
> - Igual que ajo de consumo
> - Etiqueta: "SEMILLA 2026"
> - Planta en otoño
> 
> **CANTIDAD NECESARIA:**
> 
> - Para 10 m²: 1-1.5 kg de bulbos (100-150 dientes)
> - Para 100 m²: 10-15 kg de bulbos
> 
> > [!success] ✅ VENTAJA: MULTIPLICACIÓN RÁPIDA
> > 
> > - De 1 diente → 1 bulbo (8-12 dientes)
> > - **Multiplicación 8-12x cada año**
> > - En 2-3 años, tienes producción abundante

#### 📊 Planificación de Superficie

> [!example]+ 📐 ¿CUÁNTO NECESITAS PLANTAR?
> 
> **PRODUCTIVIDAD:**
> 
> - 80-150 kg por 100 m² (dependiendo de tamaño de bulbos)
> 
> **CONSUMO:**
> 
> - Moderado: 1 diente/persona/día = 5-8 kg/persona/año
> - Alto (medicinal): 2-3 dientes/persona/día = 15-20 kg/persona/año
> 
> **SUPERFICIE NECESARIA:**
> 
> - Para familia de 4: **10-20 m²** (uso moderado)
> - Para familia de 4: **20-40 m²** (uso medicinal + intercambio)
> 
> **RECOMENDACIÓN:**
> 
> - **Planta más de lo que necesitas**
> - El ajo será **moneda de intercambio** valiosa
> - Otros lo querrán para medicina

---

### 🥕 3.2 ZANAHORIA (Daucus carota) - LA GUARDIANA DE LA VISTA

> [!abstract] 📊 FICHA TÉCNICA NUTRICIONAL (100g cruda)
> 
> |Nutriente|Cantidad|% Necesidad Diaria|
> |---|---|---|
> |⚡ Calorías|41 kcal|1.4%|
> |💪 Proteína|0.9g|2%|
> |🍞 Carbohidratos|10g|-|
> |🥕 **Vitamina A**|**16,706 UI**|**334%**|
> |🦴 Calcio|33 mg|3%|
> |🥬 Fibra|2.8g|11%|

#### 🏆 Por Qué es Insustituible

> [!success]+ ✅ PREVENCIÓN DE CEGUERA NOCTURNA
> 
> 1. **🥕 EXPLOSIÓN DE VITAMINA A**
>     - 16,706 UI por 100g
>     - **Una zanahoria mediana (60g) = 200% de necesidad diaria**
>     - La fuente más rica de betacaroteno
> 2. **👁️ PREVIENE XEROFTALMIA (CEGUERA)**
>     - En dietas pobres en vitamina A, aparece:
>         - Ceguera nocturna (primeros meses)
>         - Úlceras corneales (6-12 meses)
>         - Ceguera permanente (12-18 meses)
>     - **Una zanahoria diaria previene esto completamente**
> 3. **📦 ALMACENAMIENTO EXCELENTE**
>     - 4-6 meses en bodega
>     - Método simple
> 4. **🌱 CRECE EN CASI TODO CLIMA**
>     - Tolera frío
>     - Se puede sembrar primavera y otoño
> 5. **🍴 VERSÁTIL**
>     - Cruda, hervida, asada
>     - Dulce natural = Mejora moral

#### 🌾 Guía de Cultivo Completa

> [!example]+ 📘 PREPARACIÓN Y SIEMBRA
> 
> **🗓️ CUÁNDO PLANTAR:**
> 
> **SIEMBRA DE PRIMAVERA:**
> 
> - 2-4 semanas antes de última helada
> - Suelo a 7-10°C
> - Cosecha: Verano
> 
> **SIEMBRA DE OTOÑO:**
> 
> - 10-12 semanas antes de primera helada
> - Cosecha: Otoño/Invierno (puede dejarse en tierra con mulch)
> 
> **PREPARACIÓN DEL SUELO (CRÍTICO):**
> 
> - **Labra profundo:** 30-40 cm
> - **Suelo debe ser suelto, sin piedras ni terrones**
> - Las zanahorias crecen deformes si encuentran obstáculos
> - No añadas estiércol fresco (causa bifurcación)
> - Compost bien descompuesto está bien
> - pH: 6.0-7.0
> 
> **SIEMBRA:**
> 
> - **Semillas muy pequeñas** = Difíciles de manejar
> - Profundidad: 0.5-1 cm (superficial)
> - Distancia entre hileras: 20-30 cm
> - **Siembra densa** (ralear después)
> - Germ#### 🌾 Cosecha

> [!example]+ ✂️ CUÁNDO Y CÓMO COSECHAR
> 
> **🔍 SEÑALES DE MADUREZ:**
> 
> - Cáscara dura (no se hunde con la uña)
> - Color uniforme (naranja, verde, según variedad)
> - Tallo se seca y se vuelve marrón
> - Hojas de la planta empiezan a morir
> - Sonido "hueco" al golpear
> - 90-120 días después de siembra
> 
> **✂️ MÉTODO DE COSECHA:**
> 
> 1. **Corta con tijeras o cuchillo afilado**
> 2. **Deja 5-10 cm de tallo** (esto prolonga almacenamiento)
> 3. **NO arranques el tallo** (crea herida = pudrición)
> 4. **Maneja con cuidado** (golpes = pudrición futura)
> 5. **Cosecha antes de heladas** (se dañan a <5°C)
> 
> **🌞 CURADO (CRÍTICO):**
> 
> 6. Deja al sol 7-10 días
> 7. Voltea diariamente
> 8. **Esto endurece la cáscara** = Mejor almacenamiento
> 9. Si llueve: Lleva a lugar techado pero ventilado
> 10. **Test:** La cáscara debe ser muy dura (imposible marcar con uña)
#### 🌾 Cosecha y Almacenamiento

> [!example]+ ✂️ CUÁNDO Y CÓMO COSECHAR
> 
> **🔍 SEÑALES DE MADUREZ:**
> 
> - 70-120 días después de siembra (según variedad)
> - Parte superior (corona) de 2-3 cm de diámetro visible
> - **Cosecha antes de primera helada fuerte** (-5°C)
> 
> **✂️ MÉTODO:**
> 
> 1. Afloja la tierra alrededor con pala/azada
> 2. Tira de las hojas suavemente (no fuerces)
> 3. Si resiste, afloja más la tierra
> 
> **POST-COSECHA:**
> 
> 4. Corta las hojas (deja 1-2 cm)
> 5. **NO laves** (la tierra protege)
> 6. Deja secar en el campo 1-2 horas

> [!tip]+ 📦 ALMACENAMIENTO EN BODEGA
> 
> **MÉTODO TRADICIONAL:**
> 
> 7. Coloca arena húmeda en caja de madera
> 8. Capa de zanahorias (sin tocarse)
> 9. Cubre con arena húmeda
> 10. Repite capas
> 11. Última capa: 5 cm de arena
> 
> **REQUISITOS:**
> 
> - 🌡️ Temperatura: 0-4°C
> - 💧 Humedad: 95% (muy alta)
> - 🌑 Oscuridad
> 
> **⏳ DURACIÓN:** 4-6 meses
> 
> **ALTERNATIVA SIN ARENA:**
> 
> - Deja las zanahorias en la tierra
> - Cubre con paja gruesa (30-40 cm)
> - Cosecha según necesites durante el invierno
> - **Funciona en climas sin heladas extremas (<-10°C)**

---

## 📊 TABLAS COMPARATIVAS Y PLANIFICACIÓN COMPLETA

### 📈 Tabla Maestra de Todos los Cultivos

> [!note]+ 📋 COMPARACIÓN COMPLETA POR GRUPO
> 
> |Cultivo|Grupo|Kcal/100g|Prot/100g|Grasa/100g|Almac.|Prioridad|
> |---|---|---|---|---|---|---|
> |🌻 Girasol|1|584|21g|51g|2-3 años|🔴 MÁXIMA|
> |🌽 Maíz|1|365|9g|5g|5-10 años|🔴 MÁXIMA|
> |🥔 Papa|1|77|2g|0.1g|6-8 meses|🔴 MÁXIMA|
> |🍠 Batata|1|86|1.6g|0.1g|4-6 meses|🔴 MÁXIMA|
> |🎃 Calabaza|1|34*|1g|0.1g|6-12 meses|🔴 MÁXIMA|
> |🫘 Frijol|2|340|22g|1.5g|10-20 años|🟠 ALTA|
> |🫘 Lenteja|2|352|26g|1g|10-20 años|🟠 ALTA|
> |🧄 Ajo|3|149|6.4g|0.5g|8-12 meses|🟡 NECESARIA|
> |🥕 Zanahoria|3|41|0.9g|0.2g|4-6 meses|🟡 NECESARIA|
> 
> *Semillas de calabaza: 559 kcal/100g

### 🗺️ Plan de Distribución de Superficie

> [!example]+ 📐 PARA UNA FAMILIA DE 4 PERSONAS
> 
> **NECESIDADES TOTALES:**
> 
> - 4 adultos equivalentes = 12,000-14,000 kcal/día
> - 365 días = 4,380,000-5,110,000 kcal/año
> 
> **DISTRIBUCIÓN RECOMENDADA (TOTAL: 1,500-2,000 m²):**
> 
> |Área|Cultivos|m²|%|Producción Anual|Calorías|
> |---|---|---|---|---|---|
> |**ZONA 1: FUNDACIÓN**|Papa + Batata|400-500|25%|1,000-1,500 kg|770,000-1,155,000|
> ||Maíz|400-500|25%|200-400 kg|730,000-1,460,000|
> ||Girasol|200-300|12%|40-75 kg|233,600-438,000|
> ||Calabaza|100-150|7%|300-450 kg|150,000-225,000|
> |**ZONA 2: PROTEÍNA**|Frijoles|200-300|13%|30-60 kg|102,000-204,000|
> ||Lentejas|100-150|7%|15-25 kg|52,800-88,000|
> |**ZONA 3: VITAMINAS**|Ajo|20-30|2%|30-50 kg|44,700-74,500|
> ||Zanahoria|50-80|4%|100-200 kg|41,000-82,000|
> ||Otros vegetales|80-120|5%|Variable|30,000-50,000|
> |**TOTAL**||**1,550-2,130**|**100%**||**2,154,100-3,776,500**|
> 
> **ANÁLISIS:**
> 
> - Cubre 50-75% de necesidades calóricas
> - **Complementar con:**
>     - Caza/pesca (si posible)
>     - Huevos de gallinas
>     - Recolección silvestre (frutos, nueces)
>     - Intercambio con vecinos

---

## 📚 CASO PRÁCTICO COMPLETO

> [!example]+ 🏡 CASO PRÁCTICO: FAMILIA RODRÍGUEZ
> 
> ### 👨‍👩‍👧‍👦 COMPOSICIÓN FAMILIAR
> 
> - Carlos (42 años): Trabajo físico intenso = 3,500 kcal/día
> - María (38 años): Trabajo físico moderado = 2,400 kcal/día
> - Sofía (14 años): Ayuda en huerto = 2,200 kcal/día
> - Pedro (8 años): Tareas ligeras = 1,800 kcal/día
> - **TOTAL:** 9,900 kcal/día = 3,613,500 kcal/año
> 
> ### 🗺️ TERRENO DISPONIBLE
> 
> - Parcela: 2,000 m² (50m x 40m)
> - Clima: Templado con heladas invernales
> - Suelo: Franco, medianamente fértil
> - Agua: Arroyo cercano (riego manual con baldes)
> 
> ### 📅 AÑO 1: ESTABLECIMIENTO (OCTUBRE 2025 - SEPTIEMBRE 2026)
> 
> #### **OTOÑO (OCTUBRE-NOVIEMBRE 2025):**
> 
> **Siembra:**
> 
> - 🧄 **Ajo:** 25 m² (250 dientes) - Cosecha Julio 2026
> - 🥔 **Papa temprana:** 100 m² - Cosecha Marzo 2026
> 
> **Preparación:**
> 
> - Labrar 1,200 m² adicionales para primavera
> - Construir bodega subterránea (3m x 3m x 2m profundidad)
> - Recolectar estiércol y hacer compost
> 
> #### **INVIERNO (DICIEMBRE-FEBRERO):**
> 
> **Tareas:**
> 
> - Terminar bodega
> - Construir cercas simples (protección de animales)
> - Recolectar semillas por intercambio con vecinos:
>     - 🌽 Maíz criollo: 5 kg
>     - 🫘 Frijol: 3 kg
>     - 🥕 Zanahoria: 50g
>     - 🎃 Calabaza: 100 semillas
> - Fabricar herramientas básicas (azadas adicionales)
> 
> #### **PRIMAVERA TEMPRANA (MARZO):**
> 
> **Cosecha:**
> 
> - 🥔 Papa temprana: 250 kg (almacenar en bodega)
> 
> **Siembra:**
> 
> - 🥕 **Zanahoria:** 60 m² (para verano)
> - 🫘 **Frijol de mata (1ra siembra):** 150 m²
> 
> #### **PRIMAVERA TARDÍA (ABRIL-MAYO):**
> 
> **Siembra (PRINCIPAL):**
> 
> - 🥔 **Papa principal:** 300 m² (para almacenamiento invernal)
> - 🌽 **Maíz:** 400 m² (en bloques para mejor polinización)
> - 🎃 **Calabaza:** 100 m² (en bordes del maíz)
> - 🌻 **Girasol:** 250 m² (zona soleada)
> - 🫘 **Frijol de guía:** 100 m² (usando tutores)
> - 🫘 **Lenteja:** 120 m²
> 
> **Mantenimiento:**
> 
> - Regar semanalmente (160 baldes/semana, 4 viajes/día)
> - Desherbar todas las áreas sembradas
> - Aporcar papas (2 veces)
> 
> #### **VERANO (JUNIO-AGOSTO):**
> 
> **Cosechas:**
> 
> - 🧄 **Ajo (Julio):** 40 kg
>     - Separar 8 kg para semilla
>     - Curar y colgar en trenzas
> - 🥕 **Zanahoria (Julio):** 120 kg
>     - Almacenar en bodega con arena
> - 🫘 **Frijol de mata (Agosto):** 25 kg secos
>     - Separar 3 kg para semilla
> 
> **Mantenimiento:**
> 
> - Riego intensivo (sequía de verano)
> - Vigilar plagas en maíz
> - Polinizar calabazas manualmente si es necesario
> 
> #### **OTOÑO (SEPTIEMBRE):**
> 
> **Cosechas PRINCIPALES:**
> 
> - 🥔 **Papa principal:** 900 kg
>     - Curar 10 días
>     - Almacenar en bodega: 850 kg
>     - Semilla para próximo año: 50 kg
> - 🌽 **Maíz:** 280 kg grano seco
>     - Nixtamalizar y secar parte para harina
>     - Guardar 10 mazorcas para semilla
> - 🌻 **Girasol:** 55 kg semillas
>     - Separar 0.5 kg para semilla
>     - Tostar y almacenar el resto
> - 🎃 **Calabaza:** 320 kg (30-35 calabazas)
>     - Curar 10 días
>     - Almacenar en casa
>     - Extraer y secar 3 kg de semillas
> - 🫘 **Frijol de guía:** 18 kg secos
> - 🫘 **Lenteja:** 12 kg secas
> 
> **Preparar para Año 2:**
> 
> - Sembrar ajo nuevamente: 35 m² (ahora tienes semilla propia)
> - Sembrar papa temprana: 150 m² (usando semilla guardada)
> 
> ### 📊 BALANCE FINAL AÑO 1:
> 
> |Producto|Cantidad|Calorías Totales|% Necesidad Anual|
> |---|---|---|---|
> |Papa|900 kg|693,000 kcal|19%|
> |Maíz|280 kg|1,022,000 kcal|28%|
> |Girasol|55 kg|321,200 kcal|9%|
> |Calabaza (pulpa)|290 kg*|98,600 kcal|3%|
> |Calabaza (semillas)|3 kg|16,770 kcal|0.5%|
> |Frijoles|43 kg|146,200 kcal|4%|
> |Lentejas|12 kg|42,240 kcal|1%|
> |Zanahoria|120 kg|49,200 kcal|1%|
> |Ajo|32 kg|47,680 kcal|1%|
> |**TOTAL**||**2,436,890 kcal**|**67%**|
> 
> *Reservando 30 kg para semilla/otros usos
> 
> ### ✅ RESULTADOS:
> 
> **ÉXITOS:**
> 
> - ✅ Cubrieron 67% de necesidades calóricas con cultivos
> - ✅ El 33% restante lo complementaron con:
>     - 3 gallinas (huevos)
>     - Pesca semanal en arroyo
>     - Recolección de nueces silvestres
>     - Intercambio con vecinos (ajo por carne de conejo)
> - ✅ Tienen semilla para Año 2 sin depender de terceros
> - ✅ Bodega funcional = Alimentos hasta Marzo
> - ✅ Evitaron enfermedades por deficiencia
> 
> **APRENDIZAJES:**
> 
> - ⚠️ El riego manual fue agotador (4-5 horas/día en verano)
> - ⚠️ Subestimaron el trabajo de desherbar (deberían usar más mulch)
> - ⚠️ Los gorgojos atacaron 15% de los frijoles (aplicaron ceniza tarde)
> - ✅ El sistema "Tres Hermanas" funcionó muy bien en parte del maíz
> 
> ### 📈 PLAN AÑO 2:
> 
> **MEJORAS:**
> 
> - Construir sistema de riego por gravedad desde el arroyo
> - Aumentar superficie de girasol a 350 m² (necesitan más grasa)
> - Plantar batata en zona más soleada (150 m²)
> - Añadir más variedad de vegetales vitamínicos
> - Implementar rotación: Papa → Frijol → Maíz
> - Construir gallinero más grande (6 gallinas)
> 
> **OBJETIVO:**
> 
> - Alcanzar 85-90% de autosuficiencia alimentaria
> - Producir excedentes para intercambio
> - Establecer reserva de emergencia (alimentos para 6 meses extras)

---

## 🎯 CONCLUSIONES Y PRINCIPIOS CLAVE

> [!success]+ ✅ LOS 10 MANDAMIENTOS DEL HUERTO DE SUPERVIVENCIA
> 
> 1. **🌾 PRIORIZA CALORÍAS SOBRE TODO**
>     - Un huerto bonito no alimenta; un huerto calórico sí
> 2. **📦 CULTIVA SOLO LO QUE PUEDES ALMACENAR**
>     - Sin refrigeración, los cultivos perecederos son lujo
> 3. **🌻 GRASA ES VIDA**
>     - Dedica 15-20% de tu espacio a cultivos oleaginosos
> 4. **💪 PROTEÍNA ES OBLIGATORIA**
>     - Leguminosas no son opcionales, son supervivencia
> 5. **🥕 VITAMINAS PREVIENEN MUERTE**
>     - El escorbuto mata en 3-6 meses; una zanahoria diaria lo previene
> 6. **🔄 ROTA CULTIVOS**
>     - Maíz agota → Frijol restaura → Maíz produce más
> 7. **🌱 GUARDA SIEMPRE SEMILLA**
>     - Dependencia de semillas externas = Vulnerabilidad mortal
> 8. **🏗️ INFRAESTRUCTURA ANTES QUE EXPANSIÓN**
>     - Bodega > más superficie; herramientas > más cultivos
> 9. **📊 PLANIFICA EN CALORÍAS, NO EN KILOS**
>     - 100 kg de lechuga ≠ 100 kg de maíz
> 10. **🤝 COMUNIDAD ES MULTIPLICADOR**
>     - Intercambio de semillas, conocimiento y excedentes = Resiliencia colectiva

> [!quote]+ 💭 REFLEXIÓN FINAL
> 
> _"En un mundo post-colapso, tu huerto no es un hobby ni un proyecto de fin de semana. Es un sistema de soporte vital. Cada metro cuadrado debe justificar su existencia. Cada cultivo debe ganar su lugar. No cultives lo que te gusta; cultiva lo que te mantendrá vivo. Y cuando domines eso, entonces, y solo entonces, añade lo que te hace feliz."_
> 
> — Principio de Resiliencia Alimentaria

---

## 📎 ANEXOS Y RECURSOS

### 📐 Calculadora Rápida de Superficie

> [!tip]+ 🧮 FÓRMULA SIMPLE
> 
> **Para estimar superficie necesaria:**
> 
> ```
> Personas × 500 m² = Superficie mínima para 60-70% autosuficiencia
> ```
> 
> **Ejemplo:**
> 
> - 4 personas × 500 m² = 2,000 m² (0.2 hectáreas)

### 🔗 Conexiones con Otros Protocolos

> [!info]+ 📚 DOCUMENTOS RELACIONADOS
> 
> - **[[PC-0.3]]**: Cálculo de Necesidades Calóricas
> - **[[PC-0.4]]**: Construcción de Bodegas Subterráneas
> - **[[PC-0.5]]**: Métodos de Conservación sin Refrigeración
> - **[[PC-0.6]]**: Rotación de Cultivos y Manejo de Suelo
> - **[[PC-0.7]]**: Guardado y Almacenamiento de Semillas
> - **[[PC-0.8]]**: Herramientas Manuales y Mantenimiento

---

## 📝 REGISTRO DE CAMBIOS

> [!abstract]- 📅 HISTORIAL DE VERSIONES
> 
> **v2.0 - Octubre 2025**
> 
> - Expansión completa para escenario post-colapso
> - Añadidas guías paso a paso sin tecnología
> - Incluidos métodos tradicionales de almacenamiento
> - Añadido caso práctico detallado
> - Formato Obsidian con callouts interactivos
> 
> **v1.0 - Enero 2025**
> 
> - Versión original del protocolo
> - Tabla básica de densidad calórica

---

## 🆘 RECURSOS DE EMERGENCIA

> [!danger]+ 🚨 SI ESTÁS LEYENDO ESTO EN UNA EMERGENCIA REAL
> 
> **Prioridades para los primeros 30 días:**
> 
> 1. **DÍA 1-3:** Asegura agua potable y refugio
> 2. **DÍA 4-7:** Siembra papa y zanahoria (cosecha más rápida)
> 3. **DÍA 8-14:** Siembra rábanos (cosecha 25-30 días)
> 4. **DÍA 15-30:** Siembra todo lo demás según calendario
> 
> **Cultivos de emergencia (cosecha rápida):**
> 
> - 🔴 Rábano: 25-30 días
> - 🟠 Lechuga: 40-50 días
> - 🟡 Zanahoria baby: 50-60 días
> - 🟢 Papa temprana: 70-90 días
> 
> **PERO RECUERDA:** Estos son para sobrevivir los primeros meses. Los cultivos principales (maíz, frijol, girasol) son tu verdadera salvación a largo plazo.

---

**FIN DEL PROTOCOLO NTA-0.3.1 EXPANDIDO**

_Que este conocimiento te mantenga vivo, sano y libre._

## CONEXIONES
- **Protocolos Relacionados:** [[PC-0.3 Cálculo de Necesidades Calóricas y Planificación Preliminar de Superficie]] (este es el "qué plantar" para cumplir con los objetivos de ese protocolo).
- **Conceptos Padres:** [[Nutrición de Resiliencia]], [[Planificación Estratégica]].

