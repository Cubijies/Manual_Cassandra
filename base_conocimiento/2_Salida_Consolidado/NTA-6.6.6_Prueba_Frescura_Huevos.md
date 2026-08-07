---
título: "NTA-6.6.6 — Prueba de Frescura de Huevos"
código: NTA-6.6.6
capítulo: 6
sección: 6.6
tipo: NTA
subtipo: evaluación-frescura
estado: completo
versión: 1.0
fecha: 2026-06-04
conecta_con: [PC-6.6, NTA-6.0.2, NPE-6.6.1, NPE-6.6.2, NPE-6.6.3, NPE-6.6.4, NPE-6.6.5]
tags: [huevos, frescura, triage, flotación, candling, evaluación, doctrina-cassandra]
---

# NTA-6.6.6 — Prueba de Frescura de Huevos

> [!abstract] 📋 ALCANCE
> Esta NTA establece el protocolo completo de evaluación de frescura de huevos — el paso previo obligatorio a cualquier técnica de conservación de la sección 6.6. Un huevo deteriorado que entra al proceso de conservación no se recupera; solo contamina el lote y desperdicia recursos. El triage de huevos es una competencia crítica en cualquier contexto de producción avícola o de colección de huevos de campo.

---

## 1. Fundamento — La Cámara de Aire Como Reloj Biológico

> [!note] 🔬 LA CIENCIA DETRÁS
> Todo huevo tiene una **cámara de aire** en el extremo ancho, entre la membrana interna y la cáscara. Esta cámara crece progresivamente a medida que:
> 1. El CO₂ interno escapa por los poros → el contenido se contrae
> 2. El vapor de agua escapa → pérdida de masa
> 3. Las bacterias consumen el contenido → producen gases que expanden la cámara
>
> La **densidad del huevo** disminuye a medida que la cámara de aire crece. El test de flotación mide exactamente esa densidad: un huevo muy fresco es más denso que el agua salada → hunde; un huevo viejo con cámara grande → flota.
>
> **Temperatura y velocidad de envejecimiento:**
> - A 35°C (Amazonía): la cámara de aire crece al doble de velocidad que a 20°C
> - Un huevo "verde" a 14°C puede ser "ámbar" en el mismo día si se lleva a 32°C

---

## 2. Test de Flotación — El Test Principal

> [!tip] ✅ PROTOCOLO COMPLETO

> ```
> MATERIALES:
> Recipiente: suficiente para sumergir el huevo completamente
> Agua: 1 litro
> Sal: 60 g (agua al 6% — aumenta densidad → más discriminatorio que agua sola)
>
> INTERPRETACIÓN:
>
>    VISTA LATERAL DEL RECIPIENTE CON AGUA SALADA:
>
>    ┌──────────────────────────────────────────────────┐
>    │ SUPERFICIE DEL AGUA                              │
>    │ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─    │
>    │                                                  │
>    │       🥚 (flota = viejo)                         │
>    │                                                  │
>    │          🥚 (vertical = ámbar)                   │
>    │            |                                     │
>    │                                                  │
>    │    🥚  (45°= semi-fresco)                        │
>    │     \                                            │
>    │                                                  │
>    │   🥚 (horizontal en fondo = muy fresco)          │
>    └──────────────────────────────────────────────────┘
>
> INTERPRETACIÓN:
> ─────────────────────────────────────────────────────────
> POSICIÓN              CÁMARA AIRE   FRESCURA  DECISIÓN
> ─────────────────────────────────────────────────────────
> Horizontal en fondo   < 3 mm        < 3 días   VERDE ✅
> Ángulo 15–30° fondo   3–6 mm        3–7 días   VERDE ✅
> Ángulo 45° fondo      6–12 mm       7–14 días  VERDE ✅
> Vertical (punta abaj) 12–20 mm      14–21 días ÁMBAR ⚠️
> Flota verticalmente   20–30 mm      > 21 días  ÁMBAR → consumo hoy
> Flota horizontal sup  > 30 mm       > 30 días  ROJO 🚫
> ─────────────────────────────────────────────────────────
>
> DECISIÓN POR NIVEL:
> VERDE:  apto para cualquier técnica de conservación
> ÁMBAR:  consumo inmediato O técnica de pidan (tolera ámbar)
> ROJO:   desechar — no abrir en interior cerrado (olor extremo)
> ```

---

## 3. Tests Complementarios

> [!tip] 🔍 TEST DE CANDLING (Trasluminación)

> ```
> Técnica: sostener el huevo frente a una fuente de luz intensa
> (linterna, vela, sol directo) en habitación oscura
>
> INTERPRETAR:
> Cámara de aire pequeña + clara translúcida homogénea:
>    → FRESCO ✅
>
> Cámara de aire grande + sombra de yema visible y centrada:
>    → SEMI-FRESCO ⚠️
>
> Yema descentrada / flotante / manchas oscuras en clara:
>    → DETERIORO — ROJO 🚫
>
> Opacidad total / manchas negras:
>    → PODRIDO — no abrir en interiores 🚫
> ```

> [!tip] 🫧 TEST DE SONIDO

> ```
> Sacudir el huevo suavemente cerca del oído.
>
> Sin movimiento interno perceptible → FRESCO ✅
> Leve movimiento líquido → SEMI-FRESCO ⚠️
> Movimiento acuoso pronunciado → VIEJO ⚠️/🚫
> Sonido hueco o burbujeo → GAS INTERNO → ROJO 🚫
>
> FUNDAMENTO: la clara fresca tiene consistencia gel
> (lisozima intacta + proteínas hidratadas) → no se mueve.
> Con el tiempo la clara se licua → movimiento audible.
> ```

> [!tip] 👁️ TEST VISUAL POST-APERTURA

> ```
> Si hay duda después de los tests anteriores → abrir en exterior:
>
> Clara turbia o acuosa → consumir inmediatamente, no conservar
> Clara con manchas rojizas (sangre) → no es deterioro;
>    es microhemorragia en la formación → comestible, no conservar
> Clara con manchas verdes o negras → CONTAMINACIÓN FÚNGICA 🚫
> Yema que se rompe al contacto → huevo muy viejo; no conservar
> Olor: neutro/suave ✅ / sulfurado leve ⚠️ / putrefacto 🚫
> ```

---

## 4. Tabla Resumen de Decisión

> | Test | Resultado | Clasificación | Acción |
> |------|-----------|--------------|--------|
> | Flotación horizontal fondo | VERDE | Conservar (cualquier técnica) |
> | Flotación 45° fondo | VERDE | Conservar |
> | Flotación vertical fondo | ÁMBAR | Consumir o pidan |
> | Flota superficie | ROJO | Desechar |
> | Candling: cámara pequeña + clara homogénea | VERDE | Conservar |
> | Candling: yema descentrada + manchas | ROJO | Desechar |
> | Sonido: sin movimiento | VERDE | Conservar |
> | Sonido: burbujeo | ROJO | Desechar |
> | Apertura: olor neutro + clara limpia | VERDE | Consumir |
> | Apertura: olor sulfurado intenso | ROJO | Desechar al exterior |

> [!info] 🔗 REFERENCIAS CRUZADAS
> - **NTA-6.0.2** — Triage general de materias primas: el mismo principio sistematizado
> - **PC-6.6** — Protocolo maestro de conservación de huevos
> - Todos los NPE-6.6.x hacen referencia a esta NTA como lectura previa
