---
título: "NTAG-6.1 — Guía Antológica: Deshidratación y Secado"
código: NTAG-6.1
capítulo: 6
sección: 6.1
tipo: NTAG
subtipo: guía-antológica-cierre
estado: completo
versión: 1.0
fecha: 2026-06-04
región: Ecuador (Sierra / Costa / Amazonía)
biomas: todos
conecta_con:
  - NPE-6.1.0
  - NPE-6.1.1
  - NPE-6.1.2
  - NPE-6.1.3
  - NPE-6.1.4
  - NPE-6.1.5
  - NPE-6.1.6
  - NPE-6.1.7
  - NPE-6.1.8
  - NPE-6.1.9
  - NPE-6.1.10
  - NPE-6.1.11
  - NPE-6.1.12
  - NPE-6.1.13
  - NPE-6.1.14
  - NPE-6.1.15
  - PC-6.1-T1
  - PC-6.1-T2
  - PC-6.1-T3
  - PC-6.1-T4
  - NTA-6.1.5
tags:
  - deshidratación
  - secado
  - guía-antológica
  - resumen
  - referencia-rápida
  - doctrina-cassandra
---

# NTAG-6.1 — Guía Antológica: Deshidratación y Secado

> [!abstract] 📋 PROPÓSITO DE LA NTAG
> Este documento es la **llave de entrada** a la Sección 6.1. Sintetiza la arquitectura completa del conocimiento de deshidratación en una referencia navegable: los principios unificadores, el mapa de documentos, los parámetros críticos de campo y las decisiones de primer nivel que un operador debe tomar antes de ejecutar cualquier protocolo de la sección. Una NTAG no repite la información de los NPE y NTA — los organiza y conecta.

---

## 1. El Principio Unificador de la Sección 6.1

> [!note] 🔬 CONCEPTO CENTRAL
> **Todo el proceso de deshidratación se reduce a una sola variable: la actividad de agua (aw).** La meta es bajar la aw del alimento por debajo del umbral de crecimiento de los patógenos que lo destruirían. Los métodos (solar, Rocket, convección, osmótico) son diferentes caminos al mismo destino. El criterio de éxito es siempre el mismo: aw < 0.75 para carnes y pescados, aw < 0.65 para frutas y vegetales.

```mermaid
mindmap
  root((DESHIDRATACIÓN\nSección 6.1))
    Fundamentos
      NPE-6.1.0\nPrincipios aw y umbrales
    Alimentos específicos
      NPE-6.1.1 Frutas tropicales
      NPE-6.1.2 Frutas andinas
      NPE-6.1.3 Vegetales hoja
      NPE-6.1.4 Raíces y tubérculos
      NPE-6.1.5 Leguminosas
      NPE-6.1.6 Carnes terrestres
      NPE-6.1.7 Hierbas aromáticas
      NPE-6.1.8 Secador Rocket
      NPE-6.1.9 Pescado
      NPE-6.1.10 Mariscos
      NPE-6.1.11 Hongos
      NPE-6.1.12 Flores comestibles
      NPE-6.1.13 Polen y miel
      NPE-6.1.14 Cuero de fruta
      NPE-6.1.15 Polvos y harinas
    Infraestructura y técnica
      PC-6.1-T1 Secado solar pasivo
      PC-6.1-T2 Secadores solares
      PC-6.1-T3 Convección sin sol
      PC-6.1-T4 Empaquetado largo plazo
    Técnica especial
      NTA-6.1.5 Alta humedad
```

---

## 2. Árbol de Decisión de Primer Nivel

> [!tip] 🧭 NAVEGACIÓN RÁPIDA — DÓNDE IR SEGÚN EL PROBLEMA

> ```
> ¿Qué necesito?
> │
> ├── ENTENDER la física del secado antes de empezar
> │   └── NPE-6.1.0 (fundamentos de aw, isotermas, Q₁₀)
> │
> ├── SECAR UN ALIMENTO ESPECÍFICO
> │   ├── Frutas tropicales (mango, piña, papaya, plátano) → NPE-6.1.1
> │   ├── Frutas andinas (uvilla, mora, babaco, tomate árbol) → NPE-6.1.2
> │   ├── Vegetales de hoja → NPE-6.1.3
> │   ├── Raíces y tubérculos (yuca, papa, zanahoria) → NPE-6.1.4
> │   ├── Leguminosas (fréjol, arveja, lenteja) → NPE-6.1.5
> │   ├── Carnes terrestres (res, cerdo, cuy) → NPE-6.1.6
> │   ├── Hierbas aromáticas → NPE-6.1.7
> │   ├── Pescado (tilapia, trucha, cachama) → NPE-6.1.9
> │   ├── Mariscos → NPE-6.1.10
> │   ├── Hongos silvestres → NPE-6.1.11
> │   ├── Flores comestibles → NPE-6.1.12
> │   ├── Cuero de fruta (fruit leather) → NPE-6.1.14
> │   └── Polvos y harinas deshidratadas → NPE-6.1.15
> │
> ├── CONSTRUIR INFRAESTRUCTURA de secado
> │   ├── Secado solar pasivo (tendedero, bandeja) → PC-6.1-T1
> │   ├── Secadores solares (caja, túnel) → PC-6.1-T2
> │   ├── Técnicas sin sol (fogón, rescoldo, viento) → PC-6.1-T3
> │   └── Estufa Rocket integrada a cámara → NPE-6.1.8
> │
> ├── TIEMPOS Y TEMPERATURAS (referencia rápida)
> │   └── PC-6.1-T3 sección 9 (tabla maestra unificada)
> │
> ├── PROBLEMA: Estoy en trópico húmedo y el secado falla
> │   └── NTA-6.1.5 (pre-salado, escaldado, acidificación, ciclos)
> │
> └── EMPAQUETAR y ALMACENAR lo que ya sequé
>     └── PC-6.1-T4 (enfriamiento, acondicionamiento, envases, PEPS)
> ```

---

## 3. Parámetros Críticos de Campo — Resumen Ejecutivo

> [!abstract] 📋 LOS NÚMEROS QUE NO SE PUEDEN OLVIDAR

> | Parámetro | Carnes / Pescado | Frutas / Vegetales | Granos |
> |-----------|-----------------|-------------------|--------|
> | aw objetivo | < 0.75 | < 0.65 | < 0.70 |
> | Pérdida de peso mínima | ≥ 65% | ≥ 70% | ≥ 35% (campo→almacén) |
> | Temperatura óptima | 60–65°C | 55–60°C | 45–55°C |
> | Temperatura máxima (semilla) | N/A | N/A | 40–45°C |
> | Temperatura máxima absoluta | 75°C | 70°C | 55°C (consumo) |
> | Tiempo solar Sierra | 3–6 días | 2–5 días | 2–5 días |
> | Tiempo Rocket 60°C | 6–12 h | 4–8 h | 4–6 h |
> | Señal de listo | Rígida, no huella húmeda | Coriáceo / crujiente | Duro, quiebra limpio |

---

## 4. Los Cinco Errores Más Costosos de la Sección

> [!danger] 🚨 ERRORES QUE DESTRUYEN LOTES COMPLETOS

> **Error 1 — Case hardening:** Temperatura inicial > 70°C → costra impermeable → humedad interior atrapada → moho interno. **Solución:** máximo 60°C en las primeras 2 horas.

> **Error 2 — Almacenar sin test de peso:** El alimento parece seco por fuera pero tiene aw > 0.85 internamente. En Costa/Amazonía este error es la causa más frecuente de pérdida de conservas. **Solución:** balanza + test de 65% de pérdida obligatorio.

> **Error 3 — Empaquetar caliente:** La condensación interna re-humedece el producto en 24 horas. **Solución:** enfriamiento completo a temperatura ambiente antes de sellar.

> **Error 4 — Grasa no retirada en carnes:** La grasa enrancia incluso a aw < 0.70. **Solución:** retirar toda grasa visible > 2 mm antes de secar.

> **Error 5 — Leña húmeda en Rocket:** Genera vapor que re-humedece el alimento dentro de la cámara. **Solución:** leña seca almacenada bajo techo, que se quiebre al doblar.

---

## 5. Cadena de Valor de la Sección 6.1

```mermaid
timeline
    title Flujo temporal del proceso de deshidratación
    section Antes del proceso
        Triage NTA-6.0.2 : Solo materia prima VERDE
        Pretratamiento PC-6.0-T1 : Lavado, corte, pre-salado, escaldado
    section Durante el proceso
        Secado activo NPE-6.1.x : Solar / Rocket / Convección
        Monitoreo NTA-6.1.5 : pH, humedad, insectos, temperatura
    section Después del proceso
        Test de completitud PC-6.1-T3 : Visual + táctil + peso
        Acondicionamiento PC-6.1-T4 : 5–7 días sin sellar
        Empaquetado PC-6.1-T4 : Hermético + absorbente + etiqueta
    section Almacenamiento
        Stock consolidado PC-6.1-T4 : PEPS + inspección quincenal
```

---

## 6. Rendimientos de Referencia — Ecuador

> [!info] 📊 TABLA DE RENDIMIENTO POR ALIMENTO (100 g fresco → g seco)

> | Alimento | Rendimiento | Equivalencia proteica/calórica |
> |----------|------------|-------------------------------|
> | Carne de res | 25–30 g | 1 kg charqui ≈ 3.5–4 kg carne fresca |
> | Pescado tilapia | 22–28 g | 1 kg pescado seco ≈ 4 kg fresco |
> | Plátano verde | 20–25 g | 1 kg chips ≈ 4–5 kg plátano |
> | Mango maduro | 20–28 g | 1 kg mango seco ≈ 4 kg fresco |
> | Papa en rodajas | 18–22 g | 1 kg papa seca ≈ 5 kg fresca |
> | Yuca en tiras | 20–25 g | 1 kg yuca seca ≈ 4–5 kg fresca |
> | Hierbas de hoja | 8–12 g | 1 kg hierba seca ≈ 8–10 kg fresca |
> | Hongos silvestres | 10–15 g | 1 kg hongo seco ≈ 7–9 kg fresco |

> [!info] 🔗 ÍNDICE COMPLETO DE LA SECCIÓN 6.1
> NPE-6.1.0 · NPE-6.1.1 · NPE-6.1.2 · NPE-6.1.3 · NPE-6.1.4 · NPE-6.1.5 · NPE-6.1.6 · **NPE-6.1.7** · **NPE-6.1.8** · NPE-6.1.9 · NPE-6.1.10 · NPE-6.1.11 · NPE-6.1.12 · NPE-6.1.13 · NPE-6.1.14 · NPE-6.1.15 · PC-6.1-T1 · PC-6.1-T2 · **PC-6.1-T3** · **PC-6.1-T4** · **NTA-6.1.5**
> *(en negrita: elaborados en esta sesión)*
