# INTERFACES — CASSANDRA OS

## 1. Objetivo

Este documento define la interacción entre el usuario, la aplicación, el motor de conocimiento y los sistemas de inteligencia artificial.

La interfaz no debe limitarse a presentar archivos.

Debe permitir explorar el conocimiento como una estructura relacionada.

---

# 2. Interfaz principal

La interfaz principal debería permitir acceder como mínimo a:

```text
INICIO
├── Módulos
├── Base de conocimiento
├── Búsqueda
├── Protocolos
├── Índices
├── Prompts
├── Reportes
└── Configuración
```

La implementación concreta puede cambiar mientras conserve la funcionalidad conceptual.

---

# 3. Explorador de conocimiento

El usuario debe poder navegar:

```text
Categoría
   ↓
Módulo
   ↓
Documento
   ↓
Contenido
   ↓
Referencias
```

La navegación no debe depender exclusivamente de búsquedas textuales.

---

# 4. Búsqueda

La interfaz de búsqueda debe permitir introducir una consulta libre.

Ejemplo:

```text
¿Cómo conservar alimentos durante una interrupción prolongada de energía?
```

El sistema debe recuperar:

* documentos relevantes;
* fragmentos;
* módulos;
* protocolos;
* referencias.

---

# 5. Resultados

Un resultado de búsqueda debería mostrar:

```text
Título
Categoría
Módulo
Fragmento
Relevancia
Fuente
```

Cuando sea posible debe existir una acción:

```text
Abrir fuente
```

---

# 6. Vista documental

La vista de un documento debe mostrar:

```text
Título
Ruta
Categoría
Metadatos
Contenido
Referencias
Documentos relacionados
```

Debe existir una separación visual entre contenido original y elementos generados por Cassandra.

---

# 7. Vista de módulo

Un módulo debería mostrar:

```text
Nombre
Descripción
Estado
Documentos
Protocolos
Notas
Relaciones
Reportes
```

La vista debe funcionar como una puerta de entrada al conjunto de conocimiento.

---

# 8. Relaciones

Cuando existan relaciones documentales, el usuario debería poder navegar:

```text
Documento A
    ↓
Relacionado con
    ↓
Documento B
```

y continuar navegando por la red de conocimiento.

---

# 9. Interfaz de IA

La interfaz de IA debe permitir:

```text
Pregunta
   ↓
Recuperación
   ↓
Contexto
   ↓
Respuesta
```

La respuesta debería acompañarse de:

```text
Fuentes utilizadas
```

cuando la información proceda del corpus.

---

# 10. Indicador de evidencia

Cuando sea posible, la interfaz debe distinguir entre:

### Evidencia directa

Información encontrada explícitamente en una fuente.

### Inferencia

Conclusión derivada a partir de varias fuentes.

### Información externa

Información que no pertenece al corpus Cassandra.

Estas categorías no deben mezclarse silenciosamente.

---

# 11. Ausencia de información

Cuando no exista evidencia suficiente, la interfaz debe comunicarlo claramente.

Ejemplo:

```text
No se encontró información suficiente en la base de conocimiento
para responder esta consulta.
```

No debe sustituirse automáticamente por una respuesta inventada.

---

# 12. Navegación por fuentes

Desde una respuesta generada por IA el usuario debería poder acceder a:

```text
Respuesta
   ↓
Fuente
   ↓
Documento
   ↓
Fragmento
```

La trazabilidad debe ser una función visible del sistema.

---

# 13. Interfaz de administración

La aplicación debería permitir eventualmente:

* actualizar índices;
* detectar documentos nuevos;
* revisar errores;
* consultar estadísticas;
* reconstruir índices;
* verificar integridad.

Estas funciones deben estar separadas de la interfaz de consulta.

---

# 14. Estados del sistema

La interfaz debería poder mostrar estados como:

```text
Corpus cargado
Indexación en progreso
Indexación completa
Documentos nuevos detectados
Errores de procesamiento
Índice desactualizado
```

---

# 15. Diseño evolutivo

La interfaz actual es una implementación inicial.

No debe considerarse definitiva.

Las mejoras futuras pueden incluir:

* navegación por grafos;
* búsqueda híbrida;
* filtros;
* paneles de módulos;
* historial de consultas;
* comparación documental;
* visualización de relaciones;
* recuperación semántica;
* integración con modelos locales;
* integración con APIs externas.

---

# 16. Compatibilidad

La interfaz debe mantenerse desacoplada de la estructura física de los documentos siempre que sea posible.

La aplicación debe acceder al conocimiento mediante una capa de servicios o abstracción.

Conceptualmente:

```text
INTERFAZ
   ↓
SERVICIOS
   ↓
MOTOR DE CONOCIMIENTO
   ↓
BASE DOCUMENTAL
```

Esto permite cambiar la interfaz sin reconstruir el corpus.

---

# 17. Principio UX

La aplicación debe priorizar:

1. claridad;
2. trazabilidad;
3. navegación;
4. velocidad;
5. legibilidad;
6. contexto;
7. control del usuario.

La sofisticación visual no debe ocultar la estructura del conocimiento.

---

# 18. Principio fundamental

La interfaz debe responder siempre a tres preguntas:

```text
¿Qué estoy viendo?
¿De dónde proviene?
¿Con qué está relacionado?
```

Cuando el usuario consulte información mediante IA debe añadirse una cuarta:

```text
¿Por qué el sistema respondió esto?
```

La interfaz de Cassandra debe facilitar esas cuatro respuestas.
