---
id: NTR-2.5.4
capitulo: 2
volumen: I
titulo: Solución de Problemas — Troubleshooting Maestro
subtitulo: Cuando Algo Sale Mal — La Guía del Bombero del Agua
tipo: Nota Técnica de Referencia
version: 1.0-Piedra_Rosetta
estado: Completo
prioridad: ALTA
uso_principal: Diagnóstico y corrección rápida de problemas en tratamiento de agua
formato: Tablas de diagnóstico problema-causa-solución
actualizacion: Agregar nuevos problemas según se descubran
tags:
  - troubleshooting
  - problemas
  - soluciones
  - diagnostico
  - emergencia
  - fallas
  - reparacion
  - piedra-rosetta
alias:
  - Guía de Problemas
  - Troubleshooting Agua
  - Solución de Fallas
fecha_creacion: 2062-01-08
fecha_modificacion: 2026-01-08
protocolo_padre: "[[PC-2.5 Potabilización de Agua — Métodos Múltiples]]"
conexiones:
  - "[[NPE-2.5.1 Filtro Biosand]]"
  - "[[NPE-2.5.2 Filtro Cerámico]]"
  - "[[NPE-2.5.3 SODIS]]"
  - "[[NPE-2.5.4 Hervido]]"
  - "[[NPE-2.5.5 Cloración]]"
  - "[[NPE-2.5.8 Pretratamiento]]"
  - "[[NTR-2.5.1 Tabla Maestra de Operación]]"
bibliografia_detectada:
---
---

# 🔧 NTR-2.5.4: SOLUCIÓN DE PROBLEMAS — TROUBLESHOOTING MAESTRO

> [!quote] 📜 PROPÓSITO DE ESTE DOCUMENTO  
> _"Todo sistema falla eventualmente. La diferencia entre un operador novato y uno experto no es que al experto no le fallen las cosas — es que sabe qué hacer cuando fallan. Este documento es tu manual de emergencias: problema, causa, solución. Sin pánico, sin adivinar."_

---

## 📑 Contenido de Esta Nota

- [[#🚨 SECCIÓN 1 — EMERGENCIAS CRÍTICAS|SECCIÓN 1 — EMERGENCIAS CRÍTICAS]]
- [[#🏺 SECCIÓN 2 — FILTRO BIOSAND|SECCIÓN 2 — FILTRO BIOSAND]]
- [[#🫖 SECCIÓN 3 — FILTRO CERÁMICO|SECCIÓN 3 — FILTRO CERÁMICO]]
- [[#☀️ SECCIÓN 4 — SODIS|SECCIÓN 4 — SODIS]]
- [[#🔥 SECCIÓN 5 — HERVIDO|SECCIÓN 5 — HERVIDO]]
- [[#💧 SECCIÓN 6 — CLORACIÓN|SECCIÓN 6 — CLORACIÓN]]
- [[#🌊 SECCIÓN 7 — PRETRATAMIENTO|SECCIÓN 7 — PRETRATAMIENTO]]
- [[#📦 SECCIÓN 8 — ALMACENAMIENTO|SECCIÓN 8 — ALMACENAMIENTO]]
- [[#🤒 SECCIÓN 9 — PROBLEMAS DE SALUD|SECCIÓN 9 — PROBLEMAS DE SALUD]]
- [[#⚡ SECCIÓN 10 — ÁRBOL DE DIAGNÓSTICO RÁPIDO|SECCIÓN 10 — ÁRBOL DE DIAGNÓSTICO RÁPIDO]]

---

## 🚨 SECCIÓN 1 — EMERGENCIAS CRÍTICAS

> [!abstract]- 🔴 TABLA 1.1: EMERGENCIAS — ACTUAR INMEDIATAMENTE
> 
> |EMERGENCIA|SEÑAL|ACCIÓN INMEDIATA|SIGUIENTE PASO|
> |---|---|---|---|
> |**Brote de enfermedad**|3+ personas con diarrea/vómito en 24h|SUSPENDER distribución|Investigar fuente, hervir todo|
> |**Agua contaminada distribuida**|Se detecta error después de entregar|ALERTAR a todos los que recibieron|Recuperar si es posible, hervir|
> |**Fuente contaminada**|Cambio súbito color/olor, animales muertos|CERRAR captación|Activar fuente alternativa|
> |**Derrame químico cerca**|Olor químico, iridiscencia|EVACUAR área de captación|NO usar hasta investigar|
> |**Colapso de filtro**|Grieta mayor, fuga masiva|SACAR de servicio|Activar respaldo, reparar|
> |**Sin cloro disponible**|Stock agotado|HERVIR todo obligatoriamente|Buscar suministro urgente|
> |**Sin agua tratada**|Reservas agotadas|RACIONAR existencias|Producción de emergencia|

> [!abstract]- 📊 DIAGRAMA 1.2: PROTOCOLO DE EMERGENCIA GENERAL
> 
> text
> 
> ```
> ╔═══════════════════════════════════════════════════════════════════════╗
> ║              PROTOCOLO DE EMERGENCIA — AGUA                           ║
> ╠═══════════════════════════════════════════════════════════════════════╣
> ║                                                                       ║
> ║                         ¿QUÉ PASÓ?                                    ║
> ║                             │                                         ║
> ║          ┌──────────────────┼──────────────────┐                      ║
> ║          ▼                  ▼                  ▼                      ║
> ║    ┌──────────┐      ┌──────────┐      ┌──────────┐                  ║
> ║    │ GENTE    │      │ EQUIPO   │      │ FUENTE   │                  ║
> ║    │ ENFERMA  │      │ FALLÓ    │      │ CONTAM.  │                  ║
> ║    └────┬─────┘      └────┬─────┘      └────┬─────┘                  ║
> ║         │                 │                 │                        ║
> ║         ▼                 ▼                 ▼                        ║
> ║    ┌──────────┐      ┌──────────┐      ┌──────────┐                  ║
> ║    │1.SUSPENDER│     │1.SACAR DE│      │1.CERRAR  │                  ║
> ║    │  entrega  │     │ SERVICIO │      │ CAPTACIÓN│                  ║
> ║    │2.ALERTAR  │     │2.ACTIVAR │      │2.ACTIVAR │                  ║
> ║    │  comunidad│     │ RESPALDO │      │ ALTERNAT.│                  ║
> ║    │3.INVESTIGAR│    │3.REPARAR │      │3.INVESTIGAR│                ║
> ║    │4.HERVIR   │     │          │      │4.EVALUAR │                  ║
> ║    │  TODO     │     │          │      │  RIESGO  │                  ║
> ║    └──────────┘      └──────────┘      └──────────┘                  ║
> ║                                                                       ║
> ║  REGLA DE ORO: Ante CUALQUIER duda → HERVIR hasta aclarar situación  ║
> ║                                                                       ║
> ╚═══════════════════════════════════════════════════════════════════════╝
> ```

---

## 🏺 SECCIÓN 2 — FILTRO BIOSAND

> [!abstract]- 📋 TABLA 2.1: PROBLEMAS DE FLUJO
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Flujo muy lento (<0.1 L/min)**|Biocapa muy gruesa|Limpieza swirl & dump (ver abajo)|Pretratamiento de agua turbia|
> ||Arena muy fina|Verificar, posible reconstrucción|Tamizar correctamente al inicio|
> ||Tubería de salida obstruida|Limpiar con alambre fino|Inspección periódica|
> |**Flujo muy rápido (>1 L/min)**|Biocapa inmadura|Esperar 2-4 semanas, seguir usando|Paciencia, maduración natural|
> ||Arena muy gruesa|Filtro menos efectivo, compensar con desinfección|Tamizar correctamente al inicio|
> ||Grieta en estructura|Agua pasa sin filtrar — REPARAR|Construcción cuidadosa|
> |**Flujo desigual/intermitente**|Burbuja de aire atrapada|Golpear suavemente costados|Llenar siempre lentamente|
> ||Nivel de agua variable|Mantener nivel constante|Rutina de operación|
> |**Flujo detenido total**|Obstrucción severa|Limpieza profunda de superficie|Pretratamiento obligatorio|
> ||Congelamiento (altura)|Esperar deshielo, proteger del frío|Ubicar en lugar protegido|

> [!abstract]- 📋 TABLA 2.2: PROBLEMAS DE CALIDAD DE AGUA
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Agua sale turbia**|Biocapa dañada/inmadura|Esperar maduración, desinfectar más|No dejar secar el filtro|
> ||Arena perturbada|Esperar que asiente, primeros litros descartar|No golpear ni mover el filtro|
> ||Agua entrada muy turbia|Pretratamiento obligatorio|Siempre pretratar agua turbia|
> |**Agua sale con olor**|Biocapa en descomposición|Limpiar superficie, airear agua|No dejar sin usar >2 semanas|
> ||Materia orgánica en exceso|Pretratamiento + limpieza|Mejorar pretratamiento|
> |**Agua sale con color**|Materia orgánica|Carbón activado post-filtro|Mejorar fuente/pretratamiento|
> ||Hierro/manganeso|Airear antes de filtrar|Normal en algunas fuentes|
> |**Agua sale con sabor**|Biocapa activa (normal al inicio)|Desaparece en 2-4 semanas|Paciencia|
> ||Agua estancada en filtro|Descartar primeros litros cada día|Rutina de "primer descarte"|

> [!abstract]- 📋 PROCEDIMIENTO 2.3: LIMPIEZA SWIRL & DUMP
> 
> text
> 
> ```
> ╔═══════════════════════════════════════════════════════════════════════╗
> ║           LIMPIEZA DE SUPERFICIE — TÉCNICA SWIRL & DUMP              ║
> ╠═══════════════════════════════════════════════════════════════════════╣
> ║                                                                       ║
> ║  CUÁNDO HACER: Cuando el flujo cae por debajo de 0.2 L/min           ║
> ║                                                                       ║
> ║  PASO 1: REMOVER DIFUSOR                                             ║
> ║  ┌─────────────┐                                                     ║
> ║  │  ═══════   │ ← Quitar plato difusor                              ║
> ║  │ ≈≈≈≈≈≈≈≈≈≈ │                                                     ║
> ║  │ ░░░░░░░░░░ │ ← Superficie de arena visible                       ║
> ║  └─────────────┘                                                     ║
> ║                                                                       ║
> ║  PASO 2: BAJAR NIVEL DE AGUA                                         ║
> ║  ┌─────────────┐                                                     ║
> ║  │             │                                                     ║
> ║  │    ≈≈≈≈    │ ← Dejar solo 5 cm sobre la arena                   ║
> ║  │ ░░░░░░░░░░ │                                                     ║
> ║  └─────────────┘                                                     ║
> ║                                                                       ║
> ║  PASO 3: SWIRL (REMOLINO)                                            ║
> ║  ┌─────────────┐                                                     ║
> ║  │    ╭───╮   │                                                     ║
> ║  │   ( ⟲ )   │ ← Con la mano LIMPIA, hacer círculos               ║
> ║  │    ╰───╯   │   suaves sobre la superficie                       ║
> ║  │ ░░░▒▒▒░░░░ │ ← Biocapa se desprende                             ║
> ║  └─────────────┘                                                     ║
> ║                                                                       ║
> ║  PASO 4: DUMP (DESCARTAR)                                            ║
> ║  ┌─────────────┐     ┌─────────┐                                    ║
> ║  │    ~~~     │ ──► │  ≈≈≈≈≈  │                                    ║
> ║  │   agua     │     │  sucia  │ ← Descartar agua turbia            ║
> ║  │   turbia   │     │         │   (NO en la fuente de agua)        ║
> ║  └─────────────┘     └─────────┘                                    ║
> ║                                                                       ║
> ║  PASO 5: REPETIR SI NECESARIO                                        ║
> ║  • Repetir pasos 2-4 hasta que agua salga clara (2-3 veces)         ║
> ║                                                                       ║
> ║  PASO 6: RELLENAR Y MEDIR FLUJO                                      ║
> ║  • Llenar filtro completamente                                       ║
> ║  • Medir flujo — debe estar entre 0.4-0.6 L/min                     ║
> ║  • Si sigue lento, repetir limpieza                                 ║
> ║                                                                       ║
> ║  ⚠️ NUNCA:                                                           ║
> ║  • Remover arena (destruye años de biocapa)                         ║
> ║  • Usar jabón o químicos                                            ║
> ║  • Revolver profundo — solo superficie                              ║
> ║                                                                       ║
> ╚═══════════════════════════════════════════════════════════════════════╝
> ```

> [!abstract]- 📋 TABLA 2.4: PROBLEMAS ESTRUCTURALES
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|GRAVEDAD|
> |---|---|---|---|
> |**Grieta pequeña (<2mm)**|Asentamiento, golpe|Sellar con cemento/resina|🟡 Media|
> |**Grieta grande (>5mm)**|Daño estructural|Sacar de servicio, reparar o reemplazar|🔴 Alta|
> |**Fuga en tubería salida**|Sellado deficiente|Resellar con silicona/cemento|🟡 Media|
> |**Difusor roto**|Uso/impacto|Reemplazar (madera, plástico)|🟢 Baja|
> |**Tapa dañada**|Uso/clima|Reemplazar, mantener cubierto|🟢 Baja|

---

## 🫖 SECCIÓN 3 — FILTRO CERÁMICO

> [!abstract]- 📋 TABLA 3.1: PROBLEMAS DE FLUJO
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Flujo muy lento**|Poros obstruidos|Cepillar suavemente con cepillo suave|Pretratamiento de agua turbia|
> ||Vela vieja/saturada|Hervir la vela 10-15 min|Mantenimiento mensual|
> ||Vela dañada internamente|Reemplazar vela|Manejo cuidadoso|
> |**Flujo detenido**|Obstrucción total|Cepillado + hervido|Nunca usar agua muy turbia|
> ||Vela agrietada y tapada|Reemplazar|Inspección regular|
> |**Flujo muy rápido**|Grieta en vela|Reemplazar — NO usar|Manejo cuidadoso|
> ||Sello deficiente|Revisar empaque de goma|Instalación correcta|
> |**Goteo por conexiones**|Empaque deteriorado|Reemplazar empaque|Verificar al instalar|

> [!abstract]- 📋 TABLA 3.2: PROBLEMAS DE CALIDAD
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Agua sale turbia**|Vela agrietada|Hacer prueba de aire (ver abajo), reemplazar si falla|Manejo cuidadoso|
> ||Primera vez después de limpieza|Normal — descartar primeros 2L|Siempre descartar inicio|
> |**Agua con sabor a barro**|Vela nueva|Normal primeras semanas|Enjuagar bien antes de usar|
> ||Vela contaminada|Hervir la vela|Almacenamiento limpio|
> |**Agua con olor**|Crecimiento bacteriano en recipiente|Lavar recipiente inferior con cloro|Limpieza semanal|
> ||Agua estancada mucho tiempo|Descartar, lavar sistema|No almacenar >24h|

> [!abstract]- 📋 PROCEDIMIENTO 3.3: PRUEBA DE INTEGRIDAD DE VELA
> 
> text
> 
> ```
> ╔═══════════════════════════════════════════════════════════════════════╗
> ║                  PRUEBA DE AIRE — VELA CERÁMICA                       ║
> ╠═══════════════════════════════════════════════════════════════════════╣
> ║                                                                       ║
> ║  PROPÓSITO: Detectar grietas invisibles en la vela                   ║
> ║                                                                       ║
> ║  MATERIALES:                                                          ║
> ║  • Recipiente con agua (suficiente para sumergir la vela)            ║
> ║  • La vela cerámica a probar                                         ║
> ║                                                                       ║
> ║  PROCEDIMIENTO:                                                       ║
> ║                                                                       ║
> ║  PASO 1: Sumergir completamente la vela en agua                      ║
> ║                                                                       ║
> ║       ┌─────────────────────┐                                        ║
> ║       │ ≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈ │                                        ║
> ║       │ ≈≈≈┌───────┐≈≈≈≈≈≈≈ │                                        ║
> ║       │ ≈≈≈│ VELA  │≈≈≈≈≈≈≈ │                                        ║
> ║       │ ≈≈≈└───────┘≈≈≈≈≈≈≈ │                                        ║
> ║       │ ≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈ │                                        ║
> ║       └─────────────────────┘                                        ║
> ║                                                                       ║
> ║  PASO 2: Soplar por el orificio de la vela                           ║
> ║                                                                       ║
> ║       Boca → 💨 ─► ┌───────┐                                         ║
> ║                    │ VELA  │                                         ║
> ║                    └───────┘                                         ║
> ║                                                                       ║
> ║  PASO 3: Observar si salen burbujas                                  ║
> ║                                                                       ║
> ║       ✅ BUENA                    ❌ DAÑADA                           ║
> ║       ┌───────────┐              ┌───────────┐                       ║
> ║       │ ≈≈≈≈≈≈≈≈≈ │              │ ≈≈○≈≈≈○≈≈ │ ← Burbujas           ║
> ║       │ ≈≈│   │≈≈ │              │ ≈≈│   │≈≈ │   saliendo           ║
> ║       │ ≈≈└───┘≈≈ │              │ ≈≈└─○─┘≈≈ │   = GRIETA           ║
> ║       └───────────┘              └───────────┘                       ║
> ║       Sin burbujas               Con burbujas                        ║
> ║       = Vela íntegra             = REEMPLAZAR                        ║
> ║                                                                       ║
> ║  NOTA: Burbujas uniformes MUY pequeñas por toda la superficie       ║
> ║        son normales (porosidad). Burbujas grandes en UN punto        ║
> ║        indican grieta.                                               ║
> ║                                                                       ║
> ╚═══════════════════════════════════════════════════════════════════════╝
> ```

---

## ☀️ SECCIÓN 4 — SODIS

> [!abstract]- 📋 TABLA 4.1: PROBLEMAS DE EFECTIVIDAD
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Agua sigue contaminada**|Exposición insuficiente|Aumentar tiempo (mínimo 6h sol directo)|Seguir tiempos según clima|
> ||Agua muy turbia|Pretratamiento obligatorio|Prueba del periódico|
> ||Botella inadecuada|Usar solo PET transparente|Verificar material|
> ||Sombra parcial|Reposicionar al sol directo|Elegir mejor ubicación|
> |**Botella no calienta**|Día muy nublado|SODIS no funciona — usar hervido|Verificar clima|
> ||Botella en sombra|Mover a sol directo|Supervisar exposición|
> ||Botella muy grande (>3L)|Usar botellas 1.5-2L|Tamaño correcto|
> |**Agua con sabor plástico**|Botella muy vieja|Reemplazar botella|Rotar cada 6-12 meses|
> ||Botella de material incorrecto|Usar solo PET (#1)|Verificar símbolo reciclaje|

> [!abstract]- 📋 TABLA 4.2: PROBLEMAS CON BOTELLAS
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Botella se deforma**|Temperatura muy alta|Normal si no se rompe|Evitar sobre metal caliente|
> |**Botella se opaca**|Rayones acumulados|Reemplazar — UV no penetra bien|Manejo cuidadoso|
> |**Tapa no sella**|Rosca dañada|Reemplazar botella|No forzar tapa|
> |**Etiqueta no sale**|Pegamento resistente|Remojar en agua caliente, raspar|Quitar antes de primer uso|
> |**Algas dentro de botella**|Almacenamiento con agua + luz|Lavar con cepillo + cloro diluido|Almacenar vacías y secas|

> [!abstract]- 📊 DIAGRAMA 4.3: DIAGNÓSTICO SODIS
> 
> text
> 
> ```
> ╔═══════════════════════════════════════════════════════════════════════╗
> ║                    ¿POR QUÉ MI SODIS NO FUNCIONA?                    ║
> ╠═══════════════════════════════════════════════════════════════════════╣
> ║                                                                       ║
> ║                    ¿El agua está clara?                              ║
> ║                           │                                          ║
> ║              ┌────────────┴────────────┐                             ║
> ║              ▼                         ▼                             ║
> ║            NO ───────────────►  PRETRATAR PRIMERO                   ║
> ║              │                         │                             ║
> ║              │                         ▼                             ║
> ║              │                  Sedimentar/Filtrar                   ║
> ║              │                         │                             ║
> ║              ▼                         ▼                             ║
> ║            SÍ ◄────────────────────────┘                             ║
> ║              │                                                       ║
> ║              ▼                                                       ║
> ║        ¿Hubo sol directo 6+ horas?                                  ║
> ║              │                                                       ║
> ║    ┌─────────┴─────────┐                                            ║
> ║    ▼                   ▼                                            ║
> ║   NO ──────►  Exponer más tiempo / Usar hervido si nublado         ║
> ║    │                                                                ║
> ║    ▼                                                                ║
> ║   SÍ                                                                ║
> ║    │                                                                ║
> ║    ▼                                                                ║
> ║  ¿Botella PET transparente, <2L, sin rayones?                       ║
> ║    │                                                                ║
> ║  ┌─┴─────────┐                                                      ║
> ║  ▼           ▼                                                      ║
> ║ NO ───►  CAMBIAR BOTELLA                                            ║
> ║  │                                                                   ║
> ║  ▼                                                                   ║
> ║ SÍ ───►  Si aún hay problemas: aumentar tiempo a 8-12 horas        ║
> ║          o combinar con cloración posterior                         ║
> ║                                                                       ║
> ╚═══════════════════════════════════════════════════════════════════════╝
> ```

---

## 🔥 SECCIÓN 5 — HERVIDO

> [!abstract]- 📋 TABLA 5.1: PROBLEMAS DE EFECTIVIDAD
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Agua hervida causa enfermedad**|Tiempo de hervido insuficiente|Aumentar tiempo según altitud|Consultar tabla de tiempos|
> ||Contaminación POST-hervido|Almacenar en recipiente limpio tapado|Higiene de almacenamiento|
> ||Recipiente contaminado|Lavar olla con agua hervida antes|Higiene de utensilios|
> |**No sé si hirvió suficiente**|Sin reloj/cronómetro|Contar lentamente (mil uno, mil dos...)|Practicar conteo|
> ||Confusión sobre hervor|Hervor fuerte = burbujeo violento|Aprender a reconocer|

> [!abstract]- 📋 TABLA 5.2: PROBLEMAS DE COMBUSTIBLE
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Leña no enciende**|Leña húmeda|Usar leña seca, astillas finas para iniciar|Almacenar bajo techo|
> ||Falta de ventilación|Mejorar flujo de aire|Diseño correcto de estufa|
> |**Consume mucha leña**|Fogón ineficiente|Usar estufa Rocket|Construir estufa mejorada|
> ||Olla sin tapa|Siempre tapar|Hábito de tapar|
> ||Viento excesivo|Proteger con pantalla|Ubicar en lugar protegido|
> |**Humo excesivo**|Leña húmeda o verde|Usar solo leña seca|Secar leña antes de usar|
> ||Mala combustión|Más aire, trozos más pequeños|Técnica de fuego|
> |**Se acabó la leña**|Falta de planificación|Usar SODIS o cloración como respaldo|Stock de emergencia|

> [!abstract]- 📋 TABLA 5.3: PROBLEMAS DE SABOR/CALIDAD
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Agua sabe "plana"**|Pérdida de oxígeno disuelto|Airear (verter entre recipientes)|Normal, no es problema de seguridad|
> |**Agua sabe a humo**|Humo entró en olla|Tapar mientras hierve|Siempre tapar|
> |**Agua con residuos**|Olla sucia|Lavar olla antes de usar|Limpieza de utensilios|
> ||Agua muy turbia|Pretratar antes de hervir|Pretratamiento|
> |**Agua cambia color**|Reacción de minerales|Normal, seguro para beber|Verificar fuente|

---

## 💧 SECCIÓN 6 — CLORACIÓN

> [!abstract]- 📋 TABLA 6.1: PROBLEMAS DE DOSIFICACIÓN
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**No huele a cloro después de 30min**|Dosis insuficiente|Agregar más cloro, esperar, verificar|Usar dosis correcta según turbiedad|
> ||Mucha materia orgánica|Pretratamiento + doble dosis|Siempre pretratar agua turbia|
> ||Cloro viejo/degradado|Usar cloro fresco|Almacenar bien, rotar stock|
> |**Huele demasiado a cloro**|Exceso de dosis|Dejar reposar destapado 30-60 min|Medir correctamente|
> ||Cloro muy concentrado|Verificar concentración, ajustar dosis|Conocer tu producto|
> |**Sabor muy fuerte**|Exceso de cloro|Airear, reposar destapado|Dosis correcta|
> |**Dosis inconsistente**|Gotero descalibrado|Recalibrar o reemplazar gotero|Verificar periódicamente|
> ||Diferentes productos|Estandarizar un producto|Conocer concentración|

> [!abstract]- 📋 TABLA 6.2: PROBLEMAS CON EL PRODUCTO
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Cloro perdió fuerza**|Almacenamiento incorrecto|Descartar, usar nuevo|Oscuro, fresco, cerrado|
> ||Producto muy viejo|Verificar fecha, descartar si >1 año|Rotación PEPS|
> |**Cloro se espesó**|Exposición al aire|Puede funcionar, aumentar dosis|Cerrar bien|
> |**No hay cloro disponible**|Falta de planificación|HERVIR como alternativa|Mantener stock mínimo|
> ||Emergencia/desastre|Fabricar lejía de ceniza|Conocer alternativas|
> |**Cloro de piscina muy fuerte**|Hipoclorito de calcio 65%|Diluir: ¼ cdta en 1L → usar solución|Calcular concentración|

> [!abstract]- 📋 TABLA 6.3: VERIFICACIÓN DE CLORO RESIDUAL
> 
> |VERIFICACIÓN|RESULTADO|INTERPRETACIÓN|ACCIÓN|
> |---|---|---|---|
> |**Prueba del olor**|Sin olor|Cloro insuficiente o consumido|Agregar más|
> ||Olor muy leve|Probablemente OK (0.2-0.5 mg/L)|✅ Aceptable|
> ||Olor moderado|Cloro alto pero seguro|✅ OK, esperar si molesta|
> ||Olor muy fuerte|Exceso|Airear antes de consumir|
> |**Prueba del sabor**|Sin sabor a cloro|Verificar con olor|Posible subdosis|
> ||Leve sabor|Normal|✅ Correcto|
> ||Sabor fuerte|Exceso|Airear|

---

## 🌊 SECCIÓN 7 — PRETRATAMIENTO

> [!abstract]- 📋 TABLA 7.1: PROBLEMAS DE SEDIMENTACIÓN
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Agua no clarifica**|Partículas coloidales (arcilla fina)|Usar floculante (moringa/tuna/alumbre)|Floculación obligatoria para arcilla|
> ||Tiempo insuficiente|Esperar más (hasta 24-48h)|Paciencia|
> ||Recipiente movido|Dejar en reposo total|No mover|
> |**Sedimento se resuspende**|Extracción brusca|Usar sifón suavemente|Técnica de sifón|
> ||Recipiente inestable|Ubicar en superficie firme|Elegir bien ubicación|

> [!abstract]- 📋 TABLA 7.2: PROBLEMAS CON FLOCULANTES
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Moringa no funciona**|Semillas viejas (>1 año)|Usar semillas frescas|Almacenar bien, rotar|
> ||Dosis insuficiente|Aumentar cantidad|Ajustar según turbiedad|
> ||Agitación incorrecta|Rápido 2min + lento 5min|Seguir técnica|
> |**Tuna no funciona**|Agua muy fría|Funciona mejor en agua tibia|Previsible en sierra alta|
> ||Poca cantidad|Aumentar dosis|Ajustar según turbiedad|
> |**Alumbre deja sabor metálico**|Exceso de dosis|Descartar agua, usar menos|Nunca exceder dosis máxima|
> |**Agua queda blanca lechosa**|Reacción normal|Esperar sedimentación|Es normal, esperar|
> |**Floculante no disponible**|No hay moringa/tuna/alumbre|Sedimentación larga (24-48h)|Cultivar moringa, stock alumbre|

> [!abstract]- 📋 TABLA 7.3: PROBLEMAS CON SIFÓN
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Sifón no inicia flujo**|Aire en manguera|Llenar manguera completamente primero|Técnica correcta|
> ||Recipiente receptor muy alto|Bajar recipiente receptor|Receptor siempre más abajo|
> |**Sifón succiona sedimento**|Manguera muy profunda|Levantar entrada del sifón|Mantener 5-10cm sobre sedimento|
> ||Movimiento perturbó sedimento|Esperar 30 min, reintentar|Movimientos suaves|
> |**Flujo se detiene**|Entrada salió del agua|Reposicionar, reiniciar|Vigilar nivel|
> ||Manguera doblada/tapada|Enderezar, destapar|Manguera sin dobleces|

---

## 📦 SECCIÓN 8 — ALMACENAMIENTO

> [!abstract]- 📋 TABLA 8.1: PROBLEMAS DE CONTAMINACIÓN
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Agua almacenada enferma**|Contaminación post-tratamiento|Lavar recipiente, reclorar agua|Higiene de recipientes|
> ||Manos sucias al servir|Usar grifo o cucharón limpio|Nunca meter manos|
> ||Recipiente sucio|Lavar con cloro semanalmente|Limpieza regular|
> |**Agua desarrolla olor**|Crecimiento bacteriano|Descartar, lavar, tratar nueva|No almacenar >24h sin cloro|
> ||Recipiente contaminado|Desinfectar recipiente|Limpieza profunda|
> |**Agua desarrolla color**|Algas (si hay luz)|Almacenar en oscuridad|Recipientes opacos o tapados|
> ||Reacción con recipiente|Usar recipientes alimentarios|Material correcto|
> |**Insectos/larvas en agua**|Recipiente destapado|Descartar agua, tapar siempre|Mantener tapado|

> [!abstract]- 📋 TABLA 8.2: PROBLEMAS DE RECIPIENTES
> 
> |PROBLEMA|CAUSA PROBABLE|SOLUCIÓN|PREVENCIÓN|
> |---|---|---|---|
> |**Recipiente con grieta**|Golpe, deterioro|Reemplazar o reparar si es posible|Manejo cuidadoso|
> |**Grifo no cierra bien**|Empaque deteriorado|Reemplazar empaque o grifo|Inspección regular|
> |**Tapa no sella**|Deformación, deterioro|Reemplazar tapa o recipiente|Almacenar correctamente|
> |**Recipiente oliendo mal**|Uso previo incorrecto|Lavar con cloro fuerte varias veces|Conocer historial|
> |**Algas en paredes**|Luz + tiempo|Cepillar con cloro, enjuagar|Recipientes opacos|

---

## 🤒 SECCIÓN 9 — PROBLEMAS DE SALUD

> [!abstract]- 📋 TABLA 9.1: SÍNTOMAS Y POSIBLES CAUSAS
> 
> |SÍNTOMA|POSIBLE CAUSA|ACCIÓN INMEDIATA|INVESTIGAR|
> |---|---|---|---|
> |**Diarrea acuosa profusa**|Cólera, bacteria|Rehidratación oral URGENTE|Fuente, tratamiento, lote|
> |**Diarrea con sangre**|Disentería (Shigella, ameba)|Rehidratación + buscar ayuda médica|Mismo|
> |**Diarrea + vómito**|Múltiples causas|Rehidratación|Verificar si otros afectados|
> |**Fiebre + diarrea**|Tifoidea, otras|Buscar ayuda médica|Fuente de agua|
> |**Sabor metálico + malestar**|Exceso alumbre/químicos|Suspender agua, buscar otra fuente|Revisar dosificación|
> |**Múltiples personas enfermas**|Fallo del sistema|SUSPENDER DISTRIBUCIÓN|Todo el sistema|

> [!abstract]- 📋 PROCEDIMIENTO 9.2: INVESTIGACIÓN DE BROTE
> 
> text
> 
> ```
> ╔═══════════════════════════════════════════════════════════════════════╗
> ║               INVESTIGACIÓN DE BROTE — PASO A PASO                    ║
> ╠═══════════════════════════════════════════════════════════════════════╣
> ║                                                                       ║
> ║  PASO 1: CONFIRMAR EL BROTE                                          ║
> ║  ─────────────────────────────                                        ║
> ║  • ¿Cuántas personas afectadas?                                      ║
> ║  • ¿En cuánto tiempo?                                                ║
> ║  • ¿Síntomas similares?                                              ║
> ║  Si 3+ personas en 24h con síntomas similares = BROTE               ║
> ║                                                                       ║
> ║  PASO 2: SUSPENDER Y ALERTAR                                         ║
> ║  ──────────────────────────────                                       ║
> ║  • Suspender distribución de agua                                    ║
> ║  • Alertar a comunidad: "HERVIR TODA EL AGUA"                       ║
> ║  • Identificar agua sospechosa (guardar muestra si es posible)      ║
> ║                                                                       ║
> ║  PASO 3: RASTREAR HACIA ATRÁS                                        ║
> ║  ───────────────────────────────                                      ║
> ║  • ¿Cuándo enfermaron? → ¿Cuándo consumieron agua? (6-48h antes)    ║
> ║  • ¿De qué lote era esa agua?                                        ║
> ║  • ¿Quién más recibió ese lote?                                     ║
> ║  • Revisar registros de ese día                                      ║
> ║                                                                       ║
> ║  PASO 4: IDENTIFICAR FALLA                                           ║
> ║  ──────────────────────────────                                       ║
> ║  □ ¿Se pretratató correctamente?                                    ║
> ║  □ ¿Se filtró correctamente?                                        ║
> ║  □ ¿Se desinfectó? ¿Dosis correcta? ¿Tiempo de contacto?            ║
> ║  □ ¿Cloro residual verificado?                                      ║
> ║  □ ¿Recipientes limpios?                                            ║
> ║  □ ¿Almacenamiento correcto?                                        ║
> ║  □ ¿Quién operó ese día? ¿Siguió protocolo?                         ║
> ║                                                                       ║
> ║  PASO 5: CORREGIR Y REINICIAR                                        ║
> ║  ────────────────────────────────                                     ║
> ║  • Corregir la falla identificada                                   ║
> ║  • Desinfectar todo el sistema                                      ║
> ║  • Producir nuevo lote con supervisión extra                        ║
> ║  • Verificar cloro residual antes de distribuir                     ║
> ║                                                                       ║
> ║  PASO 6: DOCUMENTAR                                                   ║
> ║  ────────────────────                                                 ║
> ║  • Registrar todo el incidente                                      ║
> ║  • Lecciones aprendidas                                             ║
> ║  • Actualizar protocolos si necesario                               ║
> ║  • Capacitar sobre el error cometido                                ║
> ║                                                                       ║
> ╚═══════════════════════════════════════════════════════════════════════╝
> ```

---

## ⚡ SECCIÓN 10 — ÁRBOL DE DIAGNÓSTICO RÁPIDO

> [!abstract]- 📊 DIAGRAMA 10.1: DIAGNÓSTICO GENERAL
> 
> text
> 
> ```
> ╔═══════════════════════════════════════════════════════════════════════╗
> ║                    ÁRBOL DE DIAGNÓSTICO RÁPIDO                        ║
> ╠═══════════════════════════════════════════════════════════════════════╣
> ║                                                                       ║
> ║                     ¿CUÁL ES EL PROBLEMA?                            ║
> ║                            │                                         ║
> ║    ┌────────────┬──────────┼──────────┬────────────┐                 ║
> ║    ▼            ▼          ▼          ▼            ▼                 ║
> ║ ┌──────┐   ┌──────┐   ┌──────┐   ┌──────┐   ┌──────┐               ║
> ║ │ AGUA │   │ FLUJO│   │EQUIPO│   │SUMINI│   │GENTE │               ║
> ║ │MALA  │   │ BAJO │   │DAÑADO│   │STROS │   │ENFERMA│              ║
> ║ └──┬───┘   └──┬───┘   └──┬───┘   └──┬───┘   └──┬───┘               ║
> ║    │          │          │          │          │                    ║
> ║    ▼          ▼          ▼          ▼          ▼                    ║
> ║                                                                       ║
> ║ ═══════════════════════════════════════════════════════════════════ ║
> ║ AGUA MALA (turbia, olor, color)                                      ║
> ║ ───────────────────────────────                                      ║
> ║ • ¿Turbia? → Pretratamiento insuficiente → Ver Sección 7            ║
> ║ • ¿Olor feo? → Contaminación o biocapa muerta → Ver Sección 2      ║
> ║ • ¿Color? → Ver NTR-2.5.2 Guía Visual                              ║
> ║ • ¿Sabor cloro fuerte? → Exceso dosis → Ver Sección 6              ║
> ║                                                                       ║
> ║ ═══════════════════════════════════════════════════════════════════ ║
> ║ FLUJO BAJO                                                           ║
> ║ ──────────────                                                       ║
> ║ • ¿Filtro Biosand? → Limpieza swirl & dump → Ver Sección 2         ║
> ║ • ¿Filtro Cerámico? → Cepillar o hervir vela → Ver Sección 3       ║
> ║ • ¿Sifón? → Revisar aire/posición → Ver Sección 7                  ║
> ║                                                                       ║
> ║ ═══════════════════════════════════════════════════════════════════ ║
> ║ EQUIPO DAÑADO                                                        ║
> ║ ───────────────                                                      ║
> ║ • ¿Grieta? → Evaluar gravedad, reparar o reemplazar                ║
> ║ • ¿Fuga? → Sellar, verificar conexiones                            ║
> ║ • ¿Parte rota? → Improvisar o reemplazar                           ║
> ║ → SIEMPRE: Activar respaldo mientras reparas                        ║
> ║                                                                       ║
> ║ ═══════════════════════════════════════════════════════════════════ ║
> ║ SUMINISTROS AGOTADOS                                                 ║
> ║ ────────────────────                                                 ║
> ║ • ¿Sin cloro? → HERVIR todo → Ver NTR-2.5.3 para prevenir          ║
> ║ • ¿Sin leña? → SODIS o cloración                                   ║
> ║ • ¿Sin floculante? → Sedimentación larga (24-48h)                  ║
> ║ • ¿Sin recipientes? → Improvisar (ollas, calabazas)                ║
> ║                                                                       ║
> ║ ═══════════════════════════════════════════════════════════════════ ║
> ║ GENTE ENFERMA                                                        ║
> ║ ───────────────                                                      ║
> ║ • 1-2 personas → Posible otra causa, vigilar                        ║
> ║ • 3+ personas en 24h → BROTE → Ver Sección 9                       ║
> ║ • → SUSPENDER distribución hasta investigar                         ║
> ║ • → HERVIR todo hasta aclarar                                       ║
> ║                                                                       ║
> ╚═══════════════════════════════════════════════════════════════════════╝
> ```

> [!example]- 🖼️ IMAGEN: Póster de Troubleshooting para Pared  
> ![](Pasted%20image%2020260110200151.png)

---

## 🔗 NAVEGACIÓN

|⬅️ Anterior|🏠 Protocolo Padre|➡️ Siguiente|
|---|---|---|
|[[NTR-2.5.3 Planificación de Recursos]]|[[PC-2.5 Potabilización de Agua]]|[[NTR-2.5.5 Formatos de Registro]]|

---

## 📚 DOCUMENTOS RELACIONADOS

> [!abstract]- 📑 CONEXIONES (Expandir)
> 
> |Documento|Relación|
> |---|---|
> |[[NPE-2.5.1 Filtro Biosand]]|Procedimientos detallados|
> |[[NPE-2.5.2 Filtro Cerámico]]|Procedimientos detallados|
> |[[NPE-2.5.3 SODIS]]|Procedimientos detallados|
> |[[NPE-2.5.4 Hervido]]|Procedimientos detallados|
> |[[NPE-2.5.5 Cloración]]|Procedimientos detallados|
> |[[NPE-2.5.8 Pretratamiento]]|Procedimientos detallados|
> |[[NTR-2.5.1 Tabla Maestra]]|Dosis y tiempos correctos|
> |[[NTR-2.5.2 Guía Visual]]|Identificación de problemas|
> |[[NTR-2.5.3 Planificación]]|Prevención de faltantes|
