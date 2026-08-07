# VISIÓN — CASSANDRA OS

## 1. Propósito

Cassandra OS es un sistema de gestión, exploración y consulta de conocimiento construido alrededor de una base documental estructurada.

Su finalidad no es únicamente presentar documentos al usuario, sino convertir un corpus documental complejo en un entorno navegable, consultable, trazable y progresivamente ampliable.

Cassandra debe permitir que una persona o un sistema de inteligencia artificial pueda:

* descubrir qué información existe;
* localizar documentos relevantes;
* identificar relaciones entre documentos;
* consultar el contenido original;
* distinguir entre información primaria y derivada;
* navegar entre módulos;
* reconstruir el contexto de una afirmación;
* identificar la fuente de la información;
* incorporar nuevos módulos sin destruir los existentes.

La aplicación debe preservar la diferencia entre **conocimiento fuente**, **estructura documental**, **metadatos**, **índices**, **prompts**, **procesamiento** y **presentación**.

---

## 2. Principio fundamental

Cassandra debe trabajar bajo el siguiente principio:

> La aplicación interpreta y organiza el conocimiento; no debe inventarlo.

El contenido de `base_conocimiento/` constituye la fuente documental del sistema.

La aplicación puede:

* indexar;
* clasificar;
* relacionar;
* buscar;
* resumir;
* visualizar;
* generar metadatos;
* construir índices;
* detectar relaciones;
* presentar resultados.

Pero no debe modificar silenciosamente el contenido fuente.

---

## 3. Separación entre conocimiento y aplicación

Cassandra está formada conceptualmente por dos grandes sistemas:

### 3.1. Sistema de conocimiento

Representado por:

```text
base_conocimiento/
```

Contiene el corpus documental.

### 3.2. Sistema de aplicación

Representado por:

```text
app/
```

Contiene el código necesario para interpretar, procesar, consultar y presentar el conocimiento.

La aplicación debe poder evolucionar sin destruir la base documental.

La base documental debe poder crecer sin exigir una reescritura completa de la aplicación.

---

## 4. Principio de trazabilidad

Toda información presentada por Cassandra debe poder rastrearse hasta una fuente.

Cuando sea técnicamente posible, una respuesta o resultado debe permitir identificar:

```text
Respuesta
    ↓
Documento
    ↓
Ruta
    ↓
Módulo
    ↓
Fuente original
```

La trazabilidad es prioritaria frente a la generación de respuestas aparentemente convincentes.

---

## 5. Principio de no invención

Cassandra no debe rellenar vacíos documentales mediante información inventada.

Cuando el sistema no encuentre suficiente evidencia debe poder indicar:

* información no encontrada;
* información insuficiente;
* información ambigua;
* información contradictoria;
* información no verificable dentro del corpus.

La ausencia de información debe conservarse como ausencia.

---

## 6. Principio de preservación

Los documentos originales de `base_conocimiento/` deben considerarse fuentes.

Los procesos automáticos deben evitar sobrescribirlos.

Cuando sea necesario generar:

* índices;
* embeddings;
* metadatos;
* bases de datos;
* estadísticas;
* relaciones;
* resultados de procesamiento;

estos deben almacenarse en estructuras derivadas claramente diferenciadas.

---

## 7. Arquitectura evolutiva

Cassandra debe poder crecer progresivamente.

La arquitectura debe permitir incorporar:

* nuevos módulos;
* nuevos documentos;
* nuevas categorías;
* nuevos índices;
* nuevos motores de búsqueda;
* nuevos modelos de IA;
* nuevos sistemas de recuperación;
* nuevas interfaces.

La incorporación de un módulo no debe obligar a modificar manualmente todos los demás módulos.

---

## 8. Objetivo final

El objetivo de Cassandra OS es convertirse en una interfaz inteligente entre el usuario, el corpus documental y los sistemas de inteligencia artificial.

Conceptualmente:

```text
                  USUARIO
                     │
                     ▼
              INTERFAZ CASSANDRA
                     │
                     ▼
             MOTOR DE CONSULTA
                     │
          ┌──────────┴──────────┐
          │                     │
      BÚSQUEDA              CONTEXTO
          │                     │
          └──────────┬──────────┘
                     ▼
              BASE DE CONOCIMIENTO
                     │
                     ▼
                DOCUMENTOS
                     │
                     ▼
                  FUENTES
```

Cassandra debe funcionar como una arquitectura de conocimiento, no simplemente como un visor de archivos.

---

## 9. Relación con inteligencia artificial

La inteligencia artificial debe utilizar Cassandra como fuente estructurada de conocimiento.

La IA debe poder:

1. descubrir el corpus;
2. identificar módulos;
3. localizar documentos;
4. recuperar fragmentos;
5. conocer el contexto;
6. identificar fuentes;
7. responder utilizando evidencia;
8. proporcionar trazabilidad.

El sistema debe minimizar la dependencia de memoria implícita o conocimiento externo cuando la pregunta se refiera específicamente al corpus Cassandra.

---

## 10. Regla de oro

Toda modificación futura de Cassandra debe responder primero a estas preguntas:

1. ¿Qué problema resuelve?
2. ¿Qué información utiliza?
3. ¿Cuál es la fuente?
4. ¿Cómo conserva la trazabilidad?
5. ¿Qué parte de la arquitectura modifica?
6. ¿Puede incorporarse sin destruir información existente?
7. ¿Puede ser validada posteriormente?

Si una modificación no puede responder satisfactoriamente estas preguntas, debe considerarse incompleta.
