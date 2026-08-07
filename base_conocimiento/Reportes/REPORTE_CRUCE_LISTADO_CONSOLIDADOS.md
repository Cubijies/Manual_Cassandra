# Cruce del Índice Maestro con el listado nuevo de notas

Archivo base comparado: `📚 ÍNDICE MAESTRO - ESTADOS-ACTUALIZADOS.md`

## Resumen ejecutivo

El listado nuevo confirma que ya existen muchas notas consolidadas y muchas notas atómicas de los capítulos 6 y 7. La mayor parte **sí está cubierta** por el índice reestructurado, pero no siempre aparece con el mismo nombre exacto porque el índice ya había consolidado varias familias de notas.

El hallazgo más claro es:

> **Falta en el listado nuevo:** `KIR-02 Refugio Inmediato de Emergencia-CONSOLIDADO.md`

Todos los demás KIR consolidados aparecen en el listado: `KIR-00`, `KIR-01`, `KIR-03`, `KIR-04`, `KIR-05`, `KIR-06`, `KIR-07`, `KIR-08`.

---

# 1. Faltantes importantes del listado respecto al índice

Estas son notas que el índice espera o conserva, pero que **no aparecen claramente en el listado nuevo**.

## 1.1 KIR

| ID | Nota esperada | Estado del cruce |
|---|---|---|
| KIR-02 | `KIR-02 Refugio Inmediato de Emergencia-CONSOLIDADO.md` | **FALTA EN EL LISTADO NUEVO** |

## 1.2 Capítulo 7 - Producción animal

| ID | Nota en índice | Observación |
|---|---|---|
| PC-7.4 | `Protocolo de Campo PC-7.4 Salud Animal y Veterinaria de Resiliencia` | No aparece en el listado nuevo. Sí aparecía en el listado anterior. |
| PC-7.7 | `PC-7.7 Control Sanitario Pre-Mortem y Post-Mortem` | No aparece como PC en el listado nuevo, aunque sí aparecen varias NTA/NPE asociadas a 7.7. |

## 1.3 Capítulo 7.5 - Faenado, si se desea mantener cobertura atómica completa

El índice actual usa `PC-7.5-CONSOLIDADO`, por lo que estas ausencias no son críticas si el consolidado manda. Pero si quieres conservar trazabilidad atómica, en el listado nuevo no aparecen claramente:

| ID | Nota |
|---|---|
| NPE-7.5.1 | Faenado de Aves de Corral |
| NPE-7.5.2 | Faenado de Pavos |
| NPE-7.5.3 | Faenado de Animales Medianos |
| NPE-7.5.4 | Faenado de Bovinos - Proceso Completo |

Sí aparecen en el listado nuevo muchas subnotas desde `NPE-7.5.4a` hasta `NPE-7.5.19`.

## 1.4 Capítulo 6.3 - Fermentación láctica

En el listado nuevo aparece `NPE-6.3.5_Bebidas_Probioticas_Tepache_Kvass`, pero no aparecen claramente:

| ID | Nota |
|---|---|
| NPE-6.3.1 | Chucrut básico de repollo |
| NPE-6.3.2 | Pepinillos fermentados en salmuera |
| NPE-6.3.3 | Salsas picantes fermentadas |
| NPE-6.3.4 | Fermentación de raíces en salmuera |

Puede no ser un problema si están absorbidas por `PC-6.3 Encurtidos y Fermentación Láctica-CONSOLIDADO`.

---

# 2. Notas del listado que NO aparecen con ID exacto en el índice

Estas notas parecen existir en la bóveda, pero el índice no las contiene como filas independientes con ese mismo ID. Algunas están **absorbidas por consolidados**, otras deberían añadirse o mapearse.

## 2.1 Añadir o mapear en Capítulo 7.7 - Control sanitario

| ID en listado | Recomendación |
|---|---|
| NPE-7.7.7 | Añadir como `NPE-7.7.7 Lavado y Esterilización de Herramientas` dentro de 7.7 o 7.8. |
| NTA-7.7.6 | Añadir como `NTA-7.7.6 Zoonosis Críticas Ecuador`. |
| NTR-7.7.3 | Añadir como referencia rápida: `Atlas Visual de Parasitosis`. |
| NTR-7.7.6 | Añadir como referencia rápida: `Árbol de Decisión`. |

## 2.2 Añadir o mapear en Capítulo 7.5 - Faenado consolidado

| ID en listado | Recomendación |
|---|---|
| NTA-7.5-E | Añadir como apoyo técnico del consolidado: `Maduración de Carne`. |
| NTR-7.5.1 | Añadir como referencia rápida: `Mapa de Cortes`. |
| NTR-7.5.5 | Añadir como referencia rápida: `Calendario de Faenado`. |
| PC-T-7.5.1 | Añadir como protocolo técnico: `Higiene y Bioseguridad`. |
| PC-T-7.5.2 | Añadir como protocolo técnico: `Fabricación de Herramientas`. |

## 2.3 Añadir o mapear en Capítulo 7.6 - Curtido

| ID en listado | Recomendación |
|---|---|
| PC-T-7.6.1 | Añadir como protocolo técnico: `Preparación de Pieles`. |
| PC-T-7.6.2 | Añadir como protocolo técnico: `Acabado de Cuero`. |

## 2.4 Capítulo 7.8 - Infraestructura de faena

El índice tiene sección `7.8 - Infraestructura de Faena` con NTA, pero no tiene una fila `PC-7.8`.

| ID en listado | Recomendación |
|---|---|
| PC-7.8 | Añadir `PC-7.8 Infraestructura de Faena` como protocolo maestro de la sección. |

## 2.5 Capítulo 6.0 - Seguridad alimentaria

| ID en listado | Recomendación |
|---|---|
| NTA-6.0.3 | Añadir `NTA-6.0.3 Botulismo y Seguridad en Conservación Anaeróbica`, o mapearlo explícitamente a `CON-36 Botulismo - Prevención`. |

## 2.6 Sal y jabón: IDs cambiados por consolidación

El índice reestructurado movió sal y jabón a consolidados. El listado trae IDs más granulares.

### Sal

| ID en listado | Situación |
|---|---|
| NPE-A.2.4 | En el listado nuevo parece ser `Saladeros/Manantiales Amazónicos`. En el índice, `NPE-A.2.4` es `Reciclaje y Purificación de Sal Contaminada`. |
| NPE-A.2.4b | No existe en el índice. Recomendado añadir si se quiere conservar ambas notas. |
| NTA-A.2.5 | En el listado nuevo es `Purificación, Secado y Almacenamiento de Sal`. En el índice es `Fuentes de Sal en Ecuador por Región`. |
| NTA-A.2.5b | No existe en el índice. Recomendado añadir o renumerar. |

### Jabón

| ID en listado | Situación |
|---|---|
| NPE-A.3.1–NPE-A.3.4 | En el índice están absorbidos por `PC-15.7-CONSOLIDADO`. |
| NTA-A.3.5 | En el índice se transformó en `NTA-15.7.1 Saponinas Naturales y Sustitutos de Jabón`. |

---

# 3. Diferencias de numeración o nomenclatura detectadas

Estas no son necesariamente faltantes: son **desalineaciones de esquema** entre los nombres de archivo y el índice.

## 3.1 Capítulo 8

| Listado | Índice actual | Recomendación |
|---|---|---|
| PC-8.0 Gestión Integrada Plagas | PC-8.1 Gestión Integrada de Plagas | Decidir si el protocolo maestro será `PC-8.0` o `PC-8.1`. El listado sugiere `PC-8.0`. |

## 3.2 Capítulo 9

| Listado | Índice actual | Recomendación |
|---|---|---|
| PC-9.0 Defensa en Profundidad | PC-9.1 Diseño de la Defensa en Profundidad | Decidir si el protocolo maestro será `PC-9.0` o `PC-9.1`. El listado sugiere `PC-9.0`. |

## 3.3 Capítulo 4

El listado nuevo usa una taxonomía parcialmente distinta:

| Listado | Índice actual |
|---|---|
| PC-4.4 Granos Andinos | PC-4.6 Granos Andinos |
| PC-4.5 Tubérculos Andinos | PC-4.5 Tubérculos Andinos |
| PC-4.6 Leguminosas | No existe como bloque propio |
| PC-4.7 Cultivos Tropicales | PC-4.7 Cultivos Tropicales |
| PC-4.8 Árboles Frutales | PC-4.8 Árboles y Frutales |

Recomendación: si la bóveda ya está usando `PC-4.4`, conviene renumerar el índice para evitar que los backlinks queden dispersos.

## 3.4 Capítulo 10

El listado nuevo tiene archivos maestros:

- `PC-10.0_Cocina_Resiliencia`
- `PC-10.1_Tecnicas_Culinarias`
- `PC-10.2_Cocina_Sierra`
- `PC-10.3_Cocina_Costa`
- `PC-10.4_Cocina_Amazonica`
- `PC-10.5_Cocina_Crisis`

El índice tiene equivalentes consolidados, pero con nombres más largos:

- `PC-10.0-CONSOLIDADO`
- `PC-10.2-CONSOLIDADO`
- `PC-10.3-CONSOLIDADO`
- `PC-10.4-CONSOLIDADO`
- `PC-10.5-CONSOLIDADO`
- `NTR-10.6-CONSOLIDADO`

Recomendación: mantener el esquema consolidado del índice, pero ajustar los enlaces al nombre real de archivo si esos son los nombres definitivos.

---

# 4. Notas cubiertas por consolidación: NO faltan realmente

Estas familias aparecen en el listado como notas atómicas, pero el índice ya las cubre mediante consolidados.

| Familia | Cubierta por |
|---|---|
| `NPE-6.1.0`–`NPE-6.1.15` | `PC-6.1-CONSOLIDADO` |
| `PC-6.7`, `NTA-6.7-*`, `PC-6.7-T*`, `NPE-6.7.*` | `PC-6.7-CONSOLIDADO` |
| `PC-6.8`, `NPE-6.8.*`, `NTA-6.8.0i` | `PC-6.8-CONSOLIDADO` |
| `NPE-7.5.*` | `PC-7.5-CONSOLIDADO` |
| `NPE-A.3.*` | `PC-15.7-CONSOLIDADO` |
| KIR consolidados | El índice conserva los IDs KIR base, pero no todos los enlaces tienen sufijo `-CONSOLIDADO`. |

---

# 5. Faltante crítico único del paquete KIR consolidado

Si el objetivo era tener **todos los KIR consolidados**, falta:

```text
KIR-02 Refugio Inmediato de Emergencia-CONSOLIDADO.md
```

Este es el faltante más evidente y prioritario.

---

# 6. Recomendaciones

1. **Crear o localizar `KIR-02 Refugio Inmediato de Emergencia-CONSOLIDADO.md`.**
2. Añadir al índice las notas nuevas de 7.7, 7.8, NTR/PC-T de faenado y curtido si se quieren conservar como archivos separados.
3. Decidir si la numeración maestra debe seguir el índice (`PC-8.1`, `PC-9.1`) o los archivos (`PC-8.0`, `PC-9.0`).
4. Resolver el conflicto `NPE-A.2.4` / `NPE-A.2.4b` y `NTA-A.2.5` / `NTA-A.2.5b` para que sal tenga una taxonomía estable.
5. Si el objetivo es que el índice apunte al nombre real de archivo, renombrar los wikilinks de KIR y Cap. 10 a sus versiones `-CONSOLIDADO`.
