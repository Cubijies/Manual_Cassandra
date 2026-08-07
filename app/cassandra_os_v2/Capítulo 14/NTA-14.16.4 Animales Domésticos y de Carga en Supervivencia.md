---
id: "NTA-14.16.4"
titulo: "Animales Domésticos y de Carga en Supervivencia"
subtitulo: "Un animal puede ser alarma, carga, alimento, compañía o riesgo sanitario; la diferencia la decide el manejo."
tipo: "Nota Técnica de Apoyo"
estado: "Validado"
version: "4.2-Piedra_Rosetta"
fecha_creacion: "2026-06-10"
fecha_modificacion: "2026-06-10"
autor: "Proyecto Cassandra"
capa: 3
capitulo: 14
jerarquia: "Derivada"
padre: "PC-14.14 Supervivencia Infantil, Familiar y Comunitaria"
relacionados:
  - "PC-14.2 Obtención de Agua en Entornos Críticos"
  - "PC-14.4 Caza, Trampeo y Pesca de Oportunidad"
  - "PC-14.6 Construcción de Refugios de Emergencia por Bioma"
  - "PC-14.11 Higiene de Campo y Control de Plagas"
  - "PC-14.15 Protocolos Integrados por Escenario Ecuatoriano"
  - "NPE-14.16.3 Manejo Sanitario y Digno de Cadáveres Humanos y Animales en Campo"
tags:
  - "animales_domesticos"
  - "animales_de_carga"
  - "zoonosis"
  - "comunidad"
  - "ecuador"
categorias:
  - "Supervivencia Civil"
  - "Animales y Comunidad"
tema_principal: "Doctrina de manejo de animales domésticos, de corral y de carga durante supervivencia civil post-colapso"
criticidad: "Media"
complejidad: "Media"
dificultad: "Media"
tiempo_lectura: "40 minutos"
tiempo_ejecucion: "Continuo desde evacuación hasta asentamiento prolongado"
contexto: "Comunidades rurales, familias desplazadas o asentamientos temporales con perros, gatos, gallinas, cerdos, burros, caballos, mulas, ganado u otros animales bajo escasez de agua, alimento, medicina veterinaria y seguridad"
objetivo: "Determinar cuándo conservar, mover, aislar, usar, proteger o separar animales domésticos y de carga sin comprometer agua, higiene, movilidad, seguridad ni dignidad comunitaria"
riesgos:
  - "mordeduras"
  - "zoonosis"
  - "contaminación de agua"
  - "pérdida de movilidad"
  - "ruido que delata campamento"
  - "consumo excesivo de agua"
  - "atracción de plagas"
  - "conflicto por alimento"
  - "animales muertos"
  - "abandono cruel o imprudente"
mitigaciones:
  - "separación sanitaria"
  - "agua animal separada de agua humana"
  - "zonas de corral"
  - "control de estiércol"
  - "carga limitada"
  - "evaluación de utilidad"
  - "vigilancia de enfermedad"
  - "registro de animales"
  - "no dormir con animales dentro del núcleo limpio"
ecuador:
  costa: true
  sierra: true
  amazonia: true
  galapagos: false
activos:
  imagenes:
    - "Zonificación sanitaria con animales"
    - "Animal de carga con distribución segura"
    - "Corral temporal de baja tecnología"
    - "Señales de animal enfermo"
diagramas:
  - "Matriz conservar mover aislar sacrificar"
  - "Flujo sanitario animal humano agua"
tablas:
  - "Uso y riesgo por tipo de animal"
  - "Checklist de evacuación con animales"
  - "Signos de enfermedad animal"
  - "Manejo por bioma"
auditoria:
  completitud: "100%"
  coherencia: "Validado"
  redundancia: "Baja"
  calidad: "Alta"
---


# 🐾 NTA-14.16.4 — ANIMALES DOMÉSTICOS Y DE CARGA EN SUPERVIVENCIA

> [!quote] 📜 EL EPÍGRAFE DEL SOBREVIVIENTE  
> _El animal domesticado es pacto antiguo._  
> _Puede cargar, avisar, alimentar, acompañar y enseñar rutina._  
> _Pero si se maneja mal, contamina agua, atrae plagas y arrastra al grupo a decisiones crueles._

> [!abstract] 🧭 NAVEGACIÓN INTERNA
> 
> - [[#1.0 MANDATO OPERATIVO]]
> - [[#2.0 DOCTRINA GENERAL]]
> - [[#3.0 PRINCIPIOS DE MANEJO]]
>     - [[#3.1 Evaluación de utilidad y carga]]
>     - [[#3.2 Separación sanitaria]]
>     - [[#3.3 Perros y gatos]]
>     - [[#3.4 Gallinas y animales menores]]
>     - [[#3.5 Burros, caballos y mulas]]
>     - [[#3.6 Ganado, cerdos y animales grandes]]
>     - [[#3.7 Estiércol, cama animal y plagas]]
>     - [[#3.8 Animales enfermos, heridos o muertos]]
> - [[#4.0 SEGURIDAD Y TROUBLESHOOTING]]
> - [[#5.0 ADAPTACIÓN GEOGRÁFICA — ECUADOR]]
> - [[#6.0 CIENCIA DE GUERRILLA]]
> - [[#7.0 TABLAS Y CHECKLISTS]]
> - [[#ÍNDICE DE IMÁGENES OPERATIVAS]]

> [!abstract] 🔗 CONEXIONES DEL PROYECTO  
> **Padre:** [[PC-14.14 Supervivencia Infantil, Familiar y Comunitaria]]
> 
> **Relacionados:**
> 
> - [[PC-14.2 Obtención de Agua en Entornos Críticos]] — animales compiten por agua y pueden contaminar fuentes.
> - [[PC-14.4 Caza, Trampeo y Pesca de Oportunidad]] — proteína animal, procesamiento y riesgos biológicos.
> - [[PC-14.6 Construcción de Refugios de Emergencia por Bioma]] — corrales, sombra, plataformas y separación de zonas.
> - [[PC-14.11 Higiene de Campo y Control de Plagas]] — estiércol, moscas, pulgas, garrapatas y zoonosis.
> - [[NPE-14.16.3 Manejo Sanitario y Digno de Cadáveres Humanos y Animales en Campo]] — animales muertos y fuentes contaminadas.

---

## 1.0 MANDATO OPERATIVO

> [!danger] 🔴 REGLA MADRE  
> Un animal no entra al sistema de supervivencia por afecto solamente ni se abandona por pánico solamente.
> 
> Se evalúa por:
> 
> - capacidad de moverse;
> - necesidad de agua y alimento;
> - riesgo sanitario;
> - utilidad real;
> - vínculo emocional;
> - seguridad del grupo;
> - posibilidad de manejo digno.

> [!note] 🎯 OBJETIVO  
> Este protocolo permite decidir:
> 
> 1. Qué animales evacuar.
> 2. Qué animales mantener en campamento.
> 3. Qué animales separar por higiene.
> 4. Qué animales usar como carga, alarma, producción o compañía.
> 5. Qué hacer con animales enfermos, heridos o muertos.
> 6. Cómo evitar que el manejo animal contamine agua, comida y refugio.

---

## 2.0 DOCTRINA GENERAL

> [!note] ⚖️ ANIMAL COMO SISTEMA DE RIESGO Y VALOR  
> Un animal puede aportar:
> 
> - carga;
> - alarma;
> - compañía emocional;
> - control limitado de plagas;
> - huevos, leche o carne si el contexto lo permite;
> - estiércol como abono o combustible seco;
> - movilidad para personas o carga.
> 
> También puede costar:
> 
> - agua;
> - alimento;
> - ruido;
> - enfermedad;
> - mordeduras;
> - plagas;
> - retraso de marcha;
> - conflicto emocional y comunitario.

> [!danger] 🔴 AGUA HUMANA PRIMERO  
> En emergencia extrema, el agua segura para humanos vulnerables tiene prioridad sobre animales.
> 
> Esto no autoriza crueldad. Autoriza jerarquía vital.  
> Buscar sombra, pasto, agua cruda separada o reubicación puede proteger animales sin sacrificar niños, enfermos o heridos.

> [!warning] ⚠️ AFECTO Y DECISIÓN  
> El vínculo con animales es real. Ignorarlo rompe moral.  
> Pero una decisión basada solo en afecto puede poner al grupo en riesgo.
> 
> El mando debe reconocer emoción y luego evaluar función, agua, carga y sanidad.

> [!note] 📊 MATRIZ CONSERVAR, MOVER, AISLAR O SEPARAR
> 
> 
> 
> ```mermaid
> flowchart TD
>     A[Animal bajo cuidado] --> B{¿Puede moverse sin sufrimiento extremo?}
>     B -->|No| C[Evaluar atención, reposo o separación segura]
>     B -->|Sí| D{¿Aporta función crítica o vínculo comunitario importante?}
>     D -->|Sí| E[Conservar o evacuar con manejo]
>     D -->|No| F{¿Consume recursos críticos?}
>     F -->|Sí| G[Reubicar, entregar a otra célula o separar del grupo]
>     F -->|No| H[Mantener si no compromete higiene]
>     E --> I{¿Riesgo sanitario?}
>     I -->|Sí| J[Aislar, observar, no mezclar con agua/comida]
>     I -->|No| K[Integrar con zona animal separada]
> ```

---

## 3.0 PRINCIPIOS DE MANEJO

### 3.1 Evaluación de utilidad y carga

> [!note] 🧭 PREGUNTAS DE DECISIÓN  
> Antes de evacuar con un animal o mantenerlo en campamento:
> 
> 1. ¿Puede caminar la distancia?
> 2. ¿Necesita agua que no tenemos?
> 3. ¿Puede alimentarse sin competir con niños o enfermos?
> 4. ¿Hace ruido que delata?
> 5. ¿Muerde, patea o embiste bajo estrés?
> 6. ¿Transporta carga o ayuda a proteger?
> 7. ¿Produce alimento sin destruir recursos?
> 8. ¿Puede mantenerse separado de agua potable y cocina?
> 9. ¿Está enfermo o herido?
> 10. ¿Quién es responsable?

> [!danger] 🔴 ANIMAL SIN RESPONSABLE  
> Animal sin responsable es riesgo suelto.
> 
> Puede entrar a comida, contaminar agua, morder, romper refugio, perderse, atraer plagas o causar conflicto.  
> Cada animal conservado necesita responsable nominal.

> [!info] 📋 REGISTRO MÍNIMO DE ANIMALES
> 
> |Animal|Dueño/responsable|Estado|Función|Agua/alimento|Riesgo|Decisión|
> |---|---|---|---|---|---|---|
> |perro / gallina / burro / vaca / otro|☐|sano / herido / enfermo|alarma / carga / alimento / compañía|☐|mordida / plagas / ruido|conservar / aislar / mover / entregar|

---

### 3.2 Separación sanitaria

> [!quote] 📜 DOCTRINA SANITARIA  
> _El animal puede dormir cerca del afecto, pero no dentro del agua limpia._

> [!note] 🧭 REGLA DE ZONAS  
> Un campamento con animales debe separar:
> 
> - agua tratada humana;
> - cocina;
> - sueño humano;
> - enfermos/heridos;
> - zona animal;
> - estiércol;
> - alimento animal;
> - animales enfermos.

> [!danger] 🔴 PROHIBICIONES SANITARIAS
> 
> - Animales dentro de zona de agua tratada.
> - Estiércol cerca de fuente o cocina.
> - Animales enfermos junto a niños.
> - Perros lamiendo heridas.
> - Gallinas sobre utensilios o comida.
> - Cerdos cerca de letrina.
> - Animales muertos sin manejo inmediato.
> - Bebederos animales conectados a recipientes humanos.

> [!example] 🖼️ IMG-01 — ZONIFICACIÓN SANITARIA CON ANIMALES  
> **Razón operativa:** El valor del animal se pierde si contamina agua, cocina o zona de sueño; la zonificación evita enfermedad.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, vista cenital de campamento rural ecuatoriano con animales. Mostrar zona humana limpia: refugio, agua tratada, cocina; zona animal separada con corral temporal, bebedero animal, estiércol alejado y compost/uso controlado; animal enfermo aislado. Flechas de drenaje alejadas del agua humana. Anotaciones en español: 'agua humana', 'zona animal', 'estiércol lejos', 'corral', 'animal enfermo aislado'. Estilo technical survival manual illustration, sobrio, didáctico."
> 
> **Criticidad:** 🔴 Vital

---

### 3.3 Perros y gatos

> [!note] 🐕 PERROS  
> Pueden aportar: alarma, compañía, rastreo limitado, disuasión pasiva.
> 
> Riesgos: ruido, mordeduras, pulgas/garrapatas, consumo de comida, persecución de animales, conflicto con desconocidos.
> 
> Reglas:
> 
> - responsable asignado;
> - no dejar suelto si puede morder o delatar;
> - no permitir que lama heridas o utensilios;
> - revisar pulgas/garrapatas;
> - alimentar lejos de cocina;
> - controlar ladridos nocturnos;
> - no usar al perro para provocar desconocidos.

> [!warning] ⚠️ PERRO COMO ALARMA  
> Un perro alerta, pero también puede crear falsas alarmas.
> 
> El ladrido se interpreta con contexto: viento, animales, extraños, hambre, miedo, otros perros.

> [!note] 🐈 GATOS  
> Pueden reducir algunos roedores y dar compañía.
> 
> Riesgos: heces cerca de comida, arañazos, pérdida, caza de fauna útil, parásitos.
> 
> Reglas:
> 
> - evitar acceso a cocina y agua tratada;
> - controlar heces;
> - no permitir contacto con heridas;
> - no depender de ellos como control total de roedores.

> [!danger] 🔴 MORDEDURA O ARAÑAZO  
> Toda mordedura o arañazo profundo se limpia con prioridad.
> 
> En campo húmedo, una herida pequeña infectada puede inmovilizar.

---

### 3.4 Gallinas y animales menores

> [!note] 🐔 GALLINAS Y AVES DE CORRAL  
> Ventajas: huevos, proteína futura, alarma leve, bajo tamaño.
> 
> Riesgos: heces, moscas, olor, depredadores, ruido, enfermedad.
> 
> Reglas:
> 
> - corral simple lejos de agua y cocina;
> - dormir elevadas si se puede;
> - recolectar huevos limpios;
> - no permitir aves en zona de utensilios;
> - limpiar cama o mover corral;
> - aislar ave enferma.

> [!note] 🐇 CUYES, CONEJOS U OTROS MENORES  
> Ventajas: proteína, reproducción, bajo espacio relativo.
> 
> Riesgos: calor, humedad, heces, alimento, estrés, depredadores.
> 
> Reglas:
> 
> - sombra y ventilación;
> - cama seca;
> - protección de depredadores;
> - alimento vegetal seguro;
> - limpieza frecuente;
> - no mezclar animales enfermos.

> [!warning] ⚠️ ANIMALES PEQUEÑOS EN EVACUACIÓN  
> Si transportarlos impide cargar agua, medicinas o niños, se reevalúa.
> 
> En permanencia pueden ser recurso. En evacuación rápida pueden ser carga crítica.

---

### 3.5 Burros, caballos y mulas

> [!quote] 📜 DOCTRINA DE CARGA  
> _El animal de carga no es máquina._  
> _Si lo rompes, pierdes carga, movilidad y deuda moral._

> [!note] 🐴 FUNCIÓN  
> Burros, caballos y mulas pueden transportar agua, herramientas, heridos o carga comunitaria.
> 
> Riesgos: pánico, patadas, caídas, sobrecarga, heridas de lomo, necesidad de agua, ruido, caminos estrechos, puentes dudosos.

> [!danger] 🔴 SOBRECARGA  
> Un animal sobrecargado cae, se hiere o se niega a avanzar.
> 
> La carga debe ser equilibrada, estable y revisada.  
> Nunca cargues objetos punzantes o duros directamente contra lomo.

> [!note] 🧭 REGLAS DE CARGA]
> 
> 1. Revisar lomo, cascos/patas y respiración antes de cargar.
> 2. Usar manta, saco o acolchado limpio bajo carga.
> 3. Dividir peso en ambos lados.
> 4. Atar firme sin impedir respiración ni movimiento.
> 5. Revisar rozaduras en cada pausa.
> 6. Dar agua cuando sea posible.
> 7. No forzar cruces peligrosos.
> 8. Descargar parcialmente en pendientes o terreno difícil.
> 9. No dejar niños detrás del animal.
> 10. Asignar guía competente.

> [!example] 🖼️ IMG-02 — ANIMAL DE CARGA CON DISTRIBUCIÓN SEGURA  
> **Razón operativa:** La carga mal equilibrada hiere al animal y puede causar caída o pérdida de recursos.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, burro o mula de carga en camino rural ecuatoriano. Mostrar carga equilibrada a ambos lados, acolchado sobre lomo, amarres estables, agua y herramientas distribuidas, guía al frente. Panel rojo: carga inclinada, objeto duro presionando lomo y niño detrás del animal. Anotaciones en español: 'peso equilibrado', 'acolchado', 'revisar rozaduras', 'no sobrecargar', 'niños lejos de patas'. Estilo technical survival manual illustration, sobrio, didáctico."
> 
> **Criticidad:** 🔴 Vital

---

### 3.6 Ganado, cerdos y animales grandes

> [!note] 🐄 GANADO  
> Ventajas: leche si existe manejo, fuerza, valor comunitario, carne potencial, estiércol.
> 
> Riesgos: agua alta, pasto, lesiones, robo, embestidas, contaminación de fuentes, enfermedades, lentitud.
> 
> Reglas:
> 
> - no mezclar ganado con fuente humana;
> - no acampar cuesta abajo de estiércol;
> - controlar acceso a cultivos o alimentos humanos;
> - no mover grandes animales por rutas estrechas con niños;
> - animales nerviosos requieren distancia.

> [!note] 🐖 CERDOS  
> Ventajas: carne, consumo de restos controlados.
> 
> Riesgos: heces, olor, agresividad, enfermedad, contaminación grave de agua y campamento, consumo de basura peligrosa.
> 
> Reglas:
> 
> - corral lejos de cocina y agua;
> - no alimentarlos con residuos contaminados que puedan enfermar y luego volver al sistema;
> - manejar con barrera;
> - controlar olores y moscas;
> - no dejarlos cerca de letrina.

> [!danger] 🔴 ANIMAL GRANDE ALTERADO  
> Animal grande asustado puede matar por patada, embestida o caída en masa.
> 
> No encierres niños, ancianos o heridos en ruta estrecha con animales nerviosos.

---

### 3.7 Estiércol, cama animal y plagas

> [!note] 🟤 USOS POSIBLES  
> El estiércol seco puede servir como:
> 
> - combustible de emergencia;
> - abono futuro;
> - material de mezcla en construcción tradicional según contexto;
> - indicador de presencia animal.
> 
> Pero fresco es riesgo sanitario y atrae moscas.

> [!danger] 🔴 ESTIÉRCOL Y AGUA  
> Nunca ubiques corral, estiércol o cama animal cuesta arriba o cerca de fuente de agua humana.
> 
> Lluvia convierte estiércol en contaminación móvil.

> [!note] 🧭 MANEJO BÁSICO
> 
> - Retirar o cubrir estiércol en zona cercana.
> - Mantenerlo lejos de cocina y sueño.
> - Secarlo solo en zona designada si se usará como combustible.
> - No manipularlo antes de tocar agua o alimentos sin limpieza de manos.
> - Controlar moscas.
> - Mover corrales temporales para no saturar suelo.

> [!example] 🖼️ IMG-03 — CORRAL TEMPORAL DE BAJA TECNOLOGÍA  
> **Razón operativa:** El corral debe separar animales de agua, cocina y sueño sin crear acumulación de estiércol ni plagas.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, corral temporal rústico en campamento ecuatoriano. Mostrar cerca simple de ramas y cuerda, animales separados del refugio, cocina y agua tratada; estiércol en zona designada cuesta abajo y lejos de fuente; sombra y ventilación; bebedero animal separado. Anotaciones en español: 'lejos de agua humana', 'sombra', 'estiércol controlado', 'no junto a cocina', 'mover corral si se satura'. Estilo technical survival manual illustration, sobrio, didáctico."
> 
> **Criticidad:** 🟡 Alta

---

### 3.8 Animales enfermos, heridos o muertos

> [!danger] 🔴 ANIMAL ENFERMO  
> Aislar si hay:
> 
> - comportamiento extraño;
> - salivación excesiva;
> - tambaleo;
> - agresividad anormal;
> - secreciones;
> - diarrea;
> - dificultad respiratoria;
> - heridas infectadas;
> - muerte súbita de varios animales.
> 
> No permitir contacto con niños, cocina, agua o animales sanos.

> [!warning] ⚠️ ZOONOSIS  
> Algunas enfermedades pasan entre animales y humanos por mordeduras, heces, orina, sangre, leche, secreciones, garrapatas, pulgas o moscas.
> 
> La defensa de campo: distancia, higiene, aislamiento, no consumir animales enfermos, cocinar completamente alimentos animales y proteger heridas.

> [!note] 🧭 SI UN ANIMAL MUERE  
> Aplicar [[NPE-14.16.3 Manejo Sanitario y Digno de Cadáveres Humanos y Animales en Campo]].
> 
> Reglas inmediatas:
> 
> - alejar niños;
> - no consumir si causa desconocida;
> - proteger agua;
> - retirar o cubrir si es seguro;
> - registrar si hay más animales enfermos;
> - limpiar manos y herramientas.

> [!example] 🖼️ IMG-04 — SEÑALES DE ANIMAL ENFERMO  
> **Razón operativa:** La decisión de aislar un animal depende de señales visuales y conducta; reconocerlas evita zoonosis y contaminación.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica veterinaria de manual de supervivencia, panel comparativo de animal doméstico sano versus enfermo sin gore. Mostrar perro/gallina/animal de carga con señales: tambaleo, secreciones, diarrea, salivación excesiva, apatía, agresividad anormal, herida infectada. Incluir zona de aislamiento separada de niños, cocina y agua. Anotaciones en español: 'aislar', 'no tocar heridas', 'no consumir causa desconocida', 'lavar manos'. Estilo technical survival manual illustration, sobrio, didáctico."
> 
> **Criticidad:** 🔴 Vital

---

## 4.0 SEGURIDAD Y TROUBLESHOOTING

> [!danger] 🔴 PUNTOS DE NO RETORNO  
> Separar, aislar o reubicar animales si:
> 
> - contaminan agua humana;
> - muerden o patean;
> - enferman sin causa clara;
> - atraen plagas;
> - impiden evacuación;
> - consumen recursos críticos;
> - hacen ruido que compromete seguridad;
> - duermen sobre utensilios, ropa limpia o alimentos;
> - entran a zona de enfermos o niños.

> [!info] 🛠️ TABLA DE PROBLEMAS
> 
> |Problema|Causa probable|Acción|
> |---|---|---|
> |Perro ladra toda la noche|hambre, miedo, extraños, animales|revisar causa, ubicar mejor, no castigo impulsivo|
> |Gallinas ensucian cocina|corral mal ubicado|reubicar y limpiar|
> |Animal de carga se niega|dolor, sobrecarga, miedo|descargar, revisar lomo/patas|
> |Moscas aumentan|estiércol/restos|cubrir, alejar, limpiar|
> |Animal bebe de agua humana|mala separación|crear bebedero animal|
> |Mordedura|estrés o mal manejo|limpiar herida, aislar animal|
> |Cerdos huelen fuerte|corral saturado|mover corral, controlar restos|
> |Ganado rompe zona|contención débil|reforzar o alejar|
> |Animal enfermo mezclado|falta de vigilancia|aislar y limpiar zona|

---

## 5.0 ADAPTACIÓN GEOGRÁFICA — ECUADOR

> [!note] 🌊 COSTA  
> **Riesgos:** calor, moscas, garrapatas, salinidad, inundación, agua escasa, manglar.
> 
> **Doctrina:** sombra, agua separada, corrales fuera de marea, control de estiércol, evitar que animales beban agua salobre si los debilita.

> [!note] 🏔️ SIERRA  
> **Riesgos:** frío, altura, pasto variable, ceniza, laderas, caída de animales en pendientes.
> 
> **Doctrina:** proteger animales de frío extremo, limpiar ceniza de agua/forraje, no sobrecargar en altura, usar animales de carga con pausas.

> [!note] 🌳 AMAZONÍA  
> **Riesgos:** humedad, hongos, parásitos, insectos, barro, crecidas, alimento vegetal abundante pero no siempre seguro.
> 
> **Doctrina:** plataformas/corrales secos si es posible, vigilancia de patas/heridas, evitar várzea inundable, controlar mosquitos y garrapatas.

> [!info] 📊 MANEJO POR SUB-BIOMA
> 
> |Sub-bioma|Riesgo animal dominante|Acción|
> |---|---|---|
> |Costa seca|agua escasa/calor|sombra y agua separada|
> |Manglar|marea/lodo|no corral en zona baja|
> |Páramo|frío/altura|carga reducida y abrigo|
> |Zona volcánica|ceniza en agua/forraje|cubrir agua y limpiar|
> |Amazonía tierra firme|insectos/hongos|revisar piel/patas|
> |Várzea|crecida|animales en terreno alto|
> |Moretal|pantano|evitar tránsito con carga|

---

## 6.0 CIENCIA DE GUERRILLA

> [!note] 🦠 ZOONOSIS  
> Las zoonosis son enfermedades que pueden pasar de animales a humanos. La transmisión puede ocurrir por mordedura, heces, orina, sangre, leche, secreciones, pulgas, garrapatas o moscas.
> 
> No necesitas saber el nombre de la enfermedad para cortar la ruta: distancia, higiene, cocción, aislamiento y agua protegida.

> [!note] 💧 AGUA Y ANIMALES  
> Los animales beben, pisan, defecan y remueven lodo. Una fuente compartida sin control se contamina rápido.
> 
> La solución no siempre es negar agua al animal. Es separar puntos: arriba para humanos, abajo para animales, o recipientes distintos.

> [!note] 🧠 ANIMAL Y MORAL  
> Perder o abandonar animales puede dañar moral comunitaria.  
> Pero sacrificar salud humana por no tomar decisiones también daña moral.
> 
> La decisión debe ser pública, sobria, proporcional y con responsable.

---

## 7.0 TABLAS Y CHECKLISTS

> [!info] 📊 USO Y RIESGO POR TIPO DE ANIMAL
> 
> |Animal|Valor|Riesgo|Manejo|
> |---|---|---|---|
> |Perro|alarma, compañía|mordida, ruido, pulgas|responsable, control, revisión|
> |Gato|compañía, roedores|heces, arañazo|lejos de cocina/agua|
> |Gallinas|huevos/proteína|heces, moscas|corral limpio|
> |Cuy/conejo|proteína|calor, higiene|sombra y cama seca|
> |Burro/mula|carga|sobrecarga, patada|peso equilibrado|
> |Caballo|transporte/carga|agua alta, caída|guía competente|
> |Ganado|leche/carne/valor|agua, embestida, estiércol|separación sanitaria|
> |Cerdo|carne/restos|olor, heces, agresividad|corral lejos|

> [!info] ✅ CHECKLIST DE EVACUACIÓN CON ANIMALES
> 
> |Verificación|Confirmado|
> |---|---|
> |Animal tiene responsable|☐|
> |Puede moverse|☐|
> |No está enfermo sin aislar|☐|
> |Agua animal planificada|☐|
> |No compite con agua humana crítica|☐|
> |Carga equilibrada si aplica|☐|
> |Niños alejados de patas/mordidas|☐|
> |Zona animal separada del núcleo|☐|
> |Plan si el animal no puede seguir|☐|

> [!info] 🛑 DECISIÓN RÁPIDA
> 
> |Condición|Decisión|
> |---|---|
> |Animal útil y sano|conservar con responsable|
> |Animal sano pero consume recursos críticos|reubicar o separar del grupo principal|
> |Animal enfermo|aislar|
> |Animal agresivo|separar y controlar; no junto a niños|
> |Animal de carga con lomo herido|descargar y tratar|
> |Animal muerto|manejar como riesgo sanitario|
> |Agua insuficiente|humanos vulnerables primero|
> |Ruido compromete seguridad|alejar/controlar o reubicar|
> |Corral contamina fuente|mover corral inmediatamente|

> [!abstract] 🧾 SÍNTESIS OPERATIVA  
> **Animal con responsable. Agua humana separada. Estiércol lejos. Corral fuera de cocina y refugio. Perros controlados. Gallinas lejos de utensilios. Animales de carga sin sobrepeso. Enfermos aislados. Muertos manejados como riesgo sanitario. Afecto reconocido, pero decisión por agua, salud, movilidad y dignidad.**

> [!quote] 📜 CIERRE DOCTRINAL  
> _Domesticamos animales porque la vida compartida era más fuerte que la soledad._  
> _En colapso, ese pacto se prueba: cuidar sin poner en riesgo a los niños, usar sin destruir, separar sin crueldad, decidir sin cobardía._  
> _El animal bajo tu cuidado no es herramienta muda ni adorno emocional. Es vida vinculada al destino del campamento._  
> — Arquitecto Principal, Proyecto Cassandra

> [!abstract] 🖼️ ÍNDICE DE IMÁGENES OPERATIVAS
> 
> |ID|Sección|Tema|Criticidad|Razón|
> |---|---|---|---|---|
> |IMG-01|§3.2|Zonificación sanitaria con animales|🔴 Vital|Evita contaminación de agua, cocina y zona de sueño|
> |IMG-02|§3.5|Animal de carga con distribución segura|🔴 Vital|Previene heridas, caídas y pérdida de carga|
> |IMG-03|§3.7|Corral temporal de baja tecnología|🟡 Alta|Controla estiércol, sombra, agua y separación|
> |IMG-04|§3.8|Señales de animal enfermo|🔴 Vital|Permite aislamiento temprano y reduce zoonosis|

> [!info] 📊 ESTADO DEL DOCUMENTO
> 
> |Campo|Valor|
> |---|---|
> |ID|NTA-14.16.4|
> |Versión|4.2-NTA|
> |Padre|PC-14.14 Supervivencia Infantil, Familiar y Comunitaria|
> |Tipo|Nota Técnica de Apoyo|
> |Estado|Validado|
> |Secciones completadas|7/7|
> |Imágenes operativas|4|
> |Diagramas Mermaid|1|
> |Tablas/checklists|6|
> |Ecuador continental|Costa, Sierra, Amazonía|
> |Apto para impresión de campo|✅ Confirmado|