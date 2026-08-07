---
id: NPE-7.1
titulo: Puestos de Observación y Rondas Comunitarias
subtitulo: Vigilancia humana de baja tecnología para detección temprana
tipo: NPE
capitulo: "7"
seccion: "7.1"
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-23
fecha_modificacion: 2026-02-10
prioridad: CRÍTICA
nivel_criticidad: VITAL
complejidad: Intermedio
dificultad: Alta
nivel_riesgo: Alto
categorias:
  - Vigilancia
  - Seguridad Comunitaria
  - Observación Territorial
tags:
  - piedra-rosetta
  - vigilancia
  - puestos-observacion
  - rondas
  - seguridad
  - colapso
alias:
  - PO Comunitarios
  - Vigilancia Cassandra
conexiones:
  padre:
    - "[[PC-7.0]]"
  hermanas:
    - "[[NPE-7.2]]"
    - "[[NPE-7.3]]"
  hijas: []
protocolo_padre: "[[PC-7.0]]"
prerequisitos:
  - "[[PC-6.0]]"
bibliografia_detectada:
---

# 👁️ NPE-7.1: PUESTOS DE OBSERVACIÓN Y RONDAS COMUNITARIAS

## _Vigilancia humana de baja tecnología para detección temprana_

---

> [!quote] **Voz del Vigía Ancestral**  
> _"Mi abuelo vigilaba estas montañas sin radio, sin teléfono, sin nada más que sus ojos y el conocimiento del terreno. Cuando veía polvo en el camino de Ambato, sabíamos que teníamos dos horas. Cuando los perros de la quebrada ladraban en secuencia, alguien subía por el sendero oculto. Nunca nos sorprendieron. La tecnología moderna nos hizo olvidar que la vigilancia real no depende de cámaras ni sensores —depende de personas que conocen su tierra como conocen su propia casa. En el mundo que viene, esos ojos humanos serán la diferencia entre comunidades que sobreviven y comunidades que despiertan rodeadas."_
> 
> — **Taita Manuel Chuquimarca**, 78 años, ex-rondero de Colta, Chimborazo

---

## 📑 ÍNDICE DE NAVEGACIÓN

> [!tip]- 📋 **Navegación Rápida** _(Click para expandir)_
> 
> **PARTE 1: FUNDAMENTOS**
> 
> - [[#1. RESUMEN EJECUTIVO (30 SEGUNDOS)]]
> - [[#2. ADVERTENCIAS CRÍTICAS]]
> - [[#3. PRERREQUISITOS Y MATERIALES]]
> - [[#4. MARCO CONCEPTUAL]]
> 
> **PARTE 2: PUESTOS DE OBSERVACIÓN**
> 
> - [[#5. SELECCIÓN DE UBICACIONES]]
> - [[#6. CONSTRUCCIÓN DE PUESTOS]]
> - [[#7. EQUIPAMIENTO DEL PUESTO]]
> 
> **PARTE 3: SISTEMA DE RONDAS**
> 
> - [[#8. DISEÑO DE RUTAS]]
> - [[#9. PROTOCOLOS DE PATRULLAJE]]
> - [[#10. ROTACIÓN Y TURNOS]]
> 
> **PARTE 4: COMUNICACIÓN Y SEÑALES**
> 
> - [[#11. SISTEMA DE ALERTAS]]
> - [[#12. CÓDIGOS Y SEÑALES]]
> - [[#13. CADENA DE MANDO]]
> 
> **PARTE 5: OPERACIONES AVANZADAS**
> 
> - [[#14. VIGILANCIA NOCTURNA]]
> - [[#15. CONDICIONES ADVERSAS]]
> - [[#16. CONTRAVIGILANCIA]]
> 
> **PARTE 6: TROUBLESHOOTING Y CASOS**
> 
> - [[#17. PROBLEMAS COMUNES]]
> - [[#18. CASOS PRÁCTICOS]]
> - [[#19. MÉTRICAS DE ÉXITO]]
> 
> **PARTE 7: ANEXOS**
> 
> - [[#20. PRINCIPIOS TRANSMISIBLES]]
> - [[#21. TABLAS DE REFERENCIA]]
> - [[#22. CHECKLISTS OPERATIVOS]]
> - [[#23. GLOSARIO]]
> - [[#24. METADATOS DEL PROTOCOLO]]

---

# PARTE 1: FUNDAMENTOS

---

## 1. RESUMEN EJECUTIVO (30 SEGUNDOS)

> [!abstract] **🎯 Lo que aprenderás en esta nota**
> 
> Esta nota te enseña a establecer un **sistema completo de vigilancia territorial** usando únicamente recursos humanos y materiales locales. Aprenderás a:
> 
> |Competencia|Resultado|
> |---|---|
> |**Ubicar puestos de observación**|Cobertura visual del 85%+ del territorio comunitario|
> |**Construir refugios de vigilancia**|Estructuras camufladas, resistentes al clima andino|
> |**Organizar rondas de patrullaje**|Rutas que cubren puntos ciegos sin agotar al personal|
> |**Establecer sistema de señales**|Alertas que viajan más rápido que cualquier intruso|
> |**Rotar turnos sosteniblemente**|Vigilancia 24/7 sin quemar a tu gente|
> 
> **Tiempo de implementación completa:** 2-4 semanas  
> **Personal mínimo requerido:** 12 personas (para cobertura básica 24/7)  
> **Efectividad esperada:** Detección de intrusos con 15-45 minutos de anticipación

> [!success] **Resultado Final**  
> Una comunidad con ojos en todas las direcciones, que nunca es sorprendida, donde cada amenaza es detectada con tiempo suficiente para responder.

---

## 2. ADVERTENCIAS CRÍTICAS

> [!danger] **⚠️ PELIGROS MORTALES - LEER ANTES DE CONTINUAR**
> 
> ### 🔴 RIESGOS PARA LOS VIGÍAS
> 
> |Peligro|Consecuencia|Prevención|
> |---|---|---|
> |**Hipotermia nocturna**|Muerte en 3-6 horas sobre 3,000m|Turnos máximo 4 horas, equipo térmico obligatorio|
> |**Deshidratación de altura**|Colapso, decisiones erráticas|3+ litros agua por turno de 8 horas|
> |**Fatiga extrema**|Vigía dormido = comunidad ciega|Rotación estricta, nunca turnos dobles|
> |**Aislamiento psicológico**|Paranoia, falsas alarmas, deserción|Turnos en parejas, visitas de relevo|
> |**Confrontación con intrusos**|Vigía muerto, posición revelada|NUNCA confrontar — solo observar y reportar|
> 
> ### 🔴 RIESGOS PARA LA COMUNIDAD
> 
> |Error|Consecuencia|
> |---|---|
> |Puestos visibles desde lejos|Enemigo conoce tu sistema, lo evade o lo ataca primero|
> |Patrones predecibles|Intrusos calculan "ventanas" de paso seguro|
> |Señales no ensayadas|Alerta no llega o llega distorsionada|
> |Sin plan de respuesta|Detectas la amenaza pero no puedes reaccionar|

> [!warning] **⚡ REGLA DE ORO DE LA VIGILANCIA**
> 
> **El vigía que es visto, ya fracasó.**
> 
> Tu trabajo es VER sin SER VISTO. El momento en que un extraño sabe dónde está tu puesto de observación, ese puesto perdió el 80% de su valor.

> [!warning] **🚨 SOBRE CONFRONTACIONES**
> 
> **NUNCA, BAJO NINGUNA CIRCUNSTANCIA**, un vigía debe:
> 
> - Disparar primero
> - Gritar advertencias
> - Intentar detener a alguien
> - Abandonar su puesto para perseguir
> - Revelar su posición
> 
> **El vigía SOLO observa, cuenta, registra y comunica.** La respuesta es trabajo de otros.

---

## 3. PRERREQUISITOS Y MATERIALES

### 3.1 Conocimientos Previos Requeridos

> [!info] **📚 Antes de implementar este protocolo, asegúrate de dominar:**
> 
> |Prerrequisito|Documento|Por qué es necesario|
> |---|---|---|
> |**Evaluación de Recursos Humanos**|[[PC-6.0]]|Saber con cuántas personas cuentas realmente|
> |**Estructura de Mando Básica**|[[PC-6.0]]|Quién da las órdenes, quién las ejecuta|
> |**Mapeo del Territorio**|[[NPE-6.2]]|No puedes vigilar lo que no conoces|
> |**Primeros Auxilios Básicos**|[[NPE-3.1]]|Vigías pueden sufrir accidentes aislados|

### 3.2 Materiales por Puesto de Observación

> [!note] **🧰 Kit Básico por Puesto (Mínimo Funcional)**
> 
> |Categoría|Ítem|Cantidad|Función|
> |---|---|---|---|
> |**Óptica**|Binoculares 7x50 o superior|1|Observación a distancia|
> ||Espejo de señales (10x10cm mínimo)|2|Comunicación visual diurna|
> |**Comunicación**|Silbato metálico|2|Alertas sonoras|
> ||Bandera roja (1m x 0.5m)|1|Señal de emergencia diurna|
> ||Linterna con filtro rojo|1|Señales nocturnas|
> |**Registro**|Cuaderno resistente agua|1|Bitácora de observaciones|
> ||Lápices (no bolígrafos)|5|Escriben mojados, en frío|
> |**Supervivencia**|Manta térmica de emergencia|2|Hipotermia|
> ||Poncho impermeable|1|Lluvia andina|
> ||Agua (cantimplora 2L)|2|Hidratación|
> ||Alimentos no perecederos|Ración 24h|Energía|
> |**Camuflaje**|Tela de colores locales (2m x 2m)|1|Ocultar posición|
> ||Vegetación cortada local|Variable|Camuflaje natural|

> [!tip]- **🔧 Kit Avanzado (Si tienes recursos)** _(Click para expandir)_
> 
> |Ítem|Función|Prioridad|
> |---|---|---|
> |Catalejo/Telescopio terrestre|Observación 20x+|Alta|
> |Brújula con espejo|Orientación + señales|Alta|
> |Reloj mecánico (no digital)|Sincronización de turnos|Media|
> |Cuerda 20m|Escape de emergencia, señales|Media|
> |Hacha pequeña|Mantenimiento camuflaje|Baja|
> |Red de camuflaje militar|Ocultamiento superior|Baja|
> |Radio de onda corta (si hay)|Comunicación larga distancia|Variable|

### 3.3 Personal Mínimo


```mermaid
xychart-beta
    title "Personal vs. Cobertura de Vigilancia 24/7"
    x-axis ["6 personas", "12 personas", "18 personas", "24 personas", "36 personas"]
    y-axis "Nivel de Efectividad (%)" 0 --> 100
    bar [25, 55, 75, 90, 98]
    line [30, 60, 80, 92, 99]
```

> [!warning] **Mínimo Absoluto: 12 personas**
> 
> Con menos de 12 personas dedicadas a vigilancia, NO puedes mantener cobertura 24/7 sin destruir la salud de tu gente. Los números:
> 
> |Configuración|Turnos/día|Horas/persona/día|Sostenibilidad|
> |---|---|---|---|
> |6 personas|3 turnos x 8h|8 horas|❌ Insostenible >3 días|
> |12 personas|3 turnos x 8h|4 horas promedio|⚠️ Límite mínimo|
> |18 personas|3 turnos x 8h|2.6 horas promedio|✅ Sostenible|
> |24 personas|4 turnos x 6h|2 horas promedio|✅ Óptimo|

### 3.4 Checklist Pre-Implementación

> [!example] **✅ Verificar ANTES de establecer el primer puesto**
> 
> - [ ]  Mapa del territorio completado (caminos, quebradas, puntos ciegos)
> - [ ]  Inventario de personal disponible y sus limitaciones físicas
> - [ ]  Materiales básicos recolectados para al menos 2 puestos
> - [ ]  Sistema de señales acordado y memorizado por todos
> - [ ]  Cadena de mando establecida (quién decide respuesta)
> - [ ]  Plan de evacuación de vigías en emergencia
> - [ ]  Punto de reunión de emergencia definido
> - [ ]  Protocolo de contraseñas/santo y seña establecido
> - [ ]  Entrenamiento básico de observación completado (mínimo 4 horas)
> - [ ]  Prueba de comunicación entre puntos extremos del territorio

---

## 4. MARCO CONCEPTUAL

### 4.1 Filosofía de la Vigilancia Comunitaria

> [!info] **🧠 Principios Fundamentales**
> 
> La vigilancia comunitaria post-colapso NO es vigilancia militar ni policial. Opera bajo principios diferentes:
> 
> |Vigilancia Convencional|Vigilancia Comunitaria Post-Colapso|
> |---|---|
> |Recursos ilimitados|Recursos escasos, gente cansada|
> |Comunicación instantánea|Comunicación por señales, mensajeros|
> |Respuesta rápida profesional|Respuesta comunitaria improvisada|
> |Objetivo: capturar/neutralizar|Objetivo: DETECTAR y GANAR TIEMPO|
> |Vigías son profesionales|Vigías son vecinos voluntarios|
> |Turnos obligatorios|Turnos que deben ser sostenibles|

> [!tip] **El objetivo NO es detener amenazas — es detectarlas con tiempo suficiente para que la comunidad reaccione.**
> 
> Un sistema de vigilancia exitoso te da **15-45 minutos de ventaja**. En ese tiempo:
> 
> - Niños y ancianos se refugian
> - Recursos valiosos se ocultan
> - Defensores toman posiciones
> - Se evalúa si es amenaza real o no
> - Se decide respuesta apropiada

### 4.2 Modelo de Anillos Concéntricos


```mermaid
flowchart TB
    subgraph ANILLO1["🔴 ANILLO 1: PERÍMETRO EXTERIOR (2-5 km)"]
        PO1["Puesto Alto 1<br/>Vista 360°"]
        PO2["Puesto Alto 2<br/>Vista 360°"]
        R1["Ronda Móvil<br/>Perimetral"]
    end
    
    subgraph ANILLO2["🟡 ANILLO 2: ZONA DE APROXIMACIÓN (500m-2km)"]
        POA["Puesto Camino<br/>Principal"]
        POB["Puesto Sendero<br/>Secundario"]
        R2["Ronda Intermedia"]
    end
    
    subgraph ANILLO3["🟢 ANILLO 3: PERÍMETRO INMEDIATO (0-500m)"]
        G1["Guardia<br/>Entrada Norte"]
        G2["Guardia<br/>Entrada Sur"]
        R3["Ronda Interna<br/>Nocturna"]
    end
    
    subgraph NUCLEO["🏠 NÚCLEO COMUNITARIO"]
        CC["Centro de<br/>Comando"]
        RF["Refugio"]
    end
    
    PO1 -->|"Señal Visual"| POA
    PO2 -->|"Señal Visual"| POB
    POA -->|"Mensajero/Señal"| G1
    POB -->|"Mensajero/Señal"| G2
    G1 -->|"Alerta directa"| CC
    G2 -->|"Alerta directa"| CC
    R1 -.->|"Patrulla"| R2
    R2 -.->|"Patrulla"| R3
```

> [!note] **Explicación de los Anillos**
> 
> |Anillo|Distancia|Función Principal|Tiempo de Advertencia|
> |---|---|---|---|
> |**Exterior**|2-5 km|Detección temprana, observación general|30-60 minutos|
> |**Aproximación**|500m-2 km|Confirmación, conteo, evaluación de intención|10-30 minutos|
> |**Inmediato**|0-500m|Última línea de alerta, control de acceso|2-10 minutos|

### 4.3 Tipos de Amenazas a Detectar

> [!warning] **🎯 Qué estamos buscando**
> 
> |Tipo de Amenaza|Indicadores|Nivel de Alerta|
> |---|---|---|
> |**Explorador solitario**|1 persona, observa más que avanza, toma notas mentales|🟡 Amarillo|
> |**Grupo pequeño pacífico**|3-8 personas, familias, cargando posesiones, lentos|🟢 Verde|
> |**Grupo con intención dudosa**|5-15 personas, mayormente hombres, sin niños, observan terreno|🟠 Naranja|
> |**Grupo hostil evidente**|Armas visibles, formación táctica, avance coordinado|🔴 Rojo|
> |**Incursión grande**|20+ personas, organización visible, posible vehículos|⚫ Negro|

### 4.4 Principio del Triángulo de Detección


```mermaid
flowchart LR
    subgraph TRIANGULO["⚠️ TRIANGULO DE DETECCIÓN"]
        A["👁️ VER<br/>(Observar)"] --> B["📝 RECORDAR<br/>(Registrar)"]
        B --> C["📢 COMUNICAR<br/>(Alertar)"]
        C --> A
    end
    
    A -.->|"Sin esto"| X1["❌ No hay información"]
    B -.->|"Sin esto"| X2["❌ Información se pierde"]
    C -.->|"Sin esto"| X3["❌ Comunidad no reacciona"]
```

> [!tip] **Los tres elementos son IGUALMENTE importantes**
> 
> Un vigía que ve pero no registra, olvida detalles críticos.  
> Un vigía que registra pero no comunica, es inútil.  
> Un vigía que comunica información que no vio bien, causa pánico o complacencia.

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Diagrama de Anillos** _(Click para expandir)_
> 
> **Escena:** Vista aérea estilizada de una comunidad andina en un valle, mostrando tres anillos concéntricos de vigilancia. El anillo exterior en las crestas de las montañas con pequeños puestos de observación (puntos rojos). El anillo intermedio a media ladera con puestos en caminos (puntos amarillos). El anillo interior rodeando las casas del pueblo (puntos verdes). Flechas punteadas mostrando rutas de patrullaje. En el centro, un símbolo de casa/refugio.
> 
> **Estilo:** Ilustración técnica tipo mapa militar simplificado, colores tierra y verde andino, líneas limpias
> 
> **Elementos clave:**
> 
> - Topografía de montaña reconocible
> - Tres anillos claramente diferenciados por color
> - Íconos de vigías en puntos estratégicos
> - Caminos y senderos marcados
> - Leyenda simple en español
> 
> **  o en imagen:** "SISTEMA DE ANILLOS CONCÉNTRICOS", leyenda con colores de anillos
> 
> **Proporción:** 16:9
---
## 5. SELECCIÓN DE UBICACIONES

### 5.1 Principios de Ubicación Táctica

> [!info] **🎯 Las 7 Reglas de Oro para Ubicar un Puesto de Observación**
> 
> |#|Regla|Explicación|Error Común|
> |---|---|---|---|
> |1|**Dominio visual**|Debe ver MÁS territorio que cualquier punto cercano|Elegir el punto más alto sin considerar obstáculos|
> |2|**Acceso oculto**|Llegar y salir sin ser visto desde abajo|Camino visible que delata la posición|
> |3|**Fondo confuso**|Silueta NO debe recortarse contra el cielo|Pararse en la cresta exacta|
> |4|**Cobertura natural**|Rocas, árboles, arbustos que oculten|Confiar solo en camuflaje artificial|
> |5|**Ruta de escape**|Mínimo 2 salidas en direcciones opuestas|Una sola salida = trampa mortal|
> |6|**Comunicación viable**|Línea visual a otro puesto o al pueblo|Puesto aislado que no puede alertar|
> |7|**Sostenibilidad**|Acceso a agua, protección del clima|Posición perfecta pero inhabitable|

> [!danger] **El Error Mortal del Novato**
> 
> El instinto dice: _"Voy al punto más alto, desde ahí veo todo."_
> 
> **INCORRECTO.** El punto más alto usualmente:
> 
> - Te recorta contra el cielo (visible a kilómetros)
> - Está expuesto al viento extremo
> - No tiene cobertura natural
> - Tiene acceso difícil que te agota
> - Es el PRIMER lugar donde un enemigo inteligente mira
> 
> **CORRECTO:** Ubícate **justo debajo** de la cresta, del lado que NO ve el enemigo probable, con vegetación detrás.

### 5.2 Análisis del Terreno Andino

> [!note] **🏔️ Ecosistemas y sus Características para Vigilancia**

#### 5.2.1 Páramo (3,400m - 4,500m)


```mermaid
flowchart LR
    subgraph PARAMO["🌿 PÁRAMO ANDINO"]
        V1["✅ VENTAJAS"] --> V1A["Vista despejada<br/>5-15 km"]
        V1 --> V1B["Poco tránsito<br/>humano"]
        V1 --> V1C["Sonido viaja<br/>lejos"]
        
        D1["❌ DESVENTAJAS"] --> D1A["Frío extremo<br/>-5°C a 10°C"]
        D1 --> D1B["Neblina frecuente<br/>ceguera total"]
        D1 --> D1C["Poca cobertura<br/>solo pajonal"]
        D1 --> D1D["Hipotermia<br/>rápida"]
    end
```

> [!tip] **Adaptaciones para Páramo**
> 
> |Desafío|Solución|
> |---|---|
> |Frío extremo|Turnos máximo 3 horas, refugio con aislamiento térmico|
> |Neblina|Puesto secundario a menor altitud como respaldo|
> |Poca cobertura|Usar rocas grandes, construir con piedra y paja|
> |Viento constante|Orientar entrada opuesta al viento dominante|
> |Altitud|Vigías aclimatados, coca o agua de hierbas caliente|

#### 5.2.2 Bosque Montano (2,500m - 3,400m)


```mermaid
flowchart LR
    subgraph BOSQUE["🌲 BOSQUE MONTANO"]
        V2["✅ VENTAJAS"] --> V2A["Excelente<br/>cobertura"]
        V2 --> V2B["Materiales<br/>abundantes"]
        V2 --> V2C["Temperatura<br/>moderada"]
        V2 --> V2D["Agua<br/>disponible"]
        
        D2["❌ DESVENTAJAS"] --> D2A["Vista limitada<br/>por vegetación"]
        D2 --> D2B["Ruido ambiental<br/>enmascara"]
        D2 --> D2C["Humedad<br/>constante"]
        D2 --> D2D["Acceso difícil<br/>vegetación densa"]
    end
```

> [!tip] **Adaptaciones para Bosque Montano**
> 
> |Desafío|Solución|
> |---|---|
> |Vista limitada|Ubicar en claros naturales o filos de quebrada|
> |Vegetación densa|Crear "ventanas de observación" discretas|
> |Humedad|Construcción elevada, drenaje, techo impermeable|
> |Ruido ambiental|Entrenamiento en discriminación auditiva|

#### 5.2.3 Valle Interandino (2,000m - 2,800m)


```mermaid
flowchart LR
    subgraph VALLE["🏡 VALLE INTERANDINO"]
        V3["✅ VENTAJAS"] --> V3A["Clima benigno<br/>10-20°C"]
        V3 --> V3B["Cerca del<br/>núcleo"]
        V3 --> V3C["Relevos<br/>fáciles"]
        V3 --> V3D["Recursos<br/>accesibles"]
        
        D3["❌ DESVENTAJAS"] --> D3A["Más tránsito<br/>difícil distinguir"]
        D3 --> D3B["Menos altura<br/>vista limitada"]
        D3 --> D3C["Más visible<br/>desde arriba"]
        D3 --> D3D["Puntos obvios<br/>predecibles"]
    end
```

> [!tip] **Adaptaciones para Valle**
> 
> |Desafío|Solución|
> |---|---|
> |Alto tránsito|Entrenar en identificación de patrones anormales|
> |Vista limitada|Combinar con puestos altos que den alerta temprana|
> |Visibilidad|Camuflaje intensivo, cambio de posición frecuente|
> |Predecibilidad|Múltiples posiciones alternativas, rotación|

### 5.3 Evaluación de Campo Sistemática

> [!example] **📋 Protocolo de Evaluación de Punto Candidato**
> 
> Usa esta lista para evaluar cada ubicación potencial. Puntúa 0-2 (0=malo, 1=aceptable, 2=excelente).

|Criterio|Pregunta Clave|Puntos (0-2)|
|---|---|---|
|**Campo visual**|¿Qué porcentaje del sector asignado puedo ver?|___|
|**Profundidad visual**|¿A qué distancia máxima detecto personas?|___|
|**Ángulos muertos**|¿Cuántos puntos ciegos hay y qué tan grandes son?|___|
|**Cobertura de accesos**|¿Veo todos los caminos/senderos del sector?|___|
|**Silueta**|¿Me recorto contra el cielo desde abajo?|___|
|**Cobertura natural**|¿Hay rocas/árboles/arbustos que me oculten?|___|
|**Acceso oculto**|¿Puedo llegar sin ser visto desde el sector vigilado?|___|
|**Rutas de escape**|¿Tengo 2+ salidas en direcciones diferentes?|___|
|**Comunicación visual**|¿Tengo línea de vista a otro puesto/pueblo?|___|
|**Comunicación sonora**|¿Me escucharían gritar/silbar desde el pueblo?|___|
|**Protección climática**|¿Hay cobertura contra lluvia/viento/sol?|___|
|**Acceso a agua**|¿Hay fuente de agua a menos de 15 min?|___|
|**Estabilidad terreno**|¿El suelo es estable, no hay riesgo de deslizamiento?|___|
|**Confort mínimo**|¿Se puede estar sentado 4+ horas sin daño físico?|___|
|**Mejorabilidad**|¿Se puede mejorar con trabajo razonable?|___|

> [!success] **Interpretación del Puntaje**
> 
> |Puntaje Total|Clasificación|Acción|
> |---|---|---|
> |25-30|⭐ Excelente|Usar como puesto principal|
> |20-24|✅ Bueno|Usar con mejoras menores|
> |15-19|⚠️ Aceptable|Usar solo si no hay mejor opción|
> |10-14|❌ Pobre|Mejorar significativamente o descartar|
> |0-9|☠️ Inaceptable|Descartar completamente|

### 5.4 Matriz de Cobertura Territorial

> [!note] **🗺️ Cómo asegurar que no hay puntos ciegos críticos**


```mermaid
flowchart TB
    subgraph PROCESO["PROCESO DE MAPEO DE COBERTURA"]
        P1["1. Dividir territorio<br/>en SECTORES"] --> P2["2. Identificar todos<br/>los ACCESOS por sector"]
        P2 --> P3["3. Ubicar PUESTOS<br/>candidatos"]
        P3 --> P4["4. Dibujar CAMPOS<br/>VISUALES desde cada puesto"]
        P4 --> P5["5. Identificar<br/>ZONAS CIEGAS"]
        P5 --> P6["6. Ajustar posiciones<br/>o agregar puestos"]
        P6 --> P7["7. Verificar<br/>REDUNDANCIA"]
        P7 -->|"Zonas ciegas<br/>persisten"| P3
        P7 -->|"Cobertura<br/>completa"| P8["✅ SISTEMA VALIDADO"]
    end
```

> [!warning] **Regla de Redundancia**
> 
> **Cada acceso crítico debe ser visible desde AL MENOS 2 puestos diferentes.**
> 
> Si un puesto falla (vigía enfermo, neblina, distracción), el segundo puesto mantiene la cobertura.

#### Ejemplo: Mapeo de Cobertura Simple

  

```
LEYENDA:
[PO] = Puesto de Observación
 ═══ = Camino principal
 --- = Sendero secundario
 ~~~ = Quebrada
 ### = Campo visual del puesto
 ??? = Zona ciega

                    NORTE
                      ↑
        [PO-1]########################
              #      ═══════════════ CAMINO AMBATO
              #          ###########[PO-2]
              #          #
    ~~~~~~~~~~#~~~~~~~~~~#~~~~ QUEBRADA HONDA
              #          #
              ???        #    ← ZONA CIEGA: Necesita PO-3
              #          #
         ═════#══════════#═══════ CAMINO RIOBAMBA
              #          #
        [PO-3]############    ← Agregado para cubrir zona ciega
              
        [COMUNIDAD]
```

> [!tip] **Herramienta Práctica: El Método de los Espejos**
> 
> Para verificar líneas de visión sin radios:
> 
> 1. Persona A va al puesto candidato con espejo grande
> 2. Persona B camina lentamente por cada acceso del sector
> 3. A intenta hacer brillar el espejo hacia B
> 4. Si B ve el destello, hay línea visual
> 5. Si B NO ve el destello, es zona ciega
> 
> **Hacer esto en diferentes horas del día** — el sol cambia los ángulos.

---

## 6. CONSTRUCCIÓN DE PUESTOS

### 6.1 Tipos de Puestos según Permanencia

> [!info] **📊 Clasificación de Puestos de Observación**

|Tipo|Duración|Construcción|Cuándo Usar|
|---|---|---|---|
|**Puesto de Emergencia**|1-24 horas|Ninguna, solo posición|Amenaza inmediata detectada|
|**Puesto Temporal**|1-7 días|Mínima, camuflaje natural|Situación incierta, evaluación|
|**Puesto Semi-permanente**|1-6 meses|Moderada, estructura básica|Operación normal sostenida|
|**Puesto Permanente**|6+ meses|Significativa, refugio completo|Puntos críticos validados|

### 6.2 Puesto de Emergencia

> [!example] **🚨 Establecer en menos de 5 minutos**
> 
> **Situación:** Amenaza detectada, necesitas ojos en un punto AHORA.
> 
> **Procedimiento:**
> 
> 1. **Ubicación:** Cualquier lugar con vista al sector crítico y cobertura mínima
> 2. **Posición:** Tendido prono (boca abajo) o sentado tras roca/árbol
> 3. **Camuflaje:** Solo lo que tengas encima (poncho, manta, ramas sueltas)
> 4. **Equipo:** Binoculares, silbato, nada más
> 5. **Comunicación:** Señales preacordadas únicamente
> 
> **Limitaciones:**
> 
> - Máximo 4 horas (sin confort ni protección)
> - Solo para situaciones tácticas inmediatas
> - Vigía vulnerable a elementos y descubrimiento

### 6.3 Puesto Temporal (1-7 días)

> [!note] **🏕️ Construcción Básica - 2-4 horas de trabajo**

  

```
VISTA LATERAL - PUESTO TEMPORAL TIPO "ESCONDITE"

                    Vegetación natural sin cortar
                         ↓
                    🌿🌿🌿🌿🌿🌿🌿
                   /              \
    Rama caída   /                 \  Arbusto existente
    o roca  ───►│     VIGÍA        │◄─── como respaldo
                │    (sentado)      │
                │                   │
    ───────────────────────────────────────── SUELO
                └── Poncho como     │
                    aislante ──────┘
                    
VISTA SUPERIOR - CAMPO VISUAL

         ┌──────────────────────────────────┐
         │        SECTOR VIGILADO           │
         │                                  │
    ═════╪══════════════════════════════════╪═════ Camino
         │            ↑                     │
         │     Campo Visual 120°            │
         │         \     /                  │
         │          \   /                   │
         │           \ /                    │
         │          [PO]                    │
         │     Abertura de                  │
         │     observación                  │
         └──────────────────────────────────┘
```

> [!tip] **Instrucciones Paso a Paso**
> 
> **Materiales necesarios:**
> 
> - Machete o cuchillo grande
> - Poncho o plástico impermeable
> - Cuerda o fibras naturales (3-5m)
> - Ramas y vegetación del área
> 
> **Construcción:**
> 
> |Paso|Acción|Tiempo|
> |---|---|---|
> |1|Limpiar área de piedras/ramas molestas SIN alterar vegetación visible|10 min|
> |2|Identificar cobertura natural existente (roca, árbol, arbusto)|5 min|
> |3|Cortar ramas de la MISMA vegetación local (no traer de otro lado)|20 min|
> |4|Crear "techo" inclinado apoyado en cobertura natural|30 min|
> |5|Dejar abertura de 30-50cm orientada al sector a vigilar|5 min|
> |6|Cubrir con vegetación cortada, mezclar hojas vivas y secas|30 min|
> |7|Colocar poncho como piso aislante|5 min|
> |8|Verificar desde 50m que no sea visible|15 min|
> |9|Ajustar hasta que pase la "prueba de los 50 metros"|Variable|

> [!warning] **Errores Comunes en Puestos Temporales**
> 
> |Error|Por qué es malo|Corrección|
> |---|---|---|
> |Cortar vegetación diferente al área|Contraste de color/  ura delata posición|Usar SOLO material local idéntico|
> |Hacer el refugio muy "perfecto"|Formas geométricas no existen en naturaleza|Mantener bordes irregulares|
> |Abertura muy grande|Visible desde ángulos laterales|Máximo 50cm, orientada específicamente|
> |No verificar desde fuera|Crees que está oculto pero no lo está|SIEMPRE prueba de 50 metros|
> |Dejar sendero al puesto|Camino de acceso delata ubicación|Variar ruta cada vez, pisar piedras|

### 6.4 Puesto Semi-permanente (1-6 meses)

> [!note] **🏠 Construcción Intermedia - 1-3 días de trabajo**


```mermaid
flowchart TB
    subgraph ESTRUCTURA["COMPONENTES DEL PUESTO SEMI-PERMANENTE"]
        A["1. PLATAFORMA BASE<br/>Piedras planas o troncos<br/>aislamiento del suelo"] --> B["2. ESTRUCTURA<br/>Postes de madera<br/>o piedras apiladas"]
        B --> C["3. TECHO<br/>Paja/ramas impermeabilizadas<br/>inclinación 30-45°"]
        C --> D["4. PAREDES<br/>3 lados cerrados<br/>1 lado abierto (observación)"]
        D --> E["5. CAMUFLAJE<br/>Vegetación integrada<br/>renovación semanal"]
        E --> F["6. MEJORAS<br/>Asiento, almacenamiento<br/>drenaje"]
    end
```

#### Planos de Construcción

  

```
PLANTA (VISTA DESDE ARRIBA)
═══════════════════════════════════════

              SECTOR VIGILADO
                    ↑
                    │
        ┌───────────┴───────────┐
        │                       │
        │   ABERTURA DE OBS.    │ ← 60-80cm ancho
        │      (abierto)        │
        ├───────────────────────┤
        │                       │
        │    ÁREA DE VIGÍA      │ ← 1.5m x 1.5m mínimo
        │    (puede sentarse    │
        │     o acostarse)      │
        │                       │
        │   ┌─────┐  ┌─────┐   │
        │   │AGUA │  │COMID│   │ ← Almacenamiento
        │   └─────┘  └─────┘   │
        │                       │
        └───────────────────────┘
                    │
                    ↓
            ACCESO OCULTO (trasero)


SECCIÓN LATERAL
═══════════════════════════════════════

    Techo de paja/ramas ─────►  ╱╲
    (inclinación 35°)          ╱  ╲
                              ╱    ╲
    Vegetación camuflaje ──► 🌿    🌿 ◄── igual en todos lados
                             │      │
    Paredes de ramas ───────►│      │◄── 1.2m altura mínima
    tejidas o piedra         │      │    (sentado protegido)
                             │      │
    Plataforma elevada ─────►└──────┘◄── 10-20cm sobre suelo
                                         (aislamiento, drenaje)
    ═══════════════════════════════════════ TERRENO
```

> [!tip]- **📐 Especificaciones Técnicas Detalladas** _(Click para expandir)_
> 
> **Dimensiones Internas:**
> 
> |Medida|Mínimo|Recomendado|Máximo|
> |---|---|---|---|
> |Largo|1.5m|2.0m|2.5m|
> |Ancho|1.2m|1.5m|2.0m|
> |Alto (sentado)|1.0m|1.2m|1.5m|
> |Abertura observación|40cm|60cm|80cm|
> 
> **Materiales Estimados:**
> 
> |Material|Cantidad|Función|
> |---|---|---|
> |Postes principales (8-10cm Ø)|4-6|Estructura|
> |Varas secundarias (3-5cm Ø)|20-30|Paredes y techo|
> |Paja/hojas para techo|4-6 m²|Impermeabilización|
> |Cuerda/fibra|20-30m|Amarres|
> |Piedras planas|10-15|Plataforma base|
> |Vegetación camuflaje|Abundante|Ocultamiento|
> 
> **Orientación:**
> 
> - Abertura hacia sector vigilado (obvio)
> - Techo inclinado hacia dirección del viento dominante
> - Acceso trasero opuesto a ruta probable de amenazas

> [!warning] **Mantenimiento Obligatorio**
> 
> |Frecuencia|Acción|
> |---|---|
> |**Diario**|Verificar que camuflaje esté intacto|
> |**Cada 3 días**|Renovar vegetación cortada (se seca/cambia color)|
> |**Semanal**|Revisar estructura, reparar filtraciones|
> |**Mensual**|Evaluación completa, posible reubicación menor|
> |**Después de tormenta**|Inspección y reparación inmediata|

### 6.5 Puesto Permanente (6+ meses)

> [!info] **🏛️ Construcción Avanzada - 1-2 semanas de trabajo**
> 
> Solo para posiciones críticas VALIDADAS tras meses de uso. Incluye:
> 
> |Componente|Descripción|
> |---|---|
> |**Cimientos**|Piedra o madera tratada, elevación 30-50cm|
> |**Paredes**|Adobe, bahareque, piedra apilada, o madera|
> |**Techo**|Estructura permanente, paja gruesa o tejas recuperadas|
> |**Interior**|Asiento fijo, mesa de registro, almacenamiento seco|
> |**Exterior**|Camuflaje integrado en diseño, puede incluir vegetación plantada|
> |**Drenaje**|Sistema de canales para evitar inundación|
> |**Escape**|Túnel o salida secundaria oculta|

> [!danger] **El Riesgo del Puesto Permanente**
> 
> Un puesto permanente es una **inversión grande de recursos**. Si es descubierto por el enemigo:
> 
> 1. Pierdes la inversión de trabajo
> 2. El enemigo conoce TU sistema de vigilancia
> 3. Puede usar la posición CONTRA ti
> 4. Puede emboscar al próximo vigía
> 
> **NUNCA construyas permanente sin mínimo 3 meses de uso exitoso como semi-permanente.**

---

## 7. EQUIPAMIENTO DEL PUESTO

### 7.1 Organización Interior

  

```
LAYOUT INTERIOR ESTÁNDAR
═══════════════════════════════════════

    ┌─────────────────────────────────┐
    │         ABERTURA OBS.           │ ← Hacia sector vigilado
    ├─────────────────────────────────┤
    │                                 │
    │  ┌───┐                 ┌───┐   │
    │  │BIN│                 │SIL│   │ ← Binoculares y Silbato
    │  │OCU│                 │ESP│   │   a mano inmediata
    │  └───┘                 └───┘   │
    │                                 │
    │      ┌─────────────┐           │
    │      │   ASIENTO   │           │ ← Vigía puede rotar 180°
    │      │  (o espacio │           │   sin levantarse
    │      │  acostarse) │           │
    │      └─────────────┘           │
    │                                 │
    │  ┌───────┐       ┌───────┐     │
    │  │ AGUA  │       │ COMIDA│     │ ← Accesible sin moverse
    │  │(2L mín)│      │(24h)  │     │
    │  └───────┘       └───────┘     │
    │                                 │
    │  ┌─────────────────────────┐   │
    │  │     CUADERNO/MAPA       │   │ ← Superficie de escritura
    │  │     (superficie plana)  │   │
    │  └─────────────────────────┘   │
    │                                 │
    │         ┌───────────┐          │
    │         │  EQUIPO   │          │ ← Mochila con kit completo
    │         │ RESPALDO  │          │
    │         └───────────┘          │
    │                                 │
    └─────────────────────────────────┘
              ↑
         ACCESO/SALIDA
```

### 7.2 Lista de Equipo por Categoría

> [!note] **📦 Equipo Permanente del Puesto (No sale)**

|Ítem|Cantidad|Ubicación|Verificación|
|---|---|---|---|
|Binoculares de reserva|1|Junto a abertura|Semanal|
|Espejo de señales grande|1|Colgado, accesible|Diaria|
|Mapa del sector (copia)|1|Protegido en plástico|Mensual|
|Cuaderno de bitácora|1|Superficie escritura|Al llenar, reemplazar|
|Lápices|5+|Con cuaderno|Semanal|
|Silbato de respaldo|1|Colgado visible|Mensual|
|Bandera de emergencia|1|Enrollada, accesible|Mensual|
|Manta térmica|1|Almacenamiento seco|Mensual|
|Cuerda 10m|1|Almacenamiento|Mensual|
|Botiquín mínimo|1|Almacenamiento|Mensual|
|Reserva agua sellada|2L|Almacenamiento|Mensual (rotar)|
|Ración emergencia|1|Almacenamiento|Mensual (rotar)|

> [!tip] **📦 Equipo Personal del Vigía (Lleva y trae)**

|Ítem|Por qué personal|
|---|---|
|Binoculares personales|Ajustados a su vista, sabe usarlos|
|Ropa térmica|Ajustada a su cuerpo|
|Agua del turno|2L mínimo para 4h|
|Comida del turno|Según duración|
|Poncho personal|Cada quien cuida el suyo|
|Linterna (si nocturno)|Con baterías verificadas|
|Reloj (si disponible)|Sincronizado con el sistema|

### 7.3 Sistema de Bitácora

> [!warning] **📝 La bitácora es OBLIGATORIA**
> 
> Sin registro escrito:
> 
> - No hay patrón que detectar en días/semanas
> - Tu palabra contra la del relevo
> - No hay evidencia para el mando
> - No hay aprendizaje institucional

> [!example] **Formato de Registro Estándar**
> 
> |Campo|Qué escribir|Ejemplo|
> |---|---|---|
> |**FECHA**|Año-Mes-Día|2027-03-15|
> |**TURNO**|Inicio - Fin|06:00 - 10:00|
> |**VIGÍA**|Nombre o código|"Cóndor-3" o "María P."|
> |**CLIMA**|Condiciones|"Neblina hasta 07:30, luego despejado"|
> |**HORA**|De cada observación|07:45|
> |**EVENTO**|Qué viste|"3 personas camino norte"|
> |**DETALLES**|Descripción|"2 hombres, 1 mujer, mochilas grandes, paso lento, dirección sur"|
> |**ACCIÓN**|Qué hiciste|"Observé, no alerté, grupo pacífico"|
> |**NOVEDADES**|Fin de turno|"Sin incidentes mayores. Relevado por Cóndor-4"|

**Ejemplo de página de bitácora:**

  

```
╔══════════════════════════════════════════════════════════════════╗
║ BITÁCORA PUESTO OBSERVACIÓN: [PO-NORTE-1]         PÁGINA: 047    ║
╠══════════════════════════════════════════════════════════════════╣
║ FECHA: 2027-03-15          CLIMA: Nublado parcial, viento E      ║
║ TURNO: 06:00-10:00         VIGÍA: Cóndor-3 (Carlos M.)           ║
╠═══════╦═══════════════════════════════════════════════════════════╣
║ HORA  ║ OBSERVACIÓN                                              ║
╠═══════╬═══════════════════════════════════════════════════════════╣
║ 06:00 ║ Inicio turno. Relevo de Búho-2. Sin novedades pendientes ║
║ 06:15 ║ Neblina densa cubre camino norte. Visibilidad <200m      ║
║ 07:32 ║ Neblina dispersa. Visibilidad normal restaurada          ║
║ 07:45 ║ 3 personas avistadas camino norte, viniendo del sur      ║
║       ║ → 2 hombres adultos, 1 mujer, mochilas grandes           ║
║       ║ → Paso lento, conversando, no miran alrededor            ║
║       ║ → EVALUACIÓN: Viajeros normales, no alerta               ║
║ 08:02 ║ Grupo anterior pasó punto de control, continuó al norte  ║
║ 08:30 ║ Águila (ave) grande volando en círculos sector este      ║
║       ║ → Posible carroña, monitorear                            ║
║ 09:15 ║ Sonido lejano, posible disparo, dirección NE             ║
║       ║ → Único, no repetido. Posible trueno o rama grande       ║
║       ║ → ACCIÓN: Alerta visual a PO-ESTE-1, confirmación NEG    ║
║ 10:00 ║ Fin turno. Relevado por Cóndor-4 (Ana T.)                ║
║       ║ → Sin incidentes mayores. Equipo completo entregado      ║
╠═══════╩═══════════════════════════════════════════════════════════╣
║ FIRMA VIGÍA SALIENTE: _________ FIRMA VIGÍA ENTRANTE: _________  ║
╚══════════════════════════════════════════════════════════════════╝
```

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Puesto de Observación** _(Click para expandir)_
> 
> **Escena:** Corte transversal de un puesto de observación semi-permanente en ladera andina. Estructura de 2m x 1.5m hecha de ramas y paja, semi-enterrada en la pendiente. Un vigía sentado adentro mirando por abertura hacia valle. Vegetación natural cubriendo el exterior. Binoculares, cuaderno, cantimplora visibles. Paisaje de páramo con pajonal al fondo.
> 
> **Estilo:** Ilustración técnica tipo manual de campo militar, corte arquitectónico con detalles interiores visibles
> 
> **Elementos clave:**
> 
> - Estructura camuflada integrándose con terreno
> - Abertura de observación discreta
> - Vigía en posición de observación
> - Equipo organizado
> - Paisaje andino reconocible
> - Ruta de escape indicada
> 
> **  o en imagen:** Etiquetas: "Techo camuflado", "Abertura 60cm", "Almacenamiento", "Plataforma elevada", "Drenaje", "Acceso oculto"
> 
> **Proporción:** 16:9

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Layout Interior** _(Click para expandir)_
> 
> **Escena:** Vista cenital (desde arriba) del interior de un puesto de observación. Planta rectangular mostrando: abertura de observación en lado norte, asiento/espacio central, áreas de almacenamiento etiquetadas (agua, comida, equipo), superficie de escritura con cuaderno abierto, binoculares junto a abertura.
> 
> **Estilo:** Diagrama técnico limpio, tipo plano arquitectónico simplificado, fondo neutro
> 
> **Elementos clave:**
> 
> - Organización clara del espacio
> - Cada elemento etiquetado
> - Abertura de observación evidente
> - Acceso/salida marcado
> - Orientación (N/S/E/O) indicada
> 
> **  o en imagen:** "LAYOUT INTERIOR - PUESTO TIPO SEMI-PERMANENTE", etiquetas de cada elemento, escala "aprox. 1.5m x 2m"
> 
> **Proporción:** 1:1

---
## 8. DISEÑO DE RUTAS

### 8.1 Filosofía de las Rondas

> [!info] **🔄 Por qué las rondas complementan los puestos fijos**
> 
> Los puestos de observación tienen limitaciones inherentes:
> 
> |Limitación del Puesto Fijo|Cómo la Ronda lo Resuelve|
> |---|---|
> |Campo visual fijo|Ronda cubre ángulos muertos|
> |Vigía puede dormirse|Rondín verifica que esté alerta|
> |No detecta infiltración lenta|Ronda encuentra huellas, señales|
> |Vulnerable a observación enemiga|Ronda es impredecible, móvil|
> |Solo ve, no investiga|Ronda puede acercarse a verificar|
> 
> **Las rondas NO reemplazan los puestos. Los complementan.**

> [!quote] **Sabiduría del Rondero**  
> _"El puesto fijo es el ojo. La ronda es la mano que toca el terreno para confirmar lo que el ojo sospecha."_

### 8.2 Tipos de Rondas


```mermaid
flowchart TB
    subgraph TIPOS["TIPOS DE RONDAS"]
        R1["🔵 RONDA PERIMETRAL<br/>Recorre el borde exterior<br/>del territorio"]
        R2["🟢 RONDA DE ENLACE<br/>Conecta puestos fijos<br/>verifica y comunica"]
        R3["🟡 RONDA DE VERIFICACIÓN<br/>Investiga algo específico<br/>reportado por puesto"]
        R4["🔴 RONDA DE EMERGENCIA<br/>Respuesta a alerta<br/>evaluación rápida"]
        R5["⚫ RONDA NOCTURNA<br/>Patrullaje de perímetro<br/>inmediato en oscuridad"]
    end
```

> [!note] **📊 Características de Cada Tipo**

|Tipo|Frecuencia|Duración|Personal|Armamento|Objetivo Principal|
|---|---|---|---|---|---|
|**Perimetral**|2-3x/día|2-4 horas|2 personas|Defensivo|Detectar signos de intrusión|
|**Enlace**|Cada turno|30-60 min|1 persona|Mínimo|Verificar vigías, llevar suministros|
|**Verificación**|Según necesidad|Variable|2-3 personas|Defensivo|Investigar reporte específico|
|**Emergencia**|Ante alerta|< 30 min|3+ personas|Completo|Evaluar amenaza confirmada|
|**Nocturna**|Toda la noche|Continua|2 personas|Defensivo|Detección cercana al núcleo|

### 8.3 Diseño de Rutas Perimetrales

> [!warning] **⚠️ Principios Críticos de Diseño**
> 
> |Principio|Explicación|Consecuencia de Ignorarlo|
> |---|---|---|
> |**Nunca la misma hora**|Variar inicio ±30 min cada día|Enemigo calcula tu horario|
> |**Nunca la misma dirección**|Alternar sentido del recorrido|Emboscada en punto predecible|
> |**Incluir variaciones**|2-3 rutas alternativas|Patrón detectable en días|
> |**Puntos de verificación**|Lugares específicos para revisar|Saltarse zonas críticas|
> |**Tiempo calculado**|Saber cuánto DEBE tomar|No detectar si rondín no vuelve|
> |**Puntos de comunicación**|Lugares donde se ve al pueblo|Ronda aislada no puede alertar|

#### 8.3.1 Cálculo de Tiempos

> [!tip] **⏱️ Fórmula de Tiempo por Terreno Andino**
> 
>   
> 
> ```
> Tiempo (minutos) = (Distancia km × Factor Terreno) + (Desnivel metros ÷ Factor Físico)
> ```
> 
> |Tipo de Terreno|Factor|Ejemplo|
> |---|---|---|
> |Camino plano|15 min/km|1 km = 15 min|
> |Sendero irregular|20 min/km|1 km = 20 min|
> |Campo abierto (pajonal)|25 min/km|1 km = 25 min|
> |Bosque denso|35 min/km|1 km = 35 min|
> |Quebrada/Pendiente fuerte|45 min/km|1 km = 45 min|
> 
> |Desnivel (subida)|Factor Físico|Tiempo Adicional|
> |---|---|---|
> |Persona en forma, aclimatada|10|+10 min por 100m desnivel|
> |Persona promedio|15|+15 min por 100m desnivel|
> |Persona limitada|20|+20 min por 100m desnivel|
> |Con carga pesada (+15kg)|Añadir 5|Variable|

> [!example] **Ejemplo de Cálculo**
> 
> **Ruta:** Comunidad → Puesto Norte → Cresta → Puesto Este → Comunidad
> 
> |Tramo|Distancia|Terreno|Desnivel|Cálculo|Tiempo|
> |---|---|---|---|---|---|
> |Comunidad → PO-Norte|1.5 km|Sendero|+200m|(1.5×20)+(200÷15)|43 min|
> |PO-Norte → Cresta|0.8 km|Campo abierto|+150m|(0.8×25)+(150÷15)|30 min|
> |Cresta → PO-Este|1.2 km|Pendiente|-100m|(1.2×45)+(0)|54 min|
> |PO-Este → Comunidad|2.0 km|Camino|-250m|(2.0×15)+(0)|30 min|
> |**TOTAL**|**5.5 km**||||**157 min**|
> 
> **Tiempo esperado:** ~2 horas 40 minutos  
> **Margen de tolerancia:** ±20 minutos  
> **Alerta si excede:** 3 horas 10 minutos

#### 8.3.2 Mapa de Ruta con Puntos Críticos

  

```
EJEMPLO: RUTA PERIMETRAL NORTE-ESTE
═══════════════════════════════════════════════════════════════

                            N
                            ↑
                            
        [PO-NORTE] ←─────── CRESTA DEL CERRO ──────→ [PO-ESTE]
             ╲                    ▲                     ╱
              ╲                   │                    ╱
               ╲              Punto de                ╱
                ╲            Verificación 2          ╱
                 ╲                │                 ╱
                  ╲               │                ╱
    Punto de ──────╳              │               ╳────── Punto de
    Verificación 1  ╲             │              ╱        Verificación 3
    (Quebrada        ╲            │             ╱         (Camino viejo)
     Honda)           ╲           │            ╱
                       ╲          │           ╱
                        ╲         │          ╱
                         ╲   ════╪════     ╱
                          ╲      │        ╱
                           ╲     │       ╱
                     Punto de    │      Punto de
                     Comunicación╲    ╱Comunicación
                        (visual) ╲  ╱  (visual)
                                  ╳
                            [COMUNIDAD]
                            
LEYENDA:
═══════
[PO-X]     = Puesto de Observación
────────   = Ruta principal
╳          = Punto de verificación obligatorio
▲          = Punto alto con vista
═══        = Camino principal del valle
```

### 8.4 Puntos de Verificación Obligatorios

> [!note] **🔍 Qué revisar en cada punto de verificación**

|Tipo de Punto|Qué Buscar|Cómo Verificar|
|---|---|---|
|**Cruce de caminos**|Huellas frescas, rastros|Examinar suelo 5m en cada dirección|
|**Fuente de agua**|Signos de uso reciente|Barro pisado, objetos abandonados|
|**Cueva/Refugio natural**|Ocupación, señas|Mirar adentro (con cuidado), olor a fuego|
|**Punto alto**|Vista panorámica|Observar 360° con binoculares|
|**Límite territorial**|Marcas, señales|Verificar mojones, señales comunitarias|
|**Zona de vegetación densa**|Senderos nuevos|Ramas rotas frescas, vegetación aplastada|
|**Puesto de observación**|Estado del vigía|Contraseña, verificar alerta|

> [!warning] **🚨 Señales de Alerta en Verificación**
> 
> |Señal|Nivel|Acción Inmediata|
> |---|---|---|
> |Huellas frescas desconocidas|🟡 Amarillo|Seguir con cautela 50m, reportar|
> |Fuego reciente (cenizas tibias)|🟠 Naranja|NO acercarse más, reportar y observar|
> |Objetos abandonados|🟡 Amarillo|NO TOCAR (posible trampa), marcar, reportar|
> |Vigía no responde contraseña|🔴 Rojo|Asumir puesto comprometido, alerta general|
> |Disparo escuchado|🔴 Rojo|Cubrirse, localizar dirección, reportar|
> |Personas armadas vistas|🔴 Rojo|NO ser visto, retirarse, alerta general|

### 8.5 Rutas Alternativas

> [!tip] **🔀 Sistema de 3 Rutas**
> 
> Cada ronda debe tener mínimo 3 variantes:


```mermaid
flowchart LR
    subgraph SISTEMA["SISTEMA DE RUTAS ALTERNATIVAS"]
        INICIO["🏠 INICIO<br/>(Comunidad)"] --> A["RUTA ALFA<br/>Sentido horario<br/>Usa PO-Norte primero"]
        INICIO --> B["RUTA BETA<br/>Sentido anti-horario<br/>Usa PO-Este primero"]
        INICIO --> C["RUTA GAMMA<br/>Ruta alta<br/>Por la cresta"]
        
        A --> FIN["🏠 FIN<br/>(Comunidad)"]
        B --> FIN
        C --> FIN
    end
```

> [!example] **📅 Ejemplo de Rotación Semanal**
> 
> |Día|Ronda AM|Ruta|Ronda PM|Ruta|
> |---|---|---|---|---|
> |Lunes|06:30|ALFA|14:00|BETA|
> |Martes|07:00|GAMMA|15:30|ALFA|
> |Miércoles|05:45|BETA|14:30|GAMMA|
> |Jueves|06:15|ALFA|16:00|BETA|
> |Viernes|07:30|GAMMA|13:45|ALFA|
> |Sábado|06:00|BETA|15:00|GAMMA|
> |Domingo|06:45|ALFA|14:15|BETA|
> 
> **Nota:** Las horas varían intencionalmente ±45 minutos. Nunca repetir patrón exacto.

---

## 9. PROTOCOLOS DE PATRULLAJE

### 9.1 Antes de Salir

> [!example] **✅ Checklist Pre-Patrulla**
> 
> - [ ]  Verificar equipo personal completo
> - [ ]  Confirmar ruta asignada y tiempo esperado
> - [ ]  Memorizar contraseña del día
> - [ ]  Verificar último reporte de puestos en ruta
> - [ ]  Comunicar hora de salida al mando
> - [ ]  Acordar hora máxima de retorno (alerta si no llegas)
> - [ ]  Revisar condiciones climáticas
> - [ ]  Compañero de patrulla verificado y listo
> - [ ]  Plan de contingencia si hay contacto
> - [ ]  Estómago vacío NO (comer antes), vejiga vacía SÍ

### 9.2 Formación de Patrulla (2 personas)

> [!note] **👥 Distancia y Posición entre Patrulleros**

  

```
FORMACIÓN ESTÁNDAR EN TERRENO ABIERTO
═════════════════════════════════════════

    Dirección de movimiento ────────►
    
    ┌─────────────────────────────────────────────┐
    │                                             │
    │     [PUNTA] ─────── 15-25m ─────── [COLA]   │
    │        ▲                              ▲     │
    │        │                              │     │
    │   Mira adelante                 Mira atrás  │
    │   y a los lados                y a los lados│
    │                                             │
    └─────────────────────────────────────────────┘


FORMACIÓN EN SENDERO ANGOSTO/BOSQUE
═════════════════════════════════════════

    Dirección de movimiento
            │
            ▼
         [PUNTA]
            │
         8-12m
            │
         [COLA]
            │
            ▼
```

> [!warning] **Por qué 15-25 metros de separación**
> 
> |Demasiado cerca (<10m)|Distancia correcta (15-25m)|Demasiado lejos (>30m)|
> |---|---|---|
> |Una emboscada atrapa a ambos|Solo uno en zona de peligro|No pueden apoyarse|
> |Mismo campo visual redundante|Campos visuales complementarios|Pierden contacto visual|
> |Hablan y hacen ruido|Señales silenciosas|Señales no visibles|
> |Parecen grupo obvio|Parecen individuos|Parecen perdidos|

### 9.3 Movimiento Táctico Básico

> [!tip] **🚶 Cómo Moverse en Patrulla**
> 
> |Aspecto|Correcto|Incorrecto|
> |---|---|---|
> |**Ritmo**|Constante, pausas planificadas|Apresurado o errático|
> |**Pisada**|Buscar piedras, raíces (silencio)|Arrastrar pies, pisar ramas|
> |**Mirada**|Escaneo constante: lejos→cerca→lejos|Mirar solo el camino|
> |**Paradas**|En cobertura, no en medio del camino|En lugares expuestos|
> |**Silueta**|Evitar recortarse contra cielo/claro|Caminar por crestas o claros|
> |**Ruido**|Silencio absoluto, señales manuales|Conversar, silbar, toser|
> |**Descansos**|Espalda contra algo, vista al frente|Sentarse en cualquier lado|

#### 9.3.1 Señales Manuales Básicas

  

```
SEÑALES MANUALES DE PATRULLA
═══════════════════════════════════════════════════════════════

    ALTO / DETENERSE                   AVANZAR
    ─────────────────                  ────────
         ✋                             👉➡️
    Palma abierta                   Señalar dirección
    hacia compañero                 con índice
    
    
    PELIGRO / ENEMIGO                  REUNIRSE
    ─────────────────                  ─────────
         ✊                             🤚⬇️
    Puño cerrado                    Mano hacia abajo
    levantado                       repetidamente
    
    
    ESCUCHA / SILENCIO                 VEN AQUÍ
    ──────────────────                 ─────────
         👂                            🤚⬆️
    Señalar oreja                   Mano hacia arriba
                                    repetidamente
    
    
    NO ENTIENDO                        OK / ENTENDIDO
    ────────────                       ──────────────
         🤷                            👍
    Encogerse de                    Pulgar arriba
    hombros
    
    
    BAJAR / CUBRIRSE                   OBSERVAR ALLÁ
    ────────────────                   ─────────────
         ⬇️                            👀➡️
    Palma hacia                     Señalar ojos, luego
    abajo, bajar                    señalar dirección
```

> [!example] **Práctica de Señales**
> 
> Antes de operar, la pareja de patrulla debe:
> 
> 1. Practicar todas las señales a 20m de distancia
> 2. Verificar que ambos las interpretan igual
> 3. Acordar señales adicionales si necesario
> 4. Practicar en condiciones de luz baja
> 5. **NUNCA asumir que el otro entendió** — esperar confirmación

### 9.4 Comportamiento al Detectar Algo

> [!danger] **🚨 Protocolo de Contacto Visual**


```mermaid
flowchart TD
    A["👁️ DETECTO<br/>MOVIMIENTO/PERSONAS"] --> B{"¿Me han<br/>visto?"}
    
    B -->|"NO"| C["ALTO silencioso<br/>Señal a compañero"]
    B -->|"SÍ"| D["Actuar natural<br/>NO correr"]
    
    C --> E["Cubrirse sin<br/>movimiento brusco"]
    D --> F["Evaluar:<br/>¿Amenaza o no?"]
    
    E --> G["Observar:<br/>Cantidad, armas,<br/>dirección, actitud"]
    F --> G
    
    G --> H{"¿Amenaza<br/>confirmada?"}
    
    H -->|"NO"| I["Continuar patrulla<br/>Registrar observación"]
    H -->|"SÍ"| J["Retirarse<br/>SIN ser detectado"]
    H -->|"DUDOSO"| K["Observar más<br/>desde cobertura"]
    
    J --> L["Ruta más rápida<br/>al punto de alerta"]
    L --> M["🚨 ACTIVAR<br/>ALERTA"]
    
    K --> G
```

> [!warning] **LO QUE NUNCA DEBES HACER**
> 
> |Acción Prohibida|Por Qué|
> |---|---|
> |Correr inmediatamente|Confirma que los viste, activa persecución|
> |Gritar a tu compañero|Revela posiciones de ambos|
> |Disparar primero|Escalamiento innecesario, revela capacidad|
> |Acercarte a investigar solo|Trampa potencial, sin respaldo|
> |Esconderte y esperar a que pasen|Pueden encontrarte, quedas atrapado|
> |Confrontar verbalmente|No eres policía, no tienes autoridad|

### 9.5 Patrulla Nocturna

> [!note] **🌙 Diferencias Críticas en Operación Nocturna**

|Aspecto|Patrulla Diurna|Patrulla Nocturna|
|---|---|---|
|**Distancia entre patrulleros**|15-25m|5-10m (contacto visual)|
|**Velocidad**|Normal|50% más lento|
|**Ruta**|Puede variar|Solo rutas conocidas de memoria|
|**Puntos de verificación**|Visual completa|Solo puntos críticos|
|**Comunicación**|Señales manuales|Toques, sonidos acordados|
|**Linterna**|No necesaria|Solo emergencia, filtro rojo|
|**Duración**|2-4 horas|Máximo 2 horas (fatiga visual)|

> [!tip] **👁️ Técnicas de Visión Nocturna Natural**
> 
> 1. **Adaptación:** Esperar 20-30 minutos en oscuridad antes de salir
> 2. **Visión periférica:** No mirar directo al objeto, mirar "al lado"
> 3. **Escaneo lento:** Ojos se mueven lento en oscuridad
> 4. **Evitar luces:** Una luz destruye adaptación por 20+ minutos
> 5. **Cerrar un ojo:** Si DEBES ver luz, cierra un ojo para preservar adaptación
> 6. **Siluetas:** Buscar formas contra fondo menos oscuro (cielo, agua)
> 7. **Sonido:** En la noche, el oído es más importante que la vista

---

## 10. ROTACIÓN Y TURNOS

### 10.1 Principios de Sostenibilidad

> [!danger] **⚠️ El Enemigo Invisible: El Agotamiento**
> 
> La vigilancia comunitaria fracasa más por **agotamiento del personal** que por ataques enemigos.
> 
> |Síntoma de Sistema Agotado|Consecuencia|
> |---|---|
> |Vigías dormidos en puesto|Comunidad ciega|
> |Falsas alarmas frecuentes|Nadie responde cuando es real|
> |"Hoy no me toca pero nadie más puede"|Turnos dobles, espiral de muerte|
> |Abandono de puestos|Puntos ciegos permanentes|
> |Conflictos entre familias|"¿Por qué mi esposo más que el tuyo?"|
> |Deserción del sistema|Colapso total|

### 10.2 Cálculo de Rotación Sostenible

> [!info] **📊 Matemáticas de la Vigilancia Sostenible**


```mermaid
xychart-beta
    title "Horas de Vigilancia vs. Sostenibilidad"
    x-axis ["2h/día", "4h/día", "6h/día", "8h/día", "10h/día", "12h/día"]
    y-axis "Días sostenibles sin rotación" 0 --> 60
    bar [60, 30, 14, 7, 3, 1]
```

> [!tip] **Regla del 4-2-1**
> 
> Para sostenibilidad a largo plazo (meses):
> 
> - **4 horas máximo** de vigilancia activa por persona por día
> - **2 días de descanso** por cada 5 días de servicio
> - **1 semana libre** cada mes
> 
> |Configuración|Personal para 24/7|Sostenibilidad|
> |---|---|---|
> |Sin descansos|6 personas|❌ 1 semana máximo|
> |Con rotación básica|12 personas|⚠️ 1-2 meses|
> |Con rotación + descansos|18 personas|✅ 6+ meses|
> |Sistema óptimo|24 personas|✅ Indefinido|

### 10.3 Esquema de Turnos para 18 Personas

> [!example] **📅 Modelo de Rotación Semanal (3 equipos de 6)**

  

```
ESTRUCTURA DE EQUIPOS
═════════════════════════════════════════

EQUIPO ALFA (6 personas)     EQUIPO BETA (6 personas)      EQUIPO GAMMA (6 personas)
├── Alfa-1 (Líder)           ├── Beta-1 (Líder)            ├── Gamma-1 (Líder)
├── Alfa-2                   ├── Beta-2                    ├── Gamma-2
├── Alfa-3                   ├── Beta-3                    ├── Gamma-3
├── Alfa-4                   ├── Beta-4                    ├── Gamma-4
├── Alfa-5                   ├── Beta-5                    ├── Gamma-5
└── Alfa-6                   └── Beta-6                    └── Gamma-6
```

> [!note] **Asignación de Posiciones (Ejemplo: 2 Puestos + 1 Ronda)**

|Posición|Turno 1 (06-12h)|Turno 2 (12-18h)|Turno 3 (18-00h)|Turno 4 (00-06h)|
|---|---|---|---|---|
|**Puesto Norte**|Alfa-1, Alfa-2|Beta-1, Beta-2|Alfa-3, Alfa-4|Beta-3, Beta-4|
|**Puesto Este**|Alfa-3, Alfa-4|Beta-3, Beta-4|Alfa-5, Alfa-6|Beta-5, Beta-6|
|**Ronda**|Alfa-5, Alfa-6|Beta-5, Beta-6|Alfa-1, Alfa-2|Beta-1, Beta-2|
|**DESCANSO**|GAMMA completo|GAMMA completo|GAMMA completo|GAMMA completo|

> [!success] **Rotación Semanal**
> 
> |Semana|Servicio Día|Servicio Noche|Descanso|
> |---|---|---|---|
> |Semana 1|ALFA|BETA|GAMMA|
> |Semana 2|BETA|GAMMA|ALFA|
> |Semana 3|GAMMA|ALFA|BETA|
> |Semana 4|ALFA|BETA|GAMMA|
> 
> **Resultado:** Cada equipo tiene 1 semana libre cada 3 semanas.

### 10.4 Adaptaciones por Con  o

> [!warning] **⚡ Cuando NO hay suficiente personal**


```mermaid
flowchart TD
    A["❓ ¿Cuántas personas<br/>disponibles?"] --> B{"Menos de<br/>12 personas"}
    A --> C{"12-17<br/>personas"}
    A --> D{"18+<br/>personas"}
    
    B --> B1["⚠️ MODO CRISIS"]
    B1 --> B2["Solo 1 puesto 24/7<br/>+ Ronda diurna"]
    B2 --> B3["Priorizar detección<br/>de día solamente"]
    
    C --> C1["⚡ MODO LIMITADO"]
    C1 --> C2["2 puestos 24/7<br/>Rondas reducidas"]
    C2 --> C3["Turnos de 6h<br/>máximo 2 meses"]
    
    D --> D1["✅ MODO COMPLETO"]
    D1 --> D2["Sistema completo<br/>con descansos"]
    D2 --> D3["Sostenible<br/>indefinidamente"]
```

> [!tip]- **Tabla de Configuraciones Mínimas** _(Click para expandir)_
> 
> |Personal|Configuración Máxima Sostenible|Duración|
> |---|---|---|
> |6|1 puesto diurno (12h) + ronda 1x/día|2-4 semanas|
> |8|1 puesto 18h + ronda 2x/día|1-2 meses|
> |10|1 puesto 24/7 + ronda 2x/día|2-3 meses|
> |12|2 puestos diurnos + 1 nocturno + ronda|2-3 meses|
> |15|2 puestos 24/7 + ronda 2x/día|3-4 meses|
> |18|2 puestos 24/7 + ronda 3x/día + descansos|6+ meses|
> |24|Sistema completo con redundancia|Indefinido|
> |36|Sistema completo + reserva + entrenamiento|Indefinido + mejora continua|

### 10.5 Gestión de Excepciones

> [!note] **🏥 Casos Especiales**

|Situación|Adaptación|Compensación|
|---|---|---|
|**Vigía enfermo**|Reemplazo inmediato de equipo de descanso|Día extra de descanso después|
|**Emergencia familiar**|Cambio de turno interno del equipo|Turno devuelto cuando sea posible|
|**Lesión en servicio**|Baja temporal, reemplazo permanente|Tareas de apoyo cuando se recupere|
|**Embarazo**|Retiro de turnos nocturnos y rondas|Tareas de comunicación/registro|
|**Edad avanzada (65+)**|Solo turnos diurnos cortos (4h max)|Roles de entrenamiento/supervisión|
|**Menores (14-17)**|Solo asistentes, nunca solos|Siempre con adulto responsable|

> [!danger] **Menores de 14 años: NUNCA en sistema de vigilancia activo**
> 
> Razones:
> 
> - Incapaces de tomar decisiones de vida/muerte
> - Vulnerables si hay confrontación
> - Impacto psicológico del estrés continuo
> - Necesitan dormir más que adultos
> 
> **Excepción única:** Mensajeros internos dentro del núcleo comunitario, en horario diurno, para tareas no críticas.

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Patrulla en Formación** _(Click para expandir)_
> 
> **Escena:** Dos patrulleros andinos caminando por sendero de montaña, uno adelante y otro atrás separados por 20 metros. El de adelante mira hacia el frente con binoculares, el de atrás mira hacia los lados. Vegetación de páramo (pajonal, frailejones), cielo parcialmente nublado. Ambos visten ponchos de colores tierra, llevan mochilas pequeñas.
> 
> **Estilo:** Ilustración realista tipo manual de campo, vista lateral mostrando la separación entre patrulleros
> 
> **Elementos clave:**
> 
> - Distancia visible entre patrulleros (15-25m)
> - Terreno andino reconocible
> - Equipo discreto visible
> - Postura alerta pero natural
> - Línea de visión indicada con flechas sutiles
> 
> **  o en imagen:** "FORMACIÓN DE PATRULLA - TERRENO ABIERTO", indicador de distancia "15-25m"
> 
> **Proporción:** 16:9

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Señales Manuales** _(Click para expandir)_
> 
> **Escena:** Cuadrícula de 8 ilustraciones mostrando las señales manuales básicas de patrulla. Cada cuadro muestra una silueta humana de torso/brazos haciendo la señal, con etiqueta debajo. Fondo neutro.
> 
> **Estilo:** Iconografía militar simplificada, siluetas en negro sobre fondo claro, estilo manual de entrenamiento
> 
> **Elementos clave:**
> 
> - 8 señales: Alto, Avanzar, Peligro, Reunirse, Silencio, Ven aquí, Bajar, Observar
> - Cada señal claramente distinguible
> - Etiquetas en español
> - Flechas indicando movimiento donde aplique
> 
> **  o en imagen:** "SEÑALES MANUALES DE PATRULLA", etiqueta bajo cada señal
> 
> **Proporción:** 1:1

---
## 11. SISTEMA DE ALERTAS

### 11.1 Principios de Comunicación en Crisis

> [!info] **📡 El Desafío Fundamental**
> 
> Sin electricidad, sin radios, sin teléfonos, la comunicación depende de:
> 
> |Método|Alcance|Velocidad|Confiabilidad|Limitaciones|
> |---|---|---|---|---|
> |**Voz humana**|100-300m|Instantánea|Alta|Solo distancias cortas|
> |**Silbato**|500m-2km|Instantánea|Media|Viento, eco confunde|
> |**Espejo/Luz**|5-30km|Instantánea|Alta de día|Requiere sol/línea visual|
> |**Bandera**|500m-3km|Instantánea|Media|Requiere línea visual|
> |**Fuego/Humo**|5-20km|5-15 min|Alta|Viento dispersa, lento|
> |**Mensajero**|Ilimitado|Variable|Muy alta|Tiempo de desplazamiento|
> |**Cuerno/Bocina**|2-5km|Instantánea|Alta|Necesita instrumento|

> [!warning] **Regla Crítica: Redundancia Obligatoria**
> 
> **Toda alerta debe transmitirse por AL MENOS 2 métodos diferentes.**
> 
> Ejemplo: Espejo + Mensajero, o Silbato + Bandera
> 
> ¿Por qué? Un solo método puede fallar:
> 
> - Sol se nubla → espejo inútil
> - Viento fuerte → silbato no se oye
> - Mensajero cae → mensaje no llega

### 11.2 Arquitectura del Sistema de Alertas


```mermaid
flowchart TB
    subgraph DETECCION["🔍 DETECCIÓN"]
        PO1["Puesto<br/>Observación 1"]
        PO2["Puesto<br/>Observación 2"]
        RON["Patrulla<br/>en Ronda"]
    end
    
    subgraph TRANSMISION["📡 TRANSMISIÓN"]
        SV["Señal Visual<br/>(Espejo/Bandera)"]
        SS["Señal Sonora<br/>(Silbato/Cuerno)"]
        MEN["Mensajero<br/>a Pie"]
    end
    
    subgraph RECEPCION["📥 RECEPCIÓN"]
        PR["Puesto de<br/>Relevo/Enlace"]
        CC["Centro de<br/>Comando"]
    end
    
    subgraph RESPUESTA["⚡ RESPUESTA"]
        EVA["Evaluación<br/>del Mando"]
        ACC["Activación<br/>de Respuesta"]
    end
    
    PO1 --> SV
    PO1 --> SS
    PO2 --> SV
    PO2 --> SS
    RON --> MEN
    RON --> SS
    
    SV --> PR
    SS --> PR
    SS --> CC
    MEN --> CC
    PR --> CC
    
    CC --> EVA
    EVA --> ACC
```

### 11.3 Niveles de Alerta

> [!note] **🚦 Sistema de Colores Estandarizado**

|Nivel|Color|Nombre|Significado|Respuesta|
|---|---|---|---|---|
|**0**|⚪ BLANCO|Normal|Sin amenazas detectadas|Operación rutinaria|
|**1**|🟢 VERDE|Observación|Algo inusual, no amenazante|Mayor atención, registrar|
|**2**|🟡 AMARILLO|Precaución|Posible amenaza, evaluando|Alerta a puestos vecinos|
|**3**|🟠 NARANJA|Alerta|Amenaza probable|Preparar respuesta, refugiar vulnerables|
|**4**|🔴 ROJO|Emergencia|Amenaza confirmada|Respuesta activa, defensa|
|**5**|⚫ NEGRO|Crítico|Ataque en curso / Abrumados|Evacuación, supervivencia|

> [!example] **Ejemplos por Nivel**
> 
> |Nivel|Situación Ejemplo|
> |---|---|
> |⚪ **BLANCO**|Día normal, tráfico habitual, nada inusual|
> |🟢 **VERDE**|Persona desconocida vista a 3km, parece viajero solitario|
> |🟡 **AMARILLO**|Grupo de 5-8 hombres vistos, dirección hacia nosotros|
> |🟠 **NARANJA**|Grupo de 10+ personas, algunos con armas visibles, 2km|
> |🔴 **ROJO**|Grupo armado avanzando hacia la comunidad, 500m|
> |⚫ **NEGRO**|Disparos dentro del perímetro, múltiples intrusos|

### 11.4 Señales Correspondientes por Nivel

> [!tip] **📊 Matriz de Señales por Nivel y Método**

|Nivel|Señal Visual (Espejo)|Señal Visual (Bandera)|Señal Sonora (Silbato)|Señal Sonora (Cuerno)|
|---|---|---|---|---|
|🟢 **VERDE**|1 destello largo|Onda lenta izq-der|1 pitido largo|1 toque largo|
|🟡 **AMARILLO**|2 destellos|Onda rápida|2 pitidos|2 toques|
|🟠 **NARANJA**|3 destellos|Agitar vertical|3 pitidos rápidos|3 toques|
|🔴 **ROJO**|Destellos continuos|Agitar en círculos|Pitidos continuos|Toque continuo|
|⚫ **NEGRO**|N/A (huir)|Tirar bandera, huir|Lo más fuerte posible|Lo más fuerte posible|

  

```
DEMOSTRACIÓN VISUAL DE SEÑALES DE BANDERA
═══════════════════════════════════════════════════════════════

    🟢 VERDE                 🟡 AMARILLO              🟠 NARANJA
    Onda lenta               Onda rápida              Vertical
    
       🚩                       🚩  🚩                    🚩
      ╱                        ╱  ╲                      │
     ╱                        ╱    ╲                     │
    ───────────              ───────────                 │
         ╲                        ╱    ╲                 │
          ╲                      ╱      ╲                │
           🚩                   🚩        🚩              ▼
                                                        🚩
    3-4 segundos             1-2 segundos           Arriba-abajo
    por ciclo                por ciclo              rápido


    🔴 ROJO                  ⚫ NEGRO
    Círculos                 Tirar y huir
    
         🚩                     🚩
        ╱  ╲                     │
       │    │                    │
       │    │                    ▼
        ╲  ╱                   ═════ (suelo)
         🚩                     💨 (correr)
         
    Lo más rápido            Señal de abandono
    posible                  de posición
```

---

## 12. CÓDIGOS Y SEÑALES

### 12.1 Sistema de Espejo (Heliógrafo)

> [!info] **☀️ El Método de Mayor Alcance**
> 
> Un espejo de 10x10cm puede verse a 15-30km en día despejado. Es el método de largo alcance más confiable sin electricidad.

#### 12.1.1 Técnica de Señalización con Espejo

  

```
TÉCNICA BÁSICA DE HELIÓGRAFO
═══════════════════════════════════════════════════════════════

PASO 1: ALINEACIÓN
──────────────────
                        ☀️ SOL
                         │
                         │ Luz solar
                         │
                         ▼
    ┌──────────┐      ┌─────┐
    │  ESPEJO  │ ───► │ OJO │ ───► 👁️ TU VISTA
    └──────────┘      └─────┘
         │
         │ Reflejo
         │
         ▼
    ┌─────────────────┐
    │  OBJETIVO       │  (Puesto receptor a distancia)
    │  (punto a       │
    │   señalar)      │
    └─────────────────┘


PASO 2: TÉCNICA DE LA "V" CON DEDOS
────────────────────────────────────

    1. Extiende brazo, forma "V" con dedos índice y medio
    
    2. Coloca el objetivo (puesto receptor) entre los dedos
    
         👁️ ←── Tu ojo mirando
          │
          │
         ╱│╲
        ╱ │ ╲
       ╱  │  ╲
      ╱   │   ╲
     V    │    V  ←── Tus dedos
          │
          ●  ←── Objetivo (puesto receptor visible entre dedos)
    
    3. Refleja el sol en el espejo hacia tus dedos
    
    4. Mueve hasta que el destello brille EN tus dedos
    
    5. Cuando brilla en tus dedos, está llegando al objetivo
```

> [!tip] **Práctica Esencial**
> 
> 1. Consigue un compañero a 500m de distancia
> 2. Practica hasta que pueda confirmar que ve tu destello
> 3. Aumenta distancia gradualmente
> 4. Practica en diferentes horas (ángulos de sol)
> 5. **Nunca practicado = nunca funcionará cuando lo necesites**

#### 12.1.2 Código de Destellos

> [!note] **💡 Sistema Simplificado (No es Morse)**

|Mensaje|Patrón de Destellos|Representación|
|---|---|---|
|**"Entendido/OK"**|1 destello largo|▬|
|**"Repite"**|2 destellos cortos|• •|
|**"Sí"**|1 corto, 1 largo|• ▬|
|**"No"**|1 largo, 1 corto|▬ •|
|**"Alerta Verde"**|1 largo|▬|
|**"Alerta Amarilla"**|2 largos|▬ ▬|
|**"Alerta Naranja"**|3 largos|▬ ▬ ▬|
|**"Alerta Roja"**|Continuo|▬▬▬▬▬|
|**"Envío mensajero"**|3 cortos|• • •|
|**"Número de personas"**|[N] destellos cortos|•••• = 4 personas|
|**"Dirección Norte"**|1 corto, pausa, 1 corto|• _ •|
|**"Dirección Sur"**|2 cortos, pausa, 2 cortos|•• _ ••|
|**"Dirección Este"**|3 cortos|• • •|
|**"Dirección Oeste"**|4 cortos|• • • •|

> [!warning] **Limitación Crítica**
> 
> El espejo **NO funciona**:
> 
> - Sin sol directo (nublado denso)
> - Antes del amanecer o después del atardecer
> - Si no hay línea visual directa
> - Si receptor no está mirando en tu dirección
> 
> **Siempre ten método de respaldo.**

### 12.2 Sistema de Silbato

> [!note] **🎵 Códigos Sonoros Estandarizados**

  

```
PATRONES DE SILBATO
═══════════════════════════════════════════════════════════════

DURACIÓN DE NOTAS:
• Corto = 0.5 segundos
▬ Largo = 2 segundos
_ Pausa = 1 segundo

ALERTAS:
─────────
🟢 VERDE:      ▬                    (1 largo)
🟡 AMARILLO:   ▬ _ ▬                (2 largos)
🟠 NARANJA:    ▬ _ ▬ _ ▬            (3 largos)
🔴 ROJO:       ▬▬▬▬▬▬▬▬▬            (continuo)
⚫ NEGRO:      •••••••••••          (muchos cortos rápidos)

COMUNICACIONES:
───────────────
"Entendido":   • _ •                (corto-pausa-corto)
"No entendido": • • • •             (4 cortos)
"Relevo llegó": ▬ _ • _ ▬           (largo-corto-largo)
"Necesito ayuda": • • • _ ▬ ▬ ▬ _ • • •   (SOS si lo conocen)
"Todo bien":   ▬ _ ▬ _ ▬ _ ▬        (4 largos espaciados)

DIRECCIONES (opcional avanzado):
────────────────────────────────
"Vienen del Norte": • _ ▬           (después de alerta)
"Vienen del Sur":   • • _ ▬
"Vienen del Este":  • • • _ ▬
"Vienen del Oeste": • • • • _ ▬
```

> [!tip] **Alcance del Silbato por Condiciones**
> 
> |Condición|Alcance Aproximado|
> |---|---|
> |Valle tranquilo, sin viento|1.5 - 2 km|
> |Ladera, viento a favor|2 - 3 km|
> |Ladera, viento en contra|500m - 1 km|
> |Neblina densa|Reducido 50%|
> |Lluvia fuerte|Reducido 70%|
> |Cerca de río/cascada|Reducido 80%|

### 12.3 Sistema de Humo y Fuego

> [!note] **🔥 Señales de Largo Alcance para Emergencias**

|Señal|Cómo Producirla|Significado|
|---|---|---|
|**1 columna de humo**|Fuego normal con material húmedo|"Atención - Miren hacia aquí"|
|**2 columnas de humo**|2 fogatas separadas 10m|"Alerta - Posible amenaza"|
|**3 columnas de humo**|3 fogatas en triángulo|"Emergencia - Necesitamos ayuda"|
|**Humo negro**|Agregar caucho, plástico, aceite|"Peligro extremo"|
|**Humo blanco**|Material verde húmedo sobre fuego|"Situación bajo control"|

  

```
DISPOSICIÓN DE FOGATAS PARA SEÑALES
═══════════════════════════════════════════════════════════════

    1 COLUMNA              2 COLUMNAS             3 COLUMNAS
    (Atención)             (Alerta)               (Emergencia)
    
        🔥                  🔥    🔥                  🔥
        │                   │     │                 ╱   ╲
        │                   │     │                ╱     ╲
        ▲                   ▲     ▲               🔥 ─────🔥
     (humo)              (humo) (humo)              
                                                  10m entre
                          10m entre                cada una
                          cada una


CÓMO HACER HUMO DENSO
─────────────────────
1. Iniciar fuego normal con material seco
2. Cuando tenga buenas brasas, agregar:
   - Ramas verdes con hojas
   - Pasto húmedo
   - Musgo mojado
3. El vapor + humo crea columna visible
4. Tapar y destapar con manta para "pulsos" si necesario
```

> [!warning] **Precauciones con Señales de Fuego**
> 
> |Riesgo|Mitigación|
> |---|---|
> |Incendio forestal|Solo en área despejada, tener agua cerca|
> |Revela tu posición exacta|Solo usar en emergencias reales|
> |Viento dispersa humo|Esperar día con poco viento o usar método de columna alta|
> |Enemigo puede ver|Asumir que TODOS ven la señal — solo si vale la pena|

### 12.4 Sistema de Mensajeros

> [!info] **🏃 El Método Más Confiable (y Más Lento)**
> 
> Cuando la información es compleja o crítica, un mensajero humano es insustituible.

#### 12.4.1 Selección de Mensajeros

> [!tip] **Características del Buen Mensajero**
> 
> |Característica|Por Qué Importa|
> |---|---|
> |**Buena condición física**|Debe correr/caminar rápido|
> |**Conoce el terreno**|No se pierde, conoce atajos|
> |**Memoria confiable**|Mensaje llega completo|
> |**Discreto**|No llama atención|
> |**Leal**|No deserta ni cambia el mensaje|
> |**Calmado bajo presión**|No entra en pánico|

> [!warning] **Quiénes NO deben ser mensajeros en emergencia**
> 
> - Niños menores de 12 años (excepto distancias muy cortas, seguras)
> - Ancianos con movilidad limitada
> - Personas que no conocen bien las rutas
> - Personas propensas al pánico
> - Personas con lealtad cuestionada

#### 12.4.2 Protocolo de Mensaje Verbal

> [!example] **Estructura Obligatoria del Mensaje**
> 
> Todo mensaje verbal debe tener estos 5 componentes en este orden:

  

```
ESTRUCTURA DEL MENSAJE (Memorizar)
═══════════════════════════════════════════════════════════════

1. QUIÉN ENVÍA      "Mensaje del Puesto Norte / de Cóndor-3"
       ↓
2. NIVEL DE ALERTA  "Alerta NARANJA" 
       ↓
3. QUÉ SE VIO       "Grupo de 8 hombres, algunos armados"
       ↓
4. DÓNDE            "Camino de Ambato, pasando la quebrada Honda"
       ↓
5. CUÁNDO           "Hace 20 minutos, avanzando hacia el sur"


EJEMPLO COMPLETO:
─────────────────
"Mensaje del Puesto Norte. Alerta NARANJA. Grupo de 8 hombres, 
algunos armados. Camino de Ambato, pasando quebrada Honda. 
Hace 20 minutos, avanzando hacia el sur."
```

> [!danger] **Verificación Obligatoria**
> 
> El mensajero DEBE repetir el mensaje completo antes de partir.
> 
> El receptor DEBE repetir el mensaje al mensajero para confirmar.
> 
> **Si no puede repetirlo exacto, NO SALE.**

#### 12.4.3 Rutas de Mensajero


```mermaid
flowchart LR
    subgraph RUTAS["SISTEMA DE RUTAS DE MENSAJERO"]
        PO_N["PO Norte"]
        PO_E["PO Este"]
        PO_S["PO Sur"]
        CC["Centro<br/>Comando"]
        
        PO_N -->|"Ruta A<br/>12 min"| CC
        PO_N -.->|"Ruta B<br/>18 min"| CC
        
        PO_E -->|"Ruta C<br/>8 min"| CC
        PO_E -.->|"Ruta D<br/>15 min"| CC
        
        PO_S -->|"Ruta E<br/>10 min"| CC
        PO_S -.->|"Ruta F<br/>14 min"| CC
    end
```

> [!note] **Cada puesto debe tener:**
> 
> - **Ruta primaria:** La más rápida en condiciones normales
> - **Ruta secundaria:** Alternativa si primaria está comprometida
> - **Tiempos conocidos:** Todos saben cuánto debe tardar
> - **Puntos de referencia:** Para confirmar que mensajero va por buen camino

### 12.5 Contraseñas y Santo y Seña

> [!danger] **🔐 Sistema de Autenticación**
> 
> Sin contraseñas, un enemigo puede:
> 
> - Hacerse pasar por mensajero
> - Dar información falsa
> - Identificar la ubicación de puestos
> - Capturar vigías haciéndose pasar por relevo

#### 12.5.1 Sistema de Contraseña Diaria

> [!tip] **Estructura: PREGUNTA + RESPUESTA**
> 
> |Elemento|Características|Ejemplo|
> |---|---|---|
> |**Pregunta**|Algo local, común, fácil de recordar|"¿De qué color es la mula de don Pedro?"|
> |**Respuesta**|Específica, no obvia, cambiar diario|"Café con estrella blanca"|

> [!example] **Tabla de Contraseñas (Ejemplo de Semana)**
> 
> |Día|Pregunta|Respuesta Correcta|
> |---|---|---|
> |Lunes|¿Cuántas piedras tiene el molino?|Siete y media|
> |Martes|¿Qué come el gallo de María?|Maíz con lluvia|
> |Miércoles|¿De qué lado cojea el Taita José?|Del izquierdo alegre|
> |Jueves|¿Cuántos hijos tiene la quebrada?|Tres visibles, uno oculto|
> |Viernes|¿Qué hora marca el campanario?|Las cuatro muertas|
> |Sábado|¿De qué color es el viento?|Verde con ceniza|
> |Domingo|¿Cuántas estrellas tiene el puente?|Cinco dormidas|

> [!warning] **Reglas de Contraseña**
> 
> 1. **Cambiar cada 24 horas** (al amanecer)
> 2. **Solo el mando las genera** (no inventar propias)
> 3. **Memorizar, no escribir** (papel puede caer en manos enemigas)
> 4. **Si olvidaste la contraseña:** Identificarte visualmente a distancia, esperar que alguien conocido venga
> 5. **Si alguien falla la contraseña:** Asumir compromiso, no confrontar, alertar silenciosamente

#### 12.5.2 Uso de Contraseña

  

```
ESCENARIO: LLEGADA A PUESTO DE OBSERVACIÓN
═══════════════════════════════════════════════════════════════

VISITANTE (Mensajero o Relevo):
│
├── Se detiene a 20m del puesto
│
├── Anuncia en voz alta: "¡Amigo! ¡Vengo del pueblo!"
│
└── ESPERA (no avanza más)
           │
           ▼
VIGÍA EN PUESTO:
│
├── SIN mostrarse, responde: "¡Alto! ¿Cuántas piedras tiene el molino?"
│
└── ESPERA respuesta
           │
           ▼
VISITANTE:
│
├── Responde: "¡Siete y media!"
│   │
│   └── ✅ CORRECTO → Vigía: "¡Avanza, amigo!" → Visitante se acerca
│
└── Responde incorrectamente o duda mucho
    │
    └── ❌ INCORRECTO → Vigía: "¡No te muevas!" 
                        → Vigía alerta silenciosa a otros
                        → Evaluación sin exponerse
```

---

## 13. CADENA DE MANDO

### 13.1 Estructura de Decisiones

> [!info] **⛓️ Quién Decide Qué**


```mermaid
flowchart TB
    subgraph NIVEL1["NIVEL 1: VIGÍA/PATRULLERO"]
        V1["Observar y registrar"]
        V2["Enviar alerta según nivel"]
        V3["Decisiones de supervivencia personal"]
    end
    
    subgraph NIVEL2["NIVEL 2: LÍDER DE PUESTO/EQUIPO"]
        L1["Confirmar/ajustar nivel de alerta"]
        L2["Coordinar con puestos vecinos"]
        L3["Decidir envío de mensajero"]
    end
    
    subgraph NIVEL3["NIVEL 3: COORDINADOR DE VIGILANCIA"]
        C1["Evaluar información de múltiples fuentes"]
        C2["Decidir nivel de alerta comunitario"]
        C3["Activar protocolos de respuesta"]
    end
    
    subgraph NIVEL4["NIVEL 4: CONSEJO COMUNITARIO"]
        CC1["Decisiones que afectan toda la comunidad"]
        CC2["Confrontación vs. Negociación vs. Evacuación"]
        CC3["Uso de recursos de emergencia"]
    end
    
    NIVEL1 --> NIVEL2
    NIVEL2 --> NIVEL3
    NIVEL3 --> NIVEL4
```

### 13.2 Autoridad por Nivel de Alerta

> [!note] **📊 Quién Puede Decidir Qué en Cada Nivel**

|Alerta|Vigía Individual|Líder de Equipo|Coordinador|Consejo|
|---|---|---|---|---|
|🟢 **VERDE**|Registrar y observar|Notificar a Coordinador|Archivar|—|
|🟡 **AMARILLO**|Alertar puesto vecino|Aumentar observación|Evaluar patrón|—|
|🟠 **NARANJA**|Preparar evacuación propia|Alertar todos los puestos|Activar refugio vulnerable|Informar|
|🔴 **ROJO**|Ejecutar protocolo de puesto|Coordinar puestos|Activar respuesta|Dirigir respuesta|
|⚫ **NEGRO**|Supervivencia personal|Supervivencia de equipo|Ejecutar plan emergencia|Toda autoridad|

> [!danger] **Regla de Escalonamiento**
> 
> **Un nivel inferior NO puede reducir una alerta activada por nivel superior.**
> 
> Ejemplo: Si el Coordinador declara NARANJA, un vigía no puede decir "yo creo que es VERDE".
> 
> **Un nivel inferior SÍ puede aumentar la alerta si ve algo que justifique.**
> 
> Ejemplo: Si está en VERDE y el vigía ve grupo armado, puede saltar a ROJO.

### 13.3 Comunicación Ascendente y Descendente


```mermaid
flowchart LR
    subgraph ASCENDENTE["⬆️ COMUNICACIÓN ASCENDENTE"]
        A1["Vigía<br/>(observa)"] -->|"Reporta"| A2["Líder<br/>(valida)"]
        A2 -->|"Informa"| A3["Coordinador<br/>(decide)"]
        A3 -->|"Consulta"| A4["Consejo<br/>(autoriza)"]
    end
    
    subgraph DESCENDENTE["⬇️ COMUNICACIÓN DESCENDENTE"]
        B1["Consejo<br/>(ordena)"] -->|"Instrucción"| B2["Coordinador<br/>(distribuye)"]
        B2 -->|"Orden"| B3["Líder<br/>(ejecuta)"]
        B3 -->|"Acción"| B4["Vigía<br/>(cumple)"]
    end
```

> [!tip] **Contenido de Cada Tipo de Comunicación**
> 
> |Dirección|Contenido|Formato|
> |---|---|---|
> |**Ascendente**|Observaciones, datos, situación|Estructura QUIÉN-QUÉ-DÓNDE-CUÁNDO|
> |**Descendente**|Órdenes, niveles de alerta, instrucciones|Claro, conciso, verificable|
> |**Horizontal**|Coordinación entre puestos del mismo nivel|Alertas, movimientos, relevos|

### 13.4 Protocolo de Respuesta por Nivel

> [!example] **📋 Acciones Estándar por Nivel de Alerta**

#### 🟢 NIVEL VERDE - Observación

|Responsable|Acción|
|---|---|
|Vigía|Registrar en bitácora, continuar observación normal|
|Líder Equipo|Revisar registro al final del turno|
|Coordinador|Compilar reportes diarios, buscar patrones|
|Comunidad|Sin cambios, operación normal|

#### 🟡 NIVEL AMARILLO - Precaución

|Responsable|Acción|
|---|---|
|Vigía|Aumentar frecuencia de escaneo, alertar puesto vecino|
|Líder Equipo|Verificar comunicación con todos los puestos|
|Coordinador|Evaluar si aumentar o mantener, notificar Consejo|
|Comunidad|Sin cambios visibles, líderes informados|

#### 🟠 NIVEL NARANJA - Alerta

|Responsable|Acción|
|---|---|
|Vigía|Preparar para posible evacuación de puesto|
|Líder Equipo|Confirmar ubicación de todo el personal|
|Coordinador|Activar refugio, mover niños/ancianos/enfermos|
|Comunidad|Preparar respuesta, reunir suministros de emergencia|

#### 🔴 NIVEL ROJO - Emergencia

|Responsable|Acción|
|---|---|
|Vigía|Mantener observación hasta último momento, luego protocolo de evacuación|
|Líder Equipo|Coordinar retirada ordenada de puestos|
|Coordinador|Ejecutar plan de defensa o evacuación|
|Comunidad|Respuesta activa, todos en posiciones asignadas|

#### ⚫ NIVEL NEGRO - Crítico

|Responsable|Acción|
|---|---|
|Vigía|Supervivencia personal, punto de reunión si posible|
|Líder Equipo|Sacar a su equipo con vida|
|Coordinador|Ejecutar plan de contingencia extrema|
|Comunidad|Evacuación, resistencia, o supervivencia según situación|

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Técnica de Espejo** _(Click para expandir)_
> 
> **Escena:** Diagrama instructivo mostrando la técnica de señalización con espejo. Persona de perfil sosteniendo espejo pequeño, con sol arriba a la izquierda, reflejo viajando hacia montaña distante donde hay pequeña figura (receptor). Mano extendida con dedos en "V" entre el ojo y el objetivo. Líneas punteadas mostrando trayectoria de luz.
> 
> **Estilo:** Ilustración técnica tipo manual militar, líneas limpias, fondo simple de montañas andinas
> 
> **Elementos clave:**
> 
> - Sol como fuente de luz
> - Espejo en mano del emisor
> - Técnica de la "V" con dedos claramente mostrada
> - Receptor visible a distancia
> - Líneas de trayectoria de luz
> - Ángulos indicados
> 
> **  o en imagen:** "TÉCNICA DE HELIÓGRAFO", etiquetas: "Sol", "Espejo", "Dedos en V", "Reflejo al objetivo", "Receptor"
> 
> **Proporción:** 16:9

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Niveles de Alerta** _(Click para expandir)_
> 
> **Escena:** Infografía vertical mostrando los 6 niveles de alerta como escalera o termómetro. Cada nivel con su color (blanco, verde, amarillo, naranja, rojo, negro), icono representativo, nombre, y breve descripción. Diseño limpio tipo señalética de emergencia.
> 
> **Estilo:** Infografía moderna, colores sólidos, iconografía simple, fácil lectura
> 
> **Elementos clave:**
> 
> - 6 niveles claramente diferenciados
> - Código de colores visible
> - Iconos simples para cada nivel
> -   o mínimo pero claro
> - Progresión visual de menor a mayor peligro
> 
> **  o en imagen:** Nombre de cada nivel (BLANCO-Normal, VERDE-Observación, AMARILLO-Precaución, NARANJA-Alerta, ROJO-Emergencia, NEGRO-Crítico)
> 
> **Proporción:** 9:16 (vertical)

---
## 14. VIGILANCIA NOCTURNA

### 14.1 El Desafío de la Noche

> [!info] **🌙 Por Qué la Noche es Diferente**
> 
> La noche no es simplemente "día sin luz". Cambia fundamentalmente cómo operamos:
> 
> |Aspecto|Durante el Día|Durante la Noche|
> |---|---|---|
> |**Sentido principal**|Vista (80% información)|Oído (60% información)|
> |**Alcance de detección**|2-10 km|50-500m|
> |**Tipo de amenaza**|Grupos grandes visibles|Infiltración silenciosa|
> |**Velocidad de intrusos**|Normal|Reducida 50-70%|
> |**Vulnerabilidad del vigía**|Media|Alta (no ve peligro cercano)|
> |**Fatiga**|Manejable|Crítica (ciclo circadiano)|
> |**Temperatura (Andes)**|10-20°C|-5 a 10°C|

> [!danger] **La Noche Favorece al Atacante**
> 
> Un grupo hostil que conoce tu sistema de vigilancia preferirá atacar de noche porque:
> 
> - Vigías no pueden ver a distancia
> - Tiempo de reacción comunitario es mayor (gente dormida)
> - Confusión es más probable
> - Escape es más fácil si fallan
> 
> **Por esto la vigilancia nocturna es CRÍTICA, no opcional.**

### 14.2 Adaptación de Puestos para Noche

> [!note] **🏕️ Modificaciones Necesarias**

|Elemento|Configuración Diurna|Configuración Nocturna|
|---|---|---|
|**Ubicación del vigía**|En puesto principal|Puede moverse a posición alternativa|
|**Postura**|Sentado, observando|Alternando sentado/de pie/caminando corto|
|**Enfoque visual**|Horizonte lejano|Perímetro cercano (100-300m)|
|**Herramientas**|Binoculares|Oído, siluetas contra cielo|
|**Iluminación**|Ninguna necesaria|PROHIBIDA excepto emergencia|
|**Compañía**|Puede ser solo|OBLIGATORIO en parejas|
|**Duración turno**|4-6 horas|Máximo 3 horas|

  

```
CONFIGURACIÓN DE PUESTO NOCTURNO
═══════════════════════════════════════════════════════════════

DIURNO:                              NOCTURNO:
────────                             ─────────

    ┌─────────────┐                      ┌─────────────┐
    │   PUESTO    │                      │   PUESTO    │
    │  (vigía     │                      │  (descanso  │
    │   aquí)     │                      │   breve)    │
    └──────┬──────┘                      └──────┬──────┘
           │                                    │
           │                               ┌────┴────┐
           │                               │         │
           ▼                               ▼         ▼
    Campo visual                    Posición A    Posición B
    hacia el horizonte              (rotando cada 30-45 min)
                                         │         │
                                         └────┬────┘
                                              │
                                              ▼
                                    Patrulla corta entre
                                    posiciones (silenciosa)
```

### 14.3 Técnicas de Percepción Nocturna

#### 14.3.1 Visión Nocturna Natural

> [!tip] **👁️ Optimización de la Visión en Oscuridad**
> 
> El ojo humano tiene dos tipos de receptores:
> 
> - **Conos:** Ven color y detalle, necesitan mucha luz, están en el centro
> - **Bastones:** Ven movimiento y siluetas, funcionan con poca luz, están en la periferia
> 
> **Implicación práctica:** En la noche, NO mires directamente a lo que quieres ver.

  

```
TÉCNICA DE VISIÓN PERIFÉRICA NOCTURNA
═══════════════════════════════════════════════════════════════

    INCORRECTO (instintivo):          CORRECTO (entrenado):
    ─────────────────────────         ────────────────────────
    
         Objeto sospechoso                Objeto sospechoso
                ●                                ●
                ▲                                │
                │                                │
                │ Mirada directa                 │
                │                                │
               👁️                               👁️──────►
           (no ve bien)                  Mirada 15-20° al lado
                                         (detecta movimiento)


    TÉCNICA DE ESCANEO NOCTURNO:
    ────────────────────────────
    
                    3
                    ●
                   ╱ ╲
                  ╱   ╲
                 ╱     ╲
              2 ●       ● 4
                 ╲     ╱
                  ╲   ╱
                   ╲ ╱
                    ● 
                    1
                    
                   👁️
                 (vigía)
    
    Mover la mirada en patrón, NO fijar en un punto.
    Detenerse 5-10 segundos en cada posición.
    Buscar MOVIMIENTO, no formas definidas.
```

> [!example] **Ejercicio de Entrenamiento**
> 
> **Adaptación nocturna:**
> 
> 1. Entrar a cuarto completamente oscuro
> 2. Esperar 20 minutos sin ninguna luz
> 3. Salir a exterior nocturno
> 4. Notar cuánto más puedes ver que al principio
> 
> **Práctica de visión periférica:**
> 
> 1. En noche oscura, colocar objeto a 20m
> 2. Intentar verlo mirando directamente → difícil
> 3. Mirar 20° a la izquierda del objeto → aparece en periferia
> 4. Practicar hasta que sea automático

#### 14.3.2 Uso del Oído

> [!note] **👂 El Oído como Sensor Principal Nocturno**

|Sonido|Distancia Típica de Detección|Significado Probable|
|---|---|---|
|Conversación normal|50-100m|Grupo no intentando ocultarse|
|Susurros|15-30m|Intento de sigilo|
|Pisadas en hojas/ramas|30-80m|Movimiento, número estimable|
|Pisadas en piedra|20-50m|Camino o área rocosa|
|Tos, estornudo|100-200m|Presencia humana|
|Metal contra metal|100-300m|Armas, herramientas|
|Motor (si hay)|1-5 km|Vehículo, muy raro post-colapso|
|Perros ladrando (en secuencia)|500m-2km|Algo moviéndose a través del área|
|Silencio repentino de insectos|Inmediato|Algo perturbó el área cercana|

> [!warning] **Técnica de Escucha Activa**
> 
> 1. **Boca ligeramente abierta** — mejora percepción de baja frecuencia
> 2. **Girar cabeza lentamente** — triangular dirección
> 3. **Cerrar ojos** — elimina distracción visual
> 4. **Cubrirse una oreja** — la otra detecta mejor la dirección
> 5. **Estar completamente inmóvil** — tu propia ropa hace ruido

  

```
TRIANGULACIÓN DE SONIDO
═══════════════════════════════════════════════════════════════

    1. Escuchas sonido                2. Giras cabeza lentamente
                                         hasta que suena "centrado"
         ♪                                      ♪
        ╱                                       │
       ╱                                        │
      ╱                                         │
    👤 ←── Sonido viene                       👤 ←── Sonido al frente
         de la izquierda                            Dirección identificada
         
    2. Si hay dos vigías, ambos apuntan hacia el sonido.
       Donde se cruzan las líneas = ubicación aproximada.
       
              ♪ ←── Fuente del sonido
             ╱╲
            ╱  ╲
           ╱    ╲
          ╱      ╲
        👤        👤
      Vigía A    Vigía B
```

#### 14.3.3 Otros Sentidos

> [!tip] **👃 Olfato y Otros Indicadores**
> 
> |Olor|Alcance|Significado|
> |---|---|---|

| Humo de tabaco | 50-200m (con viento) | Fumador cercano |  
| Humo de fogata | 500m-2km | Campamento |  
| Comida cocinándose | 200-500m | Grupo acampado |  
| Sudor humano fuerte | 10-30m | Persona muy cerca |  
| Gasolina/combustible | 100-500m | Vehículo o generador |  
| Pólvora quemada | 50-200m | Disparo reciente |

### 14.4 Protocolo de Turno Nocturno

> [!example] **📋 Secuencia de Turno Nocturno (3 horas)**


```mermaid
flowchart TB
    subgraph PREPARACION["⏱️ -30 MIN: PREPARACIÓN"]
        P1["Evitar luces brillantes<br/>30 min antes"]
        P2["Comer ligero<br/>(no pesado)"]
        P3["Vaciar vejiga"]
        P4["Vestir capas térmicas"]
        P5["Verificar equipo:<br/>silbato, linterna roja, manta"]
    end
    
    subgraph INICIO["⏱️ 0:00: INICIO TURNO"]
        I1["Relevo silencioso<br/>contraseña"]
        I2["Recibir reporte<br/>del turno anterior"]
        I3["Verificar comunicación<br/>con puesto vecino"]
        I4["5 min adaptación<br/>quietud total"]
    end
    
    subgraph VIGILANCIA["⏱️ 0:05-2:45: VIGILANCIA ACTIVA"]
        V1["Ciclo 45 min:<br/>Posición A"]
        V2["Movimiento silencioso<br/>a Posición B"]
        V3["Ciclo 45 min:<br/>Posición B"]
        V4["Retorno a A<br/>o patrulla corta"]
        V1 --> V2 --> V3 --> V4 --> V1
    end
    
    subgraph CIERRE["⏱️ 2:45-3:00: CIERRE"]
        C1["Preparar relevo"]
        C2["Registrar novedades"]
        C3["Transferencia<br/>contraseña + estado"]
    end
    
    PREPARACION --> INICIO
    INICIO --> VIGILANCIA
    VIGILANCIA --> CIERRE
```

> [!danger] **Reglas Inquebrantables del Turno Nocturno**
> 
> |Regla|Razón|
> |---|---|
> |**NUNCA usar luz blanca**|Destruye visión nocturna por 20+ min, revela posición|
> |**NUNCA turno nocturno solo**|Nadie alerta si te pasa algo, fatiga vence a uno|
> |**NUNCA quedarse dormido "5 minutos"**|No despertarás, comunidad queda ciega|
> |**NUNCA superar 3 horas**|Efectividad cae drásticamente después|
> |**NUNCA cambiar posición sin avisar al compañero**|Puede confundirte con intruso|

### 14.5 Señales Nocturnas

> [!note] **🔦 Comunicación con Luz (Uso Limitado)**

|Señal|Cómo Hacerla|Significado|Cuándo Usar|
|---|---|---|---|
|**1 destello rojo**|Encender-apagar rápido|"Estoy aquí / OK"|Verificación rutinaria|
|**2 destellos rojos**|Dos veces rápido|"Atención / Mira aquí"|Algo detectado|
|**3 destellos rojos**|Tres veces|"Ven aquí"|Necesito apoyo|
|**Luz roja continua 3 seg**|Encender y mantener|"Alerta / Peligro"|Amenaza confirmada|
|**Luz roja movida en círculo**|Girar linterna|"Emergencia"|Crisis|
|**NO respuesta**|Ninguna luz|"Posición comprometida"|Asumir lo peor|

> [!warning] **Por Qué Luz ROJA Únicamente**
> 
> - La luz roja afecta menos a los bastones (visión nocturna)
> - Es menos visible a distancia que luz blanca
> - Preserva mejor tu adaptación nocturna
> 
> **Cómo hacer filtro rojo improvisado:**
> 
> - Tela roja sobre linterna (varias capas)
> - Papel celofán rojo
> - Pintar vidrio con esmalte rojo transparente
> - En emergencia: sangre fresca sobre tela blanca

  

```
CÓDIGO DE SEÑALES CON LINTERNA ROJA
═══════════════════════════════════════════════════════════════

    RUTINARIO:             ATENCIÓN:              VEN AQUÍ:
    1 destello             2 destellos            3 destellos
    
    ●                      ●    ●                 ●   ●   ●
    │                      │    │                 │   │   │
    └── 0.5 seg            └────┘                 └───┴───┘
                           1 seg total            1.5 seg total
    
    
    ALERTA:                EMERGENCIA:
    Continuo 3 seg         Círculo
    
    ●●●●●●●●●●            ●
    │         │            ╲ ╱
    └─────────┘             ○  ←── Girar en círculo
     3 segundos             ╱ ╲
                           ●
```

---

## 15. CONDICIONES ADVERSAS

### 15.1 Operaciones en Neblina

> [!danger] **☁️ La Neblina: Enemigo Invisible**
> 
> La neblina andina puede reducir visibilidad de kilómetros a metros en minutos. Es impredecible, especialmente entre 2,800m y 4,000m.

|Tipo de Neblina|Visibilidad|Duración Típica|Frecuencia en Andes|
|---|---|---|---|
|Neblina ligera|500m - 1km|1-3 horas|Casi diario (mañanas)|
|Neblina moderada|100 - 500m|2-6 horas|3-4 veces/semana|
|Neblina densa|20 - 100m|4-12 horas|1-2 veces/semana|
|Neblina extrema|< 20m|Variable|Ocasional|

> [!warning] **Protocolos de Neblina**

```mermaid
flowchart TD
    A["☁️ NEBLINA<br/>DETECTADA"] --> B{"Visibilidad<br/>estimada"}
    
    B -->|"> 500m"| C["PROTOCOLO VERDE<br/>Operación normal<br/>Mayor atención"]
    
    B -->|"100-500m"| D["PROTOCOLO AMARILLO<br/>Activar puesto bajo<br/>Reducir distancia patrulla"]
    
    B -->|"20-100m"| E["PROTOCOLO NARANJA<br/>Puestos en parejas<br/>Suspender rondas lejanas<br/>Activar escucha"]
    
    B -->|"< 20m"| F["PROTOCOLO ROJO<br/>Evacuar puestos altos<br/>Concentrar en perímetro<br/>Máxima alerta auditiva"]
    
    C --> G["Mantener binoculares listos<br/>para cuando aclare"]
    D --> H["Comunicar a coordinador<br/>Puesto respaldo activado"]
    E --> I["Vigías no se separan<br/>más de 5m entre sí"]
    F --> J["Asumir que pueden<br/>infiltrarse sin ser vistos"]
```

> [!tip] **Técnicas Específicas para Neblina**
> 
> |Técnica|Descripción|
> |---|---|
> |**Puesto bajo de respaldo**|Ubicación a menor altitud donde neblina llega después o menos densa|
> |**Cuerdas guía**|Cuerda entre puesto y punto de referencia, seguir en ceguera total|
> |**Señales sonoras**|Silbato cada 15 min entre puestos para confirmar posición|
> |**Reducción de perímetro**|Mover vigilancia al anillo inmediato|
> |**Escucha aumentada**|Turno silencioso total, oído como sensor principal|

### 15.2 Operaciones Bajo Lluvia

> [!note] **🌧️ Adaptaciones para Lluvia Andina**

La lluvia en los Andes puede ser desde llovizna persistente (páramo) hasta tormentas violentas.

|Problema|Solución|
|---|---|
|**Ruido de lluvia enmascara sonidos**|Posicionar cerca de superficies duras que no hagan ruido|
|**Binoculares empañados/mojados**|Cubrir con plástico, secar frecuentemente|
|**Vigía mojado = hipotermia**|Poncho obligatorio, cambio cada 2 horas|
|**Bitácora mojada**|Escribir con lápiz, cuaderno en bolsa plástica|
|**Senderos resbalosos**|Reducir patrullas, usar bastón|
|**Visibilidad reducida**|Similar a neblina ligera/moderada|

> [!example] **Kit de Lluvia para Puesto**
> 
> - [ ]  Poncho impermeable (2 por turno — cambiar cuando esté saturado)
> - [ ]  Bolsa plástica grande para equipo sensible
> - [ ]  Toalla pequeña para secar óptica
> - [ ]  Lápices extra (la tinta se corre, lápiz no)
> - [ ]  Cuaderno en bolsa zip-lock
> - [ ]  Ropa seca de cambio en el puesto
> - [ ]  Cubierta impermeable para vigía en posición

### 15.3 Operaciones en Tormenta Eléctrica

> [!danger] **⚡ Riesgo Mortal en Altura**
> 
> Los puestos altos en los Andes son vulnerables a rayos. Un rayo puede matar instantáneamente.


```mermaid
flowchart TD
    A["⛈️ TORMENTA<br/>ELÉCTRICA"] --> B{"¿Truenos<br/>escuchados?"}
    
    B -->|"Trueno 30+ seg<br/>después de rayo"| C["Tormenta > 10km<br/>Monitorear"]
    
    B -->|"Trueno 10-30 seg<br/>después de rayo"| D["Tormenta 3-10km<br/>PREPARAR evacuación"]
    
    B -->|"Trueno < 10 seg<br/>después de rayo"| E["Tormenta < 3km<br/>EVACUAR AHORA"]
    
    B -->|"Rayo y trueno<br/>simultáneos"| F["⚠️ RAYO INMINENTE<br/>Posición fetal YA"]
    
    E --> G["Bajar de altura<br/>Alejarse de árboles solos<br/>Alejarse de metal"]
    
    F --> H["Agacharse en posición fetal<br/>Pies juntos<br/>No acostarse<br/>No tocar nada metálico"]
```

> [!warning] **Protocolo de Tormenta Eléctrica**
> 
> 1. **Contar segundos entre rayo y trueno**
>     - Dividir entre 3 = distancia en km
>     - Menos de 10 segundos = PELIGRO INMEDIATO
> 2. **Evacuar puestos altos cuando:**
>     - Tormenta a menos de 5 km (15 segundos)
>     - Pelo se eriza
>     - Metal zumba
> 3. **Posición de seguridad si no puedes evacuar:**
>     - Agacharse en cuclillas
>     - Pies juntos (minimiza paso de corriente)
>     - Cabeza entre rodillas
>     - Manos cubriendo orejas
>     - NO acostarse (más área de contacto)
>     - NO bajo árbol solo (atrae rayos)
>     - NO cerca de agua

### 15.4 Operaciones en Frío Extremo

> [!note] **❄️ Temperaturas Bajo Cero (Páramo, Noche)**

|Temperatura|Riesgo|Tiempo Seguro de Exposición|Medidas|
|---|---|---|---|
|5-10°C|Bajo|4+ horas con ropa adecuada|Ropa de abrigo estándar|
|0-5°C|Moderado|3-4 horas|Capas extra, bebida caliente|
|-5 a 0°C|Alto|2-3 horas máximo|Turnos cortos, verificación activa|
|< -5°C|Muy Alto|1-2 horas máximo|Considerar suspender puesto alto|

> [!danger] **Signos de Hipotermia**
> 
> El vigía con hipotermia NO SE DA CUENTA de que está en peligro.
> 
> |Etapa|Signos|Acción|
> |---|---|---|
> |**Leve**|Temblores, manos torpes, menor alerta|Calentar AHORA, no esperar|
> |**Moderada**|Confusión, temblores violentos, torpeza|Evacuar inmediatamente, calor activo|
> |**Severa**|Temblores cesan, apatía, sueño|EMERGENCIA MÉDICA — puede morir|

> [!tip] **Prevención del Frío**
> 
> |Medida|Cómo|
> |---|---|
> |**Capas**|3 capas: interior que aleje sudor, medio aislante, exterior cortavientos|
> |**Cabeza cubierta**|40% de calor se pierde por cabeza|
> |**Manos y pies**|Guantes, calcetines secos extra|
> |**Movimiento**|Cada 30 min, movimientos discretos de brazos/piernas|
> |**Hidratación**|Beber agua aunque no tengas sed|
> |**Comida**|Snacks calóricos cada hora (frutos secos, panela)|
> |**Sin alcohol**|Sensación de calor pero AUMENTA pérdida real|

---

## 16. CONTRAVIGILANCIA

### 16.1 Concepto Básico

> [!info] **🔍 Qué es Contravigilancia**
> 
> **Contravigilancia** = Detectar si alguien está observando TU sistema de vigilancia.
> 
> Un enemigo inteligente no ataca directamente. Primero:
> 
> 1. Observa tu comunidad desde lejos
> 2. Identifica patrones de patrulla
> 3. Localiza tus puestos de observación
> 4. Encuentra horarios de cambio de turno
> 5. LUEGO planifica ataque evadiendo tu sistema

> [!quote] **Principio del Cazador**  
> _"Si puedes verlo, él puede verte. Si crees que nadie te observa, probablemente ya te vieron."_

### 16.2 Señales de que te Observan

> [!warning] **🚨 Indicadores de Vigilancia Hostil**

|Indicador|Qué Significa|Qué Hacer|
|---|---|---|
|**Mismo individuo visto en múltiples días**|Está mapeando movimientos|Registrar detalladamente, variar patrones|
|**Destellos de luz en colinas lejanas**|Binoculares o telescopio|Asumir observación, reportar ubicación|
|**Extraño que pregunta mucho**|Recolección de inteligencia|Dar información falsa, vigilar a dónde va|
|**Animales huyen de zona específica**|Alguien oculto allí|Investigar a distancia con cautela|
|**Huellas en lugares donde no debería haber tránsito**|Reconocimiento de terreno|Buscar patrones, posible emboscada|
|**Piedras/ramas movidas en senderos**|Alguien estuvo allí|Posible preparación de ruta de ataque|
|**Perros del valle ladran en secuencia inusual**|Alguien moviéndose de noche|Alerta nocturna, investigar mañana|

### 16.3 Medidas de Contravigilancia Pasiva

> [!tip] **🛡️ Acciones que Dificultan que te Observen**


```mermaid
flowchart TB
    subgraph PASIVAS["MEDIDAS PASIVAS (Siempre activas)"]
        P1["Variar horarios<br/>±30-60 min cada día"]
        P2["Rotar rutas<br/>mínimo 3 alternativas"]
        P3["Cambiar dirección<br/>de rondas"]
        P4["Posiciones alternativas<br/>para mismo puesto"]
        P5["Camuflaje efectivo<br/>renovado semanalmente"]
        P6["Disciplina de silencio<br/>y luz"]
        P7["Información compartimentada<br/>(necesidad de saber)"]
    end
```

> [!example] **Tabla de Variación de Patrones**
> 
> |Elemento|Patrón Fijo (MALO)|Patrón Variable (BUENO)|
> |---|---|---|
> |Hora de ronda AM|Siempre 6:00|Entre 5:30 y 7:00|
> |Dirección de ronda|Siempre horario|Alternar sentidos|
> |Ruta|Siempre la misma|3 rutas en rotación|
> |Cambio de turno|Siempre 6:00/12:00/18:00/00:00|±30 min variable|

| Ubicación exacta del vigía | Mismo punto | 3 posiciones en mismo puesto |

### 16.4 Medidas de Contravigilancia Activa

> [!note] **🔎 Acciones para Detectar Observadores**

|Técnica|Descripción|Cuándo Usar|
|---|---|---|
|**Escaneo sistemático**|Barrer con binoculares puntos elevados lejanos|Diario, especialmente al amanecer|
|**Falsa actividad**|Hacer algo llamativo y observar quién reacciona|Si sospechas observación|
|**Ronda fantasma**|Salir como si fueras de ronda, ocultarte y observar|Verificar si alguien sigue rondas|
|**Punto de contraobservación**|Puesto oculto que vigila tus propios puestos|Si hay incidentes sospechosos|
|**Control de extraños**|Seguir discretamente a visitantes cuando se van|Todo visitante desconocido|

  

```
TÉCNICA DE "FALSA ACTIVIDAD"
═══════════════════════════════════════════════════════════════

OBJETIVO: Ver si alguien está observando tus movimientos

1. Preparar puesto de contraobservación oculto (CO)
   con vista a puntos elevados circundantes

2. Hacer actividad llamativa en área abierta:
   - Grupo reunido
   - Fogata grande
   - Mucho movimiento

3. Vigía en CO observa con binoculares:
   - Destellos en colinas (otros binoculares)
   - Movimiento inusual
   - Humo donde no debería haber

4. Si detecta algo:
   - NO REACCIONAR visiblemente
   - Registrar ubicación exacta
   - Continuar actividad normal
   - Evaluar después

         🔭 ← Observador enemigo (si existe)
        ╱
       ╱
      ╱ observando
     ╱
    ▼
    🔥 ← Tu actividad llamativa
    ↑
    │ observando
    │
   👁️ ← Tu contraobservador (CO)
```

### 16.5 Protección de Información

> [!danger] **🔐 Lo que NUNCA Debe Salir de la Comunidad**

|Información Secreta|Por Qué|Quién Puede Saber|
|---|---|---|
|Ubicación exacta de puestos|Permite evasión o ataque|Solo vigías y mando|
|Horarios de cambio de turno|Momento de máxima vulnerabilidad|Solo personal de vigilancia|
|Rutas de ronda|Permite calcular "ventanas"|Solo patrulleros y mando|
|Sistema de señales|Permite falsas alertas o bloqueo|Solo personal de vigilancia|
|Contraseñas|Permite infiltración|Solo quienes las necesitan ese día|
|Cantidad real de defensores|Evaluación de fuerza|Solo el mando|
|Ubicación de reservas/refugio|Ataque directo a vulnerables|Solo mando y cabezas de familia|

> [!warning] **Reglas de Compartimentación**
> 
> 1. **Cada persona sabe SOLO lo que necesita para su función**
> 2. **No hablar de vigilancia con visitantes, NUNCA**
> 3. **Niños NO saben detalles del sistema**
> 4. **Información escrita mínima, destruir cuando obsoleta**
> 5. **Si alguien pregunta mucho, reportar al mando**

> [!tip] **Desinformación Controlada**
> 
> Es legítimo dar información FALSA a potenciales espías:
> 
> |Verdad|Información Falsa a Difundir|
> |---|---|
> |Tenemos 15 defensores|"Somos más de 40 hombres armados"|
> |Puestos en 3 puntos|"Tenemos ojos en todas partes, 24 horas"|

| Rondas 2x por día | "Patrullamos constantemente" |

> | Refugio en cueva norte | "Nuestros escondites son secretos" |
> 
> **La desinformación debe ser creíble pero desalentadora.**

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Visión Nocturna** _(Click para expandir)_
> 
> **Escena:** Diagrama instructivo mostrando la técnica de visión periférica nocturna. Dividido en dos paneles: "Incorrecto" muestra ojo mirando directamente a silueta oscura (rayos rojos bloqueados); "Correcto" muestra ojo mirando al lado con rayos llegando a la periferia. Fondo oscuro nocturno, silueta de persona o animal como objetivo.
> 
> **Estilo:** Diagrama médico/técnico simplificado, corte esquemático del ojo humano, contraste nocturno
> 
> **Elementos clave:**
> 
> - Comparación lado a lado
> - Ojo estilizado mostrando conos (centro) y bastones (periferia)
> - Objeto a detectar como silueta
> - Flechas indicando dirección de la mirada
> - Etiquetas claras
> 
> **  o en imagen:** "VISIÓN NOCTURNA - Técnica Periférica", "INCORRECTO: mirada directa", "CORRECTO: mirada desviada 15-20°"
> 
> **Proporción:** 16:9

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Posición de Rayo** _(Click para expandir)_
> 
> **Escena:** Figura humana en posición de seguridad contra rayos: agachado en cuclillas, pies juntos, manos cubriendo oídos, cabeza entre rodillas. Tormenta eléctrica en fondo con rayos. Señales de "Sí" y "No" mostrando qué hacer y qué evitar.
> 
> **Estilo:** Ilustración de seguridad tipo manual de emergencias, colores de advertencia (amarillo/negro)
> 
> **Elementos clave:**
> 
> - Posición correcta claramente mostrada
> - Iconos de "No hacer": No bajo árbol, No acostado, No tocando metal
> - Tormenta dramática en fondo
> - Instrucciones visuales claras
> 
> **  o en imagen:** "POSICIÓN DE SEGURIDAD - TORMENTA ELÉCTRICA", instrucciones breves
> 
> **Proporción:** 1:1

---
## 17. PROBLEMAS COMUNES Y SOLUCIONES

### 17.1 Problemas de Personal

> [!warning] **👥 Los Problemas Más Frecuentes**

|Problema|Causa Raíz|Solución Inmediata|Solución a Largo Plazo|
|---|---|---|---|
|**Vigía encontrado dormido**|Turnos muy largos, fatiga acumulada|Relevo inmediato, sin castigo público|Reducir turnos a 3h nocturno, 4h diurno|
|**Nadie quiere turno nocturno**|Miedo, frío, incomodidad|Rotar obligatorio, nadie exento|Mejorar refugios, parejas siempre, incentivos|
|**Conflicto entre familias por turnos**|Percepción de injusticia|Reunión abierta, mostrar registros|Sistema transparente, publicar rotaciones|
|**Vigía abandonó puesto**|Emergencia familiar, miedo, irresponsabilidad|Cubrir con reserva, investigar causa|Protocolo de emergencia personal, consecuencias claras|
|**Personal insuficiente**|Enfermedad, deserción, otras tareas|Modo crisis (reducir cobertura)|Entrenar más personas, reserva amplia|
|**Vigía da falsas alarmas**|Nerviosismo, inexperiencia, busca atención|Verificar cada alerta, reentrenar|Entrenamiento en identificación, parejas con veterano|
|**Vigía no da alarmas reales**|Miedo a equivocarse, no quiere "molestar"|Reforzar que alertar es correcto|Cultura de "mejor alarma falsa que silencio fatal"|


```mermaid
flowchart TD
    A["⚠️ VIGÍA<br/>NO SE PRESENTA"] --> B{"¿Motivo<br/>conocido?"}
    
    B -->|"Enfermedad/Emergencia<br/>familiar"| C["Activar reemplazo<br/>de reserva"]
    B -->|"Sin aviso<br/>desconocido"| D["Buscar persona<br/>verificar estado"]
    B -->|"Negativa<br/>a cumplir"| E["Conversación privada<br/>entender razón"]
    
    C --> F["Registrar,<br/>ajustar rotación"]
    D --> G{"¿Encontrado?"}
    E --> H{"¿Razón<br/>válida?"}
    
    G -->|"Sí, tiene<br/>problema"| C
    G -->|"Sí, sin<br/>excusa"| I["Consecuencias<br/>comunitarias"]
    G -->|"No<br/>encontrado"| J["Asumir posible<br/>deserción/captura<br/>ALERTA"]
    
    H -->|"Sí"| K["Buscar solución<br/>adaptación"]
    H -->|"No"| I
```

### 17.2 Problemas de Comunicación

> [!note] **📡 Fallas de Comunicación y Correcciones**

|Problema|Diagnóstico|Solución|
|---|---|---|
|**Señal de espejo no vista**|Receptor no miraba, sol inadecuado, obstrucción|Siempre tener respaldo (mensajero), practicar horarios|
|**Silbato no escuchado**|Viento, distancia, ruido ambiental|Reducir distancia entre puntos, usar cuerno más potente|
|**Mensaje llegó distorsionado**|Mensajero olvidó partes, nerviosismo|Estructura obligatoria, repetir antes de partir|
|**Contraseña olvidada**|Estrés, falta de práctica|Revisión diaria, asociar con algo memorable|
|**Señal malinterpretada**|Código no memorizado, variación no autorizada|Práctica semanal, solo códigos estándar|
|**Alerta no llegó a tiempo**|Cadena rota, punto intermedio falló|Redundancia obligatoria, verificar cadena diario|

> [!tip] **Prueba Semanal del Sistema de Comunicación**
> 
> Cada semana, sin aviso previo:
> 
> 1. Coordinador inicia señal de prueba desde punto más lejano
> 2. Cronometrar cuánto tarda en llegar al centro
> 3. Verificar que mensaje llegó correcto
> 4. Identificar punto más lento o que falló
> 5. Corregir antes de próxima semana

### 17.3 Problemas de Equipamiento

> [!example] **🔧 Fallas de Equipo y Soluciones de Campo**

|Equipo|Problema|Solución Improvisada|
|---|---|---|
|**Binoculares**|Lentes empañados|Escupir en lente, limpiar con tela suave, repetir|
|**Binoculares**|Enfoque trabado|Gotas de aceite vegetal en mecanismo|
|**Silbato**|Perdido|Silbar con dedos (enseñar técnica), gritar código|
|**Espejo**|Roto|Cualquier superficie reflectante: lata, vidrio, CD|
|**Linterna**|Sin baterías|Antorcha pequeña, brasas en contenedor|
|**Cuaderno**|Mojado|Dejar secar, escribir en márgenes, hojas de repuesto|
|**Cuerda**|Rota|Fibras vegetales trenzadas, tiras de tela|
|**Poncho**|Desgarrado|Reparar con espinas como agujas, fibra como hilo|

---

## 18. CASOS PRÁCTICOS

### 18.1 Caso 1: Grupo de Desplazados

> [!example] **📋 Escenario: Familia Buscando Refugio**

  

```
SITUACIÓN:
══════════════════════════════════════════════════════════════

FECHA: Día 45 post-colapso
HORA: 10:30 AM
CLIMA: Despejado

REPORTE DEL PUESTO NORTE:
"Veo grupo de aproximadamente 12 personas en el camino de Ambato.
Incluye mujeres, niños, y ancianos. Cargan bultos grandes, caminan 
lento. Un hombre adelante, otro atrás. No veo armas evidentes.
Se detienen frecuentemente a descansar. Dirección hacia nosotros.
Distancia actual: 3 km. Tiempo estimado de llegada: 2 horas."
```

> [!tip] **Análisis del Caso**

|Factor|Observación|Interpretación|
|---|---|---|
|Composición|Mujeres, niños, ancianos|Probablemente desplazados, no grupo hostil|
|Comportamiento|Lento, descansos frecuentes|Exhaustos, no tácticos|
|Formación|Hombre adelante y atrás|Protegiendo grupo, no ofensivo|
|Carga|Bultos grandes|Posesiones, no equipo de combate|
|Armas|No visibles|Menor riesgo, pero no descartable|

> [!note] **Respuesta Recomendada**


```mermaid
flowchart TD
    A["Grupo detectado<br/>3 km, 12 personas"] --> B["NIVEL: 🟡 AMARILLO<br/>Precaución"]
    
    B --> C["Mantener observación<br/>continua"]
    C --> D["Enviar mensajero<br/>a Coordinador"]
    D --> E["Preparar punto<br/>de intercepción"]
    E --> F["Equipo de contacto<br/>(3-4 personas)"]
    
    F --> G{"Punto de<br/>intercepción<br/>(500m)"}
    
    G --> H["Contacto verbal<br/>a distancia segura"]
    H --> I{"¿Intenciones?"}
    
    I -->|"Solo paso"| J["Indicar ruta<br/>que evite núcleo"]
    I -->|"Buscan refugio"| K["Evaluar si aceptar<br/>(decisión del Consejo)"]
    I -->|"Actitud hostil"| L["Retirada ordenada<br/>Elevar a NARANJA"]
```

**Lecciones del Caso:**

- No todo grupo es amenaza
- Interceptar ANTES de que lleguen al núcleo
- Decisión de aceptar refugiados es del Consejo, no del vigía
- Siempre tener ruta alternativa que evite el centro

---

### 18.2 Caso 2: Explorador Solitario Sospechoso

> [!example] **📋 Escenario: Posible Reconocimiento**

  

```
SITUACIÓN:
══════════════════════════════════════════════════════════════

FECHA: Día 60 post-colapso
HORA: 15:45 PM (tarde)
CLIMA: Parcialmente nublado

REPORTE DE RONDA PERIMETRAL:
"Encontré huellas frescas en el sendero de la quebrada Honda.
Una persona, botas, no sandalias. Camino errático, no directo.
Se detuvo en tres puntos con vista a nuestra comunidad.
Huellas tienen máximo 4-6 horas. No vi a la persona.
Dejé las huellas sin tocar para que otros verifiquen."

REPORTE DEL PUESTO ESTE (mismo día, 08:00 AM):
"Vi persona solitaria en cresta este, parecía observar con 
binoculares hacia nosotros. Cuando intenté enfocar mejor,
ya no estaba. Duración de avistamiento: 30 segundos."
```

> [!danger] **Análisis del Caso**

|Factor|Observación|Interpretación|
|---|---|---|
|Tipo de calzado|Botas (no local)|Posiblemente foráneo, preparado|
|Patrón de movimiento|Errático, no directo|Reconocimiento, no tránsito|
|Puntos de detención|Con vista a comunidad|Mapeando, tomando notas mentales|
|Binoculares|Observación a distancia|Inteligencia táctica|
|Desaparición rápida|Evasión al ser detectado|Sabe que lo vieron, entrenado|

> [!warning] **Respuesta Recomendada**


```mermaid
flowchart TD
    A["Indicios de<br/>reconocimiento"] --> B["NIVEL: 🟠 NARANJA<br/>Alerta"]
    
    B --> C["Reunión inmediata<br/>de Coordinador + Líderes"]
    
    C --> D["Acciones Inmediatas"]
    D --> D1["Variar TODOS<br/>los patrones"]
    D --> D2["Doblar vigilancia<br/>próximas 72 horas"]
    D --> D3["Activar contravigilancia<br/>en puntos donde fue visto"]
    D --> D4["Preparar refugio<br/>para vulnerables"]
    
    C --> E["Acciones de Investigación"]
    E --> E1["Seguir huellas<br/>(equipo de 3)"]
    E --> E2["Buscar campamento<br/>en dirección de escape"]
    E --> E3["Preguntar a vecinos<br/>si vieron extraños"]
    
    E1 --> F{"¿Qué encuentran?"}
    
    F -->|"Campamento<br/>abandonado"| G["Evidencia de grupo<br/>ELEVAR A ROJO"]
    F -->|"Huellas hacia<br/>otra comunidad"| H["Alertar a vecinos<br/>mantener NARANJA"]
    F -->|"Nada<br/>encontrado"| I["Mantener NARANJA<br/>7 días, luego reevaluar"]
```

**Lecciones del Caso:**

- Un explorador solitario puede preceder un ataque grupal
- Correlacionar reportes de diferentes puestos
- Variar patrones inmediatamente al detectar observación
- Mantener alerta elevada por varios días

---

### 18.3 Caso 3: Incursión Nocturna Fallida

> [!example] **📋 Escenario: Intento de Infiltración**

  

```
SITUACIÓN:
══════════════════════════════════════════════════════════════

FECHA: Día 90 post-colapso
HORA: 02:30 AM
CLIMA: Noche sin luna, parcialmente nublado

REPORTE DEL PUESTO NORTE (turno nocturno):
"Mi compañero y yo escuchamos piedras moverse en la ladera 
norte, aproximadamente 100-150m. Silencio total, luego más 
movimiento. Usamos protocolo de escucha, identificamos al 
menos 3 fuentes de sonido separadas, moviéndose hacia abajo.
No activamos linterna. Enviamos señal sonora de ALERTA 
(3 silbatazos) hacia puesto de enlace.

Después de la señal, escuchamos movimiento rápido ALEJÁNDOSE.
Los sonidos cesaron en dirección noreste. No pudimos ver nada.
No hubo confrontación."

REPORTE DEL PUESTO ESTE (02:35 AM):
"Escuché la señal del Norte. Aumenté escucha. Aproximadamente
10 minutos después, escuché algo moviéndose rápido por la 
quebrada hacia el este. Mínimo 2-3 personas. No pude ver nada."
```

> [!success] **Análisis del Caso - ÉXITO DEFENSIVO**

|Factor|Observación|Interpretación|
|---|---|---|
|Hora|02:30 AM, sin luna|Elegida para máxima oscuridad|
|Número|Mínimo 3, posiblemente más|Grupo pequeño de infiltración|
|Dirección|Ladera norte (menos vigilada percibida)|Eligieron punto que creían débil|
|Reacción a señal|Retirarse inmediatamente|Abortar misión, no confrontar|
|Ruta de escape|Conocida (hacia noreste)|Tenían plan de extracción|

> [!tip] **Lo que se Hizo Bien**

|Acción|Por qué fue correcta|
|---|---|
|**Turno en parejas**|Dos pares de oídos, confirmación mutua|
|**No usar linterna**|No reveló posición del puesto|
|**Protocolo de escucha**|Identificó número y posiciones|
|**Señal sonora inmediata**|Alertó sistema, asustó intrusos|
|**No perseguir**|Evitó emboscada, mantuvo defensa|
|**Registro detallado**|Información para análisis posterior|

> [!danger] **Respuesta Post-Incidente**


```mermaid
flowchart TD
    A["Intento de infiltración<br/>detectado y repelido"] --> B["NIVEL: 🔴 ROJO<br/>Emergencia"]
    
    B --> C["Acciones Inmediatas<br/>(resto de la noche)"]
    C --> C1["Todos los puestos<br/>en alerta máxima"]
    C --> C2["Despertar grupo<br/>de respuesta"]
    C --> C3["Refugiar vulnerables"]
    C --> C4["NO dormir nadie<br/>hasta amanecer"]
    
    B --> D["Acciones al Amanecer"]
    D --> D1["Inspección de<br/>ladera norte"]
    D --> D2["Buscar evidencia:<br/>huellas, objetos"]
    D --> D3["Seguir rastro<br/>(equipo armado de 5+)"]
    D --> D4["Inspeccionar perímetro<br/>completo"]
    
    D1 --> E["Evaluación"]
    E --> E1["¿Cuántos eran?"]
    E --> E2["¿Qué llevaban?"]
    E --> E3["¿De dónde vinieron?"]
    E --> E4["¿Hacia dónde fueron?"]
    
    E --> F["Decisiones Estratégicas"]
    F --> F1["Reforzar ladera norte<br/>(punto débil identificado)"]
    F --> F2["Considerar puesto<br/>adicional o trampa"]
    F --> F3["Alertar comunidades<br/>vecinas"]
    F --> F4["Mantener NARANJA<br/>mínimo 14 días"]
```

**Lecciones del Caso:**

- El sistema funcionó: detectó y disuadió sin confrontación
- Punto "débil" necesita refuerzo
- Intrusos probablemente volverán con mejor plan
- Éxito parcial de ellos: confirmaron que hay vigilancia
- Prepararse para segundo intento más sofisticado

---

## 19. MÉTRICAS DE ÉXITO

### 19.1 Indicadores de Sistema Efectivo

> [!success] **📊 Cómo Saber si tu Sistema Funciona**

|Métrica|Objetivo Mínimo|Objetivo Óptimo|Cómo Medir|
|---|---|---|---|
|**Cobertura temporal**|18 horas/día|24 horas/día|Horas con al menos 1 puesto activo|
|**Cobertura espacial**|70% accesos vigilados|95%+ accesos vigilados|Mapeo de campos visuales|
|**Tiempo de alerta**|10 minutos|25-45 minutos|Desde detección hasta respuesta lista|
|**Tasa de turnos cumplidos**|85%|98%+|Turnos cubiertos vs. programados|
|**Falsas alarmas**|<5 por semana|<1 por semana|Alertas que no eran amenazas reales|
|**Alertas perdidas**|0|0|Intrusos que entraron sin detección|
|**Comunicación exitosa**|80% primera vez|95%+ primera vez|Mensajes que llegan correctos|
|**Estado de equipo**|70% operativo|95%+ operativo|Inspección semanal|
|**Moral del personal**|"Aceptable"|"Comprometido"|Observación, conversaciones|

### 19.2 Evaluación Semanal

> [!example] **📋 Checklist de Evaluación Semanal**

  

```
EVALUACIÓN SEMANAL DEL SISTEMA DE VIGILANCIA
══════════════════════════════════════════════════════════════

SEMANA: ____________     EVALUADOR: ________________

COBERTURA                                         SÍ / NO / PARCIAL
─────────────────────────────────────────────────────────────
[ ] Todos los turnos fueron cubiertos             ___ / ___ / ___
[ ] Ningún puesto quedó sin vigía más de 30 min   ___ / ___ / ___
[ ] Rondas completadas según programación         ___ / ___ / ___
[ ] Puestos de respaldo listos cuando necesario   ___ / ___ / ___

COMUNICACIÓN
─────────────────────────────────────────────────────────────
[ ] Prueba de señal visual exitosa               ___ / ___ / ___
[ ] Prueba de señal sonora exitosa               ___ / ___ / ___
[ ] Todos conocen contraseña actual              ___ / ___ / ___
[ ] Cadena de mando funcionó en simulacro        ___ / ___ / ___

EQUIPAMIENTO
─────────────────────────────────────────────────────────────
[ ] Binoculares en buen estado                   ___ / ___ / ___
[ ] Silbatos disponibles en cada puesto          ___ / ___ / ___
[ ] Espejos de señales operativos                ___ / ___ / ___
[ ] Cuadernos de bitácora actualizados           ___ / ___ / ___
[ ] Suministros de emergencia completos          ___ / ___ / ___

PERSONAL
─────────────────────────────────────────────────────────────
[ ] Ningún vigía reportó agotamiento extremo     ___ / ___ / ___
[ ] Rotación percibida como justa                ___ / ___ / ___
[ ] Entrenamiento de nuevos miembros avanzando   ___ / ___ / ___
[ ] Conflictos resueltos                         ___ / ___ / ___

INCIDENTES DE LA SEMANA
─────────────────────────────────────────────────────────────
Número de alertas activadas: _____
Alertas reales: _____     Falsas alarmas: _____
Incidentes de infiltración: _____
Problemas de personal: _____

MEJORAS NECESARIAS PARA PRÓXIMA SEMANA:
─────────────────────────────────────────────────────────────
1. _______________________________________________
2. _______________________________________________
3. _______________________________________________

FIRMA COORDINADOR: _________________  FECHA: ___________
```

### 19.3 Indicadores de Alarma

> [!danger] **🚨 Señales de que el Sistema está Fallando**

|Señal de Alarma|Significa|Acción Urgente|
|---|---|---|
|**Turnos sin cubrir frecuentes**|Personal agotado o desmoralizado|Reducir cobertura, dar descanso, reclutar|
|**Vigías dormidos repetidamente**|Turnos muy largos, sin rotación|Reestructurar turnos, agregar personal|
|**Muchas falsas alarmas**|Mala identificación, nerviosismo|Reentrenar, emparejar con veteranos|
|**Intrusos detectados "de casualidad"**|Puntos ciegos en el sistema|Revisar campos visuales, agregar puesto|
|**Información llega distorsionada**|Protocolo no seguido, estrés|Reforzar estructura de mensaje, practicar|
|**Conflictos abiertos por turnos**|Sistema percibido como injusto|Transparencia total, rotación visible|
|**Personal clave enfermo/quemado**|Sobre-dependencia en pocos|Entrenar reemplazos, distribuir carga|
|**Equipo dañado sin reemplazo**|Logística descuidada|Inventario semanal, reparación prioritaria|

---

# PARTE 7: ANEXOS

---

## 20. PRINCIPIOS TRANSMISIBLES ORALMENTE

> [!quote] **📜 Sabiduría del Sistema Cassandra**
> 
> Estos principios deben memorizarse y enseñarse de boca en boca, para que el conocimiento sobreviva incluso si se pierde la documentación.

### Los 7 Mandamientos del Vigía

> [!tip] **Memorizar y Recitar**

  

```
1. "VEO, NO SOY VISTO"
   Mi trabajo es observar. Si me descubren, fracasé.

2. "OJOS ABIERTOS, BOCA CERRADA"
   Registro todo, hablo solo lo necesario.

3. "LA DUDA SE REPORTA"
   Mejor alarma falsa que silencio fatal.

4. "NUNCA SOLO EN LA NOCHE"
   En la oscuridad, la pareja es mi otro ojo.

5. "EL PUESTO VALE MENOS QUE MI VIDA"
   Si debo huir, huyo. Puedo vigilar mañana si estoy vivo.

6. "LA INFORMACIÓN ES MI ARMA"
   No disparo balas, disparo alertas que salvan vidas.

7. "MI COMUNIDAD DUERME PORQUE YO VELO"
   Este sacrificio tiene propósito sagrado.
```

### Los 3 Pilares de la Ronda

  

```
"CAMINO, VEO, ESCUCHO"

CAMINO: Sin patrón, sin ruido, sin prisa.
VEO: Todo el horizonte, todo el suelo, todo el cielo.
ESCUCHO: El silencio dice más que el ruido.
```

### La Cadena de Alerta

  

```
"OJO → VOZ → OÍDO → MANO"

El OJO del vigía ve la amenaza.
La VOZ del vigía da la señal.
El OÍDO del pueblo recibe la alerta.
La MANO del pueblo actúa la respuesta.

Si un eslabón falla, todos caen.
```

### Regla de Supervivencia del Vigía

  

```
"FRÍO, SUEÑO, HAMBRE: MIS TRES ENEMIGOS"

El frío me mata antes que ningún intruso.
El sueño me ciega mejor que ninguna neblina.
El hambre me debilita más que ningún camino.

Contra estos tres lucho cada turno.
Y contra estos tres GANO cada turno.
```

---

## 21. TABLAS DE REFERENCIA

### 21.1 Conversión de Tiempo-Distancia

> [!note] **📐 Tabla Rápida de Estimación**

|Tiempo Sonido (trueno, disparo)|Distancia Aproximada|
|---|---|
|1 segundo|340 metros|
|3 segundos|1 kilómetro|
|5 segundos|1.7 kilómetros|
|10 segundos|3.4 kilómetros|
|15 segundos|5 kilómetros|
|30 segundos|10 kilómetros|

### 21.2 Tiempos de Desplazamiento a Pie

|Terreno|Ritmo Lento|Ritmo Normal|Ritmo Rápido|
|---|---|---|---|
|Camino plano|4 km/h|5 km/h|6 km/h|
|Sendero irregular|3 km/h|4 km/h|5 km/h|
|Campo abierto|2.5 km/h|3 km/h|4 km/h|
|Bosque denso|1.5 km/h|2 km/h|2.5 km/h|
|Pendiente fuerte|1 km/h|1.5 km/h|2 km/h|

> [!tip] **Regla práctica:** Una persona caminando normalmente avanza 1 km cada 12-15 minutos en camino plano.

### 21.3 Capacidad Visual por Condiciones

|Condición|Visibilidad Sin Óptica|Visibilidad Con Binoculares 7x|
|---|---|---|
|Día despejado|5-10 km (persona visible)|10-15+ km (detalle visible)|
|Día nublado|3-5 km|5-10 km|
|Neblina ligera|500m - 1 km|1-2 km|
|Neblina moderada|100-500m|200-800m|
|Neblina densa|20-100m|50-200m|
|Lluvia moderada|500m - 1 km|1-2 km|
|Lluvia fuerte|100-300m|200-500m|
|Noche con luna llena|50-200m (siluetas)|100-400m|
|Noche sin luna|20-50m (siluetas)|50-100m|

### 21.4 Resumen de Señales

|Nivel|Color|Espejo|Silbato|Bandera|Humo|
|---|---|---|---|---|---|
|**Normal**|⚪ Blanco|—|—|—|—|
|**Observación**|🟢 Verde|1 destello largo|1 largo|Onda lenta|1 columna|
|**Precaución**|🟡 Amarillo|2 destellos|2 largos|Onda rápida|—|
|**Alerta**|🟠 Naranja|3 destellos|3 rápidos|Vertical|2 columnas|
|**Emergencia**|🔴 Rojo|Continuo|Continuo|Círculos|3 columnas|
|**Crítico**|⚫ Negro|— (huir)|Fuerte posible|Tirar, huir|Humo negro|

---

## 22. CHECKLISTS OPERATIVOS

### 22.1 Checklist de Inicio de Turno

> [!example] **✅ Al Llegar al Puesto**


```
[ ] Contraseña intercambiada correctamente
[ ] Reporte del turno anterior recibido
[ ] Binoculares verificados y limpios
[ ] Silbato presente y probado (silenciosamente)
[ ] Espejo de señales en posición
[ ] Cuaderno y lápiz listos
[ ] Agua suficiente para el turno
[ ] Ropa adecuada para clima previsto
[ ] Compañero de turno identificado (si aplica)
[ ] Ruta de escape revisada mentalmente
[ ] Comunicación con puesto vecino verificada
[ ] Hora de fin de turno confirmada
```

### 22.2 Checklist de Fin de Turno

> [!example] **✅ Al Entregar el Puesto**

  

```
[ ] Novedades registradas en bitácora
[ ] Reporte verbal preparado para relevo
[ ] Equipo contado y en su lugar
[ ] Contraseña intercambiada con relevo
[ ] Reporte entregado completamente
[ ] Relevo confirmó entender situación
[ ] Hora de entrega registrada
[ ] Nada personal olvidado en el puesto
```

### 22.3 Checklist Diario del Coordinador

> [!example] **✅ Verificación Diaria del Sistema**

  

```
MAÑANA:
[ ] Todos los turnos nocturnos se completaron
[ ] Reportes nocturnos revisados
[ ] Turnos del día confirmados con personal
[ ] Contraseña del día distribuida
[ ] Clima evaluado, adaptaciones si necesario
[ ] Equipo crítico verificado

TARDE:
[ ] Estado de puestos diurnos verificado
[ ] Comunicación con todos los puntos probada
[ ] Relevos de tarde confirmados
[ ] Suministros para noche preparados

NOCHE:
[ ] Turnos nocturnos iniciados
[ ] Verificación de parejas en cada puesto
[ ] Rondas programadas confirmadas
[ ] Punto de respuesta de emergencia listo
```

---

## 23. GLOSARIO

> [!info] **📖 Términos Utilizados en este Protocolo**

|Término|Definición|
|---|---|
|**Anillo**|Zona concéntrica de vigilancia alrededor del núcleo comunitario|
|**Bitácora**|Cuaderno de registro de observaciones en cada puesto|
|**Campo visual**|Área que un vigía puede observar desde su posición|
|**Contravigilancia**|Técnicas para detectar si la comunidad está siendo observada|
|**Enlace**|Puesto o ronda que conecta otros puestos o transmite mensajes|
|**Heliógrafo**|Sistema de señales usando reflejos de sol en espejo|
|**Infiltración**|Entrada no autorizada al territorio, especialmente sigilosa|
|**Modo Crisis**|Operación con recursos mínimos por escasez de personal|
|**Núcleo**|Centro de la comunidad, donde viven las personas|
|**Perímetro**|Límite exterior del territorio a vigilar|
|**Puesto de Observación (PO)**|Ubicación fija para vigilancia continua|
|**Punto ciego**|Área no visible desde ningún puesto de observación|
|**Punto de verificación**|Lugar específico en ruta de ronda donde revisar señales de intrusos|
|**Redundancia**|Tener más de un método/puesto cubriendo lo mismo|
|**Relevo**|Cambio de personal en un turno|
|**Ronda**|Patrulla móvil que recorre rutas definidas|
|**Santo y seña**|Sistema de pregunta-respuesta para verificar identidad|
|**Sector**|División del territorio asignada a un puesto específico|
|**Señal**|Comunicación codificada (visual, sonora, etc.)|
|**Triangulación**|Determinar ubicación usando observaciones desde 2+ puntos|
|**Turno**|Período de tiempo asignado a un vigía|
|**Vigía**|Persona realizando observación en puesto fijo|
|**Zona de aproximación**|Área entre el perímetro exterior y el inmediato|


---

> [!success] **✅ PROTOCOLO COMPLETO**
> 
> Este documento cubre el establecimiento y operación completa de un sistema de vigilancia territorial comunitaria post-colapso, incluyendo:
> 
> - ✅ Fundamentos y principios
> - ✅ Selección y construcción de puestos
> - ✅ Equipamiento y bitácoras
> - ✅ Diseño de rutas de ronda
> - ✅ Protocolos de patrullaje
> - ✅ Rotación sostenible de personal
> - ✅ Sistema completo de comunicación y señales
> - ✅ Cadena de mando y respuesta
> - ✅ Operaciones nocturnas
> - ✅ Condiciones climáticas adversas
> - ✅ Contravigilancia
> - ✅ Troubleshooting
> - ✅ Casos prácticos
> - ✅ Métricas de éxito
> - ✅ Material de referencia y memorización

---

> [!quote] **Palabras Finales del Taita Manuel**
> 
> _"Vigilar es amar. Quien vela por su comunidad mientras otros duermen, ese es el verdadero guardián. No es el que tiene el arma más grande ni la voz más fuerte. Es el que tiene los ojos más atentos y el corazón más firme._
> 
> _Mis nietos me preguntan: '¿Abuelo, no te cansabas de mirar la nada?' Y yo les digo: 'No miraba la nada, mijo. Miraba todo lo que ustedes podían perder si yo cerraba los ojos.'_
> 
> _Eso es ser vigía. Eso es lo que ahora les toca a ustedes."_

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Portada del Protocolo** _(Click para expandir)_
> 
> **Escena:** Vigía andino de espaldas, sentado en puesto de observación rústico en ladera de montaña, mirando hacia valle amplio al amanecer. Silueta recortada contra cielo dorado. Binoculares en mano. Poncho de colores tradicionales. Comunidad pequeña visible en el valle distante. Sensación de soledad protectora, sacrificio silencioso.
> 
> **Estilo:** Ilustración estilizada, colores cálidos de amanecer andino, silueta dramática, estilo semi-realista con toques artísticos
> 
> **Elementos clave:**
> 
> - Vigía como figura central heroica pero humilde
> - Paisaje andino reconocible
> - Amanecer/atardecer (colores dorados)
> - Comunidad protegida visible a lo lejos
> - Sensación de vigilancia y propósito
> 
> **  o en imagen:** Ninguno (imagen de portada)
> 
> **Proporción:** 16:9

---

> [!abstract]- 🖼️ **PROMPT DE IMAGEN SUGERIDO - Diagrama del Sistema Completo** _(Click para expandir)_
> 
> **Escena:** Mapa táctico estilizado mostrando una comunidad andina con el sistema completo de vigilancia implementado. Vista aérea/isométrica. Tres anillos de colores concéntricos, puestos de observación marcados con iconos, rutas de patrulla en líneas punteadas, flechas de comunicación entre puntos, leyenda completa.
> 
> **Estilo:** Infografía/mapa táctico tipo manual militar, colores claros y legibles, topografía simplificada pero reconocible
> 
> **Elementos clave:**
> 
> - Tres anillos claramente definidos (exterior/aproximación/inmediato)
> - 4-5 puestos de observación marcados
> - Rutas de patrulla conectando puntos
> - Flechas de comunicación/señales
> - Centro comunitario/núcleo visible
> - Leyenda explicativa
> - Puntos cardinales
> 
> **  o en imagen:** "SISTEMA CASSANDRA - VIGILANCIA COMUNITARIA", leyenda con símbolos, etiquetas de anillos y puestos
> 
> **Proporción:** 1:1 (cuadrado, para referencia fácil)

---

**═══════════════════════════════════════════════════════════════**

## 📚 CONEXIONES DEL DOCUMENTO

**⬆️ PROTOCOLO PADRE:**

- [[PC-7.0]] — Protocolo Central de Seguridad Comunitaria

**↔️ NOTAS HERMANAS:**

- [[NPE-7.2]] — Defensas Pasivas y Barreras
- [[NPE-7.3]] — Respuesta a Amenazas y Confrontaciones

**⬇️ PRERREQUISITOS:**

- [[PC-6.0]] — Organización Comunitaria y Estructura de Mando

**═══════════════════════════════════════════════════════════════**

---

> [!note] **📝 Nota del Autor**
> 
> Este protocolo fue diseñado para comunidades andinas sin acceso a tecnología moderna, pero los principios son universales y adaptables a cualquier entorno geográfico similar. La clave del éxito no está en el equipo sofisticado, sino en la disciplina, el entrenamiento constante, y el compromiso de la comunidad con su propia seguridad.
> 
> Los ojos humanos, bien entrenados y bien organizados, siguen siendo el sistema de vigilancia más adaptable y confiable que existe.

---

**FIN DEL DOCUMENTO NPE-7.1**