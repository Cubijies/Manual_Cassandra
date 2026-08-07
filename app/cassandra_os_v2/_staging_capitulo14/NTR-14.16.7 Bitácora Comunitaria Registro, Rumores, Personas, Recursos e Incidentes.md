---
id: "NTR-14.16.7"
titulo: "Bitácora Comunitaria: Registro, Rumores, Personas, Recursos e Incidentes"
subtitulo: "Lo que no se registra se repite, se discute o se pierde."
tipo: "Nota Técnica de Referencia"
estado: "Validado"
version: "4.2-Piedra_Rosetta"
fecha_creacion: "2026-06-10"
fecha_modificacion: "2026-06-10"
autor: "Proyecto Cassandra"
capa: 3
capitulo: 14
jerarquia: "Derivada"
padre: "PC-14.13 Psicología de Supervivencia y Cohesión del Grupo"
relacionados:
  - "PC-14.10 Señalización, Rescate y Comunicación sin Red"
  - "PC-14.11 Higiene de Campo y Control de Plagas"
  - "PC-14.12 Adaptación Fisiológica al Medio"
  - "PC-14.14 Supervivencia Infantil, Familiar y Comunitaria"
  - "PC-14.15 Protocolos Integrados por Escenario Ecuatoriano"
  - "NPE-14.16.1 Protocolo de Extraviado: Búsqueda, Rastreo Humano y Reencuentro"
  - "NPE-14.16.2 Evacuación Comunitaria: Columnas, Vanguardia, Retaguardia y Control de Grupo"
tags:
  - "bitacora"
  - "registro"
  - "rumores"
  - "comunidad"
  - "recursos"
categorias:
  - "Supervivencia Civil"
  - "Registro Comunitario"
tema_principal: "Sistema de registro comunitario de baja tecnología para personas, recursos, decisiones, rumores, rutas, salud e incidentes"
criticidad: "Alta"
complejidad: "Media"
dificultad: "Media"
tiempo_lectura: "35 minutos"
tiempo_ejecucion: "10 minutos diarios a operación continua"
contexto: "Asentamiento, evacuación o comunidad aislada sin internet, archivos digitales, instituciones funcionales ni memoria administrativa externa"
objetivo: "Crear una bitácora física u oral que preserve hechos, reduzca rumores, coordine recursos, registre personas y evite repetir errores"
riesgos:
  - "pérdida de personas"
  - "rumores destructivos"
  - "discusión de hechos"
  - "repetición de errores"
  - "pérdida de recursos"
  - "conflictos por reparto"
  - "olvido de enfermos o medicación"
  - "rutas peligrosas reutilizadas"
  - "desaparición de identidad"
mitigaciones:
  - "registro diario"
  - "tablón comunitario"
  - "bitácora de agua"
  - "bitácora de salud"
  - "registro de herramientas"
  - "control de rumores"
  - "registro de rutas"
  - "responsable de escritura o memoria oral"
ecuador:
  costa: true
  sierra: true
  amazonia: true
  galapagos: false
activos:
  imagenes:
    - "Tablón comunitario de baja tecnología"
    - "Bitácora diaria del asentamiento"
    - "Control de rumores verificados y no verificados"
    - "Mapa comunitario de recursos y peligros"
diagramas:
  - "Flujo de información comunitaria"
  - "Cadena rumor verificación decisión"
tablas:
  - "Registro de personas"
  - "Registro de salud"
  - "Registro de agua y recursos"
  - "Registro de rutas"
  - "Registro de incidentes"
  - "Control de rumores"
  - "Bitácora diaria"
auditoria:
  completitud: "100%"
  coherencia: "Validado"
  redundancia: "Baja"
  calidad: "Alta"
---


# 📚 NTR-14.16.7 — BITÁCORA COMUNITARIA: REGISTRO, RUMORES, PERSONAS, RECURSOS E INCIDENTES

> [!quote] 📜 EL EPÍGRAFE DEL SOBREVIVIENTE  
> _La memoria humana se cansa, se asusta y se defiende._  
> _La bitácora no reemplaza la verdad: la amarra al suelo._  
> _Donde hay registro, el rumor pierde trono._

> [!abstract] 🧭 NAVEGACIÓN INTERNA
> 
> - [[#1.0 MANDATO OPERATIVO]]
> - [[#2.0 PRINCIPIOS DE REGISTRO]]
> - [[#3.0 SISTEMA DE BITÁCORA]]
>     - [[#3.1 Registro maestro de personas]]
>     - [[#3.2 Registro de salud, vulnerables y medicación]]
>     - [[#3.3 Registro de agua, alimentos y recursos]]
>     - [[#3.4 Registro de rutas, peligros y señales]]
>     - [[#3.5 Registro de incidentes]]
>     - [[#3.6 Control de rumores]]
>     - [[#3.7 Bitácora diaria del asentamiento]]
> - [[#4.0 SEGURIDAD Y TROUBLESHOOTING]]
> - [[#5.0 ADAPTACIÓN GEOGRÁFICA — ECUADOR]]
> - [[#6.0 CIENCIA DE GUERRILLA]]
> - [[#7.0 TABLAS DE REFERENCIA]]
> - [[#ÍNDICE DE IMÁGENES OPERATIVAS]]

> [!abstract] 🔗 CONEXIONES DEL PROYECTO  
> **Padre:** [[PC-14.13 Psicología de Supervivencia y Cohesión del Grupo]]
> 
> **Relacionados:**
> 
> - [[PC-14.10 Señalización, Rescate y Comunicación sin Red]] — mensajes físicos, puntos de reunión y señales.
> - [[PC-14.11 Higiene de Campo y Control de Plagas]] — registro de diarrea, letrina, basura y plagas.
> - [[PC-14.12 Adaptación Fisiológica al Medio]] — registro corporal mañana/noche.
> - [[PC-14.14 Supervivencia Infantil, Familiar y Comunitaria]] — registro de vulnerables, cuidadores y medicación.
> - [[PC-14.15 Protocolos Integrados por Escenario Ecuatoriano]] — prioridades por día y escenario.
> - [[NPE-14.16.1 Protocolo de Extraviado: Búsqueda, Rastreo Humano y Reencuentro]] — desaparecidos y reencuentro.
> - [[NPE-14.16.2 Evacuación Comunitaria: Columnas, Vanguardia, Retaguardia y Control de Grupo]] — conteos de columna y puntos de reunión.

---

## 1.0 MANDATO OPERATIVO

> [!danger] 🔴 REGLA MADRE  
> En comunidad aislada, **lo no registrado se vuelve rumor, olvido o conflicto**.
> 
> Deben registrarse, como mínimo:
> 
> - personas;
> - vulnerables;
> - enfermos;
> - desaparecidos;
> - muertos;
> - fuentes de agua;
> - alimentos probados;
> - herramientas críticas;
> - rutas seguras y peligrosas;
> - incidentes;
> - decisiones;
> - rumores verificados y falsos.

> [!note] 🎯 OBJETIVO  
> La bitácora comunitaria busca:
> 
> 1. Conservar memoria operativa.
> 2. Reducir rumores.
> 3. Evitar repetir errores.
> 4. Coordinar recursos compartidos.
> 5. Proteger vulnerables.
> 6. Registrar hechos para familias, justicia comunitaria y reconstrucción.
> 7. Enseñar a la siguiente generación qué funcionó y qué falló.

> [!quote] 📜 DOCTRINA  
> _El registro es una forma de refugio._  
> _Protege a la comunidad de su propia confusión._

---

## 2.0 PRINCIPIOS DE REGISTRO

> [!note] ⚖️ PRINCIPIOS  
> **1. Breve vence a perfecto.**  
> Una línea diaria es mejor que una crónica abandonada.
> 
> **2. Hecho antes que opinión.**  
> “Río subió dos palmos al atardecer” vale más que “el río está raro”.
> 
> **3. Responsable visible.**  
> Si nadie es responsable de registrar, nadie registra.
> 
> **4. Doble memoria.**  
> Registro físico + repetición oral. El papel se moja. La memoria se distorsiona. Usa ambos.
> 
> **5. Rumor se etiqueta.**  
> No todo dato tiene el mismo valor. Marca: visto, oído, supuesto, confirmado, falso.
> 
> **6. Privacidad prudente.**  
> Salud, embarazo, abuso, conflicto y duelo requieren registro útil sin exposición humillante.

> [!warning] ⚠️ SOPORTE DEL REGISTRO  
> Usa lo que exista:
> 
> - libreta;
> - papel protegido;
> - carbón en tablilla;
> - corteza seca;
> - piedra plana;
> - tela marcada;
> - nudos en cuerda;
> - tablón comunitario;
> - memoria oral repetida al amanecer y atardecer.
> 
> El soporte importa menos que la constancia.

> [!example] 🖼️ IMG-01 — TABLÓN COMUNITARIO DE BAJA TECNOLOGÍA  
> **Razón operativa:** La comunidad necesita un punto visible donde consultar tareas, agua, turnos, enfermos y rumores verificados sin depender de una sola memoria.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, tablón comunitario rústico en campamento ecuatoriano hecho con tabla, corteza o tela tensada. Secciones visibles en español: 'Personas', 'Agua', 'Salud', 'Rutas', 'Herramientas', 'Turnos', 'Rumores verificados'. Adulto escribe con carbón; niños y adultos observan. Protección simple contra lluvia. Estilo technical survival manual illustration, sobrio, didáctico, comunitario."
> 
> **Criticidad:** 🔴 Vital

---

## 3.0 SISTEMA DE BITÁCORA

### 3.1 Registro maestro de personas

> [!note] 👥 PROPÓSITO  
> Saber quién está, quién falta, quién requiere cuidado y quién puede asumir tareas.
> 
> Este registro se actualiza:
> 
> - al amanecer;
> - antes de evacuar;
> - después de cruzar obstáculos;
> - al atardecer;
> - tras incidentes.

> [!info] 📋 REGISTRO MAESTRO DE PERSONAS
> 
> |Nº|Nombre|Edad aprox.|Familia/grupo|Condición|Cuidador|Observación|
> |---|---|---|---|---|---|---|
> |1|☐|☐|☐|adulto capaz / niño / anciano / enfermo / herido|☐|☐|
> |2|☐|☐|☐|☐|☐|☐|
> |3|☐|☐|☐|☐|☐|☐|

> [!danger] 🔴 PERSONA SIN REGISTRO  
> Una persona no registrada puede quedar sin ración, sin cuidador, sin medicación o sin búsqueda si desaparece.
> 
> El conteo no es burocracia. Es protección.

---

### 3.2 Registro de salud, vulnerables y medicación

> [!note] 🩺 PROPÓSITO  
> Registrar señales que cambian decisiones: fiebre, diarrea, heridas, embarazo, medicación, alergias, fatiga roja, mal de altura, niños sin comer o ancianos confundidos.

> [!info] 📋 REGISTRO DE SALUD
> 
> |Nombre|Condición|Síntoma / necesidad|Hora / día|Acción tomada|Responsable|Revisión|
> |---|---|---|---|---|---|---|
> |☐|niño / anciano / herido / embarazo / enfermo|☐|☐|agua / abrigo / reposo / limpieza / traslado|☐|☐|
> |☐|☐|☐|☐|☐|☐|☐|

> [!info] 📋 MEDICACIÓN Y ALERGIAS
> 
> |Nombre|Medicamento / alergia|Dosis conocida|Existencia restante|Responsable|Alarma si falta|
> |---|---|---|---|---|---|
> |☐|☐|☐|☐|☐|☐|

> [!warning] ⚠️ PRIVACIDAD  
> No expongas detalles íntimos en tablón público si pueden humillar o poner en riesgo.
> 
> Solución: tablón general + registro privado custodiado por responsable de salud.

---

### 3.3 Registro de agua, alimentos y recursos

> [!note] 💧 PROPÓSITO  
> Evitar que la comunidad discuta estimaciones falsas o consuma recursos sin control.
> 
> El agua manda permanencia, movimiento y salud.

> [!info] 📋 REGISTRO DE FUENTES DE AGUA
> 
> |Fuente|Ubicación|Riesgo|Tratamiento|Rendimiento|Última revisión|Responsable|
> |---|---|---|---|---|---|---|
> |quebrada / lluvia / pozo / río / condensación|☐|bajo / medio / alto / salobre / ceniza / heces|hervir / filtrar / destilar / rechazar|☐|☐|☐|

> [!info] 📋 REGISTRO DE ALIMENTOS PROBADOS
> 
> |Alimento|Fuente|Quién lo probó|Preparación|Reacción|Decisión|
> |---|---|---|---|---|---|
> |planta / carne / pescado / ración|☐|adulto sano|cocido / hervido / asado / crudo conocido|sin síntomas / diarrea / vómito / duda|aceptar / limitar / rechazar|

> [!info] 📋 REGISTRO DE RECURSOS CRÍTICOS
> 
> |Recurso|Cantidad|Estado|Responsable|Uso permitido|Revisión|
> |---|---|---|---|---|---|
> |sal|☐|seco / húmedo|☐|comida / conservación / medicina|☐|
> |combustible seco|☐|☐|☐|fuego / señal|☐|
> |tela limpia|☐|☐|☐|heridas / filtros|☐|
> |cuerda|☐|☐|☐|refugio / carga|☐|

---

### 3.4 Registro de rutas, peligros y señales

> [!note] 🧭 PROPÓSITO  
> Registrar rutas evita repetir caminos malos y permite enviar buscadores, evacuar o regresar por tramos seguros.

> [!info] 📋 REGISTRO DE RUTAS
> 
> |Ruta|Inicio|Destino|Tiempo|Agua|Peligros|Marcas|Estado|
> |---|---|---|---|---|---|---|---|
> |Ruta A|campamento|quebrada|30 min|sí/no|lodo / talud / perros / río|piedras / carbón|segura / dudosa / cerrada|

> [!info] 📋 REGISTRO DE PELIGROS
> 
> |Peligro|Ubicación|Señal colocada|Fecha/día|Acción|
> |---|---|---|---|---|
> |río crecido / talud / cadáver / plaga / hostiles / ceniza|☐|X / texto / bloqueo|☐|evitar / revisar / limpiar / mover|

> [!example] 🖼️ IMG-02 — MAPA COMUNITARIO DE RECURSOS Y PELIGROS  
> **Razón operativa:** La comunidad necesita ver agua, rutas, letrina, peligros y recursos en un solo plano para no repetir errores.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, mapa comunitario dibujado con carbón sobre tablilla. Mostrar campamento, fuente de agua tratable, ruta segura, ruta cerrada con X, zona de letrina, lugar de recolección, peligro de talud, punto de reunión. Anotaciones en español y leyenda simple. Estilo technical survival manual illustration, sobrio, funcional, de campo."
> 
> **Criticidad:** 🔴 Vital

---

### 3.5 Registro de incidentes

> [!note] ⚠️ PROPÓSITO  
> Un incidente no registrado se repite.
> 
> Debe registrarse:
> 
> - caída;
> - mordedura;
> - diarrea;
> - fuego fuera de control;
> - pérdida de herramienta;
> - desaparición;
> - conflicto grave;
> - amenaza humana;
> - contaminación de agua;
> - error de planta/alimento;
> - ruptura de refugio;
> - crecida o lahar cercano.

> [!info] 📋 REGISTRO DE INCIDENTES
> 
> |Día/hora|Incidente|Lugar|Personas|Causa probable|Acción tomada|Prevención futura|
> |---|---|---|---|---|---|---|
> |☐|☐|☐|☐|☐|☐|☐|

> [!danger] 🔴 NO BUSCAR CULPABLE ANTES DE CORREGIR SISTEMA  
> Primero se evita repetición.  
> Luego, si corresponde, se habla de responsabilidad.
> 
> La culpa sin corrección es teatro. La corrección sin memoria es repetición.

---

### 3.6 Control de rumores

> [!quote] 📜 DOCTRINA DEL RUMOR  
> _El rumor es humo sin fuego visible._  
> _Si no se verifica, intoxica igual._

> [!note] 🧠 PRINCIPIO  
> En crisis, el rumor llena vacíos de información. Puede causar huida, violencia, acaparamiento, abandono de enfermos o pánico.
> 
> No todo rumor es falso. Pero todo rumor debe ser marcado como rumor hasta verificarse.

> [!info] 📋 REGISTRO DE RUMORES
> 
> |Rumor|Quién lo oyó|Fuente original|Evidencia|Estado|Acción|
> |---|---|---|---|---|---|
> |☐|☐|visto / oído / supuesto|☐|no verificado / confirmado / falso / peligroso|ignorar / verificar / comunicar / actuar|

> [!note] 🧭 PROTOCOLO DE VERIFICACIÓN
> 
> 1. Preguntar: ¿quién lo vio?
> 2. Preguntar: ¿cuándo?
> 3. Preguntar: ¿dónde?
> 4. Preguntar: ¿qué evidencia física existe?
> 5. Preguntar: ¿qué acción útil cambia?
> 6. Si no cambia acción útil, no gobierna decisiones.
> 7. Si puede indicar peligro real, enviar verificación segura por pareja o esperar más datos.
> 8. Comunicar resultado: confirmado, falso o pendiente.

> [!example] 🖼️ IMG-03 — CONTROL DE RUMORES VERIFICADOS Y NO VERIFICADOS  
> **Razón operativa:** El rumor sin etiqueta puede gobernar al grupo; la imagen muestra cómo clasificar y detener pánico.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, tablón de control de rumores en campamento. Columnas en español: 'rumor', 'fuente', 'evidencia', 'estado', 'acción'. Mostrar ejemplos con etiquetas: no verificado, confirmado, falso. Un coordinador habla al grupo calmadamente; una flecha muestra que solo rumores verificados cambian ruta o recursos. Estilo technical survival manual illustration, sobrio, comunitario, táctico."
> 
> **Criticidad:** 🔴 Vital

> [!danger] 🔴 RUMOR PELIGROSO  
> Si un rumor provoca carrera, acusación, violencia, acaparamiento o abandono de un punto seguro, se trata como amenaza operativa.
> 
> Alto. Verificación. Comunicación breve.

---

### 3.7 Bitácora diaria del asentamiento

> [!note] 📆 PROPÓSITO  
> Una línea diaria evita que el grupo pierda continuidad.
> 
> Se escribe al atardecer, después de revisar agua, refugio, salud y seguridad.

> [!info] 📋 BITÁCORA DIARIA
> 
> |Día|Clima|Personas|Agua|Salud|Alimento|Incidentes|Decisión mañana|
> |---|---|---|---|---|---|---|---|
> |Día ☐|sol / lluvia / ceniza / frío / calor|total ☐ / faltan ☐|fuente ☐ / tratada ☐|enfermos ☐ / heridos ☐|ración ☐|☐|☐|

> [!example] 🖼️ IMG-04 — BITÁCORA DIARIA DEL ASENTAMIENTO  
> **Razón operativa:** La bitácora de cierre impide que el campamento despierte sin memoria del día anterior.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, ritual de cierre con bitácora diaria. Persona escribe en tablilla de madera con carbón mientras responsables reportan agua, salud, alimento, incidentes y tarea de mañana. Campamento ordenado al atardecer, agua tapada, herramientas en punto fijo. Anotaciones en español: 'clima', 'personas', 'agua', 'salud', 'incidentes', 'mañana'. Estilo technical survival manual illustration, sobrio, humano, didáctico."
> 
> **Criticidad:** 🟡 Alta

---

## 4.0 SEGURIDAD Y TROUBLESHOOTING

> [!danger] 🔴 PUNTOS DE NO RETORNO  
> Intervén si:
> 
> - no hay conteo confiable;
> - rumores contradicen decisiones;
> - herramientas críticas desaparecen sin registro;
> - enfermos no están siendo revisados;
> - fuentes de agua no tienen estado claro;
> - rutas peligrosas siguen siendo usadas;
> - decisiones cambian sin comunicación;
> - una persona controla el registro para manipular recursos;
> - se humilla públicamente a enfermos o vulnerables por información sensible.

> [!warning] ⚠️ ERRORES COMUNES
> 
> - Registrar demasiado detalle y abandonar el sistema.
> - Registrar solo cuando hay crisis.
> - No distinguir hecho de rumor.
> - No actualizar rutas cerradas.
> - No borrar o corregir información vieja.
> - Guardar la bitácora donde se moja.
> - No enseñar a otro a registrar.
> - Convertir el registro en instrumento de poder personal.

> [!info] 🛠️ TABLA DE PROBLEMAS
> 
> |Problema|Causa probable|Acción|
> |---|---|---|
> |Nadie registra|no hay responsable|asignar registrador y suplente|
> |Registro se mojó|mal almacenamiento|copiar lo legible, proteger|
> |Rumores dominan|vacío informativo|reunión breve y tabla de rumores|
> |Discusión por recursos|inventario ausente|conteo visible|
> |Enfermo olvidado|registro de salud ausente|crear lista de revisión|
> |Ruta peligrosa repetida|mapa no actualizado|marcar X y comunicar|
> |Registro manipulado|poder concentrado|testigos y revisión pública|
> |Demasiadas tablas|sistema pesado|reducir a bitácora mínima|

---

## 5.0 ADAPTACIÓN GEOGRÁFICA — ECUADOR

> [!note] 🌊 COSTA  
> Priorizar registro de:
> 
> - marea;
> - zonas inundadas;
> - agua dulce disponible;
> - personas desplazadas;
> - heridas por lodo/vidrio;
> - puntos altos;
> - rumores de tsunami o saqueo;
> - mosquitos y diarrea.

> [!note] 🏔️ SIERRA  
> Priorizar registro de:
> 
> - síntomas de altura;
> - rutas con derrumbes;
> - ceniza y agua cubierta;
> - frío nocturno;
> - fuentes de agua;
> - caminos bloqueados;
> - personas que requieren abrigo;
> - señales de lahar.

> [!note] 🌳 AMAZONÍA  
> Priorizar registro de:
> 
> - rutas marcadas;
> - crecidas;
> - fuentes tratables;
> - diarrea;
> - hongos/pies;
> - insectos;
> - personas que salen y regresan;
> - lugares donde el suelo no soporta peso.

> [!info] 📊 PRIORIDAD DE REGISTRO POR BIOMA
> 
> |Bioma|Registro más crítico|
> |---|---|
> |Costa baja|altura, marea, agua dulce, personas|
> |Manglar|salida, marea, heridas, mosquitos|
> |Páramo|síntomas de frío/altura, ruta, refugio|
> |Zona volcánica|ceniza, agua cubierta, quebradas, techo|
> |Amazonía|rutas, agua, diarrea, crecida, pies|
> |Várzea|nivel de agua, marcas altas, rutas alternas|
> |Campamento 30 días|letrina, herramientas, turnos, alimentos|

---

## 6.0 CIENCIA DE GUERRILLA

> [!note] 🧠 MEMORIA BAJO ESTRÉS  
> El estrés deforma memoria. Las personas recuerdan distinto, omiten tiempo, exageran amenaza o rellenan vacíos.
> 
> El registro físico reduce disputa y permite revisar hechos sin depender del estado emocional.

> [!note] 🔁 RUMOR COMO CONTAGIO  
> El rumor se propaga porque ofrece certeza rápida.
> 
> La comunidad lo corta con método: fuente, evidencia, estado, acción.
> 
> Un rumor falso registrado como falso pierde fuerza. Un rumor ignorado puede crecer en la sombra.

> [!note] 📚 REGISTRO COMO CIVILIZACIÓN  
> La bitácora permite enseñar: qué agua enfermó, qué ruta funcionó, quién requiere medicina, qué herramienta falló, qué señal fue vista.
> 
> Sin registro, cada generación empieza desde el miedo.  
> Con registro, empieza desde experiencia.

---

## 7.0 TABLAS DE REFERENCIA

> [!info] ✅ BITÁCORA MÍNIMA SI NO HAY TIEMPO
> 
> |Dato|Registro|
> |---|---|
> |Personas presentes|☐|
> |Personas faltantes|☐|
> |Agua segura|☐|
> |Enfermos/heridos|☐|
> |Incidente del día|☐|
> |Ruta segura/peligrosa|☐|
> |Decisión de mañana|☐|

> [!info] ✅ CÓDIGO DE ESTADO DE INFORMACIÓN
> 
> |Código|Significado|
> |---|---|
> |VISTO|observado directamente|
> |OÍDO|escuchado de otro|
> |SUP|suposición|
> |CONF|confirmado por dos fuentes o evidencia|
> |FALSO|verificado como falso|
> |PEND|pendiente de verificación|

> [!info] ✅ CHECKLIST DE CIERRE DE BITÁCORA
> 
> |Verificación|Confirmado|
> |---|---|
> |Conteo actualizado|☐|
> |Agua registrada|☐|
> |Salud registrada|☐|
> |Incidentes registrados|☐|
> |Rumores etiquetados|☐|
> |Rutas actualizadas|☐|
> |Recursos críticos contados|☐|
> |Decisión de mañana escrita|☐|
> |Registro protegido de lluvia|☐|
> |Suplente conoce el sistema|☐|

> [!abstract] 🧾 SÍNTESIS OPERATIVA  
> **Registra poco, pero todos los días. Personas, agua, salud, rutas, recursos, incidentes y rumores. Marca la fuente de cada dato: visto, oído, supuesto, confirmado, falso o pendiente. El rumor no manda hasta verificarse. La bitácora protege memoria, justicia, salud y continuidad.**

> [!quote] 📜 CIERRE DOCTRINAL  
> _La comunidad que registra deja de vivir atrapada en el sobresalto._  
> _Sabe quién falta, qué agua sirve, qué ruta mata, qué herramienta queda y qué rumor fue mentira._  
> _La bitácora es una fogata de memoria: pequeña, vigilada, suficiente para que la noche no gobierne la verdad._  
> — Arquitecto Principal, Proyecto Cassandra

> [!abstract] 🖼️ ÍNDICE DE IMÁGENES OPERATIVAS
> 
> |ID|Sección|Tema|Criticidad|Razón|
> |---|---|---|---|---|
> |IMG-01|§2.0|Tablón comunitario de baja tecnología|🔴 Vital|Centraliza información operativa visible|
> |IMG-02|§3.4|Mapa comunitario de recursos y peligros|🔴 Vital|Evita repetir rutas peligrosas o perder fuentes|
> |IMG-03|§3.6|Control de rumores verificados y no verificados|🔴 Vital|Reduce pánico y decisiones por información falsa|
> |IMG-04|§3.7|Bitácora diaria del asentamiento|🟡 Alta|Establece memoria operativa diaria|

> [!info] 📊 ESTADO DEL DOCUMENTO
> 
> |Campo|Valor|
> |---|---|
> |ID|NTR-14.16.7|
> |Versión|4.2-NTR|
> |Padre|PC-14.13 Psicología de Supervivencia y Cohesión del Grupo|
> |Tipo|Nota Técnica de Referencia|
> |Estado|Validado|
> |Secciones completadas|7/7|
> |Imágenes operativas|4|
> |Diagramas Mermaid|0|
> |Tablas/checklists|15|
> |Ecuador continental|Costa, Sierra, Amazonía|
> |Apto para impresión de campo|✅ Confirmado|
