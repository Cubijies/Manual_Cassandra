---
título: "PC-6.1-T3 — Técnicas de Secado por Convección de Aire (Sin Sol Directo)"
código: PC-6.1-T3
capítulo: 6
sección: 6.1
tipo: PC
subtipo: protocolo-técnica-transversal
estado: completo
versión: 1.0
fecha: 2026-06-04
región: Ecuador (Sierra / Costa / Amazonía) — énfasis en contextos sin sol directo
biomas:
  - sierra-andina
  - valles-interandinos
  - costa-húmeda
  - amazonía-baja
  - amazonía-alta
  - piedemonte-amazónico
  - estribaciones-occidentales
conecta_con:
  - NPE-6.1.0
  - NPE-6.1.8
  - PC-6.1-T1
  - PC-6.1-T2
  - PC-6.1-T4
  - NTA-6.1.5
  - NTA-6.0.3
  - PC-6.5
tags:
  - convección
  - secado-sin-sol
  - deshidratación
  - fogón
  - estufa-rocket
  - noche
  - lluvia
  - temperatura
  - doctrina-cassandra
---

# PC-6.1-T3 — Técnicas de Secado por Convección de Aire (Sin Sol Directo)

> [!abstract] 📋 ALCANCE DE ESTE PROTOCOLO
> El secado solar pasivo (PC-6.1-T1 y T2) depende de una variable incontrolable: el sol. En Ecuador, esa variable falla de manera predecible y frecuente: temporada lluviosa en Sierra y Costa (hasta 6 meses), nubosidad crónica en estribaciones y Amazonía, y la noche — que interrumpe cualquier proceso de 12+ horas. Este protocolo cubre todas las técnicas de secado que funcionan **sin sol directo**, usando únicamente convección de aire caliente generada por fuentes térmicas controladas: estufa Rocket, fogón, rescoldo, calor residual y corriente de aire nocturno en Sierra alta.
>
> La tabla maestra de tiempos y temperaturas está integrada al final de este documento como referencia operativa unificada para todas las técnicas del capítulo.

> [!quote] ⚖️ DOCTRINA CASSANDRA
> *"El sol es el aliado, no el método. Quien solo seca con sol, pierde la mitad de la cosecha en temporada de lluvia. Quien domina el calor de la llama, seca en cualquier condición."*

---

## 1. Fundamento Físico — Convección Como Motor del Secado

> [!note] 🔬 LA CIENCIA DETRÁS
>
> **Convección natural vs. forzada:** El secado solar pasivo combina radiación (fotones calentando la superficie) con convección natural (el aire caliente sube, el frío baja, creando circulación). El secado por convección de aire elimina la componente de radiación y potencia la convección como único motor.
>
> **Capacidad higroscópica del aire caliente:** La cantidad máxima de vapor de agua que el aire puede transportar (humedad de saturación) aumenta exponencialmente con la temperatura:
>
> | Temperatura del aire | Humedad máxima absoluta | Factor vs. 20°C |
> |---------------------|------------------------|-----------------|
> | 20°C | 17 g H₂O/m³ | ×1.0 |
> | 30°C | 30 g H₂O/m³ | ×1.8 |
> | 40°C | 51 g H₂O/m³ | ×3.0 |
> | 50°C | 83 g H₂O/m³ | ×4.9 |
> | 60°C | 130 g H₂O/m³ | ×7.6 |
> | 70°C | 198 g H₂O/m³ | ×11.6 |
>
> Esto significa que **aire a 60°C puede absorber casi 8 veces más humedad** que el aire ambiente a 20°C. Cada metro cúbico de aire caliente que pasa sobre el alimento y se evacúa lleva consigo esa humedad — este es el principio completo del secado por convección.
>
> **El flujo es tan importante como la temperatura:** Un aire caliente pero estancado se satura rápidamente y deja de absorber. El secado eficiente requiere renovación continua del aire: el vapor que sale del alimento debe ser reemplazado por aire fresco caliente capaz de absorber más.

```mermaid
flowchart LR
    A[Fuente de calor\nRocket / fogón / rescoldo] -->|calienta| B[Aire frío → aire caliente\nbaja HR relativa]
    B -->|fluye sobre| C[Alimento húmedo]
    C -->|transfiere vapor| D[Aire caliente saturado]
    D -->|se evacúa por vent| E[Exterior]
    E -->|entra aire fresco| B
    style C fill:#8B4513,color:#fff
    style A fill:#cc3300,color:#fff
    style D fill:#6699cc,color:#fff
```

---

## 2. Mapa de Técnicas — Cuándo Usar Cada Una

> [!info] 📐 ÁRBOL DE DECISIÓN DE TÉCNICA

```mermaid
flowchart TD
    A([NECESITO SECAR\nSIN SOL DIRECTO]) --> B{¿Tengo estufa\nRocket construida?}
    B -->|SÍ| C[NPE-6.1.8:\nSecador Rocket\nTécnica 1 de este doc]
    B -->|NO| D{¿Tengo fogón\no cocina a leña?}
    D -->|SÍ| E{¿Espacio sobre\nla cocina?}
    E -->|SÍ| F[Técnica 2:\nSecado sobre fogón\n/ cocina a leña]
    E -->|NO| G[Técnica 3:\nSecado lateral\nal fogón]
    D -->|NO| H{¿Estoy en Sierra\n> 2.500 msnm?}
    H -->|SÍ| I[Técnica 4:\nSecado nocturno\npor viento frío seco]
    H -->|NO| J{¿Tengo rescoldo\no brasa mantenida?}
    J -->|SÍ| K[Técnica 5:\nSecado en rescoldo\nbajo temperatura]
    J -->|NO| L[Técnica 6:\nSecado en corriente\nde aire interior]
```

> [!tip] 🗺️ TABLA DE SELECCIÓN RÁPIDA

> | Técnica | Fuente térmica | Temperatura lograda | Control | Capacidad | Región óptima |
> |---------|---------------|--------------------|---------|-----------|-|
> | **T1 — Rocket** | Estufa Rocket + cámara | 50–70°C estable | Alto | Alta (4–8 kg) | Todas |
> | **T2 — Sobre fogón** | Fogón abierto / cocina leña | 45–65°C variable | Medio | Media (1–3 kg) | Todas |
> | **T3 — Lateral fogón** | Calor radiante lateral | 35–50°C | Bajo | Baja (0.5–1 kg) | Todas |
> | **T4 — Viento nocturno** | Viento frío seco (sin calor) | Temperatura ambiente | Ninguno | Alta (tendedero) | Sierra >2.500m |
> | **T5 — Rescoldo** | Brasa mantenida cubierta | 40–60°C | Medio | Baja (0.3–0.8 kg) | Todas |
> | **T6 — Corriente interior** | Convección natural indoor | 25–35°C | Bajo | Media | Sierra seca |

---

## 3. Técnica 1 — Secador Rocket (Referencia)

> [!info] 🔗 REFERENCIA CRUZADA
> El secador con estufa Rocket fue desarrollado completamente en **NPE-6.1.8**. Esta sección resume los parámetros operativos clave para integrarlos en la tabla maestra de este documento.
>
> | Parámetro | Valor |
> |-----------|-------|
> | Temperatura óptima en cámara | 50–65°C |
> | Temperatura máxima | 75°C (riesgo de case hardening) |
> | Flujo de aire | Convección natural por diferencia de temperatura (ducto base → vent superior) |
> | Alimentación de combustible | Continua; ramas secas Ø < 5 cm |
> | Rotación de bandejas | Cada 3–4 horas |
> | Volteo de piezas | Cada 2–3 horas |
> | Ventaja principal | Temperatura estable, gran capacidad, apto para trópico húmedo |
> | Limitante | Requiere construcción previa (ver NPE-6.1.8) |

---

## 4. Técnica 2 — Secado Sobre Fogón o Cocina a Leña

> [!tip] ✅ PROTOCOLO — PARRILLA SOBRE FOGÓN

> **Principio:** El calor del fogón asciende por convección natural. Colocando una parrilla elevada sobre el fogón se crea una zona de calor estable a temperatura controlable por la altura.

```
CONFIGURACIÓN BÁSICA:

        [PARRILLA CON ALIMENTO]
        ═══════════════════════   ← altura 40–80 cm sobre llama
              ↑   ↑   ↑
           aire caliente
              ↑   ↑   ↑
        ═══════════════════════   ← altura de la llama / brasa
              🔥 FOGÓN 🔥

CONTROL DE TEMPERATURA POR ALTURA:
  30 cm sobre brasa: ~70–80°C → riesgo de cocción
  50 cm sobre brasa: ~55–65°C → zona óptima de secado
  70 cm sobre brasa: ~40–50°C → secado lento, seguro
  90 cm sobre brasa: ~30–40°C → muy lento; solo hierbas
```

> **Construcción de la parrilla de secado sobre fogón:**
>
> ```
> VERSIÓN ALFA (permanente):
> Marco metálico soldado con malla galvanizada
> Soportado por 4 varillas empotradas en pared
> o suspendido por cadena del techo
>
> VERSIÓN BETA (madera + malla):
> ┌───────────────────────────────┐
> │  Marco de madera dura 4×4 cm  │
> │  + malla metálica o varillas  │
> │  de caña atadas en paralelo   │
> │  Soportado en travesaños de   │
> │  la cocina o sobre piedras    │
> └───────────────────────────────┘
> Nota: la madera a 60 cm del fuego no se quema
> pero oscurece con el tiempo → normal
>
> VERSIÓN GAMMA (campo):
> Varas verdes gruesas (Ø 3–4 cm) cruzadas
> apoyadas en dos soportes laterales sobre el fogón
> Las varas verdes no se queman a esa distancia
> ```

> [!warning] ⚠️ PUNTOS CRÍTICOS DE ESTA TÉCNICA
>
> **Humo:** El fogón abierto produce humo que impregna el alimento. Esto puede ser deseable (efecto de ahumado suave, antimicrobiano adicional) o indeseable (sabor intenso, depósito de PAH en exceso). Para alimentos donde el sabor a humo es inaceptable (frutas dulces, hierbas), usar brasas sin llama activa o el secador Rocket.
>
> **Temperatura variable:** El fogón sube y baja con la alimentación de leña. Monitorear con termómetro o con el método manual (mano a la altura de la parrilla: 3–4 segundos tolerables = ~60°C; inmediatamente intolerable = >70°C).
>
> **Grasa que gotea:** Las carnes sobre el fogón gotean grasa. La grasa que cae sobre la brasa genera humo denso y flamazos → aumentar altura o poner una bandeja de recogida bajo la parrilla.
>
> **Combustible de doble función:** El fogón de cocina ya está encendido para otras preparaciones. El secado de alimentos aprovecha el calor residual sin costo adicional de combustible — integrar el secado con los momentos de cocción diaria (mañana y tarde).

> **PROTOCOLO OPERATIVO:**
> ```
> 1. Preparar el alimento (corte adecuado según tabla sección 8)
> 2. Colocar en parrilla SIN superposición (separación ≥ 1 cm)
> 3. Encender fogón hasta brasas estables (no llama alta)
> 4. Ajustar altura de parrilla al rango de temperatura objetivo
> 5. Voltear cada 1–2 horas (la cara inferior se seca más rápido)
> 6. Al dejar el fogón sin atención: retirar el alimento o
>    bajar la temperatura de la brasa (reduce a rescoldo)
> 7. Retomar al siguiente ciclo de cocción
> 8. NUNCA dejar alimento expuesto a fogón sin supervisión
>    por más de 2 horas continuas
> ```

---

## 5. Técnica 3 — Secado Lateral al Fogón (Calor Radiante)

> [!tip] ✅ PROTOCOLO — SECADO LATERAL

> **Principio:** El calor de un fogón irradia también horizontalmente. A distancia lateral de 30–60 cm del fuego, la temperatura es 35–50°C con muy poco humo — ideal para alimentos que no toleran humo y para secados nocturnos lentos.

```
VISTA SUPERIOR — ZONA DE CALOR LATERAL:

              FOGÓN
              🔥
         ←  ←  ←  ←
    ┌──────────────────┐  Zona lateral
    │ [BANDEJA LATERAL]│  35–50°C
    │   alimento en    │  Humo mínimo
    │   rejilla        │  Ventilación natural
    └──────────────────┘
    ← 30–60 cm del fuego →

SOPORTE:
Silla, cajón, travesaño a la altura correcta
o parrilla lateral fijada al costado del fogón

TEMPERATURA SEGÚN DISTANCIA:
  30 cm lateral: ~45–55°C
  45 cm lateral: ~38–45°C
  60 cm lateral: ~30–38°C
```

> **Aplicación óptima:** Hierbas aromáticas, flores medicinales, chiles enteros, rodajas de ajo, hongos — todos los que requieren temperatura baja y sin humo directo. También útil para la fase final de secado de frutas que ya completaron el 80% en sol.

> [!note] 🔬 CALOR RADIANTE VS. CONVECTIVO
> El calor lateral es principalmente **radiante** (transferencia por ondas infrarrojas) más que convectivo. La diferencia práctica: el calor radiante calienta la superficie del alimento más uniformemente pero no genera el flujo de aire que arrastra vapor. Para compensar: colocar el alimento en posición donde haya corriente de aire natural (ventana, chimenea que genere tiro) que complemente la remoción de vapor.

---

## 6. Técnica 4 — Secado Nocturno por Viento Frío Seco (Sierra Alta)

> [!tip] ✅ PROTOCOLO — SECADO NOCTURNO ANDINO

> **Principio:** En Sierra ecuatoriana a > 2.500 msnm, las noches son frías (2–8°C) y frecuentemente con viento seco. El aire frío tiene baja humedad absoluta (aunque la HR puede ser alta, la cantidad real de vapor es baja por la temperatura) y crea condiciones de **sublimación parcial**: el agua del alimento puede transferirse al aire incluso sin calor si el aire está en movimiento y subsaturado.

> [!note] 🔬 CIENCIA DEL SECADO EN FRÍO
> Este fenómeno es la base de la **liofilización andina ancestral** — el chuño. Las papas se exponen a las heladas nocturnas (< 0°C): el agua intracelular se congela y expande (rompiendo células), y al día siguiente el sol y el viento secan la masa congelada por sublimación (el hielo pasa directo a vapor sin pasar por líquido). El resultado es chuño — papa completamente deshidratada que dura años.
>
> En la versión sin helada (2–8°C con viento), el proceso es más lento pero sigue siendo efectivo para alimentos ya parcialmente secos durante el día.

> **APLICACIÓN PRÁCTICA:**
> ```
> USO 1 — Secado combinado día/noche:
> Día: secado solar activo (PC-6.1-T1 / T2)
> Noche: mantener alimento expuesto al viento frío seco
> → elimina re-humedecimiento nocturno si el aire es seco
> → acelera el proceso en 1–2 días vs. solo solar
>
> Condición: HR nocturna < 65% y viento > 10 km/h
> Verificar: si hay rocío al amanecer = HR alta = retirar
>
> USO 2 — Chuño (papas y otros tubérculos en helada):
> Exponer papas pequeñas (< 5 cm Ø) a temperatura < 0°C
> durante 3–5 noches consecutivas
> Pisar de día para eliminar agua de congelación
> Volver a exponer en la noche siguiente
> Proceso total: 7–14 días
> Resultado: papa completamente seca (aw < 0.60)
>
> USO 3 — Secado exclusivo nocturno de carnes en Sierra:
> Solo viable si T < 5°C (inhibición bacteriana significativa)
> y HR < 60%
> Requiere tendedero en zona de viento constante
> No usar en condiciones de helada con lluvia o neblina
> ```

> [!warning] ⚠️ CONDICIONES QUE INVALIDAN EL SECADO NOCTURNO
> - Presencia de neblina o garúa → HR 95–100% → el alimento absorbe humedad en lugar de perderla
> - Lluvia o llovizna → retirar inmediatamente
> - Viento < 5 km/h + T > 10°C → condiciones insuficientes; el proceso es marginalmente útil
> - Alimentos cárnicos no pre-salados: la temperatura de 5–12°C todavía permite crecimiento lento de *Listeria* — usar solo con carnes pre-saladas o ya en fase avanzada de secado

---

## 7. Técnica 5 — Secado en Rescoldo (Brasa Cubierta de Baja Temperatura)

> [!tip] ✅ PROTOCOLO — SECADO EN RESCOLDO

> **Principio:** El rescoldo (brasa cubierta de ceniza) mantiene temperatura estable de 40–60°C durante horas sin vigilancia constante. Ideal para secados nocturnos en fogón interior, o cuando no hay combustible para mantener llama continua.

```
CONFIGURACIÓN:

    CENIZA COMPACTADA (capa 3–5 cm)
    ═══════════════════════════════
         BRASA VIVA TAPADA
    ═══════════════════════════════

    SOBRE EL RESCOLDO: parrilla elevada 15–25 cm
    ┌────────────────────────────────┐
    │  [ALIMENTO EN REJILLA]         │
    │  Temperatura: 40–60°C          │
    │  Estable por 4–8 horas         │
    └────────────────────────────────┘

MANTENER EL RESCOLDO:
- Añadir leña gruesa (Ø 8–12 cm) antes de cubrir con ceniza
- La madera densa (guayacán, roble, algarrobo) mantiene brasa más tiempo
- Cubrir con ceniza seca (no húmeda) hasta que no haya llama
- Temperatura verificable: ceniza caliente pero no glowing
```

> **Aplicación óptima:** Secado nocturno de hierbas, ají, rodajas de fruta que ya completaron el 70–80% del secado diurno. El rescoldo completa el secado mientras se duerme, sin riesgo de incendio si está bien cubierto.

> [!warning] ⚠️ RIESGO DE TEMPERATURA EXCESIVA AL INICIO
> Inmediatamente después de cubrir la brasa con ceniza, la temperatura sobre la parrilla puede estar aún en 70–80°C por 30–45 minutos. Esperar o elevar más la parrilla en ese período inicial. Verificar con termómetro o método manual antes de dejar sin supervisión.

---

## 8. Técnica 6 — Secado por Corriente de Aire Interior

> [!tip] ✅ PROTOCOLO — SECADO EN CORRIENTE INTERIOR

> **Principio:** En condiciones donde no hay fuente térmica disponible pero el ambiente interior es más seco que el exterior (especialmente en Sierra en época seca), la corriente de aire natural dentro de un espacio techado puede completar el secado de alimentos ya parcialmente procesados.

```
CONFIGURACIÓN ÓPTIMA:

         VENTANA/ABERTURA 1
               ↓↓↓  (entrada de aire)
    ┌─────────────────────────────────┐
    │                                 │
    │   TENDEDERO INTERIOR            │
    │   [C]  [C]  [C]  [C]  [C]      │
    │   ↑    ↑    ↑    ↑    ↑         │
    │   corriente de aire →           │
    │                                 │
    └─────────────────────────────────┘
               ↑↑↑  (salida de aire)
         VENTANA/ABERTURA 2

CONDICIONES MÍNIMAS:
- HR interior < 65%
- Corriente de aire perceptible (no estancado)
- Temperatura interior > 20°C
- Alimento ya pre-secado al 50–60% (no carne cruda fresca)
```

> **Aplicación:** Fase final de secado de productos ya procesados. Granos y leguminosas que bajaron de campo al 15–18% de humedad y necesitan llegar al 12–13% para almacenamiento seguro. Charqui que ya completó el secado solar pero necesita una noche adicional de secado en corriente.

> [!note] 🔬 POR QUÉ EL INTERIOR PUEDE SER MÁS SECO QUE EL EXTERIOR
> En Sierra ecuatoriana, una casa de adobe o ladrillo con techo de zinc funciona como deshumidificador pasivo: las paredes absorben humedad del aire interior durante la noche (cuando la T baja y la HR sube) y la liberan durante el día (cuando la T sube y las paredes se calientan). El resultado es que el interior a mediodía puede tener HR 45–55% incluso si el exterior tiene 70%. Este efecto es mucho menor en casas de madera o caña.

---

## 9. Tabla Maestra de Tiempos y Temperaturas

> [!abstract] 📊 TABLA MAESTRA — REFERENCIA OPERATIVA UNIFICADA
> Esta tabla integra todos los métodos del Capítulo 6.1 (solar y convección) como referencia de campo. Usar junto con los tests de completitud (visual + táctil + peso) descritos en NPE-6.1.0.

> [!warning] ⚠️ ADVERTENCIA DE USO
> Los tiempos son **orientativos**. Varían según humedad relativa del ambiente, temperatura real de la fuente, grosor exacto de los cortes y contenido inicial de humedad del alimento. El **test de pérdida de peso ≥ 65%** (carnes/pescados) o **≥ 70%** (frutas y vegetales) es el único criterio definitivo de seguridad.

### 9.1 Carnes y Proteínas Animales

> | Alimento | Presentación | Grosor | T° óptima | Solar directo | Rocket / Fogón | Rescoldo | aw objetivo | Señal de listo |
> |----------|-------------|--------|-----------|--------------|----------------|----------|-------------|----------------|
> | Res (lomo, pulpa) | Tiras contra fibra | 0.5–0.8 cm | 60–65°C | 3–5 días | 6–10 h | 10–16 h | < 0.75 | Rígida, marrón uniforme, no deja huella húmeda |
> | Res (lomo, pulpa) | Láminas a favor fibra | 0.8–1.0 cm | 60–65°C | 4–6 días | 8–12 h | 14–20 h | < 0.75 | Quebradiza, opaca hasta el centro |
> | Cerdo (lomo, pierna) | Tiras sin grasa | 0.5–0.8 cm | 60–65°C | 3–5 días | 6–10 h | 10–16 h | < 0.75 | Igual que res; vigilar grasa residual |
> | Cuy (canal) | Mariposa completo | ~1.5 cm | 55–60°C | 3–5 días sierra | 10–14 h | 16–24 h | < 0.75 | Rígido, articulaciones sin flexibilidad |
> | Oveja / borrego | Tiras | 0.5–1.0 cm | 60–65°C | 3–5 días | 7–12 h | 12–18 h | < 0.75 | Igual que res |
> | Pollo / aves | Filetes delgados | 0.5 cm | 65–70°C | 2–3 días | 5–8 h | 8–14 h | < 0.75 | Blanco-beige uniforme, fibroso |
> | Venado / caza mayor | Tiras | 0.5–0.8 cm | 60–65°C | 3–4 días | 6–9 h | 10–14 h | < 0.75 | Igual que res; carne muy magra |

### 9.2 Pescados y Mariscos

> | Alimento | Presentación | Grosor | T° óptima | Solar directo | Rocket / Fogón | Rescoldo | aw objetivo | Señal de listo |
> |----------|-------------|--------|-----------|--------------|----------------|----------|-------------|----------------|
> | Tilapia / cachama | Filete sin espina | 1.0–1.5 cm | 55–65°C | 3–5 días | 8–12 h | 14–20 h | < 0.75 | Blanco-amarillo opaco, rígido |
> | Tilapia / cachama | Entero mariposa | 2–3 cm (Ø cuerpo) | 55–60°C | 4–6 días | 10–16 h | 18–28 h | < 0.75 | Rígido al doblar, escamas secas |
> | Pescado pequeño (sardina, bocachico) | Entero | 1.5–2.5 cm | 55–60°C | 3–5 días | 8–14 h | 14–22 h | < 0.75 | Rígido, ojos opacos completamente secos |
> | Camarón | Entero pelado | 1–2 cm | 55–60°C | 2–3 días | 5–8 h | 8–12 h | < 0.75 | Rosado-naranja duro, encogido |
> | Cangrejo / jaiba | Carne separada | 0.5–1.0 cm | 55–60°C | 2–3 días | 5–7 h | 8–12 h | < 0.75 | Blanco, fibroso, crujiente |

### 9.3 Frutas Tropicales y Andinas

> | Alimento | Presentación | Grosor | T° óptima | Solar directo | Rocket / Fogón | Rescoldo | aw objetivo | Señal de listo |
> |----------|-------------|--------|-----------|--------------|----------------|----------|-------------|----------------|
> | Plátano verde | Rodajas transversales | 0.3–0.5 cm | 55–60°C | 3–5 días | 4–7 h | 7–12 h | < 0.60 | Crujiente, blanco-beige, quiebra limpio |
> | Plátano verde | Tiras longitudinales | 0.5–0.8 cm | 55–60°C | 4–6 días | 5–8 h | 9–14 h | < 0.60 | Rígido, no dobla sin romper |
> | Plátano maduro | Tiras o rodajas | 0.5–1.0 cm | 50–55°C | 4–7 días | 5–8 h | 9–15 h | < 0.65 | Coriáceo, pegajoso-seco, sin humedad visible |
> | Mango (maduro 80%) | Láminas | 0.5–0.8 cm | 55–60°C | 3–5 días | 5–8 h | 9–14 h | < 0.65 | Traslucidez resuelta, coriáceo |
> | Papaya | Cubos o tiras | 1.0–1.5 cm | 55–60°C | 4–6 días | 6–10 h | 10–16 h | < 0.65 | Firme, naranja intenso, sin zonas blandas |
> | Piña | Rodajas o cubos | 0.8–1.2 cm | 55–60°C | 3–5 días | 5–9 h | 9–15 h | < 0.65 | Amarillo-dorado, coriáceo |
> | Guayaba | Mitades o rodajas | 1.0–1.5 cm | 55–60°C | 3–5 días | 5–8 h | 9–14 h | < 0.65 | Rosa-beige, semillas visibles secas |
> | Maracuyá / pulpa | Láminas de pulpa | 0.3–0.5 cm | 50–55°C | 3–4 días | 4–6 h | 7–11 h | < 0.65 | Lámina traslúcida-seca, cuero |
> | Coco rallado | Capas finas | 0.3–0.5 cm | 50–55°C | 1–2 días | 2–4 h | 4–7 h | < 0.65 | Suelto, no apelmazado, blanco |
> | Chontaduro | Rodajas | 1.0–1.5 cm | 55–60°C | 4–7 días | 8–14 h | 14–22 h | < 0.70 | Naranja-café, duro, sin zonas blandas |
> | Arazá | Mitades | 1.5–2.0 cm | 50–55°C | 4–6 días | 6–10 h | 10–16 h | < 0.65 | Amarillo-beige, sin translucidez |
> | Naranjilla | Mitades | 1.0–1.5 cm | 50–55°C | 4–6 días | 6–10 h | 10–16 h | < 0.65 | Verde-amarillo, semillas secas |
> | Tomate de árbol | Mitades | 1.0–1.5 cm | 55–60°C | 4–6 días | 6–9 h | 10–15 h | < 0.65 | Rojizo, pulpa densa sin líquido |

### 9.4 Vegetales, Raíces y Tubérculos

> | Alimento | Presentación | Grosor | T° óptima | Solar directo | Rocket / Fogón | Rescoldo | aw objetivo | Señal de listo |
> |----------|-------------|--------|-----------|--------------|----------------|----------|-------------|----------------|
> | Papa | Rodajas | 0.3–0.5 cm | 55–60°C | 2–4 días | 4–6 h | 7–11 h | < 0.60 | Crujiente, beige-blanco, quiebra sin doblar |
> | Papa | Cubos | 1.0–1.5 cm | 55–60°C | 3–5 días | 6–10 h | 10–16 h | < 0.60 | Duros, sin zona blanda al presionar |
> | Yuca | Rodajas finas | 0.3–0.5 cm | 55–60°C | 2–4 días | 4–7 h | 7–12 h | < 0.60 | Blanco-translúcido seco, crujiente |
> | Yuca | Tiras (para fariña) | 0.5–1.0 cm | 55–65°C | 3–5 días | 5–9 h | 9–15 h | < 0.60 | Rígido, no cede al presionar |
> | Camote / batata | Rodajas | 0.5 cm | 55–60°C | 2–4 días | 4–7 h | 7–12 h | < 0.60 | Naranja-amarillo, crujiente |
> | Zanahoria | Rodajas | 0.3–0.5 cm | 55–60°C | 2–3 días | 3–5 h | 6–9 h | < 0.60 | Naranja intenso, crujiente |
> | Cebolla | Aros o medias lunas | 0.3–0.5 cm | 50–55°C | 2–3 días | 3–5 h | 6–9 h | < 0.60 | Translúcido-beige, crujiente |
> | Pimiento / ají dulce | Tiras | 0.3–0.5 cm | 50–55°C | 2–4 días | 3–6 h | 6–10 h | < 0.60 | Rojo-naranja intenso, coriáceo |
> | Ají picante entero | Entero | 1–2 cm Ø | 50–55°C | 4–7 días | 6–10 h | 10–16 h | < 0.60 | Arrugado, rígido, sin zona blanda |
> | Tomate | Mitades o rodajas | 0.8–1.0 cm | 55–60°C | 3–5 días | 5–8 h | 9–14 h | < 0.65 | Rojizo intenso, sin líquido |
> | Remolacha | Rodajas | 0.3–0.5 cm | 55–60°C | 2–4 días | 4–6 h | 7–11 h | < 0.60 | Rojo oscuro intenso, crujiente |
> | Col / repollo | Tiras finas | 0.3–0.5 cm | 50–55°C | 2–3 días | 2–4 h | 5–8 h | < 0.60 | Verde-amarillo seco, friable |

### 9.5 Hierbas, Especias y Productos de Valor

> | Alimento | Presentación | T° óptima | Solar directo | Fogón lateral / rescoldo | Corriente interior | aw objetivo | Señal de listo |
> |----------|-------------|-----------|--------------|--------------------------|-------------------|-------------|----------------|
> | Hierbas de hoja (cilantro, perejil, albahaca) | Ramas enteras | 35–40°C | 1–2 días | 1–2 h lateral | 2–4 días | < 0.60 | Crujiente, se pulveriza al tocar |
> | Hierbas duras (orégano, tomillo, romero) | Ramas enteras | 35–40°C | 1–3 días | 2–3 h lateral | 3–5 días | < 0.60 | Hojas se desprenden al pasar el dedo |
> | Ajo | Dientes pelados enteros | 45–55°C | 3–5 días | 4–7 h | 5–8 días | < 0.60 | Blanco-beige, durísimo |
> | Ajo | Rodajas finas | 45–55°C | 2–3 días | 2–4 h | 3–5 días | < 0.60 | Traslúcido-beige, crujiente |
> | Cacao en grano (post-fermentado) | Grano entero | 50–55°C | 5–8 días | 8–12 h | N/A | < 0.65 | Cáscara seca, cotiledon duro al morder |
> | Café pergamino | Grano con pergamino | 45–50°C | 7–14 días | 10–16 h | N/A | < 0.11 (11%) | Duro, el pergamino suena al agitar |
> | Hongos silvestres | Enteros o en mitades | 45–55°C | 2–3 días | 3–6 h | 3–5 días | < 0.60 | Duros, encogidos, sin humedad |
> | Polen de abeja | Gránulos | 35–38°C | 1–2 días (sombra) | 1–2 h lateral muy lejos | 2–3 días | < 0.60 | Gránulos sueltos, duros |
> | Mortiño / uvilla | Enteros | 55–60°C | 4–6 días | 6–10 h | N/A | < 0.65 | Arrugados, oscuros, sin zona blanda |

### 9.6 Granos y Leguminosas (Secado Post-Cosecha)

> [!info] 📝 NOTA SOBRE GRANOS
> El secado de granos post-cosecha busca bajar la humedad de campo (~20–25%) al umbral de almacenamiento seguro (≤ 13%). Las temperaturas deben ser más bajas para no dañar el embrión (especialmente en granos destinados a semilla — ver PC-5.1).

> | Alimento | Humedad inicial | T° máxima (semilla) | T° máxima (consumo) | Método | Tiempo | Humedad objetivo |
> |----------|----------------|--------------------|--------------------|--------|--------|-----------------|
> | Maíz en grano | 20–25% | 40°C | 55°C | Tendedero + solar o Rocket 50°C | 2–5 días | ≤ 13% |
> | Fréjol / poroto | 18–22% | 35°C | 50°C | Solar tendedero o Rocket 45°C | 2–4 días | ≤ 13% |
> | Arveja / lenteja | 18–22% | 35°C | 50°C | Solar tendedero o Rocket 45°C | 2–4 días | ≤ 13% |
> | Quinua (post-lavado) | 40–50% | 40°C | 55°C | Rocket 50°C | 4–8 h | ≤ 13% |
> | Arroz con cáscara | 20–25% | 40°C | 55°C | Solar o Rocket 50°C | 3–6 días | ≤ 13% |
> | Maní / cacahuete | 35–45% | 35°C | 45°C | Solar sombra o Rocket 42°C | 3–7 días | ≤ 9% |
> | Soya | 18–22% | 40°C | 50°C | Solar o Rocket 45°C | 2–4 días | ≤ 13% |

---

## 10. Señales de Falla y Correcciones

> [!danger] 🚨 DIAGNÓSTICO DE PROBLEMAS EN PROCESO

```mermaid
flowchart TD
    A([PROBLEMA DETECTADO]) --> B{¿Moho visible\nen el alimento?}
    B -->|SÍ| C[DESECHAR TODO EL LOTE\nNo recuperable\nver NTA-6.0.2]
    B -->|NO| D{¿Superficie seca\npero interior húmedo\nal cortar?}
    D -->|SÍ| E[CASE HARDENING:\nReducir T° a 45–50°C\nVoltear cada 1 h\nAumentar flujo de aire]
    D -->|NO| F{¿Secado muy lento,\nmás del doble del tiempo?}
    F -->|SÍ| G{¿Causa?}
    G -->|HR ambiente alta| H[Aumentar T° de la fuente\no cambiar a técnica\nde mayor temperatura]
    G -->|Piezas muy gruesas| I[Rebanar más delgado\nlas piezas no terminadas]
    G -->|Piezas superpuestas| J[Separar todas las piezas\ncon espacio mínimo 1 cm]
    F -->|NO| K{¿Color inusual:\noscurecimiento excesivo?}
    K -->|SÍ| L[T° demasiado alta:\nReducir a 55°C\no alejar de fuente]
    K -->|NO| M[PROCESO CORRECTO\nContinuar y re-evaluar\nen 2 horas]
```

> | Problema | Causa probable | Corrección |
> |----------|---------------|-----------|
> | Moho en < 24h de inicio | Carga microbiana inicial alta (triage fallido) o T° < 40°C | Desechar; revisar triage; aumentar temperatura |
> | Superficie negra / quemada | T° > 80°C | Reducir calor; alejar la parrilla; reducir combustible |
> | Secado irregular (partes secas, partes húmedas) | Piezas de grosor desigual o superposición | Cortar uniformemente; separar piezas |
> | Olor a rancio en carnes | Grasa no retirada + oxidación por calor | Retirar exceso de grasa antes de secar; consumir ese lote rápidamente |
> | Textura gomosa en frutas | T° demasiado alta al inicio (caramelización superficial) | Reducir a 50°C en primeras 2 h; luego subir |
> | Polvo blanco superficial en carnes | Sal cristalizada (eflorescencia) → NORMAL | No es defecto; señal de buena extracción de sal por secado |
> | Grietas profundas en tubérculos | Secado demasiado rápido (T° alta + HR muy baja) | Reducir temperatura o humedecer levemente el aire en cámara |

---

## 11. Integración con el Proceso Nocturno

> [!tip] 💡 PROTOCOLO DE CICLO COMPLETO DÍA/NOCHE

> El secado eficiente en Ecuador no es un proceso de un solo turno — es un ciclo que usa el día y la noche de manera diferente:

```
CICLO ÓPTIMO DE 48 HORAS (Sierra, época seca):

DÍA 1:
06:00 → Cargar alimento en secador solar (PC-6.1-T1/T2)
         o encender Rocket si hay nubosidad
18:00 → El alimento ha perdido 40–55% de su peso
         Evaluación: ¿está en fase de secado activo?

NOCHE 1 (Sierra > 2.500 m, HR < 65%):
18:00 → Mantener en tendedero o cámara con vent abierto
         Técnica 4 (viento nocturno) o Técnica 6 (corriente)
         o Técnica 5 (rescoldo) si hay brasa disponible
06:00 → El alimento ha perdido 15–20% adicional

DÍA 2:
06:00 → Retomar con solar o Rocket
12:00 → Test de completitud
         Si aprueba → enfriar y almacenar
         Si no → continuar hasta las 18:00

CICLO ÓPTIMO EN AMAZONÍA (Rocket indispensable):
08:00 → Encender Rocket; cargar cámara
16:00 → Verificar pérdida de peso (40–50%)
         Voltear y continuar o apagar y retomar
22:00 → Segunda sesión con rescoldo mantenido
         (evita re-humedecimiento nocturno)
06:00 → Verificar; en muchos casos se completa
         el secado en 20–22 horas de ciclo total
```

---

## 12. Resumen Ejecutivo

> [!abstract] 📋 REGLAS DE ORO — SECADO POR CONVECCIÓN

> 1. **El flujo de aire es tan crítico como la temperatura** — aire caliente estancado no seca; renueva el aire constantemente
>
> 2. **Zona de temperatura óptima para la mayoría de alimentos: 55–65°C** — por debajo es lento y peligroso (moho); por encima genera case hardening o cocción
>
> 3. **El test de peso es el único criterio definitivo** — todo lo demás (visual, táctil, tiempo) son orientativos; la balanza es el instrumento de seguridad
>
> 4. **En Amazonía y Costa húmeda: la estufa Rocket no es opcional** — es la única técnica que puede llevar el alimento a aw segura de manera confiable sin electricidad
>
> 5. **Leña húmeda invalida todo el proceso** — el vapor que genera re-humedece el alimento dentro de la cámara; la leña debe estar seca al punto de quebrarse
>
> 6. **El ciclo día/noche multiplica la eficiencia** — usar la noche con rescoldo o viento frío reduce el tiempo total en 30–40%

> [!info] 🔗 REFERENCIAS CRUZADAS
> - **NPE-6.1.0** — Fundamentos de deshidratación: aw, umbrales, principios
> - **NPE-6.1.8** — Construcción de secador con estufa Rocket (desarrollo completo)
> - **PC-6.1-T1 / T2** — Secado solar pasivo y secadores solares directos
> - **PC-6.1-T4** — Empaquetado y almacenamiento a largo plazo
> - **NTA-6.1.5** — Parámetros microbiológicos del proceso de secado
> - **NTA-6.0.3** — Botulismo: riesgos del secado incompleto en conservas herméticas
> - **PC-6.9** — Almacenamiento de granos: umbrales de humedad seguros
