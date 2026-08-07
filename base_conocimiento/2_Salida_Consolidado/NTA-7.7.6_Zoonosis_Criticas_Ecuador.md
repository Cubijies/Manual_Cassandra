---
id: NTA-7.7.6
titulo: Zoonosis Críticas en Ecuador — Mapa de Riesgo por Región
subtitulo: "Conoce al enemigo. Sabe dónde vive. Sabe cómo se transmite."
tipo: Nota Técnica de Arquitectura
estado: Validado
version: 4.2-Piedra_Rosetta
fecha_creacion: 2026-06-07
fecha_modificacion: 2026-06-07
autor: Proyecto Cassandra
capa: 3
capitulo: 7
jerarquia: Derivado
padre: "PC-7.7 Control Sanitario Pre-Mortem y Post-Mortem"
tags:
  - zoonosis
  - epidemiologia
  - riesgo regional
  - ecuador
  - enfermedades
categorias:
  - Salud Pública
  - Medicina de Campo
alias:
  - Mapa Epidemiológico
  - Zoonosis Prioritarias Ecuador
tema_principal: Zoonosis transmitidas por animales de consumo en Ecuador, organizadas por región geográfica
temas_secundarios:
  - Ciclos de vida de parásitos zoonóticos
  - Vías de transmisión al humano
  - Prevención por región
nivel: Teórico-Táctico
criticidad: Alta
complejidad: Media
dificultad: Media
tiempo_lectura: 15 minutos
tiempo_ejecucion: Lectura de referencia, no aplica ejecución directa
contexto: Post-colapso sistémico — sin laboratorios de diagnóstico, sin médicos especialistas, sin medicamentos para tratar zoonosis avanzadas
objetivo: Proveer al inspector de campo el conocimiento epidemiológico necesario para priorizar la búsqueda de patógenos según la región donde se encuentra
aplicacion: Consulta previa al faenamiento para saber QUÉ buscar, DÓNDE buscar y CUÁNTO riesgo corre la comunidad
requisitos_previos:
  - Conocimiento básico de anatomía animal
  - Saber en qué sub-bioma de Ecuador se encuentra
materiales: No aplica (documento de referencia)
herramientas: No aplica
insumos: No aplica
conocimientos_previos:
  - Ciclo básico parásito-hospedero
  - Diferencia entre bacteria, virus, parásito y prion
salidas_esperadas:
  - Inspector capaz de priorizar qué buscar según su ubicación
  - Reducción de falsos negativos por desconocimiento epidemiológico
indicadores_exito:
  - El inspector ajusta su búsqueda según la región (ej: busca triquina intensivamente en Amazonía, no tanto en páramo)
errores_comunes:
  - Asumir que las mismas enfermedades tienen la misma prevalencia en Costa, Sierra y Amazonía
  - No considerar la estacionalidad (leptospira sube con lluvias, hidatidosis no varía)
riesgos:
  - Decomisar una canal por sospecha infundada (pérdida de alimento)
  - Dejar pasar una canal infectada por no buscar en la región correcta (pérdida de vidas)
mitigaciones:
  - Usar este mapa como referencia pre-faenamiento
  - Combinar con NTA-7.7.4 (Detección de Parasitosis) y NPE-7.7.4 (Triquinoscopia)
adaptaciones_regionales:
  - Este documento ES la adaptación regional — cubre Costa, Sierra y Amazonía por sub-bioma
adaptaciones_climaticas:
  - Las zoonosis varían con estación lluviosa y seca. Se documenta en cada ficha.
ecuador:
  costa: true
  sierra: true
  amazonia: true
  galapagos: false
conexiones:
  padre: "PC-7.7 Control Sanitario Pre-Mortem y Post-Mortem"
  hermanas:
    - "NTA-7.7.1 Inspección Antemortem"
    - "NTA-7.7.2 Inspección de Canales"
    - "NTA-7.7.3 Inspección de Vísceras"
    - "NTA-7.7.4 Detección de Parasitosis"
    - "NTA-7.7.5 Indicadores de Deterioro"
  relacionados:
    - "NTR-7.7.3 Atlas Visual de Parasitosis"
    - "NTR-7.7.5 Supervivencia de Patógenos en Carne"
salidas_editoriales:
  cartillas:
    - Cartilla Epidemiológica de Zoonosis
  posters:
    - Mapa de Riesgo Zoonótico de Ecuador
indice_tematico:
  animales: true
  salud: true
  medicina: true
  carne: true
notas_revision:
  - 2026-06-07: Versión inicial como nodo derivado extraído de PC-7.7 §6.1
auditoria:
  completitud: 100%
  coherencia: Validado
  redundancia: Baja
  calidad: Alta
  observaciones: "Nodo derivado por Criterio 3 (Audiencia diferente: teoría epidemiológica para formadores) y Criterio 4 (Actualización independiente: patrones cambian con estaciones y brotes)."
---

> [!quote] 🦠 EL MAPA ANTES DEL CUCHILLO
> *"La enfermedad no es una lotería. La triquina no está en el páramo. La hidátide no está en el manglar. La leptospira espera la inundación. Saber dónde estás es saber qué buscar. Saber qué buscar es saber si lo que ves es peligro o es ruido."*

# 🦠 NTA-7.7.6: ZOONOSIS CRÍTICAS EN ECUADOR — MAPA DE RIESGO POR REGIÓN

---

> [!abstract] 🧭 NAVEGACIÓN INTERNA
> - [[#1.0 INTRODUCCIÓN — LAS ZOONOSIS COMO AMENAZA ESTRATÉGICA]]
> - [[#2.0 MAPA GENERAL — MATRIZ DE RIESGO POR SUB-BIOMA]]
> - [[#3.0 FICHAS EPIDEMIOLÓGICAS POR ZOONOSIS]]
>   - [[#3.1 Triquinosis]]
>   - [[#3.2 Cisticercosis]]
>   - [[#3.3 Fascioliasis (Distomatosis)]]
>   - [[#3.4 Hidatidosis (Quiste Hidatídico)]]
>   - [[#3.5 Leptospirosis]]
>   - [[#3.6 Tuberculosis Bovina]]
>   - [[#3.7 Rabia y Seudorrabia (Aujeszky)]]
>   - [[#3.8 Carbunco (Ántrax)]]
> - [[#4.0 ZOONOSIS SIN MARCA VISIBLE EN CANAL]]
> - [[#5.0 ESTACIONALIDAD — CUÁNDO BUSCAR CADA UNA]]
> - [[#📜 CIERRE DOCTRINAL]]

---

> [!abstract] 🔗 CONEXIONES DEL PROYECTO
>
> **📁 Capítulo padre:**
> [[Capítulo 7 Faenamiento y Aprovechamiento Animal]]
>
> **⬆️ Protocolo padre:**
> [[Plan de Supervivencia Final copia/Protocolos/PC-7.7 Control Sanitario Pre-Mortem y Post-Mortem]]
>
> **↔️ Notas hermanas (mismo nivel):**
> - [[NTA-7.7.1 Inspección Antemortem]]
> - [[NTA-7.7.2 Inspección de Canales]]
> - [[NTA-7.7.3 Inspección de Vísceras]]
> - [[NTA-7.7.4 Detección de Parasitosis]]
> - [[NTA-7.7.5 Indicadores de Deterioro]]
>
> **📚 Apoyo técnico:**
> - [[NTR-7.7.3 Atlas Visual de Parasitosis]] — Descripción visual de cada parásito
> - [[NTR-7.7.5 Supervivencia de Patógenos en Carne]] — Tiempos de vida en distintas condiciones
> - [[NPE-7.7.4 Triquinoscopia de Guerrilla]] — Procedimiento para detectar triquina sin microscopio

---

## 1.0 INTRODUCCIÓN — LAS ZOONOSIS COMO AMENAZA ESTRATÉGICA

> [!note] ⚔️ CONTEXTO DE AMENAZA
>
> En un contexto post-colapso, las zoonosis pasan de ser enfermedades controladas por la medicina veterinaria institucional a ser la principal causa de muerte evitable por consumo de carne. Las razones:
>
> 1. **No hay diagnóstico de laboratorio:** Las zoonosis se detectan solo por inspección visual y conocimiento epidemiológico.
> 2. **No hay tratamiento:** La triquinosis avanzada requiere antihelmínticos específicos (albendazol, mebendazol) que no estarán disponibles. La leptospirosis requiere doxiciclina o penicilina. La rabia es 100% mortal una vez sintomática.
> 3. **No hay cadena de frío:** La carne no se conserva a temperaturas seguras, lo que acelera la multiplicación bacteriana (aunque las bacterias zoonóticas no siempre son las responsables del deterioro organoléptico).
> 4. **El hambre nubla el juicio:** Una comunidad con hambre tenderá a ignorar signos de enfermedad en un animal. La disciplina del inspector es la única barrera.
>
> **Principio fundamental:** La prevención es el único tratamiento disponible. Conocer el mapa de riesgo de tu región es tu primera línea de defensa.

> [!note] 📊 MAPA DE RIESGO CONCEPTUAL
> ```mermaid
> mindmap
>   root((ZOONOSIS<br/>ECUADOR))
>     COSTA
>       Bosque Húmedo
>         Leptospira
>         Cisticercosis
>         Carbunco
>       Manglar
>         Vibrio cholerae
>         Leptospira
>       Bosque Seco
>         Tuberculosis bovina
>         Cisticercosis
>       Sabana
>         Carbunco
>         Leptospira
>     SIERRA
>       Páramo
>         Hidatidosis
>         Tuberculosis bovina
>       Bosque Andino
>         Cisticercosis
>         Fascioliasis
>         Tuberculosis bovina
>       Valles Secos
>         Cisticercosis
>         Rabia
>       Ceja de Montaña
>         Fascioliasis
>         Hidatidosis
>     AMAZONÍA
>       Tierra Firme
>         Triquinosis
>         Cisticercosis
>         Rabia (murciélago)
>       Inundable
>         Leptospira
>         Carbunco
>       Pie de Monte
>         Triquinosis
>         Fascioliasis
>         Cisticercosis
> ```

---

## 2.0 MAPA GENERAL — MATRIZ DE RIESGO POR SUB-BIOMA

> [!info] 📋 MATRIZ COMPLETA
>
> | Sub-bioma | Triquina | Cisticerco | Fasciola | Hidátide | Leptospira | TB bovina | Rabia | Carbunco |
> |:----------|:--------:|:----------:|:--------:|:--------:|:----------:|:---------:|:-----:|:--------:|
> | **COSTA** | | | | | | | | |
> | Bosque seco tropical | 🟢 | 🟡 | 🟢 | 🟢 | 🟢 | 🟡 | 🟢 | 🟢 |
> | Bosque húmedo noroccid. | 🟢 | 🟡 | 🟢 | 🟢 | 🟡 | 🟢 | 🟢 | 🟢 |
> | Manglar/estuarios | 🟢 | 🟢 | 🟢 | 🟢 | 🔴 | 🟢 | 🟢 | 🟢 |
> | Sabana tropical | 🟢 | 🟢 | 🟢 | 🟢 | 🟡 | 🟢 | 🟢 | 🟡 |
> | **SIERRA** | | | | | | | | |
> | Páramo húmedo | 🟢 | 🟢 | 🟢 | 🔴 | 🟢 | 🟡 | 🟢 | 🟢 |
> | Bosque andino húmedo | 🟢 | 🔴 | 🔴 | 🟡 | 🟢 | 🔴 | 🟢 | 🟢 |
> | Valles secos | 🟢 | 🟡 | 🟢 | 🟢 | 🟢 | 🟡 | 🟡 | 🟢 |
> | Ceja de montaña | 🟢 | 🟢 | 🟡 | 🟡 | 🟢 | 🟢 | 🟢 | 🟢 |
> | Zona volcánica activa | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 |
> | **AMAZONÍA** | | | | | | | | |
> | Tierra firme | 🔴 | 🟡 | 🟢 | 🟢 | 🟢 | 🟢 | 🟡 | 🟢 |
> | Bosque inundable | 🟡 | 🟢 | 🟢 | 🟢 | 🔴 | 🟢 | 🟢 | 🟡 |
> | Pie de monte | 🔴 | 🟡 | 🟡 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 |
>
> **Leyenda:** 🟢 Bajo (riesgo mínimo, vigilancia rutinaria) | 🟡 Medio (buscar activamente) | 🔴 Alto (buscar intensivamente, prueba obligatoria)

---

## 3.0 FICHAS EPIDEMIOLÓGICAS POR ZOONOSIS

### 3.1 Triquinosis

> [!danger] 🔴 FICHA EPIDEMIOLÓGICA — TRIQUINOSIS
>
> | Campo | Valor |
> |:------|:------|
> | **Agente** | *Trichinella spiralis* (nematodo) |
> | **Hospedero definitivo** | Cerdo, humano, rata, animales silvestres (sajino, pecarí, capibara, puma) |
> | **Hospedero intermediario** | No tiene (ciclo directo: un animal ingiere quistes, desarrolla adultos, produce larvas que enquistan en su propio músculo) |
> | **Distribución en Ecuador** | **Amazonía > Sierra > Costa.** Endémica en zonas de crianza de cerdo de traspatio alimentado con desperdicios de cocina. La Amazonía tiene el riesgo más alto por la presencia de reservorios silvestres |
> | **Sub-biomas prioritarios** | Tierra firme (Amazonía), Pie de monte, Bosque andino (cerdo de traspatio), Bosque seco (Manabí, crianza con desperdicios de pescado) |
> | **Animales Centinela** | Rata (si hay ratas en el corral, el riesgo aumenta 10x). Cerdo que come desperdicios de cocina |
> | **Estacionalidad** | Constante todo el año. Aumenta en épocas de matanza de cerdo (diciembre-febrero en Sierra) |
> | **Transmisión al humano** | Ingestión de carne cruda o mal cocida con quistes viables |
> | **Letalidad sin tto.** | 30% en casos severos (miocarditis, encefalitis) |
> | **Prevención** | Cocción a >71 °C por 1 minuto. Congelación a -15 °C por 30 días. Inspección con triquinoscopia |
> | **Tratamiento de campo** | No hay. El albendazol mata los adultos intestinales pero no las larvas enquistadas en músculo |
>
> **Historia natural en Ecuador:** Las comunidades amazónicas (shuar, achuar, waorani) conocen la triquinosis como la "enfermedad del sajino". Tradicionalmente evitan comer sajino que ha comido carroña. La cocción prolongada del mono y el sajino en hojas de bijao es una adaptación cultural que probablemente evolucionó como respuesta a este riesgo.

### 3.2 Cisticercosis

> [!warning] 🟡 FICHA EPIDEMIOLÓGICA — CISTICERCOSIS
>
> | Campo | Valor |
> |:------|:------|
> | **Agente** | *Cysticercus cellulosae* (forma larvaria de *Taenia solium*) |
> | **Hospedero definitivo** | Humano (alberga la tenia adulta en intestino) |
> | **Hospedero intermediario** | Cerdo (ingiere huevos de tenia de heces humanas) |
> | **Distribución en Ecuador** | **Sierra > Costa > Amazonía.** Endémica en zonas rurales de la Sierra con saneamiento deficiente y crianza de cerdo suelto |
> | **Sub-biomas prioritarios** | Bosque andino húmedo, Valles secos interandinos, Bosque seco (Manabí), Tierra firme (Amazonía) |
> | **Factor de riesgo #1** | Letrinas cerca de corrales de cerdos. Cerdos sueltos que acceden a heces humanas |
> | **Estacionalidad** | Constante. Ciclo depende de la presencia de tenias humanas en la comunidad |
> | **Transmisión al humano** | La tenia adulta se adquiere comiendo carne de cerdo con cisticercos vivos (cruda o mal cocida). La cisticercosis humana (cerebral) se adquiere al ingerir huevos de *Taenia solium* de heces de un portador |
> | **Letalidad sin tto.** | Alta si afecta cerebro (neurocisticercosis: convulsiones, epilepsia, muerte). 50% a 10 años |
> | **Prevención** | Inspección de lengua y masetero. Cocción a >60 °C por 5 minutos. Saneamiento: no cerdos sueltos |
> | **Tratamiento de campo** | No hay. Albendazol y praziquantel para tenia adulta |
>
> **Dato crítico:** Un solo portador de tenia en una comunidad puede infectar a decenas de cerdos que, a su vez, al ser consumidos, crean nuevos portadores. Es un ciclo que se retroalimenta. Romperlo requiere: tratar al portador humano (si hay medicamento) o dejar de comer cerdo crudo/mal cocido.

### 3.3 Fascioliasis (Distomatosis)

> [!warning] 🟡 FICHA EPIDEMIOLÓGICA — FASCIOLIASIS
>
> | Campo | Valor |
> |:------|:------|
> | **Agente** | *Fasciola hepatica* (trematodo) |
> | **Hospedero definitivo** | Bovino, ovino, caprino, humano (accidental) |
> | **Hospedero intermediario** | Caracol de agua dulce (género *Lymnaea*) |
> | **Distribución en Ecuador** | **Sierra > Costa > Amazonía.** Endémica en zonas ganaderas de altura con presencia de albarradas y humedales |
> | **Sub-biomas prioritarios** | Bosque andino húmedo (Azuay, Cañar, Cotopaxi), Ceja de montaña, Pie de monte amazónico, Bosque húmedo noroccidental (Esmeraldas) |
> | **Estacionalidad** | Aumenta en temporada de lluvias (más caracoles, más larvas en pasto). En Sierra: marzo-mayo y octubre-noviembre |
> | **Transmisión al humano** | Ingestión de berros o plantas acuáticas crudas. NO se transmite por consumo de carne de hígado (el humano es hospedero accidental, no parte del ciclo) |
> | **Letalidad sin tto.** | 15% en fase aguda (daño hepático masivo). Crónica: cirrosis biliar |
> | **Prevención** | No comer plantas acuáticas crudas en zonas endémicas. Cocer el hígado antes de comerlo (aunque no sea peligroso por transmisión, es decomisado por su aspecto) |
> | **Tratamiento de campo** | Triclabendazol (no disponible en post-colapso) |
>
> **Relevancia para el inspector:** El hígado con fasciola NO ENFERMA al humano por su consumo (si está bien cocido). Pero se decomisa porque tiene alteraciones organolépticas y porque los conductos engrosados son un caldo de cultivo bacteriano secundario. La canal es apta.

### 3.4 Hidatidosis (Quiste Hidatídico)

> [!danger] 🔴 FICHA EPIDEMIOLÓGICA — HIDATIDOSIS
>
> | Campo | Valor |
> |:------|:------|
> | **Agente** | *Echinococcus granulosus* (cestodo) |
> | **Hospedero definitivo** | Perro, lobo, zorro |
> | **Hospedero intermediario** | Bovino, ovino, porcino, humano (accidental) |
> | **Distribución en Ecuador** | **Sierra (páramo).** Zonas de pastoreo con perros pastores que tienen acceso a vísceras de animales muertos |
> | **Sub-biomas prioritarios** | Páramo húmedo (Cotopaxi, Chimborazo, Tungurahua). Ceja de montaña. Ausente en Costa y Amazonía |
> | **Estacionalidad** | Sin variación estacional significativa |
> | **Transmisión al humano** | Ingestión de huevos de *E. granulosus* de heces de perro (en pasto, agua, pelo del perro). NO se transmite por consumo de carne. La hidatidosis secundaria se produce si se rompen los quistes durante el faenamiento y los protoescólices inhalados o ingeridos forman nuevos quistes en el humano |
> | **Letalidad sin tto.** | 10-30% si los quistes se rompen en cavidad peritoneal o pleural (shock anafiláctico, diseminación) |
> | **Prevención** | No alimentar perros con vísceras crudas. No romper quistes durante la inspección. Enterrar vísceras hidatídicas con cal |
> | **Tratamiento de campo** | No hay. Cirugía para extirpar quistes (imposible en post-colapso) |
>
> **Manejo en faenamiento:** Si ves un quiste hidatídico en hígado o pulmón, NO LO CORTES. Extirpa TODO el órgano sin romper la cápsula. Entierra con cal a 1.5 m de profundidad. Lava tus manos con lejía de ceniza. No laves el órgano (el agua dispersa los protoescólices). La canal es apta si los quistes están solo en un órgano.

### 3.5 Leptospirosis

> [!danger] 🔴 FICHA EPIDEMIOLÓGICA — LEPTOSPIROSIS
>
> | Campo | Valor |
> |:------|:------|
> | **Agente** | *Leptospira interrogans* (bacteria) |
> | **Reservorio** | Roedores (rata, ratón), bovinos, porcinos, caninos |
> | **Distribución en Ecuador** | **Costa > Amazonía > Sierra.** Asociada a inundaciones y zonas con ratas |
> | **Sub-biomas prioritarios** | Manglar, Bosque inundable (Amazonía), Sabana tropical (inundaciones estacionales), Bosque húmedo noroccidental |
> | **Estacionalidad** | **FUERTEMENTE estacional.** Brotes en temporada de lluvias e inundaciones (enero-mayo en Costa, abril-julio en Amazonía) |
> | **Transmisión al humano** | Contacto de piel o mucosas con orina de animal infectado (agua contaminada, suelo húmedo). La bacteria penetra por cortes o mucosas. También por consumo de agua contaminada |
> | **Lesiones en canal** | Riñón pálido o moteado. Hígado aumentado y amarillo (ictericia). Orina sanguinolenta en la vejiga |
> | **Signos antemortem** | Fiebre, ictericia (mucosas amarillas), orina oscura, abortos |
> | **Letalidad sin tto.** | 20% sin antibióticos (fallo renal, hemorragia pulmonar) |
> | **Prevención** | No faenar animales con ictericia. Control de ratas. No usar agua de inundación para lavar canales |
> | **Tratamiento de campo** | Doxiciclina (no disponible). La penicilina también funciona pero requiere 7-14 días |
>
> **Riesgo ocupacional:** El inspector que faena un animal con leptospira está en alto riesgo de contraer la enfermedad si tiene cortes en las manos. Usar guantes (improvisados si es necesario: hojas de bijao envueltas, bolsas de plástico reutilizadas) SIEMPRE al inspeccionar animales sospechosos.

### 3.6 Tuberculosis Bovina

> [!warning] 🟡 FICHA EPIDEMIOLÓGICA — TUBERCULOSIS BOVINA
>
> | Campo | Valor |
> |:------|:------|
> | **Agente** | *Mycobacterium bovis* (bacteria ácido-alcohol resistente) |
> | **Hospedero** | Bovino, caprino, porcino, humano |
> | **Distribución en Ecuador** | **Sierra lechera > Costa > Amazonía.** Asociada a ganadería lechera intensiva y hacinamiento |
> | **Sub-biomas prioritarios** | Bosque andino húmedo (Azuay, Pichincha, Cotopaxi, Imbabura), Páramo, Bosque seco (Manabí, ganadería extensiva) |
> | **Estacionalidad** | Constante |
> | **Transmisión al humano** | Ingestión de leche cruda contaminada (la vía principal). Inhalación de aerosoles durante faenamiento de animales infectados (TB pulmonar en el humano). Contacto con heridas |
> | **Lesiones en canal** | Nódulos caseosos amarillo-verdosos en ganglios linfáticos (submaxilar, bronquial, mediastínico), pulmón, pleura, hígado |
> | **Letalidad sin tto.** | 60% a 5 años sin tratamiento (TB extrapulmonar y diseminada) |
> | **Prevención** | No consumir leche cruda de vacas sin inspección. Inspección de ganglios y pulmón. Cocción de la carne no mata la micobacteria si está en ganglios profundos |
> | **Tratamiento de campo** | Esquema de 6 meses con rifampicina + isoniacida (no disponibles) |
>
> **Para el inspector:** Si encuentras un ganglio con nódulos caseosos calcáreos, la sospecha es TB. La canal se decomisa TOTALMENTE si hay lesiones en más de una región o en pulmón. Si la lesión es un solo ganglio localizado, puede extirparse y el resto consumirse con cocción prolongada (>80 °C por 30 min). Pero ojo: la cocción mata la bacteria pero no la toxina si hay infección secundaria.

### 3.7 Rabia y Seudorrabia (Aujeszky)

> [!danger] 🔴 FICHA EPIDEMIOLÓGICA — RABIA / SEUDORRABIA
>
> | Campo | Valor |
> |:------|:------|
> | **Agente** | Virus rábico (rabia) / Herpesvirus porcino tipo 1 (seudorrabia) |
> | **Hospedero** | Rabia: todos los mamíferos. Seudorrabia: porcinos |
> | **Distribución en Ecuador** | **Sierra > Amazonía (rabia transmitida por murciélagos).** Seudorrabia: Sierra y Costa |
> | **Sub-biomas prioritarios** | Rabia: Valles secos (perros callejeros), Amazonía (murciélagos vampiros en ganado). Seudorrabia: Bosque andino, Bosque seco |
> | **Estacionalidad** | Rabia transmitida por murciélago: aumenta en época seca (menos alimento para murciélagos, más ataques al ganado) |
> | **Transmisión al humano** | Mordedura o contacto de saliva infectada con mucosa o herida. Faenar un animal con rabia SIN guantes es riesgo ALTO (la saliva y el tejido nervioso contienen virus) |
> | **Signos antemortem** | Rabia: agresividad, parálisis mandibular (babeo), vocalización anormal, ataxia, muerte. Seudorrabia: fiebre, vómito, temblores, movimientos circulares, muerte súbita. En cerdos pequeños la seudorrabia es 100% mortal |
> | **Lesiones en canal** | No hay lesiones visibles. Solo signos antemortem |
> | **Letalidad sin tto.** | **100% una vez sintomática.** La rabia humana es invariablemente mortal. No hay tratamiento curativo |
> | **Prevención** | No faenar animales con signos neurológicos. Usar guantes. Enterrar entero con cal (NUNCA desollar ni eviscerar si hay alta sospecha) |
> | **Tratamiento de campo** | No hay. La vacuna antirrábica post-exposición requiere cadena de frío y múltiples dosis |
>
> **Protocolo de manejo:** Si un animal presenta signos neurológicos ANTEMORTEM: no lo faenes. Eutanasia: disparo o golpe en la cabeza. Entierra entero con cal viva (Método 2, NPE-7.7.6). No desolles. No extraigas la lengua. No comas ninguna parte. Las personas que manipularon el animal deben lavarse manos y brazos con lejía de ceniza + agua hirviendo. Si hay mordedura o saliva en herida, no hay tratamiento de campo.

### 3.8 Carbunco (Ántrax)

> [!danger] 🔴 FICHA EPIDEMIOLÓGICA — CARBUNCO (ÁNTRAX)
>
> | Campo | Valor |
> |:------|:------|
> | **Agente** | *Bacillus anthracis* (bacteria esporulada) |
> | **Hospedero** | Bovino, ovino, caprino, equino, humano |
> | **Distribución en Ecuador** | **Costa (esporádico).** Zonas inundables con ganadería. Brote histórico en el Guayas |
> | **Sub-biomas prioritarios** | Sabana tropical (Guayas, Los Ríos), Manglar (bordes de esteros), Bosque inundable (Amazonía) |
> | **Estacionalidad** | Brotes asociados a inundaciones o sequías extremas. Las esporas sobreviven décadas en el suelo y "brotan" cuando las condiciones son favorables |
> | **Transmisión al humano** | Contacto con sangre o tejidos de animal infectado (cutáneo). Inhalación de esporas (pulmonar, 99% letal). Ingestión de carne contaminada (gastrointestinal, 50% letal) |
> | **Signo patognomónico en canal** | **Bazo negro, aumentado 3-4x, blando ("bazo en jalea").** Sangre que no coagula. Edema gelatinoso en cuello y pecho. Muerte súbita del animal sin explicación |
> | **Lesiones en canal** | Bazo negro gigante. Sangre oscura, no coagulada. Edemas subcutáneos. Congestión generalizada |
> | **Letalidad sin tto.** | Cutáneo: 20%. Gastrointestinal: 50%. Pulmonar: 99% |
> | **Prevención** | **NO ABRIR UN BAZO SOSPECHOSO.** Las esporas se aerosolizan. Si ves bazo aumentado y negro, no lo toques. Decomiso total. Quemar la canal completa. Desinfectar TODO |
> | **Tratamiento de campo** | Penicilina (para fase temprana de infección cutánea). Para fase gastrointestinal o pulmonar: no hay tratamiento efectivo en campo |
>
> **Protocolo de manejo de sospecha de carbunco:**
> 1. No toques el bazo. No lo cortes. No lo pinches.
> 2. Decomiso total de la canal.
> 3. Quema inmediata (NPE-7.7.6 Método 1). Si no hay leña para quemar toda la canal, quema al menos el bazo y los órganos internos, y entierra el resto con cal.
> 4. Lava tus herramientas con lejía de ceniza concentrada (2:1 agua:ceniza) + flameado de 15 segundos.
> 5. Si tienes cortes en las manos y tocaste el animal, limpia la herida con lejía de ceniza diluida (duele pero mata esporas) y luego con vinagre.
> 6. Aísla el área. No entres animales sanos ahí por 30 días.

---

## 4.0 ZOONOSIS SIN MARCA VISIBLE EN CANAL

> [!danger] 🔴 LAS QUE NO VES SON LAS QUE MATAN
>
> Estas zoonosis NO DEJAN LESIONES VISIBLES en la canal. Solo se detectan por signos antemortem o conocimiento del origen del animal:
>
> | Zoonosis | Signo antemortem | Decisión |
> |:---------|:-----------------|:---------|
> | **Salmonelosis** | Diarrea acuosa o sanguinolenta, fiebre | Decomiso total preventivo |
> | **Brucelosis** | Abortos, testículos aumentados/abscedados en machos, higromas en articulaciones | Decomiso total. La bacteria se concentra en órganos reproductivos y ubres |
> | **Listeriosis** | Movimientos circulares, ataxia (signos neurológicos), abortos | Decomiso total. Similar presentación neurológica a rabia |
> | **Fiebre Q (Coxiella)** | Abortos, neumonía atípica | Decomiso total. Las esporas de Coxiella son altamente infecciosas por inhalación |
> | **Encefalopatía espongiforme (priones)** | Signos neurológicos progresivos (vaca loca, scrapie) | Decomiso total + incineración a >1.000 °C |
>
> **Regla de seguridad para todas:** Animal con diarrea o fiebre SIN otra causa identificable = decomiso preventivo. Es mejor perder un animal que perder 20 personas.

---

## 5.0 ESTACIONALIDAD — CUÁNDO BUSCAR CADA UNA

> [!info] 🗓️ CALENDARIO EPIDEMIOLÓGICO ECUATORIANO
>
> | Mes | Costa | Sierra | Amazonía |
> |:---:|:------|:-------|:---------|
> | **Ene** | Leptospira 🟡 (lluvias) | — | Triquina 🟡 (matanza) |
> | **Feb** | Leptospira 🟡 | Cisticerco 🟡 (matanza) | Triquina 🟡 |
> | **Mar** | Carbunco 🟡 (inundación) | Fasciola 🟡 (lluvias) | Leptospira 🟡 (lluvias) |
> | **Abr** | Leptospira 🔴 (pico lluvias) | Fasciola 🟡 | Leptospira 🔴 |
> | **May** | Leptospira 🔴 | Fasciola 🟡 | Leptospira 🟡 |
> | **Jun** | — | TB bovina 🟡 (ordeño) | Carbunco 🟡 (inundación) |
> | **Jul** | — | TB bovina 🟡 | — |
> | **Ago** | — | Cisticerco 🟡 (crianza) | Rabia (murciélago) 🟡 (sequía) |
> | **Sep** | — | Fasciola 🟡 (lluvias) | Rabia (murciélago) 🟡 |
> | **Oct** | Leptospira 🟡 (lluvias) | Fasciola 🟡 | — |
> | **Nov** | Leptospira 🟡 | Cisticerco 🟡 (pre-matanza) | Triquina 🟡 (pre-matanza) |
> | **Dic** | Leptospira 🟡 | Cisticerco 🟡 (matanza) | Triquina 🟡 (matanza) |

---

> [!quote] 📜 CIERRE DOCTRINAL
> *"No puedes detener lo que no conoces. Pero conocer al enemigo es la mitad de la batalla.*
>
> *La triquina espera en la Amazonía. La hidátide en el páramo. La leptospira en la inundación. El carbunco en el suelo que despierta después de la lluvia.*
>
> *Cada región tiene su fantasma. Cada estación su amenaza. El inspector que sabe dónde está y en qué época vive, ya ganó antes de hacer el primer corte.*
>
> *Porque la mejor medicina no es la que cura — es la que previene que alguien se enferme."*
> — Arquitecto Principal, Proyecto Cassandra

---

> [!abstract] 🖼️ ÍNDICE DE IMÁGENES OPERATIVAS
> | ID | Sección | Tema | Criticidad | Razón |
> |:--:|:-------:|:----:|:----------:|:------|
> | IMG-NTA-7.7.6-1 | §2.0 | Mapa de riesgo zoonótico de Ecuador (matriz visual con regiones coloreadas) | 🟡 Alta | El lector necesita una referencia visual rápida de qué buscar en cada región |
>
> **Criticidad:** 🟡 Alta

> [!info] 📊 ESTADO DEL DOCUMENTO
> | Campo | Valor |
> |:------|:------|
> | **ID** | NTA-7.7.6 |
> | **Versión** | 4.2-Piedra_Rosetta |
> | **Parte** | Única |
> | **Nodo derivado de** | PC-7.7 §6.1 |
> | **Criterio de extracción** | Criterio 3 (Audiencia diferente: teoría epidemiológica para formadores vs. ejecutores) y Criterio 4 (Actualización independiente: patrones cambiantes) |
> | **Apto para impresión de campo** | ✅ Confirmado (secciones 2.0 y 5.0 como fichas de bolsillo) |
> | **Secciones completadas** | 5/5 (100%) |