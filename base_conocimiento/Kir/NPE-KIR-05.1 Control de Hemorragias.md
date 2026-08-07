---
id: NPE-KIR-05.1
titulo: Control de Hemorragias
subtitulo: Técnicas para detener sangrados de emergencia
tipo: Nota de Procedimiento Especializado
capitulo: KIR
seccion: KIR-05
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-01-21
prioridad: CRÍTICA
nivel_criticidad: VITAL
complejidad: Intermedio
dificultad: Media
nivel_riesgo: Alto
categorias:
  - Emergencia Inmediata
  - Primeros Auxilios
  - Control de Hemorragias
  - Trauma
tags:
  - piedra-rosetta
  - hemorragias
  - sangrado
  - torniquete
  - presion-directa
  - empaquetado
  - trauma
alias:
  - Bleeding Control
  - Hemorrhage Control
  - Detener Sangrado
conexiones:
  padre:
    - "[[KIR-05]]"
  hermanas:
    - "[[NPE-KIR-05.2]]"
    - "[[NPE-KIR-05.3]]"
    - "[[NPE-KIR-05.4]]"
    - "[[NPE-KIR-05.5]]"
  hijas: []
protocolo_padre: "[[KIR-05]]"
prerequisitos: []
conceptos_relacionados:
  - "[[NPE-11.6.1]]"
usado_en:
  - "[[KIR-05]]"
advertencia: |
  ╔══════════════════════════════════════════════════════════════════╗
  ║  🩸 HEMORRAGIA MASIVA = MUERTE EN MINUTOS                       ║
  ╠══════════════════════════════════════════════════════════════════╣
  ║  SECUENCIA DE CONTROL:                                          ║
  ║  1. Presión directa con mano/tela (3+ minutos sin soltar)       ║
  ║  2. Si no funciona: Empaquetado de herida + presión             ║
  ║  3. Extremidades: Torniquete (último recurso, salva vidas)      ║
  ║                                                                  ║
  ║  ⚠️ Un torniquete duele. Eso significa que funciona.           ║
  ║  ⚠️ Anotar hora de colocación del torniquete.                  ║
  ╚══════════════════════════════════════════════════════════════════╝
contexto_aplicacion: |
  Procedimiento crítico para control de hemorragias externas.
  Incluye presión directa, empaquetado de heridas, uso de
  torniquetes improvisados, y puntos de presión. Aplicable
  a heridas traumáticas, accidentes, y lesiones de trabajo.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion: []
clima_optimo: {}
requerimientos:
  tiempo_total: ""
  tiempo_estimado: Inmediato - 5 minutos
  personas_requeridas: 1
  materiales_criticos:
    - Tela limpia o vendas
    - Material para torniquete (correa, tela fuerte)
  herramientas: []
  conocimientos_previos: []
relevancia_supervivencia:
  justificacion: |
    La hemorragia no controlada es la causa de muerte prevenible
    más común en trauma. Una persona puede desangrarse en 3-5
    minutos por una herida arterial mayor.
  valor_estrategico:
    - Prevención de muerte por sangrado
    - Estabilización para evacuación
    - Técnicas sin equipo especializado
  vida_util: Permanente (conocimiento)
riesgos_principales:
  - Soltar presión muy pronto
  - Torniquete muy flojo (inefectivo)
  - No anotar hora del torniquete
  - Infección posterior
bibliografia:
  - Stop the Bleed Campaign
  - TCCC Guidelines (Tactical Combat Casualty Care)
fuentes_tradicionales: ""

bibliografia_detectada:
---

# 🩸 NPE-KIR-05.1: CONTROL DE HEMORRAGIAS

## Detener el Sangrado — Salvar Vidas

> [!quote] 📜 LA VOZ DEL SOBREVIVIENTE  
> *"La sangre es vida. Cada gota que se escapa es tiempo que se acorta. Tus manos, presionando firme, son el dique que detiene el río rojo. No dudes. Presiona."*  
> — Paramédico de zonas de conflicto

## 📑 Contenido de Esta Nota

> [!summary]- 📑 Contenido de Esta Nota
> ```toc
> min_depth: 1
> max_depth: 3
> ```

---

## 🔴 ANTES DE ACTUAR: EVALÚA

> [!danger]- ☢️ HEMORRAGIAS CON CONTAMINACIÓN RADIACTIVA
> 
> **SI ESTÁS EN ZONA CON FALLOUT ACTIVO, ESTO CAMBIA TODO:**
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > CONTROL DE HEMORRAGIAS EN ZONA CONTAMINADA
> > ════════════════════════════════════════════════════════════════
> > 
> > PRIORIDAD INVERTIDA EN CONTEXTO NUCLEAR:
> > 
> > Situación normal:
> > → Controlar sangrado = prioridad máxima
> > → Tu seguridad = segunda
> > 
> > Situación con fallout activo:
> > → Tu exposición a radiación = puede matarte también
> > → Si tardas 30 min en zona contaminada = exposición alta
> > → Balance: atender rápido + salir rápido
> > ════════════════════════════════════════════════════════════════
> > 
> > QUÉ HACER:
> > 
> > 1. SI la herida es leve/moderada (sangra lento):
> >    → Aplicar presión + vendaje rápido (5 min max)
> >    → SALIR de la zona contaminada
> >    → Atender bien afuera si hay tiempo
> > 
> > 2. SI la herida es grave (sangra mucho):
> >    → Torniquete rápido si es extremidad
> >    → Presión directa si es torso/cuello
> >    → Mover al herido fuera de zona INMEDIATAMENTE
> >    → Reevaluar cuando estén en zona limpia
> > 
> > 3. SI el herido tiene partículas de ceniza en la herida:
> >    → Tapar la herida (no exponer más)
> >    → NO lavar con agua contaminada
> >    → El agua sucia puede agregar más radiación
> >    → Cubrir con plástico antes de mover
> > ════════════════════════════════════════════════════════════════
> ```
> 
> **EN ECUADOR POST-NUCLEAR — SANGRE Y RADIACIÓN:**
> 
> ```
> > SIERRA:
> > → Ceniza isotópica = mayor exposición
> > → Si hay sangrado, trabajar rápido y salir
> > → Heridas abiertas en zona de ceniza = infection + radiación
> > 
> > COSTA:
> > → Tsunami + radiación = agua con material radiactivo
> > → NO usar agua de inundación para limpiar heridas
> > → Heridas contaminadas con agua de tsunami = prioridad para limpiar después
> > 
> > AMAZONÍA:
> > → Ríos contaminados = NO usar para limpiar heridas
> > → Buscar agua de lluvia limpia si hay
> > → Si no hay = hervir agua de río primero
> ```

> [!danger]- ⚠️ TU SEGURIDAD PRIMERO
> **Antes de ayudar a alguien:**
> 1. ¿Es seguro acercarte? (¿Sigue el peligro activo?)
> 2. ¿Puedes proteger TUS manos? (Guantes, bolsas plásticas, tela)
> 3. ¿El herido está consciente? Avísale lo que vas a hacer
>
> **La sangre de otros puede transmitir enfermedades. Protégete siempre.**

---

## 🎯 CLASIFICACIÓN RÁPIDA DEL SANGRADO

> [!tip]- 🩸 IDENTIFICA EL TIPO DE SANGRADO
>
> **Tipo**	**Color**	**Flujo**	**Gravedad**	**Tiempo para Actuar**
> **🔴 ARTERIAL**	Rojo brillante	A chorros/pulsátil	🔴 CRÍTICO	**2-5 minutos**
> **🟣 VENOSO**	Rojo oscuro	Constante, fluye	🟡 GRAVE	**10-20 minutos**
> **🔵 CAPILAR**	Rojo normal	Rezuma lento	🟢 MENOR	Horas

### Cómo Reconocer Sangrado Arterial

> [!code]- SEÑALES DE SANGRADO ARTERIAL (EMERGENCIA MÁXIMA)
> SEÑALES DE SANGRADO ARTERIAL (EMERGENCIA MÁXIMA)
> ═══════════════════════════════════════════════════
> ✓ La sangre SALTA o PULSA al ritmo del corazón
> ✓ Color rojo BRILLANTE (oxigenada)
> ✓ Difícil de detener con presión ligera
> ✓ Forma charco rápidamente
> ✓ El herido palidece rápidamente
>
> UBICACIONES ARTERIALES CRÍTICAS:
> • Cuello (carótida) → Muerte en 1-2 minutos
> • Ingle (femoral) → Muerte en 2-3 minutos
> • Axila (braquial) → Muerte en 3-5 minutos
> • Parte interna del brazo/muslo
> ═══════════════════════════════════════════════════

---

## 📋 PROCEDIMIENTO PRINCIPAL: PRESIÓN DIRECTA

> [!warning]- 🧠 PARA TI QUE ESTÁS PRESIONANDO
> 
> **SI TIENES MIEDO, ESTÁS Temblando, o quieres salir corriendo:**
> 
> ```
> > ┌─────────────────────────────────────────────────────────────┐
> > │     TU MIEDO ES NORMAL. EL MIEDO NO TE MATA.              │
> > │     LA HEMORRAGIA SÍ.                                     │
> > └─────────────────────────────────────────────────────────────┘
> > 
> > LO QUE ESTÁS SINTIENDO:
> > 
> > • "No quiero tocar sangre" → Normal. Hazlo de todas formas.
> > • "Mis manos tiemblan" → Normal. La presión compensa el temblor.
> > • "No sé si lo estoy haciendo bien" → Estás presionando = es correcto.
> > • "Me voy a desmayar" → Sentarse, respirar, seguir presionando.
> > • "Este hombre/nijo puede morir" → Sí. Pero menos si presionas.
> > ════════════════════════════════════════════════════════════════
> ```
> 
> **TÉCNICA DE ENFOQUE:**
> 
> ```
> > CUENTA MIENTRAS PRESIONAS:
> > → 1-100 = 1-100 respiraciones = 1-2 minutos
> > → Cuenta hasta 500-1000 si es necesario
> > → Esto te distrae y mantienes la presión
> > 
> > MIRA LA TELA, NO LA SANGRE:
> > → La tela te dice si funciona (se empapa o no)
> > → Si se satura lentamente = estás controlando
> > → Si se empapa rápido = más presión
> > 
> > SI EL HERIDO GRITA:
> > → "Sé que duele. Esto te está salvando la vida."
> > → "El dolor significa que estás vivo."
> > → "Necesito que te quedes quieto. Te va a doler."
> ```
> 
> **PARA EL TORNiquete (que es lo peor):**
> 
> ```
> > ┌─────────────────────────────────────────────────────────────┐
> > │   "El torniquete duele. Eso significa que funciona."       │
> > └─────────────────────────────────────────────────────────────┘
> > 
> > SI ALGUIEN TE PREGUNTA "¿POR QUÉ ME DUELA TANTO?":
> > → "Porque está apretando la arteria. Sin eso, te desangras."
> > → "Ahora duele. Después vives."
> > → "Lo sé. Pero no hay opción. Lo siento."
> > 
> > SI EL HERIDO SE RESISTE:
> > → No explicar mucho. Hacerlo.
> > → "Esto te salva la vida. Perdoname."
> > → Un minuto de dolor > muerte
> > ════════════════════════════════════════════════════════════════
> ```

### Paso 1: Exponer la Herida

> [!warning]- 🔍 VER PARA TRATAR
> 1. **Retira o corta** la ropa sobre la herida
> 2. **NO pierdas tiempo** buscando tijeras perfectas
> 3. **Localiza** el punto exacto del sangrado
> 4. Si hay múltiples heridas, trata la que **más sangra primero**

### Paso 2: Aplicar Presión Directa

> [!danger]- ✋ TÉCNICA DE PRESIÓN DIRECTA
> **ESTO ES LO MÁS IMPORTANTE QUE APRENDERÁS:**
> 1. **Coloca** tela limpia sobre la herida (gasa, camisa, cualquier tela)
> 2. **Presiona FUERTE** con la palma de tu mano
> 3. **USA TODO TU PESO** si es necesario
> 4. **NO SUELTES** durante mínimo 10-15 minutos
> 5. **NO MIRES** debajo del apósito (interrumpe la coagulación)
>
> ```text
> ┌─────────────────────────────────────┐
> │ PRESIÓN DIRECTA                     │
> │                                     │
> │  ┌───────┐                          │
> │  │ MANO  │ ← Tu palma               │
> │  │ ══════│                          │
> │  │ TELA  │ ← Apósito                │
> │  │ ══════│                          │
> │  │HERIDA │ ← Punto de               │
> │  └───────┘   sangrado               │
> │                                     │
> │ Presiona hacia ABAJO y ADENTRO      │
> └─────────────────────────────────────┘
> ```

### Paso 3: Elevar la Extremidad

> [!note]- ⬆️ ELEVACIÓN (Si no hay fractura)
> - **Levanta** el miembro herido por encima del nivel del corazón
> - Esto **reduce la presión** sanguínea en la zona
> - **Mantén la presión** mientras elevas
> - **NO eleves si:**
>   - Sospechas fractura
>   - Hay objeto clavado
>   - Causa dolor intenso

### Paso 4: Vendaje de Presión

> [!tip]- 🩹 CUANDO EL SANGRADO DISMINUYA
> **Después de 10-15 minutos de presión:**
> 1. **Sin soltar**, coloca más tela encima del apósito original
> 2. **Venda firmemente** alrededor de la herida
> 3. **Aprieta lo suficiente** para mantener presión constante
> 4. **Verifica circulación**: dedos deben tener color y sensibilidad
>
> ```text
> VENDAJE DE PRESIÓN
> ══════════════════════════════════════════
>
> Paso 1: Apósito inicial (NO retires)
>      ┌──────┐
>      │██████│ ← Tela original empapada
>      └──────┘
>
> Paso 2: Añade más capas
>      ┌──────────┐
>      │░░░░░░░░░░│ ← Nueva tela limpia
>      │██████████│
>      └──────────┘
>
> Paso 3: Venda en espiral
>      ╔══════════╗
>      ║//////////║ ← Venda apretada
>      ║██████████║
>      ╚══════════╝
>
> ══════════════════════════════════════════
> ```

---

## 🚨 PROCEDIMIENTO DE EMERGENCIA: TORNIQUETE

> [!info]- 🏔️ CONTROL DE HEMORRAGIAS SOBRE 3000 msnm
> 
> **EN ALTITUD EXTREMA, EL SANGRADO SE COMPORTA DIFERENTE:**
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > EFECTOS DE ALTITUD EN HEMORRAGIAS
> > ════════════════════════════════════════════════════════════════
> > 
> > QUÉ CAMBIA EN ALTITUD:
> > 
> > → Presión parcial de oxígeno menor
> > → Sangre transporta menos oxígeno
> > → Herida que sangra "poco" en Costa = sangra MÁS en altura
> > → Shock se desarrolla más rápido (menos reserva)
> > → Hipotermia + hemorragia = combinación mortal
> > ════════════════════════════════════════════════════════════════
> > 
> > CONSECUENCIAS PRÁCTICAS:
> > 
> > 1. HERIDA QUE PARECE MENOR → puede ser grave en altura
> >    → Evaluar con señales de shock, no solo видимый sangre
> > 
> > 2. TORNiquete menos efectivo en frío
> >    → Mantener extremidad caliente después de colocar
> >    → Si hay hipotermia, el torniquete duele menos (mal)
> > 
> > 3. COAGULACIÓN MÁS LENTA
> >    → Necesitas presión más prolongada (15-20 min)
> >    → No revisar antes de 20 minutos
> > 
> > 4. FIBRINOLISIS (sangre se licúa)
> >    → En frío, la sangre no se espesa bien
> >    → Más difícil de coagular
> >    → Mantener calientes las manos/tela de presión
> > ════════════════════════════════════════════════════════════════
> ```
> 
> **MATERIALES DE CONTROL EN PÁRAMO:**
> 
> ```
> > MUSGO DE PÁRAMO (Sphagnum):
> > → Crece en humedales de paramo
> > → Alta capacidad de absorción (10x su peso)
> > → Tiene propiedades antisépticas naturales
> > → USAR como apósito primario
> > 
> > PAJA DE PÁRAMO:
> > → Fibra larga, puede servir como venda
> > → Menos absorbente pero available
> > → Para inmovilizar, no como apósito
> > 
> > LIQUEN DE ROCA:
> > → En rocas de altura
> > → NO usar si está húmedo (contiene bacteria)
> > → Solo si no hay otra opción
> ```

> [!danger]- ⛔ TORNIQUETE: ÚLTIMO RECURSO
> **USA TORNIQUETE SOLO SI:**
> - La presión directa **NO funciona** después de 10 minutos
> - El sangrado es **arterial masivo** (charco creciente)
> - Hay **amputación** traumática
> - Tienes **múltiples heridos** y no puedes mantener presión
> - El miembro está **destruido** sin posibilidad de salvarse
>
> **⚠️ ADVERTENCIA:** Un torniquete puede causar pérdida del miembro si se deja más de 2 horas. Es preferible perder un brazo que perder la vida.

### Cómo Improvisar un Torniquete

> [!abstract]- 🔧 TORNIQUETE IMPROVISADO
> **Materiales necesarios:**
> - Tela ancha (5-8 cm) — cinturón, camisa rasgada, corbata
> - Palo resistente (15-20 cm) — rama, cuchara, bolígrafo grueso
>
> **NUNCA uses:**
> - ❌ Cuerda delgada (corta la piel)
> - ❌ Alambre (causa daño grave)
> - ❌ Tela muy estrecha (menos de 5 cm)

### Procedimiento del Torniquete

> [!code]- PROCEDIMIENTO TORNIQUETE - PASO A PASO
> PROCEDIMIENTO TORNIQUETE - PASO A PASO
> ═══════════════════════════════════════════════════════════════
>
> UBICACIÓN: 5-8 cm ARRIBA de la herida (entre herida y corazón)
>            Nunca sobre articulación (codo, rodilla)
>            Nunca sobre la herida misma
>
>      Herida aquí
>          ▼
>     ─────█─────────── Extremidad
>          │
>          │ 5-8 cm
>          │
>     ═════╪═════────── Torniquete AQUÍ
>          │
>          │
>     ─────┴─────────── Hacia el cuerpo
>
>
> PASOS:
>
> 1. ENVUELVE la tela ancha alrededor del miembro
>    ┌─────────────┐
>    │   ░░░░░░░   │ ← Una vuelta completa
>    └─────────────┘
>
> 2. HAZ UN NUDO simple, coloca el palo encima
>    ┌─────────────┐
>    │   ╔═══╗     │
>    │   ║ │ ║     │ ← Palo sobre el nudo
>    │   ╚═══╝     │
>    └─────────────┘
>
> 3. HAZ OTRO NUDO sobre el palo
>    ┌─────────────┐
>    │   ╔═══╗     │
>    │   ║ X ║     │ ← Nudo asegura el palo
>    │   ╚═══╝     │
>    └─────────────┘
>
> 4. GIRA EL PALO hasta que el sangrado SE DETENGA
>    ┌─────────────┐
>    │   ╔═══╗     │
>    │   ║ ↻ ║     │ ← Gira en dirección horaria
>    │   ╚═══╝     │
>    └─────────────┘
>
> 5. ASEGURA el palo para que no se suelte
>    ┌─────────────┐
>    │   ╔═══╗     │
>    │   ║ ═ ║     │ ← Ata o sujeta con otra tela
>    │   ╚═══╝     │
>    └─────────────┘
>
> ═══════════════════════════════════════════════════════════════

> [!warning]- ⏰ REGISTRO CRÍTICO
> **SIEMPRE ANOTA LA HORA** en que colocaste el torniquete:
> - Escribe en la frente del paciente
> - Escribe en el torniquete mismo
> - Escribe en papel y ponlo visible
>
> **Formato:** "TQ: 14:30" (Torniquete colocado a las 2:30 PM)
>
> **Revisa cada 30 minutos** si puedes aflojar y usar presión directa.

---

## 🎯 PUNTOS DE PRESIÓN ARTERIAL

> [!tip]- 📍 PUNTOS DE PRESIÓN (Alternativa a torniquete)
> Si no puedes aplicar presión directa sobre la herida, presiona la arteria ANTES de la herida:
>
> ```text
> PUNTOS DE PRESIÓN PRINCIPALES
> ═══════════════════════════════════════════════════
>          ┌───┐
>          │ ☺ │
>          └─┬─┘
>   CARÓTIDA→ │ ←CARÓTIDA   (Cuello, con cuidado)
>             │
>   ┌─────────┼─────────┐
>   │    ↙    │    ↘    │
>   AXILAR │   AXILAR (Axila)
>   │       │       │
>   │       │       │
>   BRAQUIAL────┼────BRAQUIAL (Interior brazo)
>   │       │       │
>   │       │       │
>   │       ──┼──   │
>   │         │     │
>   │         ▼     ▼
>   │      FEMORAL (Ingle)
>   │         │     │
>   │         │     │
>   │       ─────┼─────
>   │            │
>   │            │
>   │            │
>   │         POPLÍTEA (Detrás rodilla)
>   │            │
>   │            ▼     ▼
>   │            ▼     ▼
>   │            ▼     ▼
>
> TÉCNICA: Presiona la arteria CONTRA el hueso con tus dedos o puño
> ═══════════════════════════════════════════════════
> ```

### Cómo Presionar Cada Punto

> [!info]- TÉCNICAS DE PRESIÓN POR PUNTO
>
> **Punto**	**Ubicación**	**Técnica**	**Para Heridas en...**
> **Braquial**	Interior del brazo, entre bíceps y tríceps	4 dedos presionando contra húmero	Antebrazo, mano
> **Femoral**	Centro de la ingle, pliegue de la pierna	Puño cerrado, presión fuerte	Muslo, pierna, pie
> **Poplíteo**	Detrás de la rodilla	Dedos en hueco poplíteo	Pantorrilla, pie
> **Carótida**	Lado del cuello, junto a tráquea	UN solo lado, nunca ambos	Cuero cabelludo

---

## 🩹 MATERIALES IMPROVISADOS

> [!abstract]- 🧰 QUÉ USAR CUANDO NO HAY NADA
> **Para Apósitos (sobre la herida):**
> 
>
> > [!success] 🔧 PLANTAS HEMOSTÁTICAS DE ECUADOR
> 
> **ALGUNAS PLANTAS DETIENEN EL SANGRADO:**
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > PLANTAS QUE DETIENEN SANGRADO (uso local/tópico)
> > ════════════════════════════════════════════════════════════════
> > 
> > NOMBRE COMÚN      ZONA           USO                  CÓMO APLICAR
> > ─────────────────────────────────────────────────────────────────
> > Llantén           Universal      Hemostático leve    Masticar hoja,
> >                                  Antiinflamatorio    aplicar sobre herida
> > 
> > Ortiga blanca     Sierra          Coagulante          Aplicar hojas
> > (ortiga mansa)                       (QUEMARÁ)         directamente
> > 
> > Matico            Sierra/Amaz     Cicatrizante        Masticar, aplicar
> >                                  Hemostático         jugo sobre herida
> > 
> > Cedrón/cedrón     Costa/Sierra    Antiséptico         Hojas aplicadas
> > (Cymbopogon)                        hemostático        sobre herida
> > 
> > Sábila/Aloe       Universal       Coagulante leve     Gel directo
> >                                  Cicatrizante        sobre herida
> > ════════════════════════════════════════════════════════════════
> > 
> > ⚠️ IMPORTANTE:
> > → Estas plantas slow el sangrado, no lo detienen solo
> > → USAR como AUXILIAR, no como único método
> > → SIEMPRE combinar con presión directa
> > → Si no hay nada más, cualquier planta con jugo puede ayudar
> ```
> 
> **MATERIALES ADICIONALES POR ZONA:**
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > SIERRA ECUATORIANA
> > ════════════════════════════════════════════════════════════════
> > 
> > → Musgo de páramo (Sphagnum): Excelente apósito absorbente
> > → Lana de cualquier animals: Para vendaje (si hay)
> > → Heno/gravilla de cuadra: Solo si está limpio ( absorbs blood)
> > → Paja de cebada/trigo: Para presión adicional
> > 
> > ════════════════════════════════════════════════════════════════
> > COSTA ECUATORIANA
> > ════════════════════════════════════════════════════════════════
> > 
> > → Fibra de coco (cáscara): Muy absorbente
> > → Algodón de ceibo/kapok: Absorbe bien
> > → Hojas de banano/plátano: Para cubrir, no absorber
> > → Corteza de mangrove: Para presión, no como apósito
> > 
> > ════════════════════════════════════════════════════════════════
> > AMAZONÍA ECUATORIANA
> > ════════════════════════════════════════════════════════════════
> > 
> > → Palito de牙膏/ resin from trees: Hemostático natural
> > → Corteza de árbol (varios types): Aplicar jugo
> > → Hojas de bijao: Para cubrir heridas grandes
> > → Liana partida: Para vendas fuertes
> > → Tierra arcillosa (limpia): Absorbente de emergencia
> >   ⚠️ NO si hay ceniza o contaminación
> > ════════════════════════════════════════════════════════════════
> ```
> **Material**	**Efectividad**	**Notas**
> Camiseta limpia	⭐⭐⭐⭐	Preferir algodón
> Toalla sanitaria	⭐⭐⭐⭐⭐	Excelente absorción
> Pañal limpio	⭐⭐⭐⭐⭐	Muy absorbente
> Calcetín limpio	⭐⭐⭐	Mejor que nada
> Musgo sphagnum	⭐⭐⭐⭐	Antiséptico natural
> Hojas grandes limpias	⭐⭐	Último recurso
>
> **Para Vendas (para sujetar):**
>
> **Material**	**Efectividad**	**Notas**
> Tiras de sábana	⭐⭐⭐⭐⭐	Fácil de rasgar
> Cuerda de plátano	⭐⭐⭐⭐	Fibra suave ecuatoriana
> Cinturón	⭐⭐⭐	Para torniquete
> Cordones de zapato	⭐⭐	Sujetar apósitos
> Enredadera flexible	⭐⭐⭐	Costa/Amazonía

---

## ⚠️ SITUACIONES ESPECIALES

### Objeto Clavado

> [!danger]- 🔪 NUNCA RETIRES UN OBJETO CLAVADO
> **El objeto puede estar tapando una arteria. Retirarlo causa sangrado masivo.**
>
> **Procedimiento:**
> 1. **Estabiliza** el objeto con tela enrollada alrededor
> 2. **Forma un "donut"** de tela alrededor del objeto
> 3. **Venda sobre** el donut sin mover el objeto
> 4. **Inmoviliza** la zona
>
> ```text
>    Objeto clavado
>          ▲
>          │
>     ┌────┼────┐
>     │ ░░░│░░░ │ ← Donut de tela
>     │░░░░│░░░░│   estabilizador
>     │ ░░░│░░░ │
>     └────┼────┘
>          │
>     ─────┴───── Cuerpo
> ```

### Herida Abdominal con Evisceración

> [!danger]- 🫁 INTESTINOS EXPUESTOS
> **Si los intestinos u órganos están afuera:**
> 1. **NO intentes meter los órganos** dentro del cuerpo
> 2. **Cubre** con tela húmeda (agua limpia o salina)
> 3. **Mantén húmedo** constantemente
> 4. **Cubre** con plástico o tela impermeable para retener humedad
> 5. **Posición**: Acostado, rodillas flexionadas
> 6. **NO des** agua ni comida al herido

### Sangrado de Nariz (Epistaxis)

> [!note]- 👃 HEMORRAGIA NASAL
> 1. **Siéntalo** con cabeza ligeramente hacia adelante (NO hacia atrás)
> 2. **Presiona** ambas alas de la nariz juntas
> 3. **Mantén** presión 10-15 minutos sin soltar
> 4. **Aplica** frío en la nuca si es posible
> 5. **NO metas** algodón ni papel (dificulta coagulación)

> [!warning] 👁️📡 EVALUACIÓN DE SHOCK HEMORRÁGICO — SIN EQUIPOS
> 
> **LA HEMORRAGIA CAUSA SHOCK. EVALÚA CONSTANTEMENTE:**
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > SEÑALES DE SHOCK (COLAPSO CIRCULATORIO)
> > ════════════════════════════════════════════════════════════════
> > 
> > SEÑALES TEMPRANAS (hemorragia leve-moderada):
> > → Piel fría y húmeda
> > → Pulso rápido (>100/min) pero fuerte
> > → Sed intensa
> > → Mareo al ponerse de pie
> > → Palidez en labios y uñas
> > 
> > SEÑALES GRAVES (hemorragia severa):
> > → Piel muy pálida, grisácea
> > → Pulso débil y rápido (>120/min)
> > → Respiración rápida y superficial
> > → Confusión, responde lento
> > → Labios azules (cianosis)
> > → Sudor frío profuso
> > → No responde bien a preguntas
> > 
> > SEÑALES CRÍTICAS (shock irreversible):
> > → No responde a estímulos
> > → Pulso muy débil o ausente en muñeca
> > → Respiración muy lenta o irregular
> > → Piel completamente fría
> > → Puede morir aunque controles la hemorragia
> > ════════════════════════════════════════════════════════════════
> ```
> 
> **PRUEBA DEL DEDO (capilar) — SIN RELOJ:**
> 
> ```
> > 1. Presionar uña del herido hasta que se ponga blanca
> > 2. Soltar y contar mentalmente:
> > 
> > → 1-2 segundos en volver rosado = Shock LEVE
> > → 3-4 segundos en volver rosado = Shock MODERADO
> > → >5 segundos = Shock GRAVE, actuar rápido
> > 
> > Si no hay nail disponible: presionar y gums or earlobe
> ```
> 
> **EN SIERRA ANDINA (efecto de altura):**
> 
> ```
> > A +3000 msnm, el shock se disfraza:
> > → Persona parece estable pero colapsa rápido
> > → La altitud engaña: cuerpo compensa initially
> > → SIGNOS ADICIONALES EN ANDES:
> >   → Labios azules (buscar siempre)
> >   → Confusión + piel fría = shock andino
> >   → No esperar señales completas. Si dudas → SHOCK.
> ```

---

## ✅ SEÑALES DE ÉXITO

> [!success]- 🎯 SABES QUE FUNCIONÓ CUANDO:
> - ✅ El sangrado se **detiene o reduce** significativamente
> - ✅ El apósito **no se empapa** rápidamente
> - ✅ El color del paciente **mejora** (menos pálido)
> - ✅ El paciente se siente **más fuerte**
> - ✅ Pulso se mantiene **detectable** en la extremidad

> [!danger] ☠️ QUÉ HACER CUANDO NADA FUNCIONA
> 
> **SI LA PRESIÓN DIRECTA NO PARA EL SANGRADO:**
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > ÁRBOL DE DECISIÓN DE FRACASO
> > ════════════════════════════════════════════════════════════════
> > 
> > ¿Sangrado no para después de 10 min de presión?
> > 
> > ├── SÍ → ¿Es extremidad (brazo/pierna)?
> > │         │
> > │         ├── SÍ → ¿Torniquete ya aplicado?
> > │         │         │
> > │         │         ├── SÍ → Aflojar 5 min, presión directa
> > │         │         │         │
> > │         │         │         ├── Si sangra → apretar torniquete
> > │         │         │         └── Si no sangra → leave torniquete
> > │         │         │
> > │         │         └── NO → Aplicar torniquete INMEDIATO
> > │         │
> > │         └── NO → Empaquetado de herida
> > │                   (tela en la herida, presionar profundo)
> > │
> > └── NO → Continuar presión, evaluar shock
> > 
> > ¿Sangrado arterial (salta, rojo brillante)?
> > 
> > ├── SÍ → Torniquete INMEDIATO
> > │
> > └── NO → ¿Puntos de presión ayudarían?
> >           │
> >           ├── SÍ → Presionar punto arterial
> >           └── NO → Seguir presión directa + vendaje
> > ════════════════════════════════════════════════════════════════
> ```
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > SEÑALES DE QUE DEBES CAMBIAR DE TÉCNICA
> > ════════════════════════════════════════════════════════════════
> > 
> > Problema                Señal visible          Cambio a:
> > ─────────────────────────────────────────────────────────────────
> > Presión insuficiente    Sangre sigue saliendo  Más fuerza + más tela
> > 
> > Apósito se satura       3+ apósitos empapados  Empaquetado profundo
> > 
> > Arteria no comprimida   Sangra entre apósito    Mover presión site
> > 
> > Extremidad muy dañada   Sangrado masiva         Torniquete
> > 
> > Vena principal          Sangre oscura fluyendo  Elevación + presión
> > 
> > Fractura abierta        Hueso visible           Inmovilizar + presión
> > ════════════════════════════════════════════════════════════════
> ```

> [!warning]- 🚨 SEÑALES DE ALARMA (Busca ayuda urgente):
> - ❌ El sangrado **no para** después de 20 minutos de presión
> - ❌ El paciente está **muy pálido**, sudoroso, confundido
> - ❌ El paciente **pierde la consciencia**
> - ❌ La sangre **empapa** múltiples apósitos rápidamente
> - ❌ Los dedos de la extremidad se ponen **azules o fríos**

> [!example]- 📋 REGISTRO DE CONTROL DE HEMORRAGIA
> 
> Copia esto en tu cuaderno. Documenta TODO.
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > REGISTRO DE HEMORRAGIA - NPE-KIR-05.1
> > ════════════════════════════════════════════════════════════════
> > 
> > FECHA/HORA: __/__/____ __:__
> > PACIENTE: ___________________ EDAD: _____ SEXO: M/F
> > UBICACIÓN: ______________________________
> > 
> > ════════════════════════════════════════════════════════════════
> > HERIDA
> > ════════════════════════════════════════════════════════════════
> > Ubicación: ___________________________
> > Tipo: □ Arterial  □ Venosa  □ Capilar  □ Mixta
> > Tamaño: _____ cm  Profundidad: _____ cm
> > Objeto clavado: □ Sí  □ No
> > ════════════════════════════════════════════════════════════════
> > 
> > TRATAMIENTO APLICADO (marcar lo que aplique):
> > □ Presión directa    Inicio: __:__ Duración: ___ min
> > □ Elevación          Hora: __:__
> > □ Vendaje presión    Tipo: _______________
> > □ Empaquetado        Hora: __:__
> > □ Punto presión      cuál: _______________ hora: __:__
> > □ Torniquete         Hora: __:__  Ubicación: ___________
> >                        Material: _______________ 
> > 
> > ════════════════════════════════════════════════════════════════
> > SHOCK EVALUACIÓN (cada 10 min)
> > ════════════════════════════════════════════════════════════════
> > 
> >        HORA      PIEL        PULSO    RESPIRACIÓN   ESTADO
> >        ─────────────────────────────────────────────────────
> > Init   __:__     □Fría □Cal  ___/min  ___/min       □Estable □Shock
> > +10m   __:__     □Fría □Cal  ___/min  ___/min       □Estable □Shock
> > +20m   __:__     □Fría □Cal  ___/min  ___/min       □Estable □Shock
> > +30m   __:__     □Fría □Cal  ___/min  ___/min       □Estable □Shock
> > 
> > ════════════════════════════════════════════════════════════════
> > RESULTADO
> > ════════════════════════════════════════════════════════════════
> > Sangrado controlado: □ Sí  □ No
> > Hora controlada: __:__
> > Estado paciente: □ Estable  □ Shock leve  □ Shock grave
> > Transferencia: □ Ninguna  □ Otro sitio: _____________
> > ════════════════════════════════════════════════════════════════
> ```
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > CHECKLIST POST-HEMORRAGIA (revisar cada 30 min)
> > ════════════════════════════════════════════════════════════════
> > 
> > ┌─────────────────────────────────────┬───────┬───────┐
> > │ ¿SE CUMPLE ESTO?                   │ SÍ    │ NO    │
> > ├─────────────────────────────────────┼───────┼───────┤
> > │ ¿Sangrado se detuvo o redujo?      │   ☐   │   ☐   │
> > │ ¿Apósito no se satura rápido?      │   ☐   │   ☐   │
> > │ ¿Color del paciente mejora?        │   ☐   │   ☐   │
> > │ ¿Pulso estable y fuerte?           │   ☐   │   ☐   │
> > │ ¿Extremidad caliente/rosada?       │   ☐   │   ☐   │
> > │ ¿Torniquete visible y asegurado?   │   ☐   │   ☐   │
> > │ ¿Hora del torniquete anotada?      │   ☐   │   ☐   │
> > │ ¿Paciente consciente?              │   ☐   │   ☐   │
> > └─────────────────────────────────────┴───────┴───────┘
> > 
> > SI ALGUNA RESPUESTA ES NO → RE-EVALUAR TRATAMIENTO
> > SI SHOCK EMPEORA → BUSCAR AYUDA URGENTE
> > ════════════════════════════════════════════════════════════════
> ```

---

## 📚 DOCUMENTOS RELACIONADOS

> [!abstract]- 🔗 NAVEGACIÓN
> **Documento padre:**
> - [[KIR-05 Primeros Auxilios Vitales (ABCDE)]]
>
> **Procedimientos relacionados:**
> - [[NPE-KIR-05.5 Heridas y Vendajes Improvisados]]
> - [[NPE-KIR-05.2 RCP Básica sin Equipo]]
>
> **Referencias técnicas:**
> - [[NTA-KIR-05.1 Signos Vitales sin Equipo]]
> - [[NTR-KIR-05.2 Botiquín Mínimo de Supervivencia]]
>
> **Conceptos:**
> - [[CON-72 Triage - Principios de Clasificación]]

---

## 🔗 NAVEGACIÓN

⬅️ Anterior

🏠 Índice

➡️ Siguiente

[[KIR-05 Primeros Auxilios Vitales (ABCDE)]]

[[../📚 ÍNDICE MAESTRO 1]]

[[NPE-KIR-05.2 RCP Básica sin Equipo]]

---

```text
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
NPE-KIR-05.1 | Control de Hemorragias | Proyecto Cassandra
Versión 3.0-Piedra_Rosetta | Estado: CRÍTICO
MEMORIZAR Y PRACTICAR REGULARMENTE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```