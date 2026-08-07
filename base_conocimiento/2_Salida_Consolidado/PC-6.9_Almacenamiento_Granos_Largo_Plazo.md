---
título: "PC-6.9 — Almacenamiento de Granos a Largo Plazo"
código: PC-6.9
capítulo: 6
sección: 6.9
tipo: PC
subtipo: protocolo-maestro
estado: completo
versión: 1.0
fecha: 2026-06-04
región: Ecuador (Sierra / Costa / Amazonía)
biomas: todos
conecta_con:
  - NPE-6.9.1
  - NPE-6.9.2
  - NPE-6.9.3
  - NPE-6.9.4
  - NPE-6.9.5
  - NTA-6.9.6
  - NTA-6.9.7
  - NPE-6.1.0
  - PC-6.1-T4
  - PC-8.1
  - PC-10.0
tags:
  - granos
  - almacenamiento
  - largo-plazo
  - silos
  - humedadmaíz
  - fréjol
  - quinua
  - arroz
  - doctrina-cassandra
---

# PC-6.9 — Almacenamiento de Granos a Largo Plazo

> [!abstract] 📋 ALCANCE DE ESTE PROTOCOLO MAESTRO
> Los granos secos son la base calórica de cualquier reserva de largo plazo: maíz, fréjol, quinua, arroz, arveja, cebada. Correctamente almacenados, pueden durar 2–10 años. Incorrectamente almacenados, se pierden en semanas. Esta sección cubre la infraestructura física de almacenamiento (silos, trojas, bidones), el control de humedad pre-almacenamiento, el control de plagas de almacén y las plantas repelentes. Las condiciones bioquímicas y nutricionales de los granos almacenados conectan con PC-10.0 NPE-10.0.8 ya desarrollado.
>
> **Nota de complementariedad:** PC-10.0 NPE-10.0.8 cubre la bioquímica del almacenamiento (aw, actividad enzimática, rancidez de aceites en grano). Esta sección 6.9 cubre la **infraestructura y el control de plagas** — son complementarios sin duplicación.

> [!quote] ⚖️ DOCTRINA CASSANDRA
> *"El grano almacenado es tiempo comprado. Cada kg de maíz bien guardado es una semana de calorías ganada. El que almacena granos almacena soberanía."*

---

## 1. Los Tres Enemigos del Grano Almacenado

> [!note] 🔬 LA CIENCIA DETRÁS

> **Enemigo 1 — Humedad:**
> El grano tiene humedad de equilibrio con el ambiente (isoterma de sorción, igual que los alimentos deshidratados — ver NPE-6.1.0). Por encima del 13–14% de humedad del grano, el metabolismo respiratorio se activa → calor → más humedad → ciclo de deterioro. Por encima del 15–18%, los hongos de almacén (*Aspergillus flavus*, *A. parasiticus*) producen aflatoxinas. La humedad es el enemigo N°1 porque habilita todos los demás.

> **Enemigo 2 — Insectos de almacén:**
> Los gorgojos (*Sitophilus zeamais* en maíz, *Callosobruchus maculatus* en fréjol/arveja, *Rhyzopertha dominica* en trigo/cebada) tienen ciclos de vida completos dentro del grano almacenado: el adulto deposita huevos dentro del grano → la larva se desarrolla comiendo el endospermo → emerge como adulto → reproduce. Una infestación inicial de 5 gorgojos/kg puede llegar a 3.000/kg en 3 meses a 28°C.

> **Enemigo 3 — Hongos productores de micotoxinas:**
> *Aspergillus flavus* (aflatoxinas B1, B2, G1, G2) y *Fusarium* (fumonisinas) son los más peligrosos en Ecuador. Las aflatoxinas son carcinógenas hepáticas y termoestables — no se destruyen con la cocción. El maní, el maíz y el arroz son los cultivos ecuatorianos de mayor riesgo.

> **Tabla de humedad crítica por grano:**
>
> | Grano | Humedad campo (cosecha) | Humedad máxima almacenamiento seguro | Humedad para semilla |
> |-------|------------------------|-------------------------------------|---------------------|
> | Maíz | 20–30% | ≤ 13% | ≤ 12% |
> | Fréjol / poroto | 16–22% | ≤ 13% | ≤ 12% |
> | Quinua | 12–16% | ≤ 12% | ≤ 11% |
> | Arroz c/cáscara | 20–26% | ≤ 13% | ≤ 12% |
> | Cebada | 16–20% | ≤ 13% | ≤ 12% |
> | Maní c/cáscara | 35–45% | ≤ 9% | ≤ 8% |
> | Lenteja / arveja | 16–22% | ≤ 13% | ≤ 12% |

---

## 2. Árbol de Decisión — Sistema de Almacenamiento

```mermaid
flowchart TD
    A([GRANO COSECHADO]) --> B[SECADO PRE-ALMACENAMIENTO\nNPE-6.9.4]
    B --> C{Humedad\n≤ 13%?}
    C -->|NO| B
    C -->|SÍ| D[CONTROL DE PLAGAS\nNPE-6.9.3 + NTA-6.9.6]
    D --> E{Volumen\na almacenar}
    E -->|< 50 kg| F[NPE-6.9.5\nBidones y PICS\nhermético]
    E -->|50–500 kg| G{Infraestructura\ndisponible}
    E -->|> 500 kg| H[NPE-6.9.1\nSilo subterráneo\no NPE-6.9.2\nSilo mampostería]
    G -->|Solo recipientes| F
    G -->|Espacio de construcción| I{Clima}
    I -->|Sierra / Costa seca| J[NTA-6.9.7\nTroja andina]
    I -->|Costa húmeda / Amazonía| H
    F --> K([STOCK CONSOLIDADO])
    H --> K
    J --> K
```

---

## 3. Principios Universales del Almacenamiento de Granos

> [!danger] 🚨 REGLAS QUE APLICAN A TODA INFRAESTRUCTURA

> 1. **Secado obligatorio antes de almacenar** — el grano que entra húmedo deteriora el lote completo (ver NPE-6.9.4)
> 2. **Inspección de plagas pre-almacenamiento** — 50 granos al azar; si hay > 1 perforado por gorrión → tratar antes de almacenar (NPE-6.9.3)
> 3. **Separación por especie** — nunca mezclar diferentes granos en el mismo silo; las plagas de una especie se transfieren a otras
> 4. **Sistema PEPS** — primero en entrar, primero en salir (ver PC-6.1-T4)
> 5. **Inspección mensual** — extractar muestra del fondo del silo; verificar humedad, insectos y olor
> 6. **Aislamiento del suelo** — ningún recipiente ni saco directamente sobre suelo húmedo
> 7. **Aireación sin re-humedecimiento** — ventilar el almacén en horas secas (mediodía en Sierra), nunca en horas de mayor HR (amanecer, lluvia)

> [!info] 🔗 REFERENCIAS CRUZADAS — TÉCNICAS DETALLADAS
> - **NPE-6.9.1** — Silos subterráneos
> - **NPE-6.9.2** — Silos de adobe y ferrocemento
> - **NPE-6.9.3** — Control de gorgojos sin químicos
> - **NPE-6.9.4** — Secado óptimo pre-almacenamiento
> - **NPE-6.9.5** — Almacenamiento hermético PICS y bidones
> - **NTA-6.9.6** — Plantas repelentes de insectos
> - **NTA-6.9.7** — Trojas y almacenes andinos
> - **PC-10.0 NPE-10.0.8** — Bioquímica del almacenamiento (complementario)
> - **PC-8.1** — Gestión integrada de plagas
