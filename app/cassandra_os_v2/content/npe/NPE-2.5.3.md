---

id: NPE-2.5.3
titulo: Desinfección Solar (SODIS)
subtitulo: Purificación de agua usando radiación UV del sol
tipo: Nota de Procedimiento Especializado
capitulo: "2"
seccion: "2.5"
version: 1.0-Piedra_Rosetta
estado: Pendiente
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-01-21
prioridad: ALTA
nivel_criticidad: IMPORTANTE
complejidad: Básico
dificultad: Baja
nivel_riesgo: Medio
categorias:
  - Potabilización
  - Desinfección Solar
  - UV
  - Baja Tecnología
tags:
  - piedra-rosetta
  - sodis
  - solar
  - desinfeccion
  - uv
  - botellas
  - potabilizacion
alias:
  - SODIS
  - Solar Disinfection
  - Desinfección Solar
  - Solar Water Treatment
conexiones:
  padre:
    - "[[PC-2.5]]"
  hermanas:
    - "[[NPE-2.5.1]]"
    - "[[NPE-2.5.2]]"
    - "[[NPE-2.5.4]]"
    - "[[NPE-2.5.5]]"
    - "[[NPE-2.5.6]]"
    - "[[NPE-2.5.7]]"
  hijas: []
protocolo_padre: "[[PC-2.5]]"
prerequisitos: []
conceptos_relacionados: []
usado_en:
  - "[[PC-2.5]]"
  - "[[KIR-01]]"
advertencia: |
  ╔══════════════════════════════════════════════════════════════════╗
  ║  ☀️ CONDICIONES PARA SODIS EFECTIVO:                            ║
  ║  • Sol directo fuerte (no nublado)                              ║
  ║  • Mínimo 6 horas de exposición (o 2 días si nublado)           ║
  ║  • Agua clara (turbidez <30 NTU)                                ║
  ║  • Botellas PET transparentes (no coloreadas)                   ║
  ║  • Botellas de máximo 2 litros                                  ║
  ║                                                                  ║
  ║  ⚠️ NO funciona con agua turbia - prefiltrar primero           ║
  ╚══════════════════════════════════════════════════════════════════╝
contexto_aplicacion: |
  Método de desinfección usando radiación UV-A del sol. El agua
  se coloca en botellas PET transparentes y se expone al sol
  durante 6+ horas. La radiación UV y el calor inactivan patógenos.
  Método simple pero requiere condiciones específicas.
ambito_geografico:
  zona_primaria: Ecuador
  zonas_aplicacion:
    - Costa ecuatoriana (excelentes condiciones)
    - Sierra ecuatoriana (UV intenso en altura)
    - Menos efectivo en Amazonía (nubosidad frecuente)
clima_optimo:
  temperatura: Sol directo aumenta efectividad
requerimientos:
  tiempo_total: 6 horas mínimo
  tiempo_estimado: 5 minutos preparación + 6 horas exposición
  personas_requeridas: 1
  materiales_criticos:
    - Botellas PET transparentes
    - Superficie reflectante (opcional)
  herramientas: []
  conocimientos_previos: []
relevancia_supervivencia:
  justificacion: |
    SODIS no requiere combustible, químicos, ni equipo especial.
    En Ecuador, la radiación UV es intensa especialmente en
    altura, lo que favorece este método.
  valor_estrategico:
    - Sin costo operativo
    - Sin necesidad de combustible
    - Materiales ampliamente disponibles
    - Efectivo en condiciones adecuadas
  vida_util: Las botellas duran 6-12 meses de uso
riesgos_principales:
  - Sol insuficiente
  - Agua demasiado turbia
  - Tiempo de exposición insuficiente
  - Botellas coloreadas o rayadas
bibliografia:
  - SODIS Manual (EAWAG/SANDEC)
  - WHO - Solar Water Disinfection
fuentes_tradicionales: ""

bibliografia_detectada:
---

# ☀️ NPE-2.5.3: DESINFECCIÓN SOLAR DEL AGUA (MÉTODO SODIS)

## El Sol que Mata lo Invisible — Cuando la Luz se Vuelve Medicina

> [!quote]- 📜 VOZ DEL PRACTICANTE
>
> *"Mi abuela ponía el agua en botellas de vidrio al sol y decía que 'el sol limpia todo'. Los científicos suizos vinieron décadas después a decirnos lo mismo con palabras elegantes. La sabiduría popular sabía del poder del sol antes que los laboratorios. Pero ahora sabemos exactamente cuántas horas, qué tipo de botella, y por qué funciona. Ese conocimiento te lo doy aquí."*
>
> — Adaptado de testimonios de implementación SODIS en Loja, Ecuador, 2003

> [!summary]- 📑 Contenido de Esta Nota
> ```toc
> min_depth: 1
> max_depth: 3
> ```

## 📌 RESUMEN RÁPIDO
> [!info]- ⚡ EN 30 SEGUNDOS
>
> **¿Qué es?** Desinfección del agua usando radiación ultravioleta (UV-A) del sol, que daña el ADN de bacterias, virus y parásitos, matándolos.
>
> **¿Para qué?** Producir agua segura para beber SIN combustible, SIN químicos, SIN costo, usando solo botellas plásticas transparentes y luz solar.
>
> **¿Cuánto toma?** - ☀️ Sol fuerte: 6 horas - ⛅ Sol parcial: 12-24 horas  
> \- ☁️ Muy nublado: 48 horas (o usar otro método)
>
> **¿Qué necesito?** - Botellas PET transparentes (hasta 3 litros) - Agua con baja turbidez (clara) - Lugar soleado - Superficie reflectora (ideal)

> [!example]- IMAGEN 1: Portada
>
> ![](Pasted%20image%2020260106233743.png)

## 🧬 CIENCIA DETRÁS DEL SODIS
> [!abstract]- 🔬 MECANISMOS DE ACCIÓN — CÓMO EL SOL MATA PATÓGENOS (Expandir)
>
> ### LOS TRES MECANISMOS DE MUERTE MICROBIANA
>
> El método SODIS funciona por combinación sinérgica de tres efectos:
> ```
> text ╔══════════════════════════════════════════════════════════════════════════════╗ ║ MECANISMOS DE DESINFECCIÓN SOLAR ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ ┌─────────────────────────────────────────────────────────────────────┐ ║ ║ │ │ ║ ║ │ ☀️ LUZ SOLAR │ ║ ║ │ │ │ ║ ║ │ ├──────────────────┬──────────────────┬─────────────────┐ │ ║ ║ │ │ │ │ │ │ ║ ║ │ ▼ ▼ ▼ ▼ │ ║ ║ │ │ ║ ║ │ UV-A UV-A + O₂ CALOR SINERGIA │ ║ ║ │ DIRECTO INDIRECTO TÉRMICO UV+CALOR│ ║ ║ │ │ ║ ║ │ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐│ ║ ║ │ │ Daño │ │ Especies│ │Desnatu-│ │Muerte ││ ║ ║ │ │ al ADN │ │Reactivas│ │raliza │ │Aceler- ││ ║ ║ │ │ │ │de O₂ │ │Proteína│ │ada ││ ║ ║ │ └───┬────┘ └───┬────┘ └───┬────┘ └───┬────┘│ ║ ║ │ │ │ │ │ │ ║ ║ │ ▼ ▼ ▼ ▼ │ ║ ║ │ ╔════════════════════════════════════════════════════════════╗ │ ║ ║ │ ║ 💀 MUERTE DE PATÓGENOS 💀 ║ │ ║ ║ │ ║ ║ │ ║ ║ │ ║ • Bacterias (E. coli, Cólera, Salmonella) ║ │ ║ ║ │ ║ • Virus (Rotavirus, Hepatitis A) ║ │ ║ ║ │ ║ • Protozoos (Giardia, Cryptosporidium) ║ │ ║ ║ │ ╚════════════════════════════════════════════════════════════╝ │ ║ ║ │ │ ║ ║ └─────────────────────────────────────────────────────────────────────┘ ║ ║ ║ ╚══════════════════════════════════════════════════════════════════════════════╝
> ```
>
> ### MECANISMO 1: DAÑO DIRECTO AL ADN POR UV-A
> ```text
> ESPECTRO DE LUZ SOLAR:
>
> Longitud de onda (nm):
>
> 100 200 280 320 400 700 1000+ │ │ │ │ │ │ │ ├──────┼──────┼──────┼──────┼──────┼──────┤ │ UV-C │ UV-B │ UV-A │ VISIBLE │ INFRARROJO │ │ │ │ │ (CALOR) │ │ │ │ │ │ No │Parcial│ SÍ │ SÍ │ SÍ │llega │mente │PASA │ PASA │ PASA │ │bloqueado │ │ │ │ │ │ │ ▼ ▼ ▼ ▼ ▼
>
> Atmósfera filtra UV-C y mayor parte de UV-B UV-A (320-400nm) llega a superficie terrestre UV-A penetra botellas PET y daña ADN de patógenos
> ```
>
> **Proceso molecular:**
>
> 1.  Fotones UV-A penetran la célula del microorganismo
> 2.  Son absorbidos por el ADN (especialmente timina)
> 3.  Causan formación de dímeros de pirimidina
> 4.  El ADN no puede replicarse correctamente
> 5.  La célula muere o queda incapaz de reproducirse
>
> ### MECANISMO 2: ESPECIES REACTIVAS DE OXÍGENO (ROS)
> ```text
> PROCESO DE GENERACIÓN DE ROS:
>
> UV-A + O₂ disuelto en agua
>          │
>          ▼
> ┌────────────────────┐
> │  FOTOSENSIBILIZACIÓN │
> │  (moléculas absorben  │
> │   luz y transfieren   │
> │   energía al O₂)      │
> └──────────┬───────────┘
>            │
>            ▼
> ┌────────────────────────────────┐
> │  ESPECIES REACTIVAS DE OXÍGENO │
> │                                │
> │  • Oxígeno singlete (¹O₂)     │
> │  • Radical hidroxilo (•OH)    │
> │  • Peróxido de hidrógeno (H₂O₂)│
> │  • Radical superóxido (O₂⁻)   │
> └──────────┬─────────────────────┘
>            │
>            ▼
> ┌────────────────────────────────┐
> │  DAÑO A MEMBRANAS CELULARES    │
> │  • Peroxidación de lípidos     │
> │  • Oxidación de proteínas      │
> │  • Ruptura de pared celular    │
> └──────────┬─────────────────────┘
>            │
>            ▼
>        💀 MUERTE
> ```
>
> **Por esto es importante AGITAR la botella antes de exponer:**
>
> -   La agitación oxigena el agua
> -   Más oxígeno = más ROS generados
> -   Más ROS = muerte más rápida de patógenos
>
> ### MECANISMO 3: EFECTO TÉRMICO (CALOR)
> ```text
> CURVA DE SUPERVIVENCIA vs TEMPERATURA:
>
> Supervivencia de patógenos │ 100% ┤████████████████ │ ╲ 75% ┤ ╲ │ ╲ 50% ┤ ╲ │ ╲ 25% ┤ ╲ │ ╲ 0% ┤ ╲***\_***\_ └────┬────┬────┬────┬────┬────┬────┬ 20 30 40 50 55 60 65°C
>
>  Zona segura        Zona de         Pasteurización
>  para patógenos     estrés térmico  (muerte rápida)
> ```
>
> **Temperatura**	**Efecto**
> **<40°C**	Solo UV actúa, efecto térmico mínimo
> **40-50°C**	UV + estrés térmico leve, muerte acelerada
> **50-55°C**	**SINERGIA MÁXIMA** — tiempo se reduce 50%
> **55-60°C**	Muerte rápida incluso con UV limitada
> **>65°C**	Pasteurización — patógenos mueren en 30 min sin UV
>
> **Ecuador ventaja:** En la Costa y Amazonía, las botellas pueden alcanzar 50-60°C fácilmente, potenciando el efecto.
>
> ### SINERGIA UV + CALOR — EL PODER COMBINADO
> ```text
> EFECTO SINÉRGICO:
>
> Tiempo para 99.9% de eliminación de E. coli:
>
>            Solo UV (25°C)     UV + 50°C      Solo calor 50°C
>            ─────────────      ──────────     ───────────────
>                6 horas         3 horas          >8 horas
>                   │               │                 │
>                   ▼               ▼                 ▼
>                ┌─────┐        ┌─────┐           ┌─────┐
>                │█████│        │██   │           │█████│
>                │█████│        │██   │           │█████│
>                │█████│        │     │           │█████│
>                │█████│        │     │           │█████│
>                │█████│        │     │           │█████│
>                │█████│        │     │           │█████│
>                └─────┘        └─────┘           └─────┘
>
> 1 + 1 = 3   ←   La combinación es MÁS efectiva
>                 que la suma de los efectos individuales
> ```

## ⚠️ ANTES DE EMPEZAR
### Advertencias Críticas
> [!danger]- 🔴 LEE ESTO PRIMERO — LIMITACIONES QUE PUEDEN ENFERMARTE
>
> **☠️ SODIS NO FUNCIONA SI:**
>
> **Condición**	**Por qué falla**	**Qué hacer**
> **Agua turbia** (>30 NTU)	Partículas bloquean UV, patógenos se esconden	Pre-filtrar con [[NPE-2.5.1]] o [[NPE-2.5.2]]
> **Botella opaca o coloreada**	Bloquea UV-A	Usar SOLO botellas PET transparentes
> **Botella muy rayada**	Reduce transmisión UV	Descartar y usar botella nueva
> **Día muy nublado/lluvia**	UV insuficiente	Esperar sol o usar [[NPE-2.5.4 Hervido]]
> **Menos de 6 horas de sol**	Exposición insuficiente	Dejar dos días o complementar
> **Sombra parcial**	Reduce dosis UV dramáticamente	Asegurar sol directo todo el tiempo
>
> **⚠️ SODIS NO ELIMINA:**
>
> -   ❌ Contaminantes químicos (pesticidas, metales pesados, petróleo)
> -   ❌ Sabores u olores del agua
> -   ❌ Turbidez (partículas suspendidas)
> -   ⚠️ Eficacia limitada contra *Cryptosporidium* (requiere más tiempo)
>
> **🔴 PUNTO DE NO RETORNO:**
>
> -   Una vez que bebes agua mal tratada, el daño está hecho
> -   Si tienes CUALQUIER duda sobre la exposición solar, **extiende el tiempo** o usa método de respaldo

### Prerrequisitos
> [!warning]- ✅ VERIFICA QUE TIENES (Expandir)
>
> ### 📦 MATERIALES ESENCIALES
>
> **Botellas:**
>
> -   [ ]  Botellas PET transparentes (1-3 litros) — mínimo 2-4 por persona/día
> -   [ ]  Sin etiquetas (o remover etiquetas)
> -   [ ]  Sin rayones profundos
> -   [ ]  Con tapa que selle bien
>
> **Agua:**
>
> -   [ ]  Agua clara (puedes ver a través de ella)
> -   [ ]  Turbidez <30 NTU (idealmente <10 NTU)
> -   [ ]  Pre-filtrada si es necesario
>
> **Ubicación:**
>
> -   [ ]  Superficie con exposición solar directa 6+ horas
> -   [ ]  Preferiblemente reflectora (metal, aluminio, concreto claro)
> -   [ ]  Protegida de sombras (árboles, edificios, nubes de montaña)
>
> ### 🧪 PRUEBA RÁPIDA DE TURBIDEZ
> ```text
> PRUEBA DEL PERIÓDICO:
>
> ┌─────────────────────────────────────────────────────────┐
> │                                                         │
> │   1. Coloca botella llena sobre texto impreso          │
> │                                                         │
> │          ┌───────┐                                      │
> │          │░░░░░░░│                                      │
> │          │░░░░░░░│ ← Botella con agua                  │
> │          │░░░░░░░│                                      │
> │          └───────┘                                      │
> │      ┌─────────────────┐                                │
> │      │ Lorem ipsum     │ ← Periódico/texto impreso     │
> │      │ dolor sit amet  │                                │
> │      │ consectetur...  │                                │
> │      └─────────────────┘                                │
> │                                                         │
> │   2. Mira desde ARRIBA a través del agua               │
> │                                                         │
> │        👁️                                               │
> │         │                                               │
> │         ▼                                               │
> │      ┌───────┐                                          │
> │      │       │                                          │
> │      └───────┘                                          │
> │                                                         │
> │   3. Evalúa:                                            │
> │                                                         │
> │   ✅ Puedes LEER el texto claramente                   │
> │      → Agua apta para SODIS                            │
> │                                                         │
> │   ⚠️ Ves el texto pero borroso                         │
> │      → Límite aceptable, extender tiempo a 8h          │
> │                                                         │
> │   ❌ NO puedes ver el texto                            │
> │      → Agua MUY TURBIA, FILTRAR PRIMERO                │
> │                                                         │
> └─────────────────────────────────────────────────────────┘
> ```

### 🔄 Alternativas por Nivel de Recursos
> [!abstract]- 📊 MATRIZ DE ALTERNATIVAS ALFA/BETA/GAMMA (Expandir)
>
> **Elemento**	**🔵 Alfa (Ideal)**	**🟡 Beta (Limitado)**	**🔴 Gamma (Primitivo)**
> **Botellas**	PET nuevas 1.5-2L transparentes	PET recicladas en buen estado, sin etiqueta	Vidrio transparente claro (más lento)
> **Superficie de exposición**	Lámina de aluminio o metal corrugado	Cartón forrado con papel aluminio	Piedras claras, arena blanca, techo de zinc
> **Soporte inclinado**	Estructura de metal ajustable	Marco de madera con ángulo fijo	Piedras/adobes para inclinar
> **Indicador de tiempo**	Reloj, cronómetro	Reloj de sol marcado	Posición del sol en el cielo
> **Termómetro**	Digital sumergible	De alcohol para cocina	Método del dedo (>50°C no puedes sostener)
> **Pre-filtración**	Filtro cerámico [[NPE-2.5.2]]	Filtro de arena [[NPE-2.5.1]]	Tela doblada 4-8 capas
> **Indicador UV**	Tarjetas indicadoras UV comerciales	Cuentas UV sensibles (cambian color)	Observación de sombras y cielo
> **Almacenamiento**	Refrigerador oscuro	Lugar fresco y oscuro	Bajo tierra, en tinaja de barro
>
> ### 📋 LISTA MÍNIMA PARA EMERGENCIA
>
> Si solo puedes conseguir lo absolutamente mínimo:
>
> > [!abstract]- 📋 KIT SODIS DE EMERGENCIA (Expandir)
>
> ### 🔴 MATERIALES ESENCIALES
>
> **Ítem**	**Cantidad**	**Alternativa si no hay**
> **Botellas PET transparentes**	2-4 por persona	Cualquier botella plástica clara sin color
> **Tela para pre-filtrar**	1 metro	Camiseta, sábana, cualquier tela de algodón
> **Superficie soleada**	Acceso 6+ horas	Cualquier lugar con sol directo
>
> ### 🟡 MATERIALES RECOMENDADOS
>
> **Ítem**	**Beneficio**
> **Superficie reflectora (aluminio, zinc)**	Aumenta radiación UV un 50-100%
> **Recipiente oscuro para almacenamiento**	Previene re-crecimiento bacteriano

## 📊 ÁRBOL DE DECISIÓN SODIS
> [!tip]- 🌳 DIAGRAMA DE DECISIÓN: ¿PUEDO USAR SODIS? (Expandir)
>
> ```
> text ╔══════════════════════════════════════════════════════════════════════════════╗ ║ ÁRBOL DE DECISIÓN: ¿USAR SODIS? ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ ┌─────────────────────┐ ║ ║ │ ¿EL AGUA ESTÁ CLARA │ ║ ║ │ (pasa prueba del │ ║ ║ │ periódico)? │ ║ ║ └──────────┬──────────┘ ║ ║ │ ║ ║ ┌──────────────┴──────────────┐ ║ ║ │ │ ║ ║ SÍ NO ║ ║ │ │ ║ ║ ▼ ▼ ║ ║ ┌───────────────────┐ ┌───────────────────┐ ║ ║ │ ¿Hay botellas PET │ │ PRE-FILTRAR │ ║ ║ │ transparentes │ │ primero usando: │ ║ ║ │ disponibles? │ │ • Tela (4-8 capas)│ ║ ║ └─────────┬─────────┘ │ • Arena/grava │ ║ ║ │ │ • Sedimentación │ ║ ║ ┌──────┴──────┐ │ (2-24 horas) │ ║ ║ │ │ └─────────┬─────────┘ ║ ║ SÍ NO │ ║ ║ │ │ └────────┐ ║ ║ ▼ ▼ │ ║ ║ ┌─────────────┐ ┌─────────────┐ │ ║ ║ │ ¿Habrá SOL │ │ Usar otro │ │ ║ ║ │ DIRECTO │ │ método: │ ¿Ahora está clara? ║ ║ │ por 6+ │ │ • Hervido │ │ ║ ║ │ horas? │ │ • Cloración │ ┌────────┴────────┐ ║ ║ └──────┬──────┘ └─────────────┘ │ │ ║ ║ │ SÍ NO ║ ║ ┌──────┴──────┐ │ │ ║ ║ │ │ │ ▼ ║ ║ SÍ NO/DUDOSO │ ┌─────────────────┐ ║ ║ │ │ │ │ SODIS NO ES │ ║ ║ ▼ ▼ │ │ ADECUADO │ ║ ║ ┌─────────┐ ┌─────────────────┐ │ │ usar HERVIDO │ ║ ║ │ ¿HAY │ │ EVALUACIÓN DEL │ │ └─────────────────┘ ║ ║ │QUÍMICOS │ │ CIELO: │ │ ║ ║ │SOSPECHA?│ │ │ │ ║ ║ └────┬────┘ │☀️ Sol fuerte │ │ ║ ║ │ │ = 6 horas │ │ ║ ║ ┌───┴───┐ │ │ │ ║ ║ │ │ │⛅ Sol parcial │◄─────────────┘ ║ ║ SÍ NO │ = 12-24 horas │ ║ ║ │ │ │ │ ║ ║ ▼ ▼ │☁️ Muy nublado │ ║ ║ ┌───┐ ┌─────┐│ = 48h o usar │ ║ ║ │ ✖ │ │ ✓ ││ otro método │ ║ ║ │NO │ │USAR ││ │ ║ ║ │USA│ │SODI │└────────┬────────┘ ║ ║ │SOD│ │ S │ │ ║ ║ └───┘ └──┬──┘ │ ║ ║ ▼ │ │ ║ ║ Destila- │ ▼ ║ ║ ción │ ╔═══════════════════════════════════╗ ║ ║ └──►║ PROCEDER CON mermaid ║ ║ ║ ║ Ver procedimiento abajo ║ ║ ║ ╚═══════════════════════════════════╝ ║ ║ ║ ╚══════════════════════════════════════════════════════════════════════════════╝
> ```
>
> ### Versión en formato SODIS:
>
> ```mermaid
> flowchart TB
>     start{{"¿Agua clara?<br>(prueba periódico)"}}
>     bottles{{"¿Botellas PET<br>transparentes?"}}
>     sun{{"¿Sol directo<br>6+ horas?"}}
>     chemicals{{"¿Sospecha de<br>químicos?"}}
>     prefilter["PRE-FILTRAR<br>(tela, arena,<br>sedimentación)"]
>     clear_now{{"¿Ahora clara?"}}
>
>     sodis["✅ USAR SODIS"]
>     hervido["⚠️ Usar HERVIDO"]
>     destilacion["🔴 Usar DESTILACIÓN"]
>     no_sodis["❌ SODIS no adecuado<br>usar otro método"]
>
>     start -->|SÍ| bottles
>     start -->|NO| prefilter
>     prefilter --> clear_now
>     clear_now -->|SÍ| bottles
>     clear_now -->|NO| no_sodis
>
>     bottles -->|SÍ| sun
>     bottles -->|NO| hervido
>
>     sun -->|SÍ| chemicals
>     sun -->|"NO/Dudoso"| hervido
>
>     chemicals -->|SÍ| destilacion
>     chemicals -->|NO| sodis
>
>     style sodis fill:#90EE90
>     style hervido fill:#FFFFE0
>     style destilacion fill:#F08080
>     style no_sodis fill:#D3D3D3
> ```

## ☀️ DATOS DE RADIACIÓN SOLAR EN ECUADOR
> [!info]- 📊 RADIACIÓN UV POR REGIÓN Y ÉPOCA (Expandir)
>
> ### MAPA DE RADIACIÓN UV EN ECUADOR
> ```
> text ╔══════════════════════════════════════════════════════════════════════════════╗ ║ ÍNDICE UV TÍPICO POR REGIÓN ║ ║ (Escala 0-11+, OMS) ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ COLOMBIA ║ ║ ───────────────────────────────────────── ║ ║ ║ ║ ┌─────────────────────────────────────┐ ║ ║ │ ESMERALDAS CARCHI │ ║ ║ │ UV: 11-14 │ UV: 12-16 │ ← Muy Alto (altitud) ║ ║ ░░░░░│ (Costa) │ (Sierra) │ ║ ║ ░░░░░├──────────────────┴────────────────┤ ║ ║ OCÉANO │ MANABÍ │ PICHINCHA │ ║ ║ PACÍFICO│ UV: 11-14 │ QUITO UV: 14-18 │ ← Extremo (2800m+) ║ ║ ░░░░░│ │ │ ║ ║ ░░░░░├──────────────┼────────────────────┤ ORIENTE/AMAZONÍA ║ ║ ░░░░░│ GUAYAS │ TUNGURAHUA │ UV: 10-13 ║ ║ ░░░░░│ GUAYAQUIL │ AMBATO UV:14-17 │ (nubosidad frecuente) ║ ║ ░░░░░│ UV: 11-14 │ │ ║ ║ ░░░░░├──────────────┴────────────────────┤ ║ ║ ░░░░░│ EL ORO │ LOJA │ ║ ║ ░░░░░│ UV: 11-13 │ UV: 12-16 │ ║ ║ └──────────────┴────────────────────┘ ║ ║ PERÚ ║ ║ ║ ║ LEYENDA DE ÍNDICE UV: ║ ║ ┌────────────────────────────────────────────────────────────────────────┐ ║ ║ │ 1-2 │ 3-5 │ 6-7 │ 8-10 │ 11+ │ 14+ │ ║ ║ │ Bajo │Moderado│ Alto │MuyAlto│ Extremo │ Ultra-Extremo │ ║ ║ │ ░░░░ │ ▒▒▒▒ │ ▓▓▓▓ │ ████ │ ████████ │ ████████████ │ ║ ║ │ │ │ │ │ (Ecuador!) │ (Páramos!) │ ║ ║ └────────────────────────────────────────────────────────────────────────┘ ║ ║ ║ ║ ECUADOR TIENE UNO DE LOS ÍNDICES UV MÁS ALTOS DEL MUNDO ║ ║ Por: ubicación ecuatorial + altitud andina ║ ║ ║ ╚══════════════════════════════════════════════════════════════════════════════╝
> ```
>
> ### TABLA DE TIEMPOS SODIS POR REGIÓN Y CONDICIÓN
>
> > [!info]- 📊 TIEMPOS SODIS POR REGIÓN DE ECUADOR (Expandir)
> >
> > **Región**	**Altitud (msnm)**	**UV Típico**	**Sol Fuerte**	**Sol Parcial**	**Nublado**	**Mejor Época**
> > **Costa Norte (Esmeraldas)**	0-200	11-14	5h	10h	48h+	Jun-Nov
> > **Costa Central (Manabí)**	0-300	11-14	5h	10h	48h+	Jun-Nov
> > **Costa Sur (Guayas)**	0-50	11-14	5h	10h	48h+	Jun-Nov
> > **Sierra Norte (Carchi)**	2500-3500	12-16	4h	8h	24-48h	Jun-Sep
> > **Sierra Central (Quito)**	2800	14-18	4h	8h	24-48h	Jun-Sep
> > **Sierra Central (Ambato)**	2500-3000	14-17	4h	8h	24-48h	Jun-Sep
> > **Sierra Sur (Loja)**	2000-2500	12-16	5h	10h	24-48h	Jun-Nov
> > **Páramo (+4000m)**	4000+	16-20	3h	6h	24h	Todo año (mañanas)
> > **Amazonía Norte**	200-500	10-13	6h	12h	48h+	Nov-Feb
> > **Amazonía Sur**	500-1000	10-13	6h	12h	48h+	Nov-Feb
> > **Galápagos**	0-500	13-16	4h	8h	24h	Todo el año
>
> ### INTERPRETACIÓN PARA SODIS
>
> **Índice UV**	**Tiempo SODIS recomendado**	**Eficacia**
> **6-8**	6-8 horas	✅ Buena
> **9-11**	5-6 horas	✅ Muy buena
> **12-14**	4-5 horas	✅ Excelente
> **15+**	3-4 horas	✅ Óptima (páramos de Ecuador)
>
> **🏆 VENTAJA ECUADOR:** Por nuestra ubicación en la línea ecuatorial y altitud andina, el SODIS es EXCEPCIONALMENTE EFECTIVO aquí comparado con otros países.

> [!example]- 🖼️ IMAGEN 2: Mapa UV de Ecuador
>
> ![](Pasted%20image%2020260107004713.png)

## 📋 PROCEDIMIENTO
### Fase 1: PREPARACIÓN DE MATERIALES
> [!note]- ⏱️ Tiempo estimado: 10-15 minutos

#### 🧴 PASO 1.1: Selección y Preparación de Botellas
> [!warning]- 📋 CRITERIOS DE SELECCIÓN DE BOTELLAS (Expandir)
>
> ### TIPOS DE BOTELLAS — QUÉ SIRVE Y QUÉ NO
> ```
> text ╔══════════════════════════════════════════════════════════════════════════════╗ ║ GUÍA DE SELECCIÓN DE BOTELLAS ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ ✅ APTAS PARA SODIS: ║ ║ ─────────────────── ║ ║ ║ ║ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ║ ║ │ │ │ │ │ │ │ │ ║ ║ │ ┌───┐ │ │ ┌───┐ │ │ ┌───┐ │ │ ┌───┐ │ ║ ║ │ │ │ │ │ │ │ │ │ │ │ │ │ │ │ │ ║ ║ │ │ │ │ │ / \ │ │ │ │ │ │ │ │ │ ║ ║ │ │ │ │ │ │ │ │ │ │ │ │ │ / \ │ ║ ║ │ └───┘ │ │ └───────┘ │ │ └───────┘ │ │ └───────┘ │ ║ ║ │ │ │ │ │ │ │ │ ║ ║ │ PET 500ml │ │ PET 1.5L │ │ PET 2L │ │ PET 3L │ ║ ║ │ ✅ Ideal │ │ ✅ Ideal │ │ ✅ Buena │ │ ⚠️ Límite │ ║ ║ └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘ ║ ║ ║ ║ CARACTERÍSTICAS REQUERIDAS: ║ ║ • Material: PET (código ♳ 1 en la base) ║ ║ • Color: TRANSPARENTE (completamente claro) ║ ║ • Estado: Sin rayones profundos, sin opacidad ║ ║ • Tamaño: 0.5L a 3L máximo (más grande = menos penetración UV) ║ ║ • Forma: Preferible cilíndrica o ligeramente ovalada ║ ║ ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ ❌ NO APTAS PARA SODIS: ║ ║ ────────────────────── ║ ║ ║ ║ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ║ ║ │ ▓▓▓▓▓▓▓▓▓ │ │ ░░░░░░░░░ │ │ ████████ │ │ ╱╱╱╱╱╱╱╱╱ │ ║ ║ │ ▓▓▓▓▓▓▓▓▓ │ │ ░░░░░░░░░ │ │ ████████ │ │ ╱╱╱╱╱╱╱╱╱ │ ║ ║ │ ▓▓▓▓▓▓▓▓▓ │ │ ░░░░░░░░░ │ │ ████████ │ │ ╱╱╱╱╱╱╱╱╱ │ ║ ║ │ ▓▓▓▓▓▓▓▓▓ │ │ ░░░░░░░░░ │ │ ████████ │ │ ╱╱╱╱╱╱╱╱╱ │ ║ ║ │ │ │ │ │ │ │ │ ║ ║ │ VERDE │ │ AZUL │ │ OPACA │ │ RAYADA │ ║ ║ │ ❌ Bloquea │ │ ❌ Bloquea │ │ ❌ Bloquea │ │ ❌ Reduce │ ║ ║ │ UV │ │ UV │ │ UV │ │ UV │ ║ ║ └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘ ║ ║ ║ ║ TAMBIÉN RECHAZAR: ║ ║ • Botellas de vidrio oscuro (cerveza, vino) ║ ║ • Galones/bidones grandes (>5L) — muy gruesos ║ ║ • Botellas con etiquetas que no se puedan remover ║ ║ • Plástico PVC (código ♵ 3) — libera químicos ║ ║ • Botellas que tuvieron químicos/detergentes ║ ║ ║ ╚══════════════════════════════════════════════════════════════════════════════╝
> ```
>
> ### CÓMO IDENTIFICAR BOTELLAS PET
> ```text
> BUSCAR EN LA BASE DE LA BOTELLA:
>
>          ┌─────────────────┐
>          │                 │
>          │    ♳           │
>          │    1            │ ← Número 1 dentro del
>          │   PET           │   triángulo de reciclaje
>          │  o PETE         │
>          │                 │
>          └─────────────────┘
>
> ✅ Si dice "1", "PET" o "PETE" → APTA
> ❌ Si dice otro número → NO USAR
> ```
>
> ### VIDA ÚTIL DE LAS BOTELLAS
>
> **Condición de la botella**	**Uso recomendado**	**Acción**
> **Nueva, sin uso previo**	✅ Ideal, hasta 6-12 meses de uso	Usar
> **Usada, buen estado, clara**	✅ Buena, 3-6 meses	Usar
> **Ligeramente rayada**	⚠️ Aceptable, 1-2 meses más	Usar con precaución
> **Muy rayada, opaca**	❌ Reducción significativa de UV	Reemplazar
> **Deformada por calor**	❌ Estructura comprometida	Descartar
> **Olor residual**	❌ Contaminación posible	Descartar

> [!example]- 🖼️ IMAGEN 3: Selección de Botellas Correctas vs Incorrectas
>
> ![](Pasted%20image%2020260106235329.png)

#### 🧹 PASO 1.2: Limpieza de Botellas
> [!tip]- 📋 PROTOCOLO DE LIMPIEZA DE BOTELLAS (Expandir)
>
> ### PROCEDIMIENTO DE LIMPIEZA
> ```text
> PASO 1: REMOVER ETIQUETAS ─────────────────────────
>
>      ANTES                 DESPUÉS
> ┌─────────────┐        ┌─────────────┐
> │ ╔═════════╗ │        │             │
> │ ║ ETIQUETA║ │   →    │             │
> │ ║  MARCA  ║ │        │    LIMPIA   │
> │ ╚═════════╝ │        │             │
> └─────────────┘        └─────────────┘
>
> Métodos para remover:
> • Remojar en agua tibia 10-15 min, luego pelar
> • Frotar con aceite vegetal para residuos de pegamento
> • Raspar suavemente con uña o plástico (NO metal)
>
>
> PASO 2: LAVAR INTERIOR
> ──────────────────────
>
> 1. Enjuagar 3 veces con agua limpia
> 2. Si hay residuos, añadir puñado de arena/arroz + agua
> 3. Agitar vigorosamente
> 4. Enjuagar hasta que salga clara
>
>      ┌───────┐
>      │ ~~~~~ │  ← Agua + arena
>      │ ooooo │
>      │ ~~~~~ │  Agitar fuerte
>      │ ooooo │
>      └───────┘
>          ↓
>      ┌───────┐
>      │       │
>      │       │  ← Enjuagar
>      │       │     3 veces
>      │       │
>      └───────┘
>
>
> PASO 3: VERIFICAR LIMPIEZA
> ──────────────────────────
>
> • Oler interior — NO debe tener olor
> • Mirar a contraluz — NO debe tener residuos
> • Llenar con agua limpia y vaciar — debe escurrir claro
> ```
>
> ### ⚠️ IMPORTANTE: NO USAR JABÓN
> ```
> text
>
> ```
> ┌─────────────────────────────────────────────────────────────────┐
> └─────────────────────────────────────────────────────────────────┘
> ```
> ```

### Fase 2: PREPARACIÓN DEL AGUA
> [!note]- ⏱️ Tiempo estimado: 5-30 minutos (según turbidez)

#### 🔍 PASO 2.1: Evaluación de Turbidez
> [!abstract]- 📋 MÉTODOS DE EVALUACIÓN DE TURBIDEZ (Expandir)
>
> ### MÉTODO 1: PRUEBA DEL PERIÓDICO (Estándar)
> ```text
> PROCEDIMIENTO:
>
> 1. Llenar botella con agua a evaluar
>
> 2. Colocar sobre texto impreso
>
>          ┌───────┐
>          │░░░░░░░│ ← Botella llena
>          │░░░░░░░│
>          │░░░░░░░│
>          └───────┘
>      ┌─────────────────┐
>      │ Este es un texto│ ← Periódico o libro
>      │ de prueba para  │
>      │ verificar turbi-│
>      │ dez del agua... │
>      └─────────────────┘
>
> 3. Mirar desde ARRIBA a través del agua
>
>          👁️
>           │
>           ▼
>      ┌───────┐
>      │       │
>      └───────┘
>
> 4. Evaluar según tabla:
> ```
>
> **Lo que ves**	**Turbidez (NTU)**	**¿Apto para SODIS?**	**Acción**
> **Texto perfectamente legible**	<10 NTU	✅ SÍ	Proceder
> **Texto legible pero algo borroso**	10-20 NTU	✅ SÍ	Proceder, agregar 2h
> **Texto apenas visible**	20-30 NTU	⚠️ LÍMITE	Pre-filtrar recomendado
> **No se ve el texto**	>30 NTU	❌ NO	Pre-filtrar obligatorio
>
> ### MÉTODO 2: PRUEBA DE LA MANO (Campo)
> ```text
> PROCEDIMIENTO:
>
> 1. Llenar vaso transparente o botella cortada
>
> 2. Colocar mano abierta debajo del recipiente
>
>          ┌───────┐
>          │░░░░░░░│ ← Agua a evaluar
>          │░░░░░░░│
>          └───────┘
>             ✋     ← Tu mano debajo
>
> 3. Mirar desde arriba
> ```
>
> **Lo que ves**	**Turbidez aproximada**	**Decisión**
> **Líneas de la palma claramente visibles**	<10 NTU	✅ Proceder
> **Líneas visibles pero borrosas**	10-30 NTU	⚠️ Precaución
> **Solo se ve forma de mano, no líneas**	30-50 NTU	❌ Pre-filtrar
> **No se distingue la mano**	>50 NTU	❌ Filtrar + sedimentar
>
> ### MÉTODO 3: PRUEBA DEL SOL (Rápida)
> ```text
> Sostener botella hacia el sol:
>
>              ☀️
>              │
>              ▼
>          ┌───────┐
>          │       │
>          │       │
>          └───────┘
>              │
>              ▼
>             👁️
>
> ✅ Si ves el disco del sol claramente → Agua OK
> ⚠️ Si ves luz difusa pero no disco → Límite
> ❌ Si no distingues dónde está el sol → Muy turbia
> ```
>
>> [!example]- 🖼️ IMAGEN 3: Prueba de Turbidez del Periódico
>>
>> ![](Pasted%20image%2020260106235930.png)

#### 💧 PASO 2.2: Pre-filtración (Si es Necesario)
> [!warning]- 📋 MÉTODOS DE PRE-FILTRACIÓN RÁPIDA (Expandir)
>
> ### OPCIÓN A: FILTRACIÓN CON TELA (Más Rápido)
> ```text
> MATERIALES: • Tela de algodón limpia (camiseta, sábana, pañal) • Recipiente para recolectar
>
> PROCEDIMIENTO:
>
>          Agua turbia
>              │
>              ▼
>     ╭───────────────────╮
>     │ ░░░░░░░░░░░░░░░░░ │ ← Tela doblada
>     │ ░░░░░░░░░░░░░░░░░ │   4-8 capas
>     │ ░░░░░░░░░░░░░░░░░ │
>     ╰─────────┬─────────╯
>               │
>               ▼
>          ┌─────────┐
>          │ ○ ○ ○ ○ │ ← Agua menos turbia
>          │ ○ ○ ○ ○ │
>          └─────────┘
>
> NÚMERO DE CAPAS VS EFECTIVIDAD:
>
> │ 2 capas  │ Remueve partículas grandes │
> │ 4 capas  │ Remueve partículas medianas │ ← Mínimo recomendado
> │ 8 capas  │ Remueve partículas finas │ ← Ideal
> │ 16 capas │ Casi como filtro de arena │ ← Flujo muy lento
> ```
>
> **Efectividad:**
>
> -   Reduce turbidez 50-80%
> -   Tiempo: 5-10 minutos por litro
> -   **IMPORTANTE:** Esto NO purifica, solo aclara el agua para SODIS
>
> ### OPCIÓN B: SEDIMENTACIÓN (Más Efectivo, Más Lento)
> ```text
> PROCEDIMIENTO:
>
> 1. Verter agua turbia en recipiente alto
>
>      ┌───────────┐
>      │░░░░░░░░░░░│ ← Agua turbia
>      │░░░░░░░░░░░│   uniformemente
>      │░░░░░░░░░░░│
>      │░░░░░░░░░░░│
>      └───────────┘
>
> 2. Dejar reposar SIN MOVER
>    • Mínimo: 2 horas
>    • Ideal: 12-24 horas
>
> 3. Después del reposo:
>
>      ┌───────────┐
>      │           │ ← Agua clara
>      │   CLARA   │   (usar esta)
>      │           │
>      ├───────────┤
>      │▓▓▓▓▓▓▓▓▓▓▓│ ← Sedimento
>      └───────────┘   (descartar)
>
> 4. Extraer agua clara SIN PERTURBAR sedimento
>    • Usar manguera/sifón
>    • O inclinar muy suavemente
>    • Dejar 10-20% del fondo sin usar
> ```
>
> **Tiempo de sedimentación según partículas:**
>
> **Tipo de partícula**	**Tiempo para sedimentar**
> **Arena gruesa**	1-2 minutos
> **Arena fina**	30-60 minutos
> **Limo**	2-4 horas
> **Arcilla**	12-24 horas
> **Arcilla coloidal**	24-48 horas (puede requerir floculante)
>
> ### OPCIÓN C: FLOCULACIÓN NATURAL (Para Agua Muy Turbia)
> ```text
> MATERIALES NATURALES QUE FUNCIONAN:
>
> ┌─────────────────────────────────────────────────────────────┐
> │                                                             │
> │  🌱 MORINGA (Moringa oleifera)                             │
> │     • Semillas secas molidas                               │
> │     • 1-2 semillas por litro de agua                       │
> │     • Agitar 5 min, dejar reposar 1-2 horas               │
> │     • MUY efectiva, disponible en Ecuador                  │
> │                                                             │
> │  🌵 TUNA/NOPAL (Opuntia ficus-indica)                      │
> │     • Mucílago (baba) de penca cortada                     │
> │     • 1 cucharada de mucílago por litro                    │
> │     • Mezclar bien, dejar 30-60 min                        │
> │     • Común en Sierra ecuatoriana                          │
> │                                                             │
> │  🧂 ALUMBRE (Sulfato de Aluminio)                          │
> │     • Piedra de alumbre de farmacia                        │
> │     • Frotar en el agua turbia                             │
> │     • 1g por 5 litros aproximadamente                      │
> │     • Dejar reposar 30 min                                 │
> │                                                             │
> └─────────────────────────────────────────────────────────────┘
> ```

#### 🫧 PASO 2.3: Oxigenación del Agua
> [!tip]- 💡 PASO CRÍTICO QUE MUCHOS OLVIDAN
>
> **Agitar la botella ANTES de exponerla al sol aumenta la eficacia del SODIS significativamente.**
>
> La oxigenación genera más especies reactivas de oxígeno que matan patógenos.
>
> [!abstract]- 📋 TÉCNICA DE OXIGENACIÓN (Expandir)
>
> ### PROCEDIMIENTO DE OXIGENACIÓN
> ```text
> PASO 1: Llenar botella hasta 3/4
>
>      ┌───────┐
>      │       │ ← Espacio de aire (1/4)
>      │░░░░░░░│
>      │░░░░░░░│ ← Agua (3/4)
>      │░░░░░░░│
>      └───────┘
>
> PASO 2: Cerrar bien la tapa
>
>      ┌─●─────┐
>      │       │
>      │░░░░░░░│
>      │░░░░░░░│
>      │░░░░░░░│
>      └───────┘
>
> PASO 3: Agitar vigorosamente 20-30 segundos
>
>        ↔ ↔ ↔ ↔
>      ┌───────┐
>      │~~~~~~~│
>      │~○~○~○~│ ← Burbujas de aire
>      │~~~~~~~│   mezclándose
>      │~○~○~○~│
>      └───────┘
>
> PASO 4: Completar llenado y cerrar
>
>      ┌─●─────┐
>      │░░░░░░░│ ← Llena hasta
>      │░░░░░░░│   casi arriba
>      │░░░░░░░│
>      │░░░░░░░│
>      └───────┘
> ```
>
> ### ¿POR QUÉ FUNCIONA?
> ```mermaid
> flowchart LR
> A[Agitar botella] --> B[Oxígeno se disuelve<br>en el agua]
> B --> C[UV-A activa<br>el oxígeno]
> C --> D[Se forman ROS<br>Radicales libres]
> D --> E[ROS destruyen<br>membranas de<br>patógenos]
> E --> F[💀 Muerte<br>microbiana]
> ```
>
> ### DIFERENCIA EN EFICACIA
>
> **Condición**	**Tiempo para 99.9% eliminación**
> **Agua SIN oxigenar**	6-8 horas
> **Agua OXIGENADA**	4-6 horas
> **Agua oxigenada + reflector**	3-4 horas

> [!example]- 🖼️ IMAGEN 4: Técnica de Oxigenación
>
> ![](Pasted%20image%2020260107000144.png)

### Fase 3: EXPOSICIÓN SOLAR
> [!note]- ⏱️ Tiempo: 6-48 horas según condiciones

#### ☀️ PASO 3.1: Selección del Lugar de Exposición
> [!abstract]- 📋 CRITERIOS PARA ELEGIR UBICACIÓN (Expandir)
>
> ### UBICACIÓN IDEAL
> ```text
> VISTA EN PLANTA DEL SITIO IDEAL:
>
>                N
>                ↑
>     ┌──────────────────────┐
>     │                      │
>     │   ☀️ SOL TODO EL DÍA │
>     │                      │
>     │  ┌────────────────┐  │
>     │  │  ○  ○  ○  ○    │  │ ← Botellas en
>     │  │  ○  ○  ○  ○    │  │   superficie
>     │  │  ○  ○  ○  ○    │  │   reflectora
>     │  └────────────────┘  │
>     │                      │
> W ←─┼──────────────────────┼─→ E
>     │    SIN SOMBRAS       │
>     │                      │
>     └──────────────────────┘
>                ↓
>                S
>
> REQUISITOS:
> ✅ Sol directo desde ~9:00 hasta ~15:00 mínimo
> ✅ Sin sombras de árboles, edificios, montañas
> ✅ Superficie reflectora debajo
> ✅ Protegido de ser movido/robado
> ✅ Lejos de animales que puedan tumbar
> ```
>
> ### TIPOS DE SUPERFICIE — EFECTIVIDAD
>
> **Superficie**	**Reflexión UV**	**Aumento Eficacia**	**Disponibilidad Ecuador**
> **Lámina de aluminio**	Muy alta	+75-100%	Cocinas, empaques
> **Metal corrugado (zinc)**	Alta	+50-75%	Techos rurales, muy común
> **Papel aluminio sobre cartón**	Alta	+50-75%	Fácil de hacer
> **Concreto claro**	Media	+25-40%	Veredas, patios
> **Arena blanca**	Media	+20-35%	Playas, ríos
> **Piedra clara**	Media-Baja	+15-25%	Sierra, común
> **Techo de teja**	Baja	+10-15%	Casas tradicionales
> **Tierra oscura**	Muy baja	+5%	Evitar
> **Pasto/vegetación**	Casi nula	0%	❌ No usar
>
> ### DIAGRAMA DE CONFIGURACIÓN CON REFLECTOR
> ```text
> VISTA LATERAL:
>
>                      ☀️ Sol
>                     ╱  │  ╲
>                   ╱    │    ╲
>                 ╱      │      ╲
>           Rayos╱       │       ╲Rayos
>          directos      │        directos
>               ╱        ▼          ╲
>              ╱    ┌─────────┐      ╲
>             ╱     │ BOTELLA │       ╲
>            ╱      │  ○○○○○  │        ╲
> ══════════════════════════════════════════ ← Superficie
>             ↑           ↑          ↑        reflectora
>             │           │          │
>         Rayos       Rayos      Rayos
>       reflejados  reflejados  reflejados
>             │           │          │
>             └─────→ BOTELLA ←──────┘
>
> RESULTADO: La botella recibe UV por ARRIBA + por ABAJO
>            = Casi el DOBLE de radiación UV
> ```

#### 📐 PASO 3.2: Posicionamiento de las Botellas
> [!tip]- 📋 TÉCNICAS DE POSICIONAMIENTO (Expandir)
>
> ### POSICIÓN HORIZONTAL vs VERTICAL
> ```text
> HORIZONTAL (✅ RECOMENDADO):
>
>           ☀️
>           │
>           ▼
> ┌─────────────────────────────┐
> │ ○ ○ ○ ○ ○ ○ ○ ○ ○ ○ ○ ○ ○  │ ← Mayor superficie
> │                             │   expuesta al sol
> └─────────────────────────────┘
> ════════════════════════════════
>        Superficie reflectora
>
> Ventajas:
> • Mayor área recibe sol directo
> • Menor profundidad = mejor penetración UV
> • Estable, no se cae
>
>
> VERTICAL (⚠️ Solo si no hay espacio):
>
>      ☀️
>      │
>      ▼
> ┌─────────┐
> │ ░░░░░░░ │ ← Menor superficie
> │ ░░░░░░░ │   expuesta
> │ ░░░░░░░ │
> │ ░░░░░░░ │
> │ ░░░░░░░ │
> └─────────┘
>
> Desventajas:
> • Menor área recibe sol
> • UV debe penetrar más profundo
> • Requiere +2 horas extra
> ```
>
> ### INCLINACIÓN ÓPTIMA HACIA EL SOL
> ```text
> EN ECUADOR (LATITUD 0°):
>
> El sol pasa casi vertical todo el año.
> Inclinación óptima: HORIZONTAL o muy leve inclinación
>
>                ☀️ (Sol casi vertical en Ecuador)
>                │
>                │
>                ▼
>          ═══════════════
>          │ ○ ○ ○ ○ ○ ○ │ ← Horizontal = óptimo
>          ═══════════════
>
>
> EN SIERRA CON MONTAÑAS AL ESTE:
>
> Si hay montaña que bloquea sol de la mañana,
> inclinar ligeramente hacia el OESTE:
>
>                     ☀️
>                   ╱
>                 ╱
>          ══════════════╲
>          │ ○ ○ ○ ○ ○ ○  ╲ ← Inclinación 10-15°
>          ══════════════════
> ```
>
> ### SEPARACIÓN ENTRE BOTELLAS
> ```text
> CORRECTO:
>
> ┌───┐    ┌───┐    ┌───┐    ┌───┐
> │ ○ │    │ ○ │    │ ○ │    │ ○ │
> └───┘    └───┘    └───┘    └───┘
>   ←──5cm──→
>
> Las botellas no se hacen sombra entre sí
>
>
> INCORRECTO:
>
> ┌───┐┌───┐┌───┐┌───┐
> │ ○ ││░░░││░░░││ ○ │ ← Sombra = menos UV
> └───┘└───┘└───┘└───┘
>
> Botellas muy juntas se hacen sombra
> ```

> [!example]- 🖼️ IMAGEN 5: Configuración Correcta de Exposición Solar
>
> ![](Pasted%20image%2020260107002303.png)

#### ⏱️ PASO 3.3: Tiempos de Exposición
> [!danger]- 📋 TABLA DE TIEMPOS DE EXPOSICIÓN — MEMORIZAR (Expandir)
>
> ### TIEMPOS SEGÚN CONDICIÓN DEL CIELO
> ```
> text ╔══════════════════════════════════════════════════════════════════════════════╗ ║ TIEMPOS DE EXPOSICIÓN SODIS ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ ☀️ SOL FUERTE / CIELO DESPEJADO ║ ║ ──────────────────────────────── ║ ║ ║ ║ ════════════════════════════════════════════ ║ ║ ║ TIEMPO MÍNIMO: 6 HORAS ║ ║ ║ ║ (de sol continuo, ~9:00 a 15:00) ║ ║ ║ ════════════════════════════════════════════ ║ ║ ║ ║ Condiciones: ║ ║ • Cielo azul, sin nubes o <25% de nubes ║ ║ • Se pueden ver sombras definidas en el suelo ║ ║ • Temperatura ambiente >25°C ║ ║ ║ ║ En Ecuador (por alta UV): Puede ser suficiente 4-5 horas ║ ║ en altitud >2500m con cielo totalmente despejado ║ ║ ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ ⛅ SOL PARCIAL / NUBES INTERMITENTES ║ ║ ───────────────────────────────────── ║ ║ ║ ║ ════════════════════════════════════════════ ║ ║ ║ TIEMPO MÍNIMO: 12-24 HORAS ║ ║ ║ ║ (puede requerir 2 días) ║ ║ ║ ════════════════════════════════════════════ ║ ║ ║ ║ Condiciones: ║ ║ • 25-75% del cielo con nubes ║ ║ • Sol aparece y desaparece ║ ║ • Sombras visibles pero difusas ║ ║ ║ ║ Estrategia: Dejar 2 días completos ║ ║ ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ ☁️ MUY NUBLADO / CIELO GRIS ║ ║ ──────────────────────────────── ║ ║ ║ ║ ════════════════════════════════════════════ ║ ║ ║ TIEMPO MÍNIMO: 48 HORAS ║ ║ ║ ║ O usar método alternativo ║ ║ ║ ════════════════════════════════════════════ ║ ║ ║ ║ Condiciones: ║ ║ • >75% del cielo cubierto ║ ║ • No se ve el disco solar ║ ║ • No hay sombras definidas ║ ║ ║ ║ ⚠️ RECOMENDACIÓN: En estas condiciones, preferir: ║ ║ • Hervido [[NPE-2.5.4]] ║ ║ • Cloración [[NPE-2.5.5]] ║ ║ ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ 🌧️ LLUVIA / TORMENTA ║ ║ ───────────────────── ║ ║ ║ ║ ════════════════════════════════════════════ ║ ║ ║ ❌ SODIS NO ES VIABLE ║ ║ ║ ║ Usar método alternativo ║ ║ ║ ════════════════════════════════════════════ ║ ║ ║ ╚══════════════════════════════════════════════════════════════════════════════╝
> ```
>
> ### DIAGRAMA DE DECISIÓN DE TIEMPOS
> ```mermaid
> flowchart TB
> start{{"Observar el cielo<br>al mediodía"}}
>
> sol_fuerte["☀️ SOL FUERTE<br>Sombras definidas<br>Cielo azul >75%"]
> sol_parcial["⛅ SOL PARCIAL<br>Nubes intermitentes<br>Cielo 25-75% nubes"]
> nublado["☁️ MUY NUBLADO<br>Sin sombras definidas<br>>75% nubes"]
> lluvia["🌧️ LLUVIA<br>No hay sol"]
>
> t6["⏱️ 6 HORAS<br>(4-5h en páramo)"]
> t12["⏱️ 12-24 HORAS<br>(2 días)"]
> t48["⏱️ 48 HORAS<br>o cambiar método"]
> otro["🔄 USAR OTRO<br>MÉTODO<br>(Hervido/Cloro)"]
>
> start --> sol_fuerte
> start --> sol_parcial
> start --> nublado
> start --> lluvia
>
> sol_fuerte --> t6
> sol_parcial --> t12
> nublado --> t48
> lluvia --> otro
>
> style t6 fill:#90EE90
> style t12 fill:#FFFFE0
> style t48 fill:#FFD700
> style otro fill:#F08080
> ```
>
> ### TABLA RESUMEN POR REGIÓN DE ECUADOR
>
> **Región**	**Época Seca**	**Época Lluviosa**	**Recomendación**
> **Costa**	6h (Jun-Nov)	12-24h o hervir (Dic-May)	SODIS excelente en verano
> **Sierra**	4-6h (Jun-Sep)	12-24h o hervir (Oct-May)	Aprovechar mañanas despejadas
> **Amazonía**	6-8h (Nov-Feb)	Hervir preferible (Mar-Oct)	SODIS solo como complemento
> **Galápagos**	4-6h (todo año)	6-8h (Feb-Abr)	SODIS ideal todo el año
> **Páramo >4000m**	3-4h	6-8h	UV extrema, muy efectivo

> [!example]- 🖼️ IMAGEN 6: Tabla de Tiempos Según Cielo
>
> ![](Pasted%20image%2020260107003227.png)

#### 🌡️ PASO 3.4: Monitoreo Durante Exposición
> [!tip]- 📋 QUÉ VERIFICAR DURANTE LA EXPOSICIÓN (Expandir)
>
> ### CHECKLIST DE MONITOREO
>
> -   [ ]  **Cada 2 horas:**
>     -   [ ]  ¿Las botellas siguen en sol directo? (no han caído sombras)
>     -   [ ]  ¿Ninguna botella se ha caído o movido?
>     -   [ ]  ¿Las tapas siguen bien cerradas?
> -   [ ]  **Al mediodía (sol más fuerte):**
>     -   [ ]  ¿El cielo sigue despejado?
>     -   [ ]  ¿Se ven sombras definidas?
>     -   [ ]  Si hay nubes, ajustar tiempo de exposición
> -   [ ]  **Opcional — Verificar temperatura:**
>     -   [ ]  ¿La botella está caliente al tacto?
>     -   [ ]  Si no puedes sostenerla 3 segundos → >50°C ✅ Excelente
>
> ### INDICADOR DE TEMPERATURA SIN TERMÓMETRO
> ```text
> PRUEBA DE LA MANO:
>
> Sostener la botella con la mano:
>
> ┌───────────────────────────────────────────────────────────┐
> │                                                           │
> │  Puedes sostener indefinidamente                          │
> │  → Temperatura <40°C                                      │
> │  → Solo UV actuando                                       │
> │  → Tiempo completo requerido (6h)                         │
> │                                                           │
> │  Incómodo después de 10 segundos                          │
> │  → Temperatura ~45-50°C                                   │
> │  → UV + calor moderado                                    │
> │  → Buen progreso                                          │
> │                                                           │
> │  No puedes sostener más de 3 segundos                     │
> │  → Temperatura >50°C                                      │
> │  → Sinergia UV+calor activa ✅                            │
> │  → Tiempo puede reducirse a 4h                            │
> │                                                           │
> │  Quema inmediatamente                                     │
> │  → Temperatura >60°C                                      │
> │  → Pasteurización posible                                 │
> │  → ¡Excelente! 3h pueden ser suficientes                  │
> │                                                           │
> └───────────────────────────────────────────────────────────┘
> ```
>
> ### SEÑALES DE QUE ALGO ESTÁ MAL
>
> **Observación**	**Problema**	**Acción**
> **Sombra cubre botellas**	Árbol/edificio bloquea sol	Mover botellas, reiniciar conteo
> **Botella se cayó/abrió**	Posible contaminación	Descartar agua, reiniciar
> **Nubes cubrieron cielo**	UV reducida	Extender tiempo o dejar otro día
> **Botella se ve turbia**	Sedimento se removió	Agua no estaba bien clara
> **Tapa se aflojó**	Sellado comprometido	Verificar, ajustar, vigilar

### Fase 4: POST-EXPOSICIÓN Y ALMACENAMIENTO
> [!note]- ⏱️ Tiempo estimado: 5-10 minutos

#### ✅ PASO 4.1: Verificación de Tratamiento Completo
> [!warning]- 📋 CHECKLIST ANTES DE RETIRAR LAS BOTELLAS (Expandir)
>
> ### VERIFICACIÓN OBLIGATORIA
>
> Antes de considerar el agua como tratada, confirmar:
>
> -   [ ]  **Tiempo cumplido según condiciones:**
>
> **Condición del día**	**Tiempo mínimo cumplido**
> **☀️ Sol fuerte continuo**	≥6 horas ✓
> **⛅ Sol parcial/nubes**	≥12 horas (o 2 días) ✓
> **☁️ Muy nublado**	≥48 horas ✓
>
> -   [ ]  **Sol directo durante todo el período:**
>     -   No hubo sombras sobre las botellas
>     -   No hubo interrupciones largas por nubes densas
> -   [ ]  **Botellas intactas:**
>     -   Tapas cerradas
>     -   No se cayeron ni abrieron
>     -   Sin contaminación visible
> -   [ ]  **Agua visualmente clara:**
>     -   Sigue transparente
>     -   Sin partículas flotando
>     -   Sin cambio de color
>
> ### DIAGRAMA DE DECISIÓN POST-EXPOSICIÓN
> ```mermaid
> flowchart TB
> start{{"¿Cumplió tiempo<br>mínimo?"}}
>
> intacta{{"¿Botellas<br>intactas?"}}
> clara{{"¿Agua sigue<br>clara?"}}
>
> lista["✅ AGUA LISTA<br>PARA CONSUMO"]
> mas_tiempo["⏱️ Más tiempo<br>de exposición"]
> descartar["❌ DESCARTAR<br>Reiniciar proceso"]
> evaluar["⚠️ EVALUAR<br>¿Qué pasó?"]
>
> start -->|SÍ| intacta
> start -->|NO| mas_tiempo
>
> intacta -->|SÍ| clara
> intacta -->|NO| descartar
>
> clara -->|SÍ| lista
> clara -->|NO| evaluar
>
> evaluar -->|"Sedimento removido"| descartar
> evaluar -->|"Solo burbujas"| lista
>
> style lista fill:#90EE90
> style mas_tiempo fill:#FFFFE0
> style descartar fill:#F08080
> style evaluar fill:#FFD700
> ```

#### 🫙 PASO 4.2: Almacenamiento del Agua Tratada
> [!danger]- 🔴 ADVERTENCIA CRÍTICA — RECONTAMINACIÓN
>
> **El agua tratada con SODIS puede RECONTAMINARSE fácilmente.**
>
> Los patógenos fueron destruidos, pero el agua NO tiene protección residual (a diferencia del cloro). Cualquier contacto con superficies sucias, manos, o recipientes contaminados la vuelve insegura.
>
> [!abstract]- 📋 PROTOCOLO DE ALMACENAMIENTO SEGURO (Expandir)
>
> ### OPCIÓN 1: CONSUMIR DIRECTAMENTE DE LA BOTELLA (Recomendado)
> ```text
> LA FORMA MÁS SEGURA:
>
> El agua permanece en la misma botella donde fue tratada.
> No hay transferencia = No hay riesgo de contaminación.
>
>          ┌─●─────┐
>          │░░░░░░░│
>          │░░░░░░░│  →  Beber directamente
>          │░░░░░░░│      de la botella
>          │░░░░░░░│
>          └───────┘
>              │
>              ▼
>             🚰
>             👄
>
> REGLAS:
> • NO tocar la boca de la botella con labios sucios
> • NO compartir botella (cada persona la suya)
> • NO meter dedos o utensilios dentro
> • Consumir en máximo 24-48 horas
> ```
>
> ### OPCIÓN 2: TRANSFERIR A RECIPIENTE DE ALMACENAMIENTO
> ```
> text
>
> ` SI NECESITAS TRANSFERIR:
>
> 1. Recipiente DEBE estar:
>    • Limpio (lavado con agua tratada)
>    • Seco
>    • Con tapa hermética
>    • Preferiblemente OSCURO
>
> 2. Procedimiento:
>
>    ┌─●─────┐
>    │░░░░░░░│
>    │░░░░░░░│
>    │░░░░░░░│
>    └───┬───┘
>        │
>        │  Verter directamente
>        │  SIN tocar bordes
>        ▼
>    ╭───────────╮
>   ╱░░░░░░░░░░░░░╲
>  │░░░░░░░░░░░░░░░│
>  │░░░░░░░░░░░░░░░│  ← Recipiente oscuro
>  │░░░░░░░░░░░░░░░│    con tapa
>   ╲░░░░░░░░░░░░░╱
>    ╰─────●─────╯
>          ↑
>       Tapa hermética
> ```
> ```
>
> ### TIEMPOS MÁXIMOS DE ALMACENAMIENTO
>
> **Condición de almacenamiento**	**Tiempo máximo seguro**
> **En la misma botella SODIS, tapada**	24-48 horas
> **Recipiente limpio con tapa, oscuro**	48-72 horas
> **Recipiente limpio, refrigerado**	5-7 días
> **Recipiente abierto o sin tapa**	❌ Consumir inmediatamente
>
> ### ¿POR QUÉ RECIPIENTE OSCURO?
> ```
> text
>
> ` PROBLEMA CON LUZ + AGUA TRATADA:
>
> ┌───────────────────────────────────────────────────────────┐
> │                                                           │
> │  Agua SODIS + Luz + Tiempo = Posible recrecimiento       │
> │                                                           │
> │  Los patógenos murieron, PERO:                           │
> │  • Materia orgánica sigue en el agua                     │
> │  • Esporas pueden sobrevivir (resistentes a UV)          │
> │  • Nuevas bacterias del aire pueden entrar               │
> │  • La luz permite fotosíntesis de algas                  │
> │                                                           │
> │  SOLUCIÓN: Almacenar en OSCURIDAD                        │
> │                                                           │
> │     ☀️ → ┌─────┐      ┌─────┐ ← 🌑                       │
> │         │▓▓▓▓▓│  vs  │░░░░░│                              │
> │         │▓▓▓▓▓│      │░░░░░│                              │
> │         └─────┘      └─────┘                              │
> │       Transparente    Oscuro                              │
> │       = Recrecimiento = Seguro                            │
> │         posible        más tiempo                         │
> │                                                           │
> └───────────────────────────────────────────────────────────┘
> ```
> ```
>
> ### RECIPIENTES RECOMENDADOS PARA ALMACENAMIENTO
>
> **Tipo**	**Ventajas**	**Desventajas**	**Recomendación**
> **Botella SODIS original**	Sin transferencia, bajo riesgo	Transparente, capacidad limitada	✅ Mejor opción corto plazo
> **Bidón plástico oscuro**	Opaco, mayor capacidad	Difícil limpiar interior	✅ Bueno si está limpio
> **Tinaja de barro**	Enfría agua, tradicional	Porosa, puede contaminar	⚠️ Solo si está vidriada
> **Olla con tapa**	Fácil limpiar, disponible	Metálica puede dar sabor	⚠️ Acero inox preferible
> **Jarra de vidrio oscuro**	Inerte, fácil limpiar	Frágil, pesada	✅ Excelente si disponible

#### 🚰 PASO 4.3: Extracción y Consumo Seguro
> [!tip]- 📋 REGLAS DE CONSUMO HIGIÉNICO (Expandir)
>
> ### PSEUDOCÓDIGO: PROTOCOLO DE CONSUMO SEGURO
> ```text
> PROCEDIMIENTO servir_agua_sodis():
>
> ANTES de tocar botella/recipiente:
>     SI manos_sucias:
>         lavar_manos(agua_limpia, jabón O ceniza)
>         secar(trapo_limpio O aire)
>
> PARA servir:
>     SI beber_de_botella_directamente:
>         NO tocar_boca_botella con labios_sucios
>         NO compartir botella entre personas
>         RETURN agua_segura
>
>     SI transferir_a_vaso:
>         verificar vaso_limpio
>         verter SIN tocar_borde_con_botella
>         consumir inmediatamente
>         NO guardar sobras en vaso
>         RETURN agua_segura
>
> DESPUÉS de servir:
>     cerrar_tapa inmediatamente
>     guardar_en lugar_oscuro
>     registrar hora_apertura (si es primera vez)
> ```
>
> ### LO QUE NUNCA DEBES HACER
> ```text
> ❌ ACCIONES QUE CONTAMINAN EL AGUA:
>
> ┌─────────────────────────────────────────────────────────┐
> │                                                         │
> │  ❌ Meter dedos en el agua                              │
> │     → Bacterias de la piel contaminan                  │
> │                                                         │
> │  ❌ Meter cucharón o vaso dentro del recipiente        │
> │     → Utensilios traen bacterias                       │
> │                                                         │
> │  ❌ Beber directamente de recipiente grande            │
> │     → Saliva contamina todo el contenido               │
> │                                                         │
> │  ❌ Dejar destapado mientras sirves                    │
> │     → Polvo, insectos, bacterias del aire              │
> │                                                         │
> │  ❌ Guardar sobras del vaso de vuelta al recipiente    │
> │     → La saliva ya contaminó esa agua                  │
> │                                                         │
> │  ❌ Usar el mismo vaso entre personas sin lavar        │
> │     → Transmisión de enfermedades                      │
> │                                                         │
> └─────────────────────────────────────────────────────────┘
> ```

### Fase 5: CICLO CONTINUO DE PRODUCCIÓN
> [!note]- ⏱️ Sistema de rotación para agua continua
>
> [!abstract]- 📋 SISTEMA DE ROTACIÓN DE BOTELLAS (Expandir)
>
> ### CÁLCULO DE NECESIDADES
>
> **Consumo mínimo de agua por persona:**
>
> -   Beber: 2-3 litros/día
> -   Cocinar: 1-2 litros/día
> -   **Total mínimo:** 3-4 litros/día por persona
>
> **Número de botellas necesarias (familia de 4):**
>
> **Concepto**	**Cálculo**	**Resultado**
> **Consumo diario familia**	4 personas × 4 L	16 litros/día
> **Botellas de 2L necesarias**	16 ÷ 2	8 botellas/día
> **Factor de seguridad (×2)**	8 × 2	16 botellas
> **Para rotación de 2 días**	16 × 2	**32 botellas total**
>
> ### SISTEMA DE ROTACIÓN DE 2 LOTES
> ```text
> DÍA 1:
> ══════
>
> MAÑANA (6:00-8:00):
> ┌────────────────────────────────────────────────────────┐
> │  LOTE A: Exponer al sol (botellas recién llenadas)    │
> │                                                        │
> │    ☀️☀️☀️☀️☀️☀️☀️☀️☀️☀️                              │
> │    ○ ○ ○ ○ ○ ○ ○ ○ ○ ○  ← 16 botellas               │
> │    ════════════════════════                            │
> │              SUPERFICIE SOLAR                          │
> │                                                        │
> │  LOTE B: Listo para consumir (tratado ayer)           │
> │                                                        │
> │    🏠 Almacenado en sombra                             │
> │    ● ● ● ● ● ● ● ● ● ●  ← 16 botellas               │
> │                                                        │
> └────────────────────────────────────────────────────────┘
>
> TARDE (15:00-17:00):
> ┌────────────────────────────────────────────────────────┐
> │  LOTE A: Retirar del sol → almacenar en sombra        │
> │  LOTE B: Continuar consumiendo                         │
> └────────────────────────────────────────────────────────┘
>
>
> DÍA 2:
> ══════
>
> MAÑANA:
> ┌────────────────────────────────────────────────────────┐
> │  LOTE B: Vaciar, lavar, rellenar, exponer al sol      │
> │  LOTE A: Ahora es el agua para consumir               │
> └────────────────────────────────────────────────────────┘
>
> ... Y así sucesivamente, alternando lotes ...
> ```
>
> ### DIAGRAMA DE FLUJO DEL CICLO
> ```mermaid
> flowchart LR
> subgraph DIA1["DÍA 1"]
>     A1["🌅 AM: Llenar<br>LOTE A"] --> A2["☀️ Exponer<br>LOTE A"]
>     A2 --> A3["🌅 PM: Retirar<br>LOTE A"]
>     B1["Consumir<br>LOTE B"] --> B2["Consumir<br>LOTE B"]
> end
>
> subgraph DIA2["DÍA 2"]
>     A4["Consumir<br>LOTE A"] --> A5["Consumir<br>LOTE A"]
>     B3["🌅 AM: Llenar<br>LOTE B"] --> B4["☀️ Exponer<br>LOTE B"]
>     B4 --> B5["🌅 PM: Retirar<br>LOTE B"]
> end
>
> A3 --> A4
> B2 --> B3
> A5 --> A1
> B5 --> B1
> ```
>
> ### ETIQUETADO DE BOTELLAS
>
> Para evitar confusión, marcar las botellas:
> ```text
> SISTEMA DE MARCADO SIMPLE:
>
> LOTE A (marca roja/línea):        LOTE B (marca azul/dos líneas):
>
>      ┌─────┐                           ┌─────┐
>      │  ─  │ ← Una marca               │  ═  │ ← Dos marcas
>      │     │                           │     │
>      │     │                           │     │
>      └─────┘                           └─────┘
>
> MARCADO CON FECHA:
>
>      ┌─────┐
>      │07/01│ ← Fecha de llenado
>      │ AM  │ ← Mañana o Tarde
>      │     │
>      └─────┘
>
> Usar marcador permanente o cinta de color
> ```

> [!example]- 🖼️ IMAGEN 7: Sistema de Rotación de Botellas
>
> ![](Pasted%20image%2020260107004211.png)

## 🔧 TROUBLESHOOTING
> [!warning]- 🔧 SI ALGO SALE MAL — GUÍA DE SOLUCIÓN DE PROBLEMAS (Expandir)
>
> ### TABLA DE DIAGNÓSTICO RÁPIDO
>
> **Síntoma**	**Causas Posibles**	**Solución**
> **Agua sigue turbia después de SODIS**	Sedimento removido, agua no apta desde inicio	Descartar, pre-filtrar mejor la próxima vez
> **Olor extraño después del tratamiento**	Algas, materia orgánica, botella sucia	Oler antes de tratar; si persiste, hervir
> **Sabor a plástico**	Botella nueva, sobrecalentamiento	Curar botellas nuevas con agua+sol 1-2 días antes; usar botellas ya usadas
> **Botella se deformó**	Temperatura excesiva (>65°C)	Normal en climas muy calientes; agua sigue segura, reemplazar botella
> **Nubes cubrieron durante exposición**	Dosis UV insuficiente	Extender tiempo a 24-48h o reiniciar
> **Botella se cayó/abrió**	Viento, animales, mal posicionada	Descartar esa agua, asegurar mejor las botellas
> **Enfermedad después de beber**	Contaminación post-tratamiento, tiempo insuficiente, agua turbia	Revisar todo el proceso, usar método de respaldo
>
> ### PROBLEMA ESPECÍFICO: PERSONAS SE ENFERMAN
> ```mermaid
> flowchart TB
> problema["🤢 Alguien se enfermó<br>después de beber agua SODIS"]
>
> p1{{"¿El agua estaba<br>clara antes?"}}
> p2{{"¿Tiempo de exposición<br>fue suficiente?"}}
> p3{{"¿Botella estuvo<br>en sol directo<br>TODO el tiempo?"}}
> p4{{"¿Cómo se<br>almacenó/sirvió?"}}
>
> causa1["❌ Turbidez bloqueó UV<br>SOLUCIÓN: Pre-filtrar siempre"]
> causa2["❌ UV insuficiente<br>SOLUCIÓN: Más tiempo"]
> causa3["❌ Sombras interrumpieron<br>SOLUCIÓN: Mejor ubicación"]
> causa4["❌ Recontaminación<br>SOLUCIÓN: Mejorar higiene"]
> causa5["⚠️ Cryptosporidium u otro<br>muy resistente<br>SOLUCIÓN: Combinar con hervido"]
>
> problema --> p1
> p1 -->|NO| causa1
> p1 -->|SÍ| p2
>
> p2 -->|NO| causa2
> p2 -->|SÍ| p3
>
> p3 -->|NO| causa3
> p3 -->|SÍ| p4
>
> p4 -->|"Manos sucias,<br>recipiente sucio"| causa4
> p4 -->|"Todo correcto"| causa5
>
> style causa1 fill:#F08080
> style causa2 fill:#F08080
> style causa3 fill:#F08080
> style causa4 fill:#F08080
> style causa5 fill:#FFD700
> ```
>
> ### PROBLEMA ESPECÍFICO: NO HAY SOL SUFICIENTE
> ```
> text ┌─────────────────────────────────────────────────────────────────┐ │ │ │ SITUACIÓN: Época lluviosa / días nublados continuos │ │ │ │ OPCIONES: │ │ │ │ 1. ESPERAR Y ACUMULAR │ │ • Exponer múltiples lotes cuando salga el sol │ │ • Mantener reserva de agua hervida para emergencia │ │ │ │ 2. MÉTODO HÍBRIDO │ │ • SODIS parcial (lo que se pueda) + │ │ • Cloración ligera [[NPE-2.5.5]] │ │ │ │ 3. CAMBIAR A HERVIDO │ │ • Cuando >3 días sin sol, hervir es más confiable │ │ • Ver [[NPE-2.5.4 Hervido Eficiente]] │ │ │ │ 4. SODIS EN INTERIORES CON VENTANA │ │ • Colocar botellas junto a ventana que recibe sol │ │ • Menos efectivo, requiere 2-3× más tiempo │ │ • Solo para emergencia │ │ │ └─────────────────────────────────────────────────────────────────┘
> ```
>
> ### PROBLEMA ESPECÍFICO: BOTELLAS INSUFICIENTES
>
> **Situación**	**Solución**
> **No hay botellas PET**	Buscar en basura/reciclaje, intercambiar, pedir a vecinos
> **Pocas botellas**	Priorizar agua para beber, cocinar con agua hervida
> **Botellas muy rayadas**	Rotar: las menos rayadas para SODIS, rayadas para almacenamiento
> **Solo botellas grandes (5L+)**	Usar pero extender tiempo ×2, o cortar para hacer "bandejas"
> **Solo vidrio disponible**	Funciona, pero requiere ×1.5 más tiempo (vidrio bloquea algo de UV)

> [!example]- 🖼️ IMAGEN 8: Cartel de Errores Comunes
>
> ![](Pasted%20image%2020260107004418.png)

## ✅ VERIFICACIÓN FINAL
> [!success]- 📋 CHECKLIST DE CALIDAD — PROCESO COMPLETO (Expandir)
>
> ### ANTES DEL TRATAMIENTO
>
> **Materiales:**
>
> -   [ ]  Botellas PET transparentes, sin rayones profundos
> -   [ ]  Etiquetas removidas
> -   [ ]  Botellas limpias (enjuagadas 3 veces)
> -   [ ]  Tapas que sellan bien
>
> **Agua:**
>
> -   [ ]  Agua clara (pasa prueba del periódico)
> -   [ ]  Pre-filtrada si era necesario
> -   [ ]  Sin olor químico o putrefacción
> -   [ ]  Origen conocido (no contaminación química sospechada)
>
> **Ubicación:**
>
> -   [ ]  Superficie con sol directo 6+ horas
> -   [ ]  Superficie reflectora disponible
> -   [ ]  Sin sombras durante el período de exposición
> -   [ ]  Botellas seguras (no se caerán, no las moverán)
>
> ### DURANTE EL TRATAMIENTO
>
> -   [ ]  Agua oxigenada antes de exponer (agitada 20-30 seg)
> -   [ ]  Botellas en posición horizontal
> -   [ ]  Separación adecuada (no se hacen sombra)
> -   [ ]  Tiempo de inicio registrado
> -   [ ]  Verificación cada 2 horas (sin sombras)
> -   [ ]  Condiciones del cielo evaluadas
>
> ### DESPUÉS DEL TRATAMIENTO
>
> -   [ ]  Tiempo mínimo cumplido según condiciones del cielo
> -   [ ]  Botellas intactas (tapas cerradas, no cayeron)
> -   [ ]  Agua sigue clara
> -   [ ]  Almacenamiento en lugar oscuro
> -   [ ]  Recipiente de almacenamiento limpio (si se transfirió)
> -   [ ]  Fecha/hora de tratamiento registrada
>
> ### CRITERIOS DE ÉXITO
> ```
> text ┌─────────────────────────────────────────────────────────────────┐ │ │ │ ✅ EL PROCESO SODIS FUE EXITOSO SI: │ │ │ │ 1. El agua era clara antes del tratamiento │ │ (podías leer texto a través de ella) │ │ │ │ 2. Recibió sol directo por el tiempo requerido │ │ (6h sol fuerte, 12-24h parcial, 48h nublado) │ │ │ │ 3. La botella permaneció cerrada todo el tiempo │ │ │ │ 4. El agua sigue clara después del tratamiento │ │ │ │ 5. Se almacenó correctamente (oscuro, tapado) │ │ │ │ 6. Se consumió dentro de 24-48 horas │ │ │ │ 7. Nadie presenta síntomas gastrointestinales │ │ después de beber (indicador a largo plazo) │ │ │ └─────────────────────────────────────────────────────────────────┘
> ```
>
> **Si cumples todos los puntos, el procedimiento fue exitoso.** ✅

## 📝 REGISTRO
> [!note]- 📋 PLANTILLA DE REGISTRO PARA SODIS (Expandir)
>
> ```
> text ╔══════════════════════════════════════════════════════════════════════════════╗ ║ ║ ║ REGISTRO DE TRATAMIENTO SODIS — NPE-2.5.3 ║ ║ ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ INFORMACIÓN GENERAL ║ ║ ──────────────────── ║ ║ Ubicación/Comunidad: ____________________________________________ ║ ║ Responsable: ____________________________________________________ ║ ║ Número de personas en el hogar: _____ ║ ║ Fuente del agua cruda: __________________________________________ ║ ║ ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ REGISTRO DIARIO DE TRATAMIENTO ║ ║ ─────────────────────────────── ║ ║ ║ ║ Fecha │# Bot.│ Turbidez │ Hora │ Hora │ Cielo │ Temp. │ Resultado ║ ║ │ │ inicial │ inicio │ retiro │ │ botella│ ║ ║ ─────────┼──────┼──────────┼────────┼────────┼───────┼───────┼─────────── ║ ║ __/__/__ │ ____ │ ☐Clara │ __:__ │ __:__ │ ☐☀️ │ ☐Fría │ ☐✅ ☐❌ ║ ║ │ │ ☐Turbia │ │ │ ☐⛅ │ ☐Tibia│ ║ ║ │ │ │ │ │ ☐☁️ │ ☐Muy │ ║ ║ │ │ │ │ │ │ caliente ║ ║ ─────────┼──────┼──────────┼────────┼────────┼───────┼───────┼─────────── ║ ║ __/__/__ │ ____ │ ☐Clara │ __:__ │ __:__ │ ☐☀️ │ ☐Fría │ ☐✅ ☐❌ ║ ║ │ │ ☐Turbia │ │ │ ☐⛅ │ ☐Tibia│ ║ ║ │ │ │ │ │ ☐☁️ │ ☐Muy │ ║ ║ │ │ │ │ │ │ caliente ║ ║ ─────────┼──────┼──────────┼────────┼────────┼───────┼───────┼─────────── ║ ║ __/__/__ │ ____ │ ☐Clara │ __:__ │ __:__ │ ☐☀️ │ ☐Fría │ ☐✅ ☐❌ ║ ║ │ │ ☐Turbia │ │ │ ☐⛅ │ ☐Tibia│ ║ ║ │ │ │ │ │ ☐☁️ │ ☐Muy │ ║ ║ │ │ │ │ │ │ caliente ║ ║ ─────────┼──────┼──────────┼────────┼────────┼───────┼───────┼─────────── ║ ║ __/__/__ │ ____ │ ☐Clara │ __:__ │ __:__ │ ☐☀️ │ ☐Fría │ ☐✅ ☐❌ ║ ║ │ │ ☐Turbia │ │ │ ☐⛅ │ ☐Tibia│ ║ ║ │ │ │ │ │ ☐☁️ │ ☐Muy │ ║ ║ │ │ │ │ │ │ caliente ║ ║ ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ INVENTARIO DE BOTELLAS ║ ║ ─────────────────────── ║ ║ ║ ║ Botellas en buen estado: ____ Botellas rayadas: ____ ║ ║ Botellas descartadas este mes: ____ Razón: _____________________ ║ ║ Botellas nuevas agregadas: ____ ║ ║ ║ ╠══════════════════════════════════════════════════════════════════════════════╣ ║ ║ ║ INDICADOR DE SALUD FAMILIAR ║ ║ ──────────────────────────── ║ ║ ║ ║ Semana │ Casos de │ Casos de │ Otros síntomas │ ¿Usaron agua │ Notas ║ ║ │ diarrea │ vómito │ gástricos │ de otra fuente? ║ ║ ───────┼───────────┼──────────┼────────────────┼──────────────┼────────── ║ ║ ___/__ │ ___ │ ___ │ ___ │ ☐Sí ☐No │ _________ ║ ║ ___/__ │ ___ │ ___ │ ___ │ ☐Sí ☐No │ _________ ║ ║ ___/__ │ ___ │ ___ │ ___ │ ☐Sí ☐No │ _________ ║ ║ ___/__ │ ___ │ ___ │ ___ │ ☐Sí ☐No │ _________ ║ ║ ║ ║ Si casos aumentan: Revisar proceso, usar método de respaldo ║ ║ ║ ╚══════════════════════════════════════════════════════════════════════════════╝
> ```

> [!example]- 🖼️ IMAGEN 9: Resumen Visual del Proceso Completo
>
> ![](Pasted%20image%2020260107005156.png)

## 🔗 NAVEGACIÓN
**⬅️ Anterior**	**🏠 Protocolo Padre**	**➡️ Siguiente**
[[NPE-2.5.2 Filtración con Cerámica (Filtro de Vela)]]	[[PC-2.5 Potabilización de Agua - Métodos Múltiples]]	[[NPE-2.5.4 Hervido Eficiente con Estufa Rocket]]

## 📚 RESUMEN EJECUTIVO
> [!abstract]- 📊 RESUMEN EN UNA PÁGINA — PARA IMPRIMIR (Expandir)
>
> ```
> text
>
> ```
> ╔══════════════════════════════════════════════════════════════════════════════╗
> ║ ║
> ║ NPE-2.5.3: DESINFECCIÓN SOLAR (SODIS) — RESUMEN ║
> ║ ║
> ╠══════════════════════════════════════════════════════════════════════════════╣
> ║ ║
> ║ ¿QUÉ ES? ║
> ║ Desinfección del agua usando radiación UV del sol, que mata bacterias, ║
> ║ virus y parásitos. SIN costo, SIN combustible, SIN químicos. ║
> ║ ║
> ║ ═══════════════════════════════════════════════════════════════════════ ║
> ║ ║
> ║ EFICACIA: ║
> ║ • Bacterias (E.coli, Cólera): 99.99% • Virus: 99.9% ║
> ║ • Parásitos (Giardia): 99.9% • Cryptosporidium: 99% (más lento)║
> ║ ║
> ║ ═══════════════════════════════════════════════════════════════════════ ║
> ║ ║
> ║ REQUISITOS: ║
> ║ ✓ Botellas PET transparentes (0.5-3L) ║
> ║ ✓ Agua CLARA (pre-filtrar si turbia) ║
> ║ ✓ Sol directo por mínimo 6 horas ║
> ║ ✓ Superficie reflectora (zinc, aluminio) — opcional pero recomendado ║
> ║ ║
> ║ ═══════════════════════════════════════════════════════════════════════ ║
> ║ ║
> ║ PROCESO EN 5 PASOS: ║
> ║ ║
> ║ 1. VERIFICAR agua clara (prueba del periódico) ║
> ║ 2. LLENAR botella 3/4, AGITAR 20seg, completar llenado ║
> ║ 3. EXPONER horizontal sobre superficie reflectora, al sol directo ║
> ║ 4. ESPERAR: ☀️ 6h │ ⛅ 12-24h │ ☁️ 48h ║
> ║ 5. CONSUMIR en 24-48h, almacenar en oscuridad ║
> ║ ║
> ║ ═══════════════════════════════════════════════════════════════════════ ║
> ║ ║
> ║ ❌ NO FUNCIONA SI: ✅ ECUADOR ES IDEAL PORQUE: ║
> ║ • Agua turbia (>30 NTU) • Ubicación ecuatorial = UV máxima ║
> ║ • Botella coloreada/opaca • Altitud andina aumenta UV 40-70% ║
> ║ • Menos de 6h sol directo • Época seca = cielos despejados ║
> ║ • Hay químicos en agua • Páramos = UV extrema (3-4h basta) ║
> ║ ║
> ║ ═══════════════════════════════════════════════════════════════════════ ║
> ║ ║
> ║ ⚠️ LIMITACIONES: ║
> ║ • NO elimina químicos (pesticidas, metales, petróleo) ║
> ║ • NO funciona con lluvia/cielo gris continuo ║
> ║ • Requiere planificación (6-48 horas anticipación) ║
> ║ • Agua tratada no tiene protección residual → puede recontaminarse ║
> ║ ║
> ║ ═══════════════════════════════════════════════════════════════════════ ║
> ║ ║
> ║ COMBINACIONES RECOMENDADAS: ║
> ║ • Pre-filtrar (NPE-2.5.1 o NPE-2.5.2) + SODIS → Máxima seguridad ║
> ║ • SODIS + Cloración ligera (NPE-2.5.5) → Protección residual ║
> ║ • Si no hay sol: Hervido (NPE-2.5.4) como respaldo ║
> ║ ║
> ║ ═══════════════════════════════════════════════════════════════════════ ║
> ║ ║
> ║ CANTIDAD NECESARIA: 2-4 botellas por persona por día × 2 (rotación) ║
> ║ COSTO: $0 (solo botellas recicladas) ║
> ║ VIDA ÚTIL BOTELLAS: 3-6 meses antes de reemplazar por rayones ║
> ║ ║
> ╚══════════════════════════════════════════════════════════════════════════════╝
> ```
> ```

> [!quote]- 📜 CIERRE — VOZ DEL PRACTICANTE
>
> *"El sol es el desinfectante más antiguo y el más democrático. No hay que comprarlo, no se agota, llega hasta el rincón más pobre de la montaña más remota. Nuestros ancestros sabían que el sol 'limpia' — nosotros ahora sabemos exactamente por qué y cómo aprovecharlo. Esta es tecnología ancestral validada por ciencia moderna. Úsala."*
>
> — Síntesis de capacitadores SODIS en América Latina

---

**FIN DE NPE-2.5.3: DESINFECCIÓN SOLAR DEL AGUA (MÉTODO SODIS)**

---

*Documento desarrollado para el Manual de Supervivencia Post-Guerra — Sistema Piedra Rosetta*  
*Versión 1.0 — Enero 2026*  
*Para uso en Ecuador y Región Andina*, todo texto largo, graficos, mermaids, tabas, imágenes, deberán estar dentro de callouts desplegables independientes, usa íconos y  otros elementos visuales
