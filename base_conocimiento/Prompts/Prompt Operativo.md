## **PROMPT PARA SISTEMA UNIFICADO PC-2.4**

```
Crea un sistema único HTML que integre:

1. SIMULADOR PC-2.4 (Tabs existentes):
   - Calculadora de necesidades
   - Comparación de métodos
   - Calendario
   - Escenarios de crisis

2. SISTEMA DE REGISTRO (Tabs nuevos):
   - Dashboard con KPIs en tiempo real
   - Registro diario editable
   - Análisis avanzado
   - Plantillas descargables
   - Fórmulas documentadas
   - Exportación multi-formato

3. SINCRONIZACIÓN BIDIRECCIONAL:
   - El SIMULADOR puede usar datos "teóricos" (entrada manual)
   - O cambiar a modo "REAL" alimentado por registros históricos
   - Botón toggle: "Usar Datos Simulados" ↔ "Usar Datos Reales"
   - Cuando usa datos reales, los campos del simulador se autocompletarán
     con promedios de los registros
   - Indicador visual del modo activo (simulado vs real)

4. ARQUITECTURA:
   - Un solo archivo HTML con JavaScript vanilla
   - localStorage compartido entre componentes
   - Namespace de datos: 
     * "simulador_" para datos de simulación
     * "registros_" para datos reales
     * "sync_" para configuración de sincronización
   - Sin conflictos: cada sistema puede funcionar independientemente

5. INTERFAZ:
   - Tabs horizontales principales:
     [🎯 Simulador] [📊 Registros] [🔗 Sincronización]
   - Dentro de Simulador: sus 4 sub-tabs originales
   - Dentro de Registros: sus 6 sub-tabs originales
   - Tab Sincronización: panel de control bidireccional

6. FLUJO DE SINCRONIZACIÓN:
   
   Modo A - SOLO SIMULACIÓN (por defecto):
   - Usuario ingresa datos manualmente
   - Cálculos teóricos
   - No requiere registros históricos
   
   Modo B - SIMULACIÓN + DATOS REALES:
   - Click en "Usar Datos Reales"
   - Sistema lee registros históricos
   - Autocompleta campos del simulador con promedios reales:
     * Consumo promedio de agua → calculado de registros
     * Método de riego → el más usado en registros
     * Número de plantas → deducido de registros
   - Simulador proyecta usando base real
   
   Modo C - SOLO REGISTROS:
   - Funcionamiento independiente
   - No requiere simulador activo
   - Genera sus propios KPIs

7. FUNCIONALIDADES CLAVE:

   En tab "🔗 Sincronización":
   - Selector de modo visual:
     [○ Modo Simulación] [○ Modo Real] [○ Modo Híbrido]
   - Mapeo de datos claro:
     "Agua disponible (simulador)" ← "Consumo promedio (registros)"
   - Botón "Actualizar Simulador con Datos Reales"
   - Botón "Comparar: Simulado vs Real"
   - Gráfico comparativo: Proyección vs Realidad

8. SEGURIDAD:
   - Validación de datos antes de sincronizar
   - Si registros < 7 días, advertir "datos insuficientes"
   - Botón "Resetear" para cada sistema independientemente
   - Confirmaciones antes de sobrescribir

9. EXPORTACIÓN:
   - Exportar ambos sistemas juntos (JSON completo)
   - O exportar cada uno por separado
   - Formato unificado para backup completo

10. DISEÑO:
    - Mantener estilos coherentes entre ambos sistemas
    - Indicador visual claro del modo activo
    - Colores: 
      * Verde para "Modo Real" (datos históricos)
      * Azul para "Modo Simulación" (datos teóricos)
      * Púrpura para "Modo Híbrido"

REQUISITOS TÉCNICOS:
- Un solo archivo HTML
- Sin dependencias externas
- Funciona 100% offline
- localStorage como base de datos
- JavaScript vanilla (sin frameworks)
- Responsive design
- Código comentado en secciones claras

PRIORIDADES:
1. Que cada sistema funcione independientemente
2. Que la sincronización sea opcional y clara
3. Que no haya conflictos de datos
4. Que sea fácil entender qué modo está activo
5. Que el usuario pueda elegir qué sistema usar

CASOS DE USO:
- Usuario nuevo: Usa solo simulador (datos teóricos)
- Usuario con experiencia: Usa registros + simulador alimentado por datos reales
- Usuario avanzado: Compara proyecciones vs realidad
- Emergencia: Usa plantillas en papel, luego transcribe a registros

¿Puedes crear este sistema unificado manteniendo toda la funcionalidad actual de ambos, sin que uno interfiera con el otro, pero permitiendo sincronización bidireccional opcional?
```

---
## ESTRUCTURA 2: NPE (NOTA DE PROCEDIMIENTO ESPECÍFICO)

> [!info] 📋 DESCRIPCIÓN
> Las NPE son documentos **enfocados en UN procedimiento concreto**, no en un sistema completo. Son "recetas" o "instructivos" que se pueden seguir paso a paso para una tarea específica.

```yaml
---
# ═══════════════════════════════════════════════════════════════
# YAML FRONTMATTER - NOTA DE PROCEDIMIENTO ESPECÍFICO
# ═══════════════════════════════════════════════════════════════

id: NPE-[CAPÍTULO].[PROTOCOLO].[NÚMERO]
titulo: "[VERBO EN INFINITIVO] + [OBJETO] + [CONTEXTO OPCIONAL]"
# Ejemplos: "Despellejar un Conejo", "Suturar una Herida Lineal", 
#           "Preparar Cuajo Natural desde Estómago"

tipo: Nota de Procedimiento Específico
subtitulo: "[Frase evocadora opcional]"
version: 3.0-Piedra_Rosetta
estado: [Borrador | Validado | Crítico]
prioridad: [CRÍTICA | ALTA | MEDIA | BAJA]

# Tiempo estimado de ejecución
tiempo_estimado: "[X minutos/horas]"
dificultad: [Básica | Intermedia | Avanzada | Experto]

# Clasificación de riesgo
nivel_riesgo: [Bajo | Medio | Alto | Crítico]

tags:
  - procedimiento-especifico
  - piedra-rosetta
  - [CATEGORÍA]
  - [SUBCATEGORÍA]
  - [ACCIÓN-PRINCIPAL]  # ej: corte, fermentacion, construccion

alias:
  - "[Nombre alternativo del procedimiento]"

fecha_creacion: YYYY-MM-DD
fecha_modificacion: YYYY-MM-DD

# Conexión jerárquica
protocolo_padre: "[[PC-X.X PROTOCOLO QUE CONTIENE ESTE PROCEDIMIENTO]]"

conexiones:
  - "[[NTA-X.X.X CONCEPTO NECESARIO]]"
  - "[[NPE-X.X.X PROCEDIMIENTO PREVIO]]"
  - "[[NPE-X.X.X PROCEDIMIENTO SIGUIENTE]]"

requisitos_previos:
  - "[[NPE-X.X.X Procedimiento que debe completarse antes]]"
  - "[Habilidad o conocimiento necesario]"

bibliografia:
  - "Fuente específica para este procedimiento"
---
````

---

> [!note]- # 🔧 NPE-[X.X.X]: [TÍTULO DEL PROCEDIMIENTO]
> > [!quote] 📜 VOZ DEL PRACTICANTE
> > *"[Cita breve, práctica, enfocada en la acción. Sabiduría de quien ha hecho esto mil veces.]"*

> [!note]- ## 📌 RESUMEN RÁPIDO
> > [!info] ⚡ EN 30 SEGUNDOS
> > **¿Qué es?** [Una oración definiendo el procedimiento]
> > **¿Para qué?** [Resultado/objetivo]
> > **¿Cuánto toma?** [Tiempo]
> > **¿Qué necesito?** [Lista ultra-breve de lo esencial]

> [!note]- ## ⚠️ ANTES DE EMPEZAR
> ### Advertencias Críticas
> > [!danger] 🔴 LEE ESTO PRIMERO
> > - [Advertencia de seguridad 1]
> > - [Advertencia de seguridad 2]
> > - [Punto de no retorno]
> 
> ### Prerrequisitos
> > [!warning] ✅ VERIFICA QUE TIENES:
> > **Materiales:**
> > - [ ] [Material 1] — [cantidad/especificación]
> > - [ ] [Material 2] — [cantidad/especificación]
> > 
> > **Herramientas:**
> > - [ ] [Herramienta 1]
> > - [ ] [Herramienta 2]
> > 
> > **Condiciones:**
> > - [ ] [Condición ambiental o de preparación]
> 
> ### Alternativas por Nivel de Recursos
> | Elemento | 🔵 Alfa (Ideal) | 🟡 Beta (Limitado) | 🔴 Gamma (Primitivo) |
> |----------|-----------------|--------------------|-----------------------|
> | [Herramienta 1] | [Versión moderna] | [Alternativa] | [Versión natural] |
> | [Material 1] | [Comercial] | [Reciclado] | [Natural] |

> [!note]- ## 📋 PROCEDIMIENTO
> ### Fase 1: [NOMBRE DE LA FASE]
> > [!note] ⏱️ Tiempo estimado: [X minutos]
> 
> **Paso 1.1: [Título del paso]**
> ```
> [DIAGRAMA ASCII SI ES ÚTIL]
> ```
> 
> [Descripción clara y directa de la acción]
> 
> > [!tip] 💡 Consejo
> > [Truco o técnica que facilita este paso]
> 
> **Paso 1.2: [Título del paso]**
> 
> [...]
> 
> ---
> 
> ### Fase 2: [NOMBRE DE LA FASE]
> > [!note] ⏱️ Tiempo estimado: [X minutos]
> 
> **Paso 2.1: [Título del paso]**
> 
> [...]
> 
> > [!warning] ⚠️ Punto crítico
> > [Advertencia específica para este paso]
> 
> ---
> 
> ### Fase 3: [NOMBRE DE LA FASE / FINALIZACIÓN]
> **Paso 3.1: [Título del paso]**
> 
> [...]
> 
> > [!success] ✅ Señal de éxito
> > [Cómo saber que lo hiciste bien]

> [!note]- ## 🖼️ GUÍA VISUAL
> > [!example]- 🖼️ IMAGEN: [Título de la ilustración principal]
> > **Prompt para generador de imágenes:**
> > *"[Descripción detallada de imagen instruccional paso a paso]"*
> 
> > [!example]- 📊 DIAGRAMA: [Título del diagrama]
> > ```
> > [DIAGRAMA ASCII COMPLETO DEL PROCESO]
> > ```

> [!note]- ## 🔧 TROUBLESHOOTING
> > [!warning]- 🔧 SI ALGO SALE MAL (Expandir)
> > | Problema | Causa | Solución Inmediata |
> > |----------|-------|-------------------|
> > | [Problema 1] | [Causa] | [Qué hacer] |
> > | [Problema 2] | [Causa] | [Qué hacer] |

> [!note]- ## ✅ VERIFICACIÓN FINAL
> > [!success] 📋 CHECKLIST DE CALIDAD
> > - [ ] [Criterio de éxito 1]
> > - [ ] [Criterio de éxito 2]
> > - [ ] [Criterio de éxito 3]
> > 
> > **Si cumples todos los puntos, el procedimiento fue exitoso.**

> [!note]- ## 📝 REGISTRO
> > [!note]- 📋 PLANTILLA DE REGISTRO PARA ESTE PROCEDIMIENTO (Expandir)
> > ```
> > REGISTRO: [NOMBRE DEL PROCEDIMIENTO]
> > Fecha: ________  Hora: ________
> > Ejecutado por: ________________
> > 
> > [Campos específicos del procedimiento]
> > 
> > Resultado: [ ] Exitoso  [ ] Parcial  [ ] Fallido
> > Observaciones: _______________________
> > ```

> [!note]- ## 🔗 NAVEGACIÓN
> | ⬅️ Anterior   | 🏠 Protocolo Padre | ➡️ Siguiente  |
> | ------------- | ------------------ | ------------- |
> | [[NPE-X.X.X]] | [[PC-X.X]]         | [[NPE-X.X.X]] |
---

## ESTRUCTURA 3: NTA (NOTA TÉCNICA ATÓMICA)

> [!info] 📋 DESCRIPCIÓN  
> Las NTA son **conceptos fundamentales** explicados de forma concisa y completa. Son los "átomos" de conocimiento que se referencian desde los protocolos. Responden a "¿Qué es X?" y "¿Por qué funciona X?"

---

```YAML
---
# ═══════════════════════════════════════════════════════════════
# YAML FRONTMATTER - NOTA TÉCNICA ATÓMICA
# ═══════════════════════════════════════════════════════════════

id: NTA-[CAPÍTULO].[PROTOCOLO].[NÚMERO][LETRA_OPCIONAL]
titulo: "[NOMBRE DEL CONCEPTO]"
# Ejemplos: "Fermentación Láctica", "Ciclo del Nitrógeno", 
#           "Anatomía del Sistema Digestivo del Conejo"

tipo: Nota Técnica Atómica
subtitulo: "[Definición en una línea]"
version: 3.0-Piedra_Rosetta
estado: [Borrador | Validado]

# Clasificación del concepto
categoria: [Biología | Química | Física | Ingeniería | Ecología | Medicina | Otro]
complejidad: [Fundamental | Intermedio | Avanzado]

tags:
  - nota-atomica
  - concepto
  - piedra-rosetta
  - [CATEGORÍA-CIENTÍFICA]
  - [TEMA]

alias:
  - "[Sinónimo 1]"
  - "[Término técnico alternativo]"
  - "[Nombre común]"

fecha_creacion: YYYY-MM-DD
fecha_modificacion: YYYY-MM-DD

# Relaciones conceptuales
conceptos_relacionados:
  - "[[NTA-X.X.X Concepto relacionado 1]]"
  - "[[NTA-X.X.X Concepto relacionado 2]]"

usado_en:
  - "[[PC-X.X Protocolo que usa este concepto]]"
  - "[[NPE-X.X.X Procedimiento que usa este concepto]]"

prerequisitos:
  - "[[NTA-X.X.X Concepto que debe entenderse antes]]"

bibliografia:
  - "Fuente académica o técnica"
---
```

---

### CUERPO DE LA NTA

```Markdown
# 📚 NTA-[X.X.X]: [NOMBRE DEL CONCEPTO]

> [!abstract] 📖 DEFINICIÓN EN UNA LÍNEA
> **[Concepto]**: [Definición clara, precisa, memorizable]

---

## 🎯 ¿Qué Es?

[Explicación expandida del concepto en 2-3 párrafos. Usar lenguaje claro pero no simplista. Tratar al lector como alguien inteligente que no tiene formación previa en el tema.]

---

## 🔬 ¿Cómo Funciona?

> [!note]- 📊 EXPLICACIÓN TÉCNICA (Expandir para profundizar)
> 
> [Explicación más técnica/científica del mecanismo. Incluir diagramas si ayudan.]
> 
> ```
> [DIAGRAMA ASCII DEL PROCESO/ESTRUCTURA]
> ```

### Principios Fundamentales

1. **[Principio 1]**: [Explicación]
2. **[Principio 2]**: [Explicación]
3. **[Principio 3]**: [Explicación]

---

## 🌍 ¿Por Qué Importa?

> [!success] 💡 RELEVANCIA PRÁCTICA
> 
> [Explicación de por qué entender este concepto es útil/necesario. Conectar con aplicaciones prácticas.]

| Aplicación | Cómo se relaciona |
|------------|-------------------|
| [Aplicación 1] | [Relación] |
| [Aplicación 2] | [Relación] |

---

## 📊 Datos Clave

> [!tip]- 📈 TABLA DE REFERENCIA RÁPIDA (Expandir)
> 
> | Parámetro | Valor/Rango | Notas |
> |-----------|-------------|-------|
> | [Parámetro 1] | [Valor] | [Nota] |
> | [Parámetro 2] | [Valor] | [Nota] |

---

## 🖼️ Visualización

> [!example]- 🖼️ IMAGEN: [Título de la ilustración del concepto]
> **Prompt para generador de imágenes:**
> *"[Descripción de diagrama educativo del concepto]"*

```mermaid
[DIAGRAMA MERMAID SI APLICA]
````

---

## ⚠️ Errores Comunes

> [!danger] ❌ MALENTENDIDOS FRECUENTES
> 
> - **Mito:** "[Creencia errónea común]"  
>     **Realidad:** [Corrección]
>     
> - **Mito:** "[...]"  
>     **Realidad:** [...]
>     

---


```text
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
NTA-[X.X.X] | Nota Técnica Atómica | Proyecto Cassandra
```


## ESTRUCTURA 4: NTR (NOTA TÉCNICA DE REFERENCIA)

> [!info] 📋 DESCRIPCIÓN
> Las NTR son **tablas de datos, catálogos, listas de referencia** que se consultan frecuentemente. Son recursos de consulta rápida, no documentos para leer de corrido. Ejemplos: lista de plantas tóxicas, tabla de tiempos de cocción, catálogo de enfermedades.

```yaml
---
# ═══════════════════════════════════════════════════════════════
# YAML FRONTMATTER - NOTA TÉCNICA DE REFERENCIA
# ═══════════════════════════════════════════════════════════════

id: NTR-[CAPÍTULO].[NÚMERO]
titulo: "[CATÁLOGO/TABLA/LISTA DE] [TEMA]"
# Ejemplos: "Catálogo de Plantas Tóxicas", "Tabla de Tiempos de Salazón",
#           "Lista de Síntomas y Diagnósticos"

tipo: Nota Técnica de Referencia
subtitulo: "[Descripción del contenido]"
version: 3.0-Piedra_Rosetta
estado: [Borrador | Validado | En_Actualización]

# Tipo de referencia
formato: [Tabla | Catálogo | Lista | Guía_Rápida | Checklist]
uso_principal: [Consulta_Rápida | Diagnóstico | Identificación | Planificación]

tags:
  - referencia
  - tabla
  - piedra-rosetta
  - [CATEGORÍA]
  - [TEMA]

alias:
  - "[Nombre alternativo de la tabla/lista]"

fecha_creacion: YYYY-MM-DD
fecha_modificacion: YYYY-MM-DD

usado_en:
  - "[[PC-X.X]]"
  - "[[NPE-X.X.X]]"

bibliografia:
  - "Fuentes de los datos"
---
````

---

### CUERPO DE LA NTR

```Markdown
# 📊 NTR-[X.X]: [TÍTULO DE LA REFERENCIA]

> [!info] 📋 PROPÓSITO
> Esta referencia proporciona [descripción de qué información contiene y cómo usarla].

---

## 🔍 Cómo Usar Esta Referencia

> [!tip] 📖 INSTRUCCIONES DE USO
> 
> 1. [Instrucción de uso 1]
> 2. [Instrucción de uso 2]
> 3. [Instrucción de uso 3]

---

## 📋 [TÍTULO DE LA TABLA/CATÁLOGO PRINCIPAL]

### Sección A: [Subcategoría 1]

| [Columna 1] | [Columna 2] | [Columna 3] | [Columna 4] |
|-------------|-------------|-------------|-------------|
| [Dato] | [Dato] | [Dato] | [Dato] |
| [Dato] | [Dato] | [Dato] | [Dato] |

### Sección B: [Subcategoría 2]

| [Columna 1] | [Columna 2] | [Columna 3] | [Columna 4] |
|-------------|-------------|-------------|-------------|
| [Dato] | [Dato] | [Dato] | [Dato] |

---

## 🔴 Alertas Especiales

> [!danger] ⚠️ ITEMS CRÍTICOS A MEMORIZAR
> 
> [Lista de los elementos más importantes/peligrosos que deben recordarse sin consultar]
> 
> - **[Item 1]**: [Por qué es crítico]
> - **[Item 2]**: [Por qué es crítico]

---

## 🖼️ Guía Visual de Identificación (si aplica)

> [!example]- 🖼️ IMAGEN: [Título de guía visual]
> **Prompt para generador de imágenes:**
> *"[Descripción de imagen de referencia visual, ej: collage de identificación]"*

---

## 📝 Notas y Aclaraciones

> [!note] 📌 NOTAS IMPORTANTES
> 
> - [Aclaración 1 sobre los datos]
> - [Aclaración 2 sobre excepciones o casos especiales]
> - [Fuente de los datos y nivel de confiabilidad]

---

## 🔗 Referencias Relacionadas

| Tipo | ID | Título | Relación |
|------|-----|--------|----------|
| NTR | [[NTR-X.X]] | [Título] | Complementaria |
| NTA | [[NTA-X.X.X]] | [Título] | Explica conceptos |
| PC | [[PC-X.X]] | [Título] | Usa esta referencia |

---

## 📅 Historial de Actualizaciones

| Fecha | Cambio | Autor |
|-------|--------|-------|
| YYYY-MM-DD | Creación inicial | [Autor] |
| YYYY-MM-DD | [Descripción del cambio] | [Autor] |

---
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  
NTR-[X.X] | Nota Técnica de Referencia | Proyecto Cassandra
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  

# 📑 Estructura Maestra del Protocolo (Skeleton v3.0 - Piedra Rosetta)


```Markdown
---
id: [CÓDIGO ÚNICO EX: PC-X.X]
capitulo: [NUMERACIÓN Y NOMBRE DEL CAPÍTULO]
tipo: Protocolo Maestro / Nota Atómica / Procedimiento Específico
subtitulo: "[UN NOMBRE EVOCADOR Y CLARO]"
version: 3.0-Piedra_Rosetta
estado: [Borrador / Validado / Crítico]
prioridad: [ALTA / MEDIA / BAJA]
tags:
  - proyecto-cassandra
  - [TAG-TEMÁTICO]
  - [NIVEL-DE-DIFICULTAD]
conexiones_principales:
  - "[[NTA-X.X]]"
  - "[[NPE-X.X]]"
bibliografia_primaria:
  - [AUTORES CLÁSICOS Y MODERNOS]
---

# [ÍCONO RELACIONADO] [ID]: [TÍTULO DEL PROTOCOLO EN MAYÚSCULAS]

> [!quote] 📜 EL EPÍGRAFE DEL SOBREVIVIENTE
> *"Aquí va una cita poética o histórica que conecte el conocimiento técnico con el alma humana. Algo que recuerde al lector que no está solo, que miles de años de ancestros hicieron esto antes que él con menos herramientas y sobrevivieron para contarlo."*
> — [Autor o Voz del Manual]

---

## 🧭 1.0 PORTAL DE NAVEGACIÓN Y PROPÓSITO

### 1.1 El Mandato de Supervivencia
*Aquí no solo defines el objetivo técnico, sino la **misión vital**. Explica por qué este conocimiento es un escudo contra el caos. Usa una narrativa que dé seguridad.*

**Ejemplo para Faenamiento:** "Este documento no trata sobre la muerte, sino sobre el respeto por la vida que nos nutre. Dominar el corte es dominar la gratitud y la eficiencia; aquí aprenderás a no desperdiciar ni una gota de energía."

### 1.2 Mapa del Ecosistema (Mermaid)
```mermaid
graph TB
    A[Principio Teórico] --> B[Preparación Mental]
    B --> C[Protocolo Técnico]
    C --> D[Puntos Críticos de Fallo]
    D --> E[Soberanía y Resultado]
````

### 1.3 Prerrequisitos (Lo que necesitas saber antes)

|   |   |   |
|---|---|---|
|Concepto|Vínculo|Importancia|
|[Concepto 1]|[[CON-XX]]|Fundamental|
|[Concepto 2]|[[CON-XX]]|Crítico|

---

## 🧠 2.0 FUNDAMENTO CIENTÍFICO Y ESTRATÉGICO

Esta es la sección "Académica". Si el lector entiende el **porqué**, podrá improvisar cuando le falte el **cómo**.

### 2.1 La Naturaleza del Proceso

Explica la bioquímica, física o geología detrás del tema. Usa un lenguaje "elevado" pero pedagógico.

> [!abstract] 🔬 La Ciencia de Guerrilla  
> Describe aquí la reacción química o el fenómeno físico. Si es un protocolo de suelos, habla del intercambio catiónico. Si es medicina, de la fisiología del dolor. **Eleva el intelecto del lector.** No lo trates como un refugiado, trátalo como el heredero de la ciencia.

---

## 🛠️ 3.0 INGENIERÍA DE CAMPO (INSTRUMENTAL LOW-TECH)

Asumimos que no hay electricidad. Aquí enseñamos a fabricar las herramientas de medición.

### 3.1 El "Plan de Degradación Elegante"

1. **Nivel Alfa (Tecnología):** Si tienes el instrumento electrónico, úsalo así...
    
2. **Nivel Beta (Analógico):** Si fallan las baterías, usa este instrumento de vidrio/madera...
    
3. **Nivel Gamma (Sentidos):** Si no tienes nada, aprende a medir con el tacto, la vista o el oído.
    

> [!tip] ⚖️ Calibración Humana  
> "Aprende a calibrar tu mano: 60°C es el punto exacto donde no puedes mantener el dedo más de un segundo. Practica ahora para que tus dedos sean tus termómetros mañana."

---

## 🛡️ 4.0 SEGURIDAD, HIGIENE Y PUNTOS DE FALLO (HACCP)

Aquí salvamos vidas previniendo el error humano.

### 4.1 La Paranoia Productiva

Enumera los peligros de forma cruda pero controlada.

|   |   |   |
|---|---|---|
|Riesgo|Causa Raíz|Mitigación de Emergencia|
|[Riesgo 1]|[Falla común]|[Acción inmediata]|
|[Contaminación]|[Falta de aseo]|[Uso de ceniza/lejía]|

> [!danger] 🔴 EL PUNTO DE NO RETORNO  
> Identifica el momento exacto en el que el proceso es peligroso y debe ser abortado. "Si el suelo huele a podrido en lugar de a bosque, detente. La vida no está allí."

---

## 📋 5.0 PROCEDIMIENTO PASO A PASO (EL RITUAL)

No lo llames solo "instrucciones". Llámalo el **Ritual**. La supervivencia requiere disciplina casi religiosa.

### 5.1 Preparación del Espacio y el Espíritu

Incluye la parte psicológica. Respira, limpia el área, ordena las herramientas. El orden exterior calma el pánico interior.

### 5.2 La Ejecución

1. **Paso 1:** [Acción clara + explicación narrativa].
    
2. **Paso 2:** [Acción clara + explicación narrativa].
    
3. **Paso 3:** [Uso de callouts para parámetros técnicos].
    

> [!note] [PARÁMETRO TÉCNICO X.Y]  
> "Mantén la temperatura a 40°C. Si ves que el líquido humea suavemente, estás en el camino correcto. Sonríe, lo estás logrando."

---

## 🧘 6.0 EL FACTOR HUMANO: PSICOLOGÍA Y RESILIENCIA

Esta sección es el abrazo que el lector necesita.

### 6.1 Manejo del Pánico en este Protocolo

"Es normal sentir miedo al realizar este paso (ej. suturar o faenar). El miedo te mantiene alerta, pero la acción te mantiene vivo. Si tus manos tiemblan, apóyalas contra algo sólido y respira en 4 tiempos."

### 6.2 El Consuelo del Maestro

"Si el lote falló, no te culpes. Cada fracaso es una lección pagada con esfuerzo. Limpia tus herramientas, descansa y vuelve a empezar mañana. La tierra sigue girando y nosotros seguimos aquí."

---

## 📒 7.0 REGISTRO Y DOCUMENTACIÓN

Fomenta que el lector se vuelva un científico.

- **El Diario del Observador:** "Dibuja aquí lo que ves. Los cambios de color, las texturas. Tu cuaderno es tu legado para los que vendrán después."
    
- **Tablas de Control:** [Proporciona un modelo de tabla vacío para que el lector lo copie en su cuaderno de campo].
    

---

## 🔗 8.0 CONEXIONES Y CIERRE MAESTRO

### 8.1 Glosario de Emergencia

- **Término A:** Definición simple.
    
- **Término B:** Definición simple.
    

### 8.2 Índice de Navegación Rápida

- Regresar al [[Índice-General]]
    
- Ver protocolo complementario de [[Suelos-Nutrición]]
    
- Ayuda psicológica inmediata: [[CON-01-Manejo-del-Duelo]]
    

> [!info] 🕊️ NOTA DE ESPERANZA  
> "Este conocimiento es una semilla. Al practicarlo, te vuelves parte de la cadena ininterrumpida de la humanidad. El conocimiento no pesa, no ocupa espacio en tu mochila, pero ilumina el camino más oscuro. Ve con cuidado, pero ve con fe."
