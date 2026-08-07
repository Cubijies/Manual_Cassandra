---
id: KIR-08
titulo: Señalización y Comunicación de Emergencia
subtitulo: Métodos para pedir ayuda y comunicarse a distancia
tipo: Kit de Intervención Rápida
capitulo: KIR
seccion: KIR-08
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-05-29
prioridad: ALTA
nivel_criticidad: IMPORTANTE
complejidad: Básico
dificultad: Baja
nivel_riesgo: Bajo
categorias:
  - Emergencia Inmediata
  - Comunicación
  - Señalización
  - Rescate
tags:
  - piedra-rosetta
  - kit-intervencion-rapida
  - señalizacion
  - comunicacion
  - rescate
  - sos
  - señales
  - emergencia
  - radio-am-fm
  - frecuencias-ecuador
  - dead-drop
  - heliografo
  - silencio-externo
  - codigos-grupo
  - ilusion-rescate
  - vhf-marina
alias:
  - Emergency Signaling
  - Señales de Rescate
  - Comunicación de Emergencia
conexiones:
  padre: []
  hermanas:
    - "[[KIR-00]]"
    - "[[KIR-01]]"
    - "[[KIR-02]]"
    - "[[KIR-03]]"
    - "[[KIR-04]]"
    - "[[KIR-05]]"
    - "[[KIR-06]]"
    - "[[KIR-07]]"
  hijas:
    - "[[NPE-KIR-08.1]]"
    - "[[NPE-KIR-08.2]]"
    - "[[NPE-KIR-08.3]]"
    - "[[NTA-KIR-08.1]]"
    - "[[NTR-KIR-08.1]]"
    - "[[NPE-KIR-08.4]]"
    - "[[NPE-KIR-08.5]]"
    - "[[NPE-KIR-08.6]]"
    - "[[NPE-KIR-08.7]]"
    - "[[NPE-KIR-08.8]]"
    - "[[NTA-KIR-08.2]]"
    - "[[NTA-KIR-08.3]]"
    - "[[NTA-KIR-08.4]]"
    - "[[NTA-KIR-08.5]]"
    - "[[NTR-KIR-08.2]]"
    - "[[NTR-KIR-08.3]]"
    - "[[NTR-KIR-08.4]]"
protocolo_padre: ""
prerequisitos:
  - "[[KIR-00]]"
conceptos_relacionados:
  - "[[PC-22.0]]"
  - "[[CON-93]]"
  - "[[CON-94]]"
usado_en:
  - "[[PC-16.0]]"
advertencia: |
  ╔══════════════════════════════════════════════════════════════════╗
  ║  📡 CUÁNDO SEÑALIZAR Y CUÁNDO NO                                ║
  ╠══════════════════════════════════════════════════════════════════╣
  ║  ✓ SEÑALIZAR cuando:                                            ║
  ║    • Se espera rescate organizado                               ║
  ║    • El área es segura de amenazas humanas                      ║
  ║    • Se detectan aeronaves o embarcaciones de rescate           ║
  ║                                                                  ║
  ║  ✗ NO SEÑALIZAR cuando:                                         ║
  ║    • Hay amenazas humanas en el área                            ║
  ║    • No se sabe quién puede ver las señales                     ║
  ║    • El perfil bajo es más importante que el rescate            ║
  ╚══════════════════════════════════════════════════════════════════╝
contexto_aplicacion: |
  Protocolo para establecer comunicación con rescatistas o
  personas lejanas usando métodos visuales, sonoros, y escritos.
  Incluye señales internacionales de emergencia y métodos
  improvisados. Para sistemas de comunicación permanentes, ver Cap. 22.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion: []
  clima_optimo: {}
requerimientos:
  tiempo_total: Variable
  tiempo_estimado: 30 minutos preparar señales
  personas_requeridas: 1
  materiales_criticos:
    - Materiales para fuego/humo
    - Objetos reflectantes
    - Materiales de contraste
  herramientas: []
  conocimientos_previos: []
relevancia_supervivencia:
  justificacion: |
    En muchas emergencias, el rescate está disponible pero no
    puede localizar a las víctimas. Las señales efectivas
    pueden significar la diferencia entre rescate y muerte.
  valor_estrategico:
    - Facilitar rescate
    - Comunicación a distancia
    - Coordinación de grupo disperso
  tiempo_implementacion: 30 minutos preparar señales
  vida_util: Por evento
riesgos_principales:
  - Atraer atención no deseada
  - Señales no vistas
  - Agotar recursos en señales inefectivas
bibliografia:
  - International Distress Signals
  - Search and Rescue Manual
fuentes_tradicionales: ""
bibliografia_detectada: []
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
> COMUNICACIÓN DE EMERGENCIA - PRINCIPIOS:
> ═══════════════════════════════════════════════════════════
>
> REGLA DE TRES:
>   • Todo en grupos de TRES = Emergencia/Auxilio
>   • 3 silbidos
>   • 3 fogatas
>   • 3 disparos (si hay arma)
>   • 3 de cualquier señal repetida
>
> SEÑALES VISUALES:
>   • De día: Humo, espejos, telas de colores
>   • De noche: Fuego, luces
>
> SEÑALES SONORAS:
>   • Silbato > Gritos (menos agotador)
>   • Golpear objetos metálicos
>   • 3 toques = auxilio
>
> ═══════════════════════════════════════════════════════════
> ````


> [!danger] DOCTRINA DUAL DE SEÑALIZACIÓN — LEE ANTES DE HACERTE VISIBLE
> Este KIR cubre dos escenarios opuestos, y el `advertencia` de la cabecera ya lo intuye pero no lo resuelve. Aquí se resuelve:
> 
> | Escenario | Doctrina |
> |---|---|
> | **TÉRMICO con rescate esperable** (perdido en monte, naufragio, sismo localizado con respuesta estatal activa) | **Máxima visibilidad**: 3 fogatas, espejo, símbolos en tierra, gritos |
> | **NUCLEAR / COLAPSO PROLONGADO** (fallout, sin Estado funcional meses) | **Máxima invisibilidad externa** + **comunicación discreta intra-grupo y entre refugios aliados** |
> 
> **Pregunta de cateo antes de encender el primer fósforo de señal:**
> 1. ¿Hay un rescate organizado activo en la zona (helicópteros, equipos visibles, radio anuncia operaciones)?
>    - **NO →** no señalices al exterior. **Tu señal solo atraerá saqueadores.**
>    - **SÍ →** señaliza con disciplina horaria (ver §1.2 abajo).
> 2. ¿Pasaron menos de 7 días del evento?
>    - **SÍ →** rescate aún plausible si terremoto/inundación localizada. **Sigue KIR-08 clásico.**
>    - **NO + sin signos de operación de rescate →** asume que no hay rescate. **Salta a §FASE NUCLEAR.**
> 3. ¿Hubo destello/hongo/ceniza/colapso radial?
>    - **SÍ →** **NO señalices al exterior bajo NINGÚN concepto** las primeras 4 semanas. Salta a §FASE NUCLEAR.
> 
> **Regla maestra:** *"En crisis corta, hacerte visible te salva. En colapso prolongado, hacerte visible te mata. Aprende a leer cuál es cuál."*


## 📏 ALCANCE REAL DE LAS SEÑALES (lo que el manual internacional no te dice)

### Por qué tu señal puede no llegar a nadie

> [!info] LECTURA ANALÓGICA DEL ALCANCE
> Una señal sirve si llega. Una señal que se ahoga a 200 m gasta tu energía sin propósito. Cada bioma y clima cambia el alcance brutalmente:
> 
> | Señal | Costa abierta / mar | Sierra / valle | Páramo / cumbre | Amazonía / selva |
> |---|---|---|---|---|
> | **Silbato fuerte** | 1,5 km | 800 m (con eco confuso) | **3 km** | 200 m |
> | **Grito** | 500 m | 300 m | 1 km | 100 m |
> | **Disparo / golpe metálico fuerte** | 3 km | 2 km (rebota) | **5 km** | 500 m |
> | **Humo blanco** | 8 km día claro | 4 km (entre cerros) | **20 km** | 1 km (dosel absorbe) |
> | **Humo negro denso** | 15 km día claro | 6 km | **30 km** | 2 km |
> | **Fuego nocturno** | 5 km al mar | 3 km en valle | **10 km** | 300 m |
> | **Espejo / heliógrafo** | **40 km** con sol | 5 km (cerros bloquean) | **80 km** | inútil bajo dosel |
> | **Tela colorida 3×3 m** | 2 km | 1 km | 5 km | 100 m |
> | **Símbolo en tierra 3×3 m** | desde aire 5 km | desde aire 3 km | desde aire 10 km | invisible bajo dosel |
> 
> **Implicaciones operativas:**
> - 🌳 **Amazonía:** olvídate de señales visuales. **Sonido del río** + claros artificiales abiertos en dosel son tus únicas opciones de rescate aéreo.
> - ⛰️ **Páramo / cumbre andina:** señales óptimas — el viento limpia la vista y el humo se ve a decenas de km. Mejor lugar de Ecuador para pedir rescate.
> - 🏖️ **Costa abierta:** espejo + humo de día, fuego de noche. Aprovecha la línea de horizonte sobre el mar.
> - 🏘️ **Urbano denso:** señales aéreas a través de techo, sin señales sonoras (todos las hacen, se confunden).

### Disciplina Horaria de Señalización

> [!warning] CUÁNDO ENCENDER LA SEÑAL — NO ES "TODO EL DÍA"
> Mantener una señal activa 24/7 te consume leña, agua, energía y te vuelve PERMANENTEMENTE visible. Estrategia ahorradora:
> 
> | Tipo señal | Mejor horario | Por qué |
> |---|---|---|
> | 💨 **Humo blanco** | 8–11 a.m. | Cielo despejado, no hace tanto calor, hay movimiento aéreo |
> | 💨 **Humo negro** | 11 a.m.–3 p.m. | Máxima visibilidad con sol alto |
> | 🪞 **Espejo** | 9 a.m.–4 p.m. (con sol) | Solo funciona con sol directo |
> | 🔥 **Fuego nocturno** | Atardecer + 2 h después, y madrugada antes del amanecer | Máximo contraste con oscuridad, momentos de vigilancia aérea |
> | 🔊 **Silbato** | Cuando oyes motor / voz / helicóptero | No gastar antes |
> | 📻 **Radio (escuchar)** | Cada hora en punto, 5 min | Estaciones suelen dar boletines en horas exactas |
> 
> **Plan tipo (escenario térmico con rescate esperable):**
> ```
>  6:00  Cambio guardia, escuchar radio 10 min
>  8:00  Encender humo blanco si hay aeronaves esperables
> 10:00  Verificar símbolos en tierra (despejar de hojas/polvo)
> 12:00  Espejo activo si hay sol y vista limpia
> 14:00  Humo negro 30 min (consumo controlado)
> 16:00  Espejo cierre
> 18:00  Encender fuego de noche, mantener visible
> 22:00  Apagar fuego principal, dejar brasa guardada
> ```

## 🔥 SEÑALES VISUALES

> [!info]-
>
> ````text
> SEÑALES DE HUMO (DÍA):
> ═══════════════════════════════════════════════════════════
>
> TRES FOGATAS EN TRIÁNGULO = Señal internacional de auxilio
>
>          🔥
>         ╱  ╲
>        ╱    ╲
>       ╱      ╲
>      🔥───────🔥
>
> HUMO VISIBLE:
>   • Día claro, cielo azul: Humo OSCURO (añadir hojas verdes, plástico)
>   • Día nublado, cielo gris: Humo BLANCO (madera seca)
>
> El contraste hace visible la señal
>
>
> SEÑAL CON ESPEJO/REFLEJO:
> ═══════════════════════════════════════════════════════════
>
> Cualquier superficie reflectante:
>   • Espejo
>   • CD
>   • Papel aluminio
>   • Fondo de lata pulido
>   • Teléfono (pantalla)
>
> TÉCNICA:
>   1. Reflejar el sol hacia tu mano libre
>   2. Extender esa mano hacia el objetivo (avión, persona)
>   3. Mover el reflejo hacia el objetivo
>   4. "Parpadear" la señal (bloquear y desbloquear)
>
>        ☀️ sol
>         ╲
>          ╲ rayo de sol
>           ╲
>      espejo ●───────→ objetivo
>               reflejo
>
> ═══════════════════════════════════════════════════════════
> ````

## 🔊 SEÑALES SONORAS

> [!info]-
>
> ````text
> CÓDIGO DE AUXILIO:
> ═══════════════════════════════════════════════════════════
>
> TRES DE TODO = EMERGENCIA
>
>   • 3 silbidos cortos
>   • Pausa
>   • 3 silbidos cortos
>   • Repetir
>
>   ●●● [pausa] ●●● [pausa] ●●●
>
> CÓDIGO MORSE SOS:
> ─────────────────
>   S = ● ● ●      (tres cortos)
>   O = ─ ─ ─      (tres largos)
>   S = ● ● ●      (tres cortos)
>
>   ●●● ─── ●●●
>
>   Con luz: Parpadeos cortos-largos-cortos
>   Con sonido: Golpes cortos-largos-cortos
>
> SILBATO vs GRITOS:
> ──────────────────
>   ✅ Silbato: Se escucha más lejos, menos esfuerzo
>   ❌ Gritos: Agotan la voz rápidamente
>
>   Un silbato es una de las herramientas más valiosas
>
> ═══════════════════════════════════════════════════════════
> ````

## 🏗️ SEÑALES EN TIERRA

> [!info]-
>
> ````text
> SEÑALES PARA AVIONES:
> ═══════════════════════════════════════════════════════════
>
> Construir en área abierta, visible desde arriba
> Tamaño mínimo: 3 metros de largo
> Usar materiales que contrasten con el terreno
>
> SÍMBOLOS INTERNACIONALES:
>
>     V     = Necesito asistencia
>
>     X     = Necesito atención médica
>
>     I     = Necesito suministros médicos
>
>     →     = Viajando en esta dirección
>
>     F     = Necesito comida y agua
>
>     LL    = Todo bien
>
> CÓMO CONSTRUIR:
>   • Rocas sobre hierba
>   • Troncos o ramas
>   • Zanjas excavadas
>   • Ropa extendida
>   • Cualquier cosa que contraste
>
>          ████████
>          ████████
>               ████████
>               ████████
>                    ████████
>                    ████████
>
>          Ejemplo de "V" visible desde arriba
>
> ═══════════════════════════════════════════════════════════
> ````


## 📻 COMUNICACIONES POR RADIO (lo que falta en este KIR)

> [!info] LO QUE PUEDES ESCUCHAR Y HACER SIN INTERNET
> Un radio AM/FM de pilas (o radio de cuerda) es **la pieza más subestimada del kit KIR**. Te conecta con información oficial cuando todo lo demás cae.
> 
> **Tipos de radio y alcance:**
> 
> | Tipo | Recepción | Emisión | Pilas |
> |---|---|---|---|
> | 📻 **AM/FM portátil** | Sí (FM 50 km, AM 200 km día / 2000 km noche) | No emite | Pilas AA |
> | 📻 **Radio de cuerda + solar** | AM/FM/SW | No emite | Cuerda 1 min = 30 min escucha |
> | 📻 **CB de banda ciudadana 27 MHz** | Sí | Sí, 5–10 km | Auto / batería |
> | 📻 **VHF marina (156 MHz)** | Sí, en costa | Sí, 30–50 km línea de vista | Recargable |
> | 📻 **HF radioaficionado** | Sí, **cientos a miles de km** | Sí (requiere licencia normalmente; en crisis no aplica) | Variable |
> | 📱 **Walkie-talkie FRS/GMRS** | Sí | Sí, 1–8 km | Pilas AA |
> 
> **Frecuencias clave en Ecuador (memorizar o anotar):**
> 
> | Servicio | Frecuencia |
> |---|---|
> | **Bomberos Quito / Guayaquil** | banda VHF 150–170 MHz (escucha) |
> | **Cruz Roja Ecuatoriana** | red propia VHF (variable por provincia) |
> | **Marina Ecuador (costa)** | VHF Canal 16 (156.800 MHz) — auxilio marítimo internacional |
> | **Radio Católica Nacional AM** | 670 kHz (cobertura nacional buena en AM nocturno) |
> | **HCJB Voz de los Andes** | onda corta histórica (puede reactivar en crisis) |
> | **Radio Pública del Ecuador** | FM Quito 100.9 / Guayaquil 92.5 |
> | **Emergencia nacional ECU 911** | red privada — escuchar en 154–158 MHz |
> 
> **Reglas de combate del radio:**
> 1. 🔋 **Modo avión / OFF cuando no escuchas activamente.** Radio prendido 24/7 quema pilas en 3 días.
> 2. 🎧 **Auriculares OBLIGATORIOS** en escenario nuclear/colapso. Un radio sonando se oye desde la calle.
> 3. 📅 **Escuchar a horas en punto** (8, 12, 18 h): los boletines oficiales y comunicados se emiten en esas horas.
> 4. 📝 **Anotar TODO lo escuchado** en bitácora (fecha, hora, frecuencia, mensaje resumido). Patrones aparecen en días.
> 5. 📡 **Antena improvisada:** cable de 1.5–3 m colgado vertical desde ventana mejora recepción AM/FM dramáticamente.
> 6. 🌙 **AM funciona mejor de noche** (ionósfera refleja): estaciones de Colombia, Perú, Argentina, Cuba, EEUU pueden escucharse desde EC.

## 📝 MENSAJES DE SUPERVIVENCIA

> [!info]-
>
> ````text
> SI DEJAS UN LUGAR:
> ═══════════════════════════════════════════════════════════
>
> Dejar mensaje con:
>   • FECHA y HORA de partida
>   • DIRECCIÓN hacia donde vas
>   • NÚMERO de personas en el grupo
>   • CONDICIÓN del grupo (heridos, etc.)
>   • Siguiente punto de destino (si lo sabes)
>
> FORMATO:
>
>     ┌─────────────────────────────────┐
>     │                                 │
>     │  FECHA: 15/enero               │
>     │  HORA: 10:30 AM                │
>     │  PERSONAS: 4 (1 herido leve)   │
>     │  VAMOS: río abajo, hacia ESTE  │
>     │  DESTINO: buscar carretera     │
>     │                                 │
>     │  ──────→  (flecha de dirección) │
>     │                                 │
>     └─────────────────────────────────┘
>
> Colocar en lugar visible pero protegido
>
> ═══════════════════════════════════════════════════════════
> ````


## 🤝 COMUNICACIÓN DISCRETA — INTRA-GRUPO Y ENTRE ALIADOS

### Códigos privados para tu grupo

> [!info] SEÑALES QUE SOLO LOS TUYOS ENTIENDEN
> En colapso prolongado, necesitas comunicar SIN que terceros entiendan. Acuerda antes:
> 
> **Códigos verbales (palabras-disparador):**
> - 🟢 *"Limpio"* en mitad de frase normal = todo bien, sigan.
> - 🟡 *"Frío"* = atención discreta, posible peligro cerca.
> - 🔴 *"Lluvia"* = activar plan P-R-A (KIR-07).
> - ⚫ *"Despierten a los niños"* = evacuación inmediata.
> 
> **Códigos sonoros (silbidos):**
> - **1 silbido corto** = "te escucho / posición confirmada".
> - **2 silbidos cortos** = "ven aquí".
> - **3 silbidos cortos** = "auxilio / emergencia" (internacional, no exclusivo).
> - **1 silbido largo** = "todos al refugio".
> - **2 silbidos largos + 1 corto** = "extraño aproximándose".
> 
> **Códigos visuales (señales discretas):**
> - 🪟 **Maceta movida 30 cm a la izquierda** en ventana = "no entren ahora, peligro adentro".
> - 🪟 **Persiana 3/4 abierta vs. totalmente** = código binario de estado.
> - 🚪 **Marca de tiza en pared exterior** = "estamos adentro" / "abandonado, miren atrás" / códigos vagabundos clásicos.
> - 👕 **Ropa colgada en orden específico** = código de estado a aliados que pasan.

### Comunicación entre refugios aliados (red mutua sin radio)

> [!tip] LA "RED DE LOS LISTOS" — PROTOCOLOS DE BARRIO
> Si conoces a 2-3 familias aliadas en tu zona, acuerden ANTES del evento:
> 
> **Ronda de saludos diaria:**
> - **Hora fija** (ej: 7 a.m.): cada familia muestra señal visible desde sus ventanas.
> - **Si una familia NO da señal 2 días seguidos:** una persona designada hace verificación con extremo cuidado (KIR-07 protocolo de aproximación).
> 
> **Sistema de "espejo de pared":**
> - Espejo pequeño en ventana, con sol → un destello = "estoy vivo".
> - **3 destellos seguidos** = "necesito ayuda urgente".
> - **6 destellos lentos** = "tengo excedente / tengo información".
> 
> **Buzón muerto (dead drop):**
> - Punto neutral entre los refugios (un hueco en muro, una piedra suelta, un poste).
> - Notas escritas a lápiz, en hoja arrancada, sin nombres ni direcciones reales.
> - Hora de "vaciado" acordada.
> - **Nunca dos personas en el dead drop al mismo tiempo.**
> 
> **Trueque sin contacto:**
> - Cuerda colgada entre dos ventanas/balcones a >2 m del suelo.
> - Canasta corre por la cuerda con polea improvisada.
> - Sin abrir puertas. Sin estar cerca al mismo tiempo.

### Decodificación de comunicados oficiales (escuchar la radio bien)

> [!warning] CÓMO LEER ENTRE LÍNEAS LO QUE TRANSMITAN
> Los gobiernos comunican mal en crisis. Aprende a interpretar:
> 
> | Lo que dicen | Lo que probablemente significa |
> |---|---|
> | "La situación está controlada" | No está controlada |
> | "No hay razón para el pánico" | Hay mucha razón para el pánico |
> | "Quédese en casa hasta nuevo aviso" | Verdad útil — quédate, pero no esperes el "nuevo aviso" |
> | "Las autoridades están evaluando" | Nadie sabe nada todavía |
> | "Se recomienda no consumir agua del grifo" | Ya está contaminada |
> | "Mantenga la calma" | Ellos no la tienen |
> | "Reportes no confirmados de..." | Sí, pasó, confirmen ustedes mismos |
> | Silencio total de un medio que antes transmitía | Ese medio cayó. Asume lo peor sobre la zona. |
> 
> **Anota en bitácora qué emisoras dejan de emitir y cuándo.** Es un mapa indirecto del avance de la crisis.


> [!warning] ANCLAJE PSICOLÓGICO — LA ILUSIÓN DEL RESCATE
> Hay un momento en toda crisis larga en que **te das cuenta de que no viene rescate**. Suele ser entre el día 10 y el 21. Es uno de los golpes psicológicos más duros del proceso.
> 
> **Señales de que es momento de aceptar:**
> - No has escuchado un solo helicóptero en 7+ días.
> - Las emisoras de radio que quedan transmiten música pregrabada, no boletines.
> - Las personas que ves desde lejos están saqueando, no organizando.
> - La fecha que el gobierno daba como "punto de retorno" pasó hace tiempo.
> 
> **Cómo manejarlo:**
> 1. **Anúncialo al grupo en frío.** "Probablemente no viene rescate inmediato. Cambiamos de modo: ya no esperamos, ahora vivimos aquí." Verbalizarlo destraba a todos.
> 2. **Reasigna recursos:** el combustible que gastabas en señales 24/7 ahora es para cocinar. El espejo se guarda. El humo se vuelve discreto (KIR-03 §N.3).
> 3. **Cambia métricas:** del "¿cuándo llegan?" al "¿qué hicimos hoy para durar otro mes?". Calendario en pared con tareas, no con "cuenta regresiva al rescate".
> 4. **Permite el duelo, una vez.** Una noche, todos sentados. Cada uno dice lo que perdió, lo que extraña, lo que da por imposible. Después, mañana siguiente: rutina dura.
> 
> **Mantra de aceptación:** *"El rescate que esperaba no viene. El rescate real es el que yo construyo, día por día, sin esperarlo. Eso ya es libertad."*
> 
> **Cuándo SÍ mantener señalización mínima (aún sin rescate visible):**
> - **Símbolos en tierra grandes** (V o flecha hacia el refugio escondido) en zona alejada del refugio real, NUNCA encima de él. Cuesta cero mantener, sirve si algún día pasa un helicóptero. Pero NO atrae saqueadores porque el refugio real está a 2 km.
> - **Escucha de radio diaria 30 min** (en horario fijo) por si hay anuncios de zonas seguras / corredores humanitarios / puntos de reagrupación.


## 🔴 FASE NUCLEAR: SEÑALIZACIÓN Y COMUNICACIÓN BAJO COLAPSO PROLONGADO

### N.1 Regla Maestra de Silencio Externo

> [!danger] LOS PRIMEROS 60 DÍAS, EL EXTERIOR ES ENEMIGO
> Post-detonación / fallout en Ecuador:
> - **No habrá rescate** organizado en semanas/meses. Las capacidades del Estado colapsarán.
> - **Toda señal al exterior atrae saqueadores antes que ayuda** (curva temporal KIR-07).
> - **El humo, fuego, espejo, ropa colorida = "aquí hay supervivientes con recursos"** = visita garantizada.
> 
> **Regla:** **silencio externo total** los primeros 60 días, salvo para comunicación intra-grupo o entre aliados verificados.
> 
> **Excepción única:** si oyes claramente operación organizada (helicóptero militar con altavoz pidiendo señal, convoy con megáfono), entonces sí señaliza. Pero verifica con compañero que NO sea engaño.

### N.2 Lo que SÍ se hace en escenario nuclear

> [!info] PROTOCOLO DE COMUNICACIÓN NUCLEAR
> 
> **HACIA ADENTRO (refugio):**
> - **Silbato pequeño por persona** en bolsillo permanente. 3 toques = peligro.
> - **Códigos verbales** acordados (sección "Comunicación discreta" arriba).
> - **Bitácora compartida** en pared visible.
> 
> **HACIA OTROS REFUGIOS ALIADOS (verificados PRE-evento):**
> - Espejo de ventana 1 vez/día a hora acordada.
> - Dead drop semanal con información (no comida — la comida se ve y atrae).
> - **Walkie-talkie FRS/GMRS** en canal pre-acordado, **transmisiones de 5 segundos máximo** ("Casa 1, ok"), **una vez al día a hora fija** (las transmisiones largas se triangulan).
> 
> **HACIA EL EXTERIOR ANÓNIMO:**
> - **Nada.** No símbolos en tierra encima del refugio. No humo de día. No fuego de noche visible desde calle. Cero.
> - **Excepción** después de las 4–6 semanas, cuando estabilice la curva de violencia: símbolo en tierra **lejos del refugio real** (a 1–2 km) por si hay sobrevuelo eventual.
> 
> **ESCUCHA del exterior:**
> - **Radio AM/FM con auriculares**, 30 min/día en horario fijo.
> - **Vigía sonoro nocturno** (oye motores, gritos, disparos lejanos, los anota en bitácora).
> - **Patrones aéreos:** si ves un avión cada 3 días a misma hora, hay actividad organizada en algún lado. Si lleva 3 semanas sin pasar nada, no llegará nada.

### N.3 Canal de Emergencia Mínima

> [!check] PROTOCOLO DE "BANDERA BLANCA NUCLEAR"
> Si tu grupo entra en emergencia médica absoluta (parto complicado, herida masiva, niño moribundo) y decides que vale la pena el riesgo de pedir ayuda:
> 
> 1. **Una persona** (no más) sale al exterior con identificación visible (carnet, foto familiar).
> 2. **Cruz roja improvisada** en pecho y espalda (tela blanca + sangre o achiote).
> 3. **Camina hacia el lugar más cercano con presencia organizada** conocida (hospital, iglesia grande, cuartel) **NO grita, NO corre, NO se esconde**.
> 4. **Si encuentra ayuda:** trae UNA persona médica, NUNCA da dirección exacta del refugio, hace traer al paciente al punto neutral.
> 5. **Si NO encuentra ayuda en 3 h:** regresa sin gritar, sin correr, sin haber revelado nada.
> 
> **Esto NO es señalización, es búsqueda activa.** Es el único modo seguro de pedir ayuda en colapso prolongado: persona a persona, no broadcast.


> [!abstract] EL BLOQUE KIR COMPLETO — MAPA OPERATIVO DE DOCTRINA DUAL
> Con KIR-08 cerrado, el bloque KIR cubre las 9 capacidades vitales. **Cada KIR tiene ahora capa térmica + capa nuclear**. Esta tabla resume cuándo usar cada doctrina:
> 
> | KIR | Térmico (rescate viene) | Nuclear / Colapso (rescate no viene) |
> |---|---|---|
> | **00 Evaluación** | ABCDE de situación + STOP | **PROTOCOLO ANTI-FALLOUT primero**, después ABCDE |
> | **01 Agua** | Hervir, filtrar arena, SODIS | **Solo agua sellada pre-evento + filtro tierra/carbón** + hervido |
> | **02 Refugio** | Lean-to, A-frame, debris hut, ventilado | **Refugio SELLADO + masa** + chimenea exterior + bitácora aire |
> | **03 Fuego** | Fogata abierta, leña local | **Estufa cerrada, combustible pre-evento**, humo discreto |
> | **04 Alimentación** | Plantas silvestres, insectos, pesca | **Enlatado / sellado** + pelado radical + bloqueo tiroideo |
> | **05 Primeros Auxilios** | ABCDE clásico | **CSCATTT-X**: EPP + Triage START + Descontaminación → ABCDE |
> | **06 Orientación** | Día, ríos abajo, hacia pueblo | Noche, perpendicular al viento, **lejos** de pueblo, oculto |
> | **07 Seguridad** | Perfil bajo, evitar, escapar | **Refugio invisible**, cero apertura, vestíbulo cuarentena |
> | **08 Señalización** | 3 fogatas, espejo, símbolos, gritos | **Silencio externo**, comunicación intra-grupo y aliados |
> 
> **Las 4 preguntas de cateo de cualquier KIR:**
> 1. ¿Hubo destello / hongo / ceniza anómala / pulso radial? → activa capa nuclear.
> 2. ¿Pasaron 7+ días sin signos de rescate organizado? → asume capa nuclear/colapso.
> 3. ¿La situación está empeorando en vez de mejorar? → asume capa nuclear.
> 4. ¿Tu instinto dice "esto es distinto a un sismo"? → asume capa nuclear hasta probar lo contrario.
> 
> **El error fatal:** aplicar doctrina térmica en escenario nuclear (cocinas afuera, abres puerta al hambriento, bebes lluvia "que parece limpia", señalizas humo a kilómetros). El error inverso (doctrina nuclear en sismo normal) cuesta días de incomodidad, no la vida. **Cuando dudes, asume el escenario peor.**
> 
> **REGLA DE LOS 3 ACTUALIZADA (post-Cassandra):**
> ```
>   3 minutos sin AIRE      → KIR-05
>   3 horas  sin REFUGIO    → KIR-02 (térmico) o KIR-02 §N (nuclear)
>   3 días   sin AGUA       → KIR-01
>   3 semanas sin COMIDA   → KIR-04
>   3 meses  sin DIRECCIÓN  → KIR-06 + KIR-07 (colapso psicológico de grupo)
>   3 años   sin SENTIDO    → reconstruir comunidad, reconstruir vida
> ```

## 📌 RESUMEN FINAL: TODOS LOS KIR

> [!abstract]-
>
> ````text
> RESUMEN DE KITS DE INICIO RÁPIDO:
> ═══════════════════════════════════════════════════════════
>
> KIR-00: EVALUACIÓN RÁPIDA
>         Check-List de Crisis - Las primeras decisiones
>         ¿Estoy seguro? ¿Quién está herido? ¿Qué tengo?
>
> KIR-01: AGUA SEGURA
>         Primeras 72 horas - Encontrar y potabilizar
>         Sin agua = muerte en 3 días
>
> KIR-02: REFUGIO INMEDIATO
>         Protección del clima
>         El frío mata en horas (sierra), el calor en menos
>
> KIR-03: FUEGO
>         Encendido y mantenimiento
>         Calor, agua segura, cocción, señales
>
> KIR-04: ALIMENTACIÓN
>         Forrajeo y raciones
>         Puede esperar semanas - prioridad baja
>
> KIR-05: PRIMEROS AUXILIOS
>         ABCDE - Salvar vidas
>         Aire, Breathing, Circulación, Disability, Exposición
>
> KIR-06: ORIENTACIÓN
>         Navegación sin tecnología
>         Sol, estrellas, terreno
>
> KIR-07: SEGURIDAD
>         Amenazas humanas
>         Perfil bajo, evitar, escapar, defender
>
> KIR-08: SEÑALIZACIÓN
>         Comunicación de emergencia
>         Tres de todo = auxilio
>
> ═══════════════════════════════════════════════════════════
>
> ORDEN DE PRIORIDADES (REGLA DE LOS TRES):
>
>   3 minutos sin AIRE      → KIR-05 (Primeros Auxilios)
>   3 horas sin REFUGIO     → KIR-02 (Refugio)
>   3 días sin AGUA         → KIR-01 (Agua)
>   3 semanas sin COMIDA    → KIR-04 (Alimentación)
>
> SIEMPRE PRIMERO: KIR-00 (Evaluación de la situación)
>
> ═══════════════════════════════════════════════════════════
> ````


> [!check] VERIFICACIÓN FINAL — DOCTRINA DE SEÑALIZACIÓN APLICADA
> Marca en voz alta. Si UNO falta, replantea.
> 
> **Si escenario TÉRMICO con rescate esperable:**
> - [ ] Confirmé que hay operación de rescate activa (radio, helicópteros, equipos visibles)
> - [ ] Tengo 3 señales independientes preparadas (humo + espejo + sonora)
> - [ ] Tengo plan horario de señalización (no quemo recursos 24/7)
> - [ ] Símbolo en tierra es ≥3 m, con contraste, en claro
> - [ ] Mensaje escrito en el refugio con fecha, número, dirección si me muevo
> - [ ] Silbato accesible en bolsillo
> 
> **Si escenario NUCLEAR / COLAPSO PROLONGADO:**
> - [ ] Acepté que no viene rescate por ahora; reasigné recursos
> - [ ] Cero señalización externa visible desde la calle
> - [ ] Códigos verbales/sonoros acordados con el grupo, ensayados
> - [ ] Radio AM/FM con pilas / cuerda, auriculares siempre
> - [ ] Horario fijo de escucha (mínimo 30 min/día) anotado en pared
> - [ ] Bitácora de qué emisoras emiten y cuáles cayeron
> - [ ] Si tengo aliados verificados: protocolo de "saludo diario" + dead drop
> - [ ] Si necesito ayuda médica real: tengo decidido QUIÉN va, ADÓNDE y CON QUÉ identificación
> - [ ] Símbolo distractor (si lo puse) está a >1 km del refugio real
> - [ ] Nadie del grupo está señalizando por nostalgia, ansiedad o "por si acaso"
> 
> **Si los puntos correspondientes están ✅ → tu doctrina de comunicación está alineada.**
> *"En crisis corta, ser visto te salva. En crisis larga, ser visto te mata, pero ser sordo también. La supervivencia comunicativa es saber callar afuera y oír con disciplina adentro."*

## 🕊️ NOTA DE CIERRE

> [!quote]- 💪 **RECUERDA**
>
> *"La ayuda puede estar más cerca de lo que crees. Pero no puede llegar si no sabe dónde estás. Un espejo, tres fogatas, un silbido repetido: son puentes entre tú y el rescate.*
>
> *Los que sobrevivieron en lugares remotos lo hicieron porque alguien vio su señal. No subestimes el poder de hacerte visible cuando es el momento correcto.*
>
> *Tres de todo significa auxilio. Grábalo en tu memoria. Un día, ese conocimiento simple puede traerte a casa."*

## 📚 DOCUMENTOS RELACIONADOS

### Documentos Hijos

> [!abstract]- **NPE (Procedimientos)**
>
> -   [[NPE-KIR-08.1 Señales Visuales de Emergencia]]
> -   [[NPE-KIR-08.2 Señales Sonoras]]
> -   [[NPE-KIR-08.3 Mensajes Escritos de Supervivencia]]

> [!abstract]- **NTA (Conceptos)**
>
> -   [[NTA-KIR-08.1 Código SOS y Señales Universales]]

> [!abstract]- **NTR (Referencias)**
>
> -   [[NTR-KIR-08.1 Códigos de Señales - Referencia]]

### Conceptos Fundamentales

-   [[CON-93 Comunicación sin Tecnología]]
-   [[CON-94 Señales Internacionales de Rescate]]


> [!info] DOCUMENTOS HIJOS A CREAR (EXTENSIÓN KIR-08)
> | Tipo | ID | Título | Prioridad |
> |---|---|---|---|
> | NPE | [[NPE-KIR-08.4]] | Operación de Radio AM/FM con Antena Improvisada | 🔴 |
> | NPE | [[NPE-KIR-08.5]] | Códigos Verbales y Sonoros del Grupo — Acuerdo Pre-Evento | 🔴 |
> | NPE | [[NPE-KIR-08.6]] | Dead Drop y Trueque sin Contacto entre Refugios Aliados | 🔴 |
> | NPE | [[NPE-KIR-08.7]] | Símbolo en Tierra Distractor (lejos del refugio real) | 🟡 |
> | NPE | [[NPE-KIR-08.8]] | Heliógrafo / Espejo de Señales — Técnica de Apunte | 🟡 |
> | NTA | [[NTA-KIR-08.2]] | Alcance Real de Señales por Bioma Ecuatoriano | 🔴 |
> | NTA | [[NTA-KIR-08.3]] | Decodificación de Comunicados Oficiales | 🔴 |
> | NTA | [[NTA-KIR-08.4]] | La Ilusión del Rescate — Aceptación Psicológica | 🔴 |
> | NTA | [[NTA-KIR-08.5]] | Curva de Visibilidad vs. Curva de Amenaza | 🔴 |
> | NTR | [[NTR-KIR-08.2]] | Tabla de Frecuencias de Radio Útiles en Ecuador | 🔴🔴 |
> | NTR | [[NTR-KIR-08.3]] | Plan Horario de Señalización (térmico y nuclear) | 🟡 |
> | NTR | [[NTR-KIR-08.4]] | Códigos de Señal de Grupo — Plantilla Imprimible | 🟡 |

## 📋 TABLA DE REFERENCIA RÁPIDA - SEÑALES

> [!info]-
>
> ````text
> MEMORIZAR - SEÑALES DE EMERGENCIA:
> ═══════════════════════════════════════════════════════════
>
> REGLA UNIVERSAL:
> ┌─────────────────────────────────────────────────────────┐
> │                                                         │
> │     TRES (3) DE TODO = EMERGENCIA / AUXILIO            │
> │                                                         │
> │     • 3 silbidos                                       │
> │     • 3 fogatas en triángulo                           │
> │     • 3 disparos                                       │
> │     • 3 destellos de luz                               │
> │     • 3 golpes                                         │
> │                                                         │
> └─────────────────────────────────────────────────────────┘
>
> SOS EN MORSE:
> ┌─────────────────────────────────────────────────────────┐
> │                                                         │
> │     ● ● ●   ─ ─ ─   ● ● ●                              │
> │     (corto corto corto) (largo largo largo) (corto x3) │
> │                                                         │
> │     Con luz: parpadeos cortos - largos - cortos        │
> │     Con sonido: golpes cortos - largos - cortos        │
> │                                                         │
> └─────────────────────────────────────────────────────────┘
>
> SEÑALES EN TIERRA (para aviones):
> ┌─────────────────────────────────────────────────────────┐
> │                                                         │
> │     V  = Necesito ayuda                                │
> │     X  = Necesito médico                               │
> │     I  = Necesito medicinas                            │
> │     F  = Necesito comida/agua                          │
> │     → = Voy en esta dirección                          │
> │                                                         │
> │     Tamaño mínimo: 3 metros                            │
> │     Usar materiales que CONTRASTEN                     │
> │                                                         │
> └─────────────────────────────────────────────────────────┘
>
> ═══════════════════════════════════════════════════════════
> ````

## 🔗 NAVEGACIÓN PRINCIPAL

**⬅️ Anterior**	**🏠 Índice**	**➡️ Siguiente**
[[KIR-07 Seguridad Inmediata y Evaluación de Amenazas]]	[[../📚 ÍNDICE MAESTRO 1]]	[[PC-01.0 Protocolos de Comunidad]]

> [!info]-
>
> ````text
> ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> KIR-08 | Señalización y Comunicación | Proyecto Cassandra
> Versión 3.0-Piedra_Rosetta | Estado: Activo
> TRES DE TODO = AUXILIO. ● ● ● ─ ─ ─ ● ● ● = SOS
> ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> ````

## 🏁 ANEXO META — CIERRE DEL BLOQUE KIR


> [!abstract] AUDITORÍA INTEGRAL DEL BLOQUE KIR — VEREDICTO PIEDRA DE ROSETTA
> Tras revisar los 9 KIR (00 al 08), el bloque alcanza el estándar **Piedra de Rosetta** SI se incorporan los bloques añadidos en esta auditoría.
> 
> **Estado por pilar — KIR-00 a KIR-04:**
> 
> | Pilar | KIR-00 | KIR-01 | KIR-02 | KIR-03 | KIR-04 |
> |---|:---:|:---:|:---:|:---:|:---:|
> | 1. Indicadores Analógicos | ✅+ | ✅+ | ✅+ | ✅+ | ✅+ |
> | 2. Factor Nuclear/Fallout | ✅+ | ✅+ | ✅+ | ✅+ | ✅+ |
> | 3. Geografía Ecuador | ✅+ | ✅+ | ✅+ | ✅+ | ✅+ |
> | 4. Anclaje Psicológico | ✅+ | ✅+ | ✅+ | ✅+ | ✅+ |
> | 5. Listas y Tablas | ✅+ | ✅+ | ✅+ | ✅+ | ✅+ |
> 
> **Estado por pilar — KIR-05 a KIR-08:**
> 
> | Pilar | KIR-05 | KIR-06 | KIR-07 | KIR-08 |
> |---|:---:|:---:|:---:|:---:|
> | 1. Indicadores Analógicos | ✅+ | ✅+ | ✅+ | ✅+ |
> | 2. Factor Nuclear/Fallout | ✅+ | ✅+ | ✅+ | ✅+ |
> | 3. Geografía Ecuador | ✅+ | ✅+ | ✅+ | ✅+ |
> | 4. Anclaje Psicológico | ✅+ | ✅+ | ✅+ | ✅+ |
> | 5. Listas y Tablas | ✅+ | ✅+ | ✅+ | ✅+ |
> 
> *(✅+ = pilar original sólido + reforzado con bloques añadidos en esta auditoría)*
> 
> **Resumen de cobertura inicial vs. final:**
> 
> | KIR | Brechas críticas iniciales | Tras auditoría |
> |---|---|---|
> | KIR-00 | Fallout ausente | Doctrina dual completa |
> | KIR-01 | Hervir radiación + lluvia | Filtro 3 capas + jerarquía agua |
> | KIR-02 | Refugio bushcraft sin masa | RSAF + Capa Hemireductora |
> | KIR-03 | Humo radiactivo | Estufa cerrada + combustible pre-evento |
> | KIR-04 | Bioacumulación ausente | Jerarquía invertida + pelado radical |
> | KIR-05 | RCP boca-a-boca letal | CSCATTT-X + Triage START + SRA |
> | KIR-06 | Latitud 0° + navegación nuclear | Sol cenital + ruta perpendicular al viento |
> | KIR-07 | Doctrina genérica | OCOKA + curva temporal + vestíbulo |
> | KIR-08 | Señalizar = morir en colapso | Silencio externo + red intra-aliada |
> 
> **Documentos hijos totales por crear tras esta auditoría:** ~95 NPE/NTA/NTR adicionales + 1 CON nuevo ([[CON-92]] Síndrome de Radiación Aguda).
> 
> **Prioridad de desarrollo recomendada (los 10 más críticos):**
> 1. [[NTA-KIR-00.4]] Bloqueo Tiroideo con KI — Dosis y Sustitutos
> 2. [[NPE-KIR-00.5]] Descontaminación de Emergencia
> 3. [[NPE-KIR-01.6]] Filtro Anti-Fallout de 3 Capas
> 4. [[NPE-KIR-02.3]] Sellado de Vivienda contra Fallout en 30 min
> 5. [[NPE-KIR-04.7]] Bloqueo Tiroideo Alimentario sin KI Farmacéutico
> 6. [[NTA-KIR-04.6]] Por qué la Leche Fresca Post-Detonación es Letal
> 7. [[NPE-KIR-05.8]] Descontaminación de Víctima antes del ABCDE
> 8. [[NTA-KIR-05.6]] Síndrome de Radiación Aguda — Clasificación de Combate
> 9. [[NPE-KIR-06.6]] Determinación del Viento Dominante sin Instrumentos
> 10. [[NTR-KIR-08.2]] Tabla de Frecuencias de Radio Útiles en Ecuador
> 
> **El bloque KIR ya cumple su promesa Cassandra:** legible bajo shock, ejecutable a lápiz, doctrina dual coherente, anclaje ecuatoriano real, y honestidad brutal sobre lo que mata vs. lo que salva en cada escenario.
> 
> *"El Manual Cassandra ya no es un libro de bushcraft. Es la piedra que un sobreviviente ecuatoriano puede llevar en el bolsillo, leer con linterna roja a las 3 a.m. del día 47, y saber exactamente qué hacer mañana."*
