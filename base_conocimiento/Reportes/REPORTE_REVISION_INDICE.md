# Reporte de revisión del Índice Maestro

Archivo revisado: `📚 ÍNDICE MAESTRO - REVISADO.md`

## Resumen

- Se normalizaron las tablas del índice para que no queden celdas vacías en tablas con columnas definidas.
- Se agregó `Estado` donde había filas de documentos sin estado.
- Se corrigieron IDs duplicados o desalineados.
- Se eliminó una tabla duplicada de conceptos sin numeración al final del apéndice.
- Se dejaron las tablas con separadores consistentes y columnas completas.

## Correcciones principales

### Duplicados corregidos

- `NPE-14.1.3` duplicado por error en la sección `14.6 - Refugios por Bioma`.
  - Corregido a `NPE-14.6.1`–`NPE-14.6.4` y `NTA-14.6.5`.
- `NTA-25.3.8` duplicado en Amazonía.
  - Se mantuvo `NTA-25.3.8` para “Aplicación de Habilidades”.
  - Se renumeraron las filas siguientes a `NTA-25.3.9`, `NTA-25.3.10` y `NTA-25.3.11`.
- Se retiraron filas duplicadas de conceptos que ya estaban en el apéndice canónico:
  - `CON-63 Sistema Silvopastoril`
  - `CON-64 Tractor de Gallinas`
  - `CON-65 Plantas Trampa y Repelentes` (además tenía conflicto con `CON-65 Acuaponía`).
- Se eliminó la lista duplicada no numerada de conceptos situada después de `CON-100`.

### Vacíos y tablas incompletas

- Se rellenaron celdas vacías con `—` cuando eran separadores/categorías internas.
- Se agregó `📝` a entradas pendientes sin estado.
- Se normalizaron tablas que tenían 2 columnas dentro de secciones con `ID | Título | Estado`.
- Se ampliaron tablas a 4 columnas cuando alguna fila contenía una nota o referencia cruzada adicional.

### Otros ajustes

- `NTA-KIR-08.2` se corrigió a `NTA-KIR-08.4`, alineándolo con el título de la entrada.
- Se limpió el exceso de líneas en blanco al final del documento.

## Validación posterior

Resultado de la validación sobre el archivo revisado:

- Celdas vacías en tablas: `0`
- Filas con estado faltante: `0`
- Tablas con número de columnas inconsistente: `0`
- IDs duplicados detectados: `0`
