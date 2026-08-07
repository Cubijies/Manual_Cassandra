---
id: KIRC-01-AGUA
titulo: Potabilización y Gestión de Agua en Escenarios de Supervivencia Extrema
subtitulo: Métodos Sin Tecnología y Consideraciones Post-Nuclear para Ecuador
tipo: Consolidado Operativo
estado: Completo
version: 1.0-Piedra_Rosetta
autor: Proyecto Cassandra
capa: 1
nivel: Operativo
criticidad: Vital
extraccion_tematica:
  - Potabilización de Agua
  - Supervivencia Post-Nuclear
  - Deshidratación
  - Gestión de Recursos Hídricos
  - Adaptación Regional (Ecuador)
  - Filtración de Radiación
indicadores_exito:
  - Agua tratada sin olor ni sabor extraño.
  - Ausencia de síntomas de enfermedades gastrointestinales.
  - Orina clara o amarillo pálido en el grupo.
  - Suficiente agua para las necesidades diarias del grupo.
  - Filtro anti-fallout funcionando a baja velocidad.
errores_comunes:
  - Hervir agua radiactiva (la concentra).
  - Beber agua de lluvia post-detonación (veneno).
  - Esperar a tener sed para beber.
  - Filtrar con tela y creer que es suficiente.
  - No considerar la altitud para el tiempo de hervido.
  - Guardar agua tratada en recipientes sucios.
  - Beber alcohol "para la sed".
mitigaciones:
  - Filtrar agua radiactiva con tierra+carbón ANTES de hervir.
  - Descartar lluvia de las primeras 2 semanas post-detonación.
  - Beber agua regularmente, antes de sentir sed.
  - Combinar filtración con hervido o químicos.
  - Ajustar el tiempo de hervido según la altitud.
  - Usar recipientes limpios y tapados para almacenar agua.
  - Evitar alcohol; beber agua tratada o suero oral.
ecuador:
  costa: true
  sierra: true
  amazonia: true
  galapagos: false
indice_tematico:
  agua: true
  salud: true
  seguridad: true
  alimentacion: true
  refugio: true
activos:
  imagenes: []
  diagramas:
    - Burbujas grandes y constantes = ESTÁ HIRVIENDO
    - Piedras calientes en recipiente
    - Botella acostada sobre superficie reflectante (SODIS)
    - Filtro de tela doblada
    - Filtro casero de arena y carbón (capas)
    - Filtro de emergencia con calabaza/bambú
    - Filtro con hoyo en tierra
    - Liana/bejuco de agua (corte)
    - Bambú (perforación)
    - Sedimentación (antes y después)
    - Proceso completo de potabilización (flujo)
    - Árbol de decisión de potabilización
    - Filtro anti-fallout de 3 capas
    - Destilador solar simple
    - Pellizco de piel (turgencia)
    - Ojos hundidos (deshidratación)
    - Lona/plástico extendido (recolección lluvia)
    - Canaleta improvisada (recolección lluvia)
    - Hoja de plátano como embudo (recolección lluvia)
  simuladores: []
---
---
- [1.0 Alertas Críticas y Anclaje Psicológico](#1.0%20Alertas%20Cr%C3%ADticas%20y%20Anclaje%20Psicol%C3%B3gico)
- [2.0 Materiales e Indicadores Analógicos](#2.0%20Materiales%20e%20Indicadores%20Anal%C3%B3gicos)
- [3.0 Ejecución Operativa Paso a Paso](#3.0%20Ejecuci%C3%B3n%20Operativa%20Paso%20a%20Paso)
	- [🔥 NPE-KIR-01.1: MÉTODOS DE POTABILIZACIÓN SIN TECNOLOGÍA](#%F0%9F%94%A5%20NPE-KIR-01.1:%20M%C3%89TODOS%20DE%20POTABILIZACI%C3%93N%20SIN%20TECNOLOG%C3%8DA)
			- [Cómo Hacer el Agua Segura para Beber sin Equipos Modernos](#C%C3%B3mo%20Hacer%20el%20Agua%20Segura%20para%20Beber%20sin%20Equipos%20Modernos)
		- [🎯 CONCEPTO CENTRAL](#%F0%9F%8E%AF%20CONCEPTO%20CENTRAL)
		- [📊 RESUMEN DE MÉTODOS](#%F0%9F%93%8A%20RESUMEN%20DE%20M%C3%89TODOS)
		- [🔥 MÉTODO 1: HERVIDO (El Más Confiable)](#%F0%9F%94%A5%20M%C3%89TODO%201:%20HERVIDO%20(El%20M%C3%A1s%20Confiable))
			- [Procedimiento Básico](#Procedimiento%20B%C3%A1sico)
			- [¿Por qué más tiempo en altura?](#%C2%BFPor%20qu%C3%A9%20m%C3%A1s%20tiempo%20en%20altura?)
			- [Hervir sin Olla Metálica](#Hervir%20sin%20Olla%20Met%C3%A1lica)
		- [☀️ MÉTODO 2: SODIS (Desinfección Solar)](#%E2%98%80%EF%B8%8F%20M%C3%89TODO%202:%20SODIS%20(Desinfecci%C3%B3n%20Solar))
			- [Procedimiento SODIS](#Procedimiento%20SODIS)
			- [Limitaciones del SODIS](#Limitaciones%20del%20SODIS)
		- [🧪 MÉTODO 3: DESINFECCIÓN QUÍMICA](#%F0%9F%A7%AA%20M%C3%89TODO%203:%20DESINFECCI%C3%93N%20QU%C3%8DMICA)
			- [3.1 Cloro (Lejía/Lavandina)](#3.1%20Cloro%20(Lej%C3%ADa/Lavandina))
			- [3.2 Yodo](#3.2%20Yodo)
		- [🏺 MÉTODO 4: FILTRACIÓN](#%F0%9F%8F%BA%20M%C3%89TODO%204:%20FILTRACI%C3%93N)
			- [4.1 Filtro de Tela (Emergencia básica)](#4.1%20Filtro%20de%20Tela%20(Emergencia%20b%C3%A1sica))
			- [4.2 Filtro de Arena y Carbón (Más efectivo)](#4.2%20Filtro%20de%20Arena%20y%20Carb%C3%B3n%20(M%C3%A1s%20efectivo))
			- [4.3 Preparación del Carbón](#4.3%20Preparaci%C3%B3n%20del%20Carb%C3%B3n)
		- [🕐 MÉTODO 5: SEDIMENTACIÓN](#%F0%9F%95%90%20M%C3%89TODO%205:%20SEDIMENTACI%C3%93N)
		- [🔄 COMBINACIÓN DE MÉTODOS](#%F0%9F%94%84%20COMBINACI%C3%93N%20DE%20M%C3%89TODOS)
		- [❌ MÉTODOS QUE NO FUNCIONAN](#%E2%9D%8C%20M%C3%89TODOS%20QUE%20NO%20FUNCIONAN)
		- [📋 CHECKLIST DE POTABILIZACIÓN](#%F0%9F%93%8B%20CHECKLIST%20DE%20POTABILIZACI%C3%93N)
- [4.0 Troubleshooting y Adaptación Regional (Ecuador)](#4.0%20Troubleshooting%20y%20Adaptaci%C3%B3n%20Regional%20(Ecuador))
- [5.0 Fundamentos y Teoría Científica](#5.0%20Fundamentos%20y%20Teor%C3%ADa%20Cient%C3%ADfica)
	- [💧 KIR-01: AGUA SEGURA EN LAS PRIMERAS 72 HORAS](#%F0%9F%92%A7%20KIR-01:%20AGUA%20SEGURA%20EN%20LAS%20PRIMERAS%2072%20HORAS)
		- [Obtención, Potabilización y Almacenamiento de Emergencia](#Obtenci%C3%B3n,%20Potabilizaci%C3%B3n%20y%20Almacenamiento%20de%20Emergencia)
		- [🔴 LA REGLA FUNDAMENTAL](#%F0%9F%94%B4%20LA%20REGLA%20FUNDAMENTAL)
		- [⚡ RESUMEN ULTRA-RÁPIDO (1 minuto)](#%E2%9A%A1%20RESUMEN%20ULTRA-R%C3%81PIDO%20(1%20minuto))
		- [📋 FASE 1: EVALUAR NECESIDADES DE AGUA](#%F0%9F%93%8B%20FASE%201:%20EVALUAR%20NECESIDADES%20DE%20AGUA)
			- [1.1 ¿Cuánta Agua Necesitamos?](#1.1%20%C2%BFCu%C3%A1nta%20Agua%20Necesitamos?)
			- [1.2 Cálculo Rápido para tu Grupo](#1.2%20C%C3%A1lculo%20R%C3%A1pido%20para%20tu%20Grupo)
			- [1.3 Señales de Deshidratación](#1.3%20Se%C3%B1ales%20de%20Deshidrataci%C3%B3n)
				- [Prueba del Pellizco (Turgencia de Piel)](#Prueba%20del%20Pellizco%20(Turgencia%20de%20Piel))
			- [1.4 Lectura Analógica de la Ebullición en Altura (Sierra)](#1.4%20Lectura%20Anal%C3%B3gica%20de%20la%20Ebullici%C3%B3n%20en%20Altura%20(Sierra))
		- [📋 FASE 2: LOCALIZAR FUENTES DE AGUA](#%F0%9F%93%8B%20FASE%202:%20LOCALIZAR%20FUENTES%20DE%20AGUA)
			- [2.1 Jerarquía de Fuentes de Agua (de más segura a menos segura)](#2.1%20Jerarqu%C3%ADa%20de%20Fuentes%20de%20Agua%20(de%20m%C3%A1s%20segura%20a%20menos%20segura))
			- [2.2 Cómo Encontrar Agua por Bioma (Ecuador)](#2.2%20C%C3%B3mo%20Encontrar%20Agua%20por%20Bioma%20(Ecuador))
				- [🌊 COSTA ECUATORIANA (Esmeraldas, Manabí, Guayas, El Oro)](#%F0%9F%8C%8A%20COSTA%20ECUATORIANA%20(Esmeraldas,%20Manab%C3%AD,%20Guayas,%20El%20Oro))
				- [⛰️ SIERRA ECUATORIANA (Pichincha, Cotopaxi, Tungurahua, Azuay, etc.)](#%E2%9B%B0%EF%B8%8F%20SIERRA%20ECUATORIANA%20(Pichincha,%20Cotopaxi,%20Tungurahua,%20Azuay,%20etc.))
				- [🌳 AMAZONÍA ECUATORIANA (Napo, Orellana, Pastaza, Sucumbíos, Morona)](#%F0%9F%8C%B3%20AMAZON%C3%8DA%20ECUATORIANA%20(Napo,%20Orellana,%20Pastaza,%20Sucumb%C3%ADos,%20Morona))
			- [2.3 Indicadores Naturales de Agua Cercana](#2.3%20Indicadores%20Naturales%20de%20Agua%20Cercana)
			- [2.4 Reclasificación de Fuentes en Escenario Nuclear](#2.4%20Reclasificaci%C3%B3n%20de%20Fuentes%20en%20Escenario%20Nuclear)
		- [📋 FASE 3: POTABILIZACIÓN DEL AGUA](#%F0%9F%93%8B%20FASE%203:%20POTABILIZACI%C3%93N%20DEL%20AGUA)
			- [3.1 Métodos de Potabilización - Resumen](#3.1%20M%C3%A9todos%20de%20Potabilizaci%C3%B3n%20-%20Resumen)
			- [3.2 MÉTODO 1: HERVIDO (El Más Confiable)](#3.2%20M%C3%89TODO%201:%20HERVIDO%20(El%20M%C3%A1s%20Confiable))
			- [3.3 MÉTODO 2: SODIS (Desinfección Solar)](#3.3%20M%C3%89TODO%202:%20SODIS%20(Desinfecci%C3%B3n%20Solar))
			- [3.4 MÉTODO 3: TRATAMIENTO QUÍMICO (Cloro/Yodo)](#3.4%20M%C3%89TODO%203:%20TRATAMIENTO%20QU%C3%8DMICO%20(Cloro/Yodo))
			- [3.5 MÉTODO 4: FILTRACIÓN IMPROVISADA](#3.5%20M%C3%89TODO%204:%20FILTRACI%C3%93N%20IMPROVISADA)
			- [3.6 MÉTODO 5: DESTILACIÓN SOLAR DE EMERGENCIA](#3.6%20M%C3%89TODO%205:%20DESTILACI%C3%93N%20SOLAR%20DE%20EMERGENCIA)
			- [3.7 Resumen Visual: Árbol de Decisión de Potabilización](#3.7%20Resumen%20Visual:%20%C3%81rbol%20de%20Decisi%C3%B3n%20de%20Potabilizaci%C3%B3n)
			- [3.8 MÉTODO 6: FILTRO ANTI-FALLOUT DE 3 CAPAS (TIERRA + CARBÓN + TELA)](#3.8%20M%C3%89TODO%206:%20FILTRO%20ANTI-FALLOUT%20DE%203%20CAPAS%20(TIERRA%20+%20CARB%C3%93N%20+%20TELA))
		- [📋 FASE 4: ALMACENAMIENTO Y RACIONAMIENTO](#%F0%9F%93%8B%20FASE%204:%20ALMACENAMIENTO%20Y%20RACIONAMIENTO)
			- [4.1 Almacenamiento Seguro](#4.1%20Almacenamiento%20Seguro)
			- [4.2 Racionamiento de Agua](#4.2%20Racionamiento%20de%20Agua)
			- [4.3 Recolección de Agua de Lluvia](#4.3%20Recolecci%C3%B3n%20de%20Agua%20de%20Lluvia)
			- [4.4 Inventario Pre-Evento de Agua Sellada (auditoría del refugio)](#4.4%20Inventario%20Pre-Evento%20de%20Agua%20Sellada%20(auditor%C3%ADa%20del%20refugio))
		- [⚠️ ERRORES FATALES CON EL AGUA](#%E2%9A%A0%EF%B8%8F%20ERRORES%20FATALES%20CON%20EL%20AGUA)
		- [📝 REGISTRO DE AGUA](#%F0%9F%93%9D%20REGISTRO%20DE%20AGUA)
			- [Documentos Hijos de este KIR](#Documentos%20Hijos%20de%20este%20KIR)
			- [Protocolos Maestros Relacionados](#Protocolos%20Maestros%20Relacionados)
		- [🕊️ NOTA DE CIERRE](#%F0%9F%95%8A%EF%B8%8F%20NOTA%20DE%20CIERRE)
- [<!-- Fuente: NTA-KIR-01.1 Señales de Deshidratación.md -->](#%3C!--%20Fuente:%20NTA-KIR-01.1%20Se%C3%B1ales%20de%20Deshidrataci%C3%B3n.md%20--%3E)
	- [💧 NTA-KIR-01.1: SEÑALES DE DESHIDRATACIÓN](#%F0%9F%92%A7%20NTA-KIR-01.1:%20SE%C3%91ALES%20DE%20DESHIDRATACI%C3%93N)
			- [Reconocer los Niveles de Deshidratación y Actuar a Tiempo](#Reconocer%20los%20Niveles%20de%20Deshidrataci%C3%B3n%20y%20Actuar%20a%20Tiempo)
		- [🎯 CONCEPTO CENTRAL](#%F0%9F%8E%AF%20CONCEPTO%20CENTRAL)
		- [📊 NIVELES DE DESHIDRATACIÓN](#%F0%9F%93%8A%20NIVELES%20DE%20DESHIDRATACI%C3%93N)
			- [Pérdida de Agua Corporal y Efectos](#P%C3%A9rdida%20de%20Agua%20Corporal%20y%20Efectos)
		- [🔍 CÓMO RECONOCER CADA NIVEL](#%F0%9F%94%8D%20C%C3%93MO%20RECONOCER%20CADA%20NIVEL)
			- [🟢 HIDRATACIÓN NORMAL (0-1% pérdida)](#%F0%9F%9F%A2%20HIDRATACI%C3%93N%20NORMAL%20(0-1%25%20p%C3%A9rdida))
			- [🟡 DESHIDRATACIÓN LEVE (2-4% pérdida)](#%F0%9F%9F%A1%20DESHIDRATACI%C3%93N%20LEVE%20(2-4%25%20p%C3%A9rdida))
			- [🟠 DESHIDRATACIÓN MODERADA (5-6% pérdida)](#%F0%9F%9F%A0%20DESHIDRATACI%C3%93N%20MODERADA%20(5-6%25%20p%C3%A9rdida))
			- [🔴 DESHIDRATACIÓN SEVERA (7-10% pérdida)](#%F0%9F%94%B4%20DESHIDRATACI%C3%93N%20SEVERA%20(7-10%25%20p%C3%A9rdida))
			- [⚫ DESHIDRATACIÓN CRÍTICA/TERMINAL (>10% pérdida)](#%E2%9A%AB%20DESHIDRATACI%C3%93N%20CR%C3%8DTICA/TERMINAL%20(%3E10%25%20p%C3%A9rdida))
		- [👶 GRUPOS VULNERABLES](#%F0%9F%91%B6%20GRUPOS%20VULNERABLES)
			- [Niños (especialmente menores de 5 años)](#Ni%C3%B1os%20(especialmente%20menores%20de%205%20a%C3%B1os))
			- [Ancianos (+65 años)](#Ancianos%20(+65%20a%C3%B1os))
			- [Embarazadas](#Embarazadas)
		- [📊 TABLA DE REFERENCIA RÁPIDA - COLOR DE ORINA](#%F0%9F%93%8A%20TABLA%20DE%20REFERENCIA%20R%C3%81PIDA%20-%20COLOR%20DE%20ORINA)
		- [💊 REHIDRATACIÓN: SUERO ORAL CASERO](#%F0%9F%92%8A%20REHIDRATACI%C3%93N:%20SUERO%20ORAL%20CASERO)
		- [❌ ERRORES COMUNES](#%E2%9D%8C%20ERRORES%20COMUNES)
		- [✅ PREVENCIÓN](#%E2%9C%85%20PREVENCI%C3%93N)
		- [📋 CHECKLIST RÁPIDO DE DESHIDRATACIÓN](#%F0%9F%93%8B%20CHECKLIST%20R%C3%81PIDO%20DE%20DESHIDRATACI%C3%93N)

## 1.0 Alertas Críticas y Anclaje Psicológico
> [!quote] 🧠 ANCLAJE PSICOLÓGICO
> El agua que mata es la misma que da vida. La diferencia está en lo que haces antes de beberla. El fuego purifica, el sol desinfecta, la tierra filtra. Usa lo que tengas. La sed es el último aviso del cuerpo, no el primero; cuando tienes sed, ya perdiste el 2% del agua corporal. Cuando dejas de tener sed en el desierto, estás muriendo. Llegará un momento en que tu cerebro te dirá: "un sorbo no me hará daño". Es la voz que mata. Detente 60 segundos, recita en voz alta: "Agua mala = 3 días de diarrea = muerte por deshidratación más rápida que la sed. Espero." Moja primero solo los labios y la lengua. Si no la trataste aún, trátala AHORA. Esos 30 minutos no te matan, la giardia sí. Si no hay forma de tratarla y vas a beber, filtra mínimo por tela doblada 8 veces, bebe un solo trago, espera 4 horas. Si no aparecen calambres ni náuseas, repite. Nunca llenes la panza de agua dudosa de un golpe. Tu mantra de racionamiento es: "Sorbo. Cuento hasta 60. Sorbo." No es debilidad, es disciplina de combate.

> [!danger] ☢️ ALERTA NUCLEAR/FALLOUT
> **HERVIR NO ELIMINA RADIACIÓN. FILTRAR CON ARENA NO ELIMINA RADIACIÓN. EL SOL NO ELIMINA RADIACIÓN.** Si hay fallout activo, esto cambia todo. Señales visuales de agua contaminada por radiación incluyen ceniza flotando, color blanco lechoso, partículas brillantes/fosforescentes, o peces/ranas muertos cerca. Hervir agua radiactiva la CONCENTRA (evapora H₂O, deja los isótopos), lo cual es peor que beberla cruda. La lluvia de las primeras 2 semanas post-detonación es VENENO. La nieve fresca caída tras la detonación también es veneno. Si solo tienes agua sospechosa de fallout, aplica el filtro de 3 capas tierra/carbón/tela ANTES de hervir. Este filtro reduce hasta 90% de partículas radiactivas, lo cual es la diferencia entre semanas y meses de vida. La jerarquía real de agua post-detonación prioriza el agua embotellada/enlatada sellada, agua de tuberías de planta baja drenada en las primeras 2 horas, agua del tanque del inodoro (cisterna, no taza), y agua del calefón/termotanque. Lo que estaba TAPADO antes, vive. Lo que estaba ABIERTO al cielo, mata.

## 2.0 Materiales e Indicadores Analógicos
> [!warning] ⚙️ INDICADORES ANALÓGICOS
> **Evaluación Sensorial del Agua (30 segundos):**
> *   **VER:** Transparente/clara (buena base), turbia (tratable), verde/marrón/amarilla (desconfiar), partículas flotando (filtrar + hervir), espuma persistente (contaminación química).
> *   **OLER:** Sin olor (buena base), olor a tierra/pasto (aceptable), olor a químicos/huevos podridos/pudrición (NO USAR).
> *   **TOCAR:** Fría/templada (normal), oleosa/pegajosa (contaminación).
> *   **SABOREAR (solo si no hay opción):** Sabor mineral normal (usable), metálico (posible radiación), amargo (químicos), dulce raro (orgánicos en descomposición).
>
> **Lectura Analógica de la Ebullición en Altura (Sierra):**
> *   **Fase de burbujitas perlas (~70-80°C):** Burbujas finas pegadas a paredes, agua quieta. NO empezar a contar.
> *   **Fase de "ojo de pez" (~85-90°C):** Burbujas medianas aisladas, sonido de susurro. NO empezar a contar.
> *   **Fase de columna continua (Ebullición real):** Burbujas grandes en chorro continuo, superficie "salta", sonido fuerte. EMPEZAR el conteo.
> *   **Conteo analógico sin reloj:** 1 minuto ≈ recitar el Padre Nuestro 2 veces lento; 3 minutos ≈ cantar el Himno Nacional del Ecuador completo 1 vez; 5 minutos ≈ contar de 1 a 300 con ritmo de segundero.
> *   **Indicador táctil de altitud:** Si al respirar profundo y caminar 50 pasos te falta el aire (sobre 2.500 m, hierve mínimo 5 min). Si cuesta encender fuego (llama azul-débil) (sobre 3.500 m, hierve mínimo 10 min).
>
> **Prueba del Pellizco (Turgencia de Piel) para Deshidratación:**
> *   Pellizca la piel del dorso de la mano y suelta.
> *   Normal: < 1 segundo. Deshidratado: 1-2 segundos. Severo: > 2 segundos, "queda parada".
>
> **Escala de Color de Orina:**
> *   Clara/Amarillo pálido: Bien hidratado.
> *   Amarillo: Beber más agua.
> *   Amarillo oscuro/Color miel: Deshidratado.
> *   Marrón oscuro: EMERGENCIA.
>
> **Prueba del Periódico (para SODIS):**
> *   Pon la botella llena sobre texto impreso. Si puedes leer, apta para SODIS. Si no, filtrar primero.

**Materiales para Potabilización y Gestión de Agua:**

*   **Hervido:**
    *   Fuego (leña, combustible).
    *   Olla metálica o recipiente resistente al calor (calabaza grande, sección de bambú grueso, hoyo en tierra forrado con plástico, corteza de árbol doblada, estómago de animal).
    *   Piedras secas, densas, sin grietas (NO de río) para hervido con piedras calientes.
*   **SODIS (Desinfección Solar):**
    *   Botella de plástico transparente (PET) de 1-2 litros (sin rayones, sin color).
    *   Superficie reflectante (metal, aluminio, piedra clara, cartón blanco) (opcional).
*   **Desinfección Química (Cloro/Yodo):**
    *   Cloro líquido de uso doméstico (hipoclorito de sodio 4-6%, SIN fragancias ni aditivos).
    *   Tintura de yodo 2% (farmacia) o tabletas de yodo para agua.
*   **Filtración de Tela (Básica):**
    *   Tela de tejido apretado (camiseta, sábana, hamaca) doblada 4-12 veces.
    *   Recipiente limpio para recolectar.
*   **Filtro de Arena y Carbón (Casero):**
    *   Recipiente con agujeros en el fondo (botella plástica grande cortada, calabaza, bambú grueso).
    *   Grava gruesa (piedras pequeñas de río).
    *   Arena fina (lavada).
    *   Carbón vegetal triturado (de fogata, NO briquetas comerciales).
    *   Tela o hierba para capas.
*   **Filtro Anti-Fallout de 3 Capas (Tierra + Carbón + Tela):**
    *   Balde o botellón de 5–20 L con agujero en el fondo.
    *   Tierra arcillosa (extraída de 30 cm bajo la superficie).
    *   Carbón vegetal triturado (de leña bien quemada y apagada).
    *   Tela densa (camiseta de algodón doblada 4 veces).
    *   Recipiente colector.
*   **Destilación Solar de Emergencia:**
    *   Hoyo en la tierra (40-60 cm profundo).
    *   Plástico transparente (1m x 1m aprox).
    *   Recipiente pequeño para colección.
    *   Piedra pequeña.
    *   Plantas verdes trituradas, orina o agua contaminada (fuente de humedad).
*   **Suero Oral Casero:**
    *   1 litro de agua (potabilizada/hervida).
    *   6 cucharaditas rasas de azúcar (o 2 de panela rallada).
    *   1/2 cucharadita rasa de sal.
*   **Recolección de Agua de Lluvia:**
    *   Lona o plástico extendido.
    *   Balde o tanque.
    *   Caña partida o canaleta improvisada.
    *   Hojas grandes (plátano, bijao) como embudo.
*   **Almacenamiento:**
    *   Botellas plásticas limpias (PET), bidones plásticos para agua, calabazas/mates curados, ollas con tapa.

## 3.0 Ejecución Operativa Paso a Paso


<!-- Fuente: NPE-KIR-01.1 Métodos de Potabilización sin Tecnología.md -->
### 🔥 NPE-KIR-01.1: MÉTODOS DE POTABILIZACIÓN SIN TECNOLOGÍA

##### Cómo Hacer el Agua Segura para Beber sin Equipos Modernos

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

#### 🎯 CONCEPTO CENTRAL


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

#### 📊 RESUMEN DE MÉTODOS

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

#### 🔥 MÉTODO 1: HERVIDO (El Más Confiable)

> [!success]- **EL MÉTODO MÁS EFECTIVO Y UNIVERSAL**
>
> El hervido mata bacterias, virus Y parásitos. Es el método preferido cuando tienes fuego.

##### Procedimiento Básico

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

##### ¿Por qué más tiempo en altura?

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

##### Hervir sin Olla Metálica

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

#### ☀️ MÉTODO 2: SODIS (Desinfección Solar)

> [!note]- **CUANDO NO HAY FUEGO DISPONIBLE**
>
> El método SODIS (Solar Water Disinfection) usa la radiación UV del sol para matar patógenos.

##### Procedimiento SODIS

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

##### Limitaciones del SODIS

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

#### 🧪 MÉTODO 3: DESINFECCIÓN QUÍMICA

##### 3.1 Cloro (Lejía/Lavandina)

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

##### 3.2 Yodo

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

#### 🏺 MÉTODO 4: FILTRACIÓN

> [!note]- **ELIMINA PARTÍCULAS Y ALGUNOS PATÓGENOS**
>
> La filtración mejora la claridad y elimina parásitos grandes, pero NO elimina virus ni muchas bacterias. Debe combinarse con otro método.

##### 4.1 Filtro de Tela (Emergencia básica)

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

##### 4.2 Filtro de Arena y Carbón (Más efectivo)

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

##### 4.3 Preparación del Carbón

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

#### 🕐 MÉTODO 5: SEDIMENTACIÓN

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

#### 🔄 COMBINACIÓN DE MÉTODOS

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

#### ❌ MÉTODOS QUE NO FUNCIONAN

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

#### 📋 CHECKLIST DE POTABILIZACIÓN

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

**1.0 Hervido (El Más Confiable)**
*   **Procedimiento Básico:**
    1.  **Preparar el agua:** Si está turbia, dejar sedimentar 30 min - 2 horas. Si tiene partículas, filtrar con tela primero.
    2.  **Calentar hasta ebullición:** Esperar a que hierva completamente (burbujas vigorosas y continuas).
    3.  **Mantener la ebullición:**
        *   0 - 1000 m (Costa): 1 minuto
        *   1000 - 2000 m: 3 minutos
        *   2000 - 3000 m (Quito): 5 minutos
        *   3000 - 4000 m (Páramo): 10 minutos
        *   4000+ m: 15 minutos
    4.  **Enfriar y almacenar:** Dejar enfriar tapado. No introducir objetos sucios. Almacenar en recipiente limpio tapado. Usar en 24 horas (sin refrigeración).
*   **Hervido sin Olla Metálica (Piedras Calientes):**
    1.  Calentar piedras secas, densas y sin grietas en el fuego (10-15 minutos). NO usar piedras de río.
    2.  Preparar recipiente con agua (calabaza, bambú, hoyo con plástico, corteza de árbol).
    3.  Con palos, transferir piedras calientes al agua.
    4.  El agua hervirá alrededor de las piedras. Añadir más piedras para mantener la ebullición por el tiempo requerido según altitud.

**2.0 SODIS (Desinfección Solar)**
*   **Procedimiento SODIS:**
    1.  **Conseguir botella:** Botellas de plástico transparente (PET) de 1-2 litros. NO usar botellas de color o muy rayadas.
    2.  **Verificar claridad del agua:** Realizar la "Prueba del Periódico". Si no puedes leer a través, filtrar primero.
    3.  **Llenar la botella:** Llenar 3/4, tapar y agitar vigorosamente 20 segundos (añade oxígeno). Completar de llenar.
    4.  **Exponer al sol:** Acostar la botella (más área expuesta). Colocar sobre una superficie reflectante (metal, aluminio, piedra clara) si es posible. Orientar hacia el sol.
    5.  **Tiempo de exposición:**
        *   Sol pleno, cielo azul: 6 horas.
        *   Nubes parciales: 6-8 horas.
        *   Nublado (50%+): 2 días consecutivos.
        *   Lluvia/muy nublado: NO funciona.
    6.  **Consumir o almacenar:** Beber directo de la botella. No trasvasar a recipiente sucio. Consumir en 24-48 horas.

**3.0 Desinfección Química**
*   **3.1 Cloro (Lejía/Lavandina):**
    1.  **Requisitos:** Cloro líquido de uso doméstico (hipoclorito de sodio 4-6%), SIN fragancias o aditivos.
    2.  **Dosificación:**
        *   Cloro 4-6% (común): 2 gotas por litro (agua clara), 4 gotas por litro (agua turbia).
    3.  **Procedimiento:** Medir el agua, añadir las gotas, mezclar bien. Esperar 30 minutos antes de beber. Debe tener ligero olor a cloro; si no, añadir otra gota y esperar 15 min. Si el olor es muy fuerte, dejar destapada 30 min.
*   **3.2 Yodo:**
    1.  **Requisitos:** Tintura de yodo 2% (farmacia) o tabletas de yodo.
    2.  **Dosificación (Tintura de yodo 2%):**
        *   Agua clara: 5 gotas por litro.
        *   Agua turbia: 10 gotas por litro.
    3.  **Procedimiento:** Añadir gotas, mezclar bien. Esperar 30 minutos (agua templada) o 60 min (agua fría).

**4.0 Filtración**
*   **4.1 Filtro de Tela (Emergencia básica):**
    1.  Doblar la tela (camiseta, sábana) 4-8 veces.
    2.  Verter agua turbia lentamente sobre la tela en un recipiente limpio.
    3.  Repetir si sigue turbia. LUEGO: Hervir o tratar químicamente.
*   **4.2 Filtro de Arena y Carbón (Más efectivo):**
    1.  **Materiales:** Recipiente con agujeros en el fondo (botella cortada, calabaza, bambú), grava gruesa, arena fina (lavada), carbón vegetal triturado, tela o hierba.
    2.  **Construcción (de abajo hacia arriba):** Tela (evita que salga arena), 5 cm grava gruesa, 5 cm arena fina, 5 cm carbón triturado, 10 cm arena fina, 5 cm grava gruesa, tela o hierba (atrapa basura).
    3.  **Pasos:** Lavar la arena, triturar carbón (granos de 2-5 mm, lavar hasta que el agua salga clara). Armar capas. "Curar" el filtro pasando varios litros antes de usar. Filtrar agua lentamente. HERVIR el agua filtrada antes de beber.
*   **4.3 Preparación del Carbón:**
    1.  **Hacer carbón:** Quemar madera dura (guayacán, algarrobo, eucalipto). Cuando esté al rojo vivo, cubrir con tierra/arena para apagar sin oxígeno, o sumergir brasas en agua.
    2.  **Triturar:** Esperar que enfríe. Triturar entre piedras o con palo hasta granos de 2-5 mm.
    3.  **Lavar:** Enjuagar el carbón triturado hasta que el agua salga clara. NUNCA usar briquetas comerciales, carbón de madera tratada o ceniza.

**5.0 Sedimentación**
*   **Procedimiento Básico:**
    1.  Llenar recipiente con agua turbia.
    2.  Dejar en reposo SIN mover.
    3.  Esperar: 30 minutos (poco turbia), 2-4 horas (muy turbia), 6-12 horas (mucho lodo).
    4.  Extraer el agua clara de arriba (sifón o inclinando cuidadosamente).
    5.  LUEGO: Filtrar y/o hervir.
*   **Acelerador Natural:** Añadir jugo de cactus (tuna) machacado o semillas de moringa machacadas. Revolver y dejar sedimentar.

**6.0 Destilación Solar de Emergencia**
*   **Construcción:**
    1.  Cavar un hoyo en la tierra (40-60 cm profundo).
    2.  Colocar un recipiente pequeño en el centro del hoyo.
    3.  Añadir plantas verdes trituradas, orina o agua contaminada alrededor del recipiente (fuente de humedad).
    4.  Cubrir el hoyo con un plástico transparente (1m x 1m), asegurando los bordes con tierra.
    5.  Colocar una piedra pequeña en el centro del plástico, justo encima del recipiente, para crear un punto de goteo.
*   **Funcionamiento:** El sol calienta el hoyo, la humedad se evapora, se condensa en el plástico y gotea en el recipiente.

**7.0 Filtro Anti-Fallout de 3 Capas (Tierra + Carbón + Tela)**
*   **Construcción:**
    1.  En un balde o botellón con agujero en el fondo, colocar de abajo hacia arriba:
        *   Tela inferior (retiene la tierra).
        *   25-30 cm de TIERRA ARCILLOSA compactada (sacada de 30 cm bajo la superficie).
        *   10 cm de CARBÓN VEGETAL TRITURADO (de leña bien quemada y apagada, triturado a grano de arroz).
        *   Tela densa superior (atrapa polvo grueso).
    2.  Colocar sobre un recipiente colector.
*   **Reglas de Operación:**
    1.  Verter agua lentamente (hilo fino). Si sale rápido, recompactar.
    2.  NO beber el primer litro (arrastra polvo del filtro). Descartarlo.
    3.  DESPUÉS de filtrar, SIEMPRE hervir 3 min (Sierra) / 1 min (Costa/Amazonía) para matar patógenos.
    4.  Vida útil: descartar después de 20 litros filtrados o si empieza a oler.
    5.  La tierra usada es residuo radiactivo: enterrarla a 50 cm, lejos del refugio y fuentes de agua.
    6.  Marcar el balde con una X grande para no confundirlo con uno limpio.

**8.0 Suero Oral Casero**
*   **Ingredientes:** 1 litro de agua (potabilizada/hervida), 6 cucharaditas rasas de azúcar (o 2 de panela rallada), 1/2 cucharadita rasa de sal.
*   **Preparación:** Hervir el agua (si no está potabilizada), dejar enfriar. Añadir azúcar y sal, mezclar hasta disolver. Probar (debe saber menos salado que las lágrimas).
*   **Dosificación:** Adulto: 200-400 ml/hora. Niño: 50-100 ml cada 30 minutos. Sorbos pequeños y frecuentes.

**9.0 Almacenamiento Seguro**
*   **Recipientes:** Usar botellas plásticas limpias (PET), bidones, calabazas curadas, ollas con tapa. EVITAR recipientes que tuvieron químicos, metal oxidado, abiertos o bolsas plásticas.
*   **Preparación:** Lavar con agua potable y jabón (si hay), enjuagar con agua tratada o agua y sal. Secar al sol.
*   **Almacenar:** Siempre TAPADO, a la SOMBRA, lejos del suelo. Consumir en 24-48 horas. Si huele o sabe mal, RE-HERVIR.

**10.0 Racionamiento de Agua (menos de 2 litros/persona/día)**
*   **Prioridad de Uso:** #1 Beber (mínimo 0.5L/día), #2 Heridos/enfermos, #3 Niños y embarazadas, #4 Cocinar (solo si imprescindible). NO usar para lavarse, lavar ropa o herramientas.
*   **Técnicas de Conservación:** Beber en pequeños sorbos, mantener un guijarro en la boca, evitar esfuerzo físico en horas de calor, permanecer a la sombra, respirar por la nariz, no comer si no hay agua. NO beber orina ni agua de mar.
*   **Horarios de Consumo:** Amanecer (1/3 ración), Mediodía (sorbos pequeños), Atardecer (1/3 ración), Noche (1/3 ración).

**11.0 Recolección de Agua de Lluvia**
*   **Método 1: Lona/Plástico Extendido:** Inclinar lona/plástico para que el agua escurra a un balde.
*   **Método 2: Canaleta Improvisada:** Usar caña partida o un canal bajo un techo inclinado para dirigir el agua a un tanque.
*   **Método 3: Hojas Grandes (Emergencia):** Doblar hojas de plátano o bijao como embudo para recolectar en un recipiente.
*   **Consideraciones:** Dejar correr los primeros minutos (lava polvo). Recoger después de que el aire esté limpio. Es la fuente MÁS segura (puedes beberla directa), pero si cae sobre superficies sucias, hervir.

## 4.0 Troubleshooting y Adaptación Regional (Ecuador)
> [!bug] 🔴 TROUBLESHOOTING FATAL
> *   **Agua contaminada por radiación:** Ceniza flotando, color blanco lechoso, partículas brillantes/fosforescentes, peces/ranas muertos cerca. **ZONA DE MUERTE.** Hervir esta agua la concentra, no la purifica.
> *   **Agua tratada pero deteriorada:** Si el agua tratada tiene más de 24 horas sin refrigeración, o si la tapa estuvo suelta/abierta, o si cambia de color/olor, aparecen partículas nuevas, o alguien metió la mano. **Hervir de nuevo o DESCARTAR.**
> *   **Filtro Anti-Fallout fallido:** Si el agua sale rápido (>1 L en 5 min), el filtro no sirve; recompactar las capas. La tierra usada en este filtro es residuo radiactivo y debe ser enterrada a 50 cm lejos del refugio y fuentes de agua.
> *   **Deshidratación severa/crítica:** Confusión mental, pulso rápido y débil, respiración rápida, ojos hundidos, no hay orina, desmayo, pérdida de consciencia, convulsiones, piel azulada. **RIESGO DE MUERTE INMINENTE.** No dar líquidos si está inconsciente.

> [!example] 🌋 ADAPTACIÓN ECUADOR
> **Consideraciones Generales:**
> *   **Tiempos de Hervido por Altitud:** Es CRÍTICO ajustar el tiempo de hervido. A nivel del mar 1 min, Quito (2800m) ~90°C requiere 5 min, Páramo (4000m) ~86°C requiere 10-15 min. Cada 500m extra = 2 minutos más de hervido.
> *   **SODIS en Altitud Extrema:** Sobre 3500m, SODIS es casi inútil. Los rayos UV son más fuertes, pero la baja temperatura del agua no alcanza el efecto necesario. Tarda 2-3 DÍAS. SIEMPRE hervir en Sierra alta.
>
> **Adaptación por Región:**
> *   **🌊 COSTA (Esmeraldas, Manabí, Guayas, El Oro):**
>     *   **Fuentes:** Ríos abundantes (contaminados cerca de poblaciones), pozos comunes, lluvia en temporada húmeda (dic-mayo), cocos (agua interior segura).
>     *   **Técnicas:** Pozo en arena (cavar 50cm-1m en lechos de ríos secos o playa, dejar reposar 30 min, hervir).
>     *   **Post-Nuclear:** Tsunami trajo agua contaminada al interior; NO beber agua superficial por 72 horas mínimo. Pozo costero usable si no hay sal marina excesiva. Coco verde seguro. Los esteros y manglares concentran fallout marino por evaporación; NO usar agua de estuario. Pozos costeros poco profundos (<10 m) se contaminan en 7–14 días.
> *   **⛰️ SIERRA (Pichincha, Cotopaxi, Tungurahua, Azuay, etc.):**
>     *   **Fuentes:** Manantiales/vertientes (agua fría y clara), quebradas de montaña, ríos de altura, acequias (tratar siempre), lluvia, neblina/rocío (recolectable con telas).
>     *   **Páramo (sobre 3500m):** Vertientes de páramo (buena opción si no hay ceniza), lagunas de altura (relativamente limpia), humedales (agua filtrada por vegetación), riachuelos (agua de deshielo/lluvia).
>     *   **Cuidado:** Evitar agua cerca de minas (metales pesados), ríos en valles poblados. Cerca de volcanes activos, el agua puede tener azufre o minerales tóxicos.
>     *   **Post-Nuclear:** Vertientes de páramo son buena opción si no hay ceniza. Ríos desconfiar (ceniza de volcanes/explosión). Pozo profundo es MEJOR opción. Los bofedales del páramo actúan como esponjas de fallout; el agua que parece más limpia es la peor. Buscar vertientes que brotan de roca profunda en media-ladera, NUNCA agua acumulada en superficie.
> *   **🌳 AMAZONÍA (Napo, Orellana, Pastaza, Sucumbíos, Morona):**
>     *   **Fuentes:** Ríos principales (con sedimentos), quebradas pequeñas (mejor calidad), lluvia diaria, lianas de agua (cortar arriba primero, luego abajo), palmas (agua acumulada en bases de hojas), bambú (agua en entrenudos).
>     *   **Técnicas:** Filtro instantáneo con bambú (cortar bambú grueso, tapar un extremo, llenar con arena de río lavada, hervir). Barro filtrador (arcilla roja con agua, secar al sol, usar como pre-filtro).
>     *   **Peligros:** El agua puede contener parásitos intestinales, amebas, bacterias, larvas. SIEMPRE hervir mínimo 1 minuto.
>     *   **Post-Nuclear:** Ríos contaminados por polvo radioactivo; buscar agua de lluvia limpia. Bromelias en árboles pueden tener agua pura. NO beber agua de río por 1 semana mínimo. El dosel selvático intercepta fallout, pero la lluvia lo lava al suelo. El agua de río se "limpia" más rápido por dilución (5–7 días vs. 2 semanas), pero los sedimentos del fondo y las orillas quedan radiactivos por años. Beber del centro de corriente, jamás del remanso.

## 5.0 Fundamentos y Teoría Científica


<!-- Fuente: KIR-01 Agua Segura en las primeras 72 Horas.md -->
### 💧 KIR-01: AGUA SEGURA EN LAS PRIMERAS 72 HORAS

#### Obtención, Potabilización y Almacenamiento de Emergencia

---
> [!quote]- 📜 **LA VOZ DEL SOBREVIVIENTE**
>
> *"El agua es vida. Sin ella, tres días es todo lo que tienes. Pero agua sucia puede matarte igual de rápido. Aprende a encontrarla, aprende a limpiarla, y nunca la desperdicies."*  
> — Sabiduría de supervivencia andina

#### 🔴 LA REGLA FUNDAMENTAL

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


#### ⚡ RESUMEN ULTRA-RÁPIDO (1 minuto)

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

#### 📋 FASE 1: EVALUAR NECESIDADES DE AGUA

##### 1.1 ¿Cuánta Agua Necesitamos?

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

##### 1.2 Cálculo Rápido para tu Grupo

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

##### 1.3 Señales de Deshidratación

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

###### Prueba del Pellizco (Turgencia de Piel)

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


##### 1.4 Lectura Analógica de la Ebullición en Altura (Sierra)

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

#### 📋 FASE 2: LOCALIZAR FUENTES DE AGUA

> [!note]- 🎯 **OBJETIVO**
>
> Encontrar agua en tu entorno. Recuerda: CUALQUIER agua encontrada debe ser considerada contaminada hasta que la trates.

##### 2.1 Jerarquía de Fuentes de Agua (de más segura a menos segura)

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

##### 2.2 Cómo Encontrar Agua por Bioma (Ecuador)

###### 🌊 COSTA ECUATORIANA (Esmeraldas, Manabí, Guayas, El Oro)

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

###### ⛰️ SIERRA ECUATORIANA (Pichincha, Cotopaxi, Tungurahua, Azuay, etc.)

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

###### 🌳 AMAZONÍA ECUATORIANA (Napo, Orellana, Pastaza, Sucumbíos, Morona)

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

##### 2.3 Indicadores Naturales de Agua Cercana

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

##### 2.4 Reclasificación de Fuentes en Escenario Nuclear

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

#### 📋 FASE 3: POTABILIZACIÓN DEL AGUA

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

##### 3.1 Métodos de Potabilización - Resumen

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

##### 3.2 MÉTODO 1: HERVIDO (El Más Confiable)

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

##### 3.3 MÉTODO 2: SODIS (Desinfección Solar)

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

##### 3.4 MÉTODO 3: TRATAMIENTO QUÍMICO (Cloro/Yodo)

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

##### 3.5 MÉTODO 4: FILTRACIÓN IMPROVISADA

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

##### 3.6 MÉTODO 5: DESTILACIÓN SOLAR DE EMERGENCIA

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

##### 3.7 Resumen Visual: Árbol de Decisión de Potabilización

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

##### 3.8 MÉTODO 6: FILTRO ANTI-FALLOUT DE 3 CAPAS (TIERRA + CARBÓN + TELA)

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


> [!warning] REGLAS DE OPERACIÓN DEL FILTRO ANTI-FALLOUT
> - **Tierra:** sacar de **30 cm bajo la superficie** (la de arriba está contaminada). Mejor si es arcillosa, no arenosa.
> - **Carbón:** debe ser de **leña bien quemada y apagada**, NO de bolsa industrial con químicos. Triturar a grano de arroz.
> - **Velocidad:** si el agua sale rápido (>1 L en 5 min), el filtro no sirve — recompactar.
> - **Vida útil:** descartar después de **20 litros filtrados** o si empieza a oler. **La tierra usada es residuo radiactivo** — enterrarla a 50 cm, lejos del refugio y de cualquier fuente de agua.
> - **Marcar el balde** con una X grande para no confundirlo con uno limpio.
> - **DESPUÉS de filtrar, SIEMPRE hervir** 3 min (Sierra) / 1 min (Costa/Amazonía) para matar patógenos.
> - **NO bebas el primer litro** que sale — descártalo (arrastra polvo del filtro).

---
#### 📋 FASE 4: ALMACENAMIENTO Y RACIONAMIENTO

##### 4.1 Almacenamiento Seguro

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

##### 4.2 Racionamiento de Agua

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

##### 4.3 Recolección de Agua de Lluvia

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


##### 4.4 Inventario Pre-Evento de Agua Sellada (auditoría del refugio)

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
#### ⚠️ ERRORES FATALES CON EL AGUA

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
#### 📝 REGISTRO DE AGUA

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


##### Documentos Hijos de este KIR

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

##### Protocolos Maestros Relacionados

**ID**	**Título**
[[PC-A.4]]	Protocolo Maestro de Potabilización de Agua
[[PC-14.2 Obtención de Agua en Entornos Críticos]]	Obtención de Agua en Entornos Críticos

#### 🕊️ NOTA DE CIERRE

> [!quote]- 💪 **RECUERDA**
>
> *"El agua es vida. Cada gota cuenta. Aprende a encontrarla, aprende a limpiarla, y nunca la desperdicies.*
>
> *Nuestros ancestros vivieron miles de años sin plantas potabilizadoras, sin tuberías, sin botellas de plástico. Usaban su conocimiento del terreno, las plantas, y el fuego.*
>
> *Ese conocimiento no ha muerto. Está en estas páginas. Está ahora en tu mente. Úsalo."*


<!-- Fuente: NTA-KIR-01.1 Señales de Deshidratación.md -->
---
### 💧 NTA-KIR-01.1: SEÑALES DE DESHIDRATACIÓN

##### Reconocer los Niveles de Deshidratación y Actuar a Tiempo

---

> [!quote] 📜 **LA VOZ DEL SOBREVIVIENTE**
> 
> *"La sed es el último aviso del cuerpo, no el primero. Cuando tienes sed, ya perdiste el 2% del agua corporal. Cuando dejas de tener sed en el desierto, estás muriendo."*  
> — Superviviente del desierto de Sechura

---


#### 🎯 CONCEPTO CENTRAL

> [!abstract] 📖 **DEFINICIÓN**
> 
> La **deshidratación** ocurre cuando el cuerpo pierde más agua de la que ingiere. El cuerpo humano es 60% agua; perder solo el 10% puede ser fatal.
> 
> **En clima caliente ecuatoriano (costa, amazonía), la deshidratación puede matar en 24-48 horas.**

---

#### 📊 NIVELES DE DESHIDRATACIÓN

##### Pérdida de Agua Corporal y Efectos

```text
ESCALA DE DESHIDRATACIÓN:
═══════════════════════════════════════════════════════════

PORCENTAJE DE 
AGUA PERDIDA        EFECTOS                    NIVEL
─────────────────────────────────────────────────────────
    1%         Sed leve                        🟢 NORMAL
    │
    2%         Sed intensa, boca seca          🟡 LEVE
    │          Orina amarilla oscura
    │
    3-4%       Rendimiento físico -25%         🟡 LEVE
    │          Dolor de cabeza
    │          Irritabilidad
    │
    5-6%       Dificultad para concentrarse    🟠 MODERADA
    │          Fatiga intensa
    │          Piel menos elástica
    │
    7-8%       Mareos, debilidad               🔴 SEVERA
    │          Confusión mental
    │          Orina muy escasa/oscura
    │
    9-10%      Espasmos musculares             🔴 CRÍTICA
    │          Visión borrosa
    │          Dificultad para caminar
    │
    11-12%     Delirio, inconsciencia          ⚫ MORTAL
    │          Fallo renal
    │
    15-20%     MUERTE                          ⚫ FATAL
    ▼
═══════════════════════════════════════════════════════════
```

---

#### 🔍 CÓMO RECONOCER CADA NIVEL

##### 🟢 HIDRATACIÓN NORMAL (0-1% pérdida)

Señal

Qué observar

**Orina**

Clara o amarillo pálido

**Frecuencia**

Orinar cada 2-4 horas

**Piel**

Elástica, recupera rápido

**Estado mental**

Alerta, concentrado

**Energía**

Normal

> [!success] **OBJETIVO: Mantenerse aquí**

---

##### 🟡 DESHIDRATACIÓN LEVE (2-4% pérdida)

Señal

Qué observar

Verificación

**Sed**

Intensa, persistente

—

**Boca**

Seca, saliva espesa

Pasa la lengua por los labios

**Orina**

Amarillo oscuro, olor fuerte

Ver color en recipiente claro

**Frecuencia**

Orinar menos (cada 6+ horas)

Contar horas desde última vez

**Dolor de cabeza**

Leve a moderado

Típico en sienes o frente

**Fatiga**

Cansancio inusual

Tareas normales cuestan más

```text
PRUEBA DE LA PIEL (Turgencia):
═══════════════════════════════════════════════════════════

1. Pellizca suavemente la piel del dorso de la mano

   ┌─────────────┐
   │   /\  /\    │
   │  /  \/  \   │  ← Pellizca y levanta
   │             │
   └─────────────┘

2. Suelta y observa cuánto tarda en volver a su lugar

   NORMAL (hidratado):  < 1 segundo  ✅
   LEVE:                1-2 segundos 🟡
   MODERADA:            2-4 segundos 🟠
   SEVERA:              > 4 segundos 🔴

═══════════════════════════════════════════════════════════
```

> [!warning] **ACCIÓN REQUERIDA**
> 
> -   Beber agua inmediatamente
> -   500 ml en la próxima hora
> -   Descansar en sombra
> -   Reducir actividad física

---

##### 🟠 DESHIDRATACIÓN MODERADA (5-6% pérdida)

Señal

Qué observar

**Orina**

Muy oscura (color té) o casi nula

**Piel**

Tarda 2-4 segundos en volver

**Ojos**

Hundidos, menos brillo

**Boca**

Muy seca, lengua agrietada

**Pulso**

Más rápido de lo normal

**Debilidad**

Dificultad para levantarse

**Concentración**

Errores simples, olvidos

**Irritabilidad**

Mal humor, impaciencia

```text
PRUEBA DE LOS OJOS:
═══════════════════════════════════════════════════════════

NORMAL:                    DESHIDRATACIÓN:
    ┌─────────┐               ┌─────────┐
    │  ⚫     │               │         │
    │    👁️   │               │  ⚫ ← hundido
    │         │               │   👁️    │
    └─────────┘               └─────────┘

    Ojos brillantes,          Ojos hundidos en
    a nivel normal            las cuencas, opacos

═══════════════════════════════════════════════════════════
```

> [!danger] **ACCIÓN URGENTE**
> 
> -   **Dejar TODA actividad física**
> -   Beber agua con sal (1 cucharadita por litro) o suero oral
> -   Sombra completa, reposo total
> -   Humedecer ropa para refrescar
> -   Si no mejora en 1 hora: preparar evacuación

---

##### 🔴 DESHIDRATACIÓN SEVERA (7-10% pérdida)

Señal

Qué observar

**Orina**

Nula o gotas oscuras

**Piel**

Tarda >4 segundos en volver, se queda arrugada

**Consciencia**

Confusión, respuestas lentas

**Mareos**

No puede estar de pie

**Calambres**

Espasmos musculares dolorosos

**Corazón**

Latido muy rápido, irregular

**Temperatura**

Puede subir (fiebre)

**Respiración**

Rápida y superficial

```text
SIGNOS CRÍTICOS - RECONÓCELOS:
═══════════════════════════════════════════════════════════

⚠️ LA PERSONA:
  □ No sabe dónde está
  □ No reconoce a las personas
  □ Habla incoherencias
  □ No puede mantenerse sentada
  □ Tiene convulsiones o temblores severos
  □ Tiene piel muy caliente o muy fría
  □ No ha orinado en 12+ horas

═══════════════════════════════════════════════════════════
```

> [!danger] **EMERGENCIA MÉDICA**
> 
> -   **RIESGO DE MUERTE INMINENTE**
> -   Dar líquidos si está consciente (pequeños sorbos)
> -   **NO dar líquidos si está inconsciente** (riesgo de ahogamiento)
> -   Enfriar el cuerpo (paños húmedos, sombra)
> -   Posición de recuperación si inconsciente
> -   Buscar ayuda médica urgente
> -   Evacuar si es posible

---

##### ⚫ DESHIDRATACIÓN CRÍTICA/TERMINAL (>10% pérdida)

Señal

Significado

**Inconsciencia**

El cerebro no recibe suficiente sangre

**Piel azulada**

Circulación fallando

**No responde**

Coma inminente

**Convulsiones**

Daño cerebral en curso

**Ojos muy hundidos, sin lágrimas**

Deshidratación extrema

> [!fail] **SIN INTERVENCIÓN MÉDICA = MUERTE**
> 
> En este punto, la supervivencia depende de:
> 
> -   Rehidratación intravenosa (si hay acceso médico)
> -   Si no hay: intento de rehidratación oral muy gradual si hay cualquier nivel de consciencia
> -   Mantener vías respiratorias despejadas
> -   Posición de recuperación

---

#### 👶 GRUPOS VULNERABLES

##### Niños (especialmente menores de 5 años)

Los niños se deshidratan **MUCHO MÁS RÁPIDO** que los adultos.

```text
SEÑALES EN NIÑOS:
═══════════════════════════════════════════════════════════

🟡 LEVE:
  • Menos pañales mojados de lo normal
  • Llora sin lágrimas
  • Boca seca
  • Irritable, llorón

🟠 MODERADA:
  • No ha orinado en 6+ horas
  • Fontanela hundida (bebés - "mollera")
  • Ojos hundidos
  • Somnoliento inusualmente

🔴 SEVERA:
  • Fontanela muy hundida
  • Letárgico, difícil de despertar
  • Piel marmoleada (manchas)
  • Respiración rápida

⚠️ EN NIÑOS: Actuar con UN NIVEL de anticipación
   (Lo que sería "leve" en adulto, tratarlo como "moderado" en niño)

═══════════════════════════════════════════════════════════
```

##### Ancianos (+65 años)

```text
SEÑALES EN ANCIANOS:
═══════════════════════════════════════════════════════════

⚠️ DESAFÍOS:
  • Sienten MENOS sed (mecanismo deteriorado)
  • Piel normalmente menos elástica (prueba menos confiable)
  • Pueden confundirse incluso con deshidratación leve
  • Medicamentos pueden ocultar síntomas

✅ QUÉ VIGILAR:
  • Confusión o cambio de comportamiento
  • Mareos al levantarse
  • Caídas
  • Orina oscura o escasa

→ OFRECER agua cada 2 horas aunque no la pidan

═══════════════════════════════════════════════════════════
```

##### Embarazadas

```text
SEÑALES EN EMBARAZADAS:
═══════════════════════════════════════════════════════════

⚠️ RIESGOS ADICIONALES:
  • Necesitan MÁS agua (30% más)
  • Deshidratación puede causar contracciones
  • Afecta al bebé antes que a la madre

🔴 EMERGENCIA SI:
  • Contracciones antes de tiempo
  • Bebé no se mueve normalmente
  • Mareos severos
  • Sangrado

→ PRIORIDAD de agua en el grupo

═══════════════════════════════════════════════════════════
```

---

#### 📊 TABLA DE REFERENCIA RÁPIDA - COLOR DE ORINA

```text
ESCALA DE COLOR DE ORINA:
═══════════════════════════════════════════════════════════

    ┌─────────────────────────────────────────────────────┐
    │ ░░░░░░ │ Claro/Transparente  │ ✅ Bien hidratado   │
    ├────────┼─────────────────────┼─────────────────────┤
    │ ▒▒▒▒▒▒ │ Amarillo pálido     │ ✅ Hidratación OK   │
    ├────────┼─────────────────────┼─────────────────────┤
    │ ▓▓▓▓▓▓ │ Amarillo            │ 🟡 Beber más agua   │
    ├────────┼─────────────────────┼─────────────────────┤
    │ ██▓▓▓▓ │ Amarillo oscuro     │ 🟠 Deshidratado     │
    ├────────┼─────────────────────┼─────────────────────┤
    │ ██████ │ Color miel/ámbar    │ 🔴 Muy deshidratado │
    ├────────┼─────────────────────┼─────────────────────┤
    │ ██████ │ Marrón oscuro       │ ⚫ EMERGENCIA       │
    └────────┴─────────────────────┴─────────────────────┘

    ⚠️ Si no orinas en 12 horas = EMERGENCIA

═══════════════════════════════════════════════════════════
```

---

#### 💊 REHIDRATACIÓN: SUERO ORAL CASERO

> [!tip] **RECETA DE SUERO ORAL CASERO**
> 
> Cuando hay deshidratación moderada o severa, el agua sola no es suficiente. Necesitas reponer SALES.

```text
SUERO DE REHIDRATACIÓN ORAL (SRO) CASERO:
═══════════════════════════════════════════════════════════

INGREDIENTES:
  • 1 litro de agua (potabilizada/hervida)
  • 6 cucharaditas rasas de AZÚCAR (o 2 de panela rallada)
  • 1/2 cucharadita rasa de SAL

PREPARACIÓN:
  1. Hervir el agua (si no está potabilizada)
  2. Dejar enfriar a temperatura ambiente
  3. Añadir azúcar y sal
  4. Mezclar hasta disolver completamente
  5. Probar: debe saber menos salado que las lágrimas

DOSIFICACIÓN:
  • Adulto deshidratado: 200-400 ml cada hora
  • Niño: 50-100 ml cada 30 minutos
  • Sorbos pequeños y frecuentes (no tragos grandes)

⚠️ SI VOMITA:
  • Esperar 10 minutos
  • Continuar con sorbos MÁS pequeños
  • 1 cucharada cada 2-3 minutos

CONSERVACIÓN:
  • Usar en 24 horas
  • Mantener tapado y en sombra
  • Desechar si cambia de color u olor

═══════════════════════════════════════════════════════════
```

---

#### ❌ ERRORES COMUNES

> [!fail] **LO QUE LA GENTE HACE MAL**

Error

Por qué es peligroso

Corrección

Esperar a tener sed

Ya estás 2% deshidratado

Beber antes de tener sed

Beber mucho de golpe

Puede causar vómito, náusea

Sorbos pequeños frecuentes

Solo agua sin sales (severo)

No repone electrolitos

Usar suero oral

Ignorar color de orina

El mejor indicador

Revisar cada vez

Alcohol "refresca"

Deshidrata más

Nunca alcohol

Café/té para energía

Diuréticos (más pérdida)

Agua primero

"Ya orino, estoy bien"

El color importa

Verificar color

Trabajar en mediodía

Pérdida máxima

Descansar 11am-3pm

---

#### ✅ PREVENCIÓN

```text
CÓMO MANTENERSE HIDRATADO:
═══════════════════════════════════════════════════════════

REGLA GENERAL:
  • Mínimo 2 litros/día en reposo
  • 3-4 litros/día con actividad
  • 4-6 litros/día en calor extremo + actividad

ESTRATEGIAS:
  ☐ Beber ANTES de tener sed
  ☐ Sorbos pequeños frecuentes (cada 15-20 min si activo)
  ☐ Verificar color de orina
  ☐ Evitar actividad en horas de máximo calor
  ☐ Usar sombrero y ropa clara
  ☐ Descansar en sombra frecuentemente
  ☐ Si sudas mucho: añadir sal a la comida o agua

SEÑALES DE ALERTA TEMPRANA:
  → Boca seca
  → Orina oscureciendo
  → Dolor de cabeza leve
  → Fatiga inusual

  = BEBER MÁS AHORA

═══════════════════════════════════════════════════════════
```

---

#### 📋 CHECKLIST RÁPIDO DE DESHIDRATACIÓN

```text
EVALUACIÓN RÁPIDA - CHECKLIST:
═══════════════════════════════════════════════════════════

□ ¿ÚLTIMA VEZ QUE ORINÓ?
  Hace < 4 horas = OK
  Hace 4-8 horas = Atención
  Hace > 8 horas = PROBLEMA

□ ¿COLOR DE ORINA?
  Clara/pálida = OK
  Amarilla oscura = Deshidratación
  Marrón = EMERGENCIA

□ PRUEBA DE PIEL (pellizcar dorso mano):
  Regresa <1 seg = OK
  Regresa 1-2 seg = Leve
  Regresa >2 seg = PROBLEMA

□ ¿TIENE SED INTENSA?
  No = OK (o muy severo - paradójico)
  Sí = Deshidratación en curso

□ ¿CONFUSIÓN O MAREOS?
  No = OK o Leve
  Sí = Moderada o Severa

═══════════════════════════════════════════════════════════
```

---

**1.0 Principios Fundamentales de Potabilización:**
La potabilización busca eliminar o neutralizar patógenos (bacterias, virus, parásitos), partículas (tierra, sedimentos) y, en algunos casos, químicos. Ningún método es 100% perfecto; combinar métodos aumenta la seguridad.

**2.0 Física del Hervido en Altura:**
A mayor altitud, la presión atmosférica es menor. Esto provoca que el agua hierva a una temperatura más baja (por ejemplo, a 4000m hierve a ~86°C en lugar de 100°C). Menos calor significa que se necesita más tiempo de exposición para matar eficazmente a todos los patógenos. Por eso, en Quito (2800m), hervir 1 minuto no es suficiente, se requieren 5 minutos.

**3.0 Mecanismo de SODIS (Desinfección Solar):**
El método SODIS utiliza la radiación ultravioleta (UV-A y UV-B) del sol y el calor para desinfectar el agua. La radiación UV daña el ADN de bacterias, virus y algunos parásitos, impidiendo su reproducción y matándolos. El aumento de temperatura del agua (idealmente >50°C) acelera este proceso. Requiere agua relativamente clara para que la luz UV penetre y botellas transparentes de PET que permiten el paso de la radiación.

**4.0 Acción de los Agentes Químicos (Cloro y Yodo):**
El cloro (hipoclorito de sodio) y el yodo son agentes oxidantes. Reaccionan con las membranas celulares y el material genético de los microorganismos (bacterias, virus), destruyéndolos o inactivándolos. La efectividad depende de la concentración del químico, el tiempo de contacto y la turbidez del agua (la materia orgánica puede consumir el químico, reduciendo su acción).

**5.0 Principios de Filtración:**
La filtración es un proceso físico que remueve partículas suspendidas, sedimentos y parásitos grandes del agua al hacerla pasar a través de un medio poroso. Las capas de grava y arena actúan como barreras mecánicas. El carbón vegetal, además de filtrar partículas, tiene propiedades de adsorción, lo que significa que puede atraer y retener moléculas de químicos, toxinas y algunos compuestos que causan mal olor o sabor, mejorando la calidad organoléptica del agua. Sin embargo, los poros de los filtros caseros no son lo suficientemente pequeños para retener virus y la mayoría de las bacterias.

**6.0 Fundamentos de la Sedimentación:**
La sedimentación es un proceso pasivo que utiliza la gravedad para separar partículas suspendidas del agua. Al dejar el agua en reposo, las partículas más densas que el agua se asientan lentamente en el fondo del recipiente. Este método es un pre-tratamiento esencial para aguas muy turbias, ya que mejora la claridad y permite que otros métodos de desinfección (como el hervido o SODIS) sean más efectivos.

**7.0 Teoría de la Destilación Solar:**
La destilación solar imita el ciclo natural del agua. El calor del sol evapora el agua de una fuente contaminada. Al evaporarse, el agua deja atrás los contaminantes (sales, metales pesados, microorganismos, partículas radiactivas). El vapor de agua pura asciende, entra en contacto con una superficie más fría (el plástico), se condensa de nuevo en forma líquida y gotea en un recipiente de recolección. Este método es altamente efectivo para eliminar casi todo tipo de contaminantes, incluyendo la sal y la mayoría de los isótopos radiactivos, pero es lento.

**8.0 Fisiología de la Deshidratación:**
El cuerpo humano es aproximadamente 60% agua, esencial para todas las funciones vitales. La deshidratación ocurre cuando la pérdida de líquidos excede la ingesta. Una pérdida del 2% del peso corporal en agua ya causa sed y afecta el rendimiento. A medida que la deshidratación avanza, se altera el equilibrio de electrolitos, el volumen sanguíneo disminuye, afectando la función de órganos como riñones y cerebro, pudiendo llevar a confusión, fallo orgánico y muerte. La reposición de sales (electrolitos) es crucial en deshidratación moderada a severa, ya que el agua sola no es suficiente para restaurar el equilibrio interno.

**9.0 Radiación y Agua (Consideraciones Post-Nuclear):**
Los métodos de potabilización clásicos (hervido, SODIS, cloro, yodo) solo matan microorganismos; NO eliminan isótopos radiactivos como el cesio-137, yodo-131, estroncio-90 o plutonio. De hecho, hervir agua radiactiva es contraproducente porque el agua pura se evapora, CONCENTRANDO los isótopos en el residuo. El filtro anti-fallout de tierra arcillosa y carbón funciona por adsorción y filtración mecánica: la tierra arcillosa tiene una alta capacidad de intercambio iónico que puede retener isótopos como el cesio y el estroncio, mientras que el carbón puede adsorber yodo radiactivo y otras partículas. Este método reduce la exposición a partículas radiactivas, pero no las elimina por completo, y el filtro usado se convierte en residuo radiactivo. La lluvia post-detonación es peligrosa porque lava las partículas radiactivas de la atmósfera. El agua subterránea profunda es más segura porque las partículas radiactivas no penetran fácilmente en las capas freáticas profundas.