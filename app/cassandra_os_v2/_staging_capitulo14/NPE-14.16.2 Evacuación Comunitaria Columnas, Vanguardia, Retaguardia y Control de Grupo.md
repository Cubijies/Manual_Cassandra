---
id: "NPE-14.16.2"
titulo: "Evacuación Comunitaria: Columnas, Vanguardia, Retaguardia y Control de Grupo"
subtitulo: "Una comunidad en marcha no es una multitud: es una columna con memoria, ritmo y punto de reunión."
tipo: "Nota de Procedimiento Específico"
estado: "Validado"
version: "4.2-Piedra_Rosetta"
fecha_creacion: "2026-06-10"
fecha_modificacion: "2026-06-10"
autor: "Proyecto Cassandra"
capa: 3
capitulo: 14
jerarquia: "Derivada"
padre: "PC-14.9 Movimiento Seguro y Cruce de Obstáculos"
relacionados:
  - "PC-14.1 Navegación Terrestre sin Instrumentos"
  - "PC-14.7 El Kit de Supervivencia Esencial"
  - "PC-14.10 Señalización, Rescate y Comunicación sin Red"
  - "PC-14.12 Adaptación Fisiológica al Medio"
  - "PC-14.13 Psicología de Supervivencia y Cohesión del Grupo"
  - "PC-14.14 Supervivencia Infantil, Familiar y Comunitaria"
  - "PC-14.15 Protocolos Integrados por Escenario Ecuatoriano"
tags:
  - "evacuacion"
  - "comunidad"
  - "columna"
  - "movilidad"
  - "ecuador"
categorias:
  - "Supervivencia Civil"
  - "Evacuación Comunitaria"
tema_principal: "Organización segura de grupos familiares y comunitarios durante evacuación a pie"
criticidad: "Alta"
complejidad: "Alta"
dificultad: "Media"
tiempo_lectura: "40 minutos"
tiempo_ejecucion: "Inmediato a varias jornadas"
contexto: "Evacuación comunitaria sin transporte, sin comunicaciones modernas, con caminos dañados, vulnerables, carga limitada y amenazas ambientales"
objetivo: "Organizar columnas comunitarias para mover grupos grandes sin dispersión, abandono de vulnerables, pérdida de recursos ni colapso por pánico o fatiga"
riesgos:
  - "fragmentación de columna"
  - "abandono de niños o ancianos"
  - "pánico colectivo"
  - "cruces desordenados"
  - "agotamiento por ritmo excesivo"
  - "pérdida de retaguardia"
  - "conflicto por carga"
  - "extravío de subgrupos"
  - "lesiones por empuje o carrera"
  - "decisiones contradictorias"
mitigaciones:
  - "vanguardia"
  - "retaguardia"
  - "núcleo de vulnerables"
  - "señales simples"
  - "puntos de reunión"
  - "pausas sincronizadas"
  - "conteo nominal"
  - "roles por célula"
  - "marcha por tramos"
  - "prohibición de salida solitaria"
ecuador:
  costa: true
  sierra: true
  amazonia: true
  galapagos: false
activos:
  imagenes:
    - "Estructura de columna comunitaria"
    - "Cruce comunitario de obstáculo"
    - "Fragmentación de columna y reagrupamiento"
    - "Punto de reunión comunitario"
diagramas:
  - "Flujo de evacuación comunitaria"
  - "Estructura de columna por roles"
  - "Decisión ante fragmentación"
tablas:
  - "Roles de evacuación por tamaño de grupo"
  - "Checklist de salida comunitaria"
  - "Señales de columna"
  - "Pausas y conteos"
auditoria:
  completitud: "100%"
  coherencia: "Validado"
  redundancia: "Baja"
  calidad: "Alta"
---


# 🚶 NPE-14.16.2 — EVACUACIÓN COMUNITARIA: COLUMNAS, VANGUARDIA, RETAGUARDIA Y CONTROL DE GRUPO

> [!quote] 📜 EL EPÍGRAFE DEL SOBREVIVIENTE  
> _Una familia puede moverse por voz._  
> _Una comunidad necesita estructura._  
> _Si todos avanzan como individuos, el camino se queda con los lentos._

> [!abstract] 🧭 NAVEGACIÓN INTERNA
> 
> - [[#1.0 MANDATO OPERATIVO]]
> - [[#2.0 PRINCIPIOS DE EVACUACIÓN COMUNITARIA]]
> - [[#3.0 PROCEDIMIENTO PRINCIPAL]]
>     - [[#3.1 Fase 1 — Orden de salida]]
>     - [[#3.2 Fase 2 — Formación de columna]]
>     - [[#3.3 Fase 3 — Vanguardia]]
>     - [[#3.4 Fase 4 — Núcleo de vulnerables]]
>     - [[#3.5 Fase 5 — Retaguardia]]
>     - [[#3.6 Fase 6 — Pausas, conteos y señales]]
>     - [[#3.7 Fase 7 — Cruce de obstáculos]]
>     - [[#3.8 Fase 8 — Fragmentación y reagrupamiento]]
> - [[#4.0 SEGURIDAD Y TROUBLESHOOTING]]
> - [[#5.0 ADAPTACIÓN GEOGRÁFICA — ECUADOR]]
> - [[#6.0 CIENCIA DE GUERRILLA]]
> - [[#7.0 TABLAS Y CHECKLISTS]]
> - [[#ÍNDICE DE IMÁGENES OPERATIVAS]]

> [!abstract] 🔗 CONEXIONES DEL PROYECTO  
> **Padre:** [[PC-14.9 Movimiento Seguro y Cruce de Obstáculos]]
> 
> **Relacionados:**
> 
> - [[PC-14.1 Navegación Terrestre sin Instrumentos]] — rumbo, puntos de retorno y mapas de campo.
> - [[PC-14.10 Señalización, Rescate y Comunicación sin Red]] — señales de columna y puntos de reunión.
> - [[PC-14.12 Adaptación Fisiológica al Medio]] — ritmo del más vulnerable.
> - [[PC-14.13 Psicología de Supervivencia y Cohesión del Grupo]] — control de pánico y roles.
> - [[PC-14.14 Supervivencia Infantil, Familiar y Comunitaria]] — protección de niños, ancianos, embarazadas, enfermos y heridos.
> - [[PC-14.15 Protocolos Integrados por Escenario Ecuatoriano]] — evacuación de 72 horas y escenarios regionales.

---

## 1.0 MANDATO OPERATIVO

> [!danger] 🔴 REGLA MADRE  
> Una comunidad en evacuación no se mueve como multitud.
> 
> Se mueve como **columna organizada**:  
> **vanguardia — núcleo — carga — vulnerables — retaguardia — señales — conteos — puntos de reunión.**
> 
> Si no hay estructura, el grupo se fragmenta. Si se fragmenta, empieza la segunda emergencia.

> [!note] 🎯 OBJETIVO  
> Este procedimiento busca:
> 
> 1. Evacuar sin abandonar vulnerables.
> 2. Mantener dirección y cohesión.
> 3. Controlar pánico colectivo.
> 4. Evitar sobrecarga y carrera.
> 5. Gestionar obstáculos en grupo.
> 6. Mantener conteo y señales.
> 7. Reagrupar si la columna se rompe.
> 8. Llegar con capacidad funcional, no solo llegar.

---

## 2.0 PRINCIPIOS DE EVACUACIÓN COMUNITARIA

> [!note] ⚖️ PRINCIPIOS  
> **1. La columna obedece al más lento útil.**  
> El ritmo lo marca quien puede quedar atrás: niño, anciano, herido, embarazada, enfermo, cargador agotado.
> 
> **2. La vanguardia no abandona al núcleo.**  
> Explora, pero no desaparece.
> 
> **3. La retaguardia no es castigo.**  
> Es función crítica: recoge rezagados, detecta pérdida y protege cierre.
> 
> **4. Nadie sale de la columna sin avisar.**  
> Orina, agua, leña, búsqueda, exploración: todo requiere señal y retorno.
> 
> **5. Todo tramo termina con conteo.**  
> Si no se cuenta, no se sabe si la comunidad sigue completa.

> [!danger] 🔴 PROHIBICIONES  
> Prohibido durante evacuación comunitaria:
> 
> - correr salvo amenaza inmediata;
> - dejar ancianos o niños “que alcancen luego”;
> - enviar exploradores solos;
> - cruzar obstáculos sin reagrupar;
> - cambiar ruta sin transmitirlo hasta retaguardia;
> - avanzar de noche por orgullo;
> - cargar objetos que obligan a abandonar personas;
> - permitir rumores sin verificación;
> - hacer asambleas largas en zona peligrosa.

> [!note] 📊 FLUJO DE EVACUACIÓN COMUNITARIA
> 
> mermaid
> 
> ```
> flowchart TD
>     A[Orden de evacuar] --> B[Conteo nominal]
>     B --> C[Identificar vulnerables y cargas críticas]
>     C --> D[Asignar roles]
>     D --> E[Formar columna]
>     E --> F[Vanguardia evalúa ruta corta]
>     F --> G[Columna avanza por tramos]
>     G --> H[Alto y conteo]
>     H --> I{¿Obstáculo o fragmentación?}
>     I -->|No| G
>     I -->|Obstáculo| J[Reagrupar y cruzar por protocolo]
>     I -->|Fragmentación| K[Activar punto de reunión]
>     J --> H
>     K --> H
> ```

---

## 3.0 PROCEDIMIENTO PRINCIPAL

### 3.1 Fase 1 — Orden de salida

> [!note] 🧭 PROCEDIMIENTO
> 
> 1. Ordenar alto breve: nadie sale aún.
>     
> 2. Contar personas por nombre, familia o célula.
>     
> 3. Identificar vulnerables.
>     
> 4. Identificar medicamentos, agua, documentos y herramientas críticas.
>     
> 5. Reducir carga: vida desplaza pertenencias.
>     
> 6. Designar líder temporal de marcha.
>     
> 7. Designar vanguardia, núcleo, retaguardia y cuidadores.
>     
> 8. Definir destino, ruta inicial y punto de reunión alterno.
>     
> 9. Dejar mensaje físico si se abandona asentamiento.
>     
> 10. Salir en orden.
>     
> 
> > [!warning] Orden de salida  
> > Una salida rápida sin conteo parece eficiente. Es una forma veloz de perder personas.

> [!info] 📋 CONTEO INICIAL
> 
> |Categoría|Registro|
> |---|---|
> |Adultos capaces|☐|
> |Niños|☐|
> |Ancianos|☐|
> |Embarazadas|☐|
> |Enfermos|☐|
> |Heridos|☐|
> |Personas con discapacidad|☐|
> |Total|☐|

---

### 3.2 Fase 2 — Formación de columna

> [!note] 🧭 ESTRUCTURA BASE  
> Orden recomendado:
> 
> 1. **Vanguardia corta:** 2-4 personas capaces, visibles o con señal.
> 2. **Guía de ruta:** persona que conoce dirección o mapa.
> 3. **Núcleo familiar y vulnerables:** niños, ancianos, embarazadas, enfermos, heridos.
> 4. **Carga crítica:** agua, botiquín, herramientas, alimento, refugio.
> 5. **Cuerpo principal:** adultos capaces.
> 6. **Retaguardia:** 2-4 personas responsables, pacientes y firmes.
> 
> La columna debe ser compacta, no estirada hasta romperse.

> [!example] 🖼️ IMG-01 — ESTRUCTURA DE COLUMNA COMUNITARIA  
> **Razón operativa:** La distribución espacial evita abandono de vulnerables y pérdida de retaguardia.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, vista lateral y cenital de columna comunitaria de evacuación en Ecuador. Mostrar vanguardia, guía de ruta, núcleo de vulnerables en centro, carga crítica distribuida, cuerpo principal y retaguardia. Niños con cuidadores, ancianos con bastón, herido asistido, señales manuales visibles. Anotaciones en español: 'vanguardia visible', 'vulnerables al centro', 'carga crítica distribuida', 'retaguardia no abandona'. Estilo technical survival manual illustration, sobrio, táctico, didáctico."
> 
> **Criticidad:** 🔴 Vital

> [!danger] 🔴 COLUMNA ESTIRADA  
> Si la vanguardia no ve o no puede comunicarse con el núcleo, no es vanguardia. Es otro grupo perdido.
> 
> Reducir distancia o detener.

---

### 3.3 Fase 3 — Vanguardia

> [!note] 👁️ FUNCIÓN  
> La vanguardia no “se adelanta a ganar camino”.
> 
> Evalúa:
> 
> - obstáculos;
> - agua crecida;
> - derrumbes;
> - presencia humana;
> - animales;
> - ruta transitable;
> - sitio de pausa;
> - sombra/agua/refugio potencial.

> [!note] 🧭 REGLAS DE VANGUARDIA
> 
> 1. Nunca sola.
> 2. Siempre con señal sonora o visual.
> 3. No cruza obstáculo sin avisar.
> 4. No cambia ruta sin marca y mensajero.
> 5. No desaparece de línea de comunicación.
> 6. Se detiene en bifurcaciones.
> 7. Marca peligro con X o bloqueo claro.
> 8. Busca sitio de pausa antes de que el núcleo colapse.

> [!danger] 🔴 VANGUARDIA IMPULSIVA  
> Una vanguardia rápida puede llevar al grupo a una trampa: río crecido, talud, marea, zona hostil, cuesta imposible o ruta sin retorno.
> 
> Su virtud no es velocidad. Es lectura.

---

### 3.4 Fase 4 — Núcleo de vulnerables

> [!note] 🧒 FUNCIÓN  
> El núcleo protege a quienes no pueden autorregular marcha, agua, temperatura o miedo.
> 
> Debe tener:
> 
> - cuidadores asignados;
> - agua accesible;
> - abrigo/sombra;
> - silbatos infantiles si existen;
> - registro de medicación;
> - carga reducida;
> - posición central;
> - adultos estables emocionalmente.

> [!warning] ⚠️ RITMO DEL NÚCLEO  
> Si el núcleo se retrasa, la columna se detiene.  
> No se manda al núcleo a “alcanzar después”.  
> La comunidad completa se mueve según su parte más frágil.

> [!danger] 🔴 NIÑOS Y RETAGUARDIA  
> Los niños no deben quedar al final de la columna salvo que su cuidador esté allí y la retaguardia lo sepa.  
> El final es zona de pérdida silenciosa.

---

### 3.5 Fase 5 — Retaguardia

> [!quote] 📜 DOCTRINA DE RETAGUARDIA  
> _La retaguardia es la memoria de lo que la columna deja atrás._

> [!note] 🧭 FUNCIÓN  
> La retaguardia:
> 
> - confirma que nadie queda atrás;
> - recoge rezagados;
> - detecta caída, fatiga o abandono de carga;
> - transmite alto hacia adelante;
> - observa si alguien sigue a la columna;
> - marca ruta si se ordena;
> - cierra cruces;
> - verifica que señales no queden ambiguas.

> [!note] 🧭 REGLAS
> 
> 1. Retaguardia mínima: dos personas.
> 2. Deben conocer señal de alto.
> 3. Deben tener autoridad para detener columna si alguien cae.
> 4. No deben cargar tanto que pierdan movilidad.
> 5. Deben contar al cierre de cada tramo.
> 6. Deben informar al líder de marcha en cada pausa.

> [!danger] 🔴 RETAGUARDIA DÉBIL  
> Si la retaguardia está agotada, distraída o sin autoridad, la columna perderá personas sin darse cuenta.

---

### 3.6 Fase 6 — Pausas, conteos y señales

> [!note] 🧭 PAUSAS SINCRONIZADAS  
> La comunidad no descansa cuando cada quien quiere. Descansa por orden.
> 
> Pausas:
> 
> - al inicio tras 15-20 minutos para ajustar carga;
> - luego según terreno, calor, altura y vulnerables;
> - antes de obstáculos;
> - después de obstáculos;
> - antes de anochecer;
> - ante fatiga amarilla del núcleo.

> [!info] 📊 SEÑALES DE COLUMNA
> 
> |Señal|Significado|
> |---|---|
> |1 silbido corto|alto|
> |2 silbidos cortos|reagrupar|
> |3 silbidos cortos|emergencia|
> |brazo arriba cerrado|alto silencioso|
> |brazo apuntando al suelo|agacharse / reducir perfil|
> |brazos en X|no pasar / peligro|
> |tela levantada|punto de reunión visible|
> |tres golpes|atención / respuesta|

> [!note] 🧭 CONTEO DE TRAMO  
> En cada pausa:
> 
> 1. Vanguardia informa ruta.
> 2. Núcleo informa vulnerables.
> 3. Retaguardia informa rezagados.
> 4. Responsable de agua informa estado.
> 5. Responsable de salud informa pies/heridos.
> 6. Se decide continuar, pausar más, replegar o acampar.

---

### 3.7 Fase 7 — Cruce de obstáculos

> [!danger] 🔴 REGLA DE OBSTÁCULO  
> Nadie cruza un obstáculo comunitario hasta que la columna se reagrupe.
> 
> El cruce por goteo disperso mata: unos cruzan, otros quedan, el grupo se parte.

> [!note] 🧭 PROCEDIMIENTO DE CRUCE COMUNITARIO
> 
> 1. Reagrupar antes del obstáculo.
>     
> 2. Evaluar si cruzar es necesario.
>     
> 3. Vanguardia no cruza sola salvo evaluación visual inmediata y retorno.
>     
> 4. Definir orden: capaces primero para preparar salida, vulnerables con apoyo, retaguardia al final.
>     
> 5. Soltar o preparar mochilas liberables si hay agua.
>     
> 6. Pasar carga crítica con control.
>     
> 7. Contar al otro lado.
>     
> 8. Pausa posterior obligatoria.
>     
> 
> > [!warning] Vulnerables primero o después  
> > No hay regla universal. En algunos cruces, adultos capaces cruzan primero para preparar recepción. En otros, se evacúa primero al vulnerable si el peligro atrás aumenta. Decide por riesgo real.

> [!example] 🖼️ IMG-02 — CRUCE COMUNITARIO DE OBSTÁCULO  
> **Razón operativa:** El cruce comunitario requiere orden, recepción, vulnerables asistidos y conteo al otro lado.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, comunidad cruzando obstáculo en Ecuador. Mostrar grupo detenido antes de arroyo bajo, adultos capaces preparando paso, vulnerable asistido en centro, carga crítica pasada con cuerda simple no lesiva, retaguardia esperando hasta el final, conteo al otro lado. Panel rojo: personas cruzando dispersas y separando el grupo. Anotaciones en español: 'reagrupar antes', 'cruzar por orden', 'contar después', 'mochila liberable'. Estilo technical survival manual illustration, sobrio, didáctico."
> 
> **Criticidad:** 🔴 Vital

---

### 3.8 Fase 8 — Fragmentación y reagrupamiento

> [!danger] 🔴 SI LA COLUMNA SE FRAGMENTA  
> Orden inmediata: **alto y punto de reunión**.
> 
> No todos corren hacia todos.  
> Se activa el último punto común o el punto predefinido.

> [!note] 🧭 PROCEDIMIENTO
> 
> 1. Vanguardia se detiene.
>     
> 2. Retaguardia se detiene.
>     
> 3. Nadie cambia de ruta.
>     
> 4. Se emiten señales acordadas.
>     
> 5. Se envía una pareja mensajera solo si la ruta es clara.
>     
> 6. El núcleo de vulnerables no se mueve sin orden.
>     
> 7. Si no hay reencuentro rápido, volver al último punto común marcado.
>     
> 8. Si cae la luz, refugio y señales.
>     
> 
> > [!warning] Fragmentación nocturna  
> > De noche, reagrupar corriendo puede empeorar. Señales, punto fijo y refugio son prioridad.

> [!example] 🖼️ IMG-03 — FRAGMENTACIÓN DE COLUMNA Y REAGRUPAMIENTO  
> **Razón operativa:** La reacción instintiva es correr; la correcta es fijar puntos y usar señales.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, columna comunitaria fragmentada en sendero ecuatoriano. Mostrar vanguardia detenida, núcleo con vulnerables fijo, retaguardia fija, señales de silbato, flechas hacia último punto común marcado con círculo de piedras. Panel rojo: personas corriendo en direcciones opuestas. Anotaciones en español: 'alto', 'no correr', 'último punto común', 'señales', 'pareja mensajera solo si ruta clara'. Estilo technical survival manual illustration, sobrio, táctico."
> 
> **Criticidad:** 🔴 Vital

---

## 4.0 SEGURIDAD Y TROUBLESHOOTING

> [!danger] 🔴 PUNTOS DE NO RETORNO  
> Detén la evacuación normal si:
> 
> - falta una persona;
> - vulnerable entra en fatiga roja;
> - agua se agota;
> - ruta queda bloqueada;
> - la columna se estira más allá de comunicación;
> - hay amenaza humana cercana;
> - cae la noche sin refugio;
> - cruce divide al grupo;
> - retaguardia pierde contacto;
> - rumores provocan carrera.

> [!info] 🛠️ TABLA DE PROBLEMAS
> 
> |Problema|Causa probable|Acción|
> |---|---|---|
> |Vanguardia se aleja|exceso de velocidad|alto y reducir distancia|
> |Vulnerables se retrasan|ritmo alto/carga|redistribuir y pausar|
> |Retaguardia pierde contacto|columna estirada|detener columna|
> |Discusión por carga|injusticia percibida|revisar carga visible|
> |Niños se dispersan|falta de cuidador|asignar adulto y centro|
> |Rumor de peligro|información no verificada|alto breve y confirmar|
> |Cruce bloquea columna|mala evaluación|buscar alternativa o replegar|
> |Herido empeora|marcha forzada|transporte o refugio|
> |Grupo quiere correr|pánico|voz única, tarea, ritmo|

> [!warning] ⚠️ ERRORES COMUNES
> 
> - Poner al líder siempre adelante y dejar el centro sin mando.
> - No dar autoridad a retaguardia.
> - Hacer pausa cuando los rápidos quieren, no cuando los lentos necesitan.
> - No contar tras cruces.
> - Dejar que cada familia decida ruta separada.
> - Sobrecargar a adolescentes fuertes hasta lesionarlos.
> - Ignorar al cuidador agotado.
> - No dejar mensaje al abandonar asentamiento.

---

## 5.0 ADAPTACIÓN GEOGRÁFICA — ECUADOR

> [!note] 🌊 COSTA  
> **Riesgos:** tsunami, inundación, calor, marea, manglar, lodo, saqueo oportunista.
> 
> **Adaptación:**
> 
> - ruta hacia altura;
> - columna compacta;
> - niños al centro;
> - agua y sombra;
> - no cruzar esteros crecidos;
> - puntos de reunión altos.

> [!note] 🏔️ SIERRA  
> **Riesgos:** altura, frío, niebla, derrumbes, ceniza, caminos estrechos.
> 
> **Adaptación:**
> 
> - ritmo lento;
> - abrigo accesible;
> - vanguardia no entra en niebla sin referencia;
> - retaguardia vigila síntomas de altura;
> - puntos de reunión visibles: rocas, capillas, lomas, cruces de camino.

> [!note] 🌳 AMAZONÍA  
> **Riesgos:** selva cerrada, ríos, várzea, barro, insectos, extravío.
> 
> **Adaptación:**
> 
> - columna corta;
> - marcas frecuentes a altura de ojos;
> - machete en vanguardia y otro en retaguardia si existe;
> - no perseguir sonidos de agua;
> - pausas para pies y humedad;
> - no dividir familias en vegetación cerrada.

> [!info] 📊 ADAPTACIÓN POR SUB-BIOMA
> 
> |Sub-bioma|Ajuste de columna|
> |---|---|
> |Costa baja|prioridad altura; no carga pesada|
> |Manglar|evitar; si inevitable, fila corta y vara|
> |Bosque seco|pausas de sombra; agua controlada|
> |Páramo|columna compacta; señales sonoras|
> |Bosque nublado|marcas frecuentes; no separar|
> |Zona volcánica|evitar quebradas; proteger respiración|
> |Amazonía tierra firme|tramos cortos; mirar atrás|
> |Várzea|rutas altas; conteo tras cada paso crítico|
> |Moretal|no entrar en línea recta; retroceso temprano|

---

## 6.0 CIENCIA DE GUERRILLA

> [!note] 🧠 MULTITUD VS. COLUMNA  
> Una multitud responde al estímulo inmediato: ruido, miedo, carrera, rumor.  
> Una columna responde a estructura: roles, señales, ritmo, conteo.
> 
> La diferencia no es moral. Es diseño.

> [!note] 🫁 RITMO Y FISIOLOGÍA  
> El grupo grande gasta más tiempo en iniciar, detener, cruzar y reagrupar.  
> Si el ritmo se define por los rápidos, los lentos entran en fatiga roja.
> 
> La fatiga roja de un vulnerable se convierte en crisis para todos.

> [!note] 🔊 COMUNICACIÓN EN CADENA  
> En grupos grandes, la orden debe viajar: vanguardia → núcleo → retaguardia y volver.  
> Una orden que no llega al final no existe.
> 
> Usa señales simples y repetición.

---

## 7.0 TABLAS Y CHECKLISTS

> [!info] ✅ CHECKLIST DE SALIDA COMUNITARIA
> 
> |Verificación|Confirmado|
> |---|---|
> |Conteo total|☐|
> |Vulnerables identificados|☐|
> |Cuidadores asignados|☐|
> |Vanguardia asignada|☐|
> |Retaguardia asignada|☐|
> |Carga crítica distribuida|☐|
> |Señales acordadas|☐|
> |Ruta y destino inicial definidos|☐|
> |Punto de reunión alterno|☐|
> |Mensaje físico dejado|☐|

> [!info] ✅ CHECKLIST DE PAUSA
> 
> |Verificación|Confirmado|
> |---|---|
> |Vanguardia informa ruta|☐|
> |Núcleo informa vulnerables|☐|
> |Retaguardia informa cierre|☐|
> |Agua revisada|☐|
> |Pies/heridos revisados|☐|
> |Carga redistribuida|☐|
> |Próximo tramo definido|☐|

> [!info] 🛑 DECISIÓN RÁPIDA
> 
> |Condición|Decisión|
> |---|---|
> |Columna estirada|detener y compactar|
> |Vulnerable agotado|pausa y redistribución|
> |Falta persona|activar protocolo de extraviado|
> |Obstáculo mayor|reagrupar antes de cruzar|
> |Noche cercana|refugio, no distancia|
> |Rumor sin fuente|verificar antes de mover|
> |Vanguardia sin contacto|detenerla o reemplazar|
> |Retaguardia débil|reforzar cierre|

> [!abstract] 🧾 SÍNTESIS OPERATIVA  
> **Conteo. Roles. Vanguardia visible. Vulnerables al centro. Retaguardia con autoridad. Carga crítica distribuida. Pausas sincronizadas. Cruces con reagrupamiento. Señales simples. Si la columna se fragmenta: alto, último punto común, señales. La comunidad llega junta o no llegó.**

> [!quote] 📜 CIERRE DOCTRINAL  
> _Evacuar una comunidad es mover un cuerpo grande hecho de muchos cuerpos pequeños._  
> _Si olvidas al último, la cabeza no ha sobrevivido: solo se ha separado._  
> _La columna justa no corre con los fuertes; camina para que los débiles sigan dentro del círculo._  
> — Arquitecto Principal, Proyecto Cassandra

> [!abstract] 🖼️ ÍNDICE DE IMÁGENES OPERATIVAS
> 
> |ID|Sección|Tema|Criticidad|Razón|
> |---|---|---|---|---|
> |IMG-01|§3.2|Estructura de columna comunitaria|🔴 Vital|Evita abandono y dispersión|
> |IMG-02|§3.7|Cruce comunitario de obstáculo|🔴 Vital|Ordena cruces sin fragmentar grupo|
> |IMG-03|§3.8|Fragmentación y reagrupamiento|🔴 Vital|Evita carrera caótica y pérdida secundaria|

> [!info] 📊 ESTADO DEL DOCUMENTO
> 
> |Campo|Valor|
> |---|---|
> |ID|NPE-14.16.2|
> |Versión|4.2-NPE|
> |Padre|PC-14.9 Movimiento Seguro y Cruce de Obstáculos|
> |Tipo|Nota de Procedimiento Específico|
> |Estado|Validado|
> |Secciones completadas|7/7|
> |Imágenes operativas|3|
> |Diagramas Mermaid|1|
> |Tablas/checklists|6|
> |Ecuador continental|Costa, Sierra, Amazonía|
> |Apto para impresión de campo|✅ Confirmado|
