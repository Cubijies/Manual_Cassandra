---
título: "PC-A.2 — Obtención de Sal: Protocolo Maestro"
código: PC-A.2
capítulo: 6
sección: 6.A
tipo: PC
subtipo: protocolo-maestro-insumo-crítico
estado: completo
versión: 1.0
fecha: 2026-06-04
región: Ecuador (Sierra / Costa / Amazonía)
biomas: todos
criticidad: ROJA — insumo sin el cual la mitad del Capítulo 6 no funciona
conecta_con:
  - PC-A.1
  - NPE-A.2.1
  - NPE-A.2.2
  - NPE-A.2.3
  - NPE-A.2.4
  - NTA-A.2.5
  - PC-6.2
  - PC-6.3
  - NTA-6.2.1
tags:
  - sal
  - NaCl
  - obtención
  - evaporación
  - salmuera
  - fuentes-naturales
  - doctrina-cassandra
---

# PC-A.2 — Obtención de Sal: Protocolo Maestro

> [!danger] 🔴 INSUMO CRÍTICO ROJO
> La sal (NaCl) es el insumo con mayor número de dependencias en el Capítulo 6. Su ausencia no solo afecta el sabor — hace imposibles el curado de carnes, el control de la fermentación láctica y la conservación segura de la mayoría de alimentos proteicos. Este protocolo maestro establece el mapa de fuentes disponibles en Ecuador y el árbol de decisión de método. Los protocolos de cada fuente están en NPE-A.2.1 a NPE-A.2.4.

> [!quote] ⚖️ DOCTRINA CASSANDRA
> *"El cuerpo humano necesita 1.5–3 g de sodio al día. Sin sal, en 3–6 semanas comienzan los calambres, la debilidad muscular, la confusión. La sal no es un condimento — es fisiología."*

---

## 1. Fuentes de Sal en Ecuador — Mapa de Disponibilidad

> [!note] 🔬 QUÍMICA DE BASE
> La sal común es cloruro de sodio (NaCl). Existe en la naturaleza en tres formas: disuelta en agua de mar o en salinas interiores, cristalizada en depósitos minerales (halita), y en concentraciones bajas en suelos salinos. En Ecuador, las tres formas están disponibles geográficamente, aunque con muy diferente accesibilidad por región.

```mermaid
mindmap
  root((SAL EN ECUADOR))
    Costa
      Agua de mar 3.5% NaCl
        Evaporación solar directa
        Salinas artesanales
      Salinas históricas
        Salinas de Imbabura vía Costa
    Sierra
      Fuentes salinas interiores
        Ojo de sal de Salinas-Guaranda
        Chorros salinos Bolívar-Chimborazo
      Depósitos de halita
        Algunos valles secos Loja-Azuay
    Amazonía
      Saladeros naturales
        Zonas ricas en NaCl en suelo
        Lamidas de animales
      Agua de manantiales salinos
    Universal
      Comercio y trueque
        Sal de Salinas Bolívar
        Sal marina procesada
```

> **Fuentes primarias por región:**
>
> | Región | Fuente principal | Concentración NaCl | Método de obtención | NPE |
> |--------|-----------------|-------------------|---------------------|-----|
> | Costa | Agua de mar | 3.0–3.7% | Evaporación solar | NPE-A.2.1 |
> | Sierra norte-centro | Fuentes salinas Salinas-Guaranda | 5–25% (variable) | Evaporación por cocción | NPE-A.2.2 |
> | Sierra sur / Valles secos | Suelos y afloramientos halíticos | Variable | Lixiviación + evaporación | NPE-A.2.3 |
> | Amazonía | Saladeros y manantiales | 0.5–3% | Evaporación por cocción | NPE-A.2.4 |
> | Todas | Plantas halófitas acumuladoras | Ceniza: 30–60% NaCl | Incineración + disolución | NPE-A.2.3 |

---

## 2. Árbol de Decisión de Método

```mermaid
flowchart TD
    A([NECESITO OBTENER SAL]) --> B{¿Estoy en\nla Costa?}
    B -->|SÍ - acceso al mar| C[NPE-A.2.1\nEvaporación solar\nde agua de mar]
    B -->|NO| D{¿Estoy cerca de\nSalinas-Guaranda\no similar?}
    D -->|SÍ - < 1 día de viaje| E[NPE-A.2.2\nFuentes salinas\nde Sierra]
    D -->|NO| F{¿Estoy en\nAmazonía?}
    F -->|SÍ| G[NPE-A.2.4\nSaladeros y\nmanantiales amazónicos]
    F -->|NO| H{¿Hay suelos\ncon eflorescencia\nblanquecina?}
    H -->|SÍ| I[NPE-A.2.3\nLixiviación\nde suelos salinos]
    H -->|NO| J[NPE-A.2.3\nPlantas halófitas\nIncineración de ceniza]
    C --> K[NTA-A.2.5\nPurificación y almacenamiento]
    E --> K
    G --> K
    I --> K
    J --> K
    K --> L([SAL APTA PARA USO])
```

---

## 3. Rendimiento y Planificación de Producción

> [!abstract] 📋 TABLA DE RENDIMIENTO POR MÉTODO

> | Método | Insumo | Rendimiento sal seca | Tiempo | Energía necesaria |
> |--------|--------|---------------------|--------|-------------------|
> | Evaporación solar agua de mar | 100 L agua de mar | ~3.5 kg sal | 5–15 días (sol) | Solo solar |
> | Cocción agua de mar | 100 L agua de mar | ~3.5 kg sal | 10–15 h de fuego | Alta (leña) |
> | Fuente salina Sierra (Salinas) | 100 L agua salina 15% | ~15 kg sal | 6–10 h de fuego | Media |
> | Lixiviación suelo salino | 100 kg suelo (5% NaCl) | ~5 kg sal | 4–6 h + evaporación | Media |
> | Ceniza de plantas halófitas | 10 kg planta seca | ~0.5–1 kg NaCl | 3–4 h | Media |
> | Saladero amazónico 1% | 100 L agua | ~1 kg sal | 6–8 h de fuego | Alta |

> **Planificación para grupo de 10 personas:**
> ```
> Consumo mínimo de sal por persona: 5–7 g/día (culinario)
> Consumo con conservación activa: 15–25 g/día
>
> Para 10 personas × 20 g/día = 200 g/día = 6 kg/mes = 72 kg/año
>
> PRODUCCIÓN MENSUAL NECESARIA SEGÚN MÉTODO:
> Evaporación solar de mar: 72 kg × (100 L/3.5 kg) = 2.057 L agua de mar/mes
>   → ~70 L/día de agua de mar → factible con 20–30 m² de salinas
>
> Fuentes Sierra (Salinas): 72 kg × (100 L/15 kg) = 480 L agua salina/mes
>   → ~16 L/día → requiere 1 viaje semanal o fuente propia
>
> STOCK DE SEGURIDAD: 3 meses de reserva siempre
>   Para 10 personas: 3 × 6 kg = 18 kg en reserva mínima
> ```

---

## 4. Tipos de Sal y su Calidad para Conservación

> [!info] 📊 CALIDAD DE SAL POR ORIGEN

> | Tipo de sal | Pureza NaCl | Contaminantes posibles | Apta para curado | Apta para fermentación |
> |-------------|------------|----------------------|-----------------|----------------------|
> | Sal marina refinada (comercial) | 99%+ | Yodo añadido (⚠️ afecta fermentación) | ✅ | ⚠️ (sin yodo) |
> | Sal marina artesanal sin refinar | 85–95% | Mg, Ca, sulfatos (beneficiosos en pequeña cantidad) | ✅ | ✅ |
> | Sal de fuentes Sierra (Salinas) | 70–90% | Minerales traza | ✅ | ✅ |
> | Sal de lixiviación de suelo | 50–80% | Sulfatos, carbonatos, nitratos | ✅ (purificar) | ✅ (purificar) |
> | Sal de ceniza de halófitas | 30–60% | K, Ca, carbonatos | ✅ (purificar) | ✅ (purificar) |

> [!warning] ⚠️ SAL YODADA — PROBLEMA PARA FERMENTACIÓN
> La sal yodada (enriquecida con KI o KIO₃) inhibe las bacterias lácticas. Para fermentación láctica (chucrut, kimchi, curtidos) y para curado de carnes usar **sal sin yodo**. La sal artesanal de fuentes locales naturalmente no tiene yodo añadido.

> [!info] 🔗 REFERENCIAS CRUZADAS
> - **NPE-A.2.1** — Sal de mar por evaporación solar (Costa)
> - **NPE-A.2.2** — Fuentes salinas de Sierra (Salinas-Guaranda)
> - **NPE-A.2.3** — Suelos salinos y plantas halófitas
> - **NPE-A.2.4** — Saladeros y manantiales amazónicos
> - **NTA-A.2.5** — Purificación, secado y almacenamiento de sal
