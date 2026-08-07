---
id: KIR-06
titulo: Orientación y Navegación Básica
subtitulo: Encontrar el camino sin instrumentos modernos
tipo: Kit de Intervención Rápida
capitulo: KIR
seccion: KIR-06
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-05-29
prioridad: ALTA
nivel_criticidad: IMPORTANTE
complejidad: Intermedio
dificultad: Media
nivel_riesgo: Medio
categorias:
  - Emergencia Inmediata
  - Navegación
  - Orientación
  - Supervivencia
tags:
  - piedra-rosetta
  - kit-intervencion-rapida
  - navegacion
  - orientacion
  - norte
  - estrellas
  - sol
  - brujula
  - latitud-cero
  - sol-cenital
  - cruz-del-sur
  - circulo-del-perdido
  - protocolo-stop
  - viento-dominante
  - pluma-radiactiva
  - movimiento-discreto
  - paso-metrico
  - reloj-brujula
alias:
  - Navigation Basics
  - Orientación de Emergencia
  - Encontrar el Norte
conexiones:
  padre: []
  hermanas:
    - "[[KIR-00]]"
    - "[[KIR-01]]"
    - "[[KIR-02]]"
    - "[[KIR-03]]"
    - "[[KIR-04]]"
    - "[[KIR-05]]"
    - "[[KIR-07]]"
    - "[[KIR-08]]"
  hijas:
    - "[[NPE-KIR-06.1]]"
    - "[[NPE-KIR-06.2]]"
    - "[[NPE-KIR-06.3]]"
    - "[[NTA-KIR-06.1]]"
    - "[[NTA-KIR-06.2]]"
    - "[[NTR-KIR-06.1]]"
    - "[[NPE-KIR-06.4]]"
    - "[[NPE-KIR-06.5]]"
    - "[[NPE-KIR-06.6]]"
    - "[[NPE-KIR-06.7]]"
    - "[[NPE-KIR-06.8]]"
    - "[[NTA-KIR-06.3]]"
    - "[[NTA-KIR-06.4]]"
    - "[[NTA-KIR-06.5]]"
    - "[[NTA-KIR-06.6]]"
    - "[[NTA-KIR-06.7]]"
    - "[[NTR-KIR-06.2]]"
    - "[[NTR-KIR-06.3]]"
    - "[[NTR-KIR-06.4]]"
protocolo_padre: ""
prerequisitos:
  - "[[KIR-00]]"
conceptos_relacionados:
  - "[[PC-14.1 Navegación Terrestre sin Instrumentos]]"
  - "[[CON-91]]"
  - "[[CON-92]]"
usado_en:
  - "[[PC-16.0]]"
advertencia: |
  ╔══════════════════════════════════════════════════════════════════╗
  ║  🧭 REGLA DE ORO DE LA NAVEGACIÓN:                              ║
  ║  Si está perdido y no sabe hacia dónde ir, QUÉDESE EN LUGAR.    ║
  ║  Moverse sin orientación empeora la situación.                  ║
  ║                                                                  ║
  ║  EXCEPCIONES para moverse:                                      ║
  ║  • Peligro inminente en ubicación actual                        ║
  ║  • Certeza de dirección correcta                                ║
  ║  • Seguir agua o sendero claro hacia abajo/civilización         ║
  ╚══════════════════════════════════════════════════════════════════╝
contexto_aplicacion: |
  Técnicas básicas para determinar dirección y mantener rumbo
  cuando no hay GPS, brújula, o mapas. Cubre métodos solares,
  estelares, y señales naturales. Ecuador está en el ecuador,
  lo que afecta algunas técnicas de navegación.
ambito_geografico:
  zona_primaria: Ecuador
  zonas_aplicacion:
    - Todo Ecuador (con consideraciones especiales por latitud ecuatorial)
  clima_optimo: {}
requerimientos:
  tiempo_total: Variable
  tiempo_estimado: 5-30 minutos para determinar dirección
  personas_requeridas: 1
  materiales_criticos: []
  herramientas:
    - Palo recto (para método de sombra)
  conocimientos_previos: []
relevancia_supervivencia:
  justificacion: |
    Saber orientarse permite movimiento con propósito hacia
    seguridad, agua, o civilización. En Ecuador, la posición
    ecuatorial hace que el sol esté casi vertical, lo que
    requiere técnicas adaptadas.
  valor_estrategico:
    - Movimiento direccional con propósito
    - Evitar caminar en círculos
    - Llegar a puntos de rescate
  tiempo_implementacion: 5-30 minutos
  vida_util: Permanente (conocimiento)
riesgos_principales:
  - Orientación incorrecta
  - Agotamiento por movimiento sin rumbo
  - Alejarse más de la seguridad
  - No aplicar correcciones por latitud ecuatorial
bibliografia:
  - Navegación Terrestre (Ejército)
  - Celestial Navigation Primer
fuentes_tradicionales: Conocimiento de navegación de pueblos amazónicos
bibliografia_detectada:
  - BradleyRL_2010
---

> [!summary]- 📑 Contenido de Esta Nota
>
> ````text
> toc
> min_depth: 1
> max_depth: 3
> ````

## 🎯 RESUMEN EJECUTIVO

> [!tip]-
>
> ````text
> NAVEGACIÓN SIN TECNOLOGÍA - CONCEPTOS CLAVE:
> ═══════════════════════════════════════════════════════════
>
> 1. ANTES DE MOVERTE:
>    • ¿Sabes a dónde vas?
>    • ¿Tienes razón para moverte?
>    • A veces quedarse es mejor que caminar sin rumbo
>
> 2. ENCONTRAR DIRECCIÓN:
>    • Sol: Sale por el ESTE, se pone por el OESTE
>    • Estrellas: Cruz del Sur visible en Ecuador
>    • Reloj analógico: Puede usarse como brújula
>
> 3. SEÑALES NATURALES:
>    • Ríos fluyen hacia el mar/valles
>    • Seguir ríos lleva a civilización (generalmente)
>    • Musgo NO es indicador confiable en trópicos
>
> 4. REGLA FUNDAMENTAL:
>    • Si estás perdido y no sabes a dónde ir:
>      QUÉDATE DONDE ESTÁS
>    • Es más fácil que te encuentren si no te mueves
>
> ═══════════════════════════════════════════════════════════
> ````


> [!danger] DOCTRINA DUAL DE NAVEGACIÓN — LEE ANTES DE DAR EL PRIMER PASO
> Este KIR cubre dos escenarios opuestos:
> 
> | Escenario | Doctrina |
> |---|---|
> | **TÉRMICO** (perdido en monte, sismo, evacuación común) | Moverse de día, hacia agua, ríos abajo, hacia civilización, visible |
> | **NUCLEAR** (fallout activo) | **NO moverse 48 h. Después, moverse CONTRA-VIENTO de la pluma, de noche, oculto, lejos de civilización (saqueo)** |
> 
> **Reglas inversas más críticas:**
> 
> | Bushcraft (este KIR) | Nuclear (RSAF) |
> |---|---|
> | "Sigue el río hacia abajo, llega a poblado" | El río **baja al valle = donde se acumula fallout** y donde se concentran saqueadores. **Sube ladera, no bajes.** |
> | "Pueblos = seguridad" | Pueblos = epicentros de saqueo y enfermedad semanas 2–8. **Aléjate de centros urbanos.** |
> | "Camina de día para ver" | **Camina al amanecer (5–7 a.m.) o atardecer (17–18 h)**: te ven menos, hay menos polvo en suspensión. |
> | "Brújula = norte confiable" | Brújula puede haber sido **alterada por pulso EM** o por masas metálicas del refugio. **Verifica con sol/sombra antes de confiar.** |
> 
> **Pregunta de cateo antes de salir a navegar:**
> - ¿Hubo destello/hongo/ceniza/colapso radial?
>   - **NO →** sigue este KIR-06 normal.
>   - **SÍ →** salta a la sección **"FASE NUCLEAR: NAVEGACIÓN BAJO FALLOUT"** más abajo. NO te muevas sin haberla leído.

## ☀️ ENCONTRAR EL NORTE CON EL SOL

> [!info]-
>
> ````text
> MÉTODO DEL PALO Y SOMBRA:
> ═══════════════════════════════════════════════════════════
>
> MATERIALES: Un palo recto, 2 piedras, tiempo (20+ min)
>
> PROCEDIMIENTO:
>
> 1. Clavar palo vertical en suelo plano
>
> 2. Marcar punta de la sombra con piedra (marca 1)
>
>          palo
>           │
>           │
>           │● sombra
>           │
>    ▓▓▓▓▓▓▓│▓▓▓▓▓▓▓▓▓▓
>           ○ marca 1
>
> 3. Esperar 15-20 minutos
>
> 4. Marcar nueva posición de sombra (marca 2)
>
>          palo
>           │
>           │
>           │    ● nueva sombra
>           │
>    ▓▓▓▓▓▓▓│▓▓▓▓▓▓▓▓▓▓
>           ○         ○
>        marca 1    marca 2
>
> 5. Trazar línea entre las dos marcas
>
>    • Marca 1 = OESTE
>    • Marca 2 = ESTE
>    • Perpendicular = NORTE-SUR
>
>          N
>          ↑
>          │
>    O ←───┼───→ E
>          │
>          ↓
>          S
>
> ⚠️ EN ECUADOR (hemisferio sur parte del año):
>    El sol puede estar al norte o al sur según época
>    Este método indica ESTE-OESTE confiablemente
>
> ═══════════════════════════════════════════════════════════
> ````


## 🌐 EL FACTOR ECUADOR: NAVEGAR EN LATITUD 0°

> [!warning] LO QUE LOS MANUALES INTERNACIONALES NO TE DICEN
> Ecuador está **literalmente sobre el ecuador terrestre**. Esto **rompe** varias técnicas de navegación clásicas que asumen latitudes medias.
> 
> ### Problema 1 — El sol pasa por el cénit
> Dos veces al año (alrededor del **21 de marzo** y el **23 de septiembre**, equinoccios), el sol al mediodía está **directamente encima** y **NO proyecta sombra**.
> 
> - El método del palo y sombra **NO funciona ±30 días alrededor de esas fechas, en la franja horaria 11:30–13:30**.
> - **Solución:** úsalo **antes de las 11 a.m. o después de las 14 h** cuando la sombra es larga y clara.
> - El resto del año el sol está al norte (abril–septiembre) o al sur (octubre–marzo), pero **muy poco inclinado**: las sombras siguen siendo cortas al mediodía.
> 
> ### Problema 2 — Posición del sol según mes
> 
> | Mes | Sol al mediodía está al... | Sombra apunta al... |
> |---|---|---|
> | Diciembre–Febrero | Sur (más marcado en dic) | **NORTE** |
> | Marzo / Septiembre (equinoccios) | Cénit (sin sombra) | — |
> | Abril–Agosto | Norte (más marcado en jun) | **SUR** |
> | Octubre–Noviembre | Sur (suave) | NORTE |
> 
> **Regla mnemotécnica andina:** *"En diciembre la sombra mira a Quito (norte); en junio mira a Cuenca (sur)."*
> 
> ### Problema 3 — La Cruz del Sur muy baja
> En Quito (0° latitud), la Cruz del Sur **apenas se eleva sobre el horizonte sur**. En la Costa y Amazonía, queda **casi pegada al horizonte**, oculta por árboles, niebla o cerros.
> 
> - **Ventaja:** cuando es visible, el método de extender el eje × 4,5 da una dirección SUR **muy precisa** porque el SUR está casi exactamente en el horizonte.
> - **Desventaja:** muchas noches no la verás. Aprende referencias alternativas.
> 
> ### Problema 4 — La Estrella Polar NO se ve
> Polaris (estrella del norte usada en hemisferio norte) está **debajo del horizonte o pegada a él** en Ecuador. **No la uses como referencia jamás** — incluso si crees verla, es otra estrella.
> 
> ### Referencias estelares útiles en Ecuador (todo el año)
> - 🌟 **Orión** (visible nov–abril): el cinturón de 3 estrellas alineadas sale por el **ESTE** y se pone por el **OESTE** casi exactamente. Sirve de brújula estelar fiable.
> - 🌟 **Las Pléyades** (visible nov–marzo): también salen por el este.
> - 🌟 **Escorpión** (visible may–sep): su "aguijón" apunta hacia el SUR cuando está alto.
> - 🌙 **Luna creciente:** los "cuernos" apuntan hacia arriba/al sur en latitudes ecuatoriales (no como en hemisferio norte donde apuntan al sur clarito). Indicador débil, úsalo solo con confirmación.


## 🧭 MÉTODOS ANALÓGICOS ADICIONALES DE CAMPO

### Reloj Analógico como Brújula (Ecuador)

> [!info] CÓMO USAR UN RELOJ DE MANECILLAS COMO BRÚJULA
> En latitudes medias se apunta la manecilla horaria al sol y se divide a la mitad para encontrar el norte/sur. **En Ecuador la regla es distinta:**
> 
> 1. Coloca el reloj horizontal, con la cara hacia arriba.
> 2. Apunta la **manecilla horaria** hacia el sol.
> 3. **Latitud 0° (Quito, Costa, Amazonía):**
>    - Antes del mediodía: el sol está al ESTE, la manecilla apunta al E.
>    - Después del mediodía: el sol está al OESTE, la manecilla apunta al O.
>    - **El 12 del reloj NO indica norte automáticamente** — eso es regla de hemisferio norte.
> 4. **Punto fijo confiable:** el sol cruza directamente sobre tu cabeza al mediodía solar (cerca de 12:15 hora local en Quito por huso UTC-5). Antes = E, después = O. **De ahí se deduce N y S por perpendicular.**
> 
> **Si tu reloj es digital:** dibuja un reloj analógico en el piso con la hora actual, planta un palito en el centro, apunta la "manecilla horaria" imaginaria al sol.

### Aguja Imantada Flotante (Brújula Improvisada)

> [!tip] BRÚJULA DE EMERGENCIA EN 5 MINUTOS
> **Materiales:** aguja de coser o alfiler, imán pequeño (de altavoz, refrigerador, audífonos), corcho/hoja/papel, recipiente con agua quieta.
> 
> 1. Frota la aguja **50–100 veces en el mismo sentido** contra el imán (o contra tu cabello con fuerza si no hay imán, técnica menos confiable).
> 2. Coloca la aguja sobre el corcho/hoja flotando en el agua quieta.
> 3. La aguja girará y se alineará **norte-sur magnético**.
> 4. **Verifica con sol/sombra** cuál extremo es el norte (no asumas).
> 
> ⚠️ Esta brújula es **muy sensible a masas metálicas cercanas** (clavos, vigas, refugio metálico, vehículos). Aléjate 3 m de cualquier metal antes de leer.

### Método de la Mano para Medir Azimut

> [!info] CUÁNTOS GRADOS DE ARCO SIN TRANSPORTADOR
> Con el brazo extendido al horizonte:
> 
> | Gesto | Grados horizontales |
> |---|---|
> | Ancho de un dedo | ~2° |
> | Tres dedos juntos | ~5° |
> | Puño cerrado | ~10° |
> | Mano abierta (pulgar a meñique extendido) | ~20° |
> 
> **Aplicación:** "el sol está a 3 puños sobre el horizonte" = 30° de altura → faltan ~2 h para que se ponga (el sol baja ~15°/hora cerca del ecuador).

### Conteo de Pasos (Paso Métrico)

> [!info] MEDIR DISTANCIA SIN HUINCHA
> Antes de cualquier marcha, **calibra tu paso doble** (un paso doble = pie izquierdo + pie derecho):
> 
> 1. Marca 100 metros en terreno plano (longitud conocida o pasos previamente medidos).
> 2. Camina natural, cuenta cada vez que toca el pie derecho.
> 3. Anota: en 100 m yo doy ____ pasos dobles.
> 
> **Promedios ecuatorianos:**
> - Adulto mujer: 60–66 pasos dobles / 100 m
> - Adulto hombre: 55–62 pasos dobles / 100 m
> - En subida andina: súmale 30% al conteo
> - En selva amazónica densa: súmale 50%
> 
> **Uso en marcha:** lleva un guijarro en el bolsillo izquierdo. Cada vez que llegas a 100 pasos dobles, lo pasas al bolsillo derecho. Al final de la jornada cuentas guijarros y multiplicas. **Te dice si caminaste 3 km o 7 km — diferencia entre acertar el refugio o no.**

### Horas de Luz por Mes en Ecuador

> [!info] EL ECUADOR TIENE LUZ CONSTANTE — 12 H ± 5 MIN TODO EL AÑO
> A diferencia de otros países, **siempre tienes ~6 a.m. amanecer y ~6 p.m. atardecer**, con variación máxima de 10 min al año.
> 
> | Mes | Amanecer aprox | Atardecer aprox | Horas de luz |
> |---|---|---|---|
> | Enero | 06:15 | 18:30 | 12 h 15 m |
> | Marzo (equinoccio) | 06:10 | 18:15 | 12 h 05 m |
> | Junio | 06:00 | 18:20 | 12 h 20 m |
> | Septiembre (equinoccio) | 06:10 | 18:15 | 12 h 05 m |
> | Diciembre | 06:00 | 18:15 | 12 h 15 m |
> 
> **Regla operativa:** si saliste a las 8 a.m., tienes ~10 horas de luz. **Reserva 3 horas para refugio antes del anochecer** → distancia máxima caminable = 7 h × velocidad de tu terreno. **Nunca camines en oscuridad sin necesidad.**

## ⭐ NAVEGACIÓN NOCTURNA

> [!info]-
>
> ````text
> LA CRUZ DEL SUR - VISIBLE EN ECUADOR:
> ═══════════════════════════════════════════════════════════
>
> La Cruz del Sur apunta hacia el SUR
>
> CÓMO ENCONTRARLA:
>
> 1. Buscar cuatro estrellas en forma de cruz
> 2. Dos estrellas brillantes "apuntando" a la cruz (punteros)
>
>           ★ (Alpha Centauri)
>          ╱
>         ★ (Beta Centauri)
>        ╱
>       ╱
>      ★─────★  ← brazo corto
>          │
>          │
>          ★    ← estrella inferior
>          │
>          ↓
>         SUR
>
> ENCONTRAR EL SUR:
> 1. Extender el eje largo de la cruz 4.5 veces su longitud
> 2. Bajar perpendicular al horizonte
> 3. Ese punto del horizonte es el SUR
>
> ═══════════════════════════════════════════════════════════
> ````

## 🏔️ SEÑALES DEL TERRENO

> [!info]-
>
> ````text
> SEGUIR AGUA:
> ═══════════════════════════════════════════════════════════
>
> REGLA: El agua fluye hacia abajo, hacia valles, hacia el mar
>
>   MONTAÑA
>      ⛰️
>       ╲
>        ╲  quebrada
>         ╲
>          ╲
>      ═════╲═════  río
>             ╲
>              ╲
>               ╲  río más grande
>                ╲
>                 ↓
>               VALLE / MAR
>
> • Seguir ríos/quebradas generalmente lleva a pueblos
> • Los pueblos se establecen cerca del agua
> • En emergencia, caminar río ABAJO
>
> ⚠️ CUIDADO:
> • Caminar junto al río, no dentro (obstáculos)
> • Ríos pueden llevar a zonas inaccesibles (cañones)
> • En Amazonía, ríos pueden estar lejos de pueblos
>
> ═══════════════════════════════════════════════════════════
> ````


## 🗺️ NAVEGACIÓN POR BIOMA ECUATORIANO

### 🏖️ COSTA (Guayas, Manabí, Esmeraldas, El Oro)

> [!info] CARACTERÍSTICAS Y TRUCOS
> - **Terreno mayormente plano** → la confusión es por falta de referencias, no por relieve.
> - **Brisa diaria:** sopla del mar (SW–W) a la tierra entre 10 a.m. y 6 p.m.; se invierte de noche (tierra al mar). Sirve de "brújula del olfato" — si sientes olor a sal en la cara de día, **el mar está detrás del viento**.
> - **Niebla matinal (garúa costera, may–oct):** anula toda referencia visual. **Quédate quieto hasta que se disipe (8–10 a.m.)**, no camines en garúa cerrada.
> - **Manglares:** parecen iguales en todas direcciones. **Marca tu ruta con cortes en la corteza** (un corte = "ida", dos cortes = "regreso").
> - **Ruta de vuelta a poblado:** sigue el río principal hacia su desembocadura, ahí casi siempre hay caserío de pescadores.

### ⛰️ SIERRA (Pichincha, Cotopaxi, Azuay, etc.)

> [!warning] EL DESORIENTADOR MÁS GRANDE: LOS VALLES INTERANDINOS
> - **Los valles andinos corren en su mayoría N–S** (el "callejón interandino"), pero **localmente pueden parecer E–O**: confías en la cara del cerro y caminas perpendicular al rumbo real.
> - **Regla del valle:** si estás en el callejón interandino y bajas por un río, **probablemente vas al norte o al sur, no al este o al oeste**. Verifica con el sol.
> - **Volcanes como puntos de referencia:** memoriza la silueta de los grandes (Pichincha al O de Quito, Cotopaxi al S, Cayambe al NE, Chimborazo al SO de Riobamba). En día claro **un volcán = una dirección absoluta**.
> - **Páramo (>3500 m):** **niebla repentina** anula todo. Si entras a páramo, ten brújula imantada o sigue exactamente la huella de ida.
> - **NO bajes por barrancos.** En Sierra, "abajo" no siempre es "al pueblo": muchos barrancos terminan en quebrada sin salida. **Cumbres o filos de loma > fondos de valle** para movilidad y orientación.

### 🌳 AMAZONÍA (Napo, Pastaza, Sucumbíos)

> [!danger] EL BIOMA MÁS PELIGROSO PARA NAVEGAR
> - **Dosel selvático bloquea sol y estrellas.** Pasarás horas sin referencia celestial.
> - **Densidad vegetal:** caminas 1 km en 2 horas. No subestimes el tiempo.
> - **Todos los árboles parecen iguales** — el cerebro pierde referencias y empieza el círculo del perdido en <2 h.
> - **Ríos:** son tu mejor amigo. **Caminar paralelo a un río, río abajo, lleva a casi cualquier poblado kichwa, shuar o achuar**, aunque tome días.
> - **NO cruces el río** salvo necesidad extrema (corrientes, anacondas, caimanes, no podrás regresar).
> - **Marcas de ruta obligatorias:** un machete-corte cada 20 pasos en árbol del lado de tu mano dominante. Sin esto te pierdes en 30 minutos.
> - **Sonidos para orientarte:**
>   - 🐓 **Gallos al amanecer** = comunidad humana a <2 km en línea recta.
>   - 🪓 **Hacha o motosierra** = humanos a <5 km.
>   - 🛶 **Motor fuera de borda** = río navegable a <10 km.
>   - 🦜 **Bandadas de guacamayos al atardecer** = vuelan hacia su dormidero, suelen seguir el río principal.
> - **De noche:** NO camines. Linterna atrae insectos y ojos brillantes (felinos, caimanes). Refugio elevado, esperar amanecer.

## 📋 CHECKLIST DE NAVEGACIÓN

> [!info]-
>
> ````text
> ANTES DE MOVERTE:
> ═══════════════════════════════════════════════════════════
>
> □ ¿Tengo una razón clara para moverme?
> □ ¿Sé en qué dirección voy?
> □ ¿Tengo agua y recursos para el viaje?
> □ ¿Dejé señales de hacia dónde voy?
>
> SI ESTÁS PERDIDO:
> □ DETENTE - No sigas caminando sin rumbo
> □ PIENSA - ¿Cuándo perdiste el camino?
> □ OBSERVA - ¿Hay señales de civilización?
> □ DECIDE - ¿Quedarte o moverte?
>
> REGLA: Si no sabes a dónde vas, quedarte es mejor
>
> ═══════════════════════════════════════════════════════════
> ````


## 🧠 ANCLAJE PSICOLÓGICO DEL PERDIDO

> [!warning] EL CÍRCULO DEL PERDIDO — POR QUÉ CAMINAS EN REDONDO
> Sin referencia visual fija, **el cuerpo humano se desvía lateralmente** porque las piernas no son perfectamente simétricas (una empuja un poco más que la otra). El resultado: **caminas en círculos de ~700 m a 1 km de diámetro** sin darte cuenta.
> 
> Esto se ha medido: personas con los ojos vendados o en niebla densa terminan en círculo en menos de 1 hora.
> 
> **Cómo romper el círculo:**
> 1. **Alinea TRES puntos** en tu dirección de marcha (un árbol cercano, uno medio, uno lejano).
> 2. Camina hacia el cercano. Cuando lo pases, alinea de nuevo tres puntos.
> 3. **Repite cada 50–100 m.**
> 4. Si vas con compañero: **uno va adelante, el otro lo guía con "más a la izquierda / más a la derecha"** para mantenerlo en línea recta. **Roten cada 1 km.**

> [!danger] PROTOCOLO STOP — CUANDO TE SIENTES PERDIDO
> El pánico del perdido produce decisiones catastróficas (correr, abandonar mochila, gritar hasta perder voz). Combátelo así:
> 
> | Letra | Acción | Tiempo |
> |---|---|---|
> | **S** | **Sit down / SIÉNTATE.** Literalmente, suelo o tronco. Bebe un sorbo de agua. | 1 min |
> | **T** | **Think / PIENSA.** ¿Cuándo y dónde dejé de reconocer el terreno? ¿Cuánto llevo perdido (no estimes, mira el sol)? ¿Cuánta agua y luz me queda? | 5 min |
> | **O** | **Observe / OBSERVA.** Mira en 360° y arriba. ¿Qué punto alto veo? ¿Qué dirección lleva el agua? ¿De qué lado está el sol? ¿Hay humo? | 5 min |
> | **P** | **Plan / PLANEA.** Decide: **quedarse o moverse**. Si no tienes dirección con 80%+ de certeza → quedarse. Si te mueves → marca este punto con piedras apiladas (cairn) y rumbo claro. | 5 min |
> 
> **Mantra del perdido:** *"Perderme no me mata. Correr perdido sí me mata. Yo me siento, yo pienso, yo decido."*

> [!tip] ANCLAJE FAMILIAR PARA NIÑOS PERDIDOS
> Si llevas niños y se separan: enseña ANTES estas 3 reglas:
> 1. **"Si me pierdo, me quedo donde estoy y abrazo el árbol más grande que vea."** (Reduce área de búsqueda 90%.)
> 2. **"Si oigo voces, grito de vuelta. No me escondo aunque tenga miedo."**
> 3. **"No bebo agua de río ni como nada del bosque."**
> 
> Decide ANTES del evento un **silbato por niño** (3 silbatazos = "estoy aquí").


## 🔴 FASE NUCLEAR: NAVEGACIÓN BAJO FALLOUT

### N.1 Reglas Inversas Resumidas

> [!danger] TODO LO BUSHCRAFT SE INVIERTE
> | Bushcraft (este KIR) | Nuclear (RSAF) |
> |---|---|
> | Moverse de día, visible | **Moverse al amanecer/atardecer, oculto** |
> | Seguir río abajo a poblado | **Subir ladera, lejos de poblado y de valle** |
> | Buscar humo de pueblo | **Huir del humo (saqueadores o víctimas en colapso)** |
> | Atajar por sendero | **Tomar ruta indirecta contra-viento de pluma** |
> | Brújula y mapa modernos | **Verificar brújula con sol antes de cada decisión** |
> | Refugio = donde caiga la noche | **Refugio = único conocido y descontaminado** |

### N.2 Dirección Crítica: Contra-Viento de la Pluma Radiactiva

> [!warning] LA REGLA QUE SALVA LA VIDA AL SALIR DEL REFUGIO
> El fallout viaja **a favor del viento dominante**. Tu ruta segura es **PERPENDICULAR al viento de los primeros días** (no contra el viento — caminas eternamente; perpendicular sales lateralmente de la pluma).
> 
> **Cómo determinar dirección del viento dominante post-evento (sin parte meteorológico):**
> - Mira **dónde se acumuló el polvo gris** en techos, suelos, hojas. Es el sotavento (a favor del viento). Tu ruta es **perpendicular a esa línea**.
> - Mira **dónde se inclinaron árboles muertos / postes** por la onda de presión. La onda viajó del epicentro hacia ti; el viento posterior suele seguir esa dirección los primeros días.
> - Mira el **humo de cualquier incendio remanente**: indica viento actual.
> - **Mojadedo:** humedece el dedo, levántalo, el lado más frío es de donde viene el viento.
> 
> **Vientos dominantes típicos de Ecuador (referencia):**
> - **Costa:** del SW (mar→tierra) durante el día.
> - **Sierra (callejón interandino):** del N o NE, baja velocidad.
> - **Amazonía:** del E (alisios), constante.
> 
> Si el viento dominante de tu región va de **A → B**, tu ruta segura sale **perpendicular** (de A↗ hacia C o de A↘ hacia D), nunca de A hacia B.

### N.3 Navegación Oculta y Discreta

> [!info] MOVERSE SIN SER VISTO (semanas 2–8 post-evento)
> - **Horario:** **05:30–07:30** y **17:00–18:30**. Luz suficiente para ver, baja para ser visto. Nunca mediodía (sombras cortas, calor, visibilidad máxima).
> - **Rutas:** filos de loma con vegetación, barrancos, lechos de quebrada seca. **Evita carreteras, puentes, líneas de tendido eléctrico** (puntos de encuentro de saqueadores).
> - **Vestimenta:** colores tierra/verde/gris. Cubre cara y manos con barro o tizne si es necesario. Cero blanco, cero brillante.
> - **Sin linterna nocturna:** se ve a 2 km. Si necesitas luz, cubre la linterna con tela roja (cono visible <50 m).
> - **Sin ruido:** apaga teléfono (vibración suena), amarra todo lo que cuelgue, anda con pie completo (talón-punta), respira por nariz.
> - **Mochila baja, no alta:** silueta de mochila alta delata humano a 500 m. Bulto bajo parece animal o roca.
> - **Pausa cada 100 m: agacha, escucha 30 segundos, observa 360°.**

### N.4 Brújula Magnética Post-Pulso EM

> [!warning] LA BRÚJULA PUEDE MENTIR
> Un pulso electromagnético no "rompe" una brújula mecánica pero las **estructuras metálicas magnetizadas** por el pulso (vigas de hierro de refugios, vehículos, electrodomésticos) sí desvían la lectura. Además, si tu casa-refugio tiene losa con varilla, la brújula adentro **siempre miente**.
> 
> **Verificación obligatoria de la brújula al salir:**
> 1. Aléjate **30 m de cualquier estructura metálica grande** y de tu propio refugio.
> 2. Aléjate **3 m** de tu mochila si lleva latas.
> 3. Lee el norte magnético.
> 4. **Verifica con sombra al sol** (método del palo y sombra). Si difiere más de **15°**, sospecha de aguja desmagnetizada → recalibra frotando con imán.
> 5. **Cada hora de marcha**, repite la verificación contra el sol.

### N.5 Plan de Ruta — Bitácora a Lápiz

> [!check] HOJA DE MARCHA (copiar a lápiz antes de salir)
> ```
> ═══════════════════════════════════════════════════════════
> PLAN DE MARCHA — FECHA: __/__/____   HORA SALIDA: __:__
> ═══════════════════════════════════════════════════════════
> ORIGEN: __________________________________________________
> DESTINO: _________________________________________________
> RAZÓN DE LA MARCHA: ______________________________________
>   [ ] Reabastecimiento agua  [ ] Reconocimiento  [ ] Evac.
> 
> ─────── PRE-SALIDA ───────
> Viento dominante hoy: _______ (verificado por: __________)
> Ruta = perpendicular al viento: [ ]Sí  [ ]No (justificar):
> Hora máxima de regreso: __:__ (antes de anochecer/lluvia)
> Compañero: __________________  ¿Quién queda en refugio?: __
> Señal de regreso seguro: ____________________________
> Plan B si no regreso a las __:__: __________________
> 
> ─────── TRAMOS (cada 100 pasos dobles ≈ 100 m) ───────
> Tramo  Hora    Azimut    Distancia    Referencia visible
> 1      __:__   ____°     ____ pasos   ________________
> 2      __:__   ____°     ____ pasos   ________________
> 3      __:__   ____°     ____ pasos   ________________
> 4      __:__   ____°     ____ pasos   ________________
> 5      __:__   ____°     ____ pasos   ________________
> 
> ─────── PUNTOS DE RETORNO (para regresar) ───────
> Punto    Descripción                        Azimut REGRESO
> 1        _________________________________  ____°
> 2        _________________________________  ____°
> 3        _________________________________  ____°
> 
> ─────── OBSERVACIONES ───────
> Ceniza/polvo visible en superficies: [ ]No [ ]Poco [ ]Mucho
> Humo en horizonte: [ ]No [ ]Dirección: _______
> Otros humanos vistos: [ ]No [ ]Sí, dónde: ______________
> Síntomas propios durante marcha: ______________________
> 
> Tiempo total marcha: ____ h ____ min
> Distancia estimada total: ____ m  (ida) + ____ m (vuelta)
> ═══════════════════════════════════════════════════════════
> ```

### N.6 Reglas de Combate del Movimiento Nuclear

> [!danger] RESUMEN OPERATIVO
> - 🕐 **Primeras 48 h:** CERO movimiento. Ni para mirar.
> - 📅 **Días 3–7:** salidas <15 min, solo emergencia absoluta.
> - 📅 **Días 8–14:** salidas funcionales 30 min máx, descontaminación al regreso.
> - 📅 **Semanas 3–4:** marchas de 1–2 h posibles, evitando valles bajos y polvo.
> - 📅 **Mes 2+:** movilidad parcial, refugio sigue siendo dormitorio.
> 
> **Cada salida = registro en bitácora + descontaminación al regreso** (ver KIR-02 §N.5 y NPE-KIR-00.5).


> [!check] VERIFICACIÓN FINAL ANTES DE DAR EL PRIMER PASO
> Marca en voz alta. Si UNO falta, no avances.
> 
> **Si escenario TÉRMICO:**
> - [ ] Tengo razón clara y necesaria para moverme (no es ansiedad)
> - [ ] Determiné el norte con al menos 2 métodos independientes (sol + reloj, o sol + agua, etc.)
> - [ ] Tengo ruta de regreso memorizada o marcada (cairns, machete, hilo)
> - [ ] Llevo agua para mínimo 4 horas
> - [ ] Calculé hora máxima de regreso antes del anochecer (3 h de margen)
> - [ ] Si voy con grupo, designé líder de marcha y orden de filas
> - [ ] Apliqué STOP si me sentí perdido alguna vez
> 
> **Si escenario NUCLEAR:**
> - [ ] Han pasado mínimo 48 h del evento (o es emergencia absoluta)
> - [ ] Determiné el viento dominante actual
> - [ ] Mi ruta es PERPENDICULAR al viento, NO a favor
> - [ ] Voy a horario discreto (5–7 a.m. o 17–18 h)
> - [ ] Mi vestimenta es opaca, sin reflejos, cubro cara
> - [ ] Verifiqué la brújula contra el sol antes de salir
> - [ ] Llevo bitácora de marcha en papel y lápiz
> - [ ] Acordé hora máxima de regreso y plan B con quien queda en refugio
> - [ ] Tengo plan de descontaminación al regreso (KIR-02 §N.5)
> - [ ] Voy ALEJÁNDOME de centros urbanos, no hacia ellos
> 
> **Si los puntos correspondientes están ✅ → da el paso.**
> *"El que sabe a dónde va no se pierde. El que no sabe y se queda quieto, vive. El que no sabe y corre, muere caminando en círculos."*

## 🕊️ NOTA DE CIERRE

> [!quote]- 💪 **RECUERDA**
>
> *"El que conoce el camino no se pierde. Pero el que no lo conoce y tiene paciencia, también llega. Los antiguos cruzaron continentes sin GPS, solo observando el sol, las estrellas y la tierra. Tú también puedes.*
>
> *Cuando estés perdido, detente. Respira. Observa. La naturaleza siempre deja pistas. El agua baja, el sol cruza el cielo, las estrellas giran pero el Sur permanece. Confía en tu capacidad de observar."*

## 📚 DOCUMENTOS RELACIONADOS

### Documentos Hijos

> [!abstract]- **NPE (Procedimientos)**
>
> -   [[NPE-KIR-06.1 Encontrar el Norte sin Brújula]]
> -   [[NPE-KIR-06.2 Navegación por Estrellas]]
> -   [[NPE-KIR-06.3 Señales Naturales de Orientación]]

> [!abstract]- **NTA (Conceptos)**
>
> -   [[NTA-KIR-06.1 Lectura del Terreno]]
> -   [[NTA-KIR-06.2 Estimación de Distancias]]

> [!abstract]- **NTR (Referencias)**
>
> -   [[NTR-KIR-06.1 Brújula de Emergencia - Métodos]]

### Conceptos Fundamentales

-   [[CON-91 Regiones Naturales de Ecuador]]
-   [[CON-92 Orientación Astronómica Básica]]


> [!info] DOCUMENTOS HIJOS A CREAR (EXTENSIÓN KIR-06)
> | Tipo | ID | Título | Prioridad |
> |---|---|---|---|
> | NPE | [[NPE-KIR-06.4]] | Reloj Analógico como Brújula en Latitud 0° | 🔴 |
> | NPE | [[NPE-KIR-06.5]] | Brújula Improvisada con Aguja Imantada | 🔴 |
> | NPE | [[NPE-KIR-06.6]] | Determinación del Viento Dominante sin Instrumentos | 🔴🔴 |
> | NPE | [[NPE-KIR-06.7]] | Marcado de Ruta en Selva con Machete | 🟡 |
> | NPE | [[NPE-KIR-06.8]] | Movimiento Discreto en Escenario Hostil | 🔴 |
> | NTA | [[NTA-KIR-06.3]] | El Círculo del Perdido — Fisiología y Prevención | 🔴 |
> | NTA | [[NTA-KIR-06.4]] | El Sol Cenital — Por qué Falla el Palo y Sombra en Equinoccios | 🔴 |
> | NTA | [[NTA-KIR-06.5]] | Constelaciones Visibles desde Ecuador por Mes | 🟡 |
> | NTA | [[NTA-KIR-06.6]] | Vientos Dominantes y Pluma Radiactiva en EC | 🔴🔴 |
> | NTA | [[NTA-KIR-06.7]] | Protocolo STOP — Combate del Pánico del Perdido | 🔴 |
> | NTR | [[NTR-KIR-06.2]] | Tabla de Azimut Solar por Hora y Mes en Ecuador | 🟡 |
> | NTR | [[NTR-KIR-06.3]] | Hoja de Marcha Imprimible | 🔴 |
> | NTR | [[NTR-KIR-06.4]] | Mapa Mental de Volcanes Visibles desde Ciudades EC | 🟡 |

## 🔗 NAVEGACIÓN PRINCIPAL

**⬅️ Anterior**	**🏠 Índice**	**➡️ Siguiente**
[[KIR-05 Primeros Auxilios Vitales (ABCDE)]]	[[../📚 ÍNDICE MAESTRO 1]]	[[KIR-07 Seguridad Inmediata y Evaluación de Amenazas]]

> [!info]-
>
> ````text
> ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> KIR-06 | Orientación y Navegación Básica | Proyecto Cassandra
> Versión 3.0-Piedra_Rosetta | Estado: Activo
> El sol sale por el Este. El agua baja. Las estrellas guían.
> ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> ````