---
título: "NTA-A.2.5b — Fuentes de Sal en Ecuador por Región"
código: NTA-A.2.5b
capítulo: 6
sección: 6.A
tipo: NTA
subtipo: mapa-regional-insumo
estado: completo
versión: 1.0
fecha: 2026-06-04
región: Ecuador (Sierra / Costa / Amazonía)
biomas: todos
nota: "El código NTA-A.2.5 original cubre purificación/secado/almacenamiento. Este documento cubre el mapa geográfico de fuentes por región."
conecta_con:
  - PC-A.2
  - PC-A.2-CONS
  - NPE-A.2.1
  - NPE-A.2.2
  - NPE-A.2.3
  - NPE-A.2.4
tags:
  - sal
  - fuentes
  - mapa-regional
  - Ecuador
  - Sierra
  - Costa
  - Amazonía
  - geografía
  - doctrina-cassandra
---

# NTA-A.2.5b — Fuentes de Sal en Ecuador por Región

> [!abstract] 📋 ALCANCE
> Esta nota técnica es el mapa geográfico operativo de las fuentes de sal en Ecuador. No repite los protocolos de extracción (cubiertos en NPE-A.2.1 a A.2.4) sino que responde la pregunta de campo: **"Estoy en esta zona — ¿dónde obtengo sal?"**. Incluye fuentes históricas documentadas, indicadores de campo para encontrar fuentes no documentadas, y la evaluación de distancias y accesibilidad por bioma.

---

## 1. Mapa Regional de Fuentes Primarias

```mermaid
graph TD
    EC([ECUADOR]) --> COSTA[COSTA\n0–800 msnm]
    EC --> SIERRA[SIERRA\n1.500–4.000 msnm]
    EC --> AMAZ[AMAZONÍA\n200–1.200 msnm]

    COSTA --> C1[Agua de mar\nToda la costa\n3.5% NaCl\nNPE-A.2.1]
    COSTA --> C2[Salinas históricas\nSanta Elena\nManabí Sur\nEstuarios secos]
    COSTA --> C3[Plantas halófitas\nManglar\nSalicornia\nNPE-A.2.3]

    SIERRA --> S1[Salinas de Tomabela\nGuaranada-Bolívar\n8–25% NaCl\nNPE-A.2.2]
    SIERRA --> S2[Afloramientos menores\nChimborazo\nImbabura\nLoja-Catamayo\nNPE-A.2.2]
    SIERRA --> S3[Suelos de corrales\nAncestral pero disponible\nNPE-A.2.3]

    AMAZ --> A1[Saladeros colpas\nSucumbíos-Orellana\nNapo-Pastaza\nNPE-A.2.4]
    AMAZ --> A2[Manantiales salinos\nPiedemonte\n0.5–3% NaCl\nNPE-A.2.4]
```

---

## 2. Costa — Mapa Detallado por Zona

> [!info] 🗺️ COSTA ECUATORIANA

> **Zona Norte (Esmeraldas):**
> ```
> TIPO: Agua de mar disponible todo el año
> ACCESO: Cualquier punto de la costa → mar accesible
> CONCENTRACIÓN: 3.5% NaCl (estándar oceánico)
> MÉTODO: Salinas solares (NPE-A.2.1) o cocción
> TEMPORADA ÓPTIMA: Jun–Nov (temporada seca) → HR < 75%
>                   Dic–May: lluvia diluye salinas → cubrir o pausar
> PLANTAS HALÓFITAS:
>   Manglares de Esmeraldas: Salicornia y gramíneas en bordes secos
>   → potencial de lixiviación pero menos accesible que la salina solar
> LIMITANTE: HR alta en temporada húmeda ralentiza la evaporación solar
> ```

> **Zona Centro (Manabí — Santa Elena):**
> ```
> TIPO: Mejor zona para salinas solares del Ecuador
> CONCENTRACIÓN: 3.5% NaCl
> REFERENCIA HISTÓRICA:
>   Las salinas de Salinas (Santa Elena) son las más importantes
>   del Ecuador en producción artesanal y comercial
>   Las salinas de Manta y alrededores tienen tradición colonial
> TEMPORADA ÓPTIMA: Jun–Nov (la más seca del país en la Costa)
>                   HR < 65% → ciclos de evaporación de 3–5 días
> ACCESIBILIDAD: Muy alta — zona de tradición salinera
> DISTANCIA DESDE SIERRA CENTRAL: ~300 km (viaje posible de 1–2 días)
> ```

> **Zona Sur (El Oro — Archipiélago de Jambelí):**
> ```
> TIPO: Agua de mar + manglares con halófitas
> Salinas artesanales en la zona de Machala
> CONCENTRACIÓN: 3.5% NaCl
> TEMPORADA ÓPTIMA: Jun–Oct
> ```

---

## 3. Sierra — Mapa Detallado por Provincia

> [!info] 🗺️ SIERRA ECUATORIANA

> **Bolívar (FUENTE PRINCIPAL DE SIERRA):**
> ```
> LOCALIZACIÓN EXACTA:
> Parroquia Salinas, cantón Guaranda, provincia Bolívar
> Coordenadas aproximadas: 1°24'S, 79°01'W
> Altitud: ~3.500 msnm
>
> TIPO DE FUENTE: Manantiales geológicos de evaporitas
> CONCENTRACIÓN: 8–25% NaCl (varía por manantial y temporada)
> TEMPORADA ALTA: Junio–Septiembre (época seca) → mayor concentración
>                 porque hay menor dilución por agua de lluvia
> PRODUCCIÓN COMUNITARIA: Las comunidades de Salinas producen sal
>   artesanalmente → posibilidad de trueque/compra en contexto local
>
> ACCESIBILIDAD: Carretera Guaranda–Salinas. En colapso total:
>   a pie desde Guaranda: ~4–5 horas
>   con mula/caballo: ~2–3 horas
>
> CANTIDAD EXTRACTABLE:
> Un viaje de recolección con mochila (30 kg de agua):
>   30 L × 15% → ~4.5 kg de sal (después de cocción)
>   Suficiente para 22 días de reserva para 10 personas
> ```

> **Chimborazo:**
> ```
> Zona de Pallatanga-Cumandá: transición Sierra-Costa
> Concentración: 1–5% en afloramientos menores
> Menos documentado que Bolívar → investigar con comunidades locales
> ```

> **Imbabura:**
> ```
> Sector Cotacachi-Imantag: afloramientos históricos mencionados
> Concentración: baja (1–3%)
> Accesibilidad: requiere conocimiento local
> ```

> **Loja:**
> ```
> Valles secos de Catamayo y Macará: suelos con eflorescencias en
> zonas áridas de la Sierra Sur
> Concentración: variable, 1–5%
> Método: lixiviación de suelo (NPE-A.2.3) más que manantiales
> ```

> **Azuay:**
> ```
> Valles secos entre Cuenca y la costa: suelos salinos marginales
> Concentración: baja → combinar con plantas halófitas si se cultivan
> ```

---

## 4. Amazonía — Mapa Detallado por Provincia

> [!info] 🗺️ AMAZONÍA ECUATORIANA

> **Sucumbíos y Orellana:**
> ```
> TIPO: Saladeros de arcilla mineral (colpas) y manantiales
> CONCENTRACIÓN: 0.5–3% NaCl
> INDICADOR BIOLÓGICO MÁS CONFIABLE:
>   Guacamayos escarlata y ara severa congregados en barrancos de arcilla
>   → el barranco que lamen los loros = colpa = fuente de sal y minerales
>
> ZONAS DOCUMENTADAS:
>   Cuenca del río Aguarico: múltiples colpas conocidas por comunidades
>   Cuenca del Napo medio: colpas en barrancos de arcilla gris
>   Parque Yasuní: colpas importantes pero en área protegida
>     → en colapso, la consideración ambiental es secundaria a la supervivencia
>
> DISTANCIA ENTRE COLPAS: Variable, 10–50 km en promedio
> → El conocimiento de las colpas locales es información estratégica
>   que las comunidades indígenas poseen y que vale la pena documentar
> ```

> **Napo:**
> ```
> Cuenca alta del Napo: zona con manantiales de agua mineral
> Concentración: 0.5–2%
> Comunidades Quichua del Napo conocen las fuentes locales → consultar
> ```

> **Pastaza:**
> ```
> Cuenca del Pastaza: saladeros en sector de Puyo-Mera
> Cuenca del Bobonaza: múltiples colpas conocidas por comunidades Achuar y Shiwiar
> Concentración: 0.5–2.5%
> ```

> **Morona Santiago y Zamora Chinchipe:**
> ```
> Cuencas andino-amazónicas del Upano, Pastaza sur y Zamora
> Manantiales minerales con contenido salino variable
> Concentración: 0.5–3% en zonas específicas
> Las comunidades Shuar conocen las fuentes locales
> ```

---

## 5. Indicadores de Campo para Encontrar Fuentes No Documentadas

> [!tip] 🔍 BÚSQUEDA ACTIVA DE FUENTES DE SAL

> **En Sierra y valles:**
> ```
> 1. Buscar zonas donde el terreno sea más húmedo de lo normal en época seca
>    → el agua subterránea salina aflora → eflorescencias en bordes secos
>
> 2. Observar el comportamiento del ganado
>    → las vacas, ovejas y caballos visitan regularmente los puntos de sal
>    → sígalos discretamente → llevan a los afloramientos naturales
>
> 3. Preguntar a agricultores mayores de > 60 años
>    → el conocimiento de las fuentes de sal ancestrales sobrevive
>      en la memoria de las generaciones que dependían de ellas
>      antes de la sal comercial
>
> 4. Buscar en las acequias antiguas y caminos de herradura
>    → los caminos históricos pasaban cerca de fuentes de agua y sal
>    → los nombres de lugares ("Salado", "El Salitral", "La Sal")
>      indican fuentes históricas
> ```

> **En Amazonía:**
> ```
> 1. Observar aves (loros, guacamayos, tucanes) en los barrancos
>    → si se congregan en el suelo de un barranco de arcilla: es una colpa
>
> 2. Buscar senderos de animales terrestres convergentes
>    → tapires, pecaríes, venados crean senderos amplios hacia las colpas
>
> 3. Buscar mariposas ninfálidas en suelo húmedo
>    → acuden a extraer minerales (especialmente sodio) del suelo
>
> 4. Preguntar a guías nativos o comunidades indígenas
>    → poseen mapas mentales de todas las colpas del territorio
>    → este conocimiento es información de supervivencia que comparten
>      en contexto de necesidad genuina
> ```

---

## 6. Tabla de Comparación por Región — Cuál Usar Según Contexto

> | Región | Fuente más accesible | Fuente más eficiente | Fuente de emergencia |
> |--------|---------------------|---------------------|---------------------|
> | Costa norte/centro | Agua de mar (salinas) | Salinas de Santa Elena | Agua de mar en recipiente |
> | Costa sur | Agua de mar | Manglares Machala | Agua de mar en recipiente |
> | Sierra norte (Imbabura, Pichincha) | Compra/trueque Salinas | Afloramientos locales | Suelo de corral antiguo |
> | Sierra centro (Bolívar, Chimborazo) | **Salinas de Tomabela** | Salinas de Tomabela | Suelo corral + lixiviación |
> | Sierra sur (Azuay, Loja) | Fuentes locales | Valles secos (lixiviación) | Compra/trueque |
> | Amazonía norte (Sucumbíos, Orellana) | Saladeros locales | Colpas conocidas | Agua de manantial salino |
> | Amazonía centro (Napo, Pastaza) | Saladeros/guía local | Colpas indígenas conocidas | Agua de manantial salino |
> | Amazonía sur (Morona, Zamora) | Fuentes locales | Zonas de afloramiento | Compra/trueque Sierra |
> | Galápagos | Agua de mar | Salinas de tortugas (Isabela) | Agua de mar directa |

---

## 7. Distancias de Emergencia — Planificación de Abastecimiento

> [!abstract] 📋 TIEMPOS DE ACCESO A PIE (ESCENARIO DE COLAPSO)

> ```
> Desde Quito:
> → Salinas-Guaranda (Sierra): ~200 km → 5–7 días a pie cargado
>   Alternativa: acceso a mar por vía Quito-Santo Domingo-Manta → 4–5 días
>
> Desde Guayaquil:
> → Mar: acceso inmediato (ciudad costera)
> → Salinas-Guaranda: ~250 km → 6–8 días a pie
>
> Desde Cuenca:
> → Mar (Machala): ~100 km → 3–4 días a pie
> → Salinas-Guaranda: ~250 km → 6–8 días a pie
>
> Desde Riobamba:
> → Salinas-Guaranda: ~80 km → 2–3 días a pie cargado
>   → La fuente de sal más accesible desde la sierra central
>
> Desde Puyo:
> → Saladeros Pastaza: < 50 km → 1–2 días
>   → Acceso a sal amazónica más eficiente que al mar o a Guaranda
>
> CONCLUSIÓN:
> Para la Sierra, Salinas-Guaranda es el punto estratégico de sal
> Para la Costa, el mar es inmediato
> Para Amazonía, los saladeros locales son la fuente
> La sal comercializada desde Guaranda llega a ferias de toda la Sierra
> → En precolapso: stockear sal y documentar la ruta a Guaranda
> ```

> [!info] 🔗 REFERENCIAS CRUZADAS
> - **NPE-A.2.1** — Evaporación solar de agua de mar (Costa)
> - **NPE-A.2.2** — Extracción en manantiales salinos de Sierra
> - **NPE-A.2.3** — Lixiviación de suelos y plantas halófitas
> - **NPE-A.2.4** — Saladeros amazónicos
> - **PC-A.2-CONS** — Consolidado completo de obtención y purificación
