---
título: "PC-A.1 — Auxiliares Transversales: Marco de la Sección 6.A"
código: PC-A.1
capítulo: 6
sección: 6.A
tipo: PC
subtipo: protocolo-maestro-auxiliar
estado: completo
versión: 1.0
fecha: 2026-06-04
región: Ecuador (Sierra / Costa / Amazonía)
biomas: todos
conecta_con:
  - PC-A.2
  - NPE-A.2.1
  - NPE-A.2.2
  - NPE-A.2.3
  - NPE-A.2.4
  - NTA-A.2.5
  - PC-A.3
  - NPE-A.3.1
  - NPE-A.3.2
  - NPE-A.3.3
  - NPE-A.3.4
  - NTA-A.3.5
  - NTA-6.0.3
  - PC-6.2
  - PC-6.3
  - PC-6.4
tags:
  - auxiliares
  - sal
  - jabón
  - lejía
  - ceniza
  - insumos-críticos
  - doctrina-cassandra
---

# PC-A.1 — Auxiliares Transversales: Marco de la Sección 6.A

> [!abstract] 📋 PROPÓSITO DE ESTA SECCIÓN
> La Sección 6.A documenta los **insumos auxiliares críticos** del Capítulo 6 — aquellos que no son el alimento a conservar sino los **agentes que hacen posible la conservación**: la sal y el jabón/lejía de ceniza. Sin sal no hay salazón, curado, fermentación controlada ni conserva segura. Sin jabón o lejía no hay higiene del proceso, y sin higiene del proceso no hay conserva segura. Son los insumos que el sistema entero da por supuesto pero que, en un escenario de colapso de suministros, deben producirse localmente.

> [!quote] ⚖️ DOCTRINA CASSANDRA
> *"La sal y el jabón no son insumos — son infraestructura. Quien los produce localmente tiene conservación. Quien los importa, depende."*

---

## 1. Los Dos Pilares Auxiliares

> [!danger] 🔴 PRIORIDAD CRÍTICA — ORDEN DE URGENCIA

> | Insumo | Función | Sin él... | Prioridad |
> |--------|---------|-----------|-----------|
> | **Sal (NaCl)** | Curado, fermentación, conservación, sabor | La mayoría de técnicas del Cap. 6 son ineficaces o imposibles | 🔴 CRÍTICA |
> | **Jabón / Lejía** | Higiene de recipientes, utensilios, superficies y manos | Contaminación cruzada; conservas fallidas; enfermedad | 🔴 CRÍTICA |

---

## 2. Dependencias de la Sal en el Capítulo 6

> [!warning] ⚠️ MAPA DE DEPENDENCIA — SAL

> ```
> SAL (NaCl) es insumo directo de:
>
> PC-6.2  Salazón y Curado     → 40–150 g/kg de carne
> NTA-6.2.1 Sales de Curado    → componente base del Prague Powder
> PC-6.3  Fermentación Láctica → 15–50 g/kg vegetal (selector ecológico)
> NTA-6.3.6 Control Velocidad  → 30–50 g/L en fermentados tropicales
> PC-6.4  Encurtidos           → salmuera 2–6%
> PC-6.5  Ahumado              → curado previo con sal obligatorio
> NPE-6.6.1 Cal+Sal (huevos)   → variante reforzada
> NPE-6.6.3 Huevos Salados     → 250–350 g/L
> PC-6.9  Granos               → tratamiento repelente de insectos (sal + ceniza)
> NTA-6.1.5 Alta Humedad       → pre-salado intensificado 120–150 g/kg
>
> SAL es insumo indirecto de:
> PC-6.1  Secado               → pre-salado de carnes y pescados
> PC-6.6  Huevos               → varias técnicas
> PC-6.9  Almacenamiento       → barro + sal en silos (NTA-6.9.7)
> ```

---

## 3. Dependencias del Jabón / Lejía en el Capítulo 6

> [!warning] ⚠️ MAPA DE DEPENDENCIA — JABÓN Y LEJÍA

> ```
> JABÓN / LEJÍA es insumo de higiene en:
>
> TODOS LOS PROCESOS del Capítulo 6:
> → Lavado de recipientes de fermentación
> → Esterilización de tarros de conserva
> → Limpieza de tablas de corte, cuchillos, manos
> → Desinfección post-uso de ahumaderos y secadores
>
> LEJÍA DE CENIZA tiene además uso directo como:
> → NPE-A.3.x: Jabón artesanal con grasa animal
> → NPE-6.6.5: Huevo centenario (cal + ceniza)
> → NTA-6.9.7: Revoque interior de silos y trojas
> → PC-A.2: Proceso de obtención de sal por evaporación
>            (los recipientes se limpian con lejía)
> ```

---

## 4. Árbol de Decisión — Cuándo Producir vs. Cuándo Conservar

```mermaid
flowchart TD
    A([INVENTARIO DE INSUMOS]) --> B{SAL disponible?}
    B -->|> 3 meses de reserva| C[Mantener stock\nPrioridad: producir más]
    B -->|1–3 meses de reserva| D[ACTIVAR producción local\nPC-A.2 inmediatamente]
    B -->|< 1 mes o cero| E[EMERGENCIA\nPC-A.2 URGENTE\nRacionar sal inmediatamente]
    C --> F{JABÓN disponible?}
    D --> F
    E --> F
    F -->|> 3 meses| G[Mantener stock\nPrioridad: producir más]
    F -->|< 3 meses o cero| H[ACTIVAR producción\nPC-A.3 + NPE-A.3.1]
    G --> I([SISTEMA AUXILIAR\nESTABILIZADO])
    H --> I
```

---

## 5. Reservas Mínimas Cassandra

> [!abstract] 📋 STOCK MÍNIMO RECOMENDADO POR PERSONA

> | Insumo | Reserva mínima | Reserva óptima | Fuente de reposición |
> |--------|---------------|----------------|---------------------|
> | Sal (NaCl) | 5 kg / persona / año | 10 kg / persona / año | PC-A.2 (producción local) |
> | Jabón sólido | 2 kg / persona / año | 4 kg / persona / año | PC-A.3 (producción local) |
> | Lejía de ceniza | Producción continua | Stock semanal | NPE-A.3.1 (ceniza + agua) |

> [!info] 🔗 REFERENCIAS CRUZADAS
> - **PC-A.2** — Obtención de sal: protocolo maestro
> - **NPE-A.2.1 a A.2.4** — Fuentes y métodos de sal
> - **NTA-A.2.5** — Purificación y almacenamiento de sal
> - **PC-A.3** — Jabón con lejía de ceniza: protocolo maestro
> - **NPE-A.3.1 a A.3.4** — Métodos de jabón y lejía
> - **NTA-A.3.5** — Nota técnica de saponificación
