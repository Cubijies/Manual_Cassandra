---
id: NTR-KIR-00.2
titulo: Tabla de Decisiones Rápidas
subtitulo: Árbol de decisión para los primeros minutos de crisis
tipo: Nota Técnica de Referencia
capitulo: KIR
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-02-11
fecha_modificacion: 2026-02-11
prioridad: ALTA
nivel_criticidad: IMPORTANTE
complejidad: Básico
dificultad: Baja
nivel_riesgo: Bajo
categorias:
  - Referencia Rápida
  - Toma de Decisiones
  - Emergencia Inmediata
tags:
  - piedra-rosetta
  - tabla-decision
  - arbol-decision
  - referencia-rapida
  - crisis
alias:
  - Árbol de Decisiones
  - Decision Matrix
  - Tabla de Respuesta Rápida
conexiones:
  padre:
    - "[[KIR-00]]"
  hermanas:
    - "[[NTR-KIR-00.1]]"
  hijas: []
  prerequisitos: []
  conceptos_relacionados:
    - "[[NTA-KIR-00.3]]"
  usado_en:
    - "[[KIR-00]]"
advertencia: ""
contexto_aplicacion: |
  Tabla visual de tipo SI/NO que guía las decisiones críticas:
  ¿Evacuar o refugiarse? ¿Mover heridos o esperar ayuda?
  ¿Quedarse o buscar recursos? Formato visual para consulta
  instantánea bajo estrés.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion: []
  clima_optimo: {}
relevancia_supervivencia:
  justificacion: |
    Las decisiones incorrectas en los primeros minutos pueden
    ser irreversibles. Una tabla de decisión reduce la parálisis
    y los errores causados por el estrés.
  valor_estrategico:
    - Decisiones rápidas y correctas
    - Reducción de parálisis por análisis
    - Consistencia en respuesta de grupo
  tiempo_implementacion: Consulta en 30 segundos
  vida_util: Permanente
requerimientos:
  materiales_principales:
    - Impresión plastificada
  insumos_criticos: []
  herramientas: []
  conocimientos_previos: []
  tiempo_estimado: 30 segundos de consulta
riesgos_principales:
  - Situaciones no contempladas en la tabla
  - Aplicación mecánica sin juicio
bibliografia: []
fuentes_tradicionales: ""
bibliografia_detectada:
---

# ⚡ NTR-KIR-00.2: TABLA DE DECISIONES RÁPIDAS

### Si X Entonces Y — Decisiones Binarias para Crisis

---

> [!danger] 🎯 **PROPÓSITO**
> 
> En una crisis, el cerebro puede paralizarse. Esta tabla elimina la necesidad de pensar: solo encuentra tu situación y sigue la instrucción.
> 
> **Formato: SI [condición] → ENTONCES [acción]**

---
## 📑 Contenido de Esta Nota

```toc
```
---
## 🔴 DECISIONES DE VIDA O MUERTE (Actuar en segundos)


```text
═══════════════════════════════════════════════════════════════════
NIVEL ROJO: DECISIONES INMEDIATAS (0-60 segundos)
═══════════════════════════════════════════════════════════════════

SI hay fuego/humo en tu espacio
→ ENTONCES sal inmediatamente, cierra puertas tras de ti
→ IR A: [[KIR-01 Protocolo de Evacuación]]

SI hay agua subiendo rápidamente
→ ENTONCES sube al punto más alto disponible (techo, árbol, loma)
→ NO intentes cruzar agua corriente

SI el edificio está temblando (terremoto)
→ ENTONCES protégete bajo mesa sólida o junto a columna
→ ESPERA a que termine, luego evacúa

SI el mar retrocede inusualmente
→ ENTONCES corre a terreno alto (+30m) sin detenerte
→ NO recojas pertenencias, NO mires atrás

SI hay disparos cercanos
→ ENTONCES tírate al suelo, busca cobertura sólida (muro, motor)
→ NO corras hasta que haya silencio

SI alguien no respira
→ ENTONCES abre vía aérea (cabeza atrás, mentón arriba)
→ SI sigue sin respirar: RCP (30 compresiones, 2 ventilaciones)
→ IR A: [[KIR-05 Primeros Auxilios Vitales]]

SI hay hemorragia severa (sangre a chorros)
→ ENTONCES presión directa con lo que tengas
→ SI es extremidad y no para: torniquete
→ IR A: [[NPE-10.2.1 Control de Hemorragias]]

SI hueles gas fuerte
→ ENTONCES NO enciendas nada, abre ventanas, sal del área
→ NO uses interruptores eléctricos

═══════════════════════════════════════════════════════════════════
```

---

## 🟡 DECISIONES DE LAS PRIMERAS HORAS (Actuar en minutos)


```text
═══════════════════════════════════════════════════════════════════
NIVEL AMARILLO: DECISIONES DE ESTABILIZACIÓN (1-60 minutos)
═══════════════════════════════════════════════════════════════════

┌─────────────────────────────────────────────────────────────────┐
│ PREGUNTA: ¿QUEDARSE O MOVERSE?                                  │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ SI el lugar actual es seguro Y tienes recursos básicos         │
│ → ENTONCES quédate y establece campamento                      │
│                                                                 │
│ SI hay amenaza activa O el lugar no tiene agua/refugio         │
│ → ENTONCES muévete a ubicación mejor                           │
│                                                                 │
│ SI no sabes si es seguro                                        │
│ → ENTONCES quédate hasta evaluar (mínimo 2 horas)              │
│                                                                 │
│ SI estás herido gravemente                                      │
│ → ENTONCES quédate a menos que la ubicación sea mortal         │
│                                                                 │
│ SI tienes heridos que no pueden caminar                         │
│ → ENTONCES quédate y pide ayuda o fabrica camilla              │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ PREGUNTA: ¿QUÉ HACER PRIMERO?                                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ SI hay heridos graves                                           │
│ → ENTONCES primeros auxilios PRIMERO                           │
│ → IR A: [[KIR-05 Primeros Auxilios Vitales]]                   │
│                                                                 │
│ SI no hay heridos graves Y hace frío/calor extremo             │
│ → ENTONCES refugio PRIMERO                                     │
│ → IR A: [[KIR-02 Refugio Inmediato de Emergencia]]             │
│                                                                 │
│ SI no hay heridos Y clima tolerable Y no hay agua              │
│ → ENTONCES buscar agua PRIMERO                                 │
│ → IR A: [[KIR-01 Agua Segura en las Primeras 72 Horas]]        │
│                                                                 │
│ SI tienes todo básico cubierto                                  │
│ → ENTONCES organiza el grupo y planifica                       │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ PREGUNTA: ¿CÓMO CONSEGUIR AGUA?                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ SI hay río/quebrada cerca                                       │
│ → ENTONCES recolecta Y hierve 10 minutos o trata               │
│                                                                 │
│ SI hay lluvia                                                   │
│ → ENTONCES recolecta con cualquier recipiente limpio           │
│ → PUEDES beber sin tratar si recipiente está limpio            │
│                                                                 │
│ SI solo hay agua estancada (charco, pantano)                    │
│ → ENTONCES filtra con tela + hierve + espera sedimentar        │
│                                                                 │
│ SI no hay agua visible                                          │
│ → ENTONCES busca: vegetación verde, animales, insectos, valles │
│ → IR A: [[KIR-01 Agua Segura en las Primeras 72 Horas]]        │
│                                                                 │
│ SI hay agua de mar solamente                                    │
│ → ENTONCES NO bebas, destila si tienes fuego y recipientes     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ PREGUNTA: ¿CÓMO HACER FUEGO?                                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ SI tienes encendedor/fósforos                                   │
│ → ENTONCES úsalos, AHORRA para emergencias                     │
│                                                                 │
│ SI tienes lupa/vidrio Y hay sol                                 │
│ → ENTONCES concentra luz en yesca seca                         │
│                                                                 │
│ SI tienes batería + cables/lana de acero                        │
│ → ENTONCES cortocircuito controlado en yesca                   │
│                                                                 │
│ SI no tienes nada moderno                                       │
│ → ENTONCES arco de fricción o taladro de mano                  │
│ → IR A: [[KIR-03 Fuego - Encendido y Mantenimiento]]           │
│                                                                 │
│ SI todo está mojado                                             │
│ → ENTONCES busca interior de troncos, corteza de abedul        │
│ → Raspa para hacer virutas finas secas                         │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════
```

---

## 🟢 DECISIONES DE ESTABLECIMIENTO (Actuar en horas/días)


```text
═══════════════════════════════════════════════════════════════════
NIVEL VERDE: DECISIONES DE SOSTENIMIENTO (horas a días)
═══════════════════════════════════════════════════════════════════

┌─────────────────────────────────────────────────────────────────┐
│ PREGUNTA: ¿CÓMO CONSEGUIR COMIDA?                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ SI conoces plantas comestibles de la zona                       │
│ → ENTONCES recolecta lo que SEGURO reconoces                   │
│ → NUNCA comas lo que no estés 100% seguro                      │
│                                                                 │
│ SI no conoces plantas pero hay agua (río, lago)                 │
│ → ENTONCES pesca o busca cangrejos/caracoles                   │
│ → SIEMPRE cocina completamente                                 │
│                                                                 │
│ SI tienes materiales para trampas                               │
│ → ENTONCES instala trampas y revisa cada 12 horas              │
│                                                                 │
│ SI no tienes nada de lo anterior                                │
│ → ENTONCES prioriza agua y refugio, puedes 3 semanas sin comer │
│ → IR A: [[KIR-04 Alimentación de Emergencia]]                  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ PREGUNTA: ¿CÓMO PEDIR AYUDA/SEÑALIZAR?                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ SI hay aviones/helicópteros pasando                             │
│ → ENTONCES fuego con humo (hojas verdes), espejo, tela brillante│
│ → FORMA: Triángulo de 3 fuegos = señal de auxilio              │
│                                                                 │
│ SI hay otros sobrevivientes a distancia                         │
│ → ENTONCES silbato (3 pitidos = auxilio), gritos, señas         │
│                                                                 │
│ SI tienes radio                                                 │
│ → ENTONCES frecuencia de emergencia, mensaje corto y claro     │
│ → IR A: [[KIR-08 Señalización y Comunicación]]                 │
│                                                                 │
│ SI estás perdido y quieres ser encontrado                       │
│ → ENTONCES quédate en un lugar visible y señaliza              │
│ → NO camines sin dirección clara                               │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ PREGUNTA: ¿CÓMO MANEJAR AL GRUPO?                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ SI hay conflicto o pánico en el grupo                           │
│ → ENTONCES separa a los conflictivos, asigna tareas             │
│ → La ocupación reduce la ansiedad                              │
│                                                                 │
│ SI alguien quiere tomar decisiones arriesgadas solo             │
│ → ENTONCES escucha, negocia, pero no permitas división         │
│ → La separación reduce supervivencia de todos                  │
│                                                                 │
│ SI hay niños en el grupo                                        │
│ → ENTONCES asigna adulto responsable, mantenlos ocupados       │
│ → Protégelos de ver escenas traumáticas                        │
│                                                                 │
│ SI alguien está en shock psicológico                            │
│ → ENTONCES no lo dejes solo, tareas simples, paciencia         │
│ → IR A: [[NTA-KIR-00.2 Estados de Shock]]                      │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════
```

---

## 📋 TABLA DE REFERENCIA RÁPIDA POR SITUACIÓN

|Situación|Pregunta Clave|Respuesta SÍ|Respuesta NO|
|---|---|---|---|
|**Hay fuego cerca**|¿Puedo escapar?|Escapa ahora|Refugio, sella puertas, espera rescate|
|**Hay inundación**|¿Puedo subir?|Sube lo más alto|Flota (agárrate a algo), no nades contra corriente|
|**Terremoto**|¿Estoy dentro?|Bajo mesa o junto a columna|Aléjate de edificios y cables|
|**Hay heridos**|¿Respira?|Controla sangrado, posición|Abre vía aérea, RCP|
|**No hay agua**|¿Hay fuente a <1km?|Ve a buscar con recipientes|Busca indicadores (vegetación, valles)|
|**Hace frío**|¿Tengo material para refugio?|Construye refugio ya|Busca cueva, árbol caído, o muévete para generar calor|
|**Hace calor extremo**|¿Hay sombra?|Quédate en sombra hasta tarde|Cava hoyo (más fresco), cubre cabeza|
|**Estoy perdido**|¿Saben dónde estaba?|Quédate, señaliza|Busca agua, síguela hacia abajo (civilización)|
|**Hay amenaza humana**|¿Me han visto?|Negocia o huye según situación|Escóndete, evita, no confrontes|
|**Cae la noche**|¿Tengo refugio?|Prepara fuego, organiza guardia|Refugio improvisado urgente|

---

## 🔄 DIAGRAMA DE FLUJO MAESTRO


```text
                         ┌─────────────────┐
                         │ EVENTO OCURRE   │
                         └────────┬────────┘
                                  │
                                  ▼
                    ┌─────────────────────────┐
                    │ ¿PELIGRO INMEDIATO?     │
                    │ (fuego, agua, derrumbe, │
                    │  disparos, gas)         │
                    └────────────┬────────────┘
                                 │
              ┌──────────────────┴──────────────────┐
              ▼                                     ▼
         ┌────────┐                            ┌────────┐
         │   SÍ   │                            │   NO   │
         └────┬───┘                            └────┬───┘
              │                                     │
              ▼                                     ▼
    ┌───────────────────┐               ┌───────────────────┐
    │ ACTÚA PARA        │               │ EVALÚA:           │
    │ SOBREVIVIR        │               │ - Personas        │
    │ (tabla roja)      │               │ - Recursos        │
    └─────────┬─────────┘               │ - Entorno         │
              │                         └─────────┬─────────┘
              │                                   │
              ▼                                   ▼
    ┌───────────────────┐               ┌───────────────────┐
    │ ¿SEGURO AHORA?    │               │ ¿HAY HERIDOS?     │
    └─────────┬─────────┘               └─────────┬─────────┘
              │                                   │
         ┌────┴────┐                    ┌─────────┴─────────┐
         ▼         ▼                    ▼                   ▼
       [SÍ]      [NO]                 [SÍ]               [NO]
         │         │                    │                   │
         │         ▼                    ▼                   ▼
         │    Sigue huyendo      Primeros auxilios    ┌───────────┐
         │                             │              │¿CLIMA     │
         │                             │              │EXTREMO?   │
         ▼                             │              └─────┬─────┘
    ┌─────────────┐                    │                    │
    │ ÚNETE AL    │◄───────────────────┘           ┌───────┴───────┐
    │ FLUJO DE    │                                ▼               ▼
    │ EVALUACIÓN  │                              [SÍ]            [NO]
    └─────────────┘                                │               │
                                                   ▼               ▼
                                             Refugio         Buscar agua
                                             primero         primero
                                                   │               │
                                                   └───────┬───────┘
                                                           │
                                                           ▼
                                                   ┌───────────────┐
                                                   │ ESTABLECER    │
                                                   │ CAMPAMENTO    │
                                                   │ Y RUTINAS     │
                                                   └───────────────┘
```

---

## 🔗 Navegación

|⬅️ Anterior NTR|🏠 Documento Padre|➡️ Siguiente|
|---|---|---|
|[[NTR-KIR-00.1 Checklist Imprimible de Crisis]]|[[KIR-00 Evaluación Rápida de la Situación]]|[[NTR-KIR-00.3 Códigos de Señales de Emergencia]]|

---


```text
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
NTR-KIR-00.2 | Tabla de Decisiones Rápidas | Proyecto Cassandra
Si X, entonces Y. No pienses, actúa.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```
