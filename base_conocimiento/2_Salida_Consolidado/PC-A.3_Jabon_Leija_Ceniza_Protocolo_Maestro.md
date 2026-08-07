---
título: "PC-A.3 — Jabón con Lejía de Ceniza: Protocolo Maestro"
código: PC-A.3
capítulo: 6
sección: 6.A
tipo: PC
subtipo: protocolo-maestro-higiene
estado: completo
versión: 1.0
fecha: 2026-06-04
región: Ecuador (Sierra / Costa / Amazonía)
biomas: todos
criticidad: ROJA — sin higiene no hay conservación segura
conecta_con:
  - PC-A.1
  - NPE-A.3.1
  - NPE-A.3.2
  - NPE-A.3.3
  - NPE-A.3.4
  - NTA-A.3.5
  - NPE-6.6.5
  - NTA-6.9.7
tags:
  - jabón
  - lejía
  - ceniza
  - saponificación
  - higiene
  - KOH
  - grasa
  - doctrina-cassandra
---

# PC-A.3 — Jabón con Lejía de Ceniza: Protocolo Maestro

> [!abstract] 📋 ALCANCE
> El jabón es el agente de higiene fundamental de cualquier proceso de conservación de alimentos: limpia recipientes, utensilios, superficies y manos eliminando la carga microbiana que causaría contaminación cruzada y fallos de conserva. En un escenario sin acceso a jabón comercial, la producción artesanal con ceniza de madera (fuente de KOH — hidróxido de potasio) y grasa animal o vegetal es la técnica más antigua y más accesible. La química es simple, los insumos son universales, y el producto final tiene eficacia antimicrobiana equivalente al jabón industrial.

> [!quote] ⚖️ DOCTRINA CASSANDRA
> *"La ceniza del fogón es álcali gratis. La grasa del animal sacrificado es ácido graso disponible. Quien los combina tiene jabón. Quien no tiene jabón, no tiene higiene. Quien no tiene higiene, pierde las conservas."*

---

## 1. Química de la Saponificación

> [!note] 🔬 LA CIENCIA DETRÁS

> **La reacción de saponificación:**
> El jabón es el producto de la reacción entre un álcali fuerte (KOH de la ceniza o NaOH industrial) y un ácido graso (triglicérido de la grasa):
>
> ```
> Triglicérido + 3 KOH → 3 Jabón de potasio (K-jabón) + Glicerol
>
> En detalle:
> CH₂-OOC-R₁        R₁-COOK
> |                  |
> CH-OOC-R₂  + 3KOH → R₂-COOK  + HOCH₂-CHOH-CH₂OH
> |                  |            (glicerol)
> CH₂-OOC-R₃        R₃-COOK
> (triglicérido)     (3 moléculas de jabón)
>
> Donde R₁, R₂, R₃ son las cadenas de ácidos grasos
> ```
>
> **Por qué el jabón limpia:**
> Las moléculas de jabón tienen dos extremos: un extremo hidrofílico (amante del agua — el grupo carboxilato K⁺) y un extremo lipofílico (amante de la grasa — la cadena de carbono). Rodean la grasa y suciedad con el extremo lipofílico hacia adentro y el hidrofílico hacia afuera → forman una micela → el agua arrastra la micela → la suciedad sale.
>
> **KOH vs. NaOH:**
> - **KOH** (hidróxido de potasio, de la ceniza) → jabón blando, pastoso, soluble en agua → jabón líquido o de pasta → ideal para uso doméstico e higiene
> - **NaOH** (hidróxido de sodio, sosa cáustica industrial) → jabón duro, sólido → jabón de barra → requiere insumo industrial
>
> En resiliencia sin insumos industriales → jabón de KOH (ceniza) → jabón blando.

---

## 2. Mapa de la Sección A.3

> | Código | Documento | Contenido |
> |--------|-----------|-----------|
> | NPE-A.3.1 | Lejía de ceniza (lixiviado alcalino) | Producción del KOH de ceniza — el álcali base |
> | NPE-A.3.2 | Jabón blando con grasa animal | Jabón de pasta con manteca/sebo + lejía |
> | NPE-A.3.3 | Jabón líquido con aceite vegetal | Jabón líquido con aceite de palma/coco + lejía |
> | NPE-A.3.4 | Lejía como desinfectante directo | Uso de la lejía sin saponificar para desinfección |
> | NTA-A.3.5 | Saponificación: parámetros técnicos | Ratios NaOH/KOH por grasa, temperatura, índice de saponificación |

---

## 3. Árbol de Decisión — Qué Producir Según Recursos

```mermaid
flowchart TD
    A([NECESITO HIGIENE\nSin jabón comercial]) --> B{¿Tengo ceniza\nde madera?}
    B -->|NO| C[Recolectar ceniza\nde fogón activo\n— siempre disponible —]
    B -->|SÍ| D{¿Tengo grasa\nanimal o aceite vegetal?}
    C --> D
    D -->|Grasa animal\nmanteca/sebo| E[NPE-A.3.2\nJabón blando\ncon grasa animal]
    D -->|Aceite vegetal\npalma/coco/otro| F[NPE-A.3.3\nJabón líquido\ncon aceite vegetal]
    D -->|NO tengo grasa| G[NPE-A.3.1\nLejía de ceniza sola\n+ NPE-A.3.4\nDesinfectante directo]
    E --> H([HIGIENE DEL PROCESO])
    F --> H
    G --> H
```

---

## 4. Usos del Jabón y Lejía en el Capítulo 6

> [!abstract] 📋 MAPA DE APLICACIONES

> ```
> JABÓN (cualquier tipo):
> → Lavado de manos del operador (antes de CUALQUIER proceso)
> → Limpieza de tablas de corte (bactericida de contacto)
> → Limpieza de cuchillos y utensilios de corte
> → Lavado general de recipientes de fermentación y secado
> → Limpieza de bandejas del secador Rocket
>
> LEJÍA DE CENIZA (álcali pH 10–12):
> → Desinfección de recipientes de fermentación (pH 12 mata todo)
> → Esterilización de tarros de vidrio para conservas
>   (después: enjuagar bien — la lejía no debe quedar en contacto con el alimento)
> → Limpieza de superficies del almacén (suelo, paredes de silo)
> → Huevo centenario (NPE-6.6.5) — ingrediente directo
> → Revoque interior de silos y trojas (NTA-6.9.7)
> → Producción de sal de madera (cuando se evapora para obtener el KOH)
>
> DIFERENCIA CRÍTICA:
> El jabón LIMPIA (emulsifica la grasa y suciedad)
> La lejía DESINFECTA (pH 12 destruye membranas bacterianas)
> Para higiene óptima: primero jabón → enjuagar → luego lejía diluida
> ```

> [!info] 🔗 REFERENCIAS CRUZADAS
> - **NPE-A.3.1** — Lejía de ceniza: protocolo de producción
> - **NPE-A.3.2** — Jabón con grasa animal
> - **NPE-A.3.3** — Jabón con aceite vegetal
> - **NPE-A.3.4** — Lejía como desinfectante
> - **NTA-A.3.5** — Parámetros técnicos de saponificación
