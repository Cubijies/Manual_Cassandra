---
id: NPE-KIR-01.1
titulo: Métodos de Potabilización sin Tecnología
subtitulo: Técnicas de emergencia para hacer agua segura
tipo: Nota de Procedimiento Especializado
capitulo: KIR
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-05-30
prioridad: CRÍTICA
nivel_criticidad: VITAL
complejidad: Básico
dificultad: Baja
nivel_riesgo: Alto
categorias:
  - Emergencia Inmediata
  - Potabilización
  - Técnicas de Campo
tags:
  - piedra-rosetta
  - potabilizacion
  - hervido
  - sodis
  - filtrado
  - emergencia
  - baja-tecnologia
alias:
  - Purificación de Agua
  - Water Purification
  - Tratamiento de Agua de Emergencia
conexiones:
  padre:
    - "[[KIR-01]]"
  hermanas:
    - "[[NTA-KIR-01.1]]"
    - "[[NTR-KIR-01.1]]"
  hijas: []
  prerequisitos: []
  conceptos_relacionados:
    - "[[PC-2.5]]"
    - "[[NPE-2.5.1]]"
    - "[[NPE-2.5.3]]"
    - "[[NPE-2.5.4]]"
  usado_en:
    - "[[KIR-01]]"
advertencia: |
  ╔══════════════════════════════════════════════════════════════════╗
  ║  ⚠️ MÉTODOS EN ORDEN DE CONFIABILIDAD:                         ║
  ║  1. Hervido (más seguro)                                        ║
  ║  2. Desinfección química (cloro/yodo)                           ║
  ║  3. SODIS (requiere sol fuerte, 6+ horas)                       ║
  ║  4. Filtrado solo (NO elimina virus ni bacterias pequeñas)      ║
  ║                                                                  ║
  ║  En caso de duda: HERVIR SIEMPRE                                ║
  ╚══════════════════════════════════════════════════════════════════╝
contexto_aplicacion: |
  Procedimientos paso a paso para potabilizar agua cuando no hay
  acceso a sistemas de agua tratada. Incluye hervido, SODIS,
  filtrado de emergencia, y desinfección química básica.
  ÚNICO documento crítico para agua de emergencia.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion:
    - Cualquier ubicación
  clima_optimo: {}
relevancia_supervivencia:
  justificacion: |
    Saber potabilizar agua es una habilidad que salva vidas.
    Las enfermedades hídricas (cólera, tifoidea, parásitos)
    matan más personas en desastres que el evento inicial.
  valor_estrategico:
    - Agua segura sin infraestructura
    - Prevención de enfermedades
    - Independencia de sistemas externos
  tiempo_implementacion: 15 minutos a 6 horas según método
  vida_util: Por tratamiento
requerimientos:
  materiales_principales:
    - Recipiente resistente al calor
    - Fuente de fuego/calor
  insumos_criticos:
    - Agua de cualquier fuente
  herramientas:
    - Botella plástica transparente (para SODIS)
    - Tela para prefiltrado
  conocimientos_previos: []
  tiempo_estimado: Variable
riesgos_principales:
  - Hervido insuficiente
  - Recontaminación post-tratamiento
  - Confiar solo en filtrado
  - SODIS con sol insuficiente
bibliografia:
  - OMS - Tratamiento doméstico del agua
  - SODIS Manual (EAWAG/SANDEC)
fuentes_tradicionales: ""
bibliografia_detectada:
---

# 🔥 NPE-KIR-01.1: MÉTODOS DE POTABILIZACIÓN SIN TECNOLOGÍA

### Cómo Hacer el Agua Segura para Beber sin Equipos Modernos

---

> [!quote]- 📜 **LA VOZ DEL SOBREVIVIENTE**
>
> *"El agua que mata es la misma que da vida. La diferencia está en lo que haces antes de beberla. El fuego purifica, el sol desinfecta, la tierra filtra. Usa lo que tengas."*  
> — Sabiduría campesina andina

> [!summary]- 📑 Contenido de Esta Nota
>
> ````toc
> min_depth: 1
> max_depth: 3
> ````

## 🎯 CONCEPTO CENTRAL


> [!danger]- ☢️ AGUA CONTAMINADA POR RADIACIÓN — PRIORIDAD MÁXIMA
> 
> **SI HAY FALLOUT ACTIVO, ESTO CAMBIA TODO:**
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > EVALUACIÓN DE AGUA RADIOACTIVA
> > ════════════════════════════════════════════════════════════════
> > 
> > SEÑALES VISUALES DE AGUA CONTAMINADA:
> > 
> > • Ceniza flotando en superficie = DESCARTAR
> > • Color blanco lechoso = DESCARTAR
> > • Partículas brillantes/fosforescentes = ZONA DE MUERTE
> > • Peces/rana muertos cerca = AGUA TÓXICA
> > 
> > AGUA BAJO LA SUPERFICIE (sin ceniza visible):
> > → Menos peligroso que agua expuesta
> > → Pero aún puede tener partículas invisibles
> > → HERVIR NO ELIMINA RADIACIÓN
> > ════════════════════════════════════════════════════════════════
> > 
> > QUÉ HACER SI SOLO TIENES AGUA CONTAMINADA:
> > 
> > OPCIÓN 1: FILTRAR + HERVIR
> > → Filtro de arena atrapa partículas pesadas
> > → Hervir mata patógenos normales
> > → NO elimina radiación pero reduce exposición
> > → NO BEBER MUCHO, solo lo mínimo para sobrevivir
> > 
> > OPCIÓN 2: ESPERAR
> > → Si hay lluvia limpia (agua de cielo sin ceniza)
> > → Recoger en contenedores cerrados
> > → Dejar sedimentar, hervir después
> > 
> > OPCIÓN 3: AGUA SUBTERRÁNEA
> > → Pozo profundo = mejor opción
> > → Partículas radiactivas no penetrate deep groundwater
> > → Hervir para seguridad normal
> > ════════════════════════════════════════════════════════════════
> ```
> 
> **EN ECUADOR POST-NUCLEAR — AGUA SEGURA SEGÚN ZONA:**
> 
> ```
> > SIERRA:
> > → Vertientes de páramo = buena opción si no hay ceniza
> > → Ríos = desconfiar (ceniza viene de volcanes o explosión)
> > → Pozo = MEJOR opción
> > 
> > COSTA:
> > → Tsunami bringó agua contaminada al interior
> > → NO beber agua superficial por 72 horas mínimo
> > → Pozo costero = usable si no hay sal marina excesiva
> > → Coco verde (interior) = seguro, no expuesto
> > 
> > AMAZONÍA:
> > → Ríos contaminados por polvo radioactivo
> > → Buscar agua de lluvia limpia
> > → Bromelias en árboles = agua pura
> > → NO beber agua de río por 1 semana mínimo
> > ════════════════════════════════════════════════════════════════
> ```

> [!abstract]- 📖 **PRINCIPIO FUNDAMENTAL**
>
> La potabilización busca eliminar o neutralizar:
>
> 1.  **Patógenos** (bacterias, virus, parásitos)
> 2.  **Partículas** (tierra, sedimentos)
> 3.  **Químicos** (según el método)
>
> **Ningún método es 100% perfecto. Combinar métodos aumenta la seguridad.**

## 📊 RESUMEN DE MÉTODOS

> [!info]-
>
> 
> MÉTODOS DE POTABILIZACIÓN - COMPARATIVA:
> ═══════════════════════════════════════════════════════════
>
> MÉTODO          │ BACTERIAS │ VIRUS │ PARÁSITOS │ QUÍMICOS │ REQUIERE
> ────────────────┼───────────┼───────┼───────────┼──────────┼──────────
> Hervido         │    ✅     │   ✅  │    ✅     │    ❌    │ Fuego
> SODIS (sol)     │    ✅     │   ✅  │    🟡     │    ❌    │ Sol + botella
> Cloro/lejía     │    ✅     │   ✅  │    🟡     │    ❌    │ Cloro
> Yodo            │    ✅     │   ✅  │    🟡     │    ❌    │ Yodo
> Filtración      │    🟡     │   ❌  │    ✅     │    🟡    │ Materiales
> Sedimentación   │    ❌     │   ❌  │    ❌     │    ❌    │ Tiempo
>
> ✅ = Efectivo    🟡 = Parcial    ❌ = No efectivo
>
> COMBINACIÓN RECOMENDADA:
>   Agua turbia → Sedimentar → Filtrar → Hervir o SODIS
>
> ═══════════════════════════════════════════════════════════
> 
> > [!warning] 👁️📡 EVALUACIÓN SENSORIAL DEL AGUA — SIN INSTRUMENTOS
> 
> **ANTES DE TRATAR CUALQUIER AGUA, EVALÚA CON TUS SENTIDOS:**
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > PROTOCOLO DE EVALUACIÓN SENSORIAL (30 segundos)
> > ════════════════════════════════════════════════════════════════
> > 
> > 👁️ VER: 
> > → Transparente/clara = buena base
> > → Turbia (puedo ver a través) = tratable
> > → Turbia (no puedo ver a través) = filtrar primero
> > → Verde, marrón, amarilla = desconfiar
> > → Partículas flotando = filtrar + hervir
> > → Espuma persistente = contaminación química
> > 
> > 👃 OLER:
> > → Sin olor = buena base
> > → Olor a tierra/pastó = aceptable
> > → Olor a químicos = NO USAR
> > → Olor a huevos podridos (azufre) = NO USAR
> > → Olor a pudrición = NO USAR
> > 
> > ✋ TOCAR:
> > → Fría/local templada = normal
> > → Oleosa/al tacto = contaminación
> > → Pegajosa = químicos
> > 
> > 👅 SABOREAR (solo si no hay opción):
> > → Sabor mineral normal = usable
> > → Sabor metálico = posible contaminación radioactiva
> > → Sabor amargo = químicos/alcalinos
> > → Sabor dulce raro = orgánicos en descomposición
> > ════════════════════════════════════════════════════════════════
> ```
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > TABLA DE DECISIÓN SENSORIAL
> > ════════════════════════════════════════════════════════════════
> > 
> > VER          OLER         TOCAR         DECISIÓN
> > ─────────────────────────────────────────────────────────────────
> > Clara        Normal       Normal        → Tratar normal
> > Turbia       Normal       Normal        → Filtrar + tratar
> > Clara        Metálico     Normal        → SOSPECHOSO, hervir 2x
> > Turbia       Químico      Oleosa        → DESCARTAR
> > Verde        Nada         Normal        → Algas, NO beber
> > Marrón       Tierra       Normal        → Filtrar + hervir
> > Blanca       Químico      -             → DESCARTAR (cloro/cal)
> > Partículas   Normal       Granulosa     → Filtrar + hervir
> > ─────────────────────────────────────────────────────────────────
> > 
> > REGLA: Si 2+ señales son bad → DESCARTAR sin probar
> > REGLA: Si tienes duda → HERVIR SIEMPRE
> > ════════════════════════════════════════════════════════════════
> ```

## 🔥 MÉTODO 1: HERVIDO (El Más Confiable)

> [!success]- **EL MÉTODO MÁS EFECTIVO Y UNIVERSAL**
>
> El hervido mata bacterias, virus Y parásitos. Es el método preferido cuando tienes fuego.

### Procedimiento Básico

> [!info]-
>
> ````text
> HERVIDO DE AGUA - PASO A PASO:
> ═══════════════════════════════════════════════════════════
>
> PASO 1: PREPARAR EL AGUA
>   • Si está turbia: dejar sedimentar 30 min - 2 horas
>   • Si tiene partículas: filtrar con tela primero
>
> PASO 2: CALENTAR HASTA EBULLICIÓN
>   • Esperar a que hierva completamente (burbujas vigorosas)
>
>       ┌─────────────┐
>       │ ○  ○  ○  ○  │
>       │○ ○ ○ ○ ○ ○ │  ← Burbujas grandes y constantes
>       │  ○ ○ ○ ○   │     = ESTÁ HIRVIENDO
>       │ ○ ○ ○ ○ ○  │
>       │~~~~~~~~~~~~~│
>       │             │
>       └──────┬──────┘
>              │
>             🔥🔥🔥
>
> PASO 3: MANTENER LA EBULLICIÓN
>
>   ALTITUD                TIEMPO DE HERVIDO
>   ─────────────────────────────────────────
>   0 - 1000 m (Costa)     1 minuto
>   1000 - 2000 m          3 minutos
>   2000 - 3000 m          5 minutos
>   3000 - 4000 m          8 minutos
>   4000+ m (Páramo)       10 minutos
>
>   → Ver [[NTR-KIR-01.1 Tabla de Tiempos de Hervido por Altitud]]
>
> PASO 4: ENFRIAR Y ALMACENAR
>   • Dejar enfriar tapado
>   • No introducir objetos sucios
>   • Almacenar en recipiente limpio tapado
>   • Usar en 24 horas (sin refrigeración)
>
> ═══════════════════════════════════════════════════════════
> ````

### ¿Por qué más tiempo en altura?

> [!info]-
>
> ````text
> LA FÍSICA DEL HERVIDO EN ALTURA:
> ═══════════════════════════════════════════════════════════
>
> A mayor altitud → Menor presión atmosférica
>                 → El agua hierve a MENOR temperatura
>                 → Menos calor para matar patógenos
>                 → Necesitas MÁS TIEMPO
>
>   ALTITUD          TEMP. EBULLICIÓN    EFECTO
>   ──────────────────────────────────────────────
>   Nivel del mar    100°C               Mata rápido
>   Quito (2800m)    ~90°C               Mata más lento
>   Páramo (4000m)   ~86°C               Necesita más tiempo
>
> Por eso en Quito hervir 1 minuto NO es suficiente.
>
> ═══════════════════════════════════════════════════════════
> ````

### Hervir sin Olla Metálica

> [!tip]- **TÉCNICAS DE EMERGENCIA**
>
> ````text
> HERVIDO EN RECIPIENTE NO METÁLICO:
> ═══════════════════════════════════════════════════════════
>
> MÉTODO DE PIEDRAS CALIENTES:
>
> 1. Calentar piedras en el fuego (10-15 minutos)
>    ⚠️ NO usar piedras de río (pueden explotar)
>    ✅ Usar piedras secas, densas, sin grietas
>
> 2. Preparar recipiente con agua (calabaza, bambú, hoyo con plástico)
>
> 3. Con palos, transferir piedras calientes al agua
>
>       ┌─────────────────┐
>       │    ●  ●  ●      │  ← Piedras calientes
>       │  ●  ~~~  ●      │
>       │ ~~~~~~~~~~~     │  ← Agua hirviendo
>       │ ~~~~~~~~~~~~    │
>       │  recipiente     │
>       └─────────────────┘
>
> 4. El agua hierve alrededor de las piedras
>
> 5. Añadir más piedras calientes para mantener ebullición
>
> 6. Continuar por el tiempo requerido según altitud
>
> RECIPIENTES POSIBLES:
>   • Calabaza grande (mate, pilche)
>   • Sección de bambú grueso
>   • Hoyo en tierra forrado con plástico
>   • Corteza de árbol doblada (temporal)
>   • Estómago de animal (técnica ancestral)
>
> ═══════════════════════════════════════════════════════════
> ````

## ☀️ MÉTODO 2: SODIS (Desinfección Solar)

> [!note]- **CUANDO NO HAY FUEGO DISPONIBLE**
>
> El método SODIS (Solar Water Disinfection) usa la radiación UV del sol para matar patógenos.

### Procedimiento SODIS

> [!info]-
>
> ````text
> SODIS - DESINFECCIÓN SOLAR:
> ═══════════════════════════════════════════════════════════
>
> REQUISITOS:
>   • Botella de plástico transparente (PET)
>   • Agua relativamente clara (poder ver a través)
>   • Sol directo por 6+ horas
>
> PASO 1: CONSEGUIR BOTELLA
>   • Botellas de gaseosa/agua (PET transparente)
>   • Tamaño ideal: 1-2 litros
>   • ❌ NO usar botellas de color
>   • ❌ NO usar botellas muy rayadas/opacas
>
> PASO 2: VERIFICAR CLARIDAD DEL AGUA
>
>   PRUEBA DEL PERIÓDICO:
>   Pon la botella llena sobre texto impreso.
>
>   ✅ Puedes leer → Agua apta para SODIS
>   ❌ No puedes leer → Filtrar primero
>
> PASO 3: LLENAR LA BOTELLA
>   • Llenar 3/4 de la botella
>   • Tapar y AGITAR vigorosamente 20 segundos
>     (esto añade oxígeno, mejora el proceso)
>   • Completar de llenar
>
> PASO 4: EXPONER AL SOL
>
>        ☀️☀️☀️☀️☀️☀️☀️
>            ↓ ↓ ↓ ↓
>       ┌───────────────┐
>       │  ═══════════  │  ← Botella acostada
>       └───────────────┘
>       ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  ← Superficie reflectante
>                            (metal, aluminio, piedra clara)
>
>   • Acostar la botella (más área expuesta)
>   • Superficie reflectante abajo mejora efecto
>   • Orientar hacia el sol
>
> PASO 5: TIEMPO DE EXPOSICIÓN
>
>   CONDICIÓN DEL CIELO      TIEMPO NECESARIO
>   ────────────────────────────────────────
>   Sol pleno, cielo azul    6 horas
>   Nubes parciales          6-8 horas
>   Nublado (50%+)           2 días consecutivos
>   Lluvia/muy nublado       ❌ No funciona
>
> PASO 6: CONSUMIR O ALMACENAR
>   • Beber directo de la botella
>   • No trasvasar a recipiente sucio
>   • Consumir en 24-48 horas
>
> ═══════════════════════════════════════════════════════════
> ````

### Limitaciones del SODIS

> [!warning]-
>
> ````text
> SODIS - CUÁNDO NO USAR:
> ═══════════════════════════════════════════════════════════
>
> ❌ Agua muy turbia (no pasa la prueba del periódico)
> ❌ Días nublados o lluviosos (UV insuficiente)
> ❌ Agua con químicos (SODIS no los elimina)
> ❌ Botellas de vidrio muy grueso (bloquea UV)
> ❌ Parasitos enquistados resistentes (Cryptosporidium)
>    → Para estos, hervir es más seguro
>
> ✅ SODIS FUNCIONA BIEN PARA:
>   • Bacterias comunes (E. coli, Salmonella)
>   • Virus
>   • Algunos parásitos (Giardia)
>
> COMBINACIÓN IDEAL:
>   Agua turbia → Filtrar → SODIS → Agua segura
>
> ═══════════════════════════════════════════════════════════
> ````

## 🧪 MÉTODO 3: DESINFECCIÓN QUÍMICA

### 3.1 Cloro (Lejía/Lavandina)

> [!info]-
>
> ````text
> DESINFECCIÓN CON CLORO:
> ═══════════════════════════════════════════════════════════
>
> REQUISITOS:
>   • Cloro líquido de uso doméstico (hipoclorito de sodio)
>   • Concentración: 4-6% (leer etiqueta)
>   • ❌ NO usar cloros con fragancias o aditivos
>
> DOSIFICACIÓN:
>
>   CONCENTRACIÓN    GOTAS POR LITRO    GOTAS POR GALÓN
>   ───────────────────────────────────────────────────
>   1%               10 gotas           40 gotas
>   4-6% (común)     2 gotas            8 gotas
>   7-10%            1 gota             4 gotas
>
>   Si el agua está TURBIA: DUPLICAR la dosis
>
> PROCEDIMIENTO:
>
> 1. Medir el agua en recipiente limpio
>
> 2. Añadir las gotas correspondientes
>
>    💧 + 💧 = 2 gotas por litro (cloro 4-6%)
>
> 3. MEZCLAR bien (revolver o agitar)
>
> 4. ESPERAR 30 minutos antes de beber
>
> 5. El agua debe tener ligero olor a cloro
>    • Sin olor → Añadir otra gota, esperar 15 min
>    • Olor muy fuerte → Dejar destapada 30 min
>
> ALMACENAMIENTO DEL CLORO:
>   • Guardar en lugar oscuro y fresco
>   • Pierde efectividad con el tiempo
>   • Verificar fecha de producción
>
> ═══════════════════════════════════════════════════════════
> ````

### 3.2 Yodo

> [!info]-
>
> ````text
> DESINFECCIÓN CON YODO:
> ═══════════════════════════════════════════════════════════
>
> REQUISITOS:
>   • Tintura de yodo 2% (farmacia)
>   • O tabletas de yodo para agua
>
> DOSIFICACIÓN (Tintura de yodo 2%):
>
>   CLARIDAD DEL AGUA    GOTAS POR LITRO
>   ────────────────────────────────────
>   Agua clara           5 gotas
>   Agua turbia          10 gotas
>
> PROCEDIMIENTO:
> 1. Añadir gotas
> 2. Mezclar bien
> 3. Esperar 30 minutos (agua templada) o 60 min (agua fría)
> 4. Listo para beber
>
> ⚠️ PRECAUCIONES CON YODO:
>   • NO usar en embarazadas
>   • NO usar en personas con problemas de tiroides
>   • NO usar por más de 3 semanas continuas
>   • Deja sabor metálico (se puede enmascarar con vitamina C)
>
> ═══════════════════════════════════════════════════════════
> ````

## 🏺 MÉTODO 4: FILTRACIÓN

> [!note]- **ELIMINA PARTÍCULAS Y ALGUNOS PATÓGENOS**
>
> La filtración mejora la claridad y elimina parásitos grandes, pero NO elimina virus ni muchas bacterias. Debe combinarse con otro método.

### 4.1 Filtro de Tela (Emergencia básica)

> [!info]-
>
> ````text
> FILTRO DE TELA - MÉTODO BÁSICO:
> ═══════════════════════════════════════════════════════════
>
> Este método SOLO elimina partículas grandes.
> DEBE combinarse con hervido, SODIS o químicos.
>
> MATERIALES:
>   • Tela de tejido apretado (camiseta, sábana)
>   • Recipiente limpio
>
> PROCEDIMIENTO:
>
>      Agua turbia
>          ↓
>     ┌─────────────┐
>     │ ░░░░░░░░░░░ │  ← Tela doblada 4+ veces
>     │ ░░░░░░░░░░░ │
>     └──────┬──────┘
>            ↓
>     ┌─────────────┐
>     │             │  ← Agua más clara
>     │ ~~~~~~~~~~  │
>     │ ~~~~~~~~~~~~│
>     └─────────────┘
>
> • Doblar la tela 4-8 veces
> • Verter agua lentamente
> • Repetir si sigue turbia
> • LUEGO: Hervir o tratar químicamente
>
> ═══════════════════════════════════════════════════════════
> ````

### 4.2 Filtro de Arena y Carbón (Más efectivo)

> [!info]-
>
> ````text
> FILTRO CASERO DE ARENA Y CARBÓN:
> ═══════════════════════════════════════════════════════════
>
> Este filtro elimina partículas, mejora sabor y reduce
> algunos patógenos, pero AÚN DEBE hervirse después.
>
> MATERIALES:
>   • Recipiente con agujeros en el fondo (botella cortada)
>   • Grava gruesa (piedras pequeñas)
>   • Arena fina (lavada)
>   • Carbón vegetal triturado (de fogata, NO briquetas)
>   • Tela o hierba para capas
> 
> > [!success] 🔧 FILTRO CON MATERIALES 100% LOCALES — SIN TIENDA
> 
> **SI NO TIENES BOTELLA, GRAVA O ARENA COMERCIAL:**
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > FILTRO DE EMERGENCIA — MATERIALES DEL MONTE
> > ════════════════════════════════════════════════════════════════
> > 
> > OPCIÓN 1: FILTRO CON CALABAZA/BAMBÚ
> > 
> > Materiales:
> > → Calabaza grande (pilo, mate) o bambú grueso
> > → Piedras pequeñas de río (grava natural)
> > → Arena de río (lavar primero)
> > → Carbón de fogata (triturar)
> > → Hojas grandes (bijao, plátano)
> > 
> > Construcción:
> > 1. Cortar calabaza por la mitad o usar bambú con nudos
> > 2. Hacer agujeros pequeños en el fondo (con palo puntudo)
> > 3. Poner capa de piedras (5 cm)
> > 4. Poner capa de arena (8 cm)
> > 5. Poner capa de carbón (3 cm)
> > 6. Poner otra capa de arena (5 cm)
> > 7. Tapar con hojas para evitar basura
> > 8. Colocar sobre otro recipiente para recolectar
> > ════════════════════════════════════════════════════════════════
> > 
> > OPCIÓN 2: FILTRO CON HOYO EN TIERRA
> > 
> > Materiales:
> > → Pala o palo para cavar
> > → Piedras pequeñas
> > → Arena
> > → Carbón
> > → Plástico o hojas grandes
> > 
> > Construcción:
> > 1. Cavar hoyo de 50cm profundo x 30cm ancho
> > 2. Colocar piedras en el fondo (drenaje)
> > 3. Poner capa de carbón (5 cm)
> > 4. Poner capa de arena (15 cm)
> > 5. Forrar con plástico si hay (evita que filtre por los lados)
> > 6. Verter agua turbia arriba
> > 7. Recolectar agua filtrada que sale abajo
> > 8. HERVIR el agua filtrada antes de beber
> > ════════════════════════════════════════════════════════════════
> > 
> > OPCIÓN 3: FILTRO RÁPIDO DE TELA (sin nada más)
> > 
> > Solo necesitas: tela de camisa, pantalón, o hamaca
> > 
> > 1. Doblar tela 8-12 veces (más capas = mejor)
> > 2. Poner sobre recipiente limpio
> > 3. Verter agua lentamente
> > 4. Recolectar agua más clara
> > 5. Repetir 3-5 veces si está muy turbia
> > 6. HERVIR siempre después
> > 
> > NOTA: Este filtro NO elimina patógenos
> >       SOLO quita partículas. OBLIGATORIO hervir después.
> > ════════════════════════════════════════════════════════════════
> ```
> 
> **EN AMAZONÍA — FILTRO INSTANTÁNEO:**
> 
> ```
> > MUCHO material disponible. Usa esto:
> > 
> > 1. Cortar bambú grueso (mínimo 10cm diámetro)
> > 2. Tapar un extremo con hojas y piedras
> > 3. Llenar con arena de río lavada
> > 4. Verter agua por arriba
> > 5. El agua sale más clara por abajo
> > 6. HERVIR siempre
> > 
> > BARRO FILTRADOR:
> > → Mezclar arcilla roja con agua
> > → Dejar reposar hasta que se seque en sol
> > → El agua que pasa por este barro sale más limpia
> > → Usar como pre-filtro antes de hervir
> ```
> CONSTRUCCIÓN:
>
>      Agua turbia entra por arriba
>               ↓
>     ┌─────────────────────┐
>     │ ░░░░░░░░░░░░░░░░░░░ │ ← Tela o hierba (atrapa basura)
>     ├─────────────────────┤
>     │ ○ ○ ○ ○ ○ ○ ○ ○ ○ ○ │ ← Grava gruesa (5 cm)
>     ├─────────────────────┤
>     │ ▪▪▪▪▪▪▪▪▪▪▪▪▪▪▪▪▪▪▪ │ ← Arena fina (10 cm)
>     ├─────────────────────┤
>     │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │ ← Carbón triturado (5 cm)
>     ├─────────────────────┤
>     │ ▪▪▪▪▪▪▪▪▪▪▪▪▪▪▪▪▪▪▪ │ ← Arena fina (5 cm)
>     ├─────────────────────┤
>     │ ○ ○ ○ ○ ○ ○ ○ ○ ○ ○ │ ← Grava gruesa (5 cm)
>     ├─────────────────────┤
>     │ ░░░░░░░░░░░░░░░░░░░ │ ← Tela (evita que salga arena)
>     └──────────┬──────────┘
>                │ agujeros
>                ↓
>         Agua filtrada
>         (AÚN HERVIR)
>
> PASOS:
> 1. Lavar la arena hasta que el agua salga clara
> 2. Triturar carbón hasta trozos pequeños (no polvo)
> 3. Armar capas de abajo hacia arriba
> 4. "Curar" el filtro: pasar varios litros antes de usar
> 5. Filtrar agua lentamente
> 6. HERVIR el agua filtrada antes de beber
>
> MANTENIMIENTO:
>   • Reemplazar capa superior cada 1-2 semanas
>   • Si flujo muy lento: remover capa superior
>   • Reemplazar carbón cada 2-4 semanas
>
> ═══════════════════════════════════════════════════════════
> ````

### 4.3 Preparación del Carbón

> [!info]-
>
> ````text
> CÓMO HACER CARBÓN PARA FILTRO:
> ═══════════════════════════════════════════════════════════
>
> PASO 1: HACER CARBÓN
>   • Quemar madera dura (no resinosa)
>   • Cuando esté al rojo vivo, cubrir con tierra o arena
>     para apagar sin oxígeno
>   • O sumergir brasas en agua
>
>   Buenas maderas: guayacán, algarrobo, eucalipto
>   Evitar: pino, ciprés (resina)
>
> PASO 2: TRITURAR
>   • Esperar que enfríe completamente
>   • Triturar entre piedras o con palo
>   • Tamaño ideal: granos de 2-5 mm
>
>     ❌ Muy fino (polvo): Pasa al agua
>     ❌ Muy grueso: No filtra bien
>     ✅ Como arroz o un poco más grande
>
> PASO 3: LAVAR
>   • Enjuagar el carbón triturado
>   • El agua sale negra al principio
>   • Continuar hasta que salga clara
>
>   El carbón está listo para usar
>
> ⚠️ NUNCA usar:
>   • Briquetas de carbón comercial (tienen químicos)
>   • Carbón de madera tratada
>   • Ceniza (no es lo mismo)
>
> ═══════════════════════════════════════════════════════════
> ````

## 🕐 MÉTODO 5: SEDIMENTACIÓN

> [!warning]- **SOLO PREPARA EL AGUA PARA OTROS MÉTODOS**
>
> La sedimentación NO desinfecta, pero es el primer paso necesario cuando el agua está muy turbia.
> 
> > [!info] 🏔️ HERVIDO SOBRE 3500 msnm — LO QUE CAMBIA
> 
> **EN ALTITUD EXTREMA, EL HERVIDO NO FUNCIONA IGUAL:**
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > TIEMPOS DE HERVIDO POR ALTITUD EXTREMA
> > ════════════════════════════════════════════════════════════════
> > 
> > ALTITUD              TEMP EBULLICIÓN    MIN HERVIR    NOTA
> > ─────────────────────────────────────────────────────────────────
> > 0-1000m (Costa)      100°C              1 min         Normal
> > 1500m (Baños)        95°C               3 min         Normal
> > 2500m (Quito)        93°C               5 min         Precaución
> > 3000m (Tulbán)       91°C               8 min         Importante
> > 3500m (Cayambe)      89°C               10 min        CRÍTICO
> > 4000m (Chimborazo)   87°C               12 min        OBLIGATORIO
> > 4500m+ (Cotopaxi)    85°C               15 min        MÁXIMO
> > ════════════════════════════════════════════════════════════════
> > 
> > REGLA: Cada 500m extra = 2 minutos más de hervido
> > 
> > ERROR COMÚN: "Herví el agua, ya está segura"
> > → En páramo, 1-3 minutos NO ES SUFICIENTE
> > → A 4000m, hierve a 87°C. Necesitas 12 minutos.
> > → MENOS tiempo = muerte lenta por enfermedad
> > ════════════════════════════════════════════════════════════════
> ```
> 
> **SODIS EN ALTITUD EXTREMA — NO FUNCIONA:**
> 
> ```
> > SOBRE 3500m, SODIS ES CASI INUTIL:
> > 
> > → Rayos UV llegan más fuertes (altitud)
> > → PERO temperatura baja mata el efecto
> > → Agua muy fría no reaches needed temperature
> > → Tarda 2-3 DÍAS en altitudes altas
> > 
> > RECOMENDACIÓN:
> > → SIEMPRE hervir en Sierra alta
> > → Si no hay fuego: buscar vertiente termal
> > → Si no hay nada: SODIS como ÚLTIMO recurso
> > ════════════════════════════════════════════════════════════════
> ```
> 
> **EN PÁRAMO — FUENTES DE AGUA SEGURA:**
> 
> ```
> > VERTIENTES DE PÁRAMO:
> > → Agua que sale de la tierra alta
> > → Generalmente clean si no hay ganado arriba
> > → HERVIR siempre (Giardia existe en Andes)
> > 
> > LAGUNAS DE ALTURA:
> > → Más risky (aves, animales contaminan)
> > → Sedimentar + filtrar + hervir 10+ min
> > 
> > ROCÍO/NIEBLA:
> > → Recoger con trapos/ropa
> > → Exprime en recipiente
> > → TRATAR como agua de lluvia
> > → HERVIR si possible
> ```
> ````text
> SEDIMENTACIÓN:
> ═══════════════════════════════════════════════════════════
>
> CUÁNDO USAR:
>   • Agua muy turbia (río crecido, lluvia reciente)
>   • No se puede filtrar o hervir directamente
>   • Antes de SODIS (agua debe ser clara)
>
> PROCEDIMIENTO BÁSICO:
>
> 1. Llenar recipiente con agua turbia
> 2. Dejar en reposo SIN mover
> 3. Esperar:
>    • Agua poco turbia: 30 minutos
>    • Agua muy turbia: 2-4 horas
>    • Agua con mucho lodo: 6-12 horas
>
>       ANTES              DESPUÉS
>    ┌──────────┐      ┌──────────┐
>    │░░░░░░░░░░│      │          │ ← Agua clara
>    │░░░░░░░░░░│      │~~~~~~~~~~│
>    │░░░░░░░░░░│  →   │~~~~~~~~~~│
>    │░░░░░░░░░░│      │▓▓▓▓▓▓▓▓▓▓│ ← Sedimento
>    └──────────┘      └──────────┘
>
> 4. Extraer el agua clara de arriba
>    • Usar manguera/tubo como sifón
>    • O inclinar CUIDADOSAMENTE
>
> 5. LUEGO: Filtrar y/o hervir
>
> ACELERADOR NATURAL:
>   • Añadir jugo de cactus (tuna) machacado
>   • O semillas de moringa machacadas
>   • Revolver y dejar sedimentar
>   → Aglutina partículas, sedimenta más rápido
>
> ═══════════════════════════════════════════════════════════
> ````

## 🔄 COMBINACIÓN DE MÉTODOS

> [!success]- **EL PROCESO IDEAL**
>
> ````text
> PROCESO COMPLETO DE POTABILIZACIÓN:
> ═══════════════════════════════════════════════════════════
>
>      AGUA CRUDA (río, pozo, etc.)
>               │
>               ▼
>     ┌─────────────────────┐
>     │   1. SEDIMENTAR     │  Si el agua está turbia
>     │   (2-6 horas)       │
>     └──────────┬──────────┘
>                │
>                ▼
>     ┌─────────────────────┐
>     │   2. FILTRAR        │  Con tela, arena, o carbón
>     │   (mejora claridad) │
>     └──────────┬──────────┘
>                │
>                ▼
>     ┌─────────────────────┐
>     │   3. DESINFECTAR    │  Hervir (mejor opción)
>     │   ────────────────  │  O SODIS, O químico
>     │   Hervir: X min     │
>     │   SODIS: 6+ horas   │
>     │   Cloro: 30 min     │
>     └──────────┬──────────┘
>                │
>                ▼
>     ┌─────────────────────┐
>     │   4. ALMACENAR      │  Recipiente limpio tapado
>     │   (máx 24-48 horas) │  No contaminar
>     └─────────────────────┘
>                │
>                ▼
>          AGUA SEGURA
>
> ═══════════════════════════════════════════════════════════
> ````

## ❌ MÉTODOS QUE NO FUNCIONAN

> [!warning]- 🧠 PARA CUANDO HAY QUE DECIDIR CON POCA AGUA
> 
> **SI ESTÁS DURO, CON SED Y CON AGUA SOSPECHOSA:**
> 
> ```
> > ┌─────────────────────────────────────────────────────────────┐
> > │     MORIR DE SED ES PEOR QUE MORIR DE ENFERMEDAD           │
> > │     (en el corto plazo)                                    │
> > └─────────────────────────────────────────────────────────────┘
> > 
> > JERARQUÍA DE DECISIÓN:
> > 
> > 1. ¿Agua clara de fuente conocida? → Tratar y beber normal
> > 
> > 2. ¿Agua turbia de río/pozo? → Filtrar + hervir bien
> > 
> > 3. ¿Agua que huele raro pero no está pútrida?
> >    → Hervir 2x tiempo normal, beber si no hay opción
> > 
> > 4. ¿Solo agua con partículas pero no huele mal?
> >    → Filtrar 3x con tela + hervir
> > 
> > 5. ¿Agua con olor químicos/fábrica?
> >    → Buscar otra fuente aunque sea más lejos
> >    → Si no hay otra → filtrar + hervir, beber poco
> > 
> > 6. ¿Agua radiactiva visible (ceniza, color raro)?
> >    → Último recurso: filtrar + hervir
> >    → Beber lo mínimo para no morir de sed
> >    → Buscar otra fuente inmediatamente
> > ════════════════════════════════════════════════════════════════
> ```
> 
> **CUANDO HAY QUE DECIDIR RÁPIDO:**
> 
> ```
> > PREGUNTA CLAVE: ¿Viviré más si bebo esto o si no bebo?
> > 
> > SI la respuesta es "si bebo" → BEBE
> > → Trata como puedas
> > → Reduce cantidad si es sospechoso
> > → Busca mejor opción después
> > 
> > SI la respuesta es "si no bebo" → SIGUE BUSCANDO
> > → 8 horas sin agua = desorientación
> > → 24 horas sin agua = riesgo de muerte
> > → Muerte por sed = más rápido que muerte por enfermedad
> > → Pero enfermedad por agua contaminada = suffering
> > 
> > REGLA: Mejor beber agua imperfecta tratada
> >        que morir de sed sin beber nada.
> ```

> [!fail]- **MITOS PELIGROSOS**
>
> **Mito**	**Realidad**
> **"El agua corriente es limpia"**	Los patógenos viven en agua corriente
> **"El agua fría de montaña es segura"**	Puede tener Giardia y otras parasitosis
> **"Hervir 1 segundo basta"**	En altura se necesitan varios minutos
> **"El alcohol desinfecta el agua"**	No funciona y te deshidrata
> **"Las pastillas de cloro son inmediatas"**	Necesitan 30 minutos mínimo
> **"Filtrar con tela es suficiente"**	Solo quita partículas, no patógenos
> **"El agua de coco no necesita tratamiento"**	Correcto, pero solo el agua interior del coco verde

> [!danger]- ☠️ SEÑALES DE FRACASO POST-TRATAMIENTO
> 
> **EL AGUA TRATADA PUEDE VOLVERSE A CONTAMINAR:**
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > CONTROL DE DETERIORO DE AGUA ALMACENADA
> > ════════════════════════════════════════════════════════════════
> > 
> > AGUA TRATADA PERO... ¿CUÁNDO DESCARTAR?
> > 
> > Problema              Señal                Acción
> > ─────────────────────────────────────────────────────────────────
> > Tiempo excedido       >24h sin refrigerate  → Hervir de nuevo o descartar
> > Recontaminación       Tapa suelta/abierta   → Hervir de nuevo
> > Cambio de color       Se puso verde/turbia  → DESCARTAR
> > Olor raro             Empezó a oler mal     → DESCARTAR
> > Partículas nuevas     Aparece sedimento     → Hervir de nuevo
> > Contacto con manos    Alguien metió mano    → Hervir de nuevo
> > Envase dañado         Grieta, óxido         → Trasvasar si es posible
> > ════════════════════════════════════════════════════════════════
> ```
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > REGISTRO DE AGUA TRATADA - MONITOREO
> > ════════════════════════════════════════════════════════════════
> > 
> > FECHA/HORA      MÉTODO       CANTIDAD    ESTADO      DESCARTAR
> > ─────────────────────────────────────────────────────────────────
> > __/__/__:__     _______      ___ L       □OK □Malo   □Sí  □No
> > __/__/__:__     _______      ___ L       □OK □Malo   □Sí  □No
> > __/__/__:__     _______      ___ L       □OK □Malo   □Sí  □No
> > __/__/__:__     _______      ___ L       □OK □Malo   □Sí  □No
> > __/__/__:__     _______      ___ L       □OK □Malo   □Sí  □No
> > 
> > MÁXIMO 24 HORAS DESPUÉS DE TRATAR: Beber o re-tratar
> > MÁXIMO 48 HORAS: Hervir de nuevo antes de beber
> > ════════════════════════════════════════════════════════════════
> ```

> [!example]- 📋 REGISTRO DE POTABILIZACIÓN — COPIA Y USA
> 
> Copia esto en tu cuaderno de campo. Actualiza cada vez que trates agua.
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > REGISTRO DE POTABILIZACIÓN - NPE-KIR-01.1
> > ════════════════════════════════════════════════════════════════
> > 
> > FECHA/HORA     FUENTE         MÉTODO      TIEMPO    ESTADO    QUIÉN
> > ─────────────────────────────────────────────────────────────────
> > __/__/__:__    __________     _______     ___ min    □OK □Malo  _____
> > __/__/__:__    __________     _______     ___ min    □OK □Malo  _____
> > __/__/__:__    __________    _______     ___ min    □OK □Malo  _____
> > __/__/__:__    __________     _______     ___ min    □OK □Malo  _____
> > __/__/__:__    __________     _______     ___ min    □OK □Malo  _____
> > __/__/__:__    __________     _______     ___ min    □OK □Malo  _____
> > 
> > MÉTODOS: H=hervido, S=SODIS, C=cloro, Y=yodo, F=filtrado+hervido
> > ESTADO: OK = tratable, Malo = recontaminado o fallido
> > ════════════════════════════════════════════════════════════════
> ```
> 
> ```
> > ════════════════════════════════════════════════════════════════
> > HOJA DE CÁLCULO RÁPIDO DE AGUA
> > ════════════════════════════════════════════════════════════════
> > 
> > PERSONAS EN GRUPO: _______
> > AGUA DISPONIBLE: _______ litros
> > 
> > NECESIDAD MÍNIMA: _______ L/persona/día × _______ personas
> >                 = _______ L/día mínimo
> > 
> > DÍAS QUE ALCANZA: _______ L ÷ _______ L/día = _______ días
> > 
> > DÍA PARA REABASTECER: __/__ (antes de que se acabe)
> > ════════════════════════════════════════════════════════════════
> ```

## 📋 CHECKLIST DE POTABILIZACIÓN

> [!info]-
>
> ````text
> CHECKLIST - ANTES DE BEBER:
> ═══════════════════════════════════════════════════════════
>
> □ ¿El agua está clara?
>   ☐ Sí → Continuar
>   ☐ No → Sedimentar y/o filtrar primero
>
> □ ¿Qué método de desinfección usaré?
>   ☐ Hervido (tengo fuego y recipiente)
>   ☐ SODIS (tengo sol y botella transparente)
>   ☐ Cloro/Yodo (tengo químicos)
>
> □ ¿Apliqué el tiempo correcto?
>   ☐ Hervido: ____ minutos según altitud
>   ☐ SODIS: 6+ horas de sol directo
>   ☐ Químico: 30+ minutos
>
> □ ¿El recipiente de almacenamiento está limpio?
>   ☐ Sí → Almacenar
>   ☐ No → Lavar o usar otro
>
> □ ¿Cuándo fue tratada?
>   ☐ Menos de 24 horas → OK
>   ☐ Más de 24 horas → Tratar nuevamente
>
> ═══════════════════════════════════════════════════════════
> ````

## 🔗 Navegación

**⬅️ Anterior NTA**	**🏠 Documento Padre**	**➡️ Siguiente NPE**
[[NTA-KIR-01.2 Fuentes de Agua en Ecuador por Bioma]]	[[KIR-01 Agua Segura en las Primeras 72 Horas]]	[[NPE-KIR-01.2 Recolección de Agua de Lluvia]]

> [!info]-
>
> ````text
> ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> NPE-KIR-01.1 | Métodos de Potabilización | Proyecto Cassandra
> Hervir es rey. SODIS es reina. Filtrar es preparación.
> ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> ````