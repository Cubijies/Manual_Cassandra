---
id: KIR-01
titulo: Agua Segura en las Primeras 72 Horas
subtitulo: Protocolo de obtención y potabilización de agua de emergencia
tipo: Kit de Intervención Rápida
capitulo: KIR
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-05-29
prioridad: CRÍTICA
nivel_criticidad: VITAL
complejidad: Básico
dificultad: Baja
nivel_riesgo: Alto
categorias:
  - Emergencia Inmediata
  - Agua
  - Potabilización
  - Supervivencia Básica
tags:
  - piedra-rosetta
  - kit-intervencion-rapida
  - agua
  - potabilizacion
  - deshidratacion
  - hervido
  - emergencia
  - agua-radiactiva
  - filtro-anti-fallout
  - cesio-137
  - yodo-131
  - decaimiento
alias:
  - Agua de Emergencia
  - Emergency Water
  - Potabilización Rápida
conexiones:
  padre: []
  hermanas:
    - "[[KIR-00]]"
    - "[[KIR-02]]"
    - "[[KIR-03]]"
    - "[[KIR-04]]"
    - "[[KIR-05]]"
  hijas:
    - "[[NPE-KIR-01.1]]"
    - "[[NTA-KIR-01.1]]"
    - "[[NTR-KIR-01.1]]"
    - "[[NPE-KIR-01.6]]"
    - "[[NPE-KIR-01.7]]"
    - "[[NTA-KIR-01.5]]"
    - "[[NTA-KIR-01.6]]"
    - "[[NTR-KIR-01.4]]"
    - "[[NTR-KIR-01.5]]"
prerequisitos:
  - "[[KIR-00]]"
conceptos_relacionados:
  - "[[PC-2.5]]"
  - "[[PC-14.2 Obtención de Agua en Entornos Críticos]]"
  - "[[CON-92]]"
usado_en:
  - "[[PC-16.0]]"
advertencia: |
  ╔══════════════════════════════════════════════════════════════════╗
  ║  💧 AGUA: SEGUNDA PRIORIDAD DESPUÉS DEL AIRE                    ║
  ╠══════════════════════════════════════════════════════════════════╣
  ║  Sin agua, la muerte ocurre en 3 días (menos en climas cálidos).║
  ║  NUNCA beber agua de fuente desconocida sin tratar.             ║
  ║  La deshidratación reduce capacidad física y mental ANTES de    ║
  ║  que aparezcan síntomas obvios.                                 ║
  ╚══════════════════════════════════════════════════════════════════╝
contexto_aplicacion: |
  Protocolo para las primeras 72 horas cuando no hay acceso a agua
  potable segura. Cubre: identificación de fuentes, métodos de
  potabilización sin tecnología, y reconocimiento de deshidratación.
  Para sistemas permanentes, ver Capítulo 2.
ambito_geografico:
  zona_primaria: Ecuador
  zonas_aplicacion:
    - Costa ecuatoriana
    - Sierra ecuatoriana
    - Amazonía ecuatoriana
  clima_optimo: {}
relevancia_supervivencia:
  justificacion: |
    El agua es la segunda necesidad más urgente después del aire.
    En Ecuador, el calor tropical acelera la deshidratación.
    La contaminación del agua causa enfermedades que pueden ser
    mortales sin atención médica disponible.
  valor_estrategico:
    - Prevención de deshidratación
    - Prevención de enfermedades hídricas
    - Autonomía en las primeras 72 horas críticas
  tiempo_implementacion: 30 minutos a 2 horas
  vida_util: Por evento (72 horas)
requerimientos:
  materiales_principales:
    - Recipiente para hervir
    - Fuente de calor
    - Recipiente de almacenamiento limpio
  insumos_criticos:
    - Fuente de agua (cualquiera)
  herramientas:
    - Tela para filtrado grueso (opcional)
  conocimientos_previos: []
  tiempo_estimado: Variable según método
riesgos_principales:
  - Beber agua contaminada
  - No hervir suficiente tiempo
  - Recontaminar agua tratada
  - Deshidratación antes de encontrar agua
bibliografia:
  - OMS - Guías para la calidad del agua potable
  - CDC - Emergency Water Treatment
fuentes_tradicionales: Conocimiento ancestral de comunidades rurales
bibliografia_detectada:
  - Beeson_1946
  - ZrcherE_2001
---

# 💧 KIR-01: AGUA SEGURA EN LAS PRIMERAS 72 HORAS

## Obtención, Potabilización y Almacenamiento de Emergencia

---
> [!quote]- 📜 **LA VOZ DEL SOBREVIVIENTE**
>
> *"El agua es vida. Sin ella, tres días es todo lo que tienes. Pero agua sucia puede matarte igual de rápido. Aprende a encontrarla, aprende a limpiarla, y nunca la desperdicies."*  
> — Sabiduría de supervivencia andina

## 🔴 LA REGLA FUNDAMENTAL

> [!danger]- ⚠️ **MEMORIZA ESTO**
>
> **3 DÍAS SIN AGUA = MUERTE**
>
> -   Después de 24 horas: Debilidad, dolor de cabeza, orina oscura
> -   Después de 48 horas: Confusión, mareo severo, riesgo de colapso
> -   Después de 72 horas: Fallo orgánico, alto riesgo de muerte
>
> **El agua es tu SEGUNDA prioridad** (después de amenazas inmediatas y refugio en clima extremo).

---
> [!danger] REGLA NUCLEAR PRIMARIA — LEE ESTO ANTES QUE NADA
> **HERVIR NO ELIMINA RADIACIÓN. FILTRAR CON ARENA NO ELIMINA RADIACIÓN. EL SOL NO ELIMINA RADIACIÓN.**
> 
> Si hubo detonación nuclear o fallout en tu región, los métodos clásicos de potabilización (hervido, SODIS, cloro, yodo) **solo matan microorganismos**. NO sacan el cesio-137, el yodo-131, el estroncio-90 ni el plutonio del agua.
> 
> **Hervir agua radiactiva la CONCENTRA** (evapora H₂O, deja los isótopos). Es peor que beberla cruda.
> 
> **Jerarquía REAL de agua post-detonación (primeras 2 semanas):**
> 1. 🟢 Agua embotellada/enlatada SELLADA antes del evento (única segura sin tratar)
> 2. 🟢 Agua de tuberías de planta baja drenada en las primeras 2 h
> 3. 🟢 Agua del tanque del inodoro (cisterna, no taza) si la casa estaba cerrada
> 4. 🟢 Agua del calefón / termotanque
> 5. 🟡 Agua subterránea de pozo profundo (>30 m) con tapa intacta → filtrar con tierra+carbón
> 6. 🔴 Agua de río/lago/quebrada → filtrar con tierra+carbón, después hervir
> 7. ⚫ **AGUA DE LLUVIA DE LAS PRIMERAS 2 SEMANAS = VENENO.** Aunque parezca limpia.
> 8. ⚫ Nieve fresca caída tras la detonación = veneno (concentra fallout aéreo)
> 
> **Si solo tienes agua sospechosa de fallout:** aplica el filtro de 3 capas tierra/carbón/tela (ver bloque 3.8 abajo) ANTES de hervir. Reduce hasta 90% de partículas radiactivas. No es perfecto, pero es la diferencia entre semanas y meses de vida.

---
> [!summary]- 📑 Contenido de Esta Nota
>
> ```toc
> min_depth: 1
> max_depth: 3
> ````

## 🧭 MAPA DE NAVEGACIÓN DE ESTE DOCUMENTO

> [!example]-
>
> ````text
> ┌─────────────────────────────────────────────────────────────────┐
> │                    KIR-01: AGUA SEGURA                          │
> │                    ══════════════════                           │
> │                                                                 │
> │  ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐  │
> │  │ FASE 1   │───▶│ FASE 2   │───▶│ FASE 3   │───▶│ FASE 4   │  │
> │  │ Evaluar  │    │ Localizar│    │ Potabi-  │    │ Almacenar│  │
> │  │ Necesidad│    │ Fuentes  │    │ lizar    │    │ y Racionar│ │
> │  └────┬─────┘    └────┬─────┘    └────┬─────┘    └────┬─────┘  │
> │       │               │               │               │        │
> │       ▼               ▼               ▼               ▼        │
> │  ¿Cuánta agua   ¿Dónde hay     ¿Cómo hacerla   ¿Cómo guardarla│
> │  necesitamos?    agua?          segura?         y usarla?      │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ````

## ⚡ RESUMEN ULTRA-RÁPIDO (1 minuto)

> [!tip]- 🎯 **LO ESENCIAL**
>
> **Paso**	**Acción**	**Tiempo**
> **1**	**Evalúa** cuánta agua tienes y necesitas	1 min
> **2**	**Localiza** fuente de agua más cercana	Variable
> **3**	**Potabiliza** SIEMPRE antes de beber	10-30 min
> **4**	**Almacena** en recipientes limpios y cubiertos	Continuo
>
> **REGLA DE ORO**: Si tienes DUDA sobre el agua, **HIÉRVELA**.  
> 1 minuto de hervor mata casi todo lo peligroso.

## 📋 FASE 1: EVALUAR NECESIDADES DE AGUA

### 1.1 ¿Cuánta Agua Necesitamos?

> [!abstract]- 📊 **REQUERIMIENTOS DIARIOS**
>
> ````text
> NECESIDADES DE AGUA POR PERSONA/DÍA:
> ═══════════════════════════════════════════════════════════════
>
> SUPERVIVENCIA MÍNIMA (solo sobrevivir, sin actividad):
> ┌─────────────────────────────────────────────────────────────┐
> │  Clima fresco, reposo:     0.5 - 1 litro/día               │
> │  Clima templado:           1 - 1.5 litros/día              │
> │  Clima caliente:           1.5 - 2 litros/día              │
> └─────────────────────────────────────────────────────────────┘
>
> FUNCIONAL (poder trabajar y moverse):
> ┌─────────────────────────────────────────────────────────────┐
> │  Clima fresco, actividad moderada:    2 litros/día         │
> │  Clima templado, actividad moderada:  2.5 - 3 litros/día   │
> │  Clima caliente, actividad intensa:   4 - 6 litros/día     │
> └─────────────────────────────────────────────────────────────┘
>
> GRUPOS ESPECIALES (necesitan más):
> ┌─────────────────────────────────────────────────────────────┐
> │  Mujeres embarazadas:      +0.5 litro/día                  │
> │  Madres lactando:          +1 litro/día                    │
> │  Personas con diarrea:     +1-2 litros/día (reponer)       │
> │  Fiebre:                   +0.5 litro por cada grado       │
> └─────────────────────────────────────────────────────────────┘
>
> ═══════════════════════════════════════════════════════════════
> ````

### 1.2 Cálculo Rápido para tu Grupo

> [!info]-
>
> ````text
> CÁLCULO DE AGUA PARA 72 HORAS:
> ═══════════════════════════════════════════════════════════════
>
> Número de personas:           _____
> Litros por persona por día:   _____ (usar 2L como mínimo)
> Días:                         3
>
> TOTAL NECESARIO = Personas × Litros × 3 días
>
> Ejemplo:
>   5 personas × 2 litros × 3 días = 30 litros necesarios
>
> TU CÁLCULO:
>   _____ × _____ × 3 = _____ litros necesarios
>
> INVENTARIO ACTUAL:
>   Agua disponible ahora:      _____ litros
>   DÉFICIT:                    _____ litros (a conseguir)
>
> ═══════════════════════════════════════════════════════════════
> ````

### 1.3 Señales de Deshidratación

> [!danger]- **RECONOCE LAS ETAPAS**
>
> ````text
> ETAPAS DE DESHIDRATACIÓN:
> ═══════════════════════════════════════════════════════════════
>
> 🟢 LEVE (1-3% pérdida de peso corporal):
>    • Sed
>    • Boca seca
>    • Orina amarilla oscura
>    • Menor frecuencia de orina
>    → ACCIÓN: Beber agua, descansar
>
> 🟡 MODERADA (3-6% pérdida):
>    • Dolor de cabeza
>    • Mareo
>    • Fatiga intensa
>    • Orina muy oscura o escasa
>    • Piel que "no vuelve" al pellizcar
>    → ACCIÓN: Beber urgente, sombra, reposo absoluto
>
> 🔴 SEVERA (6-10% pérdida):
>    • Confusión mental
>    • Pulso rápido y débil
>    • Respiración rápida
>    • Ojos hundidos
>    • No hay orina
>    • Desmayo
>    → ACCIÓN: EMERGENCIA MÉDICA, rehidratación urgente
>
> ⚫ CRÍTICA (+10% pérdida):
>    • Pérdida de consciencia
>    • Convulsiones
>    • Fallo orgánico
>    → Sin tratamiento = MUERTE
>
> ═══════════════════════════════════════════════════════════════
> ````

#### Prueba del Pellizco (Turgencia de Piel)

> [!info]-
>
> ````text
> PRUEBA DE TURGENCIA:
> ═══════════════════════════════════════════════════════════════
>
> 1. Pellizca la piel del dorso de la mano
>
>    ┌─────────┐
>    │  /\     │ ← Pellizca y levanta
>    │ /  \    │
>    │/    \   │
>    └─────────┘
>
> 2. Suelta y observa cuánto tarda en volver a su lugar
>
>    NORMAL:        < 1 segundo (inmediato) ✅
>    DESHIDRATADO:  1-2 segundos ⚠️
>    SEVERO:        > 2 segundos, "queda parada" 🔴
>
> ═══════════════════════════════════════════════════════════════
> ````

📚 *Procedimiento detallado:* → [[NTA-KIR-01.1 Señales de Deshidratación]]


### 1.4 Lectura Analógica de la Ebullición en Altura (Sierra)

> [!info] CÓMO SABER QUE EL AGUA REALMENTE HIERVE A 2.850 m (QUITO)
> En altura el agua "parece" hervir antes de tiempo. Burbujitas laterales NO son ebullición real. Si te confías, el patógeno sobrevive.
> 
> **Las 3 fases visuales de ebullición:**
> 
> 1. **🫧 Fase de burbujitas perlas (NO sirve)** — burbujas finas pegadas a las paredes y fondo, agua quieta. Es solo aire disuelto saliendo. ~70–80°C. **NO empieces a contar.**
> 2. **🫧🫧 Fase de "ojo de pez" (NO sirve aún)** — burbujas medianas que suben aisladas, una aquí, otra allá. Empieza a sonar como un susurro. ~85–90°C. **NO empieces a contar.**
> 3. **🫧🫧🫧 Fase de columna continua (EMPIEZA EL CONTEO)** — burbujas grandes ascienden desde el fondo en chorro continuo, la superficie del agua "salta" y se rompe. Sonido fuerte y constante. Esto es ebullición real. **AHORA cuenta los minutos.**
> 
> **Conteo analógico sin reloj:**
> - 1 minuto ≈ recitar el Padre Nuestro 2 veces, lento.
> - 3 minutos ≈ cantar el Himno Nacional del Ecuador completo 1 vez.
> - 5 minutos ≈ contar de 1 a 300 con ritmo de segundero ("mil uno, mil dos…").
> 
> **Indicador táctil de altitud (si no sabes a cuánto estás):**
> - Si al respirar profundo y caminar 50 pasos te falta el aire → estás sobre 2.500 m → hierve mínimo **5 min**.
> - Si te cuesta encender fuego (la llama queda azul-débil) → estás sobre 3.500 m → hierve mínimo **10 min**.
---

## 📋 FASE 2: LOCALIZAR FUENTES DE AGUA

> [!note]- 🎯 **OBJETIVO**
>
> Encontrar agua en tu entorno. Recuerda: CUALQUIER agua encontrada debe ser considerada contaminada hasta que la trates.

### 2.1 Jerarquía de Fuentes de Agua (de más segura a menos segura)

> [!info]-
>
> ````text
> JERARQUÍA DE FUENTES:
> ═══════════════════════════════════════════════════════════════
>
> 🟢 MÁS SEGURAS (aún así, trata si puedes):
>    1. Agua de lluvia recién recolectada
>    2. Agua de manantial en origen (brota de roca)
>    3. Agua subterránea de pozo profundo
>    4. Nieve/hielo derretido (sin contaminación visible)
>
> 🟡 REQUIEREN TRATAMIENTO OBLIGATORIO:
>    5. Ríos de montaña (corriente rápida, agua clara)
>    6. Quebradas de agua corriente
>    7. Lagos limpios
>    8. Agua de plantas (bambú, vid, plátano)
>
> 🔴 ALTO RIESGO (tratamiento intensivo o evitar):
>    9. Ríos de tierras bajas
>    10. Agua estancada (charcos, pantanos)
>    11. Agua cerca de asentamientos humanos
>    12. Agua con olor, color o sabor extraño
>
> ⚫ NUNCA USAR (ni siquiera tratada):
>    13. Agua de mar (sin destilación)
>    14. Agua con químicos/combustible visible
>    15. Agua de alcantarillado
>    16. Orina (mito de supervivencia - NO funciona)
>
> ═══════════════════════════════════════════════════════════════
> ````

### 2.2 Cómo Encontrar Agua por Bioma (Ecuador)

#### 🌊 COSTA ECUATORIANA (Esmeraldas, Manabí, Guayas, El Oro)

> [!info]-
>
> ````text
> FUENTES DE AGUA EN COSTA:
> ═══════════════════════════════════════════════════════════════
>
> BUSCAR:
> ☐ Ríos: Abundantes, pero contaminados cerca de poblaciones
> ☐ Esteros: Agua salobre - NO potable sin desalinización
> ☐ Pozos: Comunes en zonas rurales
> ☐ Lluvia: Excelente fuente en temporada húmeda (dic-mayo)
> ☐ Cocos: Agua de coco es segura y nutritiva
> ☐ Plantas: Caña de azúcar, piña silvestre
>
> EVITAR:
> ☒ Agua de manglar (salada)
> ☒ Estanques cerca de cultivos (pesticidas)
> ☒ Agua estancada (mosquitos, parásitos)
>
> ÉPOCA SECA (jun-nov):
> • Buscar cauces de ríos secos - cavar 30-50 cm
> • El agua está bajo la arena
>
> TÉCNICA DEL POZO EN ARENA:
>
>     Playa o lecho de río seco
>     ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
>     ░░░░░░░░░░░░░░░░░░░░  ← Arena superficial
>     ░░░░┌────────┐░░░░░░
>     ░░░░│ Pozo   │░░░░░░  ← Cavar 50cm - 1m
>     ░░░░│~~~~~~~~│░░░░░░  ← Agua filtra
>     ░░░░└────────┘░░░░░░
>     ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒  ← Capa impermeable
>
>     Dejar reposar 30 min, recoger agua que se acumula.
>     SIEMPRE hervir antes de beber.
>
> ═══════════════════════════════════════════════════════════════
> ````

#### ⛰️ SIERRA ECUATORIANA (Pichincha, Cotopaxi, Tungurahua, Azuay, etc.)

> [!info]-
>
> ````text
> FUENTES DE AGUA EN SIERRA:
> ═══════════════════════════════════════════════════════════════
>
> BUSCAR:
> ☐ Manantiales/vertientes: Abundantes, agua fría y clara
> ☐ Quebradas de montaña: Corriente rápida, buena calidad
> ☐ Ríos de altura: Menos contaminados que en valles
> ☐ Acequias: Canales de riego - tratar siempre
> ☐ Lluvia: Frecuente, especialmente en páramo
> ☐ Neblina/rocío: Recolectable con telas
>
> PÁRAMO (sobre 3500m):
> ☐ Lagunas de altura: Agua fría, relativamente limpia
> ☐ Humedales (bofedales): Agua filtrada por vegetación
> ☐ Riachuelos: Numerosos, agua de deshielo/lluvia
>
> EVITAR:
> ☒ Agua cerca de minas (metales pesados)
> ☒ Ríos en valles poblados (Machángara, Guayllabamba)
> ☒ Agua estancada en altura (puede tener parásitos)
>
> INDICADORES DE MANANTIALES:
> • Vegetación más verde en una zona
> • Animales frecuentando un punto
> • Musgo abundante en rocas
> • Sonido de agua bajo tierra
>
> CUIDADO EN ZONAS VOLCÁNICAS:
> ⚠️ Cerca de volcanes activos el agua puede tener:
>    - Azufre (olor a huevo podrido)
>    - Minerales tóxicos
>    - Temperatura elevada
>    → Evitar o tratar con precaución extra
>
> ═══════════════════════════════════════════════════════════════
> ````

#### 🌳 AMAZONÍA ECUATORIANA (Napo, Orellana, Pastaza, Sucumbíos, Morona)

> [!info]-
>
> ````text
> FUENTES DE AGUA EN AMAZONÍA:
> ═══════════════════════════════════════════════════════════════
>
> BUSCAR:
> ☐ Ríos principales: Abundantes, pero con sedimentos
> ☐ Quebradas pequeñas: Mejor calidad que ríos grandes
> ☐ Agua de lluvia: Diaria, excelente fuente
> ☐ Lianas de agua: Cortar, dejar escurrir (bejuco de agua)
> ☐ Palmas: Agua acumulada en bases de hojas
> ☐ Bambú: Agua almacenada en entrenudos
>
> PLANTAS QUE ALMACENAN AGUA:
>
> LIANA/BEJUCO DE AGUA:
>     ┌──────────────────┐
>     │  ~~~~            │
>     │  │   Cortar aquí │ ← Corte superior primero
>     │  │               │
>     │  │               │
>     │  │               │
>     │  ▼               │ ← Dejar escurrir en recipiente
>     │  💧💧💧          │
>     │  ┌───┐           │
>     │  │   │ Recipiente│
>     │  └───┘           │
>     └──────────────────┘
>
>     IMPORTANTE: Cortar arriba PRIMERO, luego abajo.
>     Si cortas abajo primero, el agua no sale.
>
> BAMBÚ (GUADÚA):
>     ┌──────────────────┐
>     │   Entrenudo      │
>     │  ┌───────────┐   │
>     │  │  ~~~~~~~~ │   │ ← Agua acumulada
>     │  │           │   │
>     │  └───────────┘   │
>     │   Perforar aquí  │ ← Hacer agujero pequeño
>     │        ▼         │
>     │       💧         │
>     └──────────────────┘
>
> EVITAR:
> ☒ Agua estancada (parásitos, mosquitos)
> ☒ Pozas con peces muertos
> ☒ Agua cerca de explotaciones petroleras
> ☒ Ríos después de lluvias intensas (sedimentos)
>
> PELIGROS ESPECÍFICOS DE AMAZONÍA:
> ⚠️ El agua puede contener:
>    - Parásitos intestinales
>    - Amebas
>    - Bacterias
>    - Larvas de moscas/mosquitos
> → SIEMPRE hervir mínimo 1 minuto
>
> ═══════════════════════════════════════════════════════════════
> ````

### 2.3 Indicadores Naturales de Agua Cercana

> [!tip]- **LA NATURALEZA TE GUÍA**
>
> ````text
> SEÑALES QUE INDICAN AGUA:
> ═══════════════════════════════════════════════════════════════
>
> 🐦 COMPORTAMIENTO ANIMAL:
> • Aves volando bajo en línea recta al atardecer → van al agua
> • Rastros de animales convergiendo → llevan al agua
> • Insectos abundantes (especialmente mosquitos, abejas)
> • Ranas croando → agua muy cerca
> • Hormigas subiendo un árbol → puede haber agua en el árbol
>
> 🌿 VEGETACIÓN:
> • Vegetación más verde/densa que alrededores
> • Sauces, álamos, platanares → agua en suelo
> • Juncos, totora, carrizos → agua superficial o muy cerca
> • Musgos abundantes en rocas → humedad constante
>
> 🏔️ TERRENO:
> • Fondo de valles y quebradas
> • Base de acantilados
> • Depresiones en el terreno
> • Curvas externas de ríos secos (cavar ahí)
>
> 👂 SONIDOS:
> • Murmullo de agua corriente
> • Croar de ranas
> • Zumbido de insectos concentrado
>
> ═══════════════════════════════════════════════════════════════
> ```

📚 *Procedimiento detallado:* → [[NTA-KIR-01.3 Plantas Indicadoras de Agua]]  
📚 *Procedimiento de localización:* → [[NPE-KIR-01.1 Localización de Fuentes de Agua]]

### 2.4 Reclasificación de Fuentes en Escenario Nuclear

> [!warning] LA JERARQUÍA CAMBIA POST-DETONACIÓN
> Lo que en escenario normal era 🟢 (agua de lluvia, manantial) pasa a ⚫ durante las primeras 2 semanas de fallout. Lo que era 🔴 (tubería urbana cerrada) pasa a 🟢.
> 
> | Fuente | Normal | Post-detonación 72 h | Post-detonación 2 sem |
> |---|---|---|---|
> | **Lluvia recién caída** | 🟢 Mejor | ⚫ Veneno | 🟡 Filtrar+hervir |
> | **Manantial expuesto** | 🟢 | 🔴 | 🟡 |
> | **Río rápido** | 🟡 | 🔴 | 🟡 |
> | **Pozo profundo tapado** | 🟢 | 🟢 | 🟢 |
> | **Tanque elevado de casa** | 🟢 | ⚫ (entró ceniza) | 🔴 |
> | **Cisterna baja de inodoro** | 🟡 | 🟢 | 🟢 |
> | **Calefón/termotanque** | 🟢 | 🟢 | 🟢 |
> | **Botella sellada pre-evento** | 🟢 | 🟢🟢 | 🟢🟢 |
> 
> **Regla mnemotécnica:** *"Lo que estaba TAPADO antes, vive. Lo que estaba ABIERTO al cielo, mata."*

> [!info] RIESGO ISOTÓPICO POR BIOMA ECUATORIANO
> - **🌊 COSTA:** los esteros y manglares concentran fallout marino por evaporación. **No uses agua de estuario aunque la destiles.** Los pozos costeros poco profundos (<10 m) se contaminan en 7–14 días.
> - **⛰️ SIERRA:** los **bofedales del páramo actúan como esponjas de fallout** — el agua que parece más limpia (charcos altoandinos) es la peor. Busca **vertientes que brotan de roca profunda** en media-ladera, NUNCA agua acumulada en superficie.
> - **🌳 AMAZONÍA:** el **dosel selvático intercepta** parte del fallout seco, pero la lluvia lo lava al suelo. **El agua de río se "limpia" más rápido por dilución (5–7 días vs. 2 semanas)**, pero los sedimentos del fondo y las orillas quedan radiactivos por años. Bebe del centro de corriente, jamás del remanso.
---

## 📋 FASE 3: POTABILIZACIÓN DEL AGUA

> [!danger]- 🔴 **REGLA CRÍTICA**
>
> **TODA agua de fuente natural debe considerarse CONTAMINADA.**
>
> Incluso agua cristalina puede contener:
>
> -   Bacterias (E. coli, Salmonella, Cólera)
> -   Parásitos (Giardia, Cryptosporidium, amebas)
> -   Virus (Hepatitis A, Rotavirus)
>
> **Una sola infección puede matarte** cuando no hay hospitales ni medicinas.

### 3.1 Métodos de Potabilización - Resumen

> [!info]-
>
> ````text
> MÉTODOS DE POTABILIZACIÓN:
> ═══════════════════════════════════════════════════════════════
>
> MÉTODO          │ EFECTIVIDAD │ REQUIERE     │ TIEMPO
> ════════════════╪═════════════╪══════════════╪═══════════════
> Hervido         │ ⭐⭐⭐⭐⭐      │ Fuego, olla  │ 1-10 min
> SODIS (solar)   │ ⭐⭐⭐⭐       │ Botella, sol │ 6-48 horas
> Cloro           │ ⭐⭐⭐⭐       │ Cloro        │ 30 min
> Yodo            │ ⭐⭐⭐⭐       │ Yodo         │ 30 min
> Filtración      │ ⭐⭐⭐        │ Materiales   │ Variable
> UV (si hay)     │ ⭐⭐⭐⭐⭐      │ Lámpara UV   │ 1-2 min
> Destilación     │ ⭐⭐⭐⭐⭐      │ Fuego, olla  │ 30+ min
>
> ⭐⭐⭐⭐⭐ = Elimina bacterias, virus Y parásitos
> ⭐⭐⭐⭐  = Elimina bacterias y virus, variable con parásitos
> ⭐⭐⭐   = Mejora calidad pero no garantiza eliminación total
>
> ═══════════════════════════════════════════════════════════════
> ````

### 3.2 MÉTODO 1: HERVIDO (El Más Confiable)

> [!success]- **EL MÉTODO MÁS EFECTIVO Y SIMPLE**
>
> Si tienes fuego y un recipiente, **el hervido es tu mejor opción**.
>
> ````text
> PROTOCOLO DE HERVIDO:
> ═══════════════════════════════════════════════════════════════
>
> PASO 1: PRE-FILTRAR
> • Si el agua tiene sedimentos, filtrar primero
> • Usar tela, camiseta, o dejar sedimentar 30 min
> • Esto no potabiliza, solo aclara
>
> PASO 2: HERVIR
> • Llevar a ebullición completa (burbujas grandes)
> • Mantener hirviendo según altitud:
>
>   ┌────────────────────────────────────────────────────────┐
>   │ TIEMPO DE HERVIDO SEGÚN ALTITUD                       │
>   ├──────────────────────────┬─────────────────────────────┤
>   │ Nivel del mar - 1000m    │ 1 minuto                   │
>   │ 1000m - 2000m (Guayaquil)│ 3 minutos                  │
>   │ 2000m - 3000m (Quito)    │ 5 minutos                  │
>   │ 3000m - 4000m (Páramo)   │ 10 minutos                 │
>   │ Sobre 4000m              │ 15 minutos                 │
>   └──────────────────────────┴─────────────────────────────┘
>
>   ¿POR QUÉ MÁS TIEMPO EN ALTURA?
>   El agua hierve a menor temperatura en altura.
>   A 4000m hierve a ~86°C en vez de 100°C.
>   Necesita más tiempo para matar todo.
>
> PASO 3: ENFRIAR Y ALMACENAR
> • Dejar enfriar tapado (evitar recontaminación)
> • Almacenar en recipiente limpio con tapa
> • Consumir en 24 horas si es posible
>
> PASO 4: MEJORAR SABOR (opcional)
> • El agua hervida sabe "plana"
> • Pasar de un recipiente a otro varias veces (airear)
> • Añadir pizca de sal si disponible
>
> ═══════════════════════════════════════════════════════════════
> ````

📚 *Tabla completa de tiempos:* → [[NTR-KIR-01.1 Tabla de Tiempos de Hervido por Altitud]]

### 3.3 MÉTODO 2: SODIS (Desinfección Solar)

> [!note]- **CUANDO NO HAY FUEGO**
>
> Usa el sol para desinfectar agua. Funciona, pero requiere tiempo y condiciones adecuadas.
>
> ````text
> PROTOCOLO SODIS:
> ═══════════════════════════════════════════════════════════════
>
> REQUISITOS:
> • Botella plástica transparente (PET - tipo de gaseosa)
> • Agua relativamente clara (si turbia, pre-filtrar)
> • Sol directo
>
> PASO 1: PREPARAR BOTELLA
> • Lavar botella con un poco del agua a tratar
> • Llenar 3/4, agitar 20 segundos (oxigena)
> • Llenar completamente
>
> PASO 2: EXPONER AL SOL
>
>     ☀️☀️☀️ SOL DIRECTO ☀️☀️☀️
>            ↓↓↓↓↓↓↓↓↓
>     ┌─────────────────────────┐
>     │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │ ← Superficie reflectante
>     │                         │   (metal, aluminio,
>     │  ═══════════════════    │    cartón blanco)
>     │     Botella acostada    │
>     │  ═══════════════════    │
>     │                         │
>     └─────────────────────────┘
>
>     • Acostar botella (más superficie expuesta)
>     • Sobre superficie reflectante si es posible
>
> PASO 3: TIEMPO DE EXPOSICIÓN
>
>   ┌────────────────────────────────────────────────────────┐
>   │ TIEMPO SODIS SEGÚN CONDICIONES                        │
>   ├──────────────────────────────┬─────────────────────────┤
>   │ Sol pleno, cielo despejado   │ 6 horas                │
>   │ Sol con nubes intermitentes  │ 12 horas (2 días)      │
>   │ Muy nublado                  │ 48 horas o más         │
>   │ Lluvia/tormenta              │ NO FUNCIONA            │
>   └──────────────────────────────┴─────────────────────────┘
>
> LIMITACIONES:
> ⚠️ No funciona con agua muy turbia
> ⚠️ No funciona en botellas de vidrio oscuro o plástico opaco
> ⚠️ No elimina químicos
> ⚠️ Menos efectivo contra algunos parásitos
>
> ═══════════════════════════════════════════════════════════════
> ````

### 3.4 MÉTODO 3: TRATAMIENTO QUÍMICO (Cloro/Yodo)

> [!warning]- **SI TIENES ACCESO A QUÍMICOS**
>
> ````text
> TRATAMIENTO CON CLORO (Lejía/Blanqueador):
> ═══════════════════════════════════════════════════════════════
>
> IMPORTANTE: Usar cloro SIN perfume, SIN aditivos
>            Solo hipoclorito de sodio 5-6%
>
> DOSIFICACIÓN:
> ┌────────────────────────────────────────────────────────────┐
> │ Concentración del cloro │ Gotas por litro de agua        │
> ├─────────────────────────┼──────────────────────────────────┤
> │ 1% (poco común)         │ 10 gotas                        │
> │ 5-6% (lejía común)      │ 2 gotas (agua clara)           │
> │                         │ 4 gotas (agua turbia)          │
> │ 10% (concentrado)       │ 1 gota                          │
> └─────────────────────────┴──────────────────────────────────┘
>
> PROCEDIMIENTO:
> 1. Pre-filtrar si está turbia
> 2. Añadir gotas según tabla
> 3. Mezclar bien
> 4. Esperar 30 minutos antes de beber
> 5. Debe oler ligeramente a cloro (si no, añadir más)
>
> ═══════════════════════════════════════════════════════════════
>
> TRATAMIENTO CON YODO:
> ═══════════════════════════════════════════════════════════════
>
> DOSIFICACIÓN (Tintura de yodo 2%):
> • Agua clara: 5 gotas por litro
> • Agua turbia: 10 gotas por litro
> • Esperar: 30 minutos (agua tibia) o 60 min (agua fría)
>
> CONTRAINDICACIONES:
> ⚠️ NO usar yodo si:
>    - Embarazadas
>    - Personas con problemas de tiroides
>    - Niños menores de 2 años
>    - Uso prolongado (+3 semanas)
>
> ═══════════════════════════════════════════════════════════════
> ````

📚 *Dosificación completa:* → [[NTR-KIR-01.2 Dosificación de Cloro y Yodo]]

### 3.5 MÉTODO 4: FILTRACIÓN IMPROVISADA

> [!note]- **MEJORA LA CALIDAD PERO NO POTABILIZA COMPLETAMENTE**
>
> La filtración remueve sedimentos, parásitos grandes, y mejora el sabor.  
> **Pero NO elimina bacterias ni virus por sí sola.**  
> **Combinar con hervido o tratamiento químico.**
>
> ````text
> FILTRO IMPROVISADO DE ARENA Y CARBÓN:
> ═══════════════════════════════════════════════════════════════
>
> MATERIALES:
> • Botella plástica grande o recipiente similar
> • Piedras/grava (tamaño de uña)
> • Arena fina (limpia)
> • Carbón vegetal (de fogata, triturado)
> • Tela o pasto para tapar agujeros
>
> CONSTRUCCIÓN:
>
>         Cortar fondo
>             ▼
>     ┌───────────────┐
>     │///////////////│ ← Tela o hierba (retiene arena)
>     ├───────────────┤
>     │ ite  ite  ite │
>     │   ite  ite    │ ← CARBÓN triturado (5-7 cm)
>     │ ite  ite  ite │   (absorbe químicos, mejora sabor)
>     ├───────────────┤
>     │...............│
>     │...............│ ← ARENA FINA (10-15 cm)
>     │...............│   (filtra partículas pequeñas)
>     ├───────────────┤
>     │ooo oooo ooo oo│
>     │ ooo oooo ooo  │ ← ARENA GRUESA / GRAVA FINA (5 cm)
>     ├───────────────┤
>     │ O   O   O   O │
>     │  O   O   O    │ ← PIEDRAS / GRAVA GRUESA (5 cm)
>     │ O   O   O   O │   (soporte, drenaje)
>     ├───────────────┤
>     │///////////////│ ← Tela (evita que salga material)
>     └───────┬───────┘
>             │ Salida (boca de botella)
>             ▼
>          💧💧💧
>         Agua filtrada
>         (AÚN HERVIR)
>
> USO:
> 1. Lavar el filtro pasando agua limpia 2-3 veces
> 2. Verter agua sucia por arriba lentamente
> 3. Recoger agua filtrada por abajo
> 4. HERVIR el agua filtrada antes de beber
> 5. Reemplazar materiales cada 50-100 litros
>
> ═══════════════════════════════════════════════════════════════
> ````

📚 *Procedimiento detallado:* → [[NPE-KIR-01.3 Filtración Improvisada]]

### 3.6 MÉTODO 5: DESTILACIÓN SOLAR DE EMERGENCIA

> [!tip]- **PARA AGUA MUY CONTAMINADA O SALADA**
>
> La destilación produce agua pura incluso de fuentes muy contaminadas. Es lenta pero efectiva.
>
> ````text
> DESTILADOR SOLAR SIMPLE:
> ═══════════════════════════════════════════════════════════════
>
> MATERIALES:
> • Hoyo en la tierra
> • Plástico transparente (1m × 1m aprox)
> • Recipiente pequeño
> • Piedra pequeña
> • Plantas verdes, orina, agua contaminada (fuente de humedad)
>
> CONSTRUCCIÓN:
>
>             ☀️ SOL ☀️
>                ↓
>     ════════════════════════════ Nivel del suelo
>     ╲                          ╱
>      ╲    Plástico            ╱
>       ╲   transparente       ╱
>        ╲        ↓           ╱
>         ╲   ┌──────┐       ╱
>          ╲  │piedra│      ╱
>           ╲ └──────┘     ╱
>            ╲    ↓       ╱
>             ╲   │      ╱   ← Punto más bajo
>              ╲  │     ╱      (condensación gotea aquí)
>               ╲ │    ╱
>                ╲│   ╱
>     ┌───────────┴───────────┐
>     │     ┌─────────┐       │ ← Recipiente de colección
>     │     │  💧💧   │       │
>     │     └─────────┘       │
>     │                       │
>     │ 🌿🌿🌿  🌿🌿🌿  🌿🌿🌿 │ ← Plantas verdes trituradas
>     │   (fuente de humedad) │   o agua sucia/orina
>     │                       │
>     └───────────────────────┘
>         Hoyo (40-60 cm profundo)
>
> FUNCIONAMIENTO:
> 1. El sol calienta el hoyo
> 2. La humedad se evapora
> 3. Se condensa en el plástico (más frío)
> 4. Gotea hacia el punto más bajo
> 5. Cae en el recipiente
>
> PRODUCCIÓN: 0.5 - 1.5 litros/día (según sol y humedad)
>
> NOTA: Puede usarse para desalinizar agua de mar
>
> ═══════════════════════════════════════════════════════════════
> ````

📚 *Procedimiento detallado:* → [[NPE-KIR-01.4 Destilación Solar de Emergencia]]

### 3.7 Resumen Visual: Árbol de Decisión de Potabilización

> [!info]-
>
> ````text
>                     ┌───────────────────────┐
>                     │ TENGO AGUA, ¿QUÉ HAGO?│
>                     └───────────┬───────────┘
>                                 │
>                     ┌───────────▼───────────┐
>                     │ ¿Puedo hacer FUEGO?   │
>                     └───────────┬───────────┘
>                                 │
>           ┌─────────────────────┴─────────────────────┐
>           ▼                                           ▼
>       ┌───────┐                                   ┌───────┐
>       │  SÍ   │                                   │  NO   │
>       └───┬───┘                                   └───┬───┘
>           │                                           │
>           ▼                                           ▼
>    ┌─────────────┐                        ┌───────────────────┐
>    │ HERVIR      │                        │ ¿Tengo cloro/yodo?│
>    │ (Ver tiempo │                        └─────────┬─────────┘
>    │ por altitud)│                                  │
>    └─────────────┘                    ┌─────────────┴─────────────┐
>           │                           ▼                           ▼
>           │                       ┌───────┐                   ┌───────┐
>           │                       │  SÍ   │                   │  NO   │
>           ▼                       └───┬───┘                   └───┬───┘
>    ┌─────────────┐                    │                           │
>    │ ✅ AGUA     │                    ▼                           ▼
>    │ SEGURA      │            ┌──────────────┐          ┌──────────────┐
>    └─────────────┘            │ TRATAR       │          │ ¿Hay sol     │
>                               │ QUÍMICAMENTE │          │ fuerte?      │
>                               │ (30-60 min)  │          └──────┬───────┘
>                               └──────┬───────┘                 │
>                                      │               ┌─────────┴─────────┐
>                                      ▼               ▼                   ▼
>                               ┌─────────────┐    ┌───────┐           ┌───────┐
>                               │ ✅ AGUA     │    │  SÍ   │           │  NO   │
>                               │ SEGURA      │    └───┬───┘           └───┬───┘
>                               └─────────────┘        │                   │
>                                                      ▼                   ▼
>                                             ┌──────────────┐    ┌──────────────┐
>                                             │ SODIS        │    │ FILTRAR +    │
>                                             │ (6-48 horas) │    │ BEBER CON    │
>                                             └──────┬───────┘    │ RIESGO       │
>                                                    │            │ (emergencia  │
>                                                    ▼            │ extrema)     │
>                                             ┌─────────────┐     └──────────────┘
>                                             │ ✅ AGUA     │
>                                             │ SEGURA      │
>                                             └─────────────┘
> ````

### 3.8 MÉTODO 6: FILTRO ANTI-FALLOUT DE 3 CAPAS (TIERRA + CARBÓN + TELA)

> [!danger] ÚNICO MÉTODO DE CAMPO QUE REDUCE RADIACIÓN
> Ningún método casero **elimina** radiación. Este filtro **reduce hasta 90% de partículas radiactivas** atrapándolas en la tierra arcillosa. Es la diferencia entre morir en semanas o resistir meses.
> 
> **MATERIALES (todos del entorno):**
> - 1 balde o botellón de 5–20 L con agujero en el fondo
> - **Tierra arcillosa** (no arena suelta) — 2/3 del volumen
> - **Carbón vegetal triturado** de fogata bien quemada — 1/6 del volumen
> - Tela densa (camiseta de algodón doblada 4 veces)
> - Recipiente colector debajo

```
Verter agua AQUÍ (lento, hilo fino)
                          ↓
        ┌──────────────────────────────────┐
        │ /////// TELA DENSA //////////    │ ← Atrapa polvo grueso
        ├──────────────────────────────────┤
        │ ████ CARBÓN TRITURADO ████      │ ← 10 cm
        │ ████  (capa absorbente)  ████   │   absorbe yodo y químicos
        ├──────────────────────────────────┤
        │ ▓▓▓▓ TIERRA ARCILLOSA ▓▓▓▓     │
        │ ▓▓▓▓   COMPACTADA      ▓▓▓▓     │ ← 25–30 cm
        │ ▓▓▓▓ (atrapa cesio/    ▓▓▓▓     │   LA CAPA CRÍTICA
        │ ▓▓▓▓  estroncio)       ▓▓▓▓     │
        ├──────────────────────────────────┤
        │ //// TELA INFERIOR //////        │ ← Retiene la tierra
        └────────────┬─────────────────────┘
                     ▼
                💧 muy lento
                (1 L = 30–60 min)
              ┌──────────────┐
              │ Colector     │ → DESPUÉS hervir 3 min
              │ tapado       │   (mata patógenos)
              └──────────────┘
```

text

```

> [!warning] REGLAS DE OPERACIÓN DEL FILTRO ANTI-FALLOUT
> - **Tierra:** sacar de **30 cm bajo la superficie** (la de arriba está contaminada). Mejor si es arcillosa, no arenosa.
> - **Carbón:** debe ser de **leña bien quemada y apagada**, NO de bolsa industrial con químicos. Triturar a grano de arroz.
> - **Velocidad:** si el agua sale rápido (>1 L en 5 min), el filtro no sirve — recompactar.
> - **Vida útil:** descartar después de **20 litros filtrados** o si empieza a oler. **La tierra usada es residuo radiactivo** — enterrarla a 50 cm, lejos del refugio y de cualquier fuente de agua.
> - **Marcar el balde** con una X grande para no confundirlo con uno limpio.
> - **DESPUÉS de filtrar, SIEMPRE hervir** 3 min (Sierra) / 1 min (Costa/Amazonía) para matar patógenos.
> - **NO bebas el primer litro** que sale — descártalo (arrastra polvo del filtro).
```
---
## 📋 FASE 4: ALMACENAMIENTO Y RACIONAMIENTO

### 4.1 Almacenamiento Seguro

> [!info]-
>
> ````text
> REGLAS DE ALMACENAMIENTO:
> ═══════════════════════════════════════════════════════════════
>
> RECIPIENTES:
> ✅ USAR:
>    • Botellas plásticas limpias (PET)
>    • Bidones plásticos para agua
>    • Calabazas/mates curados
>    • Ollas con tapa
>
> ❌ EVITAR:
>    • Recipientes que tuvieron químicos
>    • Recipientes de metal oxidado
>    • Recipientes abiertos (contaminación)
>    • Bolsas plásticas (se rompen)
>
> PREPARAR RECIPIENTE:
> 1. Lavar con agua potable y jabón si hay
> 2. Enjuagar con agua tratada
> 3. Si no hay jabón, enjuagar con agua y sal
> 4. Secar al sol (rayos UV desinfectan)
>
> ALMACENAR:
> • Siempre TAPADO
> • A la SOMBRA (luz degrada plástico)
> • Lejos del suelo si es posible
> • Separar de alimentos/basura
>
> ROTACIÓN:
> • Consumir en 24-48 horas si es posible
> • Máximo 1 semana en recipiente limpio
> • Si huele o sabe mal, RE-HERVIR
>
> ═══════════════════════════════════════════════════════════════
> ````

📚 *Recipientes improvisados:* → [[NTA-KIR-01.4 Recipientes Improvisados para Agua]]

### 4.2 Racionamiento de Agua

> [!warning]- **CUANDO EL AGUA ES ESCASA**
>
> ````text
> PROTOCOLO DE RACIONAMIENTO:
> ═══════════════════════════════════════════════════════════════
>
> SI TIENES MENOS DE 2 LITROS/PERSONA/DÍA:
>
> 1. PRIORIDAD DE USO:
>    #1 Beber (mínimo 0.5L/día para sobrevivir)
>    #2 Heridos/enfermos (más agua)
>    #3 Niños y embarazadas
>    #4 Cocinar (solo si es imprescindible)
>
>    ❌ NO usar para:
>    - Lavarse (usa arena seca o ceniza)
>    - Lavar ropa
>    - Limpiar herramientas
>
> 2. TÉCNICAS DE CONSERVACIÓN:
>    • Beber en pequeños sorbos, no tragos grandes
>    • Mantener un guijarro en la boca (estimula saliva)
>    • Evitar esfuerzo físico en horas de calor
>    • Permanecer a la sombra
>    • Respirar por la nariz (pierde menos humedad)
>    • No comer si no hay agua (digestión usa agua)
>    • NO beber orina (mito peligroso)
>    • NO beber agua de mar (deshidrata más)
>
> 3. HORARIOS DE CONSUMO:
>    • Amanecer: 1/3 de la ración
>    • Mediodía: Sorbos pequeños si es necesario
>    • Atardecer: 1/3 de la ración
>    • Noche: 1/3 de la ración
>
> ═══════════════════════════════════════════════════════════════
> ````


> [!warning] ANCLAJE PSICOLÓGICO — EL DILEMA DE LA SED EXTREMA
> Llegará un momento (24–48 h sin agua, o con agua sospechosa) en que tu cerebro te dirá: *"un sorbo no me hará daño"*. **Es la voz que mata.**
> 
> **Protocolo de combate antes de beber agua dudosa:**
> 
> 1. **DETENTE 60 segundos.** Pon el vaso a un brazo de distancia.
> 2. **Recita en voz alta:** *"Agua mala = 3 días de diarrea = muerte por deshidratación más rápida que la sed. Espero."*
> 3. **Moja primero solo los labios y la lengua** con un dedo. Esto engaña al cerebro 30 minutos.
> 4. **Si no la trataste aún:** trátala AHORA, aunque tardes 30 min más. Esos 30 min no te matan. La giardia sí.
> 5. **Si NO hay forma de tratarla y vas a beber:** filtra mínimo por tela doblada 8 veces, bebe **un solo trago**, espera 4 horas. Si no aparecen calambres ni náuseas, repite. Nunca llenes la panza de agua dudosa de un golpe.
> 
> **Mantra de racionamiento:** *"Sorbo. Cuento hasta 60. Sorbo."* — No es debilidad, es disciplina de combate.

### 4.3 Recolección de Agua de Lluvia

> [!info]-
>
> ````text
> TÉCNICAS DE RECOLECCIÓN DE LLUVIA:
> ═══════════════════════════════════════════════════════════════
>
> MÉTODO 1: LONA/PLÁSTICO EXTENDIDO
>
>     Lluvia
>     ↓↓↓↓↓↓↓↓↓↓↓↓↓↓
>     ╔══════════════════════╗
>     ║    Lona/plástico     ║
>     ║    inclinado         ║
>     ╚══════════════╦═══════╝
>                    ║
>                    ▼
>               ┌─────────┐
>               │ Balde   │
>               │ 💧💧💧  │
>               └─────────┘
>
> MÉTODO 2: CANALETA IMPROVISADA
>
>     Techo existente o inclinado
>     ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
>                           ╲
>     Caña partida o canal   ╲
>     ══════════════════════╲
>                            ╲
>                             ▼
>                        ┌─────────┐
>                        │ Tanque  │
>                        └─────────┘
>
> MÉTODO 3: HOJAS GRANDES (Emergencia)
>
>     ┌───────────────────────────┐
>     │                           │
>     │    🌿 Hoja de plátano     │
>     │    o bijao, doblada       │
>     │    como embudo            │
>     │         ╲     ╱           │
>     │          ╲   ╱            │
>     │           ╲ ╱             │
>     │            ▼              │
>     │        💧💧💧             │
>     └───────────────────────────┘
>
> AGUA DE LLUVIA:
> • Dejar correr los primeros minutos (lava polvo)
> • Recoger después de que el aire esté limpio
> • Es la fuente MÁS segura (puedes beberla directa)
> • Pero si cae sobre superficies sucias, hervir
>
> ═══════════════════════════════════════════════════════════════
> ````

📚 *Procedimiento detallado:* → [[NPE-KIR-01.5 Recolección de Agua de Lluvia]]


### 4.4 Inventario Pre-Evento de Agua Sellada (auditoría del refugio)

> [!check] TABLA DE CAMPO — AGUA SEGURA YA EXISTENTE EN TU CASA
> Antes de salir a buscar agua exterior (radiactiva), **audita tu propio espacio**. Estas son las reservas ocultas que casi nadie cuenta:
> 
> ```
> AUDITORÍA DE AGUA SELLADA — FECHA: ___/___/____
> ═══════════════════════════════════════════════════════════
> FUENTE INTERNA            CANTIDAD (L)   ESTADO    PRIORIDAD
> ───────────────────────────────────────────────────────────
> Botellones cerrados        _______       [ ]OK     🟢 1
> Botellas individuales      _______       [ ]OK     🟢 1
> Calefón / termotanque      _______       [ ]OK     🟢 2
>   (cerrar llave de paso YA, no perder presión)
> Cisterna de inodoro(s)     _______       [ ]OK     🟢 3
>   (NO la del tazón, la del tanque superior)
> Tuberías casa (drenar      _______       [ ]OK     🟢 4
>   por llave más baja en 1ras 2h)
> Cubitos de hielo congelador _______       [ ]OK     🟢 5
> Jugos / leche / enlatados   _______       [ ]OK     🟡 6
>   sellados (cuentan como líquido)
> Latas de atún / sopa        _______       [ ]OK     🟡 7
>   (el líquido SÍ se bebe)
> Frutas/verduras con agua    _______       [ ]OK     🟡 8
>   (pepino, sandía, naranja)
> ───────────────────────────────────────────────────────────
> TOTAL SEGURO SIN TRATAR:   _______ L
> CONSUMO 2 L/persona/día:   _______ días que aguantamos
> ═══════════════════════════════════════════════════════════
> ```
> 
> **Acción crítica primeros 30 min:** cerrar la llave de paso general de la casa **antes** de que pierda presión. Esto sella unos 30–60 L en las tuberías que después drenas por la llave más baja (lavadero, jardín).

---
## ⚠️ ERRORES FATALES CON EL AGUA

> [!fail]- **NUNCA HAGAS ESTO**
>
> **Error**	**Por qué es mortal**	**Qué hacer en su lugar**
> **Beber orina**	Concentra toxinas, deshidrata más	Usar para destilación solar
> **Beber agua de mar**	Deshidrata por sal	Destilar si es única opción
> **Ignorar agua turbia**	Puede tener parásitos	Filtrar + hervir
> **Beber de charco sin tratar**	Bacterias, amebas	Hervir siempre
> **Esperar hasta tener sed**	Ya estás deshidratado	Beber regularmente
> **Hacer mucho esfuerzo sin agua**	Acelera deshidratación	Descansar, buscar agua primero
> **Guardar agua en recipiente sucio**	Recontaminación	Limpiar recipiente
> **Beber alcohol "para la sed"**	Deshidrata	Nunca alcohol sin agua


> [!danger] ERRORES FATALES EN ESCENARIO NUCLEAR
> | Error | Por qué es mortal | Qué hacer en su lugar |
> |---|---|---|
> | **Hervir agua con fallout** | Concentra los isótopos al evaporar H₂O | Filtrar tierra+carbón ANTES, después hervir |
> | **Beber agua de lluvia post-detonación** | Lavó la pluma radiactiva del cielo | Descartar lluvia de las primeras 2 semanas |
> | **Usar SODIS con agua radiactiva** | El sol no toca isótopos | Inútil contra fallout, solo contra patógenos |
> | **Beber del tanque elevado** | Entró ceniza por respiraderos | Usar agua de planta baja o calefón |
> | **Cavar pozo en arena post-fallout** | La capa superior está contaminada | Cavar >1 m y revestir con tela densa |
> | **Recoger rocío de hojas** | Las hojas son el primer captador de fallout | Nunca rocío ni agua de hojas las 2 primeras semanas |
> | **Filtrar y NO desechar el filtro** | El filtro queda radiactivo, recontamina | Enterrar filtro usado a 50 cm, lejos del refugio |

---
## 📝 REGISTRO DE AGUA

> [!info]-
>
> ````text
> ═══════════════════════════════════════════════════════════════
> REGISTRO DIARIO DE AGUA - KIR-01
> ═══════════════════════════════════════════════════════════════
>
> FECHA: ___/___/_____
>
> GRUPO: _____ personas
>
> ───────────────────────────────────────────────────────────────
> INVENTARIO
> ───────────────────────────────────────────────────────────────
>
> AGUA DISPONIBLE AL INICIO DEL DÍA: _______ litros
>
> FUENTES IDENTIFICADAS:
> ☐ _______________________ Distancia: _______ Estado: _________
> ☐ _______________________ Distancia: _______ Estado: _________
>
> AGUA OBTENIDA HOY:
> ☐ _______________________ Cantidad: _______ litros
> ☐ _______________________ Cantidad: _______ litros
>
> MÉTODO DE POTABILIZACIÓN USADO: ________________________________
>
> ───────────────────────────────────────────────────────────────
> CONSUMO
> ───────────────────────────────────────────────────────────────
>
> Consumo estimado hoy: _______ litros
> Agua restante: _______ litros
> Días que cubre: _______ (a 2L/persona/día)
>
> ───────────────────────────────────────────────────────────────
> ESTADO DEL GRUPO
> ───────────────────────────────────────────────────────────────
>
> ¿Alguien muestra signos de deshidratación? ☐ Sí ☐ No
> Si sí, quién y qué síntomas: __________________________________
>
> ───────────────────────────────────────────────────────────────
> PLAN PARA MAÑANA
> ───────────────────────────────────────────────────────────────
>
> Necesidad: _______ litros
> Fuente a usar: ________________________________________________
> Responsable de recolección: ___________________________________
>
> ═══════════════════════════════════════════════════════════════
> ````

## 🔗 NAVEGACIÓN A DOCUMENTOS RELACIONADOS

### Documentos Hijos de este KIR

**Tipo**	**ID**	**Título**	**Prioridad**
**NPE**	[[NPE-KIR-01.1]]	Localización de Fuentes de Agua	🔴
**NPE**	[[NPE-KIR-01.2]]	Hervido y Métodos Térmicos	🔴
**NPE**	[[NPE-KIR-01.3]]	Filtración Improvisada	🟡
**NPE**	[[NPE-KIR-01.4]]	Destilación Solar de Emergencia	🟡
**NPE**	[[NPE-KIR-01.5]]	Recolección de Agua de Lluvia	🟡
**NTA**	[[NTA-KIR-01.1]]	Señales de Deshidratación	🔴
**NTA**	[[NTA-KIR-01.2]]	Indicadores de Agua Segura vs Contaminada	🔴
**NTA**	[[NTA-KIR-01.3]]	Plantas Indicadoras de Agua	🟡
**NTA**	[[NTA-KIR-01.4]]	Recipientes Improvisados para Agua	🟡
**NTR**	[[NTR-KIR-01.1]]	Tabla de Tiempos de Hervido por Altitud	🔴
**NTR**	[[NTR-KIR-01.2]]	Dosificación de Cloro y Yodo	🟡
**NTR**	[[NTR-KIR-01.3]]	Necesidades de Agua por Persona	🟡


> [!info] DOCUMENTOS HIJOS A CREAR (RAMA NUCLEAR DE AGUA)
> | Tipo | ID | Título | Prioridad |
> |---|---|---|---|
> | NPE | [[NPE-KIR-01.6]] | Construcción del Filtro Anti-Fallout de 3 Capas | 🔴🔴 |
> | NPE | [[NPE-KIR-01.7]] | Drenaje de Tuberías y Calefón Post-Detonación | 🔴🔴 |
> | NTA | [[NTA-KIR-01.5]] | Radioisótopos en Agua — Cesio, Yodo, Estroncio sin Laboratorio | 🔴 |
> | NTA | [[NTA-KIR-01.6]] | Por qué Hervir NO Quita Radiación | 🔴 |
> | NTR | [[NTR-KIR-01.4]] | Tabla de Decaimiento de Yodo-131 en Agua (8 días) | 🔴 |
> | NTR | [[NTR-KIR-01.5]] | Lista de Verificación de Agua Sellada Pre-Evento | 🟡 |
> 
> **Actualizar YAML de KIR-01:**
> ```yaml
> hijas:
>   - "[[NPE-KIR-01.6]]"
>   - "[[NPE-KIR-01.7]]"
>   - "[[NTA-KIR-01.5]]"
>   - "[[NTA-KIR-01.6]]"
>   - "[[NTR-KIR-01.4]]"
>   - "[[NTR-KIR-01.5]]"
> tags:
>   - agua-radiactiva
>   - filtro-anti-fallout
>   - cesio-137
>   - yodo-131
>   - decaimiento
> conceptos_relacionados:
>   - "[[CON-92]]"
> ```

### Protocolos Maestros Relacionados

**ID**	**Título**
[[PC-A.4]]	Protocolo Maestro de Potabilización de Agua
[[PC-14.2 Obtención de Agua en Entornos Críticos]]	Obtención de Agua en Entornos Críticos

## 🕊️ NOTA DE CIERRE

> [!quote]- 💪 **RECUERDA**
>
> *"El agua es vida. Cada gota cuenta. Aprende a encontrarla, aprende a limpiarla, y nunca la desperdicies.*
>
> *Nuestros ancestros vivieron miles de años sin plantas potabilizadoras, sin tuberías, sin botellas de plástico. Usaban su conocimiento del terreno, las plantas, y el fuego.*
>
> *Ese conocimiento no ha muerto. Está en estas páginas. Está ahora en tu mente. Úsalo."*

## 🔗 NAVEGACIÓN PRINCIPAL

**⬅️ Anterior**	**🏠 Índice**	**➡️ Siguiente**
[[KIR-00 Evaluación Rápida de la Situación]]	[[../📚 ÍNDICE MAESTRO 1]]	[[KIR-02 Refugio Inmediato de Emergencia]]

> [!info]-
>
> ```text
> ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> KIR-01 | Agua Segura en las Primeras 72 Horas | Proyecto Cassandra
> Versión 3.0-Piedra_Rosetta | Estado: CRÍTICO
> SIN AGUA, 3 DÍAS. CON AGUA CONTAMINADA, MENOS.
> ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> ```

