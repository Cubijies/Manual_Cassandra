---
id: NPE-2.5.9
capitulo: 2
volumen: I
titulo: Sistema Comunitario de Tratamiento de Agua
subtitulo: Del Hogar a la Aldea — Cuando el Agua Segura se Vuelve Responsabilidad Colectiva
tipo: Nota de Procedimiento Específico
version: 1.0-Piedra_Rosetta
estado: Completo
prioridad: CRÍTICA
tiempo_estimado: 2-4 semanas (construcción) + operación permanente
dificultad: Avanzada
nivel_riesgo: Alto
tags:
  - sistema-comunitario
  - tratamiento-agua
  - escala-comunidad
  - organizacion-social
  - turnos
  - estacion-tratamiento
  - produccion-agua
  - liderazgo
  - gestion-recursos
  - resiliencia-comunitaria
  - piedra-rosetta
  - ecuador
  - supervivencia
alias:
  - Estación de Agua Comunitaria
  - Centro de Tratamiento de Agua
  - Sistema Colectivo de Potabilización
  - Planta de Agua Artesanal
fecha_creacion: 2026-01-08
fecha_modificacion: 2026-01-27
protocolo_padre: "[[PC-2.5 Potabilización de Agua — Métodos Múltiples]]"
conexiones:
  - "[[NPE-2.5.1 Filtración con Arena y Grava (Filtro Biosand)]]"
  - "[[NPE-2.5.2 Filtración con Cerámica (Filtro de Vela)]]"
  - "[[NPE-2.5.3 Desinfección Solar (SODIS)]]"
  - "[[NPE-2.5.4 Hervido Eficiente con Estufa Rocket]]"
  - "[[NPE-2.5.5 Cloración con Hipoclorito Casero]]"
  - "[[NPE-2.5.6 Destilación Solar de Emergencia]]"
  - "[[NPE-2.5.7 Carbón Activado — Producción y Uso en Filtración]]"
  - "[[NPE-2.5.8 Pretratamiento del Agua]]"
  - "[[NTAG-2.5.2 Mano de Obra — Sistema Comunitario]]"
  - "[[PC-2.4 Almacenamiento Seguro de Agua]]"
requisitos_previos:
  - Dominio de NPE-2.5.1 a NPE-2.5.8 (métodos individuales)
  - Comunidad organizada con liderazgo definido
  - Fuente de agua identificada y evaluada
  - Terreno disponible para estación de tratamiento
  - Materiales de construcción básicos
  - Mínimo 3-5 personas capacitadas en tratamiento de agua
advertencia_critica: |
  ╔════════════════════════════════════════════════════════════════════════════╗
  ║  ⚠️ ADVERTENCIA PARA SISTEMAS COMUNITARIOS ⚠️                             ║
  ╠════════════════════════════════════════════════════════════════════════════╣
  ║                                                                            ║
  ║  UN SISTEMA COMUNITARIO MAL GESTIONADO ES PEOR QUE NINGÚN SISTEMA        ║
  ║                                                                            ║
  ║  Riesgos específicos de escala comunitaria:                               ║
  ║                                                                            ║
  ║  • FALSA SEGURIDAD: La gente confía en "el sistema" y baja la guardia    ║
  ║  • DILUCIÓN DE RESPONSABILIDAD: "Alguien más lo habrá verificado"        ║
  ║  • CONTAMINACIÓN MASIVA: Un error afecta a 50-100 personas, no a 5       ║
  ║  • EPIDEMIA EXPLOSIVA: Brotes se propagan en horas, no días              ║
  ║  • COLAPSO SOCIAL: Crisis de confianza si el sistema falla               ║
  ║                                                                            ║
  ║  ══════════════════════════════════════════════════════════════════════   ║
  ║                                                                            ║
  ║  REQUISITOS NO NEGOCIABLES:                                                ║
  ║                                                                            ║
  ║  1. Mínimo 3 operadores capacitados (nunca depender de 1 persona)         ║
  ║  2. Sistema de verificación con doble chequeo                              ║
  ║  3. Registros diarios obligatorios                                         ║
  ║  4. Protocolo de cierre si hay fallo (NO distribuir agua dudosa)          ║
  ║  5. Comunicación clara a toda la comunidad sobre estado del sistema       ║
  ║                                                                            ║
  ║  SI NO PUEDES CUMPLIR ESTOS REQUISITOS:                                   ║
  ║  → Mantén sistemas familiares individuales                                 ║
  ║  → Es más seguro que un sistema comunitario mal operado                   ║
  ║                                                                            ║
  ╚════════════════════════════════════════════════════════════════════════════╝
escalas_de_sistema:
  familiar:
    personas: 5-7
    litros_dia: 25-50
    operadores: 1
    documento: NPE-2.5.1 a NPE-2.5.8
  grupo_pequeno:
    personas: 15-25
    litros_dia: 100-175
    operadores: 2
    documento: Esta NPE (escala mínima)
  comunidad_mediana:
    personas: 50-75
    litros_dia: 350-525
    operadores: 3-4
    documento: Esta NPE (escala objetivo)
  comunidad_grande:
    personas: 100-150
    litros_dia: 700-1000
    operadores: 5-6
    documento: Esta NPE (escala máxima)
capacidad_metodos_escala:
  filtro_biosand_grande:
    capacidad_litros_dia: 200-400
    cantidad_necesaria_100_personas: 2-3
    tiempo_construccion: 3-5 días cada uno
  banco_sodis:
    capacidad_litros_dia: 50-100
    cantidad_necesaria_100_personas: 5-10 bancos
    tiempo_construccion: 1-2 días cada banco
  estufa_rocket_comunitaria:
    capacidad_litros_dia: 100-200
    cantidad_necesaria_100_personas: 2-3
    tiempo_construccion: 2-3 días cada una
  tanque_cloracion:
    capacidad_litros_dia: 500-1000
    cantidad_necesaria_100_personas: 1
    tiempo_construccion: 1 día
roles_operativos:
  coordinador_agua:
    cantidad: 1
    dedicacion: 4-6 horas/día
    responsabilidades:
      - Supervisión general del sistema
      - Gestión de turnos y personal
      - Control de inventario
      - Comunicación con liderazgo comunitario
      - Decisiones de emergencia
  operador_tratamiento:
    cantidad: 2-4
    dedicacion: 4-6 horas/turno
    responsabilidades:
      - Operación directa de equipos
      - Pretratamiento y filtración
      - Desinfección
      - Registros de producción
  operador_distribucion:
    cantidad: 1-2
    dedicacion: 2-4 horas/día
    responsabilidades:
      - Entrega de agua a familias
      - Control de recipientes limpios
      - Registro de distribución
  operador_mantenimiento:
    cantidad: 1
    dedicacion: 2-4 horas/día (variable)
    responsabilidades:
      - Limpieza de instalaciones
      - Mantenimiento preventivo
      - Reparaciones menores
      - Recolección de materiales
bibliografia:
  - CAWST (2017). Introduction to Drinking Water Quality Testing
  - Sphere Association (2018). The Sphere Handbook - Water Supply Standard
  - WHO (2017). Guidelines for Drinking-water Quality, 4th edition
  - CDC (2014). Planning for Water Treatment During Emergencies
  - UNICEF (2008). Emergency Water Supply Guidelines
  - IRC International Water and Sanitation Centre. Community Management Models
  - Experiencias documentadas de juntas de agua comunitarias, Ecuador
bibliografia_detectada:
  - MonterosCetalPapasNativasdelEcuadorINIAP_2011
---

# 🏛️ NPE-2.5.9: SISTEMA COMUNITARIO DE TRATAMIENTO DE AGUA

> [!quote]- 📜 VOZ DE LA COMUNIDAD
>
> *"En el terremoto del 2016, los que sobrevivimos mejor no fuimos los que tenían más provisiones guardadas — fuimos los que nos organizamos más rápido. El agua era el primer problema: cien personas, un solo pozo que quizás estaba contaminado. Al tercer día ya teníamos turnos, filtros improvisados, una fogata comunitaria que no se apagaba nunca. Una sola familia no puede hervir agua para cien. Pero cien familias organizadas pueden hervir agua para mil."*
>
> — Testimonio de sobreviviente, Pedernales, Manabí, Ecuador, 2016

---

> [!summary]- 📑 Contenido de Esta Nota
>
> ```toc
> min_depth: 1
> max_depth: 3
> ```

---

## 📌 RESUMEN RÁPIDO

> [!info]- ⚡ EN 30 SEGUNDOS
>
> **¿Qué es?** Un sistema centralizado de tratamiento de agua que sirve a una comunidad de 50-100+ personas, operado por un equipo rotativo de voluntarios capacitados.
>
> **¿Para qué?**
>
> - Eficiencia: Tratar agua para 100 personas es más eficiente que 20 familias tratando por separado
> - Especialización: Operadores dedicados hacen mejor trabajo que todos haciendo todo
> - Resiliencia: Si una familia falla, el sistema comunitario la respalda
>
> **¿Cuánto toma construir?** 2-4 semanas (según escala y recursos)
>
> **¿Qué necesito?**
>
> - Mínimo 50 personas organizadas dispuestas a participar
> - 3-6 voluntarios para operar el sistema
> - Espacio para estación de tratamiento (mínimo 4x4 metros)
> - Fuente de agua accesible
> - Materiales de construcción básicos

---

# ⚠️ ANTES DE EMPEZAR

## 🔴 Advertencias Críticas

> [!danger]- 🔴 LEE ESTO PRIMERO
>
> **1. LA ESCALA AMPLIFICA ERRORES**
> - Un error en sistema familiar afecta 5-7 personas
> - Un error en sistema comunitario afecta 50-100+ personas
> - Las epidemias comunitarias son explosivas y mortales
>
> **2. LA ORGANIZACIÓN ES TAN IMPORTANTE COMO LA TÉCNICA**
> - Un sistema técnicamente perfecto falla si nadie lo opera
> - Turnos, responsabilidades y rendición de cuentas son obligatorios
> - Sin liderazgo claro, el sistema colapsa en semanas
>
> **3. NUNCA DISTRIBUIR AGUA DUDOSA**
> - Si hay cualquier falla en el proceso → NO distribuir
> - Es mejor que la gente use sus métodos familiares temporalmente
> - Distribuir agua contaminada destruye la confianza permanentemente
>
> **4. MANTENER SISTEMAS FAMILIARES DE RESPALDO**
> - Cada familia debe conservar capacidad de tratar su propia agua
> - El sistema comunitario es complemento, no reemplazo total
> - En emergencias, los sistemas familiares son el respaldo

## 🟡 Prerrequisitos

> [!warning]- ✅ VERIFICA ANTES DE INICIAR
>
> **Organizativos:**
> - [ ] Comunidad de mínimo 50 personas comprometidas
> - [ ] Liderazgo comunitario definido y funcional
> - [ ] Acuerdo comunitario sobre participación y responsabilidades
> - [ ] Mínimo 5 personas dispuestas a capacitarse como operadores
>
> **Técnicos:**
> - [ ] Al menos 2 personas dominan NPE-2.5.1 a NPE-2.5.8
> - [ ] Fuente de agua identificada y evaluada
> - [ ] Capacidad de producir/obtener materiales de construcción
>
> **Espaciales:**
> - [ ] Terreno disponible para estación (mínimo 16 m²)
> - [ ] Acceso a fuente de agua desde el terreno
> - [ ] Ubicación central para facilitar distribución
>
> **Materiales básicos:**
> - [ ] Recipientes grandes (tanques, bidones, tinajas)
> - [ ] Materiales para construir filtros a escala
> - [ ] Herramientas de construcción
> - [ ] Combustible o área para SODIS

## 📊 Alternativas por Nivel de Recursos

> [!info]- 🔵 🟡 🔴 Tabla: Alternativas por Nivel de Recursos (Click para expandir/contraer)
>
> Elemento	🔵 Alfa (Ideal)	🟡 Beta (Limitado)	🔴 Gamma (Primitivo)
> **Estructura**	Construcción dedicada con techo	Ramada/cobertizo	Área despejada con toldo
> **Tanques**	IBC 1000L o tanques rotoplas	Bidones 200L múltiples	Tinajas de barro grandes
> **Filtros**	Biosand de concreto grandes	Bidones adaptados	Canastos con arena
> **Desinfección**	Cloración + UV	Hervido comunitario	SODIS en escala
> **Distribución**	Punto con grifo	Baldes con tapa	Cucharones designados

---

# 🔬 FUNDAMENTO — POR QUÉ ESCALAR

> [!abstract]- 📚 ECONOMÍA DE ESCALA EN TRATAMIENTO DE AGUA (Click para expandir/contraer)
>
> ## Por Qué un Sistema Comunitario es Más Eficiente
>
> **Comparación: 20 Familias Individuales vs 1 Sistema Comunitario**
>
> > [!info]- 📊 Tabla: Comparación de Eficiencia (Click para expandir/contraer)
> >
> > Factor	20 Sistemas Familiares	1 Sistema Comunitario
> > **Filtros Biosand**	20 filtros pequeños	2-3 filtros grandes
> > **Tiempo construcción**	20 × 8 horas = 160 h	3 × 20 horas = 60 h
> > **Arena necesaria**	20 × 30 kg = 600 kg	3 × 80 kg = 240 kg
> > **Operadores diarios**	20 personas (1/familia)	2-3 personas
> > **Horas/día totales**	20 × 1 hora = 20 h	2 × 4 horas = 8 h
> > **Verificación calidad**	Inconsistente	Estandarizada
> > **Conocimiento requerido**	Todos deben saber	Especialistas
>
> ## Ventajas Cualitativas
>
> 1. **Especialización:** Operadores dedicados desarrollan experticia
> 2. **Consistencia:** Mismo proceso, misma calidad, siempre
> 3. **Verificación:** Más fácil controlar 1 sistema que 20
> 4. **Resiliencia:** Si un operador enferma, hay respaldo
> 5. **Recursos compartidos:** Un tanque grande vs muchos pequeños
>
> ## Desventajas y Mitigaciones
>
> > [!info]- 📊 Tabla: Desventajas y Mitigaciones (Click para expandir/contraer)
> >
> > Desventaja	Mitigación
> > Punto único de fallo	Mantener sistemas familiares de respaldo
> > Dependencia de operadores	Capacitar 5-6 personas, no solo 2
> > Conflictos por turnos	Reglas claras, rotación equitativa
> > Distancia para algunas familias	Puntos de distribución secundarios

---

# 📊 DIMENSIONAMIENTO DEL SISTEMA

## 📐 Paso 1: Calcular Demanda de Agua

> [!info]- 📐 ESTÁNDAR MÍNIMO DE SUPERVIVENCIA
>
> - **7 litros por persona por día** — Mínimo absoluto (beber + cocinar)
> - **15 litros por persona por día** — Estándar recomendado (incluye higiene básica)
> - **20 litros por persona por día** — Óptimo (permite higiene completa)
>
> > [!example]- CÁLCULO DE DEMANDA
> >
> > ```mermaid
> > graph TD
> > A[Población] --> B[Litros por Persona por Día]
> > A & B --> C{"Demanda Diaria =<br>Población × L/p/d"}
> > C --> D[FACTOR DE SEGURIDAD: ×1.2]
> > D --> E[Demanda de Diseño]
> > ```

**EJEMPLOS:**
- **50 personas** × 7 L = 350 litros/día (mínimo)
- **50 personas** × 15 L = 750 litros/día (recomendado)
- **100 personas** × 7 L = 700 litros/día (mínimo)
- **100 personas** × 15 L = 1,500 litros/día (recomendado)

**FACTOR DE SEGURIDAD:** Multiplicar por 1.2 (pérdidas, picos)
**Demanda de Diseño** = Demanda Diaria × 1.2

## 📏 Paso 2: Dimensionar Componentes

> [!info]- 📊 Tabla de Dimensionamiento por Tamaño de Comunidad (Click para expandir/contraer)
>
> Componente	50 Personas	75 Personas	100 Personas
> **Demanda (15 L/p/d)**	750 L/día	1,125 L/día	1,500 L/día
> **Demanda diseño (+20%)**	900 L/día	1,350 L/día	1,800 L/día
> **Tanque agua cruda**	500 L	750 L	1,000 L
> **Tanque sedimentación**	500 L	750 L	1,000 L
> **Filtros Biosand grandes**	2 unidades	3 unidades	4 unidades
> **Tanque agua tratada**	1,000 L	1,500 L	2,000 L
> **Estufas Rocket (si hervido)**	2 unidades	3 unidades	4 unidades
> **Área SODIS (m²)**	10 m²	15 m²	20 m²
> **Operadores por turno**	2	2-3	3
> **Total operadores (rotación)**	4-6	6-8	8-10

## ⚙️ Paso 3: Seleccionar Métodos de Tratamiento

> [!example]- DIAGRAMA DE SELECCIÓN
>
> ```mermaid
> flowchart TD
> A["¿Tienes cloro/hipoclorito<br>disponible de forma sostenible?"] -->|SÍ| B["CLORACIÓN como método principal<br>(NPE-2.5.5) + Filtración previa<br>Capacidad: 500-1000 L/hora<br>Personal: 1 operador"]
>
> A -->|NO| C["¿Tienes combustible abundante (leña)?"]
> C -->|SÍ| D["HERVIDO COMUNITARIO<br>(NPE-2.5.4)<br>Capacidad: 50-100 L/hora por estufa<br>Personal: 1 operador por estufa"]
>
> C -->|NO| E["¿Tienes sol confiable (6+ horas)?"]
> E -->|SÍ| F["SODIS MASIVO<br>(NPE-2.5.3)<br>Capacidad: 200-500 L/día<br>Personal: 1 operador"]
>
> E -->|NO| G["FILTRACIÓN MÚLTIPLE<br>(Biosand + Cerámica + Carbón)<br>Menor seguridad, último recurso"]
> ```

---

# 🏗️ FASE 1 — DISEÑO Y PLANIFICACIÓN

> [!note]- ⏱️ Duración estimada: 3-5 días

## 📍 Paso 1.1: Seleccionar Ubicación

> [!example]- Diagrama de Ubicación Ideal
>
> ```mermaid
> flowchart TD
> subgraph Contaminación[Zona de Exclusión]
>     direction LR
>     L[❌ Letrinas<br>mínimo 30m<br>pendiente ABAJO]
> end
>
> subgraph Estación[Punto de Tratamiento]
>     E["🏗️ ESTACIÓN DE AGUA<br>Punto más alto posible"]
> end
>
> subgraph Comunidad
>     direction TB
>     C["🛣️ CAMINO PRINCIPAL<br>(acceso para todos)"]
>     V["🏠 🏠 🏠 🏠<br>Viviendas cercanas<br>(distribución fácil)"]
> end
>
> subgraph Fuente
>     F["💧 Fuente de agua<br>(lo más cerca posible)"]
> end
>
> L -- "30m (pendiente abajo)" --> E
> E --> C
> C --> V
> F --> E
> ```

**CHECKLIST DE UBICACIÓN:**
- [ ] Mínimo 30 metros de letrinas/fosas sépticas
- [ ] Pendiente **arriba** de fuentes de contaminación
- [ ] Accesible para toda la comunidad
- [ ] Cerca de fuente de agua (reduce acarreo)
- [ ] Espacio para expansión futura
- [ ] Sol directo si se usará SODIS
- [ ] Sombra parcial para almacenamiento

## 🗺️ Paso 1.2: Diseñar Layout de la Estación

> [!example]- LAYOUT MODELO — ESTACIÓN PARA 100 PERSONAS (Click para expandir/contraer)
>
> ```mermaid
> flowchart TD
> subgraph P["ÁREA DE PRETRATAMIENTO"]
>     direction LR
>     TC["TANQUE AGUA CRUDA 1000L"]
>     TS["TANQUE SEDIMENTAC. 1000L"]
>     TC --> TS
> end
>
> subgraph F["ÁREA DE FILTRACIÓN<br>(4 Filtros Biosand)"]
>     FB1["FILTRO BIO 1"]
>     FB2["FILTRO BIO 2"]
>     FB3["FILTRO BIO 3"]
>     FB4["FILTRO BIO 4"]
> end
>
> subgraph D["ÁREA DE DESINFECCIÓN"]
>     direction LR
>     DC["OPCIÓN A:<br>TANQUE CLORACIÓN"]
>     DH["OPCIÓN B:<br>ESTUFAS ROCKET 🔥"]
>     DS["OPCIÓN C:<br>SODIS BANCOS ☀️"]
> end
>
> subgraph A["ÁREA DE ALMACENAMIENTO<br>TANQUE AGUA TRATADA 2000L"]
> end
>
> subgraph PD["PUNTO DE DISTRIBUCIÓN"]
>     G["🚰 GRIFO + MESA DE REGISTRO"]
>     W["══════════════════════════════<br>ÁREA DE ESPERA (sombra)"]
> end
>
> TS --> F
> FB1 & FB2 & FB3 & FB4 --> D
> DC & DH & DS --> A
> A --> PD
> ```
>
> **DIMENSIONES APROXIMADAS:**
> - **Área total:** 6m × 8m = 48 m² (mínimo)
> - **Área pretratamiento:** 2m × 4m
> - **Área filtración:** 3m × 4m
> - **Área desinfección:** 2m × 4m (variable)
> - **Área almacenamiento:** 2m × 3m
> - **Punto distribución:** 2m × 4m

## 📦 Paso 1.3: Calcular Materiales

> [!info]- 📋 Lista Maestra de Materiales (Sistema para 100 personas) (Click para expandir/contraer)
>
> Componente	Materiales	Cantidad	Alternativa
> **Tanque agua cruda**	IBC 1000L o equivalente	1	Bidones 200L × 5
> **Tanque sedimentación**	IBC 1000L o equivalente	1	Bidones 200L × 5
> **Filtros Biosand**	Ver NPE-2.5.1 (escala grande)	4	Bidones adaptados
> **Tanque agua tratada**	Tanque rotoplas 2000L	1	Bidones 200L × 10
> **Arena filtros**	Arena sílice/río procesada	400 kg	Arena local tamizada
> **Grava filtros**	Grava clasificada	200 kg	Piedra de río
> **Estructura/techo**	Postes + caña/teja	Variable	Plástico/lona
> **Tubería/manguera**	PVC 1" o manguera	20 metros	Bambú hueco
> **Grifos/válvulas**	Llaves de paso	6-8	Tapones de madera
> **Cloro (si aplica)**	Hipoclorito 5%	5 L/mes	Producción casera
> **Herramientas**	Palas, baldes, coladores	Set completo	Improvisadas

---

# 🏗️ FASE 2 — CONSTRUCCIÓN DE LA ESTACIÓN

> [!note]- ⏱️ Duración estimada: 2-3 semanas con cuadrilla de 6-10 personas

## 👷‍♂️ Paso 2.1: Organizar Cuadrillas de Trabajo

> [!example]- ORGANIZACIÓN DE CUADRILLAS
>
> ```mermaid
> flowchart TD
> subgraph C1["CUADRILLA 1: PREPARACIÓN DE SITIO<br>(Días 1-3, 4-6 personas)"]
>     T1["Tareas:<br>Limpiar/nivelar terreno,<br>Marcar ubicaciones,<br>Excavar bases, drenaje"]
>     M1["Materiales:<br>Palas, picos, estacas, cuerda"]
> end
>
> subgraph C2["CUADRILLA 2: ESTRUCTURA Y TECHO<br>(Días 4-7, 4-6 personas)"]
>     T2["Tareas:<br>Instalar postes,<br>Estructura de techo,<br>Colocar cubierta, mesas"]
>     M2["Materiales:<br>Postes, amarres, cubierta, clavos"]
> end
>
> subgraph C3["CUADRILLA 3: TANQUES Y TUBERÍAS<br>(Días 5-10, 3-4 personas)"]
>     T3["Tareas:<br>Instalar tanques,<br>Conectar tuberías,<br>Probar flujo"]
>     M3["Materiales:<br>Tanques, tubería, grifos"]
> end
>
> subgraph C4["CUADRILLA 4: FILTROS<br>(Días 8-14, 4-6 personas especializadas)"]
>     T4["Tareas:<br>Construir contenedores,<br>Procesar arena/grava,<br>Llenar filtros, iniciar maduración"]
>     M4["Materiales:<br>Ver NPE-2.5.1"]
> end
>
> subgraph C5["CUADRILLA 5: ACABADOS<br>(Días 12-18, 3-4 personas)"]
>     T5["Tareas:<br>Punto de distribución,<br>Señalización, cercado,<br>Limpieza final"]
>     M5["Materiales:<br>Madera, pintura, rótulos"]
> end
> ```

## 📅 Paso 2.2: Secuencia de Construcción

> [!info]- 📅 Semana 1 (Click para expandir/contraer)
>
> Día	Actividad Principal	Personal	Verificación
> **1**	Limpieza terreno, marcación	6	Niveles correctos
> **2**	Excavación bases, drenaje	6	Pendientes verificadas
> **3**	Compactación bases	4	Bases firmes
> **4**	Instalación postes	6	Postes nivelados
> **5**	Estructura techo	6	Estable
> **6**	Cubierta techo	4	Sin goteras
> **7**	Descanso/ajustes	2	Revisión general

> [!info]- 📅 Semana 2 (Click para expandir/contraer)
>
> Día	Actividad Principal	Personal	Verificación
> **8**	Posicionar tanques	4	Niveles, estabilidad
> **9**	Conectar tuberías	3	Sin fugas
> **10**	Construir contenedores filtro	6	Según NPE-2.5.1
> **11**	Procesar arena	6	Tamizado, lavado
> **12**	Procesar grava	4	Clasificada
> **13**	Llenar primer filtro	4	Capas correctas
> **14**	Llenar segundo filtro	4	Capas correctas

> [!info]- 📅 Semana 3 (Click para expandir/contraer)
>
> Día	Actividad Principal	Personal	Verificación
> **15**	Llenar filtros 3 y 4	4	Capas correctas
> **16**	Punto de distribución	4	Funcional
> **17**	Área de desinfección	4	Según método elegido
> **18**	Pruebas de flujo completo	3	Sistema funciona
> **19**	Ajustes y correcciones	4	Todo operativo
> **20**	Capacitación operadores	Todos	Demostración completa
> **21**	Inauguración + inicio maduración	Comunidad	Celebración comunitaria

## 🛠️ Paso 2.3: Construcción de Filtros a Escala Comunitaria

> [!tip]- 📐 ESCALA GRANDE — DIFERENCIAS CON FILTRO FAMILIAR
>
> ```mermaid
> graph TD
>     subgraph Familiar["FILTRO FAMILIAR (NPE-2.5.1)"]
>         A1["50-60 cm diámetro<br>80-100 cm altura<br>Capacidad: 30-50 L/hora<br>Arena: 25-30 kg<br>Grava: 15-20 kg"]
>     end
>
>     subgraph Comunitario["FILTRO COMUNITARIO"]
>         A2["80-100 cm diámetro<br>120-150 cm altura<br>Capacidad: 100-200 L/hora<br>Arena: 60-100 kg<br>Grava: 30-50 kg"]
>     end
> ```

> [!info]- 📊 Opciones de Contenedor para Filtro Comunitario (Click para expandir/contraer)
>
> Opción	Ventajas	Desventajas	Capacidad
> **Tanque IBC cortado**	Fácil, grande, duradero	Necesita modificación	150-200 L/h
> **Bidón 200L**	Disponible, fácil	Menor capacidad	80-120 L/h
> **Tinaja de barro grande**	Local, sin costo	Frágil, pesada	60-100 L/h
> **Ferrocemento construido**	Permanente, exacto	Requiere habilidad	150-250 L/h

> [!example]- Especificaciones para Filtro Comunitario (Bidón 200L) (Click para expandir/contraer)
>
> ```
> ┌─────────────────────────────────────┐
> │ Tapa removible                      │
> ├─────────────────────────────────────┤ ← Difusor (placa perforada)
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │
> │ ░░░░░░░░ AGUA ESTANCADA ░░░░░░░░░░ │ ← 5 cm sobre arena
> ├─────────────────────────────────────┤
> │ ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒ │ ← SCHMUTZDECKE (Biocapa)
> ├─────────────────────────────────────┤
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │ ← ARENA FINA
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │ 55-60 cm
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │ (50-60 kg)
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │
> │ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │
> ├─────────────────────────────────────┤
> │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │ ← GRAVA FINA (5 cm)
> ├─────────────────────────────────────┤
> │ ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●● │ ← GRAVA GRUESA (5 cm)
> ├─────────────────────────────────────┤
> │ ○○○○○○○○○○○○○○○○○○○○○○○○○○○○○○○○○○ │ ← GRAVA MUY GRUESA (5 cm)
> └──────────────────┬──────────────────┘
>                    │
>                  ┌──┴──┐
>                  │ ← Tubo de salida (PVC 1" o manguera)
>                  │ 🚰 │
>                  └─────┘
> ```

---

# 👥 FASE 3 — ORGANIZACIÓN DEL PERSONAL

> [!note]- ⏱️ Esta fase es CRÍTICA — un sistema sin personal organizado FALLARÁ

## 🏛️ Paso 3.1: Estructura Organizativa

> [!example]- DIAGRAMA ESTRUCTURA
>
> ```mermaid
> flowchart TD
>     A["ASAMBLEA/JUNTA COMUNITARIA<br>(Autoridad máxima)"]
>     A --> B["COORDINADOR/A DEL AGUA<br>(1 persona + 1 suplente)"]
>
>     B --> C1["OPERADORES DE TRATAMIENTO<br>(4-6 personas en rotación)"]
>     B --> C2["OPERADOR/A DE DISTRIBUCIÓN<br>(2 personas en rotación)"]
>     B --> C3["OPERADOR/A DE MANTENIMIENTO<br>(2 personas en rotación)"]
> ```

## 👤 Paso 3.2: Descripción de Roles

> [!abstract]- 👤 **COORDINADOR/A DEL AGUA** (Click para expandir/contraer)
>
> **Dedicación:** 4-6 horas/día
>
> **Perfil requerido:**
> - Persona respetada en la comunidad
> - Capacidad de organización y liderazgo
> - Sabe leer y escribir
> - Disponibilidad de tiempo
> - Capacitación completa en todos los métodos
>
> **Responsabilidades diarias:**
> - [ ] Verificar que operadores llegaron a su turno
> - [ ] Revisar registros del día anterior
> - [ ] Supervisar calidad del agua producida
> - [ ] Resolver problemas operativos
> - [ ] Actualizar inventario de suministros
>
> **Responsabilidades semanales:**
> - [ ] Elaborar turnos de la próxima semana
> - [ ] Reunión con operadores (problemas, mejoras)
> - [ ] Informe a autoridad comunitaria
> - [ ] Verificar estado de equipos
>
> **Responsabilidades mensuales:**
> - [ ] Inventario completo de materiales
> - [ ] Planificar mantenimiento mayor
> - [ ] Evaluar desempeño de operadores
> - [ ] Capacitación de respaldo a nuevos miembros

> [!abstract]- 👷 **OPERADORES DE TRATAMIENTO** (Click para expandir/contraer)
>
> **Cantidad:** 4-6 personas (rotación de 2 por día)
> **Dedicación:** 4-6 horas por turno
>
> **Perfil requerido:**
> - Capacidad física para cargar agua
> - Atención al detalle
> - Capacitación en NPE-2.5.1 a NPE-2.5.8
> - Puntualidad y responsabilidad
>
> > [!info]- 📅 Tareas del Turno (Click para expandir/contraer)
> >
> > Hora	Actividad
> > **0:00**	Llegada, revisión de estado del sistema
> > **0:15**	Acarrear agua cruda a tanque inicial
> > **1:00**	Iniciar pretratamiento (si es necesario)
> > **1:30**	Cargar filtros con agua pretratada
> > **2:00**	Monitorear flujo de filtros
> > **2:30**	Desinfección del agua filtrada
> > **3:00**	Transferir a tanque de almacenamiento
> > **3:30**	Limpieza de área de trabajo
> > **4:00**	Registro de producción
> > **4:15**	Entrega a siguiente turno o cierre
>
> **Reglas inviolables:**
> - ⚠️ **NUNCA** operar solo (mínimo 2 personas)
> - ⚠️ **NUNCA** saltar pasos del protocolo
> - ✅ **SIEMPRE** registrar todo
> - ✅ **SIEMPRE** reportar anomalías al coordinador

> [!abstract]- 🚰 **OPERADOR/A DE DISTRIBUCIÓN** (Click para expandir/contraer)
>
> **Cantidad:** 2 personas (rotación)
> **Dedicación:** 2-4 horas/día (horarios de distribución)
>
> **Perfil requerido:**
> - Buena relación con la comunidad
> - Capacidad de manejo de conflictos
> - Sabe leer y escribir (registro)
> - Conoce a todas las familias
>
> **Tareas:**
> - Abrir punto de distribución en horarios establecidos
> - Verificar que recipientes de familias estén limpios
> - Servir la cantidad asignada por familia
> - Registrar entrega (familia, cantidad, hora)
> - Rechazar recipientes sucios (con amabilidad y firmeza)
> - Cerrar punto y asegurar tanque al final
>
> **Reglas de distribución:**
> - ✅ Solo se entrega en recipientes **LIMPIO**S con **TAPA**
> - ✅ Cantidad según tamaño de familia (ver tabla)
> - ❌ No se guarda agua "para mañana" — producción diaria
> - 🎯 Prioridad: familias con niños pequeños, ancianos, enfermos

> [!abstract]- 🔧 **OPERADOR/A DE MANTENIMIENTO** (Click para expandir/contraer)
>
> **Cantidad:** 2 personas (rotación o según necesidad)
> **Dedicación:** 2-4 horas/día (variable)
>
> **Perfil requerido:**
> - Habilidades manuales/construcción
> - Conocimiento de todos los componentes
> - Capacidad de identificar problemas antes de que ocurran
>
> **Tareas diarias:**
> - [ ] Limpieza general de la estación
> - [ ] Verificar que no haya fugas
> - [ ] Limpiar difusores de filtros
> - [ ] Verificar flujo de filtros
>
> **Tareas semanales:**
> - [ ] Limpiar superficie de filtros (si es necesario)
> - [ ] Verificar estado de tanques
> - [ ] Revisar grifos y válvulas
> - [ ] Limpiar área de distribución
>
> **Tareas mensuales:**
> - [ ] Mantenimiento profundo según calendario
> - [ ] Reparaciones menores
> - [ ] Reposición de materiales gastados

## ⏰ Paso 3.3: Sistema de Turnos

> [!example]- DIAGRAMA DE TURNOS
>
> ```mermaid
> gantt
>     title HORARIO MODELO - TURNO DE 6 HORAS
>     dateFormat HH:mm
>     axisFormat %H:%M
>
>     section TURNO MAÑANA (6:00-12:00)
>     Día 1 :06:00, 6h
>     Día 2 :06:00, 6h
>     Día 3 :06:00, 6h
>     Día 4 :06:00, 6h
>
>     section TURNO TARDE (12:00-18:00)
>     Día 1 :12:00, 6h
>     Día 2 :12:00, 6h
>     Día 3 :12:00, 6h
>     Día 4 :12:00, 6h
>
>     section DISTRIBUCIÓN
>     Mañana (7-9) :07:00, 2h
>     Tarde (16-18) :16:00, 2h
> ```

> [!info]- 📅 **Tabla de Turnos Semanal** (para imprimir y publicar) (Click para expandir/contraer)
>
> Día	Tratamiento AM	Tratamiento PM	Distribución AM	Distribución PM	Mantenimiento
> **Lunes**	A + B	C + D	Dist-1	Dist-2	Mant-1
> **Martes**	C + D	E + F	Dist-2	Dist-1	Mant-2
> **Miércoles**	E + F	A + B	Dist-1	Dist-2	Mant-1
> **Jueves**	A + B	C + D	Dist-2	Dist-1	Mant-2
> **Viernes**	C + D	E + F	Dist-1	Dist-2	Mant-1
> **Sábado**	E + F	A + B	Dist-2	Dist-1	Mant-2
> **Domingo**	A + B	C + D	Dist-1	—	—

## 🎓 Paso 3.4: Capacitación del Personal

> [!info]- 📋 **Programa de Capacitación Inicial (5 días)** (Click para expandir/contraer)
>
> Día	Tema	Duración	Responsable
> **1**	Fundamentos: Por qué el agua mata, cómo evitarlo	4 horas	Coordinador
> **2**	Pretratamiento: NPE-2.5.8 completo con práctica	6 horas	Técnico
> **3**	Filtración: NPE-2.5.1 operación y mantenimiento	6 horas	Técnico
> **4**	Desinfección: Método elegido + verificación	6 horas	Técnico
> **5**	Operación integral: Simulacro día completo	8 horas	Todos

**Evaluación de Competencia:** Cada operador debe demostrar capacidad de:
- [ ] Explicar por qué cada paso es necesario
- [ ] Ejecutar pretratamiento completo sin supervisión
- [ ] Operar filtros correctamente
- [ ] Ejecutar desinfección con dosis correctas
- [ ] Identificar problemas comunes y solucionarlos
- [ ] Completar registros correctamente
- [ ] Saber cuándo **DETENER** el sistema y reportar

---

# ⚙️ FASE 4 — OPERACIÓN DIARIA

> [!note]- ⏱️ Rutina diaria: 8-12 horas de operación para producir agua para 100 personas

## ✅ Paso 4.1: Protocolo de Inicio del Día

> [!example]- DIAGRAMA DE APERTURA
>
> ```mermaid
> flowchart TD
>     A["CHECKLIST DE APERTURA<br>TURNO MAÑANA (6:00 AM)"]
>
>     A --> B["ANTES DE TOCAR CUALQUIER COSA"]
>     B --> B1["Lavarse las manos con jabón"]
>     B --> B2["Verificar compañero de turno"]
>     B --> B3["Revisar registro anterior"]
>
>     A --> C["INSPECCIÓN VISUAL (10 min)"]
>     C --> C1["Tanques: ¿Suficiente agua cruda?"]
>     C --> C2["Filtros: ¿Nivel correcto sobre arena?"]
>     C --> C3["Tanque tratada: ¿Agua disponible?"]
>     C --> C4["Área: ¿Fuera de lugar? ¿Animales?"]
>     C --> C5["Grifos: ¿Todos cerrados?"]
>
>     A --> D["VERIFICACIÓN DE EQUIPOS (10 min)"]
>     D --> D1["Flujo de cada filtro (cronometrar 1L)"]
>     D --> D2["Cloro residual (si aplica)"]
>     D --> D3["Combustible disponible (si hervido)"]
>     D --> D4["Botellas SODIS (si aplica)"]
>
>     A --> E["DECISIÓN DE ARRANQUE"]
>     E --> E1["Todo normal → Proceder"]
>     E --> E2["Problema menor → Anotar, continuar precaución"]
>     E --> E3["Problema mayor → ALTO, llamar coordinador"]
>
>     A --> F["FIRMA DE APERTURA: ________<br>HORA: _______"]
> ```

## 🏭 Paso 4.2: Flujo de Producción Diaria

> [!example]- DIAGRAMA DE PRODUCCIÓN
>
> ```mermaid
> gantt
>     title FLUJO DE PRODUCCIÓN - SISTEMA 100 PERSONAS
>     dateFormat HH:mm
>     axisFormat %H:%M
>
>     section ACARREO Y PRETRATAMIENTO
>     Acarreo agua cruda :06:00, 1h
>     Pretratamiento (si turbia) :07:00, 2h
>
>     section DISTRIBUCIÓN MAÑANA
>     Distribución mañana :07:00, 2h
>
>     section FILTRACIÓN
>     Filtración continua :09:00, 5h
>
>     section DESINFECCIÓN
>     Desinfección :14:00, 2h
>
>     section ALMACENAMIENTO Y DISTRIBUCIÓN
>     Transferir a tanque :16:00, 1h
>     Distribución tarde :17:00, 1h
>
>     section CIERRE
>     Cierre :18:00, 1h
> ```

**META DIARIA: 1,500 litros de agua tratada**

**Proceso Detallado:**
- **6:00-7:00** Llenar tanque de 1000L con agua de fuente (4-5 personas con bidones de 20L = 50 viajes)
- **7:00-9:00** Floculación + sedimentación según NPE-2.5.8 (si agua turbia) O directo a filtros si agua clara
- **7:00-9:00** Entregar agua tratada del día anterior + Registrar entregas
- **9:00-14:00** Cargar filtros cada 30-45 minutos (4 filtros × 50 L/hora = 200 L/hora → 5 horas = 1,000 litros)
- **14:00-16:00** Desinfección (cloración/hervido/SODIS según método)
- **16:00-18:00** Transferir agua desinfectada a tanque final + Abrir distribución tarde
- **18:00** Asegurar instalaciones + Completar registros + Preparar para mañana

## 📊 Paso 4.3: Cálculos de Producción por Método

> [!info]- 🔵 **Método A: Cloración (Más Eficiente)** (Click para expandir/contraer)
>
> ```mermaid
> graph LR
> A[4 Filtros Biosand<br>× 50 L/hora] --> B[200 L/hora filtrada]
> B --> C[6 horas operación<br>= 1,200 litros]
> D[Cloración: Proceso batch<br>500 L cada 30 min] --> E[2-3 batch/día<br>= 1,000-1,500 L]
> C & E --> F[**TOTAL DIARIO:<br>1,200-1,500 litros**]
> ```

> [!info]- 🟠 **Método B: Hervido Comunitario** (Click para expandir/contraer)
>
> ```mermaid
> graph LR
> A[2 Estufas Rocket<br>× 40 L/hora] --> B[80 L/hora hervida]
> B --> C[8 horas operación<br>= 640 litros]
>
> D[3 Estufas Rocket<br>× 40 L/hora] --> E[120 L/hora hervida]
> E --> F[8 horas operación<br>= 960 litros]
>
> C & F --> G[**TOTAL DIARIO:<br>640-960 litros**]
>
> H[Consumo leña:<br>~5 kg/40 L] --> I[800 L = ~100 kg/día]
> ```

> [!info]- 🟡 **Método C: SODIS Masivo** (Click para expandir/contraer)
>
> ```mermaid
> graph LR
> A[1 m² techo<br>= 20 botellas × 2L] --> B[40 litros/m²]
> B --> C[10 m² = 400 litros]
> B --> D[20 m² = 800 litros]
>
> C & D --> E[**TOTAL DIARIO:<br>400-800 litros**]
>
> F[Tiempo:<br>6-8 horas sol directo]
> G[NOTA: Requiere ~400 botellas PET<br>para 800 litros]
> ```

## 🔬 Paso 4.4: Control de Calidad Diario

> [!danger]- 🔴 VERIFICACIONES OBLIGATORIAS — NO DISTRIBUIR SIN CUMPLIR

> [!info]- 👁️ **Verificación Visual** (Click para expandir/contraer)
>
> Parámetro	Aceptable	Inaceptable	Acción si Inaceptable
> **Color**	Clara, transparente	Amarilla, marrón, verde	Repetir pretratamiento
> **Turbidez**	Puedo leer o a través	Borroso, opaco	Repetir filtración
> **Partículas**	Ninguna visible	Flotan partículas	Filtrar nuevamente
> **Olor**	Ninguno o leve cloro	Podrido, químico	DESCARTAR

> [!example]- 🧪 **Verificación de Cloro Residual** (sin kit comercial) (Click para expandir/contraer)
>
> ```mermaid
> flowchart TD
> A["TEST RÁPIDO DE CLORO<br>PRUEBA DEL OLOR"]
> A --> B["1. Tomar vaso de agua tratada"]
> B --> C["2. Oler a 5 cm de distancia"]
> C --> D{"3. Evaluar olor"}
>
> D --> E["Olor fuerte<br>→ Demasiado cloro"]
> E --> F["Esperar 30 min más"]
>
> D --> G["Olor leve<br>→ CORRECTO"]
> G --> H["Distribuir"]
>
> D --> I["Sin olor<br>→ Cloro insuficiente"]
> I --> J["Agregar más dosis"]
>
> K["PRUEBA DEL TIEMPO:<br>Si pierde olor rápido →<br>Mucha materia orgánica<br>→ Pretratamiento deficiente"]
> ```

> [!example]- ⏱️ **Verificación de Flujo de Filtros** (Click para expandir/contraer)
>
> ```mermaid
> graph TD
> A[Test de Flujo Diario]
> A --> B["1. Balde graduado bajo filtro"]
> A --> C["2. Cronometrar 1 litro"]
> A --> D["3. Registrar tiempo"]
>
> E["INTERPRETACIÓN"]
> E --> F["< 30 segundos<br>MUY RÁPIDO<br>Verificar capas"]
> E --> G["30-60 segundos<br>ÓPTIMO<br>Continuar"]
> E --> H["1-2 minutos<br>ACEPTABLE<br>Monitorear"]
> E --> I["2-3 minutos<br>LENTO<br>Planificar limpieza"]
> E --> J["> 3 minutos<br>MUY LENTO<br>Limpiar HOY"]
> ```

---

# 📦 FASE 5 — DISTRIBUCIÓN A FAMILIAS

## ⚖️ Paso 5.1: Normas de Distribución

> [!info]- 📊 **Cuota por Familia** (Click para expandir/contraer)
>
> Tamaño Familia	Cuota Mínima (7 L/p)	Cuota Recomendada (15 L/p)
> **1-2 personas**	15 litros	30 litros
> **3-4 personas**	30 litros	60 litros
> **5-6 personas**	45 litros	90 litros
> **7-8 personas**	60 litros	120 litros
> **9+ personas**	70+ litros	Calcular individual

> [!example]- **Tabla de Horarios de Distribución**
>
> Horario	Grupo	Prioridad	Observaciones
> **7:00 - 7:30**	Familias con niños < 5 años	🥇 **Alta**	Primera atención
> **7:30 - 8:00**	Familias con ancianos/enfermos	🥈 **Media-Alta**	Evitar filas largas
> **8:00 - 9:00**	Todas las demás familias	🥉 **Media**	Por orden de llegada
> **16:00 - 17:00**	Familias no atendidas en la mañana	🥉 **Media**	Única oportunidad tarde
> **17:00 - 18:00**	Recojo de recipientes para lavar	🔧 **Mantenimiento**	Devolución de recipientes sucios

## 🧼 Paso 5.2: Control de Recipientes

> [!warning]- ⚠️ REGLA FUNDAMENTAL
>
> **Solo se entrega agua en recipientes LIMPIOS con TAPA**
>
> Un recipiente sucio recontamina el agua inmediatamente, anulando todo el tratamiento.

> [!example]- DIAGRAMA DE INSPECCIÓN
>
> ```mermaid
> graph TD
>     A["INSPECCIÓN DE RECIPIENTES"]
>
>     subgraph ACEPTAR["✅ ACEPTAR si:"]
>         direction LR
>         A1["Limpio por dentro"]
>         A2["Sin olor raro"]
>         A3["Tiene tapa que cierra"]
>         A4["Sin grietas/huecos"]
>         A5["Para agua/alimentos"]
>     end
>
>     subgraph RECHAZAR["❌ RECHAZAR si:"]
>         direction LR
>         R1["Residuos visibles"]
>         R2["Olor a químicos/comida"]
>         R3["Sin tapa/tapa dañada"]
>         R4["Recipiente dañado"]
>         R5["Era para químicos/gasolina"]
>     end
>
>     A --> ACEPTAR
>     A --> RECHAZAR
>
>     B["PROTOCOLO DE RECHAZO<br>(amable pero firme)"]
>     B --> B1["1. 'Este recipiente necesita lavarse primero'"]
>     B --> B2["2. 'Aquí tenemos agua para enjuagarlo'"]
>     B --> B3["3. 'Puede volver en 10 minutos cuando esté limpio'"]
>     B --> B4["4. NO ceder — la salud depende de esto"]
> ```

## 📝 Paso 5.3: Registro de Distribución

> [!example]- **REGISTRO DIARIO DE DISTRIBUCIÓN**
>
> ```
> ┌──────────────────────────────────────────────────────────────────┐
> │ REGISTRO DIARIO DE DISTRIBUCIÓN                                 │
> ├──────────────────────────────────────────────────────────────────┤
> │ Fecha: ___/___/______ Turno: [ ] Mañana [ ] Tarde               │
> │ Distribuidor: _________________________                         │
> ├──────────────────────────────────────────────────────────────────┤
> │                                                                  │
> │ # │ Hora │ Familia/Nombre │ # Personas │ Litros │ Recipiente   │
> │───┼───────┼────────────────┼────────────┼────────┼────────────┤
> │ 1 │ _____ │ ______________ │ __________ │ ______ │ [ ]OK [ ]NO│
> │ 2 │ _____ │ ______________ │ __________ │ ______ │ [ ]OK [ ]NO│
> │ 3 │ _____ │ ______________ │ __________ │ ______ │ [ ]OK [ ]NO│
> │ 4 │ _____ │ ______________ │ __________ │ ______ │ [ ]OK [ ]NO│
> │...│       │                │            │        │             │
> │20 │ _____ │ ______________ │ __________ │ ______ │ [ ]OK [ ]NO│
> │───┴───────┴────────────────┴────────────┴────────┴────────────┤
> │                                                                │
> │ TOTAL FAMILIAS ATENDIDAS: _____                               │
> │ TOTAL LITROS DISTRIBUIDOS: _____                               │
> │ RECIPIENTES RECHAZADOS: _____                                 │
> │                                                                │
> │ INCIDENTES: _______________________________________________   │
> │                                                                │
> │ FIRMA: ________________________                               │
> └──────────────────────────────────────────────────────────────────┘
> ```

---

# 🔧 FASE 6 — MANTENIMIENTO DEL SISTEMA

## 📅 Paso 6.1: Calendario de Mantenimiento

### 🔄 Mantenimiento Diario

> [!info]- 📋 **Tareas Diarias** (Click para expandir/contraer)
>
> Componente	Tarea	Responsable	Tiempo
> **Área general**	Barrer, ordenar	Mantenimiento	15 min
> **Grifos**	Verificar fugas, limpiar	Tratamiento	5 min
> **Difusores filtros**	Enjuagar si hay residuos	Tratamiento	10 min
> **Tanques**	Verificar niveles, tapar	Tratamiento	5 min
> **Punto distribución**	Limpiar mesa, recipientes	Distribución	10 min

### 📅 Mantenimiento Semanal

> [!info]- 📋 **Tareas Semanales** (Click para expandir/contraer)
>
> Componente	Tarea	Responsable	Tiempo
> **Filtros Biosand**	Medir flujo, evaluar necesidad limpieza	Coordinador	30 min
> **Tanque agua cruda**	Drenar sedimento, enjuagar	Mantenimiento	1 hora
> **Tanque sedimentación**	Drenar sedimento, enjuagar	Mantenimiento	1 hora
> **Tanque agua tratada**	Verificar interior (linterna)	Coordinador	15 min
> **Estufas Rocket**	Limpiar ceniza, verificar estructura	Mantenimiento	30 min
> **Tuberías**	Verificar conexiones, fugas	Mantenimiento	20 min

### 🌟 Mantenimiento Mensual

> [!info]- 📋 **Tareas Mensuales** (Click para expandir/contraer)
>
> Componente	Tarea	Responsable	Tiempo
> **Filtros Biosand**	Limpieza de superficie (si flujo < óptimo)	Técnico	2 horas/filtro
> **Todos los tanques**	Vaciado, limpieza interior, desinfección	Equipo completo	Medio día
> **Estructura**	Verificar techo, postes, piso	Mantenimiento	2 horas
> **Inventario**	Conteo de materiales, planificar reposición	Coordinador	2 horas
> **Capacitación**	Refuerzo a operadores, integrar nuevos	Coordinador	3 horas

## 🧹 Paso 6.2: Limpieza de Filtros a Escala

> [!warning]- ⚠️ LIMPIEZA DE FILTRO COMUNITARIO
>
> Es igual que NPE-2.5.1 pero requiere más cuidado por el tamaño.
>
> **NUNCA limpiar todos los filtros el mismo día** — dejar siempre 1-2 funcionando.

> [!example]- CRONOGRAMA DE LIMPIEZA
>
> ```mermaid
> gantt
>     title PROTOCOLO DE LIMPIEZA - FILTRO COMUNITARIO
>     dateFormat  YYYY-MM-DD
>     axisFormat  %d/%m
>
>     section Evaluación
>     Evaluar filtro más lento :milestone, m1, 2024-01-01, 0d
>
>     section Filtro #1
>     Limpieza Filtro #1 :2024-01-02, 1d
>     Reposo (recuperación) :2024-01-03, 2d
>     Vuelta a operación normal :milestone, m2, 2024-01-05, 0d
>
>     section Producción
>     Producción al 100% :active, 2024-01-01, 1d
>     Producción al 75% :crit, 2024-01-02, 1d
>     Producción al 75% :crit, 2024-01-03, 2d
>     Producción al 100% :2024-01-05, 1d
> ```

**Proceso Detallado:**
1. **DÍA 1:** Evaluar cuál filtro necesita limpieza (el de flujo más lento)
2. **DÍA 2:** Limpiar Filtro #1 (otros 3 filtros siguen operando → Producción reducida 25%)
3. **DÍA 3-4:** Filtro #1 en reposo para recuperación de la biocapa
4. **DÍA 5:** Filtro #1 vuelve a operación normal
5. **CICLO CONTINUO:** Repetir con siguiente filtro cuando sea necesario

---

# 🚨 FASE 7 — PROTOCOLOS DE EMERGENCIA

## ⚠️ Paso 7.1: Cuándo DETENER el Sistema

> [!danger]- 🔴 SITUACIONES DE PARO INMEDIATO
>
> ```mermaid
> flowchart TD
>     A[EVALUAR SITUACIÓ] --> B{"¿Existe alguna<br>condición de PARO?"}
>
>     B -->|SÍ| C[PARO INMEDIATO]
>     B -->|NO| D[CONTINUAR OPERACIÓN]
>
>     subgraph C[CONDICIONES DE PARO]
>         C1["1️⃣ CONTAMINACIÓN VISIBLE<br>Agua cambia color,<br>olor extraño, partículas"]
>         C2["2️⃣ FALLO DESINFECCIÓN<br>Sin cloro residual,<br>temperatura incorrecta"]
>         C3["3️⃣ CONTAMINACIÓN FUENTE<br>Derrame químico,<br>animales muertos, inundación"]
>         C4["4️⃣ FALLO EQUIPO CRÍTICO<br>Todos filtros detenidos,<br>tanque dañado"]
>         C5["5️⃣ BROTE ENFERMEDAD<br>3+ personas con diarrea<br>en 24 horas"]
>     end
>
>     C --> E[ACCIÓN INMEDIATA]
>
>     subgraph E
>         E1["1. CERRAR punto distribución"]
>         E2["2. COMUNICAR a coordinador"]
>         E3["3. AVISAR comunidad"]
>         E4["4. ACTIVAR sistemas familiares"]
>         E5["5. INVESTIGAR causa"]
>     end
> ```

## 🤒 Paso 7.2: Protocolo de Brote de Enfermedad

> [!example]- LÍNEA DE TIEMPO DE BROTE
>
> ```mermaid
> timeline
>     title PROTOCOLO DE BROTE HÍDRICO
>     section HORA 0
>         Se reportan casos<br>de diarrea/vómito
>     section HORA 0-1
>         CIERRE INMEDIATO<br>Detener distribución<br>Avisar coordinador<br>Guardar muestra
>     section HORA 1-2
>         COMUNICACIÓN<br>Reunión emergencia<br>Avisar comunidad<br>Activar familiar
>     section HORA 2-4
>         INVESTIGACIÓN<br>Contar enfermos<br>Revisar consumo<br>Buscar patrón
>     section HORA 4-8
>         ATENCIÓN MÉDICA<br>Rehidratación<br>Aislar casos severos<br>Monitorear nuevos
>     section DÍA 1-2
>         DESCONTAMINACIÓN<br>Vaciar TODOS tanques<br>Desinfectar sistema<br>Verificar fuente
>     section DÍA 2-3
>         PRUEBA<br>Operar con agua nueva<br>Verificación intensiva<br>NO distribuir
>     section DÍA 3+
>         REAPERTURA<br>Comunicar comunidad<br>Monitoreo intensivo<br>si no hay nuevos casos
> ```

## 🏠 Paso 7.3: Respaldo Familiar

> [!info]- 💡 CADA FAMILIA DEBE MANTENER CAPACIDAD PROPIA
>
> **Aunque el sistema comunitario funcione perfectamente, cada familia debe:**
>
> - [ ] Conservar al menos 1 método de tratamiento individual
> - [ ] Tener reserva de agua tratada para 3 días (mínimo)
> - [ ] Saber operar su método sin depender del sistema comunitario
> - [ ] Tener recipientes limpios adicionales
>
> > [!info]- 📦 **Kit Mínimo de Respaldo Familiar** (Click para expandir/contraer)
> >
> > Elemento	Cantidad	Uso
> > **Tela para filtrar**	2 metros	Pre-filtración
> > **Olla con tapa**	10-20 L	Hervido
> > **Botellas PET**	6-10	SODIS
> > **Cloro doméstico**	100 ml	Cloración
> > **Recipiente con tapa**	20-40 L	Almacenamiento

---

# 🚨 FASE 7 — PROTOCOLOS DE EMERGENCIA (Continuación)

## 🔴 7.1 Escenario A: Contaminación de Fuente Principal

> [!danger]- 🔴 ACTIVACIÓN
>
> - Fuente principal muestra señales de contaminación
> - Reporte de enfermedad aguas arriba
> - Cambio súbito de color, olor o sabor
>
> ```mermaid
> flowchart TD
>     A["Contaminación detectada<br>HORA 0"] --> B
>
>     subgraph B["HORA 0-1"]
>         B1["DETENER captación"]
>         B2["ALERTAR comunidad"]
>         B3["INVENTARIAR agua almacenada"]
>         B4["ACTIVAR fuente secundaria<br>(si existe)"]
>     end
>
>     B --> C
>
>     subgraph C["HORA 1-2"]
>         C1["EVALUAR duración<br>emergencia"]
>         C2["RACIONAR agua"]
>         C3["DUPLICAR desinfección"]
>         C4["PROHIBIR consumo<br>agua no tratada"]
>     end
> ```

> [!info]- 📊 **Racionamiento de Emergencia** (Click para expandir/contraer)
>
> Duración Estimada	Litros/persona/día	Prioridad
> **1-3 días**	5 L	Beber + cocinar
> **4-7 días**	3 L	Solo beber + mínimo cocinar
> **7+ días**	2 L	Supervivencia mínima

## ⚙️ 7.2 Escenario B: Fallo de Equipos Críticos

> [!example]- DIAGRAMA DE FALLOS
>
> ```mermaid
> flowchart TD
>     A["Fallo de Filtro Biosand"] --> B{"¿Hay filtro de respaldo?"}
>
>     B -->|SÍ| C["ACTIVAR filtro de respaldo"]
>     B -->|NO| D["Método de emergencia"]
>
>     subgraph D
>         D1["Hervido obligatorio<br>TODA el agua"]
>         D2["Aumentar cloración<br>a dosis emergencia"]
>         D3["Pre-filtrar con tela<br>12 capas mínimo"]
>     end
>
>     A --> E["REPARAR filtro dañado<br>según NPE-2.5.1"]
>
>     F["Fallo de Suministro de Cloro"] --> G
>
>     subgraph G["Acciones inmediatas"]
>         G1["HERVIDO obligatorio<br>como método primario"]
>         G2["SODIS como respaldo<br>(si hay sol)"]
>         G3["FABRICAR lejía de ceniza<br>NPE-2.5.5"]
>     end
> ```

## 🤒 7.3 Escenario C: Brote de Enfermedad Hídrica

> [!danger]- 🔴 SEÑALES DE ALERTA
>
> - 3+ personas con diarrea en 24 horas
> - Vómitos simultáneos en varios hogares
> - Síntomas aparecen 6-48 horas después de consumir agua
>
> ```mermaid
> gantt
>     title PROTOCOLO DE RESPUESTA A BROTE
>     dateFormat HH:mm
>     axisFormat %H:%M
>
>     section HORA 0-4: CONTENCIÓN
>     Suspender distribución :00:00, 1h
>     Aislar lote sospechoso :01:00, 1h
>     Identificar consumidores :02:00, 1h
>     Iniciar rehidratación :03:00, 1h
>
>     section HORA 4-12: INVESTIGACIÓN
>     Revisar registros tratamiento :04:00, 2h
>     Buscar punto de fallo :06:00, 2h
>     Inspeccionar cadena completa :08:00, 2h
>     Tomar muestras :10:00, 2h
>
>     section HORA 12-24: CORRECCIÓN
>     Corregir fallo identificado :12:00, 4h
>     Desinfectar todo sistema :16:00, 4h
>     Descartar agua sospechosa :20:00, 4h
>     Reiniciar con supervisión :00:00, 1d
>
>     section POST-BROTE
>     Documentar lecciones :after 1d, 1d
>     Actualizar protocolos :after 2d, 1d
>     Capacitar sobre errores :after 3d, 1d
> ```

## 🌪️ 7.4 Escenario D: Desastre Natural

> [!info]- 🌋 **Erupción Volcánica** (Click para expandir/contraer)
>
> ```mermaid
> flowchart TD
> A["Caída de ceniza volcánica"] --> B
>
> subgraph B["Acciones inmediatas"]
>     B1["CUBRIR todos los recipientes abiertos"]
>     B2["NO captar agua lluvia durante caída"]
>     B3["SEDIMENTAR agua turbia (24-48 horas)"]
>     B4["VERIFICAR pH (ceniza acidifica)"]
>     B5["SI duda contaminación química<br>→ DESTILACIÓN"]
> end
> ```

> [!info]- 🌊 **Inundación** (Click para expandir/contraer)
>
> ```mermaid
> flowchart LR
> subgraph Durante["DURANTE la inundación"]
>     D1["Elevar equipos si es posible"]
>     D2["Cerrar captaciones"]
>     D3["Proteger reservas agua limpia"]
> end
>
> subgraph Después["DESPUÉS de la inundación"]
>     P1["ASUMIR contaminación<br>fuentes superficiales"]
>     P2["NO usar pozos<br>(verificar 1 semana mínimo)"]
>     P3["HERVIR + CLORAR todo<br>(doble barrera)"]
>     P4["LIMPIAR y desinfectar<br>todos los equipos"]
> end
> ```

> [!info]- 🌍 **Terremoto** (Click para expandir/contraer)
>
> Acción	Tiempo	Detalle
> **Verificar integridad<br>estructura tanques**	Inmediato	Inspección visual rápida
> **Cerrar válvulas<br>principales**	Primeros 5 min	Prevenir fugas masivas
> **Inspeccionar filtros<br>por grietas**	Primera hora	Evaluar daños
> **Evaluar fuentes<br>de agua**	Primeras 4 horas	Buscar alternativas
> **Asumir contaminación<br>hasta probar lo contrario**	Permanente	Prevención máxima

---

# 📊 FASE 8 — INDICADORES Y MONITOREO

## 📈 8.1 Indicadores de Rendimiento del Sistema

### 📅 Indicadores Diarios

> [!info]- 📋 **Indicadores Diarios de Rendimiento** (Click para expandir/contraer)
>
> Indicador	Meta	🟡 Alerta	🔴 Crítico
> **Litros producidos/día**	≥500 L	<400 L	<200 L
> **Tiempo espera usuarios**	<15 min	>30 min	>60 min
> **Flujo filtro Biosand**	0.4-0.6 L/min	<0.3 L/min	<0.1 L/min
> **Cloro residual**	0.2-0.5 mg/L	<0.2 mg/L	0 mg/L

### 📆 Indicadores Semanales

> [!info]- 📋 **Indicadores Semanales de Salud** (Click para expandir/contraer)
>
> Indicador	Meta	Acción si Falla
> **Casos de diarrea<br>en comunidad**	0	Investigar fuente inmediatamente
> **Quejas de sabor/olor**	<2	Revisar proceso de tratamiento
> **Cumplimiento registros**	100%	Reforzar capacitación operadores
> **Stock de suministros**	>2 semanas	Reabastecer urgentemente

## 📖 8.2 Sistema de Registros Comunitarios

> [!example]- **LIBRO DIARIO — ESTACIÓN DE AGUA COMUNITARIA**
>
> ```
> ═══════════════════════════════════════════════════════════════
> LIBRO DIARIO — ESTACIÓN DE AGUA COMUNITARIA
> ═══════════════════════════════════════════════════════════════
>
> Fecha: ___/___/______
>
> ───────────────────────────────────────────────────────────────
> TURNO MAÑANA (6:00-12:00)
> ───────────────────────────────────────────────────────────────
> • Operador: ________________
> • Litros producidos: ______ L
> • Fuente utilizada: __________
> • Turbidez entrada: [ ]Clara [ ]Turbia [ ]Muy turbia
> • Turbidez salida: [ ]Clara [ ]Aceptable [ ]Turbia
> • Cloro aplicado: ______ gotas/mL por ______ L
> • Cloro residual verificado: [ ]Sí [ ]No Resultado: ______
> • Incidentes: _________________________________________
> • Firma: ___________________
>
> ───────────────────────────────────────────────────────────────
> TURNO TARDE (12:00-18:00)
> ───────────────────────────────────────────────────────────────
> • Operador: ________________
> • Litros producidos: ______ L
> • Fuente utilizada: __________
> • Turbidez entrada: [ ]Clara [ ]Turbia [ ]Muy turbia
> • Turbidez salida: [ ]Clara [ ]Aceptable [ ]Turbia
> • Cloro aplicado: ______ gotas/mL por ______ L
> • Cloro residual verificado: [ ]Sí [ ]No Resultado: ______
> • Incidentes: _________________________________________
> • Firma: ___________________
>
> ───────────────────────────────────────────────────────────────
> VERIFICACIÓN DIARIA COMPLETADA
> ───────────────────────────────────────────────────────────────
> [ ] Limpieza de área
> [ ] Revisión de equipos
> [ ] Stock verificado
> [ ] Sin fugas detectadas
>
> Firma Coordinador: ___________
> ═══════════════════════════════════════════════════════════════
> ```

**Registros Adicionales Recomendados:**
- 📋 **Registro de Distribución Diaria** (Familias atendidas, litros distribuidos)
- 🩺 **Registro de Salud Comunitario** (Casos de diarrea/ enfermedades hídricas)
- 📦 **Registro de Inventario** (Suministros, materiales, reposiciones)
- 🔧 **Registro de Mantenimiento** (Fechas, tareas realizadas, próximas tareas)
- 👥 **Registro de Capacitación** (Personas capacitadas, temas, evaluaciones)

# 📋 FASE 9 — MANTENIMIENTO DEL SISTEMA COMUNITARIO

## 📅 9.1 Calendario Maestro de Mantenimiento

### 🔄 Mantenimiento Diario (30-45 minutos)

> [!example]- DIAGRAMA DE MANTENIMIENTO DIARIO
>
> ```mermaid
> flowchart TD
>     A[MANTENIMIENTO DIARIO]
>
>     subgraph B[INICIO DE JORNADA]
>         B1["Inspección visual<br>todos los recipientes"]
>         B2["Verificar niveles<br>agua almacenada"]
>         B3["Revisar fugas"]
>         B4["Limpiar área trabajo"]
>         B5["Verificar stock cloro"]
>     end
>
>     subgraph C[FIN DE JORNADA]
>         C1["Cubrir todos<br>recipientes"]
>         C2["Lavar utensilios<br>dosificación"]
>         C3["Enjuagar telas<br>pre-filtración"]
>         C4["Barrer área<br>tratamiento"]
>         C5["Completar registro diario"]
>     end
>
>     A --> B
>     A --> C
> ```

### 📆 Mantenimiento Semanal (2-3 horas)

> [!info]- 📅 **Programación Semanal** (Click para expandir/contraer)
>
> Día Sugerido	Tarea	Responsable	Tiempo
> **Lunes**	Limpieza profunda de tanques de almacenamiento	Equipo A	1-2 horas
> **Miércoles**	Verificación de flujo de filtros	Equipo B	30-60 min
> **Viernes**	Lavado y secado al sol de todas las telas	Equipo A	1 hora
> **Domingo**	Inventario de suministros y planificación	Coordinador	1-2 horas

### 🌟 Mantenimiento Mensual (medio día)

> [!example]- DIAGRAMA DE MANTENIMIENTO MENSUAL
>
> ```mermaid
> graph TD
>     A[MANTENIMIENTO MENSUAL<br>Primera semana del mes]
>
>     subgraph B[1. FILTROS BIOSAND]
>         B1["Medir flujo cada filtro"]
>         B2["Limpieza superficie<br>si flujo < 0.3 L/min"]
>         B3["Documentar estado<br>cada unidad"]
>     end
>
>     subgraph C[2. TANQUES Y RECIPIENTES]
>         C1["Vaciar completamente"]
>         C2["Lavar con cepillo"]
>         C3["Desinfectar con cloro fuerte"]
>         C4["Enjuagar antes de usar"]
>     end
>
>     subgraph D[3. HERRAMIENTAS]
>         D1["Revisar estado mangueras"]
>         D2["Verificar goteros/dosificadores"]
>         D3["Reemplazar elementos dañados"]
>     end
>
>     subgraph E[4. ESTRUCTURA]
>         E1["Revisar techo estación"]
>         E2["Verificar drenajes"]
>         E3["Reparar lo necesario"]
>     end
>
>     A --> B
>     A --> C
>     A --> D
>     A --> E
> ```

## 📦 9.2 Gestión de Suministros

### 📊 Inventario Mínimo para 100 Personas / 1 Mes

> [!info]- 📋 **Niveles de Inventario** (Click para expandir/contraer)
>
> Suministro	Cantidad Mínima	🟡 Alerta (Reponer)	🔴 Crítico
> **Cloro (lejía 5%)**	5 litros	<2 litros	<0.5 litros
> **Tela para filtrar**	10 metros	<3 metros	<1 metro
> **Semillas de moringa**	500 semillas	<150 semillas	<50 semillas
> **Recipientes de repuesto**	3 unidades	<1 unidad	0
> **Leña (si se hierve)**	200 kg	<50 kg	<10 kg

### 🔄 Sistema de Rotación PEPS (Primero en Entrar, Primero en Salir)

> [!example]- DIAGRAMA DE ROTACIÓN PEPS
>
> ```mermaid
> graph LR
>     subgraph A[Estante de Suministros]
>         subgraph B[FRENTE - Usar primero]
>             B1["Cloro Ene-25<br>USAR ◄"]
>             B2["Cloro Feb-25"]
>         end
>
>         subgraph C[FONDO - Reserva]
>             C1["Cloro Mar-25<br>RESERVA ►"]
>         end
>     end
>
>     D["REGLAS:<br>• Siempre tomar del FRENTE<br>• Siempre agregar al FONDO<br>• Rotar hacia adelante<br>   cuando se retira"] --> A
> ```

## 🔧 9.3 Reemplazo de Componentes

### ⏳ Vida Útil Estimada

> [!info]- 📊 **Vida Útil y Señales de Reemplazo** (Click para expandir/contraer)
>
> Componente	Vida Útil	Señales de Reemplazo
> **Arena de filtro Biosand**	10-20 años	Casi nunca necesita cambio
> **Grava de soporte**	10-20 años	Solo si se contamina con químicos
> **Vela cerámica**	2-5 años	Flujo muy bajo tras limpieza
> **Telas de pre-filtración**	2-4 semanas	Roturas, manchas permanentes
> **Mangueras de sifón**	1-2 años	Grietas, pérdida de flexibilidad
> **Recipientes plásticos**	5-10 años	Grietas, decoloración severa
> **Grifos/válvulas**	3-5 años	Fugas que no se reparan

---

# 👥 FASE 10 — CAPACITACIÓN Y TRANSFERENCIA

## 🎓 10.1 Plan de Capacitación Inicial

### 📚 Semana 1-2: Formación Básica (todos los operadores)

> [!info]- 📅 **Cronograma de Capacitación Básica** (Click para expandir/contraer)
>
> Día	Tema	Duración	Método
> **1**	Por qué el agua mata — enfermedades hídricas	2 horas	Charla + ejemplos
> **2**	Principio de barreras múltiples	2 horas	Demostración
> **3**	Pre-tratamiento práctico	3 horas	Práctica supervisada
> **4**	Filtración Biosand	3 horas	Práctica supervisada
> **5**	Desinfección (cloro/hervido)	3 horas	Práctica supervisada
> **6**	Almacenamiento seguro	2 horas	Práctica supervisada
> **7**	Registros y documentación	2 horas	Ejercicio práctico

### 🏋️‍♂️ Semana 3-4: Práctica Supervisada

> [!example]- DIAGRAMA DE REQUISITOS DE PRÁCTICA
>
> ```mermaid
> graph TD
>     A[PRÁCTICA SUPERVISADA - Requisitos]
>
>     B["5 turnos supervisados<br>sin errores"]
>     C["1 simulacro de<br>emergencia"]
>     D["1 prueba escrita básica<br>(o verbal si no lee)"]
>     E["Demostrar todos los<br>procedimientos a otro"]
>
>     A --> B
>     A --> C
>     A --> D
>     A --> E
>
>     B & C & D & E --> F["✅ Certificación como Operador"]
>
>     style F fill:#e8f5e8
> ```

## 📜 10.2 Certificación de Operadores

### 🎯 Niveles de Certificación

> [!info]- 📊 **Niveles y Competencias** (Click para expandir/contraer)
>
> Nivel	Requisitos	Autorizado Para
> **Aprendiz**	En capacitación	Observar y asistir
> **Operador**	Capacitación completa + 5 turnos	Operar con supervisión disponible
> **Operador Senior**	3 meses sin errores	Operar solo + entrenar aprendices
> **Coordinador**	6 meses + liderazgo demostrado	Supervisar todo + decisiones emergencia

### 🏆 Certificado Modelo

> [!example]- **CERTIFICADO DE OPERADOR DE AGUA**
>
> ```
> ╔════════════════════════════════════════════════════════════╗
> ║                                                            ║
> ║                  CERTIFICADO DE OPERADOR DE AGUA           ║
> ║                     Comunidad: ___________________         ║
> ║                                                            ║
> ╠════════════════════════════════════════════════════════════╣
> ║                                                            ║
> ║ Certifica que: _______________________________            ║
> ║                                                            ║
> ║ Ha completado satisfactoriamente la capacitación          ║
> ║ en tratamiento de agua y está autorizado/a como:          ║
> ║                                                            ║
> ║                     [ ] Operador [ ] Operador Senior      ║
> ║                                                            ║
> ║                     Fecha: ___/___/______                 ║
> ║                                                            ║
> ║                     Firma Coordinador: ________________   ║
> ║                                                            ║
> ║          Próxima recertificación: ___/___/______          ║
> ║                                                            ║
> ╚════════════════════════════════════════════════════════════╝
> ```

## 🔄 10.3 Capacitación Continua

### 📅 Reuniones Mensuales (obligatorias)

> [!example]- DIAGRAMA DE AGENDA
>
> ```mermaid
> pie title AGENDA ESTÁNDAR — REUNIÓN MENSUAL (1 HORA)
>     "Revisión (15 min)" : 25
>     "Refuerzo (20 min)" : 33
>     "Actualización (15 min)" : 25
>     "Preguntas y cierre (10 min)" : 17
> ```

**Detalle de la Agenda:**
1. **REVISIÓN (15 min)**
   - Incidentes del mes
   - Estadísticas de producción
   - Casos de enfermedad (si hubo)

2. **REFUERZO (20 min)**
   - Práctica de un procedimiento
   - Rotación: cada mes uno diferente

3. **ACTUALIZACIÓN (15 min)**
   - Cambios en protocolo
   - Nuevos aprendizajes
   - Preparación para próximo mes

4. **PREGUNTAS Y CIERRE (10 min)**

---

# ✅ FASE 11 — VERIFICACIÓN Y CONTROL DE CALIDAD

## 🔍 11.1 Auditoría Interna Mensual

> [!example]- **CHECKLIST DE AUDITORÍA MENSUAL**
>
> ```
> ═══════════════════════════════════════════════════════════════
> AUDITORÍA MENSUAL — SISTEMA COMUNITARIO DE AGUA
> ═══════════════════════════════════════════════════════════════
>
> Fecha: ___/___/______
> Auditor: ________________
>
> ───────────────────────────────────────────────────────────────
> SECCIÓN A: INFRAESTRUCTURA (Puntaje: ___/4)
> ───────────────────────────────────────────────────────────────
> [ ] Techo sin goteras ni daños
> [ ] Piso limpio y seco
> [ ] Drenajes funcionando
> [ ] Área cercada/protegida de animales
>
> ───────────────────────────────────────────────────────────────
> SECCIÓN B: EQUIPOS (Puntaje: ___/5)
> ───────────────────────────────────────────────────────────────
> [ ] Filtros funcionando (flujo adecuado)
> [ ] Tanques sin grietas ni fugas
> [ ] Grifos operativos
> [ ] Herramientas en buen estado
> [ ] Recipientes limpios y cubiertos
>
> ───────────────────────────────────────────────────────────────
> SECCIÓN C: OPERACIÓN (Puntaje: ___/5)
> ───────────────────────────────────────────────────────────────
> [ ] Registros diarios completos
> [ ] Cloro residual dentro de rango
> [ ] Procedimientos seguidos correctamente
> [ ] Operadores certificados activos
> [ ] Turnos cubiertos sin falta
>
> ───────────────────────────────────────────────────────────────
> SECCIÓN D: SUMINISTROS (Puntaje: ___/4)
> ───────────────────────────────────────────────────────────────
> [ ] Stock de cloro adecuado
> [ ] Telas de repuesto disponibles
> [ ] Floculantes almacenados
> [ ] Herramientas de repuesto
>
> ───────────────────────────────────────────────────────────────
> SECCIÓN E: HIGIENE (Puntaje: ___/4)
> ───────────────────────────────────────────────────────────────
> [ ] Operadores se lavan manos
> [ ] Utensilios desinfectados
> [ ] Separación agua cruda/tratada clara
> [ ] Sin contaminación cruzada visible
>
> ═══════════════════════════════════════════════════════════════
> PUNTAJE TOTAL: ___/22
>
> INTERPRETACIÓN:
> 🟢 20-22: EXCELENTE — Mantener estándar
> 🟡 16-19: BUENO — Corregir detalles menores
> 🟠 12-15: REGULAR — Requiere atención inmediata
> 🔴 <12: CRÍTICO — Suspender hasta corregir
>
> OBSERVACIONES:
> ________________________________________________________________
> ________________________________________________________________
>
> ACCIONES CORRECTIVAS REQUERIDAS:
> ________________________________________________________________
> ________________________________________________________________
>
> Firma Auditor: ________________
> Firma Coordinador: ________________
> ═══════════════════════════════════════════════════════════════
> ```

## 🩺 11.2 Indicadores de Salud Comunitaria

### 📊 Vigilancia Epidemiológica Básica

> [!example]- **REGISTRO SEMANAL DE SALUD COMUNITARIA**
>
> ```
> ═══════════════════════════════════════════════════════════════
> REGISTRO SEMANAL DE SALUD COMUNITARIA
> ═══════════════════════════════════════════════════════════════
>
> Semana: ___/___/______ al ___/___/______
>
> CASOS DE DIARREA:
> ├── Niños (0-5 años): ______ casos
> ├── Niños (6-12 años): ______ casos
> ├── Adultos: ______ casos
> ├── Adultos mayores: ______ casos
> └── TOTAL: ______ casos
>
> COMPARACIÓN:
> ├── Semana anterior: ______ casos
> ├── Promedio mensual: ______ casos
> └── Tendencia: [ ]Subiendo [ ]Estable [ ]Bajando
>
> ───────────────────────────────────────────────────────────────
> ALERTA SI:
> ├── 🔴 > 3 casos en 24 horas → Investigar inmediatamente
> ├── 🟠 > 5 casos en semana → Revisar sistema completo
> └── ⚠️ Cualquier hospitalización → Emergencia total
> ═══════════════════════════════════════════════════════════════
> ```

### 🔍 Correlación Agua-Enfermedad

> [!info]- 📋 **Señales, Causas y Acciones** (Click para expandir/contraer)
>
> Señal	Posible Causa	Acción
> **Aumento súbito de diarrea**	Fallo en desinfección	Revisar cloro, aumentar dosis
> **Casos concentrados en un sector**	Contaminación post-tratamiento	Revisar almacenamiento en hogares
> **Diarrea + vómito simultáneo**	Contaminación severa	Suspender, investigar, desinfectar
> **Casos solo en niños pequeños**	Higiene de recipientes en hogares	Capacitar sobre manejo en casa

## 🔄 11.3 Trazabilidad del Agua

### 🏷️ Sistema de Lotes

> [!example]- DIAGRAMA DE CÓDIGO DE LOTE
>
> ```mermaid
> graph LR
>     A["CÓDIGO DE LOTE<br>Ejemplo: 20250620-AM-JP"]
>
>     subgraph B[Desglose del Código]
>         B1["20250620<br>Fecha AAAAMMDD"]
>         B2["AM<br>Turno (AM=mañana, PM=tarde)"]
>         B3["JP<br>Iniciales operador<br>(Juan Pérez)"]
>     end
>
>     C["INFORMACIÓN REGISTRADA<br>para cada lote:"] --> D
>
>     subgraph D[Registros Obligatorios]
>         D1["Fuente de origen"]
>         D2["Volumen tratado"]
>         D3["Métodos aplicados"]
>         D4["Hora tratamiento"]
>         D5["Cloro residual"]
>         D6["Hora distribución"]
>     end
>
>     A --> B
> ```

### 🕵️‍♂️ Rastreo Epidemiológico

> [!example]- DIAGRAMA DE RASTREO
>
> ```mermaid
> flowchart TD
>     A["Casos de enfermedad reportados"] --> B
>
>     subgraph B[RASTREO HACIA ATRÁS - Protocolo]
>         B1["1. Fecha/hora enfermedad →<br>Cuándo enfermó"]
>         B2["2. Consumo agua 6-48h antes →<br>Cuándo bebió agua"]
>         B3["3. Código de lote agua →<br>Identificar lote"]
>         B4["4. Lista distribución lote →<br>Quién más lo recibió"]
>         B5["5. Registros del lote →<br>Revisar anomalías"]
>         B6["6. Otros enfermos mismo lote →<br>Confirmar causa"]
>     end
>
>     B --> C{¿Coincidencia confirmada?}
>     C -->|SÍ| D["✅ Identificar causa<br>y corregir sistema"]
>     C -->|NO| E["🔍 Investigar otras<br>fuentes de contaminación"]
>
>     style A fill:#ffebee
>     style D fill:#e8f5e8
>     style E fill:#fff3e0
> ```

**Pasos Detallados del Rastreo:**
1. **Fecha/hora de enfermedad** - Establecer línea de tiempo
2. **Consumo de agua** - 6-48 horas antes (periodo de incubación)
3. **Identificar lote** - Usar código de lote del agua consumida
4. **Lista de distribución** - Quién más recibió ese lote
5. **Revisar registros** - Buscar anomalías en tratamiento
6. **Confirmar patrones** - ¿Más enfermos del mismo lote?

**Beneficios del Sistema de Trazabilidad:**
- 🎯 **Respuesta rápida** ante brotes
- 📊 **Datos precisos** para mejorar procesos
- 🛡️ **Protección legal** del sistema comunitario
- 🔄 **Aprendizaje continuo** de incidentes

---

## 🔧 TROUBLESHOOTING SISTEMA COMUNITARIO

> [!warning]- 🔧 PROBLEMAS Y SOLUCIONES (Expandir)
>
> ### Problemas de Producción
>
> Problema	Causa Probable	Solución
> No alcanza para todos	Subestimación de demanda	Agregar turno, agregar filtro
> Filtro muy lento	Biocapa muy gruesa	Limpieza de superficie
> Agua sale turbia	Pretratamiento insuficiente	Sedimentar más tiempo, más floculante
> Se acaba el cloro	Mala planificación	Establecer inventario mínimo
>
> ### Problemas de Personal
>
> Problema	Causa Probable	Solución
> Ausentismo	Desmotivación, conflictos	Rotar roles, reconocer trabajo
> Errores repetidos	Capacitación insuficiente	Reentrenar, supervisar más
> Conflictos entre operadores	Roles poco claros	Definir responsabilidades por escrito
> Nadie quiere ser operador	Carga percibida como alta	Reducir turnos, más voluntarios
>
> ### Problemas Sociales
>
> Problema	Causa Probable	Solución
> Usuarios no respetan horarios	Falta de comunicación	Asamblea, señalización clara
> Quejas de favoritismo	Distribución no transparente	Sistema de fichas/turnos
> Gente no trae recipientes limpios	Falta de educación	Capacitación en hogares
> Desperdicio de agua	Abundancia percibida	Cuotas, registro de consumo

---

## ✅ VERIFICACIÓN FINAL

> [!success]- 📋 CHECKLIST DE SISTEMA OPERATIVO
>
> **Antes de declarar el sistema "operativo":**
>
> ### Infraestructura
>
> - [ ] Estación de tratamiento construida y techada
> - [ ] Mínimo 2 filtros Biosand funcionando
> - [ ] Sistema de almacenamiento instalado (≥500 L)
> - [ ] Área de distribución definida
> - [ ] Señalización instalada
>
> ### Personal
>
> - [ ] Mínimo 6 operadores capacitados
> - [ ] Coordinador designado
> - [ ] Turnos asignados para 2 semanas
> - [ ] Sistema de reemplazo definido
>
> ### Suministros
>
> - [ ] Stock de cloro para 1 mes
> - [ ] Telas de repuesto disponibles
> - [ ] Floculantes almacenados
> - [ ] Herramientas básicas completas
>
> ### Documentación
>
> - [ ] Libro de registros iniciado
> - [ ] Protocolos impresos y visibles
> - [ ] Lista de operadores publicada
> - [ ] Horarios de distribución publicados
>
> ### Validación
>
> - [ ] 3 días de operación sin incidentes
> - [ ] Agua tratada probada (cloro residual OK)
> - [ ] Comunidad informada de horarios
> - [ ] Primer simulacro de emergencia realizado

---

## 📝 REGISTRO

> [!note]- 📋 PLANTILLA: ACTA DE INICIO DE OPERACIONES (Expandir)
>
> ```
> ═══════════════════════════════════════════════════════════════
> ACTA DE INICIO DE OPERACIONES
> SISTEMA COMUNITARIO DE TRATAMIENTO DE AGUA
> ═══════════════════════════════════════════════════════════════
>
> Comunidad: ____________________________
>
> Ubicación: ____________________________
>
> Fecha de inicio: ___/___/______
>
> ─────────────────────────────────────────────────────────────
> CAPACIDAD DEL SISTEMA
> ─────────────────────────────────────────────────────────────
>
> Población atendida: ______ personas
>
> Producción diaria proyectada: ______ litros
>
> Métodos de tratamiento instalados:
> [ ] Filtro Biosand — Cantidad: ______
> [ ] Filtro Cerámico — Cantidad: ______
> [ ] Cloración
> [ ] Hervido
> [ ] SODIS
> [ ] Otro: ____________________
>
> ─────────────────────────────────────────────────────────────
> EQUIPO RESPONSABLE
> ─────────────────────────────────────────────────────────────
>
> Coordinador Principal: ____________________________
>
> Coordinador Suplente: ____________________________
>
> Operadores Certificados:
> 1. ____________________________
> 2. ____________________________
> 3. ____________________________
> 4. ____________________________
> 5. ____________________________
> 6. ____________________________
>
> ─────────────────────────────────────────────────────────────
> COMPROMISOS
> ─────────────────────────────────────────────────────────────
>
> La comunidad de _____________________ se compromete a:
>
> 1. Mantener el sistema operativo todos los días
> 2. Seguir los protocolos establecidos
> 3. Registrar todas las operaciones
> 4. Capacitar nuevos operadores cuando sea necesario
> 5. Reportar cualquier incidente o enfermedad
>
> ─────────────────────────────────────────────────────────────
> FIRMAS
> ─────────────────────────────────────────────────────────────
>
> Coordinador: ____________________________
>
> Líder Comunitario: ____________________________
>
> Testigo 1: ____________________________
>
> Testigo 2: ____________________________
>
> Fecha: ___/___/______
>
> ═══════════════════════════════════════════════════════════════
> ```

## 🖼️ GUÍA VISUAL

> [!example]- 🖼️ IMAGEN: Plano de Estación Comunitaria de Tratamiento
> ![](Pasted%20image%2020260108215348.png)

> [!example]- 🖼️ IMAGEN: Organigrama del Equipo de Agua
> ![](Pasted%20image%2020260108215532.png)

> [!example]- 📊 DIAGRAMA: Flujo Diario de Operación
>
> ```
> FLUJO DIARIO DE OPERACIÓN
> ═════════════════════════
>
> 06:00                 INICIO TURNO MAÑANA
>   │
>   ▼
> ┌─────────────────────────────────────────────┐
> │  □ Abrir estación                          │
> │  □ Inspección visual rápida                │
> │  □ Verificar niveles de agua               │
> │  □ Preparar materiales del día             │
> └─────────────────────────────────────────────┘
>   │
>   ▼
> 06:30-08:00           PRODUCCIÓN INTENSIVA
>   │
>   ▼
> ┌─────────────────────────────────────────────┐
> │  Pretratamiento → Filtración → Cloración   │
> │          Meta: 200 litros                  │
> └─────────────────────────────────────────────┘
>   │
>   ▼
> 08:00-10:00           DISTRIBUCIÓN MAÑANA
>   │
>   ▼
> ┌─────────────────────────────────────────────┐
> │  □ Abrir punto de distribución             │
> │  □ Registrar entregas                      │
> │  □ Verificar recipientes limpios           │
> └─────────────────────────────────────────────┘
>   │
>   ▼
> 10:00-12:00           SEGUNDA PRODUCCIÓN
>   │
>   ▼
> ┌─────────────────────────────────────────────┐
> │  Pretratamiento → Filtración → Cloración   │
> │          Meta: 150 litros                  │
> │  □ Completar registro turno mañana         │
> └─────────────────────────────────────────────┘
>   │
>   ▼
> 12:00                 CAMBIO DE TURNO
>   │
>   ▼
> ┌─────────────────────────────────────────────┐
> │  □ Operador saliente informa novedades     │
> │  □ Operador entrante verifica estado       │
> │  □ Firma de traspaso                       │
> └─────────────────────────────────────────────┘
>   │
>   ▼
> 12:00-14:00           PRODUCCIÓN TARDE
>   │
>   ▼
> 14:00-16:00           DISTRIBUCIÓN TARDE
>   │
>   ▼
> 16:00-17:30           PRODUCCIÓN FINAL
>   │
>   ▼
> 17:30-18:00           CIERRE
>   │
>   ▼
> ┌─────────────────────────────────────────────┐
> │  □ Limpiar área de trabajo                 │
> │  □ Cubrir todos los recipientes            │
> │  □ Guardar herramientas                    │
> │  □ Completar registro del día              │
> │  □ Cerrar estación                         │
> └─────────────────────────────────────────────┘
> ```

---

## 🔗 NAVEGACIÓN

⬅️ Anterior	🏠 Protocolo Padre	➡️ Siguiente
[[NPE-2.5.8 Pretratamiento del Agua]]	[PC-2.5 Potabilización de Agua - Métodos Múltiples](PC-2.5%20Potabilización%20de%20Agua%20-%20Métodos%20Múltiples.md)	[[NTR-2.5.1 Tabla Maestra de Operación]]

---

## 📚 DOCUMENTOS RELACIONADOS

> [!abstract]- 📑 CONEXIONES DE ESTA NOTA (Expandir)
>
> **Protocolos de Tratamiento (el sistema usa todos):**
>
> Documento	Uso en Sistema Comunitario
> [[NPE-2.5.1 Filtro Biosand]]	Filtración principal — múltiples unidades
> [[NPE-2.5.2 Filtro Cerámico]]	Respaldo o uso paralelo
> [[NPE-2.5.3 SODIS]]	Método complementario / emergencia
> [[NPE-2.5.4 Hervido]]	Respaldo cuando falla todo
> [[NPE-2.5.5 Cloración]]	Desinfección estándar post-filtración
> [[NPE-2.5.7 Carbón Activado]]	Mejora de sabor/olor si es necesario
> [[NPE-2.5.8 Pretratamiento]]	Primer paso obligatorio
>
> **Documentos de Apoyo:**
>
> Documento	Relación
> [[NTR-2.5.1 Tabla Maestra de Operación]]	Referencia rápida para operadores
> [[NTR-2.5.3 Planificación de Recursos]]	Cálculo de suministros
> [[NTR-2.5.4 Solución de Problemas]]	Troubleshooting consolidado
> [[NTAG-2.5.2 Mano de Obra Comunitaria]]	Cálculo de horas de construcción
> [[NTAG-2.5.3 Mano de Obra Operación]]	Planificación de turnos
> [[NTA-2.5.5 Factor Humano]]	Gestión de personal y motivación

---

## 📌 RESUMEN EJECUTIVO

> [!abstract]- 📋 UNA PÁGINA PARA IMPRIMIR
>
> # SISTEMA COMUNITARIO DE AGUA — GUÍA RÁPIDA
>
> ## DIMENSIONAMIENTO
>
> Población	Litros/día	Filtros Biosand	Operadores
> 50 personas	250 L	2	4
> 75 personas	375 L	3	5
> 100 personas	500 L	4	6
>
> ---
>
> ## ESTRUCTURA MÍNIMA DE PERSONAL
>
> ```
> 1 Coordinador
> ├── Equipo A (3 operadores) → Turno mañana
> └── Equipo B (3 operadores) → Turno tarde
> ```
>
> ---
>
> ## HORARIO ESTÁNDAR
>
> Hora	Actividad
> 06:00-08:00	Producción mañana
> 08:00-10:00	Distribución mañana
> 10:00-12:00	Segunda producción
> 12:00-14:00	Producción tarde
> 14:00-16:00	Distribución tarde
> 16:00-18:00	Producción final + cierre
>
> ---
>
> ## CADENA DE TRATAMIENTO
>
> ```
> Captación → Pretratamiento → Filtración → Cloración → Almacenamiento → Distribución
> ```
>
> ---
>
> ## REGISTROS OBLIGATORIOS
>
> - ✅ Libro diario de operación
> - ✅ Control de cloro residual
> - ✅ Registro de distribución
> - ✅ Inventario semanal
> - ✅ Vigilancia de salud comunitaria
>
> ---
>
> ## EMERGENCIAS — ACTUAR INMEDIATAMENTE SI:
>
> Señal	Acción
> 3+ casos diarrea en 24h	Suspender, investigar
> Agua sale turbia	Revisar filtros, aumentar pretratamiento
> Se acaba el cloro	Hervido obligatorio
> Fuente contaminada	Activar fuente alternativa
>
> ---
>
> ## REGLA DE ORO
>
> > *"Agua tratada hoy, salud mañana. Un día sin tratamiento puede significar una semana de enfermedad para toda la comunidad."*

---

## 📖 NOTA DE CIERRE

> [!quote]- 📜 REFLEXIÓN FINAL
>
> *"El agua individual salva vidas. El agua comunitaria construye civilización.*
>
> *Cuando una familia trata su agua, esa familia sobrevive. Cuando una comunidad organiza su agua, esa comunidad prospera. El sistema que has construido aquí no es solo tubos y filtros — es confianza hecha infraestructura, cooperación hecha rutina, cuidado mutuo hecho protocolo.*
>
> *Los operadores que se levantan antes del amanecer para que otros tengan agua segura son los verdaderos héroes silenciosos. El coordinador que revisa los registros y planifica los turnos está tejiendo el futuro de su pueblo.*
>
> *Que este sistema funcione por décadas. Que los niños de hoy lo operen mañana. Que nunca más la enfermedad del agua visite esta comunidad."*
>
> — Adaptado de reflexiones de implementadores de agua comunitaria en Chimborazo y Loja