---
título: "NPE-6.9.4 — Secado Óptimo Pre-Almacenamiento de Granos"
código: NPE-6.9.4
capítulo: 6
sección: 6.9
tipo: NPE
subtipo: secado-granos
estado: completo
versión: 1.0
fecha: 2026-06-04
región: Ecuador (Sierra / Costa / Amazonía)
conecta_con: [PC-6.9, NPE-6.1.0, PC-6.1-T3, NPE-6.1.8, NTA-6.1.5, NPE-6.9.1, NPE-6.9.5]
tags: [granos, secado, humedad, pre-almacenamiento, maíz, arroz, fréjol, quinua, doctrina-cassandra]
---

# NPE-6.9.4 — Secado Óptimo Pre-Almacenamiento de Granos

> [!abstract] 📋 ALCANCE Y NOTA DE COMPLEMENTARIEDAD
> Este documento cubre el secado específico de granos para lograr la humedad de almacenamiento seguro (≤ 13%). Se enfoca en los **parámetros y métodos particulares de los granos** (que difieren de frutas y carnes en temperatura máxima, criterios de evaluación y riesgos específicos). La ciencia general del secado por convección está en NPE-6.1.0 y PC-6.1-T3; las técnicas de infraestructura (Rocket, solar) en NPE-6.1.8 y NTA-6.1.5. Este documento los aplica específicamente a granos y leguminosas.

---

## 1. Por Qué los Granos Tienen Parámetros Diferentes

> [!note] 🔬 LA CIENCIA DETRÁS

> **El embrión es el factor limitante:** A diferencia de frutas o carnes, los granos destinados a semilla contienen un embrión vivo cuya viabilidad determina el valor del grano a largo plazo. El embrión de maíz muere a > 55°C sostenido; el de fréjol a > 45°C. Para granos de consumo únicamente, la temperatura puede ser mayor.

> **La humedad del grano en campo vs. almacenamiento:**
> ```
> MAÍZ DE EJEMPLO:
> En campo (cosecha):         22–28% humedad
> Umbral de seguridad:        ≤ 13% humedad
> Diferencia a extraer:       9–15 puntos porcentuales
>
> A 30°C, sin secado activo:
> Humedad de equilibrio con HR 80% = ~17% → INSEGURO
> Humedad de equilibrio con HR 60% = ~13% → límite seguro
> Humedad de equilibrio con HR 50% = ~11% → SEGURO
>
> → En Amazonía y Costa húmeda (HR > 75%), el secado solar pasivo
>   solo lleva el grano a ~14–17% → nunca alcanza el umbral de seguridad
>   → REQUIERE secado con calor activo (Rocket o fogón)
> ```

---

## 2. Métodos de Secado por Tipo de Grano

> [!tip] ✅ MAÍZ

> ```
> MAÍZ EN MAZORCA (secado tradicional andino):
> Colgar las mazorcas en tendedero o troja con circulación de aire
> → el olote actúa como "núcleo caliente" que seca el grano desde dentro
> → tiempo: 4–8 semanas en Sierra; 2–4 semanas en Costa seca
> → verificar: el grano debe desprenderse fácilmente con el pulgar
>   y sonar seco (no blando) al presionar con la uña
>
> MAÍZ DESGRANADO (secado rápido):
> Extender en capa de 5–8 cm sobre malla o superficie limpia
> Solar directo: voltear cada 2 horas
>   → Sierra día soleado: 3–5 días → ≤ 13% (verificar)
>   → Costa seca: 2–3 días
>   → Costa húmeda: Rocket 50°C × 4–6 horas + 1–2 días solar
>   → Amazonía: Rocket 50°C × 6–8 horas (solar solo insuficiente)
>
> TEMPERATURA MÁXIMA:
> Grano para consumo:  55°C (Rocket o fogón)
> Grano para semilla:  45°C máximo
>
> TEST DE HUMEDAD SIN INSTRUMENTO (método Gamma):
> Morder un grano: si se quiebra limpio y suena → ≤ 13% ✅
>                  si se dobla o aplana → > 14% → secar más
> Frotar 10 granos en la palma 30 segundos:
>   → sin vapor visible y mano no húmeda → ≤ 13% ✅
>   → vapor visible o mano húmeda → > 15% → seguir secando
> ```

> [!tip] ✅ FRÉJOL Y LEGUMINOSAS

> ```
> VAINA ENTERA (preferido cuando hay tiempo):
> Dejar las plantas con vaina hasta que la vaina esté marrón y seca en la planta
> → el propio proceso de maduración reduce la humedad al 14–16%
> → trillar SOLO cuando la vaina cruje al apretar
> → secar el grano trillado 1–3 días adicionales al sol
>
> FRÉJOL TRILLADO EN HÚMEDO (emergencia):
> Extender en capa de 3–5 cm (no más — el fréjol pierde calidad en calor)
> Solar directo: voltear cada hora
>   → máximo 2 días sol continuo (más tiempo → grietas en la testa)
> Temperatura máxima para fréjol: 40°C (¡muy sensible al calor!)
>   → en Rocket: temperatura cámara 42–45°C máximo
>   → el calor excesivo parte la testa → el grano se rompe al cocinar
>
> TEST: El fréjol seco correcto suena sólido al golpear
>       sobre superficie dura (como piedra pequeña)
>       Si suena sordo o blando → humedad > 14%
> ```

> [!tip] ✅ QUINUA

> ```
> SITUACIÓN ESPECIAL: La quinua se lava antes de consumir
> (eliminar saponinas) pero se almacena SIN LAVAR.
> El lavado antes de almacenar = re-humedecimiento
> que lleva la humedad a 40–50% → imposible de recuperar
> sin ciclo completo de secado.
>
> QUINUA RECIÉN COSECHADA (12–16% humedad):
> Extender en capa fina (2–3 cm)
> Solar directo: voltear cada hora
>   → 1–2 días en Sierra soleada → ≤ 12%
>   → Costa húmeda: Rocket 45°C × 2–3 horas
>
> QUINUA POST-LAVADO (para consumo inmediato, no almacenamiento):
> Lavar → secar en Rocket 50°C × 30–45 minutos → consumir ese día
> NO almacenar quinua lavada húmeda
>
> TEST: Un puñado de quinua seca suena como arena al caer.
>       Si cae en silencio (granos pegados) → aún húmedo
> ```

> [!tip] ✅ ARROZ CON CÁSCARA

> ```
> ARROZ RECIÉN COSECHADO (20–26% humedad):
> Extender en capa de 5–8 cm
> Solar: voltear cada 2 horas
>   → Sierra: 3–5 días → ≤ 13%
>   → Costa seca: 2–3 días
>   → Costa húmeda: combinación solar + Rocket 50°C × 4–6h
>
> TEMPERATURA MÁXIMA:
> 55°C para consumo / 45°C para semilla
> El calor excesivo en arroz produce "arroz yesoso" — zonas
> blancas opacas en el grano que se rompen al pilar → menor rendimiento
>
> TEST: El arroz seco correcto — la cáscara suena crujiente
>       al frotar entre los dedos y el grano interior
>       se siente duro (no se aplana con la uña)
> ```

---

## 3. Tabla Resumen de Parámetros

> | Grano | Humedad cosecha | Humedad objetivo | T° máx consumo | T° máx semilla | Días solar Sierra | Días solar Costa seca | Rocket (horas) |
> |-------|----------------|-----------------|----------------|----------------|------------------|----------------------|---------------|
> | Maíz | 22–28% | ≤ 13% | 55°C | 45°C | 3–5 | 2–3 | 4–6 h |
> | Fréjol | 16–22% | ≤ 13% | 40°C | 38°C | 1–3 | 1–2 | 2–4 h |
> | Quinua | 12–16% | ≤ 12% | 50°C | 42°C | 1–2 | 1 | 2–3 h |
> | Arroz c/cáscara | 20–26% | ≤ 13% | 55°C | 45°C | 3–5 | 2–3 | 4–6 h |
> | Maní c/cáscara | 35–45% | ≤ 9% | 45°C | 40°C | 5–8 | 3–5 | 6–10 h |
> | Cebada | 16–20% | ≤ 13% | 55°C | 45°C | 2–4 | 1–3 | 3–5 h |

> [!info] 🔗 REFERENCIAS CRUZADAS
> - **NPE-6.1.0** — Fundamentos de deshidratación: actividad de agua y umbrales
> - **PC-6.1-T3** — Tabla maestra de tiempos y temperaturas (incluye granos)
> - **NPE-6.1.8** — Secador Rocket: la infraestructura para trópico húmedo
> - **NTA-6.1.5** — Técnicas especiales para alta humedad
