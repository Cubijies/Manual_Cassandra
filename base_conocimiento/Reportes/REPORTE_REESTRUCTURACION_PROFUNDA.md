# Reporte de reestructuración profunda del Índice Maestro

Archivo generado: `📚 ÍNDICE MAESTRO - REESTRUCTURADO.md`

Base usada: `📚 ÍNDICE MAESTRO - REVISADO.md`

## Resultado de validación

- Celdas vacías en tablas: `0`
- Estados faltantes: `0`
- Tablas con columnas inconsistentes: `0`
- IDs duplicados como primera columna: `0`

## Cambios estructurales aplicados

### 1. Cross-contamination corregida

| Problema | Acción aplicada |
|---|---|
| `NTA-8.0.1`–`NTA-8.0.4` estaban en Plagas pero eran de caza/fauna | Movidas a `14.4 Caza, Trampeo y Pesca` como `NTA-14.4.6`–`NTA-14.4.9` |
| `NTA-9.0.1`–`NTA-9.0.4` estaban en Defensa pero eran de recursos acuáticos | Movidas a `7.12 Pesca y Recursos Acuáticos` como `NTA-7.12.7`–`NTA-7.12.10` |
| `NTA-12.0.1`–`NTA-12.0.4` eran de plantas medicinales en Energía | Movidas a `11.4 Farmacopea` como `NTA-11.4.15`–`NTA-11.4.18` |
| `NTA-13.0.1`–`NTA-13.0.4` eran de energía en Refugio/Comunidad | Movidas a `12.0 Energía` como `NTA-12.0.1`–`NTA-12.0.4` |
| `NTA-16.0.1`–`NTA-16.0.4` eran de navegación en Artesanía | Movidas a `14.1 Navegación` como `NTA-14.1.6`–`NTA-14.1.9` |
| `PC-12.7 Supervivencia Acuática` estaba en Energía | Movido al Cap. 20 como `20.8 Supervivencia Acuática, Rescate e Inmersión` |

### 2. Agua centralizada en Capítulo 2

- Se añadió `PC-2.6 Obtención de Agua en Entornos Críticos`.
- Se movieron allí las antiguas notas de `14.2`:
  - `NPE-2.6.1 Métodos de Recolección de Agua`
  - `NTA-2.6.2 Indicadores de Agua`
  - `NPE-2.6.3 Extracción de Agua de Plantas`
  - `NTA-2.6.4 Fuentes de Agua por Bioma Ecuatoriano`
- Se eliminó `14.2 Obtención de Agua` como sección independiente.
- `NPE-11.2.1 Potabilización` se cambió por referencia a `PC-2.5`.
- `KIR-01` queda como entrada rápida con referencias al Cap. 2.

### 3. KIR depurado

- `KIR-05` fue convertido en checklist rápido ABCDE.
- Se retiraron de KIR-05 las notas técnicas duplicadas de hemorragias, fracturas, quemaduras y heridas.
- Los procedimientos médicos completos quedan en `PC-11.6`.
- `NTA-KIR-08.4 Protocolos de Alerta Comunitaria` fue movido al Cap. 22 como `NPE-22.1.4`.

### 4. Defensa y seguridad consolidadas

- `13.3 Defensa Comunitaria` fue fusionado dentro del Cap. 9 como bloque `9.3`.
- Cap. 13 queda solo para asentamiento físico y construcción.

### 5. Gobernanza y cohesión social reubicadas

- Cap. 13.2 fue absorbido por Cap. 18.
- Cap. 29 fue absorbido por Cap. 18 y parcialmente por Cap. 11.9 en lo clínico/psicológico.
- El nuevo Cap. 18 queda como: `Sistemas Sociológicos - Organización, Gobernanza y Cohesión`.
- Salud mental comunitaria queda centralizada en `11.9`, con añadidos para grupos de apoyo y rituales de cierre.

> Nota de criterio: La auditoría proponía en un punto absorber también el Cap. 27 dentro del 18, pero en otro punto recomendaba que Cap. 27 fuera el núcleo económico oficial. Se eligió la segunda opción por coherencia temática: **Cap. 18 = sociología/gobernanza/cohesión; Cap. 27 = economía/trueque/intercambio**.

### 6. Consolidaciones por exceso de granularidad

| Área | Antes | Ahora |
|---|---|---|
| Cap. 6.1 Secado | 15+ NPE/PC-T | `PC-6.1-Deshidratacion-CONSOLIDADO` |
| Cap. 6.7 Lácteos | múltiples NTA, PC-T y NPE | `PC-6.7-Lacteos-CONSOLIDADO` |
| Cap. 6.8 Fermentación | múltiples NPE | `PC-6.8-Fermentacion-CONSOLIDADO` |
| Cap. 7.5 Faenado | 20+ notas microgranulares | `PC-7.5-Faenado-CONSOLIDADO` |
| Cap. 10 Cocina | 98 notas pendientes | 6 documentos consolidados |
| Cap. 13.1 Construcción | 10+ notas sueltas | 3 consolidados: tierra, bambú, techos |

### 7. Jabón, lejía y sal

- `PC-A.3`, `NPE-11.2.5` parcial, `NPE-15.3.4` y `NPE-17.3.3` fueron consolidados en:
  - `PC-15.7-Jabon-Lejia-CONSOLIDADO`
- `PC-A.2` fue renombrado como:
  - `PC-A.2-Sal-CONSOLIDADO`
- `NTA-7.12.7 Extracción de Sal Marina Artesanal` fue eliminado como duplicado autónomo y queda absorbido por el consolidado de sal.

### 8. Biochar / carbón vegetal

- `PC-1.5` ahora queda enfocado en **inoculación y aplicación de biocarbón al suelo**.
- La fabricación del carbón/biochar queda en Cap. 12:
  - `NPE-12.2.2 Producción de Carbón Vegetal y Biocarbón (Proceso de Fabricación)`

### 9. Textiles y cordelería

- Se eliminó la duplicación de `NPE-23.2.5 Producción de Cuerdas y Sogas`.
- La cordelería pesada queda en Cap. 16.3.
- Cap. 23 queda enfocado en hilado fino, tejido y vestimenta.

## Archivos finales importantes

- `📚 ÍNDICE MAESTRO - REESTRUCTURADO.md`: índice final reorganizado.
- `REPORTE_REESTRUCTURACION_PROFUNDA.md`: este reporte.
- `📚 ÍNDICE MAESTRO - REVISADO.md`: versión intermedia limpia antes de la cirugía estructural.
