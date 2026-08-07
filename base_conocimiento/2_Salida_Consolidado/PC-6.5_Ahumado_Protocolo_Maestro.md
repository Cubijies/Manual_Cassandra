---
título: "PC-6.5 — Ahumado: Protocolo Maestro"
código: PC-6.5
capítulo: 6
sección: 6.5
tipo: PC
subtipo: protocolo-maestro
estado: completo
versión: 1.0
fecha: 2026-06-04
región: Ecuador (Sierra / Costa / Amazonía)
biomas: todos
conecta_con:
  - NTA-6.0.2
  - NTA-6.0.3
  - NPE-6.5.1
  - NPE-6.5.2
  - NPE-6.5.3
  - NTA-6.5.4
  - PC-6.2
  - NPE-6.2.1
  - NPE-6.1.8
tags:
  - ahumado
  - conservación
  - humo
  - carnes
  - pescado
  - tocino
  - doctrina-cassandra
---

# PC-6.5 — Ahumado: Protocolo Maestro

> [!abstract] 📋 ALCANCE DE ESTE PROTOCOLO MAESTRO
> El ahumado es una de las técnicas de conservación más antiguas y más multifuncionales: actúa simultáneamente como barrera química (fenoles antimicrobianos), barrera física (costra superficial que reduce la permeabilidad al vapor), reductor de aw (el calor extrae humedad) y marcador organoléptico (sabor y color característicos). En Ecuador, el ahumado tiene tradición en la sierra (cuy ahumado, carnes de Semana Santa) y la costa (pescado ahumado artesanal). Este maestro establece los fundamentos, los tipos de ahumado, el equipamiento y el árbol de decisión. Los protocolos detallados por alimento están en NPE-6.5.1 a NPE-6.5.3.

> [!quote] ⚖️ DOCTRINA CASSANDRA
> *"El humo no es sabor — es química. Los fenoles que deposita son los mismos compuestos que hacen inviable la vida bacteriana en la superficie del alimento. El sabor es el subproducto. La conservación es el propósito."*

---

## 1. Fundamento Científico del Ahumado

> [!note] 🔬 LA CIENCIA DETRÁS

> **Mecanismo de conservación del ahumado — cuatro vías simultáneas:**

> **1 — Acción antimicrobiana del humo (fenoles):**
> Los fenoles del humo (guayacol, siringol, 4-metilguayacol) penetran la superficie del alimento y se unen a las proteínas bacterianas → desnaturalización de enzimas de membrana → muerte celular. La penetración es superficial (1–3 mm) — el ahumado protege la superficie, no el interior.

> **2 — Reducción de aw por calor:**
> El calor del proceso de ahumado extrae humedad del alimento, reduciendo la aw superficial a < 0.85 en la mayoría de casos. En ahumado caliente prolongado, la aw interna también baja significativamente.

> **3 — Acción de los ácidos orgánicos:**
> El humo contiene ácido acético, fórmico y propiónico que bajan el pH superficial del alimento → barrera antimicrobiana adicional específica contra hongos.

> **4 — Efecto físico de la costra:**
> La deposición de partículas del humo + la desnaturalización proteica superficial por el calor forman una "pellícula" semipermeable → reduce la tasa de intercambio de vapor de agua con el ambiente → protección parcial contra re-humedecimiento en almacenamiento.

> [!warning] ⚠️ LO QUE EL AHUMADO NO HACE
> - **No destruye esporas** de *C. botulinum* — el curado previo con sal/nitrito es obligatorio para carnes ahumadas grandes (ver NTA-6.0.3)
> - **No penetra más de 3–5 mm** — el centro de piezas gruesas no tiene protección química del humo
> - **No reemplaza la reducción de aw** — el ahumado superficial solo no garantiza estabilidad microbiológica interna
> - **No elimina toxinas preexistentes** — si la carne ya tenía deterioro, el ahumado no lo corrige

---

## 2. Tipos de Ahumado

> [!info] 📊 CLASIFICACIÓN POR TEMPERATURA

> | Tipo | T° en la cámara | T° interna del alimento | Efecto principal | Vida útil |
> |------|----------------|------------------------|-----------------|-----------|
> | **Ahumado en frío** | 15–30°C | No alcanza 40°C | Solo fenoles superficiales; no reduce aw significativamente | Días (requiere curado intenso previo) |
> | **Ahumado tibio** | 30–50°C | 40–55°C | Fenoles + algo de deshidratación | 1–3 semanas |
> | **Ahumado caliente** | 60–80°C | 65–75°C | Fenoles + deshidratación + pasteurización | 2–8 semanas |
> | **Ahumado-secado** | 55–70°C prolongado | aw < 0.80 | Conservación de largo plazo | 2–6 meses |

> **En Ecuador tropical (Costa y Amazonía):**
> El ahumado en frío sin curado previo intenso es **insuficiente y peligroso** — la temperatura de 15–30°C está en el rango de crecimiento óptimo de *C. botulinum*. Solo el ahumado caliente (> 60°C interno) garantiza seguridad microbiológica en estas regiones.

---

## 3. Arquitectura de la Cadena Segura de Ahumado

> [!danger] 🚨 SECUENCIA OBLIGATORIA — NO SALTEAR PASOS

```mermaid
flowchart TD
    A([CARNE O PESCADO FRESCO]) --> B[TRIAGE NTA-6.0.2\nSolo materia prima VERDE]
    B --> C{Tipo de producto}
    C -->|Carne terrestrepieza > 3 cm| D[CURADO PREVIO OBLIGATORIO\nPC-6.2 + NTA-6.2.1\nSal + nitrito 48–72 h mínimo]
    C -->|Pescado filete < 2 cm| E[SALAZÓN SECA MÍNIMA\n80–100 g sal/kg\n2–4 horas]
    C -->|Tocino / panceta| F[CURADO COMPLETO\nNPE-6.5.2\n5–7 días]
    D --> G[SECADO SUPERFICIAL\n1–2 horas al aire\nhasta pellícula seca visible\n"pellicle"]
    E --> G
    F --> G
    G --> H[AHUMADO\nNPE-6.5.1 / 6.5.2 / 6.5.3\nsegún tipo de producto]
    H --> I[VERIFICACIÓN\nT° interna ≥ 65°C\nColor y textura correctos]
    I --> J[ENFRIAMIENTO\nCompleto a T° ambiente]
    J --> K[ALMACENAMIENTO\nPC-6.1-T4 principios\nLugar fresco y oscuro]
```

---

## 4. La Pellícula — El Paso que Más se Omite

> [!note] 🔬 POR QUÉ ES CRÍTICA LA PELLÍCULA
> La "pellícula" (pellicula en inglés técnico) es una capa proteica semiseca que se forma en la superficie del alimento curado cuando se deja al aire 1–4 horas antes de ahumar. Es el paso más ignorado y uno de los más importantes:
>
> 1. **Ancla el humo:** El humo se adhiere mucho mejor a una superficie ligeramente pegajosa y seca que a una superficie húmeda o seca en exceso. La pellícula es exactamente esa superficie.
> 2. **Uniformidad del color:** Sin pellícula, el humo se deposita irregularmente → manchas y zonas sin protección.
> 3. **Barrera adicional:** La capa proteica desnaturalizada superficialmente actúa como barrera física antes incluso de que el humo sea aplicado.
>
> **Cómo formar la pellícula:**
> ```
> Después del curado y antes del ahumado:
> Enjuagar brevemente la superficie (elimina exceso de sal)
> Colgar o colocar el alimento en zona con circulación de aire
> Temperatura: < 20°C ideal (Sierra: al aire libre; Costa: ventilador o abanico)
> Tiempo: 1–2 horas para filetes de pescado
>         2–4 horas para carnes de 2–5 cm
>         4–8 horas para piezas > 5 cm
>
> SEÑAL DE PELLÍCULA FORMADA:
> La superficie está seca al tacto pero no reseca
> Tiene aspecto ligeramente brillante y pegajoso (como carne de carnicería fresca que secó)
> Al tocar con el dedo, no deja huella húmeda pero el dedo se "pega" levemente
> ```

---

## 5. Equipamiento por Nivel de Degradación

> [!tip] 🛠️ TRES NIVELES DE AHUMADOR

> **Nivel Alfa — Ahumador de barril metálico:**
> ```
>         CHIMENEA / TAPA CON VENTILACIÓN
>         ┌──────────────────────────┐
>         │  PARRILLA SUPERIOR       │ ← alimento
>         │  ─────────────────────   │
>         │  PARRILLA MEDIA          │ ← alimento
>         │  ─────────────────────   │
>         │  ESPACIO DE HUMO         │
>         │                          │
>         ├──────────────────────────┤ ← separador con perforaciones
>         │  CHAROLA DE MADERA/CHIPS │ ← fuente de humo
>         │  QUEMADOR / BRASA        │ ← fuente de calor
>         └──────────────────────────┘
>         Barril de 200 L modificado o caja metálica
>         Control de T°: abrir/cerrar la tapa y ventilaciones
> ```

> **Nivel Beta — Ahumador de madera / cajón:**
> ```
>    TECHO CON HUECO DE ESCAPE DE HUMO
>    ┌────────────────────────────────┐
>    │  VARAS O MALLA PARA ALIMENTO  │
>    │  ────────────────────────────  │
>    │  VARAS O MALLA PARA ALIMENTO  │
>    │                                │
>    │                                │
>    ├────────────────────────────────┤
>    │  CHAROLA DE CHIPS DE MADERA   │
>    └────────────┬───────────────────┘
>                 │
>          ABERTURA DE ENTRADA
>          (para ajustar calor y humo)
>    Paredes: madera, adobe, caña guadúa, lámina de zinc
> ```

> **Nivel Gamma — Ahumado en fogón cubierto:**
> ```
>    Fogón en hoyo en el suelo (30 cm prof.)
>    Colocar madera para ahumar sobre las brasas
>    Cubrir con ramas verdes y hojas (trampa de humo)
>    Colgar el alimento sobre el hoyo
>    Cubrir todo con lona o cuero
>
>    Control: muy limitado — solo para ahumado de emergencia
>    Temperatura difícil de controlar
>    Resultado: variable pero funcional
> ```

---

## 6. Tabla de Decisión — Qué Protocolo Usar

> | Producto | Grosor | Curado previo | Método ahumado | NPE |
> |----------|--------|--------------|----------------|-----|
> | Carne en tiras (charqui ahumado) | 0.5–1 cm | Salazón 2–4 h | Caliente 65°C 4–6 h | NPE-6.5.1 |
> | Pieza entera de res/cerdo | 3–8 cm | Curado completo 48–72 h | Caliente 70°C 6–12 h | NPE-6.5.1 |
> | Tocino / panceta | 3–5 cm | Curado 5–7 días (NPE-6.5.2) | Caliente-frío combinado | NPE-6.5.2 |
> | Embutido (chorizo, longaniza) | 3–4 cm Ø | Curado 24–48 h | Caliente 70°C 3–5 h | NPE-6.5.1 |
> | Pescado filete | 1–2 cm | Salazón seca 2–4 h | Caliente 65°C 3–6 h | NPE-6.5.3 |
> | Pescado entero pequeño | 2–4 cm | Salazón seca 4–8 h | Caliente 65°C 4–8 h | NPE-6.5.3 |
> | Cuy entero | ~2 cm (mariposa) | Salazón 4–6 h | Caliente 70°C 4–6 h | NPE-6.5.1 |

> [!info] 🔗 REFERENCIAS CRUZADAS
> - **NTA-6.5.4** — Maderas para ahumado en Ecuador: cuál usar según región y producto
> - **NTA-6.0.3** — Botulismo: curado obligatorio antes del ahumado en piezas gruesas
> - **PC-6.2 + NTA-6.2.1** — Salazón y curado: el paso previo al ahumado
> - **NPE-6.5.1** — Ahumado de carnes terrestres
> - **NPE-6.5.2** — Tocino y panceta ahumada
> - **NPE-6.5.3** — Ahumado de pescado y mariscos
