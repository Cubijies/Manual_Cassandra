---
id: "NTA-14.16.5"
titulo: "Seguridad Civil del Campamento ante Amenaza Humana No Militar"
subtitulo: "La mejor defensa civil es no parecer presa, no provocar y poder retirarse antes de quedar atrapado."
tipo: "Nota Técnica de Apoyo"
estado: "Validado"
version: "4.2-Piedra_Rosetta"
fecha_creacion: "2026-06-10"
fecha_modificacion: "2026-06-10"
autor: "Proyecto Cassandra"
capa: 3
capitulo: 14
jerarquia: "Derivada"
padre: "PC-14.0 Habilidades de Supervivencia y Adaptación al Medio - Principios"
relacionados:
  - "PC-14.6 Construcción de Refugios de Emergencia por Bioma"
  - "PC-14.10 Señalización, Rescate y Comunicación sin Red"
  - "PC-14.13 Psicología de Supervivencia y Cohesión del Grupo"
  - "PC-14.14 Supervivencia Infantil, Familiar y Comunitaria"
  - "PC-14.15 Protocolos Integrados por Escenario Ecuatoriano"
  - "NPE-14.16.6 Gestión de Sueño, Turnos y Vigilancia Prolongada"
tags:
  - "seguridad_civil"
  - "campamento"
  - "amenaza_humana"
  - "desescalada"
  - "proteccion"
categorias:
  - "Supervivencia Civil"
  - "Seguridad Pasiva"
tema_principal: "Doctrina civil no ofensiva para reducir exposición, controlar accesos, recibir desconocidos, proteger vulnerables y replegarse ante amenaza humana"
criticidad: "Alta"
complejidad: "Media"
dificultad: "Media"
tiempo_lectura: "40 minutos"
tiempo_ejecucion: "Continuo desde instalación del campamento"
contexto: "Colapso sistémico, evacuación, asentamiento temporal o campamento aislado con posible presencia de desconocidos, saqueo oportunista, tensión por recursos o inseguridad comunitaria"
objetivo: "Establecer medidas no ofensivas de seguridad civil, observación, desescalada, control de información, protección de vulnerables y repliegue seguro"
riesgos:
  - "saqueo oportunista"
  - "conflicto por recursos"
  - "pánico"
  - "delación por humo o luz"
  - "aislamiento de vulnerables"
  - "acceso no controlado"
  - "rumores"
  - "violencia interna o externa"
  - "provocación accidental"
  - "repliegue tardío"
mitigaciones:
  - "perfil bajo"
  - "perímetro pasivo no lesivo"
  - "control de luz humo y ruido"
  - "punto de recepción"
  - "turnos de observación"
  - "señales internas"
  - "reservas discretas"
  - "desescalada verbal"
  - "rutas de repliegue"
  - "protección de niños y vulnerables"
ecuador:
  costa: true
  sierra: true
  amazonia: true
  galapagos: false
activos:
  imagenes:
    - "Zonificación de seguridad civil del campamento"
    - "Punto de recepción de desconocidos"
    - "Disciplina de luz humo y ruido"
    - "Ruta de repliegue familiar y comunitaria"
diagramas:
  - "Flujo de encuentro con desconocidos"
  - "Matriz visibilidad versus seguridad"
  - "Decisión recibir rechazar replegar"
tablas:
  - "Niveles de alerta civil"
  - "Checklist de seguridad pasiva"
  - "Protocolo de recepción"
  - "Señales internas"
auditoria:
  completitud: "100%"
  coherencia: "Validado"
  redundancia: "Baja"
  calidad: "Alta"
---

# 🛡️ NTA-14.16.5 — SEGURIDAD CIVIL DEL CAMPAMENTO ANTE AMENAZA HUMANA NO MILITAR

> [!quote] 📜 EL EPÍGRAFE DEL SOBREVIVIENTE  
> _No todo extraño es enemigo._  
> _No toda necesidad ajena es amenaza._  
> _Pero un campamento sin criterio invita al hambre, al miedo y al abuso a decidir por él._

> [!abstract] 🧭 NAVEGACIÓN INTERNA
> 
> - [[#1.0 MANDATO OPERATIVO]]
> - [[#2.0 LÍMITES ÉTICOS Y DOCTRINA]]
> - [[#3.0 PRINCIPIOS DE SEGURIDAD PASIVA]]
>     - [[#3.1 Perfil bajo]]
>     - [[#3.2 Perímetro pasivo no lesivo]]
>     - [[#3.3 Disciplina de luz, humo y ruido]]
>     - [[#3.4 Punto de recepción]]
>     - [[#3.5 Turnos de observación]]
>     - [[#3.6 Reservas discretas]]
>     - [[#3.7 Desescalada verbal]]
>     - [[#3.8 Repliegue]]
> - [[#4.0 SEGURIDAD Y TROUBLESHOOTING]]
> - [[#5.0 ADAPTACIÓN GEOGRÁFICA — ECUADOR]]
> - [[#6.0 CIENCIA DE GUERRILLA]]
> - [[#7.0 TABLAS Y CHECKLISTS]]
> - [[#ÍNDICE DE IMÁGENES OPERATIVAS]]

> [!abstract] 🔗 CONEXIONES DEL PROYECTO  
> **Padre:** [[PC-14.0 Habilidades de Supervivencia y Adaptación al Medio - Principios]]
> 
> **Relacionados:**
> 
> - [[PC-14.6 Construcción de Refugios de Emergencia por Bioma]] — selección de sitio, visibilidad, rutas de escape.
> - [[PC-14.10 Señalización, Rescate y Comunicación sin Red]] — señales internas y comunicación discreta.
> - [[PC-14.13 Psicología de Supervivencia y Cohesión del Grupo]] — conflicto, pánico, rumores y cohesión.
> - [[PC-14.14 Supervivencia Infantil, Familiar y Comunitaria]] — protección de vulnerables.
> - [[NPE-14.16.6 Gestión de Sueño, Turnos y Vigilancia Prolongada]] — turnos y vigilancia nocturna.

---

## 1.0 MANDATO OPERATIVO

> [!danger] 🔴 REGLA MADRE  
> La seguridad civil del campamento no busca confrontación.
> 
> Busca:
> 
> - **evitar ser objetivo fácil;**
> - **detectar aproximaciones temprano;**
> - **recibir desconocidos sin entregar el campamento;**
> - **proteger vulnerables;**
> - **replegarse antes de quedar atrapado.**

> [!note] 🎯 OBJETIVO  
> Esta nota establece doctrina para:
> 
> 1. Reducir firma visible, sonora y olfativa.
> 2. Organizar perímetro pasivo no lesivo.
> 3. Controlar acceso al campamento.
> 4. Desescalar encuentros tensos.
> 5. Gestionar intercambio sin exponer reservas.
> 6. Proteger niños, ancianos, enfermos y herramientas críticas.
> 7. Decidir cuándo recibir, rechazar, ocultar, negociar o replegar.

---

## 2.0 LÍMITES ÉTICOS Y DOCTRINA

> [!danger] 🔴 LÍMITE DOCTRINAL  
> Este protocolo **no** enseña tácticas ofensivas, emboscadas, trampas lesivas, intimidación armada ni daño preventivo.
> 
> La doctrina Cassandra en seguridad civil es:  
> **evadir, desescalar, observar, proteger, retirar y preservar humanidad.**

> [!warning] ⚠️ NO MILITARIZAR EL CAMPAMENTO  
> Un campamento familiar no debe convertirse en fortaleza agresiva.
> 
> La agresividad visible puede:
> 
> - provocar ataques;
> - asustar aliados;
> - romper confianza interna;
> - traumatizar niños;
> - atraer confrontación por estatus;
> - convertir miedo en gobierno.

> [!note] ⚖️ PRINCIPIO DE PROPORCIONALIDAD  
> La respuesta debe ajustarse a la amenaza:
> 
> - **Curioso aislado:** recepción prudente.
> - **Persona hambrienta no agresiva:** ayuda limitada si el grupo puede.
> - **Grupo desconocido:** distancia, vocero, no revelar reservas.
> - **Conducta hostil:** cortar contacto y replegar si es posible.
> - **Amenaza inmediata:** proteger personas, retirarse, señal interna.
> 
> No confundas pobreza con amenaza. No confundas amenaza con oportunidad de dominar.

---

## 3.0 PRINCIPIOS DE SEGURIDAD PASIVA

### 3.1 Perfil bajo

> [!note] 🧭 PRINCIPIO  
> Perfil bajo significa reducir señales innecesarias de riqueza, desorden, vulnerabilidad o abundancia.
> 
> No significa vivir oculto hasta enfermar. Significa no anunciar recursos a distancia sin necesidad.

> [!note] ✅ MEDIDAS
> 
> - Fuego pequeño y controlado.
> - Humo reducido salvo señal deliberada.
> - Luz nocturna mínima.
> - Herramientas guardadas, no exhibidas.
> - Raciones fuera de vista.
> - Basura gestionada para no delatar comida.
> - Ruido bajo al atardecer y noche.
> - Rutas de entrada no obvias si hay amenaza.
> - Señales visibles solo si buscan rescate o aliados.

> [!warning] ⚠️ PERFIL BAJO NO ES PARANOIA  
> Si ocultas tanto el campamento que los propios miembros no lo encuentran, fallaste.  
> Perfil bajo debe equilibrarse con seguridad interna, señalización del grupo y punto de reunión.

> [!note] 📊 MATRIZ VISIBILIDAD VS. SEGURIDAD
> 
> mermaid
> 
> ```
> quadrantChart
>     title Visibilidad del campamento vs. seguridad civil
>     x-axis Baja visibilidad --> Alta visibilidad
>     y-axis Bajo riesgo humano --> Alto riesgo humano
>     quadrant-1 Visible aceptable
>     quadrant-2 Visible solo por rescate
>     quadrant-3 Perfil bajo equilibrado
>     quadrant-4 Reducir firma / replegar
>     Campamento familiar en zona aliada: [0.60, 0.20]
>     Humo grande sin rescate esperado: [0.85, 0.70]
>     Luz nocturna en ruta transitada: [0.75, 0.80]
>     Refugio oculto con punto interno marcado: [0.30, 0.45]
> ```

---

### 3.2 Perímetro pasivo no lesivo

> [!note] 🧭 PRINCIPIO  
> El perímetro pasivo alerta, ordena y retrasa. No hiere.
> 
> Debe ayudar al grupo a saber si alguien se aproxima y a dirigir visitantes hacia un punto de recepción.

> [!danger] 🔴 PROHIBIDO  
> No usar trampas lesivas.  
> No colocar punzones, lazos de daño, fosas, mecanismos de caída ni objetos diseñados para herir.
> 
> Un niño, un aliado, un enfermo desorientado o un miembro del grupo puede cruzar de noche.

> [!note] ✅ MEDIDAS DE PERÍMETRO PASIVO
> 
> - Ramas secas que crujan en accesos secundarios.
> - Piedras o latas recuperadas que suenen al moverse.
> - Cuerda baja visible para miembros, no oculta para hacer caer.
> - Sendero preferente hacia punto de recepción.
> - Zona de herramientas lejos del borde.
> - Animales domésticos controlados, no sueltos agresivamente.
> - Señales internas discretas: piedra movida, rama levantada, tela pequeña.
> - Retiro de maleza cerca del refugio para visibilidad corta.

> [!example] 🖼️ IMG-01 — ZONIFICACIÓN DE SEGURIDAD CIVIL DEL CAMPAMENTO  
> **Razón operativa:** El campamento debe diferenciar zona familiar, almacenamiento, recepción, perímetro pasivo y ruta de repliegue sin crear trampas lesivas.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, vista cenital de campamento civil ecuatoriano con seguridad pasiva. Mostrar zona de sueño familiar protegida, zona de herramientas, agua y comida discretas, punto de recepción alejado del núcleo, perímetro de ramas secas sonoras no lesivas, ruta de repliegue marcada, observador en punto seguro. Anotaciones en español: 'perímetro pasivo no lesivo', 'punto de recepción', 'núcleo familiar', 'reservas discretas', 'ruta de repliegue'. Estilo technical survival manual illustration, sobrio, didáctico."
> 
> **Criticidad:** 🔴 Vital

---

### 3.3 Disciplina de luz, humo y ruido

> [!quote] 📜 DOCTRINA DE FIRMA  
> _La luz llama ojos._  
> _El humo llama narices._  
> _El ruido llama preguntas._

> [!note] 🧭 PROCEDIMIENTO  
> Al atardecer:
> 
> 1. Reducir fuego a lo necesario.
> 2. Cocinar antes de noche si hay amenaza humana.
> 3. Tapar brasas o usar pantalla si procede y es seguro.
> 4. Evitar linternas abiertas; usar luz baja, cubierta y dirigida al suelo.
> 5. Prohibir gritos salvo emergencia.
> 6. Cerrar cocina y basura para reducir olor.
> 7. Mover conversaciones sensibles lejos de bordes.
> 8. Definir señal interna de silencio.

> [!warning] ⚠️ HUMO COMO SEÑAL  
> El humo puede pedir rescate o delatar reservas.  
> Antes de hacer señal visible, decide destinatario.  
> Si no sabes quién verá el humo, asume que cualquiera puede verlo.

> [!example] 🖼️ IMG-02 — DISCIPLINA DE LUZ, HUMO Y RUIDO  
> **Razón operativa:** La firma del campamento se ve y oye antes que las personas; reducirla previene encuentros no deseados.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, comparación nocturna de campamento. Panel verde: fuego pequeño protegido, luz baja dirigida al suelo, personas hablando bajo, comida guardada, humo mínimo. Panel rojo: fogata grande, linterna apuntando al bosque, gritos, humo visible, basura con olor. Anotaciones en español: 'luz baja', 'humo mínimo', 'ruido controlado', 'cocina cerrada', 'firma visible'. Estilo technical survival manual illustration, sobrio, nocturno."
> 
> **Criticidad:** 🔴 Vital

---

### 3.4 Punto de recepción

> [!note] 🎯 PRINCIPIO  
> No se recibe a desconocidos dentro del núcleo del campamento.
> 
> Se crea un punto de recepción: visible, separado del sueño, lejos de reservas, con salida para el grupo y sin encerrar al visitante.

> [!note] 🧭 PROCEDIMIENTO DE RECEPCIÓN
> 
> 1. Una sola persona habla como vocero.
> 2. Otra observa en silencio.
> 3. Niños y vulnerables permanecen fuera de vista directa si hay tensión.
> 4. No mostrar ubicación de reservas, botiquín ni herramientas críticas.
> 5. Mantener distancia respetuosa.
> 6. Preguntar: nombre, origen, necesidad, número de personas, dirección.
> 7. Ofrecer ayuda limitada si es posible sin comprometer supervivencia.
> 8. No permitir entrada inmediata al núcleo salvo emergencia médica clara y controlada.
> 9. Si el encuentro se tensa, terminar conversación y replegar al núcleo o ruta secundaria.

> [!danger] 🔴 NO RODEAR NI HUMILLAR  
> Rodear a un desconocido puede provocar pánico o agresión.  
> Humillar a alguien hambriento o asustado puede convertir necesidad en hostilidad.
> 
> Firmeza sin crueldad.

> [!example] 🖼️ IMG-03 — PUNTO DE RECEPCIÓN DE DESCONOCIDOS  
> **Razón operativa:** Recibir dentro del núcleo expone niños, reservas y herramientas; el punto de recepción crea distancia sin agresión.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, punto de recepción de desconocidos en campamento ecuatoriano. Mostrar campamento al fondo, núcleo familiar protegido, punto de recepción a distancia con vocero y observador, visitante de pie con espacio de salida, reservas fuera de vista. Anotaciones en español: 'vocero único', 'distancia respetuosa', 'núcleo protegido', 'no mostrar reservas', 'salida libre'. Estilo technical survival manual illustration, sobrio, civil, no agresivo."
> 
> **Criticidad:** 🔴 Vital

---

### 3.5 Turnos de observación

> [!note] 👁️ PRINCIPIO  
> Observación no es paranoia. Es lectura de cambios.
> 
> Se observa: rutas, humo ajeno, voces, perros, luces, pisadas, herramientas faltantes, cambios en animales, señales de seguimiento y estado de reservas.

> [!note] ✅ REGLAS
> 
> - Turnos cortos.
> - Observadores hidratados y abrigados.
> - No perseguir ruidos solos.
> - Reporte breve en cada relevo.
> - Observación discreta, no provocadora.
> - Registro de incidentes.
> - Prioridad de descanso: un observador agotado no observa.

> [!warning] ⚠️ OBSERVACIÓN Y SESGO  
> El miedo convierte sombras en enemigos.  
> Registrar hechos: dirección, hora, sonido, cantidad, evidencia.  
> No registrar fantasías como certezas.

---

### 3.6 Reservas discretas

> [!note] 🎯 PRINCIPIO  
> No concentres ni exhibas todos los recursos.
> 
> Pero tampoco los escondas tan bien que el grupo los pierda o una sola persona los controle.

> [!note] ✅ MEDIDAS
> 
> - Dividir reservas críticas: agua, fuego, medicinas, sal, semillas, herramientas pequeñas.
> - Mantener inventario.
> - Evitar que visitantes vean todo.
> - Crear reserva de emergencia conocida por responsables confiables.
> - No mentir al grupo sobre recursos esenciales; la confianza interna vale tanto como la reserva.
> - Proteger medicinas y documentos.
> - No usar comida como instrumento de poder personal.

> [!danger] 🔴 ACAPARAMIENTO INTERNO  
> Ocultar recursos al propio grupo para dominarlo destruye cohesión.
> 
> Discreción externa no autoriza tiranía interna.

---

### 3.7 Desescalada verbal

> [!quote] 📜 DOCTRINA DE PALABRA  
> _La palabra puede abrir camino o cerrar puños._  
> _En escasez, una frase torpe pesa más que una piedra._

> [!note] 🧭 PROCEDIMIENTO DE DESESCALADA
> 
> 1. Voz baja.
> 2. Manos visibles, postura no amenazante.
> 3. Frases cortas.
> 4. Reconocer necesidad sin prometer lo imposible.
> 5. No insultar, no burlarse, no desafiar.
> 6. Ofrecer opciones limitadas: “Podemos dar agua aquí. No podemos abrir el campamento.”
> 7. Repetir límites.
> 8. Mantener salida para ambas partes.
> 9. Si sube agresión, terminar contacto.

> [!info] 📋 FRASES ÚTILES
> 
> |Situación|Frase|
> |---|---|
> |Persona pide ayuda|“Podemos hablar aquí. ¿Qué necesitas primero: agua, herida o dirección?”|
> |No se puede compartir mucho|“Podemos dar poco sin poner en riesgo a niños y enfermos.”|
> |Quiere entrar|“El campamento interno está cerrado. Te atendemos en este punto.”|
> |Grupo se agita|“Bajemos la voz. Una persona habla.”|
> |Amenaza verbal|“No queremos conflicto. Nos retiramos ahora.”|
> |Rumor|“¿Quién lo vio? ¿Dónde? ¿Cuándo?”|

> [!danger] 🔴 NO DISCUTIR CON AGRESIÓN ESCALANDO  
> Si alguien se acerca gritando, amenaza, intenta rodear, exige entrar o manipula herramientas, no busques ganar debate.
> 
> Corta contacto, protege vulnerables, repliégate si es posible.

---

### 3.8 Repliegue

> [!note] 🎯 PRINCIPIO  
> Replegarse no es huir sin orden. Es mover el grupo hacia una posición más segura antes de quedar encerrado.

> [!note] 🧭 PROCEDIMIENTO DE REPLIEGUE
> 
> 1. Definir señal interna.
> 2. Cuidadores toman vulnerables.
> 3. Tomar núcleo vital: agua, medicinas, documentos, fuego, abrigo, filo, señal.
> 4. No discutir pertenencias.
> 5. Mover por ruta predefinida.
> 6. Retaguardia confirma salida.
> 7. Dejar señal solo si no compromete seguridad.
> 8. Reagrupar en punto alterno.
> 9. Contar personas.
> 10. Decidir: volver, mover más o establecer nuevo campamento.

> [!example] 🖼️ IMG-04 — RUTA DE REPLIEGUE FAMILIAR Y COMUNITARIA  
> **Razón operativa:** El repliegue falla si no hay ruta, señal, núcleo vital y punto alterno.
> 
> **Prompt Midjourney / DALL-E:**  
> "Ilustración técnica de manual de supervivencia, ruta de repliegue de campamento civil ecuatoriano. Mostrar campamento, señal interna discreta, cuidadores tomando niños y anciano, mochila núcleo, ruta secundaria marcada hacia punto alterno elevado, retaguardia cerrando. Anotaciones en español: 'señal de repliegue', 'núcleo vital', 'vulnerables primero', 'punto alterno', 'conteo al llegar'. Estilo technical survival manual illustration, sobrio, táctico, no militar."
> 
> **Criticidad:** 🔴 Vital

> [!danger] 🔴 REPLIEGUE TARDÍO  
> Si esperas a estar rodeado, sin luz, con niños dormidos o agua agotada, el repliegue se vuelve caos.
> 
> Repliega temprano cuando la tendencia es clara.

---

## 4.0 SEGURIDAD Y TROUBLESHOOTING

> [!danger] 🔴 PUNTOS DE NO RETORNO  
> Replegar, cerrar contacto o cambiar postura si:
> 
> - desconocidos intentan entrar al núcleo;
> - preguntan insistentemente por reservas;
> - rodean el campamento;
> - el grupo interno entra en pánico;
> - niños o vulnerables quedan expuestos;
> - aparece amenaza verbal persistente;
> - se detecta robo de herramientas críticas;
> - fuego/luz/humo delata posición ante tensión;
> - el vocero pierde calma;
> - noche se acerca y el contacto sigue incierto.

> [!warning] ⚠️ ERRORES COMUNES
> 
> - Mostrar todas las reservas por compasión impulsiva.
> - Negar ayuda con crueldad y provocar resentimiento.
> - Dejar entrar desconocidos al núcleo sin control.
> - No tener vocero.
> - Gritar desde el miedo.
> - Dejar herramientas críticas visibles.
> - No tener ruta de repliegue.
> - Confundir vigilancia con persecución.
> - Permitir que rumores decidan seguridad.
> - Usar trampas lesivas que dañen aliados o niños.

> [!info] 🛠️ TABLA DE PROBLEMAS
> 
> |Problema|Causa probable|Acción|
> |---|---|---|
> |Visitante insiste en entrar|necesidad o intención dudosa|mantener punto de recepción|
> |Grupo interno entra en pánico|falta de roles|vocero, cuidadores, señal interna|
> |Reservas visibles|mala zonificación|ocultar/redistribuir discretamente|
> |Rumores de amenaza|información débil|registrar y verificar|
> |Guardia persigue ruido|mala doctrina|prohibir salida solitaria|
> |Niños se acercan a extraños|falta de zona infantil|cuidador y límites|
> |Intercambio se tensa|expectativas no claras|terminar con frase breve|
> |Campamento demasiado visible|fuego/luz/humo|reducir firma|

---

## 5.0 ADAPTACIÓN GEOGRÁFICA — ECUADOR

> [!note] 🌊 COSTA  
> **Riesgos:** hacinamiento tras inundación, saqueo oportunista, calor, puntos altos disputados, agua escasa, rutas visibles.
> 
> **Adaptación:**
> 
> - punto de recepción en zona ventilada;
> - agua y niños fuera de vista directa;
> - señales comunitarias claras;
> - repliegue hacia altura;
> - evitar fogatas visibles innecesarias en costa baja.

> [!note] 🏔️ SIERRA  
> **Riesgos:** aislamiento por derrumbes, frío nocturno, disputas por abrigo/agua, ceniza, caminos estrechos.
> 
> **Adaptación:**
> 
> - recepción fuera del refugio térmico;
> - no exponer enfermos al frío por seguridad mal diseñada;
> - señales sonoras en niebla;
> - repliegue lateral fuera de quebradas.

> [!note] 🌳 AMAZONÍA  
> **Riesgos:** aislamiento, rutas fluviales, encuentros en riberas, visibilidad corta, dependencia de puntos de desembarco.
> 
> **Adaptación:**
> 
> - recepción en borde controlado, no dentro del campamento;
> - marcas discretas;
> - no perseguir voces en selva;
> - reserva seca y medicinas alejadas de humedad y mirada externa.

> [!info] 📊 ADAPTACIÓN POR SUB-BIOMA
> 
> |Sub-bioma|Riesgo humano típico|Medida|
> |---|---|---|
> |Costa inundada|disputa por altura/agua|punto de recepción y reparto limitado|
> |Manglar|rutas estrechas y emboscamiento accidental|no recibir en lodo/canal|
> |Bosque seco|visibilidad amplia|perfil bajo de humo/luz|
> |Páramo|refugio escaso|no revelar todo abrigo/reserva|
> |Zona volcánica|pánico por ceniza|información verificada y rutas altas|
> |Amazonía ribereña|llegada por río|recepción fuera del núcleo|
> |Várzea|campamento limitado por agua|rutas de repliegue elevadas|

---

## 6.0 CIENCIA DE GUERRILLA

> [!note] 🧠 AMENAZA Y PERCEPCIÓN  
> Bajo miedo, el cerebro clasifica rápido: amigo, enemigo, recurso, peligro. Esa velocidad salva a veces, pero también crea errores.
> 
> La doctrina reduce errores con distancia, vocero, observador y tiempo.

> [!note] 👥 DESINDIVIDUACIÓN  
> En grupos tensos, las personas pueden actuar de forma más impulsiva que solas.
> 
> Un punto de recepción evita que dos grupos se mezclen de golpe.  
> La distancia mantiene identidad y reduce contagio de pánico.

> [!note] 🔥 FIRMA DEL CAMPAMENTO  
> Humo, luz, olor y ruido son información física. Viajan sin pedir permiso.
> 
> Controlarlos no es paranoia. Es gestión de información.

---

## 7.0 TABLAS Y CHECKLISTS

> [!info] ✅ CHECKLIST DE SEGURIDAD PASIVA
> 
> |Verificación|Confirmado|
> |---|---|
> |Punto de recepción definido|☐|
> |Núcleo familiar protegido|☐|
> |Herramientas críticas fuera de vista|☐|
> |Reservas discretas|☐|
> |Ruta de repliegue conocida|☐|
> |Señal interna acordada|☐|
> |Turnos de observación definidos|☐|
> |Luz/humo/ruido controlados|☐|
> |Niños con cuidador|☐|
> |Rumores registrados y verificados|☐|

> [!info] 📊 NIVELES DE ALERTA CIVIL
> 
> |Nivel|Condición|Acción|
> |---|---|---|
> |Verde|sin señales de amenaza|rutina normal y perfil bajo|
> |Amarillo|desconocidos cerca / rumores|observación, recepción preparada|
> |Rojo|conducta hostil / intento de ingreso|proteger núcleo, cortar contacto, repliegue listo|
> |Negro|violencia inmediata / campamento comprometido|evacuar/replegar si posible|

> [!info] ✅ CHECKLIST DE RECEPCIÓN
> 
> |Verificación|Confirmado|
> |---|---|
> |Vocero único|☐|
> |Observador silencioso|☐|
> |Distancia respetuosa|☐|
> |Núcleo no visible|☐|
> |Reservas no visibles|☐|
> |Salida libre para ambas partes|☐|
> |Preguntas básicas realizadas|☐|
> |Ayuda limitada definida|☐|
> |Contacto cerrado si sube tensión|☐|

> [!info] 🛑 DECISIÓN RÁPIDA
> 
> |Condición|Decisión|
> |---|---|
> |Persona sola no agresiva|recepción prudente|
> |Persona herida|ayuda en punto controlado|
> |Grupo desconocido|distancia + vocero|
> |Intento de entrar al núcleo|negar acceso y cerrar contacto|
> |Preguntas por reservas|no revelar; cambiar tema a necesidad inmediata|
> |Amenaza verbal|terminar contacto|
> |Rodeo del campamento|repliegue o alerta roja|
> |Noche cercana y tensión|no prolongar contacto|
> |Niños expuestos|moverlos al núcleo|
> |Rumor de amenaza|verificar antes de actuar|

> [!abstract] 🧾 SÍNTESIS OPERATIVA  
> **Perfil bajo. Perímetro pasivo no lesivo. Luz, humo y ruido bajo control. Punto de recepción fuera del núcleo. Vocero único. Reservas discretas, no tiránicas. Niños y vulnerables protegidos. Desescalar sin humillación. No perseguir ruidos. Replegar temprano si la tendencia empeora. Defensa civil no es agresión: es preservar vidas sin perder humanidad.**

> [!quote] 📜 CIERRE DOCTRINAL  
> _En tiempos rotos, la seguridad no debe convertir al campamento en una jaula ni al extraño en enemigo automático._  
> _Pero tampoco debe entregar niños, agua y medicinas a la improvisación._  
> _Recibe con distancia. Habla con calma. Ayuda con límites. Observa sin provocar. Retírate antes de quedar atrapado._  
> _La fuerza civil más alta es proteger sin volverse aquello que teme._  
> — Arquitecto Principal, Proyecto Cassandra

> [!abstract] 🖼️ ÍNDICE DE IMÁGENES OPERATIVAS
> 
> |ID|Sección|Tema|Criticidad|Razón|
> |---|---|---|---|---|
> |IMG-01|§3.2|Zonificación de seguridad civil del campamento|🔴 Vital|Ordena perímetro, núcleo, recepción y repliegue sin trampas lesivas|
> |IMG-02|§3.3|Disciplina de luz, humo y ruido|🔴 Vital|Reduce firma visible y encuentros no deseados|
> |IMG-03|§3.4|Punto de recepción de desconocidos|🔴 Vital|Protege núcleo y reservas sin agresión|
> |IMG-04|§3.8|Ruta de repliegue familiar y comunitaria|🔴 Vital|Permite retirada ordenada antes de quedar atrapados|

> [!info] 📊 ESTADO DEL DOCUMENTO
> 
> |Campo|Valor|
> |---|---|
> |ID|NTA-14.16.5|
> |Versión|4.2-NTA|
> |Padre|PC-14.0 Habilidades de Supervivencia y Adaptación al Medio - Principios|
> |Tipo|Nota Técnica de Apoyo|
> |Estado|Validado|
> |Secciones completadas|7/7|
> |Imágenes operativas|4|
> |Diagramas Mermaid|1|
> |Tablas/checklists|6|
> |Ecuador continental|Costa, Sierra, Amazonía|
> |Límite ético|Defensa pasiva, desescalada, evasión y protección civil|
> |Apto para impresión de campo|✅ Confirmado|j
