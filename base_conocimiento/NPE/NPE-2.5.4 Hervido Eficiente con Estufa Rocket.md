---
id: NPE-2.5.4
titulo: Hervido Eficiente con Estufa Rocket
subtitulo: Potabilización por calor con mínimo combustible
tipo: Nota de Procedimiento Especializado
capitulo: "2"
seccion: "2.5"
version: 1.0-Piedra_Rosetta
estado: Pendiente
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-01-27
prioridad: CRÍTICA
nivel_criticidad: VITAL
complejidad: Básico
dificultad: Baja
nivel_riesgo: Medio
categorias:
  - Potabilización
  - Hervido
  - Eficiencia Energética
  - Estufa Rocket
tags:
  - piedra-rosetta
  - hervido
  - estufa-rocket
  - potabilizacion
  - eficiencia
  - combustible
alias:
  - Efficient Boiling
  - Hervido Eficiente
  - Rocket Stove Boiling
conexiones:
  padre:
    - "[[PC-2.5]]"
  hermanas:
    - "[[NPE-2.5.1]]"
    - "[[NPE-2.5.2]]"
    - "[[NPE-2.5.3]]"
    - "[[NPE-2.5.5]]"
    - "[[NPE-2.5.6]]"
    - "[[NPE-2.5.7]]"
  hijas: []
protocolo_padre: "[[PC-2.5]]"
prerequisitos: []
conceptos_relacionados:
  - "[[NPE-12.2.1]]"
  - "[[NTR-KIR-01.1]]"
usado_en:
  - "[[PC-2.5]]"
  - "[[KIR-01]]"
advertencia: |
  El hervido es el método MÁS SEGURO de potabilización.
  A mayor altitud, el agua hierve a menor temperatura - aumentar
  tiempo de ebullición. Ver NTR-KIR-01.1 para tiempos por altitud.
contexto_aplicacion: |
  Integración del hervido de agua con estufas de alta eficiencia
  para minimizar consumo de combustible. Incluye tiempos correctos
  de ebullición, consideraciones de altitud, y técnicas para
  maximizar eficiencia térmica.
ambito_geografico:
  zona_primaria: Ecuador
  zonas_aplicacion:
    - Sierra ecuatoriana (ajustar por altitud)
    - Costa ecuatoriana
    - Amazonía ecuatoriana
clima_optimo: {}
requerimientos:
  tiempo_total: ""
  tiempo_estimado: 15-30 minutos por lote
  personas_requeridas: 1
  materiales_criticos:
    - Combustible (leña, biomasa)
    - Recipiente resistente al calor
    - Estufa rocket (o fogón eficiente)
  herramientas: []
  conocimientos_previos: []
relevancia_supervivencia:
  justificacion: |
    El hervido es el único método que mata TODOS los patógenos
    con certeza. Combinado con estufa eficiente, el consumo de
    leña se reduce 60-70%.
  valor_estrategico:
    - Máxima seguridad
    - Mínimo combustible
    - Sin químicos ni equipos especiales
    - Funciona con cualquier agua
  vida_util: Permanente (conocimiento)
riesgos_principales:
  - Quemaduras
  - Hervido insuficiente
  - Recontaminación al enfriar
  - Consumo excesivo de combustible
bibliografia:
  - CDC - Making Water Safe
  - Rocket Stove Design Guide
fuentes_tradicionales: ""
bibliografia_detectada:
---

# 🔥 NPE-2.5.4: HERVIDO EFICIENTE DEL AGUA CON ESTUFA ROCKET

## El Fuego Disciplinado — Cuando Cada Rama Cuenta

> [!quote]- 📜 VOZ DEL PRACTICANTE
>
> *"Mi abuela hervía todo. 'Si hierve, no mata', decía. Nunca supo de bacterias ni virus, pero sabía que el fuego purifica. Lo que ella no tenía era una estufa Rocket — si la hubiera tenido, habría ahorrado la mitad de la leña que cargó en su espalda durante 80 años. Esta tecnología es simple, antigua en su principio, pero refinada por la ciencia. Es lo mejor de los dos mundos."*
>
> — Adaptado de testimonios de implementación de estufas mejoradas, Chimborazo, Ecuador

> [!summary]- 📑 Contenido de Esta Nota
>
> ```toc
> min_depth: 1
> max_depth: 3
> ```

> [!example]- 🖼️ IMAGEN 1
>
> ![](Pasted%20image%2020260107114154.png)

## 📌 RESUMEN RÁPIDO
> [!info]- ⚡ EN 30 SEGUNDOS
>
> **¿Qué es?** Desinfección del agua mediante calor (ebullición), usando una estufa de combustión eficiente tipo "Rocket" que ahorra 50-75% de leña.
>
> **¿Para qué?** Producir agua 100% libre de TODOS los patógenos biológicos (bacterias, virus, parásitos, esporas) — el método MÁS CONFIABLE que existe.
>
> **¿Cuánto toma?** - Hervir 5 litros: 10-20 minutos - Tiempo de ebullición requerido: **1-3 minutos** (ver altitud) - Enfriamiento: 30-60 minutos
>
> **¿Qué necesito?** - Estufa/fogón (Rocket = más eficiente) - Olla o recipiente resistente al fuego - Combustible (leña seca, ramas, biomasa) - Tapa para la olla (acelera proceso)

## 🧬 CIENCIA DEL HERVIDO
> [!abstract]- 🔬 POR QUÉ EL CALOR MATA PATÓGENOS (Expandir)
>
> ### MECANISMO DE ACCIÓN
>
> El calor destruye microorganismos mediante:
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗ ║ MECANISMOS DE MUERTE TÉRMICA ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ ┌─────────────────────────────────────────────────────────────────────┐ ║ ║ │ │ ║ ║ │ 🔥 CALOR APLICADO AL AGUA │ ║ ║ │ │ │ ║ ║ │ ▼ │ ║ ║ │ ┌──────────────────────────────────────────────────────────┐ │ ║ ║ │ │ │ │ ║ ║ │ │ 1. DESNATURALIZACIÓN DE PROTEÍNAS │ │ ║ ║ │ │ • Enzimas pierden su forma │ │ ║ ║ │ │ • Metabolismo celular se detiene │ │ ║ ║ │ │ • Célula no puede funcionar │ │ ║ ║ │ │ │ │ ║ ║ │ │ 2. RUPTURA DE MEMBRANAS CELULARES │ │ ║ ║ │ │ • Lípidos de membrana se desorganizan │ │ ║ ║ │ │ • Contenido celular se escapa │ │ ║ ║ │ │ • Célula "explota" o se desintegra │ │ ║ ║ │ │ │ │ ║ ║ │ │ 3. DAÑO AL ADN/ARN │ │ ║ ║ │ │ • Material genético se fragmenta │ │ ║ ║ │ │ • No puede replicarse │ │ ║ ║ │ │ • Muerte permanente │ │ ║ ║ │ │ │ │ ║ ║ │ └──────────────────────────────────────────────────────────┘ │ ║ ║ │ │ │ ║ ║ │ ▼ │ ║ ║ │ 💀 MUERTE MICROBIANA │ ║ ║ │ (Irreversible) │ ║ ║ │ │ ║ ║ └─────────────────────────────────────────────────────────────────────┘ ║ ║ ║ ╚══════════════════════════════════════════════════════════════════════════════╝
> ```
>
> ### TEMPERATURAS LETALES PARA PATÓGENOS
>
> **REVELACIÓN CRÍTICA:** No necesitas llegar a ebullición (100°C) para matar patógenos. La mayoría mueren a temperaturas mucho más bajas:
>
> **Patógeno**	**Temperatura Letal**	**Tiempo a esa Temp.**	**Notas**
> **E. coli**	60°C	5 minutos	Bacteria común de contaminación fecal
> **Vibrio cholerae** (Cólera)	55°C	10 minutos	Muy sensible al calor
> **Salmonella**	60°C	5 minutos	Causa tifoidea
> **Shigella**	60°C	5 minutos	Causa disentería
> **Hepatitis A** (virus)	85°C	1 minuto	Virus más resistente
> **Rotavirus**	60°C	30 minutos	Causa diarrea severa
> **Giardia** (quistes)	55°C	10 minutos	Parásito común
> **Cryptosporidium**	65°C	2 minutos	El más resistente a químicos
> **Huevos de helmintos**	55°C	10 minutos	Parásitos intestinales
> **Esporas bacterianas**	100°C	10+ minutos	Las más resistentes
>
> ```text
> ESCALA DE RESISTENCIA AL CALOR:
>
> Temp.
> 100°C ┤████████████████████████████████████ ← Ebullición nivel mar
>       │                                      Esporas mueren aquí
>  90°C ┤███████████████████████████████ ← Ebullición a 2800m (Quito)
>       │                                  
>  85°C ┤██████████████████████████ ← Virus mueren aquí
>       │                            (Hepatitis A)
>  70°C ┤█████████████████████ ← Pasteurización
>       │                       
>  65°C ┤████████████████ ← Cryptosporidium muere
>       │                   (el más resistente a químicos)
>  60°C ┤████████████ ← Mayoría de bacterias mueren
>       │               (E. coli, Salmonella, Shigella)
>  55°C ┤████████ ← Giardia, Cólera mueren
>       │
>  40°C ┤████ ← Zona de peligro (bacterias se multiplican)
>       │
>  20°C ┤█ ← Temperatura ambiente
>       └────────────────────────────────────────────────
>
> CONCLUSIÓN: Si el agua HIERVE (hace burbujas),
> está garantizado que TODOS los patógenos murieron.
> ```
>
> ### ¿POR QUÉ ENTONCES HERVIMOS HASTA EBULLICIÓN?
> ```
> ┌─────────────────────────────────────────────────────────────────────────┐ │ │ │ LA EBULLICIÓN (BURBUJAS) ES UN INDICADOR VISUAL CONFIABLE │ │ │ │ • No necesitas termómetro │ │ • Es imposible confundirse: ¿hay burbujas grandes? → está listo │ │ • Garantiza que TODO el volumen alcanzó temperatura letal │ │ • Margen de seguridad amplio │ │ │ │ Si pudieras medir temperatura exacta, 70°C por 5 minutos bastaría. │ │ Pero en la práctica, "hervir hasta ver burbujas" es el método │ │ más seguro y simple que existe. │ │ │ └─────────────────────────────────────────────────────────────────────────┘
> ```

> [!example]- 🖼️ IMAGEN 2: Fases de la Ebullición
>
> ![](Pasted%20image%2020260107115015.png)

## 🏔️ CONSIDERACIÓN ESPECIAL: ALTITUD EN ECUADOR
> [!danger]- ⚠️ PUNTO DE EBULLICIÓN SEGÚN ALTITUD — CRÍTICO PARA ECUADOR (Expandir)
>
> ### EL PROBLEMA DE LA ALTITUD
>
> A mayor altitud, la presión atmosférica es menor, y el agua hierve a temperatura más baja.
>
> ```text
> RELACIÓN ALTITUD - PUNTO DE EBULLICIÓN:
>
> Altitud    Presión    Punto de      Diferencia
> (msnm)     (mbar)     Ebullición    vs nivel mar
> ─────────────────────────────────────────────────
> 0          1013       100.0°C       0°C
> 500        955        98.3°C        -1.7°C
> 1000       899        96.7°C        -3.3°C
> 1500       846        95.0°C        -5.0°C
> 2000       795        93.3°C        -6.7°C
> 2500       747        91.7°C        -8.3°C
> 2800       720        90.6°C        -9.4°C  ← QUITO
> 3000       701        90.0°C        -10.0°C
> 3500       658        88.3°C        -11.7°C
> 4000       617        87.3°C        -12.7°C ← PÁRAMO
> 4500       578        85.0°C        -15.0°C
> 5000       541        83.3°C        -16.7°C ← VOLCANES
> ```
>
> ### CIUDADES DE ECUADOR Y SU PUNTO DE EBULLICIÓN
>
> **Ciudad**	**Altitud**	**Punto Ebullición**	**Tiempo de hervido recomendado**
> **Guayaquil**	4 m	100.0°C	1 minuto
> **Machala**	6 m	100.0°C	1 minuto
> **Esmeraldas**	15 m	100.0°C	1 minuto
> **Manta**	6 m	100.0°C	1 minuto
> **Santo Domingo**	625 m	98.0°C	1 minuto
> **Loja**	2060 m	93.1°C	1-2 minutos
> **Cuenca**	2550 m	91.5°C	2 minutos
> **Ambato**	2577 m	91.4°C	2 minutos
> **Riobamba**	2754 m	90.8°C	2-3 minutos
> **Quito**	**2850 m**	**90.5°C**	**3 minutos**
> **Ibarra**	2225 m	92.5°C	2 minutos
> **Tulcán**	2980 m	90.0°C	3 minutos
> **Páramos**	3500-4000 m	87-88°C	3-5 minutos
> **Refugios volcanes**	4500-5000 m	83-85°C	5+ minutos
>
> ### ¿ES SEGURO HERVIR A 90°C EN VEZ DE 100°C?
> ```
> ┌─────────────────────────────────────────────────────────────────────────┐ │ │ │ ✅ SÍ, ES COMPLETAMENTE SEGURO │ │ │ │ Recordar la tabla de temperaturas letales: │ │ • Mayoría de patógenos mueren a 55-65°C │ │ • Hasta los más resistentes (Hepatitis A) mueren a 85°C │ │ │ │ A 90°C (ebullición en Quito): │ │ • Todos los patógenos están MUY por encima de su límite letal │ │ • El agua que HIERVE en Quito es tan segura como la de Guayaquil │ │ │ │ REGLA PRÁCTICA: │ │ ┌───────────────────────────────────────────────────────────────────┐ │ │ │ │ │ │ │ Si ves BURBUJAS GRANDES y CONTINUAS = Agua segura │ │ │ │ (sin importar la altitud) │ │ │ │ │ │ │ └───────────────────────────────────────────────────────────────────┘ │ │ │ │ Solo en altitudes EXTREMAS (>4500m), considera hervir más tiempo │ │ (3-5 minutos) como precaución adicional. │ │ │ └─────────────────────────────────────────────────────────────────────────┘
> ```
>
> ### DIAGRAMA: EBULLICIÓN A DIFERENTES ALTITUDES
> ```text
> ASPECTO VISUAL DE LA EBULLICIÓN:
>
> NIVEL DEL MAR (100°C):        QUITO 2850m (90°C):        PÁRAMO 4000m (87°C):
>
>      ☁️☁️☁️                       ☁️☁️                         ☁️
>     ╱     ╲                      ╱   ╲                       ╱  ╲
>    ╱       ╲                    ╱     ╲                     ╱    ╲
> ┌───────────┐               ┌───────────┐               ┌───────────┐
> │ ○ ○ ○ ○ ○ │               │ ○ ○ ○ ○   │               │ ○ ○ ○     │
> │○ ○ ○ ○ ○ ○│               │ ○ ○ ○ ○ ○ │               │ ○ ○ ○ ○   │
> │ ○ ○ ○ ○ ○ │               │○ ○ ○ ○ ○  │               │ ○ ○ ○     │
> └─────┬─────┘               └─────┬─────┘               └─────┬─────┘
>       │                           │                           │
>     🔥🔥🔥                       🔥🔥🔥                       🔥🔥🔥
>
> Burbujas muy              Burbujas grandes           Burbujas moderadas
> vigorosas                 pero menos vapor           menos vigorosas
> Mucho vapor               igual de efectivo          igual de seguro
>
> En todos los casos: Si hay burbujas continuas = Agua SEGURA ✓
> ```

> [!example]- 🖼️ IMAGEN 3: Tabla de Altitud y Tiempo de Hervido
>
> **Ubicación:** Sección "Consideración Especial: Altitud en Ecuador" ![](Pasted%20image%2020260107115154.png)

## ⚠️ ANTES DE EMPEZAR
### Advertencias Críticas
> [!danger]- 🔴 LEE ESTO PRIMERO — RIESGOS DEL HERVIDO
>
> **🔥 RIESGOS DE SEGURIDAD:**
>
> **Riesgo**	**Prevención**
> **Quemaduras por agua hirviente**	Usar agarraderas, no llenar ollas hasta el borde, mover con cuidado
> **Quemaduras por fuego**	Mantener niños alejados, cabello recogido, ropa ajustada
> **Inhalación de humo**	Ventilar área, usar estufa eficiente (Rocket), cocinar al aire libre si es posible
> **Incendio**	Área despejada, nunca dejar fuego sin supervisión, tener agua/arena cerca
> **Volcamiento de olla**	Base estable, olla centrada, no sobrecargar
>
> **⚠️ LIMITACIONES DEL HERVIDO:**
>
> -   ❌ **NO elimina contaminantes químicos** (pesticidas, metales, petróleo)
> -   ❌ **NO mejora agua con mal sabor** (puede concentrar minerales)
> -   ❌ **NO es práctico para grandes volúmenes** (consume mucho combustible)
> -   ❌ **Requiere combustible** que puede ser escaso en emergencias
>
> **🔴 SI SOSPECHAS CONTAMINACIÓN QUÍMICA:**
>
> El hervido NO sirve → Usar [[NPE-2.5.6 Destilación Solar]] o [[NPE-2.5.7 Carbón Activado]]

### Prerrequisitos
> [!warning]- ✅ VERIFICA QUE TIENES (Expandir)
>
> ### 📦 MATERIALES ESENCIALES
>
> **Recipiente para hervir:** - [ ] Olla, tetera o recipiente metálico resistente al fuego - [ ] Capacidad recomendada: 5-10 litros - [ ] Con tapa (acelera hervido, ahorra combustible) - [ ] Sin daños, fugas o corrosión severa
>
> **Combustible:** - [ ] Leña seca (humedad <20%) - [ ] Ramas de 2-5 cm de diámetro (para estufa Rocket) - [ ] Cantidad estimada: 0.5-1 kg por cada 5 litros - [ ] Material para encender (astillas, papel, yesca)
>
> **Estufa/Fogón:** - [ ] Estufa Rocket (ideal — ver construcción abajo) - [ ] O fogón de tres piedras (menos eficiente) - [ ] O cocina de gas si disponible
>
> **Agua a tratar:** - [ ] Pre-filtrada si está muy turbia (reduce sedimentos) - [ ] Evaluada para descartar contaminación química
>
> **Seguridad:** - [ ] Agarraderas o trapos gruesos - [ ] Área despejada de materiales inflamables - [ ] Agua o arena cerca para emergencias - [ ] Supervisión de niños
>
> ### 🔥 PRUEBA RÁPIDA DE HUMEDAD DE LEÑA
> ```text
> MÉTODO 1: Golpe entre dos trozos
>
> Golpear dos trozos de leña entre sí:
>
> ┌─────┐   ┌─────┐
> │░░░░░│ ← │░░░░░│
> │░░░░░│   │░░░░░│
> └─────┘   └─────┘
>     💥
>
> ✅ Sonido SECO y AGUDO ("clack") = Leña seca, APTA
> ❌ Sonido SORDO y APAGADO ("thud") = Leña húmeda, secar más
>
>
> MÉTODO 2: Visual
>
> ✅ Corteza se desprende fácil = Seca
> ✅ Grietas en los extremos = Seca
> ✅ Color gris claro = Seca
>
> ❌ Corteza pegada firme = Húmeda
> ❌ Sin grietas = Húmeda
> ❌ Color oscuro, pesada = Húmeda
> ```

### 🔄 Alternativas por Nivel de Recursos
> [!abstract]- 📊 MATRIZ DE ALTERNATIVAS ALFA/BETA/GAMMA (Expandir)
>
> **Elemento**	**🔵 Alfa (Ideal)**	**🟡 Beta (Limitado)**	**🔴 Gamma (Primitivo)**
> **Estufa**	Estufa Rocket de metal/ladrillo permanente	Estufa Rocket de latas improvisada	Fogón de tres piedras
> **Olla**	Olla de acero inoxidable con tapa	Olla de aluminio con tapa	Lata grande, recipiente de barro
> **Combustible**	Leña seca almacenada, cortada	Ramas secas recolectadas	Cualquier biomasa seca (tallos, hojas)
> **Encendido**	Fósforos/encendedor + yesca	Fósforos + papel	Fricción, lupa, pedernal
> **Medición tiempo**	Reloj/cronómetro	Contar lentamente	Canción/oración de duración conocida
> **Almacenamiento**	Termos, recipientes con tapa hermética	Ollas tapadas	Calabazas, tinajas cubiertas
> **Indicador ebullición**	Termómetro digital	Observación de burbujas	Observación de vapor y sonido

## 🏗️ CONSTRUCCIÓN DE ESTUFA ROCKET
> [!info]- 💡 ¿POR QUÉ ESTUFA ROCKET?
>
> La estufa Rocket (inventada por Dr. Larry Winiarski, 1980s) es una de las tecnologías más importantes para supervivencia porque:
>
> -   **Ahorra 50-75% de leña** comparado con fogón abierto
> -   **Produce menos humo** (combustión más completa)
> -   **Hierve agua más rápido** (concentra el calor)
> -   **Puede construirse con materiales locales**
> -   **Dura años** si se construye bien

> [!abstract]- 📐 PRINCIPIOS DE DISEÑO DE LA ESTUFA ROCKET (Expandir)
>
> ### CÓMO FUNCIONA
> ```text
> COMPARACIÓN: FOGÓN ABIERTO vs ESTUFA ROCKET
>
> FOGÓN ABIERTO (Ineficiente):
>
>                Olla
>              ┌─────┐
>              │     │
>        ~~~~~~│~~~~~│~~~~~~  ← Mucho calor se escapa
>       ~~~~~~~│~~~~~│~~~~~~~   a los lados
>      ~~~~~~~~└─────┘~~~~~~~~
>     ~~~~~~~~~~╲ ╱~~~~~~~~~~
>    ~~~~~~~~~~~~🔥~~~~~~~~~~~~
>   ~~~~~~~~~~~~~~│~~~~~~~~~~~~~~
>              ═══╧═══
>              Piedras
>
> Problemas:
> • Calor se dispersa en todas direcciones
> • Combustión incompleta = humo
> • Necesita mucha leña
> • Difícil controlar
>
>
> ESTUFA ROCKET (Eficiente):
>
>                Olla
>              ┌─────┐
>              │░░░░░│  ← Olla asienta directamente
>          ════╧═════╧════    sobre la cámara
>          ║             ║
>          ║    CALOR    ║  ← Calor concentrado
>          ║      ↑      ║    sube directo a olla
>          ║      ║      ║
>          ║    ──╫──    ║  ← Cámara de combustión
>          ║   🔥 ║ 🔥   ║    aislada
>          ║      ║      ║
>     ═════╬══════╬══════╣
>     ░░░░░║  AIR →      ║  ← Entrada de aire
>          ╚═════════════╝    por abajo
>     ↑
>     Entrada
>     de leña
>
> Ventajas:
> • Calor dirigido hacia arriba
> • Combustión completa = poco humo
> • Efecto chimenea acelera aire
> • Usa 50-75% menos leña
> ```
>
> ### LOS 4 PRINCIPIOS CLAVE
> ```mermaid
> flowchart TB
> subgraph P1["1️⃣ AISLAMIENTO"]
>     A1["Cámara de combustión<br>rodeada de material<br>aislante (ceniza, arena,<br>piedra pómez)"]
> end
>
> subgraph P2["2️⃣ CHIMENEA INTERNA"]
>     A2["Tubo vertical<br>crea efecto de tiro<br>(el aire caliente sube<br>jalando aire fresco)"]
> end
>
> subgraph P3["3️⃣ COMBUSTIÓN COMPLETA"]
>     A3["Fuego en espacio<br>cerrado + flujo de aire<br>= quema todo el humo<br>= más calor, menos humo"]
> end
>
> subgraph P4["4️⃣ TRANSFERENCIA DIRECTA"]
>     A4["Olla en contacto<br>directo con gases calientes<br>= máxima eficiencia<br>de calentamiento"]
> end
>
> P1 --> RESULT
> P2 --> RESULT
> P3 --> RESULT
> P4 --> RESULT
>
> RESULT["🔥 ESTUFA ROCKET<br>EFICIENTE"]
>
> style RESULT fill:#90EE90
> ```
>
> ### DIMENSIONES CRÍTICAS
> ```text
> PROPORCIONES IDEALES:
>
> Vista lateral (corte):
>
>                    ← D →
>                ┌─────────┐
>                │         │    Abertura superior
>                │    ↑    │    = Diámetro D
>                │    │    │
>                │    │    │    Altura de chimenea
>                │    H    │    = 2-3 × D
>                │    │    │
>                │    │    │
>                │    ↓    │
>          ══════╧════════╧═══════
>          ║                     ║
>     ← D →║                     ║
>          ╠═════════════════════╣
>          ║       ← L →         ║    Largo del túnel
>          ╚═════════════════════╝    = 2-3 × D
>                    ↑
>                Entrada de
>                combustible
>
> PARA ESTUFA DOMÉSTICA BÁSICA:
>
> D (diámetro/ancho) = 10-15 cm
> H (altura chimenea) = 25-40 cm
> L (largo túnel) = 25-35 cm
>
> Regla simple: Todos los tubos/espacios
> deben tener aproximadamente el mismo
> diámetro para flujo de aire óptimo.
> ```

> [!example]- 🖼️ IMAGEN 4: Comparación Fogón Abierto vs Estufa Rocket
>
> ![](Pasted%20image%2020260107114306.png)

## 🏗️ CONSTRUCCIÓN DE ESTUFA ROCKET — TRES VERSIONES
### Versión ALFA: Estufa Rocket de Ladrillo/Bloque (Permanente)
> [!note]- ⏱️ Tiempo de construcción: 4-8 horas | Durabilidad: 5-10 años
>
> [!abstract]- 📐 CONSTRUCCIÓN DETALLADA — ESTUFA ROCKET DE LADRILLO (Expandir)
>
> ### MATERIALES NECESARIOS
>
> **Material**	**Cantidad**	**Alternativas**	**Notas**
> **Ladrillos o bloques**	20-30 unidades	Adobes, piedras planas	Refractarios si es posible
> **Barro/mortero de arcilla**	5-10 kg	Cemento (menos ideal)	Arcilla + arena + agua
> **Lata grande o tubo metálico**	1 (Ø15-20cm, 40cm largo)	Tubo de estufa, bidón cortado	Para chimenea interna
> **Material aislante**	10-15 litros	Ceniza, arena, piedra pómez, vermiculita	Relleno entre paredes
> **Plancha metálica**	1 (30×30cm aprox)	Lata aplanada, tapa de bidón	Para superficie superior
> **Parrilla/soporte**	1	Varillas de hierro, malla metálica	Para apoyar leña en túnel
>
> ### HERRAMIENTAS
>
> -   [ ]  Pala o paleta para mezclar barro
> -   [ ]  Balde para agua
> -   [ ]  Nivel o plomada improvisada (piedra en cuerda)
> -   [ ]  Cinta métrica o vara marcada
> -   [ ]  Guantes de trabajo
>
> ### DIAGRAMA DE CONSTRUCCIÓN
> ```text
> VISTA FRONTAL (CORTE):
>
>                Plancha metálica con
>                agujero para olla
>                ═══════╤═══════
>                ║      │      ║
>                ║  ┌───┴───┐  ║ ← Chimenea interna
>                ║  │       │  ║   (lata o tubo)
>                ║  │       │  ║
>    Aislante →  ║░░│       │░░║ ← Aislante
>    (ceniza)    ║░░│       │░░║   (ceniza, arena)
>                ║░░│       │░░║
>                ║░░│   ↑   │░░║ ← Gases calientes
>                ║░░│ FUEGO │░░║   suben
>                ║░░│   │   │░░║
>          ══════╬══╧═══════╧══╬══════
>          ║░░░░░│      ←      │░░░░░║
> Entrada →║░░░░░│   AIRE      │░░░░░║ ← Cámara de
> de leña  ║░░░░░│      →      │░░░░░║   combustión
>          ╚═════╧═════════════╧═════╝
>                    ↑
>                Parrilla para
>                sostener leña
>
>
> VISTA SUPERIOR:
>
>          ┌─────────────────────────┐
>          │░░░░░░░░░░░░░░░░░░░░░░░░░│ ← Ladrillos
>          │░░░┌─────────────┐░░░░░░░│   exteriores
>          │░░░│             │░░░░░░░│
>          │░░░│   AGUJERO   │░░░░░░░│ ← Donde va
>          │░░░│   PARA      │░░░░░░░│   la olla
>          │░░░│   OLLA      │░░░░░░░│
>          │░░░└─────────────┘░░░░░░░│
>          │░░░░░░░░░░░░░░░░░░░░░░░░░│
>     ═════╪═════════════════════════╡
>     ░░░░░│         TÚNEL           │ ← Entrada
>          └─────────────────────────┘   de combustible
>
>
> VISTA LATERAL (CORTE):
>
>                     Olla
>                   ┌─────┐
>               ════╧═════╧════ ← Plancha superior
>               ║░░░│   │░░░║
>               ║░░░│ ↑ │░░░║ ← Chimenea
>               ║░░░│ │ │░░░║   interna
>               ║░░░│ │ │░░░║
>               ║░░░└─┼─┘░░░║
>     Leña →    ║░░░──┼──░░░║ ← Cámara de
>     ══════════╬════─┼─════╣   combustión
>          →AIR→ ─────┴───── 
>               ╚═══════════╝
>                    ↑
>                Espacio para aire
>                debajo de la parrilla
> ```
>
> ### PROCEDIMIENTO PASO A PASO
>
> **PASO 1: Preparar la base (30 minutos)**
> ```text
> 1. Nivelar el terreno (área de 50×50 cm)
>
> 2. Colocar primera capa de ladrillos como base:
>
>    ┌─────┬─────┬─────┐
>    │█████│█████│█████│
>    ├─────┼─────┼─────┤
>    │█████│█████│█████│
>    ├─────┼─────┼─────┤
>    │█████│█████│█████│
>    └─────┴─────┴─────┘
>
>    Base sólida, nivelada
> ```
>
> **PASO 2: Construir el túnel de alimentación (45 minutos)**
> ```text
> 1. Sobre la base, dejar espacio para el túnel:
>
>    ┌─────┬─────┬─────┐
>    │█████│     │█████│ ← Ladrillos a los lados
>    │█████│ → → │█████│   dejando túnel abierto
>    │█████│TÚNEL│█████│
>    └─────┴─────┴─────┘
>          ↑
>     Entrada de
>     combustible
>
> 2. Colocar parrilla en el fondo del túnel:
>
>    ╔═════════════════╗
>    ║  ═══════════    ║ ← Varillas de metal
>    ║  ═══════════    ║   para sostener leña
>    ╚═════════════════╝   (aire pasa por debajo)
> ```
>
> **PASO 3: Construir la cámara de combustión (1 hora)**
> ```text
> 1. En la intersección del túnel, crear espacio vertical:
>
>    Vista superior:
>    ┌─────┬─────┬─────┐
>    │█████│     │█████│
>    │█████│ (●) │█████│ ← Espacio circular
>    │█████│     │█████│   para chimenea
>    ├─────┼     ┼─────┤
>    │█████│ → → │█████│
>    └─────┴─────┴─────┘
>
> 2. Subir paredes dejando espacio para chimenea:
>
>    Altura: 3-4 capas de ladrillo
>    Dejar espacio central de 15-20 cm de diámetro
> ```
>
> **PASO 4: Instalar la chimenea interna (30 minutos)**
> ```text
> 1. Insertar lata/tubo en el espacio vertical:
>
>          ┌───────┐
>          │ LATA  │ ← Lata de pintura, aceite,
>          │  o    │   o tubo metálico
>          │ TUBO  │
>          └───┬───┘
>              │
>        ══════╧══════
>        ║           ║ ← Descansa sobre
>        ║  CÁMARA   ║   la cámara de
>        ║           ║   combustión
>        ╚═══════════╝
>
> 2. Centrar y nivelar
>
> 3. Altura sobre cámara: 25-40 cm
> ```
>
> **PASO 5: Rellenar con aislante (30 minutos)**
> ```text
> 4. Llenar espacio entre chimenea y paredes:
>
>          ┌───────┐
>    ░░░░░░│       │░░░░░░
>    ░░░░░░│ TUBO  │░░░░░░ ← Ceniza, arena, o
>    ░░░░░░│       │░░░░░░   piedra pómez
>    ░░░░░░│       │░░░░░░
>    ░░░░░░└───────┘░░░░░░
>    ═══════════════════════
>
> 5. Compactar ligeramente
>
> 6. NO llenar el túnel de alimentación
> ```
>
> **PASO 6: Construir la superficie superior (45 minutos)**
> ```text
> 7. Colocar plancha metálica con agujero:
>
>    ┌─────────────────────────┐
>    │░░░░░░░░░░░░░░░░░░░░░░░░░│
>    │░░░░░┌───────────┐░░░░░░░│
>    │░░░░░│  AGUJERO  │░░░░░░░│ ← Agujero del tamaño
>    │░░░░░│  PARA     │░░░░░░░│   de la base de tu olla
>    │░░░░░│  OLLA     │░░░░░░░│
>    │░░░░░└───────────┘░░░░░░░│
>    │░░░░░░░░░░░░░░░░░░░░░░░░░│
>    └─────────────────────────┘
>
> 8. Sellar bordes con barro
>
> 9. Dejar secar 24-48 horas antes de usar
> ```
>
> **PASO 7: Curado inicial (IMPORTANTE)**
> ```
> ┌─────────────────────────────────────────────────────────────┐ │ │ │ ⚠️ CURAR LA ESTUFA ANTES DE USO COMPLETO │ │ │ │ Día 1: Fuego muy pequeño por 30 minutos │ │ (solo para secar, no para cocinar) │ │ │ │ Día 2: Fuego mediano por 1 hora │ │ │ │ Día 3: Fuego normal, lista para uso │ │ │ │ Esto previene grietas por secado demasiado rápido │ │ │ └─────────────────────────────────────────────────────────────┘
> ```

> [!example]- 🖼️ IMAGEN 5: Estufa Rocket Permanente con Metal (Nivel Alfa)
>
> ![](Pasted%20image%2020260107114746.png)

### Versión BETA: Estufa Rocket de Latas Recicladas (Portátil)
> [!note]- ⏱️ Tiempo de construcción: 1-2 horas | Durabilidad: 6-12 meses
>
> [!tip]- 📐 CONSTRUCCIÓN DETALLADA — ESTUFA ROCKET DE LATAS (Expandir)
>
> ### MATERIALES NECESARIOS
>
> **Material**	**Cantidad**	**Dónde conseguir**	**Especificaciones**
> **Lata grande (#10)**	1	Restaurantes, comedores	15-20 cm diámetro, 20-25 cm alto
> **Latas medianas**	3-4	Hogares, tiendas	Tipo leche, café grande
> **Lata pequeña**	1	Hogares	Tipo atún, sardina
> **Ceniza o arena**	2-3 litros	Fogones, playa, río	Para aislamiento
> **Alambre grueso**	1 metro	Ferreterías, desechos	Para parrilla
> **Tijeras de hojalatero**	1	O cuchillo viejo + martillo	Para cortar latas
>
> ### DIAGRAMA DEL DISEÑO
> ```text
> COMPONENTES:
>
> Lata grande (cuerpo exterior):     Latas medianas (chimenea):
>
>       ┌─────────────┐                    ┌───────┐
>       │             │                    │       │
>       │             │                    │       │
>       │   Ø 15-20   │                    │ Ø 10  │
>       │     cm      │                    │  cm   │
>       │             │                    │       │
>       │             │                    │       │
>       └─────────────┘                    └───────┘
>
>                                     (Se unen 2-3 para
>                                      hacer tubo largo)
>
>
> ENSAMBLAJE:
>
>       ┌─────────────┐
>       │ ░░░┌───┐░░░ │  ← Ceniza/arena entre
>       │ ░░░│   │░░░ │    lata exterior y
>       │ ░░░│ ↑ │░░░ │    chimenea
>       │ ░░░│   │░░░ │
>       │ ░░░└─┬─┘░░░ │
>       │ ░░░──┼──░░░ │
>  ═════╪═════─┼─═════╡  ← Túnel de entrada
>       │      │      │    (corte en la lata grande)
>       └──────┴──────┘
>              ↑
>          Parrilla de
>          alambre
> ```
>
> ### PROCEDIMIENTO PASO A PASO
>
> **PASO 1: Preparar la lata grande (cuerpo) — 15 min**
> ```text
> 1. Quitar tapa superior completamente
>
> 2. Cortar abertura rectangular en la base:
>
>    Vista lateral:
>    ┌─────────────┐
>    │             │
>    │             │
>    │             │
>    │             │
>    ├═════════════┤ ← Cortar aquí
>    │░░░░░░░░░░░░░│   (rectangular, del
>    └─────────────┘   tamaño de lata mediana)
>
>    Dimensiones: ~10 cm ancho × 8 cm alto
> ```
>
> **PASO 2: Preparar la chimenea (latas medianas) — 20 min**
> ```text
> 1. Quitar tapa superior e inferior de 2-3 latas
>
> 2. Hacer cortes para ensamblar:
>
>    Lata 1:           Lata 2:          Lata 3:
>    ┌───────┐         ┌───────┐        ┌───────┐
>    │       │    +    │       │   +    │       │
>    │       │         │       │        │       │
>    └───┬───┘         └───────┘        └───────┘
>        │ Cortes              
>        │ tipo               
>        │ lengüetas
>
> 3. Unir telescópicamente:
>
>    ┌───────┐
>    │       │
>    ├───────┤ ← Lata 3 dentro de
>    │       │
>    ├───────┤ ← Lata 2 dentro de
>    │       │
>    ├───┬───┤ ← Lata 1 con corte
>    │   │   │   para el codo
>    └───┴───┘
>
> 4. En la lata inferior, cortar entrada lateral (codo):
>
>    ┌───────┐
>    │       │
>    │       │
>    │       │
>    ├───────╡ ← Corte para entrada
>    │  ═════╪═══ del túnel de
>    └───────┘     alimentación
> ```
>
> **PASO 3: Preparar el túnel de alimentación — 15 min**
> ```text
> Usar lata mediana cortada a la mitad longitudinalmente:
>
> Antes:              Después:
> ┌───────┐           ┌───────┐
> │       │    →      │   ▔▔▔ │ ← Medio tubo
> │       │           
> └───────┘
>
> O usar lata rectangular de sardinas/spam
> ```
>
> **PASO 4: Ensamblar todo — 30 min**
> ```text
> 1. Insertar conjunto de chimenea en lata grande:
>
>    ┌─────────────┐
>    │     ┌───┐   │
>    │     │   │   │ ← Chimenea centrada
>    │     │   │   │
>    │     │   │   │
>    │     └─┬─┘   │
>    │ ══════╪═════│ ← Túnel alineado
>    ├═══════╪═════┤   con abertura
>    │       │     │
>    └───────┴─────┘
>
> 2. El codo de la chimenea debe alinearse con
>    el corte rectangular de la lata grande
>
> 3. El túnel de alimentación se inserta a través
>    del corte rectangular
> ```
>
> **PASO 5: Rellenar con aislante — 15 min**
> ```text
> 4. Verter ceniza o arena en el espacio entre latas:
>
>    ┌─────────────┐
>    │░░░░┌───┐░░░░│
>    │░░░░│   │░░░░│ ← Ceniza o arena
>    │░░░░│   │░░░░│   seca
>    │░░░░│   │░░░░│
>    │░░░░└─┬─┘░░░░│
>    │░════─┼─════░│
>    ├══════╪══════┤
>    └──────┴──────┘
>
> 5. Dejar 2-3 cm libres en la parte superior
>
> 6. NO bloquear el túnel de alimentación
> ```
>
> **PASO 6: Agregar parrilla y soporte de olla — 10 min**
> ```text
> 7. Hacer parrilla con alambre:
>
>    ══════════════  ← Varillas cruzadas
>      ║    ║    ║     en forma de #
>    ══════════════
>      ║    ║    ║
>
>    Insertar en el túnel de alimentación
>    para que la leña descanse sobre ella
>
> 8. En la parte superior, crear soporte para olla:
>
>    Opción A: Tres tornillos/clavos hacia adentro
>
>          ↓ olla ↓
>       ──●───────●──
>       ┌───┐   ┌───┐
>       │   │   │   │
>
>    Opción B: Tres piedras pequeñas
>
>    Opción C: Cortar lengüetas de la lata
>              y doblar hacia adentro
> ```
>
> ### DIAGRAMA FINAL COMPLETO
>
> ```
> Olla ┌─────┐ │░░░░░│ ────┴─────┴──── ← Soporte (piedras, │░░░┌───┐░░░│ tornillos, o lengüetas) │░░░│ │░░░│ │░░░│ ↑ │░░░│ ← Chimenea interna │░░░│ ↑ │░░░│ (latas unidas) │░░░│ ↑ │░░░│ │░░░└─┬─┘░░░│ │░░░──┼──░░░│ ← Cámara de combustión ═════╪════─┼─════╡ (codo de la chimenea) →→→→→│ 🔥 │ │ ← Túnel de entrada LEÑA └─────┴─────┘ con parrilla ↑ ↑ ↑ Lata Aislante Aire grande (ceniza) entra por abajo
> ```

> [!example]- 🖼️ IMAGEN 6: Construcción Estufa de Adobe (Nivel Beta)
>
> **Ubicación:** Sección "Versión Beta: Estufa de Adobe" ![](Pasted%20image%2020260107114552.png)

### Versión GAMMA: Fogón Mejorado de Tres Piedras (Emergencia)
> [!note]- ⏱️ Tiempo de construcción: 15-30 minutos | Durabilidad: Temporal
>
> [!warning]- 📐 FOGÓN MEJORADO DE TRES PIEDRAS (Expandir)
>
> ### CUÁNDO USAR ESTE MÉTODO
>
> -   ❌ No tienes materiales para estufa Rocket
> -   ❌ Situación de emergencia inmediata
> -   ❌ Estás en movimiento, no puedes construir permanente
> -   ✅ Cualquier persona puede hacerlo en minutos
>
> ### MEJORAS AL FOGÓN TRADICIONAL
>
> El fogón de tres piedras tradicional desperdicia mucho calor. Estas mejoras aumentan eficiencia 20-40%:
> ```text
> FOGÓN TRADICIONAL (Ineficiente):
>
>                Olla
>              ┌─────┐
>              │     │
>        ~~~~~~│~~~~~│~~~~~~  ← Calor escapa
>       ███    │     │    ███   por todos lados
>      █████   │     │   █████
>              └─────┘
>          ~~~~~~│~~~~~~
>         ~~~~~~🔥~~~~~~
>        ~~~~~~~~~~~~~~~
>              ═══
>             Piedra 3
>       ═══            ═══
>      Piedra 1       Piedra 2
>
>
> FOGÓN MEJORADO (Más eficiente):
>
>                Olla (con tapa)
>              ┌──●──┐
>              │░░░░░│
>        ██████│░░░░░│██████  ← Barrera de viento
>       ███████└─────┘███████   (piedras/tierra)
>       ███████   │   ███████
>       ███████  🔥   ███████ ← Fuego contenido
>       ███████   │   ███████
>          ════════════════
>               BASE
>          (tierra apisonada)
>
> MEJORAS APLICADAS:
> 1. Barrera de viento (piedras o tierra apilada)
> 2. Base sólida (piedras planas o tierra)
> 3. Olla con tapa (retiene calor)
> 4. Piedras más juntas (concentra calor)
> 5. Entrada de aire controlada (un solo lado abierto)
> ```
>
> ### PROCEDIMIENTO DE CONSTRUCCIÓN
>
> **PASO 1: Seleccionar ubicación**
> ```text
> ✅ BUENA UBICACIÓN: • Protegida del viento • Suelo firme, no arena suelta • Lejos de materiales inflamables • Con acceso a agua cerca (seguridad)
>
> ❌ MALA UBICACIÓN:
> • Expuesta al viento fuerte
> • Bajo árboles con ramas bajas
> • Cerca de pasto seco
> • Sobre raíces de árboles
> ```
>
> **PASO 2: Preparar la base**
> ```text
> 6. Limpiar área de 60×60 cm
>
> 7. Si es posible, colocar piedras planas como base:
>
>    ┌─────┬─────┬─────┐
>    │█████│█████│█████│
>    ├─────┼─────┼─────┤
>    │█████│█████│█████│ ← Piedras planas
>    ├─────┼─────┼─────┤   niveladas
>    │█████│█████│█████│
>    └─────┴─────┴─────┘
>
> 8. Si no hay piedras, apisonar tierra firmemente
> ```
>
> **PASO 3: Colocar las tres piedras principales**
> ```text
> Vista superior:
>
>                Viento
>                  ↓
>          ┌───────────────┐
>          │               │
>          │    ═══        │ ← Piedra trasera
>          │   (C)         │   (bloquea viento)
>          │               │
>          │  ═══   ═══    │ ← Piedras laterales
>          │ (A)     (B)   │
>          │               │
>          │    ENTRADA    │ ← Lado abierto para
>          │      ↑        │   alimentar fuego
>          └───────────────┘   y entrada de aire
>
> DIMENSIONES:
> • Piedras de 15-20 cm de alto
> • Separación entre A y B: ancho de la olla + 2-3 cm
> • Piedra C: cierra el triángulo atrás
> ```
>
> **PASO 4: Agregar barrera de viento**
> ```text
> Apilar piedras o tierra alrededor (excepto entrada):
>
>          ███████████████
>          ██           ██
>          ██    ═══    ██
>          ██           ██
>          ██  ═══ ═══  ██
>          ██           ██
>          ██           ██
>             ENTRADA
>
> Altura de barrera: hasta nivel de la olla
>
> Esto reduce pérdida de calor 30-50%
> ```
>
> **PASO 5: Ajuste final para la olla**
> ```text
> 9. Colocar olla sobre las tres piedras
>
> 10. Verificar estabilidad (NO debe tambalearse)
>
> 11. Ajustar altura: la base de la olla debe estar
>    a 5-10 cm sobre el fuego, no más
>
>    CORRECTO:          INCORRECTO:
>
>    ┌─────┐             ┌─────┐
>    │     │             │     │
>    └─────┘             └─────┘
>       │                   │
>       │ 5-10 cm           │
>       │                   │ 20+ cm  ← Muy alto,
>      🔥                  │           calor no
>                          🔥          llega
> ```

> [!example]- 🖼️ IMAGEN 7: Construcción Estufa de Latas (Nivel Gamma)
>
> ![](Pasted%20image%2020260107114422.png)

## 📋 PROCEDIMIENTO DE HERVIDO
### Fase 1: PREPARACIÓN
> [!note]- ⏱️ Tiempo estimado: 5-10 minutos
>
> [!abstract]- 📋 PREPARACIÓN ANTES DE HERVIR (Expandir)
>
> ### CHECKLIST DE PREPARACIÓN
>
> **Agua:**
>
> -   [ ]  Agua recolectada de fuente identificada
> -   [ ]  Pre-filtrada si está turbia (reduce sedimentos, no patógenos)
> -   [ ]  Sin olor químico fuerte (si lo tiene, no hervir—ver destilación)
> -   [ ]  Cantidad medida (saber cuánto vas a hervir)
>
> **Equipo:**
>
> -   [ ]  Estufa/fogón listo y funcionando
> -   [ ]  Olla limpia con tapa
> -   [ ]  Combustible seco suficiente (0.5-1 kg por 5 litros)
> -   [ ]  Agarraderas o trapos para manejar olla caliente
> -   [ ]  Recipiente limpio para almacenar agua hervida
>
> **Seguridad:**
>
> -   [ ]  Área despejada de materiales inflamables
> -   [ ]  Niños y mascotas a distancia segura
> -   [ ]  Agua o arena cerca para emergencia
> -   [ ]  Cabello recogido, ropa ajustada
>
> ### CANTIDAD DE AGUA A HERVIR
> ```text
> CÁLCULO DE NECESIDADES DIARIAS:
>
> Consumo mínimo por persona:
> • Beber: 2-3 litros/día
> • Cocinar: 1-2 litros/día
> • Total: 3-4 litros/día/persona
>
> Para familia de 4 personas:
> 4 × 4 litros = 16 litros/día
>
> Tamaño de olla recomendado: 8-10 litros
> (hervir 2 lotes por día)
>
>
> TABLA DE TIEMPOS SEGÚN VOLUMEN:
>
> Volumen     Tiempo para      Leña aproximada
>             hervir (Rocket)  (Rocket)
> ─────────────────────────────────────────
> 2 litros    5-8 min          200-300 g
> 5 litros    10-15 min        400-500 g
> 10 litros   18-25 min        700-900 g
> 15 litros   25-35 min        1-1.2 kg
> ```

### Fase 2: PROCESO DE HERVIDO
> [!note]- ⏱️ Tiempo estimado: 15-30 minutos (incluyendo calentamiento)
>
> [!warning]- 📋 PROCEDIMIENTO PASO A PASO (Expandir)
>
> ### PASO 1: Encender el fuego
> ```text
> TÉCNICA DE ENCENDIDO PARA ESTUFA ROCKET:
>
> 1. Preparar materiales en orden:
>
>    YESCA           ASTILLAS         LEÑA PEQUEÑA      LEÑA MEDIANA
>    (papel, hojas,  (palitos muy     (ramas de         (ramas de
>     pasto seco)     finos)          1-2 cm)            3-5 cm)
>
>    ░░░░░            |||              |||||||          ═══════
>                                      |||||||          ═══════
>
> 2. Colocar en el túnel de alimentación:
>
>    ════════════════════════════════════
>    │                                   │
>    │  [YESCA] → [ASTILLAS] → [LEÑA]   │
>    │                                   │
>    ════════════════════════════════════
>
>    Base: Yesca
>    Encima: Astillas cruzadas
>    Listo para agregar: Leña pequeña
>
> 3. Encender la yesca:
>    • Fósforo o encendedor en la yesca
>    • Soplar suavemente para avivar
>    • Agregar astillas cuando prenda
>    • Agregar leña pequeña cuando astillas prendan
>
> 4. Mantener alimentación:
>    • Empujar leña hacia dentro a medida que se consume
>    • Agregar leña nueva por el extremo exterior
>    • Mantener flujo de aire (no sobrecargar)
> ```
>
> ### PASO 2: Colocar olla con agua y tapa
> ```text
> 1. Colocar olla CENTRADA sobre la abertura:
>
>                ┌─────────┐
>                │░░░░░░░░░│ ← Olla centrada
>                │░░░░░░░░░│   sobre chimenea
>                │░░░░░░░░░│
>                └────●────┘ ← Tapa puesta
>                     │
>               ══════╧══════
>               ║     ↑     ║
>               ║  GASES    ║
>               ║ CALIENTES ║
>
> 2. SIEMPRE USAR TAPA:
>    • Reduce tiempo de hervido 25-40%
>    • Ahorra combustible
>    • Evita contaminación mientras hierve
>
> 3. No llenar más del 80%:
>
>    ┌───────────┐
>    │░░░░░░░░░░░│ ← Espacio vacío (20%)
>    │○○○○○○○○○○○│   evita derrames
>    │○○○○○○○○○○○│   cuando hierva
>    │○○○○○○○○○○○│ ← Agua (80%)
>    │○○○○○○○○○○○│
>    └───────────┘
> ```
>
> ### PASO 3: Monitorear hasta ebullición
> ```text
> ETAPAS DE CALENTAMIENTO (qué observar):
>
> ETAPA 1: Calentamiento inicial (0-40°C)
> ┌───────────┐
> │           │
> │           │  Sin cambios visibles
> │    ~~~    │  (5-10 minutos)
> │           │
> └───────────┘
>
> ETAPA 2: Burbujas pequeñas en fondo (40-70°C)
> ┌───────────┐
> │           │
> │     o     │  Burbujas pequeñas se forman
> │    o o    │  en el fondo y suben
> │   o o o   │  (siguiente 5 minutos)
> └───────────┘
>
> ETAPA 3: Burbujas medianas, vapor (70-90°C)
> ┌───────────┐
> │    ~~~    │  Vapor visible
> │   O o O   │  Burbujas más grandes
> │  O o O o  │  Superficie se mueve
> │ O O O O O │  (siguiente 3-5 minutos)
> └───────────┘
>
> ETAPA 4: EBULLICIÓN COMPLETA (90-100°C)
> ┌───────────┐
> │ ~~~ ☁️ ~~~│  Vapor abundante
> │ O O O O O │  Burbujas GRANDES y
> │O O O O O O│  VIGOROSAS en toda
> │ O O O O O │  la superficie
> └───────────┘  ← ¡AQUÍ EMPIEZA EL CONTEO!
>
>
> ⚠️ "SIMMER" NO ES EBULLICIÓN:
>
> ❌ Incorrecto:            ✅ Correcto:
>
> ┌───────────┐            ┌───────────┐
> │    ~~~    │            │ ~~~ ☁️ ~~~│
> │   o   o   │  Solo      │ O O O O O │  Burbujas
> │     o     │  algunas   │O O O O O O│  grandes
> │   o   o   │  burbujas  │ O O O O O │  continuas
> └───────────┘            └───────────┘
>
> Simmer (hervir           Ebullición
> suave) = NO              completa = SÍ
> es suficiente            ¡INICIAR CONTEO!
> ```
>
> ### PASO 4: Mantener ebullición el tiempo requerido
> ```
> ╔══════════════════════════════════════════════════════════════════════╗ ║ TIEMPO DE EBULLICIÓN SEGÚN ALTITUD ║ ╠══════════════════════════════════════════════════════════════════════╣ ║ ║ ║ NIVEL DEL MAR hasta 1000m (Costa ecuatoriana): ║ ║ ────────────────────────────────────────────── ║ ║ TIEMPO MÍNIMO: 1 MINUTO de ebullición vigorosa ║ ║ Ciudades: Guayaquil, Machala, Esmeraldas, Manta ║ ║ ║ ║ 1000m hasta 2500m (Sierra baja, valles): ║ ║ ────────────────────────────────────────── ║ ║ TIEMPO MÍNIMO: 1-2 MINUTOS ║ ║ Ciudades: Loja, Cuenca, Ambato ║ ║ ║ ║ 2500m hasta 3500m (Sierra alta): ║ ║ ──────────────────────────────── ║ ║ TIEMPO MÍNIMO: 3 MINUTOS ║ ║ Ciudades: Quito, Riobamba, Tulcán, Ibarra ║ ║ ║ ║ 3500m hasta 4500m (Páramos): ║ ║ ──────────────────────────── ║ ║ TIEMPO MÍNIMO: 5 MINUTOS ║ ║ Zonas: Páramos, reservas ecológicas de altura ║ ║ ║ ║ Más de 4500m (Alta montaña, refugios): ║ ║ ──────────────────────────────────────── ║ ║ TIEMPO MÍNIMO: 5-10 MINUTOS ║ ║ (o considerar pasteurización controlada) ║ ║ ║ ╚══════════════════════════════════════════════════════════════════════╝
> ```
>
> ### MÉTODOS PARA MEDIR TIEMPO SIN RELOJ
> ```text
> MÉTODO 1: Contar lentamente ────────────────────────── Contar "un mil uno, un mil dos, un mil tres..." hasta el número de segundos requerido.
>
> 1 minuto = contar hasta 60
> 3 minutos = contar hasta 180
>
>
> MÉTODO 2: Canción conocida
> ──────────────────────────
> Cantar una canción de duración conocida:
>
> • "Cumpleaños Feliz" completo ≈ 15-20 segundos
>   (cantar 3-4 veces = 1 minuto)
>
> • "Arroz con Leche" completo ≈ 30 segundos
>   (cantar 6 veces = 3 minutos)
>
> • Padre Nuestro recitado lento ≈ 45 segundos
>   (rezar 4 veces = 3 minutos)
>
>
> MÉTODO 3: Oración/Mantra repetido
> ─────────────────────────────────
> Contar repeticiones de oración corta:
>
> "Ave María" corto ≈ 10 segundos
> 18 repeticiones = 3 minutos
>
>
> MÉTODO 4: Posición del humo
> ───────────────────────────
> Observar si hay una columna de humo vertical:
> Cuando haya hervido suficiente tiempo,
> el vapor será constante y vigoroso.
> ```

### Fase 3: ENFRIAMIENTO Y ALMACENAMIENTO
> [!note]- ⏱️ Tiempo estimado: 30-60 minutos de enfriamiento
>
> [!tip]- 📋 ENFRIAMIENTO Y ALMACENAMIENTO SEGURO (Expandir)
>
> ### ENFRIAMIENTO
> ```text
> REGLA PRINCIPAL: NO CONTAMINAR AGUA HERVIDA
>
> ┌─────────────────────────────────────────────────────────────────┐
> │                                                                 │
> │  ❌ NO HACER:                                                   │
> │  • No agregar hielo (puede estar contaminado)                  │
> │  • No verter de recipiente a recipiente innecesariamente       │
> │  • No dejar destapada mientras enfría                          │
> │  • No soplar para enfriar                                      │
> │  • No meter utensilios sucios                                  │
> │                                                                 │
> │  ✅ SÍ HACER:                                                   │
> │  • Dejar tapada mientras enfría                                │
> │  • Colocar en lugar fresco y sombreado                        │
> │  • Si hay prisa, sumergir olla (cerrada) en agua fría         │
> │  • Esperar pacientemente                                       │
> │                                                                 │
> └─────────────────────────────────────────────────────────────────┘
> ```
>
> **Método de enfriamiento rápido (si es urgente):**
> ```text
> BAÑO DE AGUA FRÍA:
>
> 1. Conseguir recipiente más grande que la olla
>
> 2. Llenar con agua fría (de río, pozo, etc.)
>
> 3. Sumergir la olla CERRADA:
>
>    ┌─────────────────────────┐
>    │ ○ ○ ○ ○ ○ ○ ○ ○ ○ ○ ○ │ ← Agua fría
>    │ ○ ┌───────────┐ ○ ○ ○ │
>    │ ○ │  ░░░░░░░  │ ○ ○ ○ │ ← Olla con agua
>    │ ○ │  ░░░░░░░  │ ○ ○ ○ │   hervida (tapada)
>    │ ○ │  ░░░░░░░  │ ○ ○ ○ │
>    │ ○ └───────────┘ ○ ○ ○ │
>    │ ○ ○ ○ ○ ○ ○ ○ ○ ○ ○ ○ │
>    └─────────────────────────┘
>
> 4. Cambiar agua fría cuando se entibie
>
> 5. En 15-20 minutos estará a temperatura bebible
>
> ⚠️ NO abrir la olla mientras está en el baño
> ```
>
> ### ALMACENAMIENTO
> ```text
> TIEMPO MÁXIMO DE ALMACENAMIENTO SEGURO:
>
> ┌────────────────────────────────────────────────────────────────┐
> │ Condición de almacenamiento        │ Tiempo máximo seguro     │
> ├────────────────────────────────────┼──────────────────────────┤
> │ Misma olla tapada, temp. ambiente  │ 24 horas                 │
> │ Recipiente limpio con tapa         │ 24-48 horas              │
> │ Recipiente hermético, lugar fresco │ 3-5 días                 │
> │ Refrigerado (si hay electricidad)  │ 5-7 días                 │
> │ Recipiente abierto/sin tapa        │ Consumir INMEDIATAMENTE  │
> └────────────────────────────────────┴──────────────────────────┘
> ```
>
> **Recipientes adecuados:**
>
> **Tipo**	**Ventajas**	**Desventajas**	**Recomendación**
> **Misma olla de hervir**	Sin transferencia	Ocupa la olla, metálica	✅ Corto plazo
> **Termos**	Mantiene caliente, hermético	Capacidad limitada	✅ Excelente
> **Botellas plásticas limpias**	Disponibles, portátiles	Pueden dar sabor si viejas	✅ Bueno
> **Bidones con tapa**	Gran capacidad	Difícil limpiar	⚠️ Si está muy limpio
> **Tinajas de barro**	Enfría naturalmente	Porosas, difícil limpiar	⚠️ Solo si vidriadas
> **Recipientes abiertos**	Fácil acceso	Contaminación garantizada	❌ Evitar
>
> ### PROCEDIMIENTO DE TRANSFERENCIA
> ```text
> PSEUDOCÓDIGO: TRANSFERIR AGUA HERVIDA
>
> ANTES de transferir:
>     lavar_manos()
>     verificar recipiente_limpio AND recipiente_seco
>     verificar recipiente_tiene_tapa
>
> DURANTE transferencia:
>     SI olla_muy_caliente:
>         usar agarraderas
>         verter LENTAMENTE (evitar salpicaduras)
>
>     NO tocar_interior de recipiente con manos
>     NO tocar_interior de recipiente con olla
>
>     verter SIN derramar
>
> DESPUÉS de transferir:
>     cerrar_tapa INMEDIATAMENTE
>     etiquetar con fecha_hora SI es posible
>     almacenar en lugar FRESCO y OSCURO
> ```

> [!example]- 🖼️ IMAGEN 8: Almacenamiento Seguro de Agua Hervida
>
> ![](Pasted%20image%2020260107115544.png)

## 🔧 TROUBLESHOOTING
> [!warning]- 🔧 PROBLEMAS COMUNES Y SOLUCIONES (Expandir)
>
> ### TABLA DE DIAGNÓSTICO
>
> **Problema**	**Causa Probable**	**Solución**
> **Fuego no enciende**	Leña húmeda, sin yesca	Secar leña al sol, usar más yesca
> **Fuego se apaga**	Falta de aire, leña húmeda	Dejar espacio para aire, usar leña seca
> **Mucho humo**	Combustión incompleta, leña verde	Usar leña más seca y delgada
> **Tarda mucho en hervir**	Olla sin tapa, fuego débil, mucha agua	Tapar olla, avivar fuego, hervir menos cantidad
> **Agua hierve pero sigue turbia**	Turbidez no se quita con hervido	Normal—hervido mata patógenos pero no aclara
> **Agua tiene sabor extraño**	Minerales concentrados, olla sucia	Limpiar olla, usar otra fuente
> **Olla se cae/vuelca**	Base inestable, piedras mal colocadas	Nivelar base, ajustar piedras
> **Quemaduras**	Manejo sin agarraderas	Siempre usar trapos o agarraderas
>
> ### PROBLEMA: LEÑA HÚMEDA
> ```mermaid
> flowchart TB
> problema["🌧️ Solo tengo leña húmeda"]
>
> p1{{"¿Hay algo de sol?"}}
> p2{{"¿Tienes leña seca aunque poca?"}}
> p3{{"¿Puedes conseguir papel/cartón?"}}
>
> sol1["☀️ Extender leña al sol<br>2-4 horas mínimo<br>Cortar en piezas finas"]
>
> sol2["🔥 Iniciar fuego con seca<br>Ir agregando húmeda<br>lentamente para que<br>se seque con el calor"]
>
> sol3["📰 Usar mucho papel<br>como combustible inicial<br>La leña irá secándose"]
>
> sol4["⚠️ Buscar madera muerta<br>en pie (rama seca en árbol)<br>o bajo techos/aleros"]
>
> problema --> p1
> p1 -->|SÍ| sol1
> p1 -->|NO| p2
>
> p2 -->|SÍ| sol2
> p2 -->|NO| p3
>
> p3 -->|SÍ| sol3
> p3 -->|NO| sol4
>
> style sol1 fill:#90EE90
> style sol2 fill:#90EE90
> style sol3 fill:#FFFFE0
> style sol4 fill:#FFFFE0
> ```
>
> ### PROBLEMA: ESCASEZ DE COMBUSTIBLE
> ```
> ┌─────────────────────────────────────────────────────────────────┐ │ │ │ ESTRATEGIAS PARA AHORRAR COMBUSTIBLE: │ │ │ │ 1. USAR ESTUFA ROCKET │ │ • Ahorra 50-75% vs fogón abierto │ │ │ │ 2. SIEMPRE TAPAR LA OLLA │ │ • Reduce tiempo 25-40% │ │ • Ahorra proporcionalmente en leña │ │ │ │ 3. HERVIR VOLÚMENES GRANDES │ │ • 10 litros usa menos leña por litro que 2 litros │ │ • Hervir una vez al día, almacenar │ │ │ │ 4. CORTAR LEÑA FINA │ │ • Ramas de 2-5 cm arden más eficiente que troncos │ │ │ │ 5. SECAR BIEN LA LEÑA │ │ • Leña seca da más calor que húmeda │ │ │ │ 6. COMBINAR CON SODIS │ │ • En días soleados, usar SODIS para agua de beber │ │ • Hervir solo para cocinar │ │ │ │ 7. CONSIDERAR OTRAS FUENTES │ │ • Mazorcas de maíz secas │ │ • Cáscaras de coco │ │ • Estiércol seco (donde hay ganado) │ │ • Papel y cartón (si disponibles) │ │ │ └─────────────────────────────────────────────────────────────────┘
> ```

> [!example]- 🖼️ IMAGEN 9: Cartel de Seguridad - Manejo del Fuego
>
> ![](Pasted%20image%2020260107121045.png)

## ✅ VERIFICACIÓN FINAL
> [!success]- 📋 CHECKLIST DE VERIFICACIÓN (Expandir)
>
> ### ANTES DEL HERVIDO
>
> -   [ ]  Estufa/fogón en buen estado y estable
> -   [ ]  Combustible seco y suficiente
> -   [ ]  Olla limpia con tapa
> -   [ ]  Agua pre-filtrada si era muy turbia
> -   [ ]  Área segura, despejada
> -   [ ]  Agarraderas disponibles
>
> ### DURANTE EL HERVIDO
>
> -   [ ]  Fuego prendió correctamente
> -   [ ]  Olla centrada y estable
> -   [ ]  Tapa puesta
> -   [ ]  Ebullición vigorosa alcanzada (burbujas grandes)
> -   [ ]  Tiempo de ebullición cumplido según altitud:
>     -   [ ]  Costa (0-1000m): 1 minuto ✓
>     -   [ ]  Sierra baja (1000-2500m): 2 minutos ✓
>     -   [ ]  Sierra alta (2500-3500m): 3 minutos ✓
>     -   [ ]  Páramo (>3500m): 5+ minutos ✓
>
> ### DESPUÉS DEL HERVIDO
>
> -   [ ]  Fuego apagado completamente
> -   [ ]  Olla retirada con cuidado
> -   [ ]  Agua enfriando tapada
> -   [ ]  Recipiente de almacenamiento limpio
> -   [ ]  Transferencia sin contaminación
> -   [ ]  Recipiente tapado y etiquetado
>
> ### CRITERIOS DE ÉXITO
> ```
> ┌─────────────────────────────────────────────────────────────────┐ │ │ │ ✅ EL HERVIDO FUE EXITOSO SI: │ │ │ │ 1. El agua alcanzó ebullición vigorosa │ │ (burbujas grandes y continuas en toda la superficie) │ │ │ │ 2. Se mantuvo en ebullición por el tiempo requerido │ │ según la altitud de tu ubicación │ │ │ │ 3. Se enfrió y almacenó sin contaminación │ │ (tapada, recipiente limpio, sin contacto con │ │ manos/utensilios sucios) │ │ │ │ 4. Se consumió dentro del tiempo seguro │ │ (24-48 horas a temperatura ambiente) │ │ │ │ 5. Nadie presenta síntomas gastrointestinales │ │ después de consumir (indicador a largo plazo) │ │ │ └─────────────────────────────────────────────────────────────────┘
> ```

## 🔗 NAVEGACIÓN
**⬅️ Anterior**	**🏠 Protocolo Padre**	**➡️ Siguiente**
[[NPE-2.5.3 Desinfección Solar (SODIS)]]	[[PC-2.5 Potabilización de Agua - Métodos Múltiples]]	[[NPE-2.5.5 Cloración con Hipoclorito Casero]]

> [!quote]- 📜 CIERRE — VOZ DEL PRACTICANTE
>
> *"El hervido es la certeza absoluta. Cuando todo lo demás falla — no hay sol para SODIS, no hay cloro, el filtro se rompió — siempre puedes hervir. Es el conocimiento más antiguo de la humanidad para purificar agua, y sigue siendo el más confiable. La estufa Rocket es el refinamiento moderno de ese conocimiento ancestral: el mismo fuego purificador, pero disciplinado para usar la mitad de la leña. Construye una, enséñala a otros, y nunca serás impotente ante el agua contaminada."*
>
> — Síntesis de implementadores de estufas mejoradas en los Andes

> [!example]- 🖼️ IIMAGEN 10: Proceso Completo - Resumen Visual
>
> ![](Pasted%20image%2020260107121407.png)

---

**FIN DE NPE-2.5.4: HERVIDO EFICIENTE DEL AGUA CON ESTUFA ROCKET**

---

*Documento desarrollado para el Manual de Supervivencia Post-Guerra — Sistema Piedra Rosetta*  
*Versión 1.0 — Enero 2026*  
*Para uso en Ecuador y Región Andina*