---
título: "NTA-6.9.7 — Trojas y Almacenes Andinos Tradicionales"
código: NTA-6.9.7
capítulo: 6
sección: 6.9
tipo: NTA
subtipo: infraestructura-almacenamiento-ancestral
estado: completo
versión: 1.0
fecha: 2026-06-04
región: Ecuador — Sierra andina / Valles interandinos
biomas:
  - sierra-andina
  - valles-interandinos
  - páramo-bajo
conecta_con: [PC-6.9, NPE-6.9.1, NPE-6.9.2, NPE-6.9.3, NTA-6.9.6, PC-4.1, PC-5.1]
tags: [troja, qollqa, almacén-andino, maíz, papa, granos, arquitectura-ancestral, doctrina-cassandra]
---

# NTA-6.9.7 — Trojas y Almacenes Andinos Tradicionales

> [!abstract] 📋 ALCANCE
> La troja es la estructura de almacenamiento de granos y tubérculos ancestral de los pueblos andinos — un sistema de almacenamiento elevado, ventilado y protegido de roedores que lleva miles de años en uso. No es un objeto de musco: es tecnología funcional que resuelve problemas reales de almacenamiento sin materiales industriales. Esta NTA documenta la arquitectura de la troja andina, sus principios de funcionamiento, la construcción con materiales locales y las variantes documentadas en Ecuador (Sierra norte, centro y sur), con aplicación directa al contexto de resiliencia.

> [!quote] ⚖️ DOCTRINA CASSANDRA
> *"La qollqa inca almacenó el alimento de un Imperio durante siglos. No necesitaba electricidad, plástico ni química. Necesitaba altura, viento y el conocimiento de cómo usarlos."*

---

## 1. Principios de Diseño — Por Qué Funciona la Troja

> [!note] 🔬 PRINCIPIOS TÉCNICOS

> **Principio 1 — Elevación:**
> La troja está elevada del suelo sobre pilotes o piedras. Esto cumple tres funciones:
> - Impide el acceso de roedores (las ratas no pueden saltar más de 50 cm verticalmente sobre una superficie lisa)
> - Aísla el grano de la humedad del suelo
> - Permite circulación de aire por debajo → reduce la humedad en la base

> **Principio 2 — Ventilación:**
> Las paredes de la troja tradicional tienen perforaciones o están construidas con materiales que permiten el paso del aire (varas de madera espaciadas, caña tejida, adobe perforado). La ventilación:
> - Mantiene la humedad del grano en equilibrio con el aire exterior → impide la acumulación de vapor
> - Diluye el CO₂ producido por la respiración del grano → sin atmósfera modificada (diferente al silo hermético)
> - Reduce la temperatura del grano → menor actividad microbiana

> **Principio 3 — Protección de roedores:**
> Los pilotes tradicionales tienen "guardas" (discos planos de piedra o metal) que impiden que las ratas suban por el pilar. El diseño de la cubierta impide el acceso desde arriba.

> **Principio 4 — Protección de lluvia:**
> El techo amplio con alero extendido protege el grano de la lluvia directa mientras permite la ventilación lateral.

---

## 2. Tipos de Troja en Ecuador — Documentación de Campo

> [!info] 🗺️ VARIANTES REGIONALES

> **TROJA DE MAÍZ — Sierra Norte (Imbabura, Carchi):**
> ```
>              TECHO DE PAJA O ZINC (alero amplio)
>              ╔══════════════════════════════╗
>              ║                              ║
>              ║   CUERPO DE TABLA O CAÑA     ║
>              ║   Paredes: tablas espaciadas  ║
>              ║   3–5 cm entre tabla y tabla  ║
>              ║   (ventilación lateral)       ║
>              ║                              ║
>              ╚══════════════════════════════╝
>                  │         │
>                  │  PILOTE  │   ← madera dura o eucalipto
>                  │         │   altura: 60–90 cm sobre el suelo
>                  ┼─────────┼
>                 [■]       [■]   ← GUARDAS ANTI-ROEDOR
>                  │         │   (disco plano de madera o lata)
>                  └────┬────┘
>                  BASE DE PIEDRA
>
> Capacidad típica: 500 kg – 2 ton de maíz en mazorca
> Material: madera local (nogal, aliso, cedro)
> Vida útil: 15–30 años con mantenimiento de techo
> ```

> **TROJA DE PAPA — Sierra Centro (Chimborazo, Bolívar):**
> ```
> Las papas se almacenan diferente al maíz:
> No en mazorca sino en sacos o en montones
>
> Troja de papa:
> - Dimensiones menores (los sacos se apilan)
> - Paredes más cerradas (la papa no necesita tanta ventilación
>   como el maíz en mazorca — ya está a aw 0.97 y necesita
>   mantenerse así, no secarse más)
> - Piso de madera con ranuras (permite drenar el líquido
>   de papas dañadas sin contaminar toda la pila)
> - OSCURIDAD: la luz verde a la papa (solanina)
>   → paredes ciegas, sin perforaciones
>
> Almacenamiento óptimo de papa:
> T°: 10–14°C (frío de Sierra)
> HR: 85–90% (alta — la papa no debe perder humedad)
> Oscuridad: total (evita verdeo)
> Ventilación: mínima (solo para disipar CO₂ de respiración)
> Duración: 4–8 meses
> ```

> **QOLLQA ANDINA (referencia histórica — sistema inca):**
> ```
> Las qollqas del Tawantinsuyu eran almacenes estatales
> construidos en las laderas de los Andes a 3.200–4.000 msnm
> donde el frío natural actuaba como refrigeración.
>
> CARACTERÍSTICAS TÉCNICAS DOCUMENTADAS:
> - Ubicación en laderas con viento constante (ventilación natural)
> - Paredes de piedra con orificios de ventilación
> - Piso elevado sobre el suelo de la ladera
> - Forma circular (papas, tubérculos) o rectangular (granos)
> - Capacidad: 50–2.000 unidades por sitio de almacenamiento
>
> PRINCIPIO MODERNO APLICABLE:
> Ubicar el almacén en la ladera con más viento constante
> Construir a la mayor altitud accesible (frío + viento)
> Orientar las aberturas de ventilación hacia el viento dominante
> ```

---

## 3. Construcción de Troja Básica — Materiales Locales

> [!tip] ✅ PROTOCOLO DE CONSTRUCCIÓN

> ```
> MATERIALES (troja 500 kg de capacidad):
> 4 pilotes de madera dura (eucalipto, nogal):
>   diámetro 10–12 cm, largo 2.5 m
> 4 discos anti-roedor: lata de zinc cortada en círculos
>   de 40 cm de diámetro, perforados en el centro
> Estructura del piso: tablas de 3 cm × 15 cm
>   superficie: 2 m × 1.5 m
> Paredes: tablas de 2 cm dejando 3–4 cm entre cada tabla
>   altura de pared: 1.2–1.5 m
> Techo: lámina de zinc o paja sobre estructura de madera
>   alero mínimo de 40 cm en todos los lados
> Puerta: tabla en la pared más accesible, bisagra simple
>
> CONSTRUCCIÓN:
>
> PASO 1: PILOTES
> Excavar 4 hoyos en los vértices del rectángulo: 60 cm de profundidad
> Clavar los pilotes (la parte enterrada: quemar o impermeabilizar con
> alquitrán o aceite quemado → reduce la pudrición)
> Nivelar la parte superior → el piso quedará horizontal
>
> PASO 2: GUARDAS ANTI-ROEDOR
> Perforar el centro del disco de lata
> Deslizar por el pilote hasta una altura de 40–50 cm sobre el suelo
> Fijar en esa posición con alambre o tornillo
> La rata que sube por el pilote llega al disco y no puede pasar
> por encima (el disco tiene mayor diámetro que el pilote)
>
>   VISTA LATERAL — GUARDA ANTI-ROEDOR:
>
>       ┌──────────────────┐  ← PISO DE LA TROJA (≥ 80 cm del suelo)
>       │                  │
>       │                  │
>       │   PILOTE         │
>      [████████████████]  ← DISCO ANTI-ROEDOR (40 cm Ø)
>       │                  │
>       │                  │  ← altura del disco: 50 cm sobre suelo
>       │                  │
>  ─────┼──────────────────┼─── NIVEL DEL SUELO
>       │  PARTE ENTERRADA │
>
> PASO 3: PISO
> Colocar tablas de piso sobre los pilotes
> Dejar pequeños espacios entre tablas (5–8 mm) → ventilación inferior
> Asegurar con clavos o tarugos
>
> PASO 4: PAREDES
> Clavar tablas verticales con separación de 3–4 cm entre ellas
> → permite paso de aire lateral
> → impide entrada de aves y roedores grandes
> Para la pared con puerta: dejar espacio y enmarcar con tablas gruesas
>
> PASO 5: TECHO
> Estructura de madera inclinada en 2 aguas
> Cubrir con zinc, teja, o paja gruesa bien compactada (30+ cm)
> El alero debe sobresalir mínimo 40 cm de cada pared
> → protege de lluvia lateral
>
> PASO 6: TRATAMIENTO INTERIOR
> Pintar o aplicar lechada de cal al interior: pH alcalino inhibe hongos
> Colocar hojas de laurel o neem en el piso antes de cargar el grano
> ```

---

## 4. Gestión del Almacén — Calendario de Mantenimiento

> | Intervención | Frecuencia | Descripción |
> |-------------|-----------|-------------|
> | Inspección visual exterior | Semanal | Buscar signos de roedores, goteras, pared dañada |
> | Inspección de grano (muestra del fondo) | Mensual | Verificar: humedad, insectos, olor, color |
> | Renovar repelentes vegetales (laurel/neem) | Cada 2–3 meses | Retirar los viejos; colocar frescos secos |
> | Aireación activa | Mensual en época seca | Remover el grano para airearlo; aprovechar días secos |
> | Aplicar lechada de cal interior | Anual (antes de la cosecha) | Al vaciar para el lote nuevo |
> | Revisión de techo | Semestral | Verificar goteras antes de la temporada de lluvias |
> | Revisión de guardas anti-roedor | Trimestral | Las latas se corroen → reemplazar |
> | Revisión de pilotes (base enterrada) | Anual | Pudrición → reforzar o reemplazar |

---

## 5. Combinación de Sistemas — La Estrategia Óptima

> [!abstract] 📋 SISTEMA INTEGRADO CASSANDRA PARA SIERRA

> ```
> PRODUCCIÓN                    →    SECADO               →   ALMACENAMIENTO
> (cosecha)                          (NPE-6.9.4)
>
>  Maíz en mazorca               Tendedero de la troja          TROJA
>  (secado natural 4–8 sem)  →  (aireación natural)       →  (mazorca en troja)
>                                                            → 6–18 meses
>
>  Maíz desgranado              Secador solar o Rocket     →   SILO SUBTERRÁNEO
>  para largo plazo         →   hasta ≤ 13% humedad        →  (NPE-6.9.1)
>                                                            → 2–5 años
>
>  Fréjol / quinua / arroz      Secado solar / Rocket      →   BIDÓN HERMÉTICO
>  consumo < 2 años        →   hasta ≤ 13%                 →  (NPE-6.9.5)
>                                                            → 1–3 años
>
>  Semillas (todos los          Secado delicado ≤ 38°C     →   TARRO HERMÉTICO
>  cultivos)                →   + gel de sílice            →  refrigerado o silo
>                                                            → PC-5.1
>
> CONTROL DE PLAGAS INTEGRADO (en todos los sistemas):
> Pre-almacenamiento: calor 55°C × 2h + diatomita
> Durante almacenamiento: laurel/neem/ají + inspección mensual
> ```

> [!info] 🔗 REFERENCIAS CRUZADAS
> - **PC-6.9** — Protocolo maestro: árbol de decisión de sistemas
> - **NPE-6.9.1** — Silo subterráneo: para grano desgranado largo plazo
> - **NPE-6.9.2** — Silo de adobe/ferrocemento: alternativa en zonas húmedas
> - **NTA-6.9.6** — Plantas repelentes: complemento de la troja
> - **PC-5.1** — Semillas: almacenamiento del banco de semillas
> - **PC-4.1** — Ciclo de cultivo: conexión con la producción que entra al almacén
