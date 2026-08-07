---
título: "NPE-7.5.5 — Faenado de Porcinos: Proceso Completo"
código: NPE-7.5.5
capítulo: 7
sección: 7.5
tipo: NPE
subtipo: faenado-porcino-maestro
estado: completo
versión: 1.0
fecha: 2026-06-04
región: Ecuador (Sierra / Costa / Amazonía)
biomas: todos
conecta_con:
  - PC-7.5
  - NPE-7.5.5a
  - NPE-7.5.5b
  - NPE-7.5.5c
  - NPE-7.5.5d
  - NPE-7.5.7
  - NTA-7.7.1
  - NTA-7.8.5
tags:
  - porcino
  - cerdo
  - faenado
  - proceso-completo
  - Ecuador
  - chanchada
  - doctrina-cassandra
---

# NPE-7.5.5 — Faenado de Porcinos: Proceso Completo

> [!abstract] 📋 ALCANCE
> Este documento es el protocolo de visión general del faenado porcino — el equivalente al PC-7.5 pero específico para el cerdo. El faenado de cerdo difiere significativamente del bovino en dos aspectos clave: (1) el cerdo **no se desuella** — se retira el pelo por escaldado y raspado, preservando la piel como parte del producto; (2) el cerdo es mucho más pequeño (50–150 kg) permitiendo el trabajo con menos infraestructura. En Ecuador, la "chanchada" es una práctica comunitaria arraigada, especialmente en Sierra, con conocimiento técnico intergeneracional valioso que este protocolo sistematiza.

> [!quote] ⚖️ DOCTRINA CASSANDRA
> *"Un cerdo bien faenado en Sierra puede alimentar a 10 personas durante 3 meses: la carne en salazón y ahumado, el tocino para cocinar, las tripas para embutidos, la grasa para manteca, los huesos para caldos. El cerdo no tiene desperdicio — solo tiene partes que aún no se han procesado."*

---

## 1. Diferencias Clave Cerdo vs. Bovino

> | Aspecto | Bovino | Porcino |
> |---------|--------|---------|
> | Peso típico en Ecuador | 200–500 kg | 50–150 kg |
> | Piel | Se retira (cuero) | Se mantiene (el chicharrón, la panceta con piel) |
> | Pelo | Se retira con el cuero | Se elimina por escaldado + raspado |
> | Izado | Obligatorio (peso > 200 kg) | Opcional (cerdo pequeño: se puede trabajar en el suelo) |
> | Tiempo total de faenado | 3–6 horas | 1.5–3 horas |
> | Personas necesarias | 3–5 | 2–3 |
> | Infraestructura | Alta (izado, sierra) | Media (escaldado, cuchillos) |
> | Temperatura óptima | 10–15°C | 10–15°C (pero más tolerante al calor) |

---

## 2. Secuencia Completa del Faenado Porcino

```mermaid
flowchart TD
    A([CERDO VIVO\nAyuno 8–12 h]) --> B[INSPECCIÓN ANTEMORTEM\nNTA-7.7.1]
    B --> C[INSENSIBILIZACIÓN\nNPE-7.5.5a]
    C --> D[DESANGRADO\nCorte esternal\nNPE-7.5.5a]
    D --> E[ESCALDADO\n68–72°C × 3–6 min\nNPE-7.5.5b]
    E --> F[DEPILADO Y RASPADO\nNPE-7.5.5b]
    F --> G[CHAMUSCADO\noptional\nNPE-7.5.5b]
    G --> H[IZADO O POSICIÓN DE TRABAJO]
    H --> I[EVISCERACIÓN\nNPE-7.5.5c]
    I --> J[INSPECCIÓN POST-MORTEM\nNTA-7.7.2 + NTA-7.7.3]
    J --> K[DIVISIÓN DE LA CANAL\nNPE-7.5.5d]
    K --> L{DESTINO DE LA CANAL}
    L -->|Consumo próximo| M[Despiece inmediato\nNPE-7.5.7]
    L -->|Conservación| N[Salazón PC-6.2\nAhumado PC-6.5\nEmbutidos NPE-7.5.14+]
    L -->|Distribución| O[Cuartos para venta\no trueque comunitario]
```

---

## 3. Tiempos Operativos — Planificación del Día de Faena

> ```
> HORARIO ÓPTIMO PARA SIERRA (temperatura < 20°C todo el día):
>
> 04:00: Preparar el área de faena (agua, fuego para el escaldado)
> 05:00: Llevar el cerdo al área → inspección ante-mortem
> 05:30: Insensibilización y sacrificio
> 05:35: Desangrado (5–8 minutos)
> 05:45: Escaldado (el agua debe estar a temperatura desde antes)
> 06:00: Depilado y raspado (20–30 minutos)
> 06:30: Izado o posición de trabajo
> 06:45: Evisceración (30–45 minutos)
> 07:30: Inspección y limpieza de la canal
> 08:00: División de la canal (30 minutos)
> 08:30: Inicio del despiece o distribución de cuartos
> 09:00–12:00: Procesamiento de vísceras, sangre, grasa
>
> HORARIO PARA TRÓPICO (temperatura sube después de las 08:00):
> Adelantar todo 2 horas:
> 02:00: Preparar agua para escaldado
> 03:00: Sacrificio
> 03:30: Escaldado → depilado
> 04:30: Evisceración
> 05:30: Division y inicio de procesamiento
> → Todo completado antes de que el calor acelere el deterioro
> ```

---

## 4. Rendimiento del Cerdo Ecuatoriano

> | Fracción | % del peso vivo | Cerdo 80 kg |
> |----------|----------------|------------|
> | Canal caliente (con piel, sin vísceras) | 72–76% | 57–61 kg |
> | Carne magra | 40–45% | 32–36 kg |
> | Grasa (tocino, manteca) | 15–20% | 12–16 kg |
> | Huesos | 8–10% | 6–8 kg |
> | Piel (integrada en la canal) | 5–7% | 4–6 kg |
> | Vísceras rojas | 3–4% | 2.4–3.2 kg |
> | Vísceras blancas (tripas) | 2–3% | 1.6–2.4 kg |
> | Cabeza | 6–8% | 4.8–6.4 kg |
> | Sangre | 3–4% | 2.4–3.2 kg |
> | Patas | 2–3% | 1.6–2.4 kg |
> | **TOTAL APROVECHABLE** | **~88–92%** | **~70–74 kg** |

> [!info] 🔗 REFERENCIAS CRUZADAS
> - **NPE-7.5.5a** — Insensibilización y sacrificio
> - **NPE-7.5.5b** — Escaldado, depilado y chamuscado
> - **NPE-7.5.5c** — Evisceración porcina
> - **NPE-7.5.5d** — División de la canal porcina
> - **NPE-7.5.7** — Despiece primario de porcinos
