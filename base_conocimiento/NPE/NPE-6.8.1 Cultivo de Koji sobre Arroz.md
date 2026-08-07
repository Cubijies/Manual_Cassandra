---
id: NPE-6.8.1
titulo: Cultivo de Koji sobre Arroz
subtitulo: Producción de arroz koji (kome-koji)
tipo: NPE
capitulo: "6"
seccion: "6.8"
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-23
fecha_modificacion: 2026-02-02
prioridad: ALTA
nivel_criticidad: IMPORTANTE
complejidad: Avanzado
dificultad: Alta
nivel_riesgo: Medio
categorias:
  - Fermentación
  - Koji
  - Arroz
  - Cultivo
tags:
  - piedra-rosetta
  - koji
  - arroz
  - kome-koji
  - aspergillus
  - cultivo
  - incubacion
alias:
  - Arroz Koji
  - Kome-Koji
  - Rice Koji
  - Koji de Arroz
conexiones:
  padre:
    - "[[PC-6.8]]"
  hermanas:
    - "[[NPE-6.8.2]]"
    - "[[NPE-6.8.3]]"
    - "[[NPE-6.8.4]]"
    - "[[NPE-6.8.6]]"
  hijas: []
protocolo_padre: "[[PC-6.8]]"
prerequisitos:
  - "[[PC-6.8]]"
conceptos_relacionados:
  - "[[CON-46]]"
usado_en:
  - "[[NPE-6.8.2]]"
  - "[[NPE-6.8.3]]"
  - "[[NPE-6.8.6]]"
advertencia: |
  La incubación de koji requiere control preciso de
  temperatura (28-32°C) y humedad (80-90%). Demasiado
  calor (>40°C) mata el koji. Demasiado frío detiene
  crecimiento. Monitorear cada 8-12 horas.
contexto_aplicacion: |
  Procedimiento detallado para cultivar koji sobre
  arroz cocido al vapor. El arroz koji es base para
  miso, sake, amazake, y otros productos. Incluye
  preparación del arroz, inoculación, incubación,
  y cosecha del koji maduro.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion:
    - Costa (0-500 msnm) - Temperatura favorable
    - Sierra (2000-3500 msnm) - Requiere incubadora
    - Amazonía (200-1000 msnm) - Temperatura favorable
clima_optimo:
  temperatura: 28-32°C incubación
  humedad_relativa: 80-90%
requerimientos:
  tiempo_total: 36-48 horas incubación
  tiempo_estimado: 3-4 horas trabajo activo distribuido
  personas_requeridas: 1
  materiales_criticos:
    - Arroz (preferiblemente de grano corto)
    - Esporas de koji (tane-koji)
    - Cámara de incubación
  herramientas:
    - Vaporera
    - Bandejas de madera o acero
    - Telas de algodón húmedas
    - Termómetro
  conocimientos_previos:
    - "[[PC-6.8]]"
relevancia_supervivencia:
  justificacion: |
    El arroz koji es el "cultivo madre" de toda la
    fermentación de estilo japonés. Dominarlo abre
    la puerta a miso, sake, amazake, y marinados.
    Conocimiento fundamental.
  valor_estrategico:
    - Base de múltiples productos
    - Cultivo propagable
    - Conocimiento raro y valioso
  vida_util: "Koji fresco: 1-2 semanas refrigerado; seco: meses"
riesgos_principales:
  - Temperatura fuera de rango
  - Contaminación con otros mohos
  - Sobre-maduración (esporulación excesiva)
  - Secado prematuro
bibliografia:
  - Koji Alchemy
  - The Book of Miso
fuentes_tradicionales: Tradición japonesa milenaria de koji
bibliografia_detectada:
---
---
# NPE-6.8.1: CULTIVO DE KOJI SOBRE ARROZ

## 🌾 Protocolo Operativo Detallado para Escenarios de Recursos Limitados

---

> [!danger] 🔥 **ADVERTENCIA CRÍTICA DE SEGURIDAD - EL KOJI ES BLANCO O NO ES KOJI**
> 
> **IDENTIFICACIÓN DE KOJI SEGURO VS. PELIGROSO:**
> 
> - ✅ **BLANCO**: Correcto (*Aspergillus oryzae*)
> - ✅ **BLANCO CON MANCHAS AMARILLO-VERDOSAS CLARAS**: Aceptable (esporulación normal)
> - ❌ **NEGRO**: Peligroso (*Aspergillus niger*)
> - ❌ **VERDE BRILLANTE**: Tóxico (*Penicillium* u otros mohos)
> - ❌ **ROSA/NARANJA**: Contaminado (bacterias o levaduras salvajes)
> - ❌ **GRIS-MARRÓN**: Muerto por sobrecalentamiento
> 
> **SI VES CUALQUIER COLOR INCORRECTO: DESCARTA TODO EL LOTE SIN DUDARLO**
> 
> En un escenario sin hospitales, una intoxicación por aflatoxinas puede ser mortal.

---

> [!abstract]- ## 📋 SECCIÓN 1: OBJETIVO Y CONTEXTO
> 
> ### 1.1 ¿Qué es el Koji y Por Qué es Crítico?
> 
> El **koji** es arroz (u otro grano) colonizado por el hongo *Aspergillus oryzae*. En un escenario post-colapso, el koji representa **la llave maestra de la seguridad alimentaria fermentada**. Sin él, no hay:
> 
> - 🍶 **Sake** (bebida alcohólica nutritiva)
> - 🥫 **Miso** (proteína completa preservable por años)
> - 🧂 **Shoyu/Salsa de soja** (condimento rico en aminoácidos)
> - 🥛 **Amazake** (bebida dulce sin azúcar añadida)
> - 🍖 **Shio-koji** (ablandador y conservante de carnes)

---

> [!info]- ### 1.2 LA REGLA DE ORO DEL KOJI
> 
> ```
> KOJI EXITOSO = TEMPERATURA CORRECTA + HUMEDAD CORRECTA + AIRE SUFICIENTE
> ```
> 
> **Falla uno, falla todo.**

---

> [!success]- ### 🎯 OBJETIVO DE ESTE PROTOCOLO
> 
> Al finalizar estas instrucciones, serás capaz de:
> 
> 1. Producir 500g-2kg de koji de alta calidad sin electricidad
> 2. Diagnosticar y corregir fallos en tiempo real
> 3. Adaptar el proceso a tu clima y recursos
> 4. Mantener una cultura madre indefinidamente
> 5. Enseñar este conocimiento oralmente a otros

---

> [!abstract]- ## 📊 SECCIÓN 2: INGREDIENTES Y PROPORCIONES
> 
> ### 2.1 Tabla de Ingredientes por Escala
> 
> | COMPONENTE | LOTE PEQUEÑO (Aprendizaje) 🟢 | LOTE MEDIO (Familiar) 🟡 | LOTE GRANDE (Comunitario) 🔴 |
> |------------|-------------------------------|--------------------------|------------------------------|
> | **Arroz seco** | 500g | 2kg | 5kg |
> | **Agua para remojo** | 1.5L | 6L | 15L |
> | **Esporas (Koji-kin)** | 0.5-1g (¼ cdta) | 2-4g (1 cdta) | 5-10g (2.5 cdta) |
> | **Área de bandeja** | 30x40cm | 2 bandejas 40x60cm | 4-6 bandejas 40x60cm |
> | **Tiempo total** | 42-48h | 42-48h | 48-52h* |
> | **Rendimiento koji fresco** | ~700g | ~2.8kg | ~7kg |
> 
> *Los lotes grandes requieren más tiempo debido a la gestión térmica más compleja

---

> [!tip]- ### 💡 CONSEJO: Empieza Pequeño
> 
> Tu primer lote DEBE ser el pequeño (500g). El koji perdona pocos errores y cada error significa pérdida total del lote. Un fracaso con 500g duele menos que con 5kg.

---

> [!abstract]- ### 2.2 ESPECIFICACIONES DEL ARROZ
> 
> #### Tipo de Arroz Recomendado (de mejor a aceptable):
> 
> ```
> 1. 🥇 ARROZ BLANCO PERLADO DE GRANO CORTO
>    └─ Contenido óptimo de almidón
>    └─ Superficie ideal para colonización
>    └─ Ejemplos: Japonica, Arborio, Calrose
> 
> 2. 🥈 ARROZ BLANCO DE GRANO MEDIO
>    └─ Funciona bien
>    └─ Ejemplos: Arroz valenciano, arroz bomba
> 
> 3. 🥉 ARROZ BLANCO DE GRANO LARGO
>    └─ Funciona, pero menos ideal
>    └─ Puede quedar más seco
>    └─ Ejemplos: Jazmín, Basmati
> 
> 4. ⚠️ ARROZ INTEGRAL
>    └─ Posible pero difícil
>    └─ Requiere remojo más largo (16-24h)
>    └─ Mayor riesgo de contaminación
>    └─ Solo para koji-makers experimentados
> ```

---

> [!warning]- ### 🚫 TIPOS DE ARROZ QUE NO USAR
> 
> - ❌ Arroz precocido/instantáneo
> - ❌ Arroz rancio u oxidado (olor a cartón)
> - ❌ Arroz con insectos o contaminación visible
> - ❌ Arroz partido o dañado en más del 30%

---

> [!abstract]- ### 2.3 ESPECIFICACIONES DE LAS ESPORAS (KOJI-KIN)
> 
> #### ¿Dónde Conseguir Esporas en Escenario Post-Colapso?
> 
> **PRIORIDAD 1 - Antes del Colapso:**
> - Comprar de proveedores confiables (GEM Cultures, Homebrewer's Koji, etc.)
> - Almacenar en refrigerador: duración 1-2 años
> - Almacenar en congelador: duración 3-5+ años
> 
> **PRIORIDAD 2 - Propagación Continua:**
> - Dejar que un lote de koji madure 72h (aparece polvo amarillo-verdoso)
> - Ese polvo SON las esporas
> - Cosechar, secar completamente, almacenar en frasco hermético
> - Ratio de uso: 2-3 cucharaditas de polvo de esporas por 500g arroz
> 
> **PRIORIDAD 3 - Intercambio Comunitario:**
> - Las esporas se convierten en moneda de trueque
> - Un koji-maker exitoso puede proveer a toda una comunidad
> - Las esporas secas son livianas y transportables

---

> [!success]- ### ✅ SEÑALES DE ESPORAS VIABLES
> 
> **BUENAS:**
> - Color amarillo-verdoso claro a oliva
> - Polvo fino, seco, fluido
> - Olor afrutado/a nuez
> - Edad menor a 2 años (refrigeradas)
> 
> **MALAS:**
> - Color marrón oscuro
> - Húmedas o apelmazadas
> - Sin olor o olor rancio
> - Más de 3 años sin refrigeración

---

> [!example]- ### 🧪 TEST DE VIABILIDAD DE ESPORAS
> 
> 1. Mezcla ¼ cdta esporas + 2 cucharadas arroz cocido
> 2. Coloca en frasco pequeño a 30°C
> 3. **En 24h debe verse micelio blanco emergiendo**
> 4. Si no hay crecimiento en 36h → esporas muertas

---

> [!note]- ## 🛠️ SECCIÓN 3: EQUIPAMIENTO ESPECÍFICO
> 
> ### 3.1 Equipamiento Esencial (Obligatorio)
> 
> Este listado asume que has leído el PC-6.8 (Protocolo Maestro). Solo se detallan herramientas específicas para koji sobre arroz. Conceptos básicos de esterilización y seguridad ya están cubiertos allí.

---

> [!info]- ### 3.1.1 SISTEMA DE COCCIÓN AL VAPOR
> 
> #### ¿Por qué vapor y NO hervido?
> 
> ```
> ARROZ HERVIDO:
> └─ Granos hinchados, blandos, pegajosos
> └─ Demasiada agua = Bacterias ganan la carrera
> └─ Resultado: Masa pastosa, olor agrio
> └─ FRACASO GARANTIZADO
> 
> ARROZ AL VAPOR:
> └─ Granos firmes, separados, secos al tacto
> └─ Humedad controlada = Koji gana la carrera
> └─ Resultado: Granos cubiertos de nieve blanca
> └─ ÉXITO PROBABLE
> ```

---

> [!abstract]- ### 🟢 RECURSO ALTO: VAPORERA DE BAMBÚ TRADICIONAL
> 
> **Materiales:**
> - Vaporera de bambú de 2-3 niveles (30-40cm diámetro)
> - Wok o olla ancha como base
> - Paño de algodón para forrar
> 
> **Ventajas:**
> - ✅ Perfora el vapor uniformemente
> - ✅ El bambú absorbe condensación
> - ✅ Apilable (varios niveles simultáneos)
> - ✅ Durable por décadas
> 
> **Desventajas:**
> - ❌ Difícil de conseguir post-colapso
> - ❌ Requiere mantenimiento (limpiar moho del bambú)
> 
> **Uso:**
> 1. Llena wok con agua hasta 3cm del fondo de la vaporera
> 2. Forra vaporera con paño húmedo
> 3. Distribuye arroz remojado y escurrido (máx 5cm alto)
> 4. Tapa y cocina 45-60min
> 5. Reabastece agua si se consume

---

> [!abstract]- ### 🟡 RECURSO MEDIO: SISTEMA DE OLLA + COLADOR
> 
> **Materiales:**
> - Olla grande (8-10L mínimo)
> - Colador metálico que encaje en la olla SIN tocar el agua
> - Tapa que cierre bien
> - Paño de algodón
> 
> **Construcción:**
> 1. Coloca 5-7cm de agua en el fondo de la olla
> 2. El colador debe quedar suspendido sobre el agua
> 3. Si el colador toca agua = arroz hervido = fracaso
> 4. Usa piedras limpias o lata invertida como base si es necesario
> 
> **Ventajas:**
> - ✅ Materiales comunes
> - ✅ Fácil de improvisar
> - ✅ Sin inversión especial
> 
> **Desventajas:**
> - ❌ Vapor menos uniforme
> - ❌ Requiere monitoreo (agua puede evaporarse)
> - ❌ Menor capacidad

---

> [!abstract]- ### 🔴 RECURSO BAJO: VAPORERA DE CAMPO IMPROVISADA
> 
> **Materiales:**
> - Olla grande o caldero
> - Piedras planas limpias o ladrillos
> - Plato metálico o bandeja
> - Paño de tela
> - Tapa (puede ser bandeja metálica)
> 
> **Construcción:**
> ```
>         [TAPA/BANDEJA]
>               ↓
>     ===================
>     | [PAÑO + ARROZ]  |
>     |   [PLATO]       | ← Suspendido sobre vapor
>     |  /-\  /-\  /-\  | ← Piedras como soporte
>     | AGUA AGUA AGUA  |
>     ===================
>          [FUEGO]
> ```
> 
> **Procedimiento:**
> 1. Coloca piedras en el fondo de la olla
> 2. Añade agua hasta cubrir ⅓ de las piedras
> 3. Coloca plato sobre las piedras (debe quedar estable)
> 4. Forra plato con paño húmedo
> 5. Distribuye arroz sobre el paño
> 6. Cubre con tapa o bandeja invertida
> 7. Cocina a fuego medio 60-90min
> 8. **CRUCIAL**: Revisa agua cada 15-20min, reabastece si es necesario
> 
> **Ventajas:**
> - ✅ Cero inversión
> - ✅ Materiales del entorno
> - ✅ Escalable (usa caldero más grande)
> 
> **Desventajas:**
> - ❌ Requiere atención constante
> - ❌ Vapor desigual (los bordes cocinan menos)
> - ❌ Mayor riesgo de que el arroz se humedezca demasiado

---

> [!tip]- ### 💡 TRUCO DE SUPERVIVENCIA PARA VAPORERA DE CAMPO
> 
> Coloca hojas de plátano, col o acelga entre el paño y el arroz. Ayudan a distribuir el vapor y añaden aroma sutil.

---

> [!abstract]- ### 3.2 SISTEMA DE INCUBACIÓN (EL CORAZÓN DEL KOJI)
> 
> El koji necesita **48 horas ininterrumpidas a 30-35°C con 80-90% humedad**. En un escenario sin electricidad, esto es el mayor desafío.

---

> [!danger]- ### ⚠️ SIN INCUBADORA = SIN KOJI
> 
> No intentes hacer koji si no puedes garantizar temperatura estable. Una caída por debajo de 25°C por más de 6 horas matará el proceso. Una subida por encima de 42°C por más de 2 horas también.
> 
> **Inversión de tiempo de incubadora > Inversión de tiempo de koji**

---

> [!abstract]- ### 🟢 ESCENARIO CON ELECTRICIDAD INTERMITENTE
> 
> #### Opción A: Horno con Luz Piloto
> 
> **Materiales:**
> - Horno de cocina
> - Termómetro (esencial)
> - Recipiente con agua
> - Toallas
> 
> **Procedimiento:**
> 1. Enciende solo la luz interior del horno (NO la resistencia)
> 2. Muchos hornos alcanzan 30-35°C solo con la luz
> 3. Coloca termómetro para verificar
> 4. Coloca bandeja con agua caliente en el fondo (humedad)
> 5. Apoya bandejas de koji sobre la rejilla superior
> 6. Deja puerta ligeramente entreabierta (1-2cm) para oxígeno
> 7. Renueva agua caliente cada 8-12h
> 
> **Ventajas:**
> - ✅ Temperatura muy estable
> - ✅ Espacio amplio
> - ✅ Protegido de contaminantes
> 
> **Desventajas:**
> - ❌ Horno no disponible para cocinar
> - ❌ Depende de electricidad
> - ❌ Si la luz se apaga, temperatura cae

---

> [!abstract]- ### OPCIÓN B: NEVERA DE POLIESTIRENO + BOTELLAS DE AGUA CALIENTE
> 
> **Materiales:**
> - Nevera/caja de poliestireno grande
> - 4-6 botellas de vidrio o plástico (1-2L)
> - Termómetro
> - Toallas viejas
> - Recipiente pequeño con agua
> 
> **Construcción:**
> ```
> [TAPA DE NEVERA]
> =================================
> | [Toalla cubriendo bandeja]  |
> |                               |
> | [BANDEJA DE KOJI]             | ← Suspendida sobre botellas
> |                               |
> | [Recipiente agua] [Botella]  |
> | [Botella]  [Termómetro]      | ← Botellas de agua caliente
> | [Botella]        [Botella]   |
> =================================
> ```
> 
> **Procedimiento:**
> 1. Llena botellas con agua muy caliente (70-80°C)
> 2. Cierra bien y colócalas en el fondo de la nevera
> 3. Coloca toalla sobre las botellas
> 4. Apoya bandeja de koji sobre la toalla
> 5. Coloca recipiente pequeño con agua para humedad
> 6. Cierra nevera
> 7. **CRUCIAL**: Monitorea temperatura cada 4-6h
> 8. Reemplaza agua de botellas cuando temperatura baje de 28°C
> 
> **Ventajas:**
> - ✅ Cero electricidad
> - ✅ Portátil
> - ✅ Barato
> 
> **Desventajas:**
> - ❌ Requiere atención frecuente
> - ❌ Temperatura fluctúa
> - ❌ Espacio limitado

---

> [!tip]- ### 💡 TRUCO DEL MAESTRO: SISTEMA DE ROTACIÓN DE BOTELLAS
> 
> Usa 2 juegos de botellas. Mientras uno está en la nevera, el otro se calienta al fuego. Rotación cada 6h = temperatura más estable.

---

> [!abstract]- ### 🟡 ESCENARIO SIN ELECTRICIDAD - CLIMA CÁLIDO
> 
> #### Opción: Incubadora Solar Pasiva
> 
> **Materiales:**
> - Caja de madera o cartón grueso
> - Papel aluminio o metal reflectivo
> - Vidrio o plástico transparente
> - Material aislante (paja, papel, ropa vieja)
> - Termómetro
> - Botellas de agua (pintadas de negro)
> 
> **Construcción:**
> ```
>          [VIDRIO/PLÁSTICO]
>               ↓
>     ┌─────────────────────┐
>     │ [Aire caliente]     │
>     │  [KOJI EN BANDEJA]  │
>     │ ..................  │ ← Aislante (paja/papel)
>     │ [Botellas negras]   │ ← Acumulan calor
>     └─────────────────────┘
>          ↑         ↑
>     [Aluminio] [Aluminio]  ← Reflejan luz
> ```
> 
> **Procedimiento:**
> 1. Forra interior de la caja con aluminio (refleja calor)
> 2. Coloca capa de aislante en fondo y paredes
> 3. Llena botellas negras con agua, colócalas en el fondo
> 4. Durante el día, expón la caja al sol directo
> 5. El vidrio crea efecto invernadero
> 6. Las botellas acumulan calor para la noche
> 7. **CRUCIAL**: Monitorea temperatura - puede superar 45°C en verano
> 8. Si hace demasiado calor: sombrea parcialmente o abre la tapa
> 
> **Ventajas:**
> - ✅ Cero energía externa
> - ✅ Materiales reciclados
> - ✅ Funciona en climas tropicales/subtropicales
> 
> **Desventajas:**
> - ❌ Solo funciona en días soleados
> - ❌ Difícil control de temperatura
> - ❌ Noches frías son problemáticas
> - ❌ Requiere monitoreo intensivo

---

> [!tip]- ### 💡 MEJORA AVANZADA PARA INCUBADORA SOLAR
> 
> Combina con botellas de agua caliente para la noche. Durante el día, las botellas se calientan al sol. Al atardecer, están a 40-50°C y mantienen temperatura nocturna.

---

> [!abstract]- ### 🔴 ESCENARIO SIN ELECTRICIDAD - CLIMA FRÍO
> 
> #### Opción A: Incubadora de Estiércol/Compost (Histórica)
> 
> ⚠️ **MÉTODO AVANZADO - Solo para koji-makers experimentados**
> 
> **Principio:**
> La fermentación de estiércol fresco genera calor (50-70°C). Podemos usar ese calor como fuente térmica.
> 
> **Materiales:**
> - Estiércol fresco de caballo/vaca (20-30kg)
> - Paja o material marrón (10kg)
> - Caja de madera resistente
> - Bandeja metálica
> - Termómetro de compost (largo)
> 
> **Construcción:**
> ```
>     [Tierra/Paja suelta] ← Aislante superior
>          ↓
>     ┌──────────────────┐
>     │ [BANDEJA KOJI]   │ ← Suspendida
>     │ ················ │ ← Barrera (tabla de madera)
>     │                  │
>     │ [ESTIÉRCOL       │ ← Generando calor 50-70°C
>     │  FERMENTANDO]    │
>     └──────────────────┘
> ```
> 
> **Procedimiento:**
> 1. Mezcla estiércol fresco + paja (proporción 2:1)
> 2. Humedece hasta que escurra algunas gotas al apretar
> 3. Coloca mezcla en caja o montón
> 4. **Espera 48h** - La temperatura subirá a 50-70°C
> 5. Cuando la temperatura comience a bajar (a ~40°C), coloca tabla de madera encima
> 6. Sobre la tabla, coloca bandeja de koji
> 7. Cubre todo con paja para aislar
> 8. Monitorea temperatura del koji cada 4h
> 9. Ajusta aislante superior para controlar temperatura
> 
> **Ventajas:**
> - ✅ Funciona en invierno sin energía
> - ✅ Calor constante por 5-7 días
> - ✅ Método usado históricamente en Japón rural
> 
> **Desventajas:**
> - ❌ Requiere acceso a estiércol fresco
> - ❌ Mayor riesgo de contaminación (aislar BIEN)
> - ❌ Difícil control fino de temperatura
> - ❌ Olor intenso

---

> [!danger]- ### ⚠️ PRECAUCIONES CRÍTICAS PARA INCUBADORA DE ESTIÉRCOL
> 
> - La bandeja de koji NUNCA debe tocar el estiércol
> - Sella bien la bandeja de koji (tapa + paño)
> - Monitorea temperatura obsesivamente
> - Primera vez: haz prueba sin koji, solo con arroz cocido

---

> [!abstract]- ### OPCIÓN B: INCUBADORA DE CALOR CORPORAL (EMERGENCIA)
> 
> **Solo para lotes muy pequeños (100-200g)**
> 
> **Materiales:**
> - Frasco de vidrio pequeño (500ml)
> - Botella de agua caliente
> - Saco de dormir o manta gruesa
> - Termómetro
> 
> **Procedimiento:**
> 1. Coloca koji en frasco bien cerrado
> 2. Envuelve frasco con toalla
> 3. Coloca junto a botella de agua caliente
> 4. Introduce todo en saco de dormir
> 5. Duerme con el saco (tu calor corporal mantiene temperatura)
> 6. Renueva agua caliente cada 8h
> 
> **Ventajas:**
> - ✅ Cero recursos externos
> - ✅ Temperatura relativamente estable (32-35°C)
> 
> **Desventajas:**
> - ❌ Solo cantidades minúsculas
> - ❌ Incómodo
> - ❌ Difícil monitorear sin perturbar

---

> [!abstract]- ### 3.3 BANDEJAS DE INCUBACIÓN
> 
> **REGLA DE ORO DE LAS BANDEJAS:**
> 
> **ANCHO > PROFUNDO**
> 
> Una capa de arroz de 2-3cm en bandeja amplia > Una capa de 10cm en recipiente estrecho
> 
> **Razón:** El koji necesita oxígeno. Una capa gruesa se asfixia y sobrecalienta en el centro.

---

> [!abstract]- ### ESPECIFICACIONES IDEALES DE BANDEJAS
> 
> | CARACTERÍSTICA | IDEAL | ACEPTABLE | EVITAR |
> |----------------|-------|-----------|--------|
> | **Material** | Madera de cedro sin tratar | Acero inoxidable, vidrio | Plástico (retiene humedad), aluminio (reacciona con ácidos) |
> | **Profundidad** | 5-7cm | 8-10cm | >10cm |
> | **Superficie** | 30x40cm para 500g arroz | 25x35cm | <20x30cm (demasiado profundo) |
> | **Perforaciones** | Pequeños agujeros para drenaje | Sin agujeros pero forrado con paño | Herméticas |

---

> [!info]- ### OPCIONES DE BANDEJAS POR RECURSOS
> 
> - 🟢 **ALTO**: Bandejas de madera de cedro tradicionales (se pueden encargar a carpintero)
> - 🟡 **MEDIO**: Bandejas de hornear metálicas forradas con paño de algodón
> - 🔴 **BAJO**: Cajas de cartón forradas con bolsa de tela + papel absorbente

---

> [!abstract]- ### 3.4 PAÑOS Y TELAS
> 
> **Función:**
> 1. Cubrir el koji durante incubación (retener humedad, permitir aire)
> 2. Forrar vaporeras
> 3. Filtrar esporas al inocular
> 
> **Especificaciones:**
> 
> | USO | TIPO DE TELA | PREPARACIÓN |
> |-----|--------------|-------------|
> | **Cubrir koji** | Algodón fino o lino | Hervir 10min, escurrir, usar húmedo |
> | **Forrar vaporera** | Manta de cielo, muselina | Hervir, usar húmedo |
> | **Filtrar esporas** | Tela de queso, tul fino | Lavar bien, secar completamente |

---

> [!warning]- ### 🚫 TELAS QUE NO USAR
> 
> - ❌ Telas sintéticas (no respiran, acumulan estática)
> - ❌ Toallas de rizo (demasiado gruesas)
> - ❌ Telas con residuos de detergente/suavizante
> - ❌ Telas coloreadas (pueden soltar tinte)

---

> [!info]- ### MANTENIMIENTO DE PAÑOS
> 
> 1. Después de cada uso: Hervir 10min en agua limpia
> 2. Secar completamente al sol
> 3. Guardar en recipiente cerrado y limpio
> 4. Inspeccionar antes de usar (sin moho ni olores)

---
> [!abstract]- ## ⏱️ SECCIÓN 4: PROCEDIMIENTO PASO A PASO
> 
> ### 4.1 Línea de Tiempo Visual
> 
> ```
> DÍA 1                    DÍA 2                    DÍA 3
> ──────────────────────────────────────────────────────
> 20:00  REMOJO
>    ↓
> 08:00  ESCURRIDO (1h)
>    ↓
> 09:00  COCCIÓN VAPOR (45-60min)
>    ↓
> 10:00  ENFRIAMIENTO (30-45min)
>    ↓
> 10:45  INOCULACIÓN (15min)
>    ↓
> 11:00  INCUBACIÓN INICIO
>    ↓                    ↓
>               11:00  PRIMERA MEZCLA
>                 ↓
>               15:00  MONITOREO
>                 ↓
>               19:00  MONITOREO
>                 ↓
>               23:00  MONITOREO CRÍTICO
>                         ↓
>                       03:00  MONITOREO CRÍTICO
>                         ↓
>                       07:00  MONITOREO
>                         ↓
>                       11:00  COSECHA (42-48h total)
> ```

---

> [!note]- ## 📋 FASE 1: PREPARACIÓN DEL ARROZ (HORAS 0-12)
> 
> ### PASO 1.1 - Lavado (Hora 0 - 20:00 noche anterior)
> 
> **Objetivo:** Eliminar almidón superficial y polvo

---

> [!abstract]- ### 📖 PROCEDIMIENTO DETALLADO DE LAVADO
> 
> **Materiales:**
> - Arroz seco medido (500g para lote pequeño)
> - Bowl grande (mínimo 3L)
> - Agua fría limpia (3-4L)
> - Colador
> 
> **Procedimiento:**
> 
> 1. **Medida:** Pesa exactamente el arroz seco
> 
> ```
> 500g arroz seco = ~700g koji fresco final
> ```
> 
> 2. **Primer Enjuague (Rápido):**
>    - Coloca arroz en bowl
>    - Cubre completamente con agua fría
>    - Agita vigorosamente con las manos 10 segundos
>    - **ESCURRE INMEDIATAMENTE** (esta agua es la más turbia)
>    - ⏱️ Todo esto debe tomar <30 segundos
> 
> 3. **Lavados Subsecuentes (2-4 veces):**
>    - Cubre arroz con agua fresca
>    - Frota granos entre las palmas (movimiento circular suave)
>    - El agua debe verse turbia-blanca
>    - Escurre
>    - Repite hasta que el agua salga **casi** transparente
>    - No es necesario que esté cristalina, solo que no sea lechosa
> 
> 4. **Escurrido Pre-Remojo:**
>    - Coloca arroz en colador
>    - Deja escurrir 2-3 minutos
>    - Pequeños golpecitos al colador para que caiga agua atrapada

---

> [!tip]- ### 💡 ¿POR QUÉ TAN RÁPIDO EL PRIMER ENJUAGUE?
> 
> El arroz seco absorbe agua MUY rápido en los primeros segundos. Si dejas el agua turbia con almidón, el arroz lo reabsorbe, resultando en granos pegajosos.

---

> [!success]- ### ✅ SEÑALES DE ÉXITO EN EL LAVADO
> 
> - Agua de lavado final apenas turbia
> - Granos separados, no pegajosos
> - Tiempo total <5 minutos

---

> [!abstract]- ### PASO 1.2 - REMOJO (HORAS 1-12 - 20:00 A 08:00)
> 
> **Objetivo:** Hidratar el grano uniformemente para cocción al vapor efectiva
> 
> **Procedimiento Simple:**
> 
> 1. Coloca arroz lavado en bowl limpio
> 2. Cubre con agua fría (3cm sobre el nivel del arroz)
> 3. Cubre el bowl con paño limpio
> 4. Deja en lugar fresco (15-20°C ideal)
> 5. **Duración: 8-12 horas**

---

> [!info]- ### ⏱️ TIEMPOS DE REMOJO POR TIPO DE ARROZ
> 
> | TIPO | TIEMPO MÍNIMO | TIEMPO ÓPTIMO | TIEMPO MÁXIMO |
> |------|---------------|---------------|---------------|
> | Grano corto blanco | 6h | 8-10h | 14h |
> | Grano medio blanco | 8h | 10-12h | 16h |
> | Grano largo blanco | 6h | 8h | 12h |
> | Integral | 16h | 20-24h | 30h |
> 
> **Temperatura ambiente afecta:** En clima cálido (>25°C), usa el tiempo mínimo. En clima frío (<15°C), usa el tiempo máximo.

---

> [!example]- ### 🔬 TEST DE REMOJO ADECUADO - MÉTODO DEL MORDISCO
> 
> 1. Saca un grano de arroz del remojo
> 2. Pártelo con la uña o muérdelo
> 3. **Debería romperse limpiamente sin zona opaca en el centro**
> 
> ```
> INSUFICIENTE:          CORRECTO:           EXCESO:
>      ○                    ●                 ○ ○
>     /■\                  /  \              /···\
>    ↑                    ↑                 ↑
> Centro opaco     Todo translúcido    Comenzando a
>  (almidón seco)                      desintegrarse
> ```
> 
> **SI insuficiente:** Remoja 2-3h más  
> **SI exceso:** Cocina inmediatamente (el arroz puede empezar a fermentar)

---

> [!warning]- ### ⚠️ ADVERTENCIAS DE REMOJO
> 
> 1. **Agua turbia después de 12h** = Comenzó fermentación bacteriana
>    - Aún usable si no huele agrio
>    - Lava nuevamente antes de cocinar
> 
> 2. **Olor agrio** = Contaminación activa
>    - Descarta el lote
>    - Lava muy bien el recipiente
> 
> 3. **Clima muy cálido (>30°C)** = Riesgo de fermentación
>    - Remoja en lugar más fresco
>    - O reduce tiempo a 6h y compensa con cocción más larga

---

> [!note]- ## 📋 FASE 2: ESCURRIDO Y COCCIÓN AL VAPOR (HORAS 12-14)
> 
> ### PASO 2.1 - Escurrido Post-Remojo (Hora 12 - 08:00 mañana)
> 
> **Objetivo:** Eliminar agua superficial antes de cocción

---

> [!danger]- ### 🚨 ERROR COMÚN #1: SALTARSE EL ESCURRIDO
> 
> **Arroz directamente del remojo al vapor = DESASTRE**
> 
> El agua superficial adicional convertirá el arroz en papilla. El koji necesita granos firmes y separados.
> 
> **REGLA ABSOLUTA: Mínimo 1 hora de escurrido, idealmente 2 horas**

---

> [!abstract]- ### PROCEDIMIENTO DE ESCURRIDO
> 
> 1. **Escurrido Básico (minuto 0-5):**
>    - Vierte arroz remojado en colador grande
>    - Agita el colador suavemente (10-15 veces)
>    - Deja reposar sobre un bowl para captar agua
> 
> 2. **Escurrido Profundo (minuto 5-60):**
>    - Cada 15 minutos, agita suavemente el colador
>    - **NO presiones el arroz** (romperías los granos)
>    - El flujo de agua debe cesar casi completamente
> 
> 3. **Test de Listo para Cocción (después de 60min):**
> 
> ```
> Toma un puñado de arroz y apriétalo suavemente:
> 
> ✅ CORRECTO: Se compacta pero NO gotea agua
> ✅ Al aflojar la mano, los granos se separan fácilmente
> ❌ INCORRECTO: Gotea agua = escurre 30min más
> ❌ INCORRECTO: Granos pegajosos = sobre-remojado
> ```

---

> [!info]- ### 📊 TABLA DE PÉRDIDA DE AGUA EN ESCURRIDO
> 
> | TIEMPO ESCURRIDO | PESO ARROZ (base 500g seco) | AGUA SUPERFICIAL | ESTADO |
> |------------------|----------------------------|------------------|--------|
> | 0min (recién sacado) | ~850g | ~150g | 💧 Goteando |
> | 15min | ~780g | ~80g | 💧 Húmedo |
> | 30min | ~740g | ~40g | 💦 Semi-húmedo |
> | 60min | ~720g | ~20g | ✅ Listo |
> | 120min | ~710g | ~10g | ✅ Óptimo |
> 
> **Peso ideal pre-cocción:** 700-720g (para 500g arroz seco inicial)

---

> [!abstract]- ### PASO 2.2 - COCCIÓN AL VAPOR (HORA 13 - 09:00 MAÑANA)
> 
> **Objetivo:** Gelatinizar el almidón sin saturar de agua

---

> [!success]- ### 🎯 RESULTADO PERFECTO - GRANO COCIDO IDEAL PARA KOJI
> 
> - **Exterior:** Suave pero NO pegajoso
> - **Interior:** Firme con ligera resistencia al morder
> - **Textura:** Al frotar entre dedos se aplasta pero mantiene forma
> - **Humedad:** Se siente seco al tacto (no húmedo ni grasoso)
> 
> **Los japoneses lo llaman: "Sotogawa yawaraka, naka wa katai" (外側柔らか、中は硬い)**  
> *"Suave por fuera, duro por dentro"*

---

> [!abstract]- ### 🔥 MÉTODO 1: VAPORERA DE BAMBÚ (RECOMENDADO)
> 
> **Preparación:**
> 
> 1. **Preparar vaporera (minuto 0):**
>    - Llena wok/olla con agua (5-7cm profundidad)
>    - Coloca vaporera encima (el agua NO debe tocar el fondo de la vaporera)
>    - Hierve el agua a fuego alto
> 
> 2. **Forrar vaporera (minuto 5):**
>    - Mientras hierve, humedece paño de algodón limpio
>    - Escurre bien el paño (sin gotear)
>    - Forra el fondo y paredes de la vaporera
>    - Los bordes del paño deben colgar fuera
> 
> 3. **Cargar arroz (minuto 8):**
>    - Distribuye arroz escurrido sobre el paño
>    - **Altura máxima: 5cm** (capas gruesas no cocinan uniformemente)
>    - Deja un borde de 2-3cm sin arroz (permite circulación de vapor)
>    - Cubre arroz con las esquinas del paño (envuelto pero no apretado)
> 
> 4. **Cocción (minuto 10-55):**
>    - Coloca vaporera sobre agua hirviendo
>    - Tapa bien
>    - **Mantén ebullición constante** (no a borbotones violentos, pero con vapor constante)
>    - ⏱️ **Tiempo base: 45 minutos**

---

> [!info]- ### MONITOREO DURANTE COCCIÓN AL VAPOR
> 
> | MINUTO | ACCIÓN | OBSERVACIÓN |
> |--------|--------|-------------|
> | 10 | Revisar vapor | Debe salir vapor por los bordes de la tapa |
> | 15 | Revisar agua | Añadir agua hirviendo si nivel bajó |
> | 30 | Test de mitad | Sacar 1 grano y probarlo (debe estar 70% cocido) |
> | 35 | Revisar agua | Añadir agua hirviendo si es necesario |
> | 45 | **TEST FINAL** | Ver procedimiento abajo |

---

> [!example]- ### TEST DE COCCIÓN COMPLETA (MINUTO 45)
> 
> ```
> a) VISUAL:
>    ✅ Granos translúcidos (no opacos)
>    ✅ Sin centro blanco visible
>    ❌ Si aún hay puntos blancos → +10min
> 
> b) TÁCTIL:
>    ✅ Toma 1 grano entre dedos
>    ✅ Aplasta suavemente
>    ✅ Debe ceder pero mantener algo de estructura
>    ❌ Si es duro como piedra → +10min
>    ❌ Si es papilla → SOBRECOCIDO (aún usable pero no ideal)
> 
> c) MORDISCO:
>    ✅ Muerde un grano
>    ✅ Debe haber ligera resistencia inicial
>    ✅ NO debe haber centro crujiente/duro
>    ❌ Si cruje al morder → +10min
> ```
> 
> **Finalización:**
> - Apaga fuego
> - Deja reposar 2-3 minutos con tapa puesta
> - Retira vaporera del calor
> - **PROCEDE INMEDIATAMENTE AL ENFRIAMIENTO**

---

> [!warning]- ### ⚠️ CONTROL DE AGUA CRÍTICO
> 
> Si el agua se evapora completamente durante la cocción:
> 
> - El paño se quemará
> - El arroz se secará excesivamente
> - Olor a quemado arruinará el lote
> 
> **PREVENCIÓN:**
> - Mantén tetera con agua hirviendo lista
> - Revisa nivel cada 15min
> - Añade solo agua HIRVIENDO (agua fría detiene la cocción)

---

> [!abstract]- ### 🔥 MÉTODO 2: OLLA + COLADOR IMPROVISADO
> 
> **Diferencias vs. método bambú:**
> - Vapor menos uniforme → aumenta tiempo a 60min
> - Mayor riesgo de condensación → revisa más frecuentemente
> - Menor capacidad → máximo 1kg arroz seco
> 
> **Procedimiento:**
> 1. Coloca 7-10cm agua en olla grande
> 2. Hierve agua a fuego alto
> 3. Coloca colador metálico (debe quedar 5cm sobre el agua)
> 4. Forra colador con paño húmedo
> 5. Carga arroz (máximo 4cm altura)
> 6. Cubre arroz con paño
> 7. Tapa la olla (si la tapa no cierra bien, envuelve borde con toalla)
> 8. Cocina 60-75 minutos
> 9. **CRUCIAL**: Cada 20min levanta tapa y sacude suavemente el colador (redistribuye vapor)
> 
> **Test de cocción:** Igual que método bambú

---

> [!tip]- ### 💡 TRUCO PARA VAPOR MÁS UNIFORME
> 
> Perfora 5-6 agujeros pequeños en el paño que cubre el arroz. Esto permite que el vapor llegue a la capa superior sin levantar la tapa.

---

> [!abstract]- ### 🔥 MÉTODO 3: VAPORERA DE CAMPO (EMERGENCIA)
> 
> **Solo si no hay alternativa. Mayor tasa de fracaso.**
> 
> **Preparación:**
> 1. Piedras/ladrillos en fondo de olla grande
> 2. Agua hasta cubrir ⅓ de las piedras
> 3. Plato/bandeja metálica estable sobre piedras
> 4. Paño húmedo sobre el plato
> 5. Arroz sobre paño (máximo 3cm altura)
> 6. Paño adicional cubriendo arroz
> 7. Tapa o bandeja invertida como cobertor
> 
> **Cocción:**
> - Fuego medio-bajo constante
> - ⏱️ **Tiempo: 75-90 minutos**
> - **CRUCIAL**: Revisar agua cada 15min (se evapora rápido)
> - Rotar bandeja 180° a los 40min (distribución de calor)

---

> [!warning]- ### SEÑALES DE PROBLEMAS EN VAPORERA DE CAMPO
> 
> | SÍNTOMA | CAUSA | SOLUCIÓN |
> |---------|-------|----------|
> | Olor a quemado | Agua evaporada | Añade agua INMEDIATAMENTE por el borde |
> | Arroz en bordes seco, centro crudo | Fuego muy alto | Baja temperatura, extiende tiempo |
> | Todo el arroz pastoso | Condensación excesiva | Coloca paño entre tapa y olla para absorber |
> | Cocción desigual | Capa de arroz muy gruesa | Divide en dos lotes |

---

> [!abstract]- ### PASO 2.3 - ENFRIAMIENTO CRÍTICO (HORA 14 - 10:00 MAÑANA)
> 
> **Objetivo:** Reducir temperatura a 35-40°C para inoculación

---

> [!danger]- ### 🌡️ TEMPERATURA CRÍTICA
> 
> **>45°C = MATAS LAS ESPORAS**  
> **<30°C = BACTERIA GANA LA CARRERA**
> 
> Zona perfecta: **35-40°C** (tibio al tacto, como temperatura corporal)

---

> [!abstract]- ### PROCEDIMIENTO DE ENFRIAMIENTO
> 
> 1. **Transferencia Inmediata (minuto 0-2):**
>    - Apenas termines la cocción, retira paño con arroz de la vaporera
>    - Coloca sobre bandeja de enfriamiento limpia
>    - Abre el paño completamente (expón todo el arroz)
> 
> 2. **Enfriamiento Activo (minuto 2-20):**
> 
> **🟢 CLIMA FRESCO (<20°C):**
> - Extiende arroz en capa fina (2cm máximo)
> - Remueve con pala/espátula limpia cada 2-3min
> - Duración: 20-30min
> 
> **🟡 CLIMA TEMPLADO (20-25°C):**
> - Extiende arroz en capa fina
> - Remueve cada 2min
> - Opción: Abanica mientras remueves
> - Duración: 30-40min
> 
> **🔴 CLIMA CÁLIDO (>25°C):**
> - Extiende arroz en capa MUY fina (1cm)
> - Remueve constantemente
> - Abanica vigorosamente (usa cartón, abanico, etc.)
> - **Considera enfriar con hielo indirecto** (ver abajo)
> - Duración: 40-60min

---

> [!example]- ### ❄️ MÉTODO DE ENFRIAMIENTO CON HIELO (CLIMA CÁLIDO)
> 
> **Si temperatura ambiente >30°C:**
> 
> 1. Llena recipiente metálico con hielo
> 2. Coloca bandeja de arroz SOBRE (no dentro) el recipiente con hielo
> 3. Remueve arroz constantemente
> 4. El aire frío del hielo acelera enfriamiento sin humedecer el arroz
> 
> **ADVERTENCIA:**
> - El arroz NO debe tocar el hielo ni agua de condensación
> - Seca bien el fondo de la bandeja si se condensa agua

---

> [!info]- ### TEST DE TEMPERATURA (CADA 5MIN)
> 
> ```
> MÉTODO SIN TERMÓMETRO:
> 
> a) Test del dorso de mano:
>    - Coloca dorso de tu mano sobre el arroz (sin tocar)
>    - Debe sentirse tibio/cálido pero NO quemarte
>    - Si es incómodo mantener la mano = aún muy caliente
> 
> b) Test del contacto directo:
>    - Toca el arroz con la palma limpia
>    - Debe sentirse como tocar tu propia mejilla (tibio)
>    - Si sientes calor intenso = espera más
> 
> CON TERMÓMETRO:
> ✅ 35-40°C = PERFECTO
> ⚠️ 40-45°C = Aceptable pero apúrate
> ❌ >45°C = ESPERA MÁS
> ❌ <30°C = Te pasaste, ambiente frío ganará
> ```

---

> [!success]- ### ✅ SEÑAL DE LISTO PARA INOCULACIÓN
> 
> - Temperatura 35-40°C
> - Granos separados (no pegajosos)
> - Superficie seca al tacto (no húmeda ni brillante)
> - **PROCEDE INMEDIATAMENTE A INOCULACIÓN**

---

> [!warning]- ### ⚠️ NO DEJES ENFRIAR DEMASIADO
> 
> Si el arroz baja de 30°C:
> - Las esporas germinarán MUY lentamente
> - Las bacterias ambientales tendrán ventaja
> - Mayor riesgo de contaminación
> 
> **Si te pasaste del tiempo:**
> - Aún puedes continuar, pero el riesgo aumenta
> - Considera re-calentar levemente al vapor (2-3min) y volver a enfriar

---

> [!note]- ## 📋 FASE 3: INOCULACIÓN (HORA 14.5 - 10:30 MAÑANA)
> 
> **Objetivo:** Distribuir esporas uniformemente sobre cada grano

---

> [!success]- ### 🎯 CONCEPTO CLAVE: COBERTURA TOTAL
> 
> El éxito del koji depende de que CADA grano tenga esporas.
> 
> Si hay granos sin inocular → Bacterias los colonizarán → Focos de contaminación

---

> [!abstract]- ### PASO 3.1 - PREPARACIÓN DEL ÁREA DE INOCULACIÓN
> 
> **Limpieza Ritual (5min antes):**
> 
> 1. Lava manos con jabón durante 1 minuto completo
> 2. Enjuaga con agua limpia
> 3. Seca con paño limpio (hervido previamente)
> 4. Limpia superficie de trabajo con agua hirviendo
> 5. Prepara todos los materiales ANTES de tocar el arroz

---

> [!info]- ### CHECKLIST DE MATERIALES PARA INOCULACIÓN
> 
> - ✅ Arroz enfriado (35-40°C)
> - ✅ Esporas de koji-kin medidas
> - ✅ Tamiz o colador muy fino
> - ✅ Cuchara limpia (hervida)
> - ✅ Bandeja de incubación preparada
> - ✅ Paño de cobertura húmedo (hervido y escurrido)
> - ✅ Termómetro

---

> [!abstract]- ### PASO 3.2 - INOCULACIÓN PROPIAMENTE DICHA
> 
> **📏 DOSIFICACIÓN EXACTA DE ESPORAS**
> 
> **Ratio Universal:**
> ```
> 1 gramo de esporas por cada 500g de arroz seco
> ```

---

> [!info]- ### MEDIDAS DE ESPORAS SIN BALANZA
> 
> | ARROZ SECO | ESPORAS | MEDIDA CASERA |
> |------------|---------|---------------|
> | 250g | 0.5g | ¼ cucharadita rasa |
> | 500g | 1g | ½ cucharadita rasa |
> | 1kg | 2g | 1 cucharadita rasa |
> | 2kg | 4g | 2 cucharaditas rasas |
> | 5kg | 10g | 1 cucharada rasa |

---

> [!tip]- ### 💡 ¿MÁS ESPORAS = MEJOR?
> 
> **NO necesariamente**
> 
> - Cantidad correcta (1g/500g): Crecimiento uniforme, aroma complejo
> - Exceso (>2g/500g): Crecimiento muy rápido, mayor calor, riesgo de sobrecalentamiento
> - Defecto (<0.5g/500g): Crecimiento lento, mayor riesgo de contaminación
> 
> **REGLA:** Sigue el ratio exacto. Solo aumenta esporas si tu ambiente es muy frío (<15°C).

---

> [!abstract]- ### PROCEDIMIENTO DE INOCULACIÓN - DISTRIBUCIÓN DE ESPORAS
> 
> **TÉCNICA A - Con Tamiz (Recomendada):**
> 
> ```
> a) Coloca esporas en tamiz muy fino
> b) Sostén tamiz 20-30cm sobre el arroz
> c) Golpea suavemente el borde del tamiz
> d) Las esporas caerán como nieve fina
> e) Mueve el tamiz en círculos para cobertura uniforme
> f) Toda la superficie del arroz debe tener ligero polvo verde-amarillento
> ```
> 
> **TÉCNICA B - Sin Tamiz:**
> 
> ```
> a) Espolvorea esporas con los dedos (como sembrando sal)
> b) Mantén altura constante (20cm sobre arroz)
> c) Movimientos circulares amplios
> d) Varias pasadas hasta usar todas las esporas
> ```

---

> [!danger]- ### 🖐️ MEZCLA PROFUNDA - EL PASO MÁS IMPORTANTE
> 
> La diferencia entre koji exitoso y fallido suele estar en la calidad de esta mezcla.

---

> [!abstract]- ### PROCEDIMIENTO DE MEZCLA (MINUTO 3-10)
> 
> ```
> a) Lava manos nuevamente (agua limpia, sin jabón)
> b) Seca completamente
> 
> c) Mezcla inicial (2min):
>    - Introduce manos en el arroz hasta el fondo
>    - Levanta arroz del fondo y deja caer desde altura
>    - Los granos deben separarse al caer (como lluvia)
>    - Repite 20-30 veces
> 
> d) Mezcla por secciones (3min):
>    - Divide mentalmente la bandeja en 4 cuadrantes
>    - Mezcla cada cuadrante individualmente
>    - Movimientos de abajo hacia arriba
> 
> e) Mezcla final (2min):
>    - Mezcla todo junto con movimientos amplios
>    - Objetivo: Cada grano ha pasado por tus manos 3-4 veces
> 
> f) Test visual:
>    - NO debes ver concentraciones de polvo verde
>    - TODO el arroz debe verse ligeramente empolvado
>    - Granos separados (no apelmazados)
> ```

---

> [!abstract]- ### FORMACIÓN DEL MONTÍCULO (MINUTO 10-12)
> 
> - Junta todo el arroz en el centro de la bandeja
> - Forma un montículo compacto
> - Altura aproximada: 8-10cm
> - Forma: Como una pirámide redondeada
> - Superficie lisa (sin valles ni grietas profundas)
> 
> ```
>     🔺
>    /   \  ← Montículo de arroz inoculado
>   /     \
>  /_______\
>  [BANDEJA]
> ```
> 
> **¿Por qué montículo?**
> - Concentra calor inicial
> - Ayuda a germinar esporas más rápido
> - Retiene humedad en las primeras 24h

---

> [!abstract]- ### COBERTURA (MINUTO 12-14)
> 
> - Toma paño de algodón limpio húmedo (hervido y escurrido)
> - Cubre completamente el montículo
> - El paño debe tocar la superficie del arroz
> - Esquinas del paño caen por los lados de la bandeja

---

> [!tip]- ### 💡 HUMEDAD DEL PAÑO
> 
> **Test:** Al escurrir el paño, deben caer 2-3 gotas, luego nada.
> 
> - Demasiado seco → Koji se deshidrata
> - Demasiado húmedo → Gotas caen sobre arroz → Bacterias

---

> [!abstract]- ### PASO 3.3 - INICIO DE INCUBACIÓN (HORA 15 - 11:00 MAÑANA)
> 
> 1. **Preparación de Cámara (si no está ya preparada):**
>    - Precalienta incubadora a 30-32°C
>    - Coloca recipiente con agua en el fondo (humedad)
>    - Verifica que termómetro funciona
> 
> 2. **Colocación de Bandeja:**
>    - Introduce bandeja cubierta en la incubadora
>    - Posición: Centro de la cámara (alejada de paredes frías/calientes)
>    - Si usas sistema de botellas de agua caliente: colócalas en los extremos, NO directamente bajo la bandeja
> 
> 3. **Cierre de Incubadora:**
>    - Cierra puerta/tapa
>    - **NO debe ser hermético** (koji necesita oxígeno)
>    - Si es muy hermético: deja rendija de 0.5-1cm

---

> [!info]- ### REGISTRO INICIAL
> 
> Anota en tu cuaderno:
> 
> ```
> LOTE: Koji Arroz #[número]
> HORA INICIO: [hora exacta]
> TEMPERATURA INCUBADORA: [°C]
> TEMPERATURA ARROZ: [°C]
> CANTIDAD ARROZ: [gramos]
> CANTIDAD ESPORAS: [gramos]
> PRÓXIMA REVISIÓN: +24h
> ```

---

> [!success]- ### ✅ FASE DE ESPERA
> 
> **Durante las próximas 24 horas:**
> 
> - NO abras la incubadora innecesariamente
> - Verifica temperatura ambiente de la cámara cada 6-8h
> - Mantén fuente de calor estable
> 
> **Las esporas están germinando en secreto. No molestes.**

---

> [!note]- ## 📋 FASE 4: PRIMERA MEZCLA (HORA 38-40 - DÍA 2, 11:00 MAÑANA)
> 
> ### ¿Qué ha pasado en 24 horas?
> 
> ```
> HORA 0-6:   Esporas absorben humedad (germinación)
> HORA 6-12:  Aparecen primeros filamentos de micelio (microscópicos)
> HORA 12-18: Micelio visible como telaraña blanca muy fina
> HORA 18-24: Micelio conecta granos, genera calor
> HORA 24:    🔍 PRIMERA REVISIÓN VISUAL
> ```

---

> [!warning]- ### 🔍 MOMENTO DE LA VERDAD - INSPECCIÓN DE LAS 24 HORAS
> 
> Esta inspección determina si el lote va bien o hay problemas.

---

> [!abstract]- ### 📋 CHECKLIST COMPLETO DE 24 HORAS
> 
> **ANTES DE ABRIR LA INCUBADORA:**
> 1. ✅ Verifica temperatura de la cámara: Debe estar 30-35°C
> 2. ✅ Anota la hora exacta
> 3. ✅ Lava tus manos
> 4. ✅ Prepara termómetro de sonda
> 
> **AL ABRIR:**
> 
> 5. **OLFATO** (primero, antes de tocar):
> 
> ✅ **CORRECTO:**
> - Aroma dulce y afrutado (como castaña, albaricoque)
> - Ligeramente terroso
> - Sutil, no abrumador
> 
> ⚠️ **PRECAUCIÓN:**
> - Sin aroma perceptible → Crecimiento lento (aún recuperable)
> - Aroma a levadura fuerte → Posible contaminación leve
> 
> ❌ **FALLO:**
> - Olor agrio/ácido → Bacterias
> - Olor a amoníaco → Descomposición
> - Olor a podrido → **DESCARTA INMEDIATAMENTE**

---

> [!abstract]- ### INSPECCIÓN VISUAL (LEVANTA PAÑO SUAVEMENTE)
> 
> ✅ **CORRECTO:**
> - Micelio blanco visible como pelusa fina
> - Granos comenzando a unirse (como telaraña)
> - Superficie ligeramente brillante
> - Color blanco o blanco-crema
> 
> ⚠️ **PRECAUCIÓN:**
> - Muy poco crecimiento visible → Temperatura baja o esporas viejas
> - Manchas amarillas MUY pequeñas → Esporulación prematura (acelera proceso)
> 
> ❌ **FALLO CRÍTICO:**
> - Puntos negros, verdes, rosas
> - Arroz grisáceo o marrón
> - Líquido acumulado
> - **→ DESCARTA TODO, ESTERILIZA EQUIPO**

---

> [!abstract]- ### INSPECCIÓN TÁCTIL (TOCA SUPERFICIE SUAVEMENTE)
> 
> ✅ **CORRECTO:**
> - Superficie ligeramente cálida (1-3°C más que ambiente)
> - Granos firmes
> - Ligera resistencia al separar (micelio los une)
> 
> ❌ **INCORRECTO:**
> - Superficie fría → Incubadora falló
> - Superficie muy caliente (>40°C) → Riesgo de sobrecalentamiento
> - Granos blandos/pastosos → Exceso de humedad

---

> [!info]- ### TEMPERATURA INTERNA (MEDICIÓN)
> 
> - Inserta termómetro en el CENTRO del montículo
> - Espera 30 segundos
> - Lee temperatura:
> 
> ```
> 28-32°C → 🟢 Perfecto
> 32-35°C → 🟡 Bien (monitorea cada 6h)
> 35-38°C → 🟠 Caliente (mezcla AHORA)
> >38°C → 🔴 EMERGENCIA (mezcla + enfría)
> <28°C → 🔵 Frío (aumenta calor incubadora)
> ```

---

> [!abstract]- ### PASO 4.2 - PROCEDIMIENTO DE PRIMERA MEZCLA
> 
> **🎯 OBJETIVOS DE ESTA MEZCLA:**
> 
> 1. **Romper el montículo** → Aumentar superficie de aire
> 2. **Disipar calor** → Evitar que el koji se "cocine" a sí mismo
> 3. **Redistribuir humedad** → Evitar zonas secas o encharcadas
> 4. **Oxigenar** → El koji respira y necesita aire fresco

---

> [!abstract]- ### PROCEDIMIENTO DE MEZCLA (MINUTO 0-12)
> 
> 1. **Preparación (minuto 0-2):**
>    - Retira bandeja de la incubadora
>    - Coloca sobre superficie limpia
>    - Retira el paño de cobertura
>    - Lava manos, seca bien
> 
> 2. **Desmantelamiento del Montículo (minuto 2-5):**
> 
> ```
> a) Con manos limpias, "rompe" el montículo desde arriba
> b) Los granos estarán unidos por micelio (es normal, es bueno)
> c) Separa suavemente (como desmenuzar pan)
> d) Distribuye el arroz uniformemente por TODA la bandeja
> e) Altura final: 3-4cm (capa uniforme)
> ```
> 
> 3. **Creación de Canales de Aire (minuto 5-7):**
> 
> Con el mango de una cuchara de madera limpia o con tus dedos:
> 
> ```
> Vista superior de la bandeja:
> 
> ═══════════════════════════
> ║ ╱╱╱╱╱╱ ╱╱╱╱╱╱ ╱╱╱╱╱╱ ║
> ║    ↑                    ║
> ║ ╱╱╱╱╱╱ ╱╱╱╱╱╱ ╱╱╱╱╱╱ ║ ← Canales (1cm prof.)
> ║                         ║
> ║ ╱╱╱╱╱╱ ╱╱╱╱╱╱ ╱╱╱╱╱╱ ║
> ═══════════════════════════
> 
> Haz surcos paralelos cada 5-7cm
> Profundidad: Hasta tocar fondo de bandeja
> ```
> 
> **Función de los canales:**
> - Aumentan área de superficie expuesta al aire
> - Permiten escape de calor
> - Facilitan evaporación de exceso de humedad

---

> [!abstract]- ### RE-HUMEDECER PAÑO Y RE-COBERTURA (MINUTO 7-10)
> 
> 4. **Re-humedecer Paño:**
>    - Enjuaga el paño que usabas antes
>    - Escúrrelo bien (debe estar húmedo, no mojado)
>    - Opción: Si el ambiente es muy seco, sumerge en agua limpia y escurre muy bien
> 
> 5. **Re-cobertura:**
>    - Coloca paño húmedo sobre el arroz
>    - El paño debe tocar la superficie (no suspendido)
>    - Deja que los bordes cuelguen
> 
> 6. **Retorno a Incubadora (minuto 10-12):**
>    - Verifica temperatura de incubadora (debe estar 30-32°C)
>    - Coloca bandeja de nuevo
>    - Cierra cámara

---

> [!info]- ### REGISTRO DE PRIMERA MEZCLA
> 
> ```
> HORA: [24h desde inicio]
> TEMPERATURA KOJI: [°C]
> APARIENCIA: [Descripción visual]
> AROMA: [Descripción]
> ACCIÓN: Primera mezcla completada
> PRÓXIMA REVISIÓN: +4-6h
> ```

---

> [!success]- ### ✅ SEÑALES DE ÉXITO A LAS 24H
> 
> - Micelio blanco claramente visible
> - Aroma dulce y agradable
> - Temperatura interna 30-35°C
> - Granos unidos pero no pastosos
> - Sin colores incorrectos
> 
> **Si tienes todo esto → VAS EXCELENTE**

---

> [!note]- ## 📋 FASE 5: MONITOREO CRÍTICO (HORAS 28-42 - DÍA 2, TARDE/NOCHE)
> 
> **🚨 VENTANA MÁS PELIGROSA DEL PROCESO**
> 
> Las próximas 18 horas son donde la mayoría de los lotes fracasan.
> 
> El koji está en su fase de crecimiento exponencial:
> - Genera su propio calor metabólico
> - Consume oxígeno rápidamente
> - Puede sobrecalentarse y MORIR en 2-3 horas sin supervisión
> 
> **REGLA ABSOLUTA: Monitoreo cada 3-4 horas (incluyendo noche)**

---

> [!info]- ### FRECUENCIA DE REVISIONES
> 
> | HORA | PRIORIDAD | ACCIÓN PRINCIPAL |
> |------|-----------|------------------|
> | **+28h** (15:00) | 🟡 Media | Verificar temperatura, observar crecimiento |
> | **+32h** (19:00) | 🟠 Alta | Medición temperatura interna, posible segunda mezcla |
> | **+36h** (23:00) | 🔴 **CRÍTICA** | Monitoreo intensivo, gestión de calor |
> | **+40h** (03:00) | 🔴 **CRÍTICA** | Pico de actividad metabólica, control de temperatura |
> | **+42h** (07:00) | 🟢 Cosecha | Evaluación final |

---

> [!abstract]- ### 📋 PROCEDIMIENTO ESTÁNDAR DE CADA REVISIÓN
> 
> **Duración total por revisión: 5-10 minutos**
> 
> 1. **Preparación (minuto 0-1):**
>    - Lava manos
>    - Prepara termómetro
>    - Ten lista bandeja auxiliar limpia (por si necesitas enfriar)
> 
> 2. **Apertura e Inspección Olfativa (minuto 1-2):**
>    - Abre incubadora
>    - **PRIMERO huele (sin tocar nada)**
>    - Anota percepción aromática
> 
> 3. **Medición de Temperatura (minuto 2-4):**
> 
> **Tres puntos de medición:**
> ```
> ┌─────────────────┐
> │      [1]        │  1 = Esquina (zona más fría)
> │      [2]        │  2 = Centro (zona más caliente)
> │      [3]        │  3 = Otra esquina
> └─────────────────┘
> ```
> 
> - Inserta termómetro en cada punto
> - Espera 20 segundos por medición
> - Anota las tres temperaturas
> - **Promedia mentalmente**

---

> [!abstract]- ### INSPECCIÓN VISUAL Y DECISIÓN (MINUTO 4-6)
> 
> 4. **Inspección Visual:**
> 
> Levanta paño cuidadosamente:
> - Observa densidad del micelio
> - Busca manchas de color
> - Evalúa distribución (¿uniforme o parcheado?)
> - Observa los canales (¿se mantienen o se cerraron?)
> 
> 5. **Decisión de Acción:**
> 
> ```
> ┌─ Temperatura promedio <32°C ─→ Solo observar, volver a incubadora
> │
> ├─ Temperatura 32-36°C ─→ Observar de cerca, próxima revisión en 3h
> │
> ├─ Temperatura 36-38°C ─→ Mezcla ligera (redistribuir calor)
> │
> └─ Temperatura >38°C ─→ 🚨 ENFRIAMIENTO DE EMERGENCIA
> ```

---

> [!info]- ### REGISTRO DE MONITOREO
> 
> ```
> HORA: [+Xh]
> T.CENTRO: [°C]
> T.BORDES: [°C]
> AROMA: [Descripción]
> VISUAL: [% cobertura micelio, colores]
> ACCIÓN: [Lo que hiciste]
> PRÓXIMA: [Hora de siguiente revisión]
> ```

---

> [!danger]- ### 🔴 EMERGENCIA: SOBRECALENTAMIENTO (>38°C)
> 
> **Señales de Alarma:**
> - Temperatura interna >38°C
> - Aroma muy intenso (casi alcoholico)
> - Micelio muy denso en el centro
> - Granos del centro calientes al tacto

---

> [!abstract]- ### PROTOCOLO DE ENFRIAMIENTO INMEDIATO
> 
> 1. **Acción 1 - Extracción (minuto 0-1):**
>    - Saca bandeja de incubadora INMEDIATAMENTE
>    - Coloca en superficie fresca y limpia
>    - Retira paño de cobertura
> 
> 2. **Acción 2 - Mezcla de Enfriamiento (minuto 1-5):**
> 
> ```
> a) Rompe todos los bloques de arroz
> b) Extiende en capa MUY fina (2cm máximo)
> c) Con pala/espátula limpia, remueve constantemente
> d) Movimientos desde el fondo hacia arriba
> e) Continúa hasta que temperatura baje a 35°C
> ```
> 
> 3. **Acción 3 - Aireación Forzada (minuto 2-5, simultáneo):**
>    - Abanica vigorosamente mientras mezclas
>    - Usa cartón, abanico, lo que tengas
>    - El objetivo es introducir aire fresco

---

> [!example]- ### OPCIONES AVANZADAS DE ENFRIAMIENTO
> 
> **Opción A - Distribución en Múltiples Bandejas:**
> ```
> Si tienes bandejas adicionales:
> - Divide el koji en 2-3 bandejas
> - Capa de 2cm en cada una
> - Aumentas superficie de enfriamiento exponencialmente
> ```
> 
> **Opción B - Enfriamiento por Corriente:**
> ```
> En clima fresco:
> - Coloca bandeja cerca de ventana abierta
> - NO bajo luz solar directa
> - Protege con malla/tela fina (contra insectos)
> - Monitorea cada 10 minutos
> ```
> 
> **Opción C - Enfriamiento Indirecto con Hielo:**
> ```
> Si tienes hielo disponible:
> - Coloca hielo en recipiente
> - Coloca bandeja de koji SOBRE (no dentro) recipiente
> - El aire frío del hielo enfriará sin humedecer
> - Monitorea constantemente (puede enfriar muy rápido)
> ```

---

> [!abstract]- ### VERIFICACIÓN Y RETORNO (ACCIÓN 5-7)
> 
> 5. **Verificación (cada 5min):**
>    - Mide temperatura
>    - Cuando llegue a 33-35°C → DETÉN enfriamiento
>    - Rehace canales en la superficie
>    - Cubre con paño fresco y húmedo
> 
> 6. **Retorno Controlado:**
>    - **NO vuelvas inmediatamente a incubadora**
>    - Deja reposar 15-30min a temperatura ambiente
>    - Esto "resetea" el metabolismo del koji
>    - Cuando esté estable (32-34°C), retorna a incubadora
>    - **BAJA la temperatura de la incubadora 2-3°C**
> 
> 7. **Monitoreo Post-Crisis:**
>    - Próximas 2 revisiones: cada 2 horas (más frecuente)
>    - El koji seguirá generando calor
>    - Puede necesitar segunda intervención

---

> [!warning]- ### ⚠️ SEÑALES DE QUE LLEGASTE TARDE
> 
> Si encuentras:
> - Olor a amoníaco o alcohol fuerte
> - Granos grises o marrones en el centro
> - Textura "cocida" o seca
> 
> **El koji se sobrecalentó fatalmente. Aún puedes usar lo que queda blanco, pero reduce expectativas de potencia enzimática.**

---

> [!abstract]- ### 🔵 PROBLEMA: CRECIMIENTO LENTO (<30°C)
> 
> **Señales:**
> - Temperatura interna <30°C a las 30+ horas
> - Poco micelio visible
> - Sin aroma perceptible o muy débil
> - Granos separados (micelio no los une)

---

> [!abstract]- ### PROTOCOLO DE ACELERACIÓN
> 
> 1. **Diagnóstico de Causa:**
> ```
> ¿Temperatura de incubadora OK?
> └─ NO → Arregla incubadora primero
> └─ SÍ → Continúa
> 
> ¿Esporas viejas/pocas?
> └─ Posible → Considera re-inoculación (avanzado)
> └─ No → Continúa
> 
> ¿Primera vez haciendo koji?
> └─ SÍ → Probablemente solo va lento, ten paciencia
> ```
> 
> 2. **Acción 1 - Aumento de Temperatura Incubadora:**
>    - Aumenta temperatura de cámara a 33-35°C (más alta que inicial)
>    - Si usas botellas de agua: usa agua MÁS caliente (80°C)
>    - Si usas horno con luz: añade segunda fuente de calor pequeña
> 
> 3. **Acción 2 - Compactación (Contraintuitivo pero Efectivo):**
> ```
> a) En vez de extender, HAZ LO CONTRARIO
> b) Junta el arroz en montículo compacto nuevamente
> c) Esto concentra el poco calor metabólico que genera
> d) Cubre con paño extra (doble capa) para retener calor
> ```

---

> [!example]- ### ACCIÓN 3 - "KICK-START" CON CALOR EXTERNO
> 
> **Método de la Botella Caliente Interior:**
> ```
> a) Toma botella pequeña de vidrio resistente al calor
> b) Llénala con agua a 60-70°C
> c) Ciérrala bien
> d) Entiérrala parcialmente en el centro del montículo de koji
> e) Cubre todo con paño
> f) Retira la botella después de 2 horas
> g) El calor "despierta" al koji
> ```

---

> [!info]- ### ACCIÓN 4 - EXTENSIÓN DE TIEMPO Y PREVENCIÓN
> 
> - Acepta que este lote tomará 60-72h (en vez de 48h)
> - Esto NO es un fracaso, solo más lento
> - El koji será igual de bueno
> - Monitorea cada 6h
> 
> **Prevención para Próximo Lote:**
> - Esporas frescas (compra nuevas)
> - Temperatura de inoculación más alta (38-40°C)
> - Incubadora más confiable
> - Aumenta cantidad de esporas 50% (1.5g por 500g arroz)

---

> [!abstract]- ### PASO 5.3 - SEGUNDA MEZCLA (OPCIONAL, HORA 32-36)
> 
> **¿Cuándo hacer segunda mezcla?**
> 
> ```
> ✅ HACER SI:
>    - Temperatura interna 36-38°C a las 32h
>    - Micelio muy denso en el centro, poco en bordes
>    - Canales originales completamente cerrados por micelio
>    - Aroma MUY intenso en el centro de la bandeja
> 
> ❌ NO HACER SI:
>    - Temperatura <35°C
>    - Micelio distribuido uniformemente
>    - Canales aún visibles
>    - Lote va tranquilo y controlado
> ```

---

> [!tip]- ### 💡 FILOSOFÍA DE LA SEGUNDA MEZCLA
> 
> "No molestes al koji si no es necesario"
> 
> Cada vez que mezclas:
> - Rompes micelio (debe regenerarse)
> - Introduces aire (acelera metabolismo → más calor)
> - Riesgo de contaminación
> 
> **Solo mezcla si el koji te lo pide (temperatura alta o crecimiento desigual)**

---

> [!abstract]- ### PROCEDIMIENTO DE SEGUNDA MEZCLA (SI DECIDES HACERLA)
> 
> Similar a Primera Mezcla, pero más gentil:
> 
> 1. Extrae bandeja
> 2. Retira paño
> 3. **NO deshagas todo** - Solo redistribuye las zonas muy densas
> 4. Refresca los canales (profundízalos de nuevo)
> 5. Re-cubre con paño fresco
> 6. Retorna a incubadora
> 
> **Duración:** 5 minutos máximo

---

> [!info]- ### 🌙 PASO 5.4 - MONITOREO NOCTURNO (HORAS 36-40)
> 
> **EL DESAFÍO DE LA NOCHE**
> 
> En escenario post-colapso, levantarse a las 3AM a revisar koji puede parecer excesivo.
> 
> **PERO: Es la diferencia entre éxito y fracaso.**
> 
> Entre las 36-40h, el koji alcanza su pico metabólico. Si se sobrecalienta durante la noche sin supervisión, amanecerás con koji muerto.

---

> [!abstract]- ### 🟢 OPCIÓN A: MONITOREO ACTIVO (IDEAL)
> 
> **Para el koji-maker dedicado:**
> 
> 1. **Programa Alarmas:**
>    - Alarma a las 23:00 (hora +36)
>    - Alarma a las 03:00 (hora +40)
>    - Alarma a las 07:00 (hora +44, cosecha)
> 
> 2. **Revisión Nocturna Rápida (5 minutos):**
> ```
> a) Levántate
> b) Ve directo a incubadora
> c) Abre, huele, mide temperatura centro
> d) Si <37°C → Cierra y vuelve a dormir
> e) Si >37°C → Mezcla rápida de enfriamiento
> f) Registra en cuaderno
> g) Vuelve a la cama
> ```
> 
> 3. **Tip de Eficiencia:**
>    - Deja todo preparado antes de dormir:
>      - Termómetro junto a incubadora
>      - Cuaderno y lápiz listos
>      - Linterna (si no hay electricidad)
>      - Pala limpia cubierta con paño
> 
> **Ventajas:**
> - ✅ Control total
> - ✅ Intervención inmediata si hay problemas
> - ✅ Mayor tasa de éxito
> 
> **Desventajas:**
> - ❌ Interrumpe sueño
> - ❌ No siempre posible (guardias, trabajo nocturno, etc.)

---

> [!abstract]- ### 🟡 OPCIÓN B: PREPARACIÓN PREVENTIVA (PRAGMÁTICO)
> 
> **Para quien necesita dormir completo:**
> 
> **Antes de ir a dormir (22:00-23:00):**
> 
> 1. **Revisión Pre-Sueño Exhaustiva:**
>    - Mide temperatura: debe estar <35°C
>    - Si está 35-37°C → Haz mezcla de enfriamiento AHORA
>    - Si está >37°C → NO duermas, monitorea cada 2h
> 
> 2. **Ajuste de Incubadora para la Noche:**
>    - **BAJA la temperatura de la cámara 2-3°C**
>    - Esto compensa el calor metabólico que generará el koji
>    - Si usas botellas de agua caliente:
>      - Usa agua ligeramente menos caliente (60°C vs 75°C)
>      - Esto dará calor más moderado y sostenido
> 
> 3. **Distribución para Máxima Disipación:**
>    - Extiende el koji en la bandeja (capa de 2-3cm)
>    - Maximiza área superficial
>    - Rehace canales profundos
>    - Usa paño más ligero (menos retención de calor)
> 
> 4. **Ventilación Nocturna:**
>    - Deja incubadora ligeramente más abierta (rendija de 1-2cm)
>    - Esto permite escape de calor sin enfriar demasiado
>    - **PRECAUCIÓN:** Solo si no hay riesgo de insectos/animales

---

> [!example]- ### SISTEMA DE ALERTA PASIVA (AVANZADO)
> 
> **Método del Termómetro de Máximas-Mínimas:**
> 
> Si tienes termómetro que registra máxima temperatura:
> - Colócalo en el centro del koji
> - Al despertar, verás qué temperatura máxima alcanzó
> - Si fue >40°C → Sabrás que hubo problema
> - Al menos tienes datos para siguiente lote
> 
> **Ventajas de preparación preventiva:**
> - ✅ Duermes completo
> - ✅ Medidas preventivas reducen riesgo
> - ✅ Sostenible a largo plazo
> 
> **Desventajas:**
> - ❌ Sin intervención si hay problema nocturno
> - ❌ Tasa de fracaso ~20% mayor que monitoreo activo
> - ❌ Si falla, no sabrás exactamente cuándo/por qué

---

> [!abstract]- ### 🔴 OPCIÓN C: SISTEMA DE DOS PERSONAS (COMUNITARIO)
> 
> **Para comunidades o familias:**
> 
> 1. **Turnos de Vigilancia:**
> ```
> PERSONA A: 20:00-02:00 (revisa a las 23:00)
> PERSONA B: 02:00-08:00 (revisa a las 03:00 y 07:00)
> ```
> 
> 2. **Protocolo de Relevo:**
>    - Persona A deja nota escrita:
>      - Última temperatura medida
>      - Estado visual del koji
>      - Cualquier acción tomada
>    - Persona B lee nota y continúa monitoreo
> 
> 3. **Comunicación de Emergencia:**
>    - Si hay problema serio (olor malo, colores raros):
>      - Despertar a la otra persona
>      - Dos cabezas piensan mejor en crisis
> 
> **Ventajas:**
> - ✅ Cobertura completa sin sacrificio individual
> - ✅ Aprendizaje compartido
> - ✅ Menor estrés individual
> 
> **Desventajas:**
> - ❌ Requiere coordinación
> - ❌ Necesita confianza mutua
> - ❌ No siempre hay segunda persona disponible

---

> [!note]- ## 📋 FASE 6: COSECHA (HORAS 42-48 - DÍA 3, MAÑANA)
> 
> **🎉 ¡CASI TERMINADO!**
> 
> Si llegaste a este punto sin contaminación, superaste el 80% del desafío.
> 
> Ahora toca identificar el momento exacto de cosecha.

---

> [!abstract]- ### PASO 6.1 - INDICADORES DE KOJI MADURO
> 
> **Evaluación Multi-Sensorial:**

---

> [!example]- ### 👁️ INDICADOR 1: VISUAL (PESO: 40%)
> 
> **Inspección de Superficie:**
> 
> ```
> KOJI INMADURO (36-40h):     KOJI MADURO (42-48h):      KOJI SOBRE-MADURO (>52h):
> 
>   ○ ○ ○ ○ ○                 ● ● ● ● ●                 ▓ ▓ ▓ ▓ ▓
>  ○ ○ ○ ○ ○ ○               ● ● ● ● ● ●               ▓ ▓ ▓ ▓ ▓ ▓
>   ○ ○ ○ ○ ○                 ● ● ● ● ●                 ▓ ▓ ▓ ▓ ▓
> 
> Blanco fino,               Blanco denso,              Amarillo-verdoso,
> parcheado                  completo                   muy esporulado
> ```

---

> [!success]- ### ✅ CHECKLIST VISUAL - LISTO PARA COSECHAR
> 
> - [ ] Cobertura del micelio: 95-100% de la superficie
> - [ ] Color: Blanco puro o blanco-nieve
> - [ ] Textura: Como terciopelo denso o algodón compacto
> - [ ] Granos: Completamente envueltos en micelio
> - [ ] Bloques: El koji forma una masa cohesionada (como pastel)
> - [ ] Esporulación ligera: Manchas amarillo-verdosas <10% superficie (aceptable)

---

> [!warning]- ### ⚠️ CONSIDERAR COSECHAR (AÚN USABLE)
> 
> - [ ] Esporulación: 10-30% de superficie amarillo-verdosa
> - [ ] Color ligeramente cremoso (no blanco puro)
> - [ ] Algunos parches sin micelio (<5%)

---

> [!danger]- ### ❌ NO COSECHAR / DESCARTAR
> 
> - [ ] Manchas negras, verdes brillantes, rosas
> - [ ] Olor a podrido o amoníaco fuerte
> - [ ] Zonas grises/marrones (koji muerto)
> - [ ] Líquido acumulado
> - [ ] Textura viscosa o babosa

---

> [!abstract]- ### 👃 INDICADOR 2: OLFATIVO (PESO: 30%)
> 
> **Evolución Aromática del Koji:**
> 
> ```
> HORA 24: Dulce suave, afrutado ligero (albaricoque)
>          ↓
> HORA 36: Frutal intenso + nuez/castaña
>          ↓
> HORA 42: 🎯 Complejo: Fruta + champiñón + queso suave
>          ↓
> HORA 48: Queso fuerte + alcoholico + terroso
>          ↓
> HORA 60: Amoníaco + sobre-fermentado (pasado)
> ```

---

> [!info]- ### TEST OLFATIVO DE MADUREZ
> 
> 1. Abre incubadora
> 2. Huele desde 20cm de distancia (primera impresión)
> 3. Acerca la nariz a 5cm (análisis profundo)
> 4. Compara con esta tabla:
> 
> | AROMA DETECTADO | INTERPRETACIÓN | ACCIÓN |
> |-----------------|----------------|--------|
> | Dulce, afrutado (albaricoque, pera) | Inmaduro | Espera 6-12h más |
> | Frutal + champiñón fresco | **PUNTO ÓPTIMO** | **COSECHA AHORA** |
> | Champiñón + nuez/castaña | Maduro perfecto | Cosecha ahora |
> | Queso suave (brie, camembert) | Maduro-completo | Cosecha en 3-6h |
> | Alcohol + queso fuerte | Sobre-maduro inicial | Cosecha INMEDIATAMENTE |
> | Amoníaco perceptible | Sobre-maduro avanzado | Cosecha ya, úsalo pronto |
> | Podrido, agrio, rancio | Contaminado | **DESCARTA** |

---

> [!tip]- ### 💡 CALIBRA TU NARIZ
> 
> En los primeros lotes, huele el koji cada 6 horas y anota descriptores.
> 
> Así construyes tu "biblioteca olfativa" personal. Cada koji-maker desarrolla su propia sensibilidad.

---

> [!abstract]- ### 🖐️ INDICADOR 3: TÁCTIL (PESO: 20%)
> 
> **Test de Penetración Micelial:**
> 
> 1. Lava manos muy bien
> 2. Toma un grano de arroz del centro del koji
> 3. Rómpelo con las uñas o dedos
> 4. Observa el interior:
> 
> ```
> SECCIÓN TRANSVERSAL DE UN GRANO:
> 
> INMADURO:                MADURO:                  IDEAL:
>    ___                     ___                      ___
>   |   |                   |:::|                    |▓▓▓|
>   |___|                   |:::|                    |▓▓▓|
>     ↑                       ↑                        ↑
> Sin micelio          Micelio superficial      Micelio hasta
>  interno               penetrando             el centro
> 
>   ❌                        ⚠️                       ✅
> ```

---

> [!success]- ### ✅ CHECKLIST TÁCTIL - LISTO
> 
> - [ ] Al romper grano, micelio visible en el interior
> - [ ] Textura firme pero esponjosa (no dura)
> - [ ] Al presionar un puñado, se compacta como bloque (micelio une granos)
> - [ ] Al aflojar mano, se separa fácilmente (no pastoso)
> - [ ] Superficie seca al tacto (no húmeda ni grasosa)

---

> [!info]- ### 🌡️ INDICADOR 4: TEMPERATURA (PESO: 10%)
> 
> **Curva de Temperatura Metabólica:**
> 
> ```
> TEMPERATURA INTERNA A LO LARGO DEL TIEMPO:
> 
> 40°C ┤
>      │                 ╱╲    ← Pico metabólico
> 38°C ┤               ╱    ╲       (36-40h)
>      │             ╱        ╲
> 36°C ┤           ╱            ╲
>      │         ╱                ╲
> 34°C ┤       ╱                    ╲___  ← Cosecha ideal
>      │     ╱                           ╲  (42-48h)
> 32°C ┤   ╱
>      │ ╱
> 30°C ┼─────────────────────────────────
>      0h   12h   24h   36h   48h   60h
> ```
> 
> **Interpretación:**
> - **Temperatura en ascenso** (30→35°C): Aún creciendo activamente
> - **Temperatura en pico** (35-38°C): Máxima actividad
> - **Temperatura descendiendo** (38→34°C): **MOMENTO DE COSECHA**
> - **Temperatura estabilizada** (32-33°C): Madurez completa

---

> [!info]- ### 📊 REGLA PRÁCTICA DE TEMPERATURA
> 
> Cosecha cuando la temperatura interna haya bajado 3-4°C desde su pico máximo.
> 
> **Ejemplo:**
> - Hora 36: Temperatura pico 38°C
> - Hora 42: Temperatura 34°C (bajó 4°C)
> - ✅ Momento de cosechar

---

> [!abstract]- ### PASO 6.2 - PROCEDIMIENTO DE COSECHA
> 
> **Materiales Necesarios:**
> - Bandeja o recipiente limpio (donde depositarás el koji)
> - Espátula o pala de madera limpia
> - Bolsas de tela o contenedor hermético
> - Etiquetas (para marcar fecha y lote)

---

> [!abstract]- ### PROCEDIMIENTO DE COSECHA (MINUTO 0-25)
> 
> 1. **Extracción Final (minuto 0-2):**
>    - Retira bandeja de incubadora por última vez
>    - Coloca en superficie limpia
>    - Retira paño de cobertura
>    - **Inspección final**: Confirma que todo se ve bien
> 
> 2. **Rompimiento del Bloque (minuto 2-5):**
> 
> El koji maduro forma un bloque cohesionado:
> 
> ```
> [════════════════] ← Bloque sólido de koji
> 
> Con espátula limpia:
> a) Inserta por los bordes
> b) Levanta secciones
> c) El bloque se romperá en placas
> ```

---

> [!info]- ### NIVEL DE DESMENUZADO SEGÚN USO
> 
> **IMPORTANTE:** Nivel de desmenuzado depende del uso:
> 
> ```
> USO INMEDIATO (Miso, Amazake hoy):
> └─ Desmenuzar completamente en granos individuales
> 
> ALMACENAMIENTO CORTO (1-3 días):
> └─ Romper en piezas de 3-5cm
> 
> SECADO (para preservar):
> └─ Romper en piezas de 5-7cm (se secan mejor)
> ```
> 
> **Técnica de desmenuzado:**
> - Usa manos limpias (lavadas recién)
> - Frota suavemente entre palmas
> - El micelio se desprenderá en "nubes" blancas (esporas)
> - Esto es normal y deseable
> - Los granos deben quedar separados

---

> [!warning]- ### ⚠️ NO GUARDES KOJI CALIENTE
> 
> Si encierras koji recién cosechado (30-35°C) en bolsa/frasco:
> - El calor residual + metabolismo continuo = Condensación
> - Condensación = Humedad
> - Humedad en koji tibio = Bacterias o sobre-fermentación
> 
> **ENFRIAMIENTO POST-COSECHA ES OBLIGATORIO**

---

> [!abstract]- ### ENFRIAMIENTO POST-COSECHA (MINUTO 10-25)
> 
> **Procedimiento de enfriamiento:**
> 
> ```
> a) Extiende koji en bandeja limpia (capa fina)
> b) Coloca en lugar fresco y ventilado
> c) Remueve cada 5min
> d) Enfría hasta temperatura ambiente (20-25°C)
> e) Duración: 15-30min dependiendo clima
> ```

---

> [!abstract]- ### ALMACENAMIENTO INMEDIATO (SI NO VAS A SECAR)
> 
> **Opción A - Uso en 1-3 días:**
> ```
> a) Coloca koji enfriado en bolsa de tela o papel
> b) NO uses plástico (no respira)
> c) Guarda en refrigerador (si disponible)
> d) O en lugar fresco y oscuro (<15°C)
> e) Revisa diariamente (no debe desarrollar olores raros)
> ```
> 
> **Opción B - Congelación (si tienes congelador):**
> ```
> a) Koji enfriado completamente
> b) Bolsa hermética (ahora SÍ puede ser plástico)
> c) Etiqueta con fecha
> d) Congela
> e) Duración: 6-12 meses
> f) Usar directamente del congelador (no descongelar)
> ```

---

> [!info]- ### REGISTRO FINAL DEL LOTE
> 
> ```
> ═══════════════════════════════════════
> LOTE KOJI #[número] - COMPLETADO
> ═══════════════════════════════════════
> 
> INICIO: [fecha/hora]
> COSECHA: [fecha/hora]
> DURACIÓN TOTAL: [horas]
> 
> CANTIDAD ARROZ SECO: [gramos]
> CANTIDAD KOJI FRESCO: [gramos]
> RENDIMIENTO: [%]
> 
> TEMPERATURA PICO: [°C]
> INCIDENCIAS: [Ninguna / Describir]
> 
> APARIENCIA FINAL: [1-10]
> AROMA FINAL: [1-10]
> ÉXITO GENERAL: [1-10]
> 
> NOTAS PARA PRÓXIMO LOTE:
> - [Observación 1]
> - [Observación 2]
> ═══════════════════════════════════════
> ```

---

> [!success]- ## ✅ FIN DE PARTE 3 - PROTOCOLO COMPLETO NPE-6.8.1
> 
> **CONTENIDO TOTAL CUBIERTO:**
> 
> **PARTE 1:**
> - ✅ Advertencias de seguridad críticas
> - ✅ Objetivo y contexto del koji
> - ✅ Ingredientes y proporciones por escala
> - ✅ Equipamiento: Vaporeras (3 métodos)
> - ✅ Sistemas de incubación (6 opciones)
> - ✅ Bandejas y paños
> 
> **PARTE 2:**
> - ✅ Línea de tiempo visual completa
> - ✅ Fase 1: Lavado y remojo detallado
> - ✅ Fase 2: Escurrido y cocción al vapor (3 métodos)
> - ✅ Fase 3: Enfriamiento e inoculación completa
> 
> **PARTE 3:**
> - ✅ Fase 4: Primera mezcla (24h)
> - ✅ Fase 5: Monitoreo crítico (28-42h)
> - ✅ Protocolos de emergencia (sobrecalentamiento/frío)
> - ✅ Monitoreo nocturno (3 estrategias)
> - ✅ Fase 6: Cosecha completa
> - ✅ Indicadores multi-sensoriales de madurez
> - ✅ Registro final
> 
> **DOCUMENTO LISTO PARA:**
> - Uso inmediato en Obsidian
> - Impresión como manual físico
> - Transmisión oral
> - Escenarios post-colapso
> 
> **CARACTERÍSTICAS FINALES:**
> - 📖 Exhaustivo y auto-contenido
> - 🔧 Procedimientos paso a paso ultra-detallados
> - ⚠️ Advertencias de seguridad integradas
> - 💡 Tips de maestros experimentados
> - 🎯 Optimizado para principiantes
> - 🌍 Adaptable a múltiples climas y recursos
> - 📊 Tablas, diagramas y checklists
> - ✅ Callouts independientes para Obsidian
---
> [!example]- ### 📋 CASO PRÁCTICO #3: "KOJI COMUNITARIO EN CRISIS"
> 
> **CONTEXTO:**
> 
> ```
> PROTAGONISTA: Comunidad rural (50 familias)
> UBICACIÓN: Montaña, clima frío (5-15°C invierno)
> SITUACIÓN: Post-desastre natural, sin electricidad 3+ meses
> RECURSOS: Estufa comunitaria de leña, esporas propagadas localmente
> EXPERIENCIA: Koji-maker experimentado (Kenji) enseñando a comunidad
> OBJETIVO: 20kg koji para miso comunitario (provisión anual)
> ```

---

> [!danger]- ### EL DESAFÍO
> 
> ```
> ESCALA: 20kg arroz seco (40x lote estándar)
> SIN ELECTRICIDAD: Hace 3 meses
> SIN TERMÓMETROS: Se rompieron/perdieron
> CLIMA HOSTIL: Invierno, temperatura ambiente 5-10°C
> RECURSOS LIMITADOS: Todo debe ser improvisado
> PRESIÓN: La comunidad depende de este koji para proteína invernal
> ```

---

> [!abstract]- ### 📋 FASE DE PLANIFICACIÓN (1 SEMANA PREVIA)
> 
> **Kenji reúne a 5 voluntarios:**
> 
> ```
> EQUIPO:
> - Kenji (koji-maker): Líder técnico
> - Ana (carpintera): Construcción de incubadora
> - Roberto (herrero): Metalurgia, bandejas
> - Elena (enfermera): Higiene, documentación
> - Pedro (agricultor): Logística, materiales
> ```

---

> [!info]- ### DÍA -7: DISEÑO DE SISTEMA
> 
> **Problema 1: Incubación sin electricidad en invierno**
> 
> **SOLUCIÓN: Incubadora de Masa Térmica**
> 
> **CONCEPTO:**
> - Piedras grandes (30-50kg) se calientan al fuego
> - Piedras calientes liberan calor 8-12h
> - Rotación de piedras = Temperatura sostenida
> 
> **DISEÑO:**
> ```
> ┌─────────────────────────────┐
> │ [Tapa con aislante]         │
> ├─────────────────────────────┤
> │ [Aire caliente]             │
> │ [BANDEJAS KOJI x4]          │ ← Suspendidas
> │ ·························   │ ← Rejilla de madera
> │                             │
> │ [Piedra] [Piedra] [Piedra]  │ ← Piedras calientes 60-70°C
> │ [Aislante: paja + mantas]   │
> └─────────────────────────────┘
>      [Caja de madera]
> 
> DIMENSIONES:
> - 120cm x 80cm x 60cm alto
> - Capacidad: 4 bandejas de 40x60cm
> - Volumen: ~20kg arroz total
> ```

---

> [!abstract]- ### DÍA -6 A -4: CONSTRUCCIÓN
> 
> Ana y Roberto construyen:
> 
> ```
> ✅ Caja de madera (tablas recicladas)
> ✅ Doble pared con paja como aislante
> ✅ Tapa ajustada con manijas
> ✅ 4 bandejas de madera de cedro
> ✅ Rejilla de soporte para bandejas
> ✅ Base metálica para piedras
> ```

---

> [!example]- ### DÍA -3: PRUEBA DEL SISTEMA
> 
> **TEST SIN KOJI (Solo con arroz cocido como masa térmica):**
> 
> ```
> 10:00 - Calientan 6 piedras al fuego (1h)
> 11:00 - Piedras a ~80°C (estimado por tacto)
> 11:15 - Colocan piedras en base
> 11:20 - Colocan bandejas con arroz cocido (medición de peso)
> 11:30 - Cierran incubadora
> 
> MEDICIÓN DE TEMPERATURA:
> - Sin termómetro, usan método de mano:
>   * "Demasiado caliente para tocar" = >50°C
>   * "Tibio cómodo" = ~30-35°C
>   * "Fresco" = <25°C
> 
> RESULTADOS:
> - Hora 0: Interior demasiado caliente (>50°C)
> - Hora 2: Tibio cómodo ✅ (~30-35°C estimado)
> - Hora 8: Aún tibio
> - Hora 12: Enfriándose (~25-28°C estimado)
> - Hora 16: Fresco (<25°C)
> 
> CONCLUSIÓN:
> └─ Necesitan reemplazar piedras cada 10-12h
> └─ Turno día: 08:00
> └─ Turno noche: 20:00
> ```

---

> [!info]- ### DÍA -2: ORGANIZACIÓN DE TURNOS
> 
> **ROTACIÓN DE GUARDIA (48h):**
> 
> ```
> TURNO A (Ana + Roberto):   08:00 - 20:00 Día 1
> TURNO B (Elena + Pedro):   20:00 - 08:00 Noche 1
> TURNO C (María + José):    08:00 - 20:00 Día 2
> TURNO D (Carmen + Luis):   20:00 - 08:00 Noche 2
> TURNO E (Kenji + Ana):     08:00 - 14:00 Día 3 (Cosecha)
> 
> RESPONSABILIDADES:
> - Calentar piedras de reemplazo
> - Rotar piedras cada 10-12h
> - Observar koji cada 4h
> - Documentar en cuaderno comunal
> - Despertar al siguiente turno
> ```

---

> [!note]- ### 🌾 DÍA 1 - VIERNES (INICIO COORDINADO)
> 
> **06:00 - Preparación Masiva:**
> 
> ```
> TODO EL EQUIPO:
> 
> ESTACIÓN 1 (Ana + María):
> └─ Lavar 20kg arroz
> └─ 4 recipientes grandes
> └─ Agua del arroyo limpio
> 
> ESTACIÓN 2 (Roberto + Pedro):
> └─ Recolectar leña (necesitarán mucha)
> └─ Organizar piedras
> 
> ESTACIÓN 3 (Elena):
> └─ Esterilizar paños (hervir 20min)
> └─ Preparar área de trabajo
> 
> ESTACIÓN 4 (Kenji):
> └─ Preparar esporas propagadas
> └─ 40g total (2g por kg arroz)
> └─ Dividir en 4 porciones (una por bandeja)
> ```

---

> [!info]- ### 06:30 - REMOJO
> 
> ```
> ✅ 20kg arroz dividido en 4 recipientes
> ✅ Remojo 10-12h (temperatura fría retrasa absorción)
> ✅ Cubierto con paños limpios
> ```

---

> [!abstract]- ### 18:00 - ESCURRIDO (PRODUCCIÓN EN CADENA)
> 
> **LÍNEA DE PRODUCCIÓN:**
> 
> ```
> [Recipiente remojo] → [Colador grande] → [Toallas absorbentes]
>          ↓                   ↓                    ↓
>     PERSONA 1          PERSONA 2            PERSONA 3
>    (Transfiere)        (Escurre)           (Distribuye)
> 
> DURACIÓN: 90 minutos escurrido
> ```

---

> [!abstract]- ### 19:30 - COCCIÓN AL VAPOR (DESAFÍO MAYOR)
> 
> **PROBLEMA:** Vaporizar 20kg simultáneamente
> 
> **SOLUCIÓN:** Sistema de 4 vaporeras paralelas
> 
> **CONFIGURACIÓN:**
> - 4 ollas grandes sobre estufa comunitaria de leña
> - Cada olla con vaporera improvisada
> - 5kg arroz por vaporera
> - Cocción simultánea
> 
> **COORDINACIÓN:**
> - 2 personas por vaporera (8 personas)
> - Tiempo: 75 minutos
> - Monitoreo constante de fuego
> - Reabastecimiento de agua
> 
> ⏱️ **21:00 - Arroz cocido completo**

---

> [!abstract]- ### 21:00 - ENFRIAMIENTO
> 
> **MÉTODO DE ENFRIAMIENTO INVERNAL:**
> 
> **VENTAJA:** Temperatura ambiente 8°C = Enfriamiento natural rápido  
> **DESVENTAJA:** Puede enfriar DEMASIADO
> 
> **PROCEDIMIENTO:**
> 1. Extienden arroz en 4 bandejas
> 2. Colocan en habitación fresca (no exterior = insectos)
> 3. Remueven cada 5min
> 4. Kenji prueba temperatura con dorso de mano
> 5. Objetivo: "Tibio como piel" = ~35-38°C
> 
> ⏱️ **21:30 - Temperatura correcta alcanzada**

---

> [!quote]- ### 21:30 - INOCULACIÓN (RITUAL COMUNITARIO)
> 
> **IMPORTANTE:** Este momento se vuelve ceremonia
> 
> Kenji reúne a todos (incluso niños observando):
> 
> *"Vamos a darle vida a nuestro alimento.  
> Trabajen con manos limpias y corazón limpio.  
> El koji siente nuestra intención."*
> 
> **PROCESO:**
> - Cada bandeja inoculada por 2 personas
> - Kenji supervisa distribución de esporas
> - Mezcla exhaustiva, con cuidado
> - Silencio respetuoso durante el trabajo
> 
> ⏱️ **22:00 - 4 bandejas inoculadas**

---

> [!abstract]- ### 22:00 - CARGA DE INCUBADORA
> 
> **PREPARACIÓN FINAL:**
> 
> 1. Piedras calentadas a máximo (1.5h al fuego)
> 2. Colocadas en base con pinzas de herrero
> 3. Rejilla instalada sobre piedras
> 4. 4 bandejas cargadas
> 5. Paños húmedos sobre cada bandeja
> 6. Recipientes con agua (humedad)
> 7. Tapa cerrada
> 
> **TEST DE MANO:**
> - Kenji coloca mano 10 segundos en interior
> - "Caliente pero tolerable" = Correcto
> - Si quemara = Demasiado caliente

---

> [!info]- ### 22:30 - TURNO NOCTURNO INICIA
> 
> Elena + Pedro toman el mando:
> 
> **INSTRUCCIONES DE KENJI:**
> 
> *"No abran hasta las 02:00 (4h).  
> Si la tapa está tibia al tacto = OK.  
> Si está fría = Problema, despiértenme.  
> Preparen piedras de reemplazo para las 08:00."*
> 
> Todos los demás a dormir.

---

> [!note]- ### 🌙 NOCHE 1 - TURNO CRÍTICO
> 
> **02:00 - Primera Revisión Nocturna:**
> 
> Elena y Pedro:
> 
> **PROTOCOLO SIN TERMÓMETRO:**
> 
> 1. **Tocan tapa de incubadora:**
>    └─ Tapa tibia ✅
> 
> 2. **Abren cuidadosamente:**
>    └─ Ola de calor sale (buen signo)
> 
> 3. **OLFATO:**
>    └─ Aroma dulce muy ligero
>    └─ Sin olores raros ✅
> 
> 4. **TEST DE MANO sobre bandeja:**
>    └─ Colocan mano 5cm sobre arroz
>    └─ Se siente tibio
>    └─ "Como mano cerca de vela" ✅
> 
> 5. **VISUAL:**
>    └─ Sin cambios (normal a las 4h)
> 
> 6. Cierran nuevamente
> 
> **DECISIÓN:** Todo correcto, continuar

---

> [!info]- ### 06:00 - PREPARACIÓN DE RELEVO
> 
> Pedro calienta piedras de reemplazo:
> - Fuego encendido a las 05:30
> - 6 piedras nuevas calentándose
> - Piedras viejas saldrán a las 08:00

---

> [!abstract]- ### 08:00 - CAMBIO DE TURNO + ROTACIÓN DE PIEDRAS
> 
> **TURNO C (María + José) toma control**
> 
> **PROCEDIMIENTO DE ROTACIÓN:**
> 
> 1. Calientan piedras (YA preparadas por Pedro)
> 2. Sacan bandejas de koji RÁPIDO
> 3. Colocan temporalmente en mesa
> 4. Con pinzas, RETIRAN piedras frías
> 5. COLOCAN piedras calientes nuevas
> 6. REGRESAN bandejas de koji
> 7. **TODA LA OPERACIÓN: <5 minutos** (Para no perder calor)
> 
> **TEST DE TEMPERATURA:**
> └─ Interior aún tibio ✅

---

> [!success]- ### 08:30 - OBSERVACIÓN (24H DESDE INICIO)
> 
> María levanta paño de una bandeja:
> 
> **👁️ VISUAL:**
> - ¡Micelio visible! ✅
> - Cobertura ~40%
> - Color blanco correcto
> - Bordes menos densos (esperado)
> 
> **👃 OLFATO:**
> - Aroma dulce más fuerte
> - Afrutado claro
> 
> **DECISIÓN DE KENJI (llamado para consulta):**
> 
> *"Perfecto. No toquen más, solo observen.  
> Siguiente rotación de piedras: 20:00"*

---

> [!success]- ### ✅ DÍA 2-3 - COSECHA EXITOSA
> 
> **DÍA 2, 20:00 - Segunda Rotación de Piedras:**
> ```
> ✅ Ejecutada por Turno D sin problemas
> ✅ Koji denso, cobertura 80%
> ✅ Aroma intenso a champiñón + nuez
> ```
> 
> **DÍA 3, 08:00 - Tercera y Última Rotación:**
> ```
> ✅ Turno E (Kenji supervisa)
> ✅ Koji cobertura 95%
> ✅ Manchas amarillo-verdosas ligeras (esporulación)
> ```

---

> [!success]- ### DÍA 3, 12:00 - COSECHA
> 
> **TODA LA COMUNIDAD SE REÚNE:**
> 
> Kenji abre incubadora ceremonialmente.
> 
> **RESULTADO:**
> 
> 🎉 **20kg arroz seco → 28kg koji fresco**  
> 🎉 **Color blanco-crema perfecto**  
> 🎉 **Aroma complejo y profundo**  
> 🎉 **Textura aterciopelada**
> 
> **PRUEBA DE DULZURA (frente a todos):**
> └─ Kenji mastica koji crudo  
> └─ Sonrisa amplia  
> └─ *"Está perfecto. Dulce como debe ser."*
> 
> **CELEBRACIÓN:**
> └─ Aplausos  
> └─ Niños tocan el koji (con manos limpias)  
> └─ Fotos grupales  
> └─ Agradecimiento ritual

---

> [!info]- ### USO DEL KOJI COMUNITARIO
> 
> **28kg koji fresco dividido:**
> 
> - **25kg** → Miso comunitario (fermentación 12-18 meses)
> - **2kg** → Shio-koji (distribución inmediata a familias)
> - **1kg** → RESERVA DE ESPORAS (dejar madurar 72h)

---

> [!success]- ### 🏘️ LECCIONES DEL KOJI COMUNITARIO
> 
> **1. Escala Requiere Sistema, No Solo Receta:**  
> *"No puedes multiplicar un lote pequeño x40 y esperar que funcione. Necesitas rediseñar TODO el proceso."* - Kenji
> 
> **2. Tecnología Baja ≠ Imposible:**  
> *"Sin termómetros, sin electricidad, en invierno. Y aún así: koji perfecto. La observación cuidadosa reemplaza instrumentos."* - Elena
> 
> **3. División del Trabajo Multiplica Capacidad:**  
> *"Ninguno de nosotros podría vigilar koji 48h seguidas. Pero entre 8 personas, es fácil."* - Ana
> 
> **4. El Koji Une Comunidades:**  
> *"Este lote no es solo alimento. Es confianza, es identidad, es resistencia."* - Roberto
> 
> **5. Documentar Para Próxima Generación:**  
> *"Elena escribió cada paso. Los niños que observaron hoy serán los koji-makers de mañana."* - Kenji

---

> [!tip]- ### APLICACIÓN POST-COLAPSO
> 
> **SI TU COMUNIDAD NECESITA KOJI A ESCALA:**
> 
> ```
> ✅ Planificación mínima 1 semana
> ✅ Equipo de 5-8 personas comprometidas
> ✅ Sistema de incubación probado ANTES
> ✅ Turnos de 12h (sostenible)
> ✅ Documentación escrita paso a paso
> ✅ Celebrar el éxito (moral comunitaria)
> ✅ Propagar esporas (nunca depender de externo)
> 
> RECORDAR:
> "El koji más grande del mundo puede fallar sin coordinación.
> El koji más pequeño puede alimentar muchos si se comparte."
> ```

---

> [!note]- ## 📈 SECCIÓN 8: MÉTRICAS DE ÉXITO
> 
> ### 8.1 Sistema de Evaluación Integral
> 
> **Tabla de Puntuación de Koji (0-100 puntos)**
> 
> | CRITERIO | PESO | MÉTODO DE EVALUACIÓN | PUNTUACIÓN MÁXIMA |
> |----------|------|----------------------|-------------------|
> | **Apariencia Visual** | 25% | Inspección directa | 25 pts |
> | **Perfil Aromático** | 20% | Olfato entrenado | 20 pts |
> | **Potencia Enzimática** | 30% | Tests funcionales | 30 pts |
> | **Textura y Penetración** | 15% | Tacto y corte | 15 pts |
> | **Viabilidad de Almacenamiento** | 10% | Proyección de duración | 10 pts |

---

> [!abstract]- ### 8.1.1 APARIENCIA VISUAL (25 PUNTOS)
> 
> **👁️ CRITERIOS DETALLADOS**
> 
> **A. Cobertura de Micelio (10 puntos)**
> 
> ```
> 10 pts: 95-100% superficie cubierta uniformemente
> 8 pts:  85-94% cubierta, pequeños parches descubiertos
> 6 pts:  70-84% cubierta, distribución irregular
> 4 pts:  50-69% cubierta, grandes áreas descubiertas
> 2 pts:  30-49% cubierta, crecimiento muy parcheado
> 0 pts:  <30% cubierta o crecimiento fallido
> ```
> 
> **Cómo medir sin herramientas:**
> 
> ```
> MÉTODO DE CUADRÍCULA MENTAL:
> 
> Divide la bandeja mentalmente en 20 cuadrados (4x5)
> 
> Cuenta cuántos cuadrados tienen >50% micelio:
> 
> 20/20 = 100% cobertura → 10 pts
> 18/20 = 90% cobertura → 9 pts
> 15/20 = 75% cobertura → 6 pts
> 10/20 = 50% cobertura → 4 pts
> ```

---

> [!abstract]- ### B. COLOR (8 PUNTOS)
> 
> ```
> 8 pts:  Blanco puro nieve, uniforme
> 7 pts:  Blanco-crema, uniforme
> 6 pts:  Blanco con manchas amarillo-verdosas <20% (esporulación leve)
> 4 pts:  Cremoso-amarillento generalizado (sobre-maduro)
> 2 pts:  Gris-marrón en zonas (estrés térmico)
> 0 pts:  Cualquier verde, negro, rosa, naranja → DESCARTE
> ```
> 
> **Luz natural es esencial:**
> - Evalúa bajo luz de día (no artificial)
> - Sombras pueden ocultar colores incorrectos
> - Inspecciona desde múltiples ángulos

---

> [!abstract]- ### C. DENSIDAD Y UNIFORMIDAD (7 PUNTOS)
> 
> ```
> 7 pts:  Micelio denso como terciopelo, altura uniforme
> 6 pts:  Denso pero con variaciones de altura
> 5 pts:  Moderadamente denso, zonas más dispersas
> 3 pts:  Fino, transparente en algunas zonas
> 1 pt:   Muy disperso, granos visibles fácilmente
> 0 pts:  Sin densidad apreciable
> ```
> 
> **Test visual de densidad:**
> 
> ```
> Observa los granos de arroz:
> 
> NO VISIBLES (totalmente cubiertos):     7 pts
> APENAS VISIBLES (micelio translúcido):  5 pts
> CLARAMENTE VISIBLES:                    3 pts
> COMPLETAMENTE EXPUESTOS:                0 pts
> ```

---

> [!tip]- ### 💡 ESTÁNDAR DE ORO VISUAL
> 
> Un koji de 23-25 puntos visuales luce como:
> 
> - "Pastel de nieve recién caído"
> - "Terciopelo blanco ininterrumpido"
> - "Algodón comprimido"
> 
> **Escala de referencia:**
> - Si puedes leer letras a través del micelio → <5 puntos
> - Si parece niebla sobre los granos → 5-10 puntos
> - Si parece pintura blanca espesa → 15-20 puntos
> - Si parece nieve compactada → 20-25 puntos

---

