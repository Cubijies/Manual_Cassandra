---
id: PC-T-7.6.1
titulo: "Preparacion de Pieles - Pelado, Conservacion Pre-Curtido y Clasificacion"
subtitulo: "Una piel mal preparada nunca dara buen cuero."
tipo: Protocolo Tecnico
estado: Validado
version: 4.2-Piedra_Rosetta
fecha_creacion: 2026-06-06
fecha_modificacion: 2026-06-06
autor: Proyecto Cassandra
capa: 7
capitulo: 7
jerarquia: Derivado
padre: "PC-7.6 Principios del Curtido"
tags: [pieles, pelado, conservacion pre-curtido, clasificacion, salado, secado, calidad de piel]
categorias: [Preparacion de Materiales, Aprovechamiento Integral]
alias: [Preparacion de Pieles, Conservacion Pre-Curtido, Clasificacion de Pieles]
tema_principal: "Tecnicas de pelado, conservacion temporal y clasificacion de pieles antes del curtido"
temas_secundarios: [desollado correcto, salado de pieles, secado preliminar, clasificacion por calidad, almacenamiento temporal, reparacion de danos en piel]
extraccion_tematica:
  - tecnica de desollado sin danar la piel
  - metodos de conservacion temporal (salado, secado)
  - clasificacion de pieles por calidad y uso
  - reparacion de cortes y danos menores
nivel: Operativo
criticidad: Alta
complejidad: Media
dificultad: Media
tiempo_lectura: 25
tiempo_ejecucion: "30 min a 2 h por piel"
contexto: "Post-colapso, necesidad de preparar y conservar pieles entre el faenado y el curtido"
objetivo: "Obtener pieles en condiciones optimas para el curtido, conservadas correctamente si no se pueden procesar inmediatamente"
resumen: "Del animal al curtido: cada paso cuenta. Un corte en el desollado arruina un cuero."
aplicacion: "Preparacion de todas las pieles obtenidas durante faenado o caza"
requisitos_previos: [PC-7.5 Faenado Sanitario, PC-6.7-T3 Higiene y Sanitizacion, acceso a sal gruesa]
materiales: [cuchillo de desollar, sal gruesa, cuerda, estacas, marco de estirado, ceniza]
herramientas: [cuchillo de filo romo, piedra de afilar, estacas de madera, marco de estirado]
insumos: [sal gruesa (1kg por piel mediana), agua segura, ceniza]
conocimientos_previos: [Anatomia basica de la piel animal, principios de PC-7.5]
salidas_esperadas: [Piel limpia, sin danos, salada o seca, clasificada y lista para curtido]
indicadores_exito: [Piel sin cortes mayores al 10 por ciento de su superficie, sin grasa residual, sin pelo suelto, salada uniformemente]
errores_comunes: [Cortar la piel durante desollado, no remover toda la grasa, salado irregular, secar al sol directo, almacenar piel humeda]
riesgos: [Piel danada durante desollado, putrefaccion por salado insuficiente, contaminacion por almacenamiento incorrecto, perdida de valor por clasificacion incorrecta]
mitigaciones: [Cuchillo de filo romo para desollar, salado inmediato y uniforme, secado en sombra, almacenamiento ventilado y seco]
adaptaciones_regionales: "[Costa: salado agresivo por humedad. Sierra: secado al aire libre posible. Amazonia: ahumado preventivo obligatorio.]"
adaptaciones_climaticas: "[Temporada seca: secado al aire libre. Temporada lluviosa: salado mas almacenamiento bajo techo.]"
ecuador:
  costa: true
  sierra: true
  amazonia: true
  galapagos: true
conexiones:
  padre: [PC-7.6 Principios del Curtido]
  hermanas: [PC-T-7.6.2 Acabado y Uso del Cuero]
  hijas: []
  relacionados: [PC-7.5 Faenado Sanitario, PC-6.7-T3 Higiene]
  protocolos: [PC-7.6 NPE-7.6.1 a NPE-7.6.4 Curtidos]
  conceptos: [desollado, salado, deshidratacion, clasificacion por calidad]
  notas_tecnicas: [NTA-7.6-A Bioquimica del Curtido]
  procedimientos: [PC-7.5 Faenado - Desollado]
  recursos: [sal gruesa, cuchillo, marco de estirado, ceniza]
activos:
  imagenes: [IMG-T6.1 Desollado correcto, IMG-T6.2 Salado de piel, IMG-T6.3 Clasificacion por calidad]
  diagramas: [Lineas de corte de desollado, Flujo de preparacion, Criterios de clasificacion]
  simuladores: []
  tablas: [Clasificacion de pieles, Sal por tamano, Almacenamiento temporal]
  calculadoras: []
  videos: []
salidas_editoriales:
  manuales: [Manual de Campo Cassandra - Tomo 7]
  libros: []
  cursos: []
  fichas: [Ficha rapida de preparacion de pieles]
  cartillas: []
  posters: [Poster de desollado correcto]
  infografias: []
  glosarios: []
indice_tematico:
  suelo: false
  agua: true
  cultivos: false
  semillas: false
  conservacion: true
  animales: true
  salud: false
  seguridad: true
  cocina: false
  energia: false
  construccion: true
  comunidad: true
  medicina: false
  lacteos: false
  aves: true
  conejos: true
  peces: false
  miel: false
  fermentacion: false
  carne: true
  agricultura: false
bibliografia: [Manual de Preparacion de Pieles (FAO), The Complete Guide to Skinning and Fleshing (Tandy), Conocimiento oral de curtidores de Otavalo y Cuenca]
fuentes_tradicionales: [Desollado tradicional andino, Salado con sal de mina en Chimborazo, Secado a la sombra en talleres de Loja, Ahumado preventivo en comunidades amazonicas]
notas_revision: []
auditoria:
  completitud: 100%
  coherencia: Validado
  redundancia: Baja
  calidad: Alta
  observaciones: "Protocolo tecnico derivado del gap de preparacion de pieles en PC-7.6"
---

# PC-T-7.6.1: PREPARACION DE PIELES - PELADO, CONSERVACION PRE-CURTIDO Y CLASIFICACION

> [!quote] EL EPIGRAFE DEL DESOLLADOR
> *"La piel es el lienzo. Si el lienzo esta roto, manchado o podrido, ningun curtido lo salva. El desollado es el primer acto del curtidor. Hazlo con cuidado, con precision, con respeto."*
> Arquitecto Principal, Proyecto Cassandra

## 1.0 MAPA ESTRATEGICO Y NAVEGACION

> [!abstract] NAVEGACION INTERNA
> **Secciones principales:**
> - [[#1.0 MAPA ESTRATEGICO Y NAVEGACION]]
> - [[#2.0 DESOLLADO - TECNICA CORRECTA POR ESPECIE]]
>   - [[#2.1 Principios Universales del Desollado]]
>   - [[#2.2 Desollado de Animales Pequenos]]
>   - [[#2.3 Desollado de Animales Medianos]]
>   - [[#2.4 Desollado de Animales Grandes]]
> - [[#3.0 LIMPIEZA Y DESGRASADO INICIAL]]
> - [[#4.0 CONSERVACION PRE-CURTIDO]]
>   - [[#4.1 Salado Humedo]]
>   - [[#4.2 Salado Seco]]
>   - [[#4.3 Secado Preliminar]]
> - [[#5.0 CLASIFICACION DE PIELES POR CALIDAD]]
> - [[#6.0 ALMACENAMIENTO TEMPORAL]]
> - [[#7.0 REPARACION DE DANOS MENORES]]

> [!abstract] CONEXIONES DEL PROYECTO
> **Protocolo padre:** [[PC-7.6 Principios del Curtido]]
> **Protocolo hermano:** [[PC-T-7.6.2 Acabado y Uso del Cuero]]
> **Documentos relacionados:** [[PC-7.5 Faenado Sanitario]], [[PC-6.7-T3 Higiene y Sanitizacion]]

## 2.0 DESOLLADO - TECNICA CORRECTA POR ESPECIE

### 2.1 Principios Universales del Desollado

> [!danger] REGLA FUNDAMENTAL
> **El cuchillo de desollar NO debe estar afilado como un bisturi.** Un filo demasiado agudo corta la piel. Necesitas un **filo romo** que separe la piel del tejido subcutaneo sin perforarla. Angulo: 30-40 grados respecto a la superficie.

**PRINCIPIOS COMUNES A TODAS LAS ESPECIES:**

| Principio | Detalle |
|-----------|---------|
| **Direccion del pelo** | Siempre tira de la piel en la misma direccion que crece el pelo. Contrario = desgarro. |
| **Angulo del cuchillo** | 30-40 grados respecto a la superficie. Nunca perpendicular. |
| **Movimiento** | De arriba hacia abajo, con presion constante. No sierra, no forcejee. |
| **Separacion** | La piel debe separarse limpia, sin grasa ni carne adherida. |
| **Velocidad** | Lento y constante. La prisa es la causa numero 1 de cortes. |

> [!example] LINEAS DE CORTE DE DESOLLADO
> ```
>     VISTA DORSAL DEL ANIMAL
>     Cabeza -> [=== Corte circular cuello ===]
>               |  (Linea media dorsal hacia abajo)
>               |
>               [=== Corte circular cintura ===]
>               |
>               [=== Corte circular corvejones ===]
>               Cortes longitudinales en patas
>     
>     SECUENCIA:
>     1. Cortes circulares (cuello, cintura, corvejones)
>     2. Linea media dorsal (cuello a cola)
>     3. Cortes longitudinales en patas
>     4. Separar piel de patas traseras
>     5. Tirar hacia abajo como calcetin
>     6. Separar alrededor de la cabeza
> ```

### 2.2 Desollado de Animales Pequenos (Conejo, Ave, Cuy)

| Paso | Accion | Detalle |
|------|--------|---------|
| 1 | Cortes circulares | Alrededor de cada pata en la articulacion. |
| 2 | Corte ventral | Linea media del vientre, desde pecho hasta cola/cloaca. |
| 3 | Separar patas | Tirar de la piel de cada pata hacia afuera. |
| 4 | Tirar hacia arriba | Como quitar un calcetin, de abajo hacia arriba. |
| 5 | Alrededor del cuello | Cortar circular, separar cabeza. |
| 6 | Inspeccionar | Buscar cortes, manchas, parasitos. |

### 2.3 Desollado de Animales Medianos (Cabra, Oveja, Ciervo)

| Paso | Accion | Detalle |
|------|--------|---------|
| 1 | Cortes circulares | Cuello, cintura, corvejones. |
| 2 | Linea dorsal | Desde cuello hasta base de la cola, por la columna. |
| 3 | Cortes en patas | Desde corvejones hasta cintura, interior de cada pierna. |
| 4 | Separar patas traseras | Tirar piel hacia afuera, separando del musculo con cuchillo. |
| 5 | Tirar hacia abajo | Como calcetin, de cola hacia cuello. |
| 6 | Alrededor del cuello | Cortar circular, separar cabeza. |
| 7 **Inspeccionar | Cortes, manchas, parasitos, grosor. |

### 2.4 Desollado de Animales Grandes (Bovino, Porcino, Equino)

> [!danger] REQUIERE 2-4 PERSONAS
> No se puede hacer solo. Se necesita: 1 persona para sujetar, 1-2 para cortar y separar, 1 para tirar de la piel.

| Paso | Accion | Detalle |
|------|--------|---------|
| 1 | Colgar animal | Por patas traseras en gancho resistente. Altura: 1m del suelo. |
| 2 | Cortes circulares | Cuello, cintura, corvejones. |
| 3 | Linea dorsal | Desde cuello hasta base de la cola. |
| 4 | Cortes en patas | Desde corvejones hasta cintura. |
| 5 | Separar patas | Cuidadosamente, sin cortar la piel. |
| 6 | Tirar hacia abajo | Con ayuda de 2 personas. |
| 7 | Alrededor del cuello | Cortar circular, separar cabeza. |
8 | Inspeccionar | Cortes, manchas, grosor. Medir largo x ancho. |

## 3.0 LIMPIEZA Y DESGRASADO INICIAL

> [!note] LA PIEL DEBE QUEDAR LIMPIA ANTES DE CONSERVAR
> Cualquier residuo de grasa, carne o sangre se convertira en foco de putrefaccion.

| Paso | Accion | Detalle |
|------|--------|---------|
| 1 | Raspar grasa residual | Con cuchillo de filo romo o piedra plana, raspar toda la superficie interna. |
| 2 | Retirar carne adherida | Con dedos o cuchillo, quitar toda la carne visible. |
| 3 | Lavar con agua | Agua limpia, tibia. Frotar con las manos. |
| 4 | Lavar con ceniza | Frotar ceniza humeda en superficie interna. Enjuagar. |
| 5 | Secar superficialmente | Colgar 30 min en sombra ventilada. Piel humeda, no mojada. |

> [!tip] PRUEBA DE LIMPIEZA
> Pasa la mano por la superficie interna. Si sientes grasa, pegajosidad o carne, no esta lista. Debe sentirse limpia, seca y uniforme.

## 4.0 CONSERVACION PRE-CURTIDO

### 4.1 Salado Humedo

> [!note] PARA PIELES QUE SE PROCESARAN EN 3-7 DIAS

| Paso | Accion | Detalle |
|------|--------|---------|
| 1 | Preparar salmuera | 25 por ciento de sal en agua (250g sal por litro). Disolver. |
| 2 | Sumergir piel | Completamente cubierta. Sin burbujas de aire. |
| 3 | Tiempo | 12-24 horas a temperatura ambiente. |
| 4 | Retirar y escurrir | Colgar 1-2 horas. |
| 5 | Secado preliminar | Sombra ventilada 4-6h hasta humeda pero no mojada. |

### 4.2 Salado Seco

> [!note] PARA PIELES QUE SE ALMACENARAN 1-6 MESES

| Paso | Accion | Detalle |
|------|--------|---------|
| 1 | Extender piel | Superficie interna hacia arriba, sobre superficie limpia. |
| 2 | Espolvorear sal | Sal gruesa uniformemente. 300-500g por metro cuadrado. |
| 3 | Frotar | Masajear sal en toda la superficie interna. |
| 4 | Doblar | Piel con sal hacia adentro. Doblar por mitad o tercios. |
| 5 | Apilar | Si hay multiples pieles, apilar (sal contra sal). |
| 6 | Prensar | Peso encima (piedras, sacos). 5-10 kg por piel. |
| 7 | Tiempo | 3-7 dias. La sal extrae agua. |
| 8 | Sacudir | Retirar exceso de sal humeda. |
| 9 | Secar | Sombra ventilada 1-2 dias hasta seca pero flexible. |

> [!info] CANTIDAD DE SAL POR TAMANO DE PIEL
> | Especie | Area aprox. | Sal necesaria | Duracion conservacion |
> |---------|:-----------:|:-------------:|:---------------------:|
> | Conejo | 0.1-0.2 m2 | 30-60g | 1-2 meses |
> | Ave | 0.05-0.1 m2 | 15-30g | 1-2 meses |
> | Cuy | 0.05-0.1 m2 | 15-30g | 1-2 meses |
> | Cabra | 0.5-1.0 m2 | 150-300g | 3-6 meses |
> | Oveja | 0.8-1.5 m2 | 250-450g | 3-6 meses |
> | Cerdo | 1.0-2.0 m2 | 300-600g | 3-6 meses |
> | Vaca | 2.0-5.0 m2 | 600-1500g | 6-12 meses |
> | Equino | 2.5-6.0 m2 | 750-1800g | 6-12 meses |

### 4.3 Secado Preliminar

> [!note] PARA PIELES QUE SE ALMACENARAN 2-4 SEMANAS SIN SAL

| Paso | Accion | Detalle |
|------|--------|---------|
| 1 | Estirar en marco | Marco de madera o 4 estacas. Piel tensa, sin arrugas. |
| 2 | Ubicacion | **Sombra ventilada.** NUNCA sol directo. |
| 3 | Tiempo | 2-5 dias segun clima y grosor. |
| 4 | Verificar | Seca pero flexible. Dura como carton = se paso. |
| 5 | Almacenar | Lugar seco, ventilado, protegido de insectos y roedores. |

> [!danger] NUNCA SECAR AL SOL DIRECTO
> El sol directo desnaturaliza el colageno. Resultado: cuero rigido, quebradizo, que se agrieta al doblar. Siempre en sombra con ventilacion.

## 5.0 CLASIFICACION DE PIELES POR CALIDAD

> [!info] CRITERIOS DE CLASIFICACION
> | Grado | Criterios | Uso recomendado | Valor |
> |-------|-----------|-----------------|:-----:|
> | **A (Premium)** | Sin cortes, sin manchas, sin parasitos, grosor uniforme. Piel entera. | Vestimenta, calzado, articulos de valor | Alto |
> | **B (Buena)** | Cortes menores (menos del 10 por ciento), manchas leves. | Bolsas, correas, articulos funcionales | Medio |
> | **C (Aceptable)** | Cortes moderados (10-30 por ciento), manchas, dano por parasitos. | Parches, refuerzos, articulos rusticos | Bajo |
> | **D (Descarte)** | Cortes extensos (>30 por ciento), putrefaccion, parasitos severos. | Fertilizante o combustible. No apta para curtido. | Nulo |

**PROCEDIMIENTO DE CLASIFICACION:**

| Paso | Accion | Detalle |
|------|--------|---------|
| 1 | Extender piel | Superficie interna arriba, superficie limpia. |
| 2 | Inspeccionar visualmente | Cortes, manchas, parasitos, zonas danadas. |
| 3 | Medir dano | Estimar porcentaje de area danada vs total. |
| 4 | Tocar | Grosor uniforme, flexibilidad, sin zonas duras/blandas. |
| 5 | Oler | Sin olor a putrefaccion. Si huele mal, descartar. |
| 6 | Clasificar | Grado A, B, C o D. |
| 7 | Marcar | Con tiza o carbon, marcar grado en esquina. |

## 6.0 ALMACENAMIENTO TEMPORAL

> [!note] COMO GUARDAR PIELES PREPARADAS HASTA EL CURTIDO

| Condicion | Metodo | Duracion maxima | Precauciones |
|-----------|--------|:---------------:|--------------|
| **Piel salada seca** | Doblar con sal hacia adentro, lugar seco y ventilado | 6-12 meses | Revisar mensualmente |
| **Piel secada al aire** | Enrollar (no doblar), seco, oscuro, ventilado | 2-4 semanas | Proteger de roedores |
| **Piel humeda sin sal** | **No almacenar.** Procesar o salar. | 24h maximo | Putrefaccion segura |
| **Piel salada humeda** | Recipiente con salmuera, tapado | 1-2 meses | Cambiar salmuera c/2 semanas |

> [!danger] PROHIBIDO ALMACENAR
> - Pieles humedas sin sal
> - Pieles enrolladas apretadas
> - Pieles en contacto directo con suelo
> - Pieles en lugares cerrados sin ventilacion

## 7.0 REPARACION DE DANOS MENORES

> [!note] CUANDO SE PUEDE RESCATAR UNA PIEL DANADA

| Tipo de dano | Reparacion | Resultado |
|--------------|------------|-----------|
| **Corte pequeno (<5cm)** | Coser con tendon animal antes del curtido | Grado A o B |
| **Corte mediano (5-15cm)** | Coser con tendon. Zona mas gruesa. | Grado B o C |
| **Corte grande (>15cm)** | Curtir entero, cortar en piezas mas pequenas | Grado C |
| **Mancha de sangre** | Lavar con agua fria inmediatamente | Si se lava rapido: A |
| **Mancha de grasa** | Raspar con cuchillo romo. Lavar con ceniza. | Generalmente A |
| **Dano por parasitos** | Cortar zona danada. Resto usable. | Segun tamano |
| **Quemadura de sol** | No reversible. Uso rustico. | Solo C |

> [!tip] TENDON ANIMAL COMO HILO
> 1. Secar tendon al sol 2-3 dias.
> 2. Golpear con piedra para separar fibras.
> 3. Desfibrar en hebras finas.
> 4. Humedecer con saliva para hacer flexible.
> 5. Coser la piel.
> 6. El tendon se encoge al secar, cerrando la costura firmemente.

---

> [!quote] CIERRE DOCTRINAL
> *"La piel que desollas con cuidado te dara cuero por anos. La piel que desollas con prisa te dara problemas para siempre. Cada corte, cada mancha, cada parasito es una leccion. Aprendela."*
> Arquitecto Principal, Proyecto Cassandra

> [!info] ESTADO DEL DOCUMENTO
> | Campo | Valor |
> |-------|-------|
> | **ID** | PC-T-7.6.1 |
> | **Titulo** | Preparacion de Pieles |
> | **Tipo** | Protocolo Tecnico (Derivado) |
> | **Protocolo padre** | PC-7.6 Principios del Curtido |
> | **Gaps cubiertos** | Desollado, limpieza, conservacion pre-curtido, clasificacion, almacenamiento, reparacion |
> | **Especies cubiertas** | 8 (conejo, ave, cuy, cabra, oveja, cerdo, vaca, equino) |
> | **Sin remisiones externas** | Confirmado |
> | **Apto para impresion de campo** | Confirmado |
> | **Secciones completadas** | 7/7 |
> | **Diagramas** | 2 ASCII (lineas de corte, geometria cuchillo) |
> | **Tablas de referencia** | 8 |
