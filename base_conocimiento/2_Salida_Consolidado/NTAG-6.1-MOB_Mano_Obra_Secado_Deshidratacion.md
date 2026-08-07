---
título: "NTAG-6.1-MOB — Análisis de Mano de Obra: Secado y Deshidratación"
código: NTAG-6.1-MOB
capítulo: 6
sección: 6.1
tipo: NTAG
subtipo: análisis-mano-de-obra
estado: completo
versión: 1.0
fecha: 2026-06-04
región: Ecuador (Sierra / Costa / Amazonía)
biomas: todos
nota: "Este documento es distinto de NTAG-6.1 (Guía Antológica). Analiza el trabajo humano necesario para el sistema de deshidratación."
conecta_con:
  - NTAG-6.1
  - NPE-6.1.0
  - NPE-6.1.8
  - PC-6.1-T3
  - PC-6.1-T4
  - NTA-6.1.5
tags:
  - mano-de-obra
  - trabajo
  - planificación
  - secado
  - deshidratación
  - horas-hombre
  - capacidad
  - doctrina-cassandra
---

# NTAG-6.1-MOB — Análisis de Mano de Obra: Secado y Deshidratación

> [!abstract] 📋 PROPÓSITO
> El secado y la deshidratación son intensivos en tiempo de atención, no en trabajo físico continuo. Este análisis cuantifica las horas-persona necesarias por método y por volumen, identifica los cuellos de botella operativos y propone estructuras de turno para grupos de resiliencia. El objetivo: que el encargado de planificación pueda responder *"¿cuántas personas necesito, por cuánto tiempo, para procesar X kg de alimento?"*

---

## 1. Tipos de Carga de Trabajo en Deshidratación

> [!note] 🔬 CLASIFICACIÓN DEL TRABAJO

> El trabajo en deshidratación se divide en tres categorías de naturaleza muy diferente:

> | Tipo | Descripción | Característica |
> |------|-------------|----------------|
> | **Trabajo activo** | Corte, pretratamiento, carga/descarga, empaquetado | Requiere presencia y atención constante |
> | **Trabajo de monitoreo** | Volteo de piezas, control de temperatura, inspección | Presencia intermitente — cada 1–3 horas |
> | **Tiempo de proceso** | El alimento secándose | No requiere trabajo — solo disponibilidad del equipo |

> **Implicación para la planificación:** El secado no requiere una persona dedicada exclusiva durante todo el proceso. Requiere ciclos de trabajo activo separados por períodos de espera. Un operador puede manejar varios lotes simultáneos o combinar el monitoreo con otras tareas.

---

## 2. Horas-Persona por Método y por kg de Alimento

> [!info] 📊 TABLA DE TRABAJO ACTIVO (horas de trabajo real, no de proceso)

> | Método | Alimento | Volumen | Trabajo activo total | Monitoreo total | Trabajo/kg |
> |--------|----------|---------|---------------------|-----------------|-----------|
> | **Solar pasivo** (PC-6.1-T1/T2) | Frutas en rodajas | 10 kg fresco | 1.5–2 h | 2–3 h (en 3–5 días) | 0.35–0.5 h/kg |
> | **Solar pasivo** | Vegetales | 10 kg fresco | 1–1.5 h | 1.5–2.5 h | 0.25–0.4 h/kg |
> | **Solar pasivo** | Hierbas | 2 kg fresco | 0.5 h | 0.5 h (1–2 días) | 0.5 h/kg |
> | **Estufa Rocket** (NPE-6.1.8) | Carnes/tiras | 4 kg fresco | 1.5–2 h | 3–4 h (en 1 sesión) | 1.1–1.5 h/kg |
> | **Estufa Rocket** | Frutas | 6 kg fresco | 1–1.5 h | 2–3 h | 0.5–0.75 h/kg |
> | **Estufa Rocket** | Pescado filetes | 5 kg fresco | 1.5–2 h | 2–3 h | 0.7–1 h/kg |
> | **Fogón + parrilla** (PC-6.1-T3) | Carnes/tiras | 2 kg fresco | 0.5 h | 2–3 h | 1.25–1.75 h/kg |
> | **Rescoldo nocturno** | Hierbas/frutas parciales | 1 kg | 0.25 h prep | 0 h (automático) | 0.25 h/kg |
> | **Empaquetado** (PC-6.1-T4) | Cualquiera | 3 kg seco | 1 h | — | 0.33 h/kg seco |

> **Nota sobre el trabajo de empaquetado:** El empaquetado post-secado (enfriamiento + acondicionamiento + sellado + etiquetado) toma 1 hora por cada 3 kg de producto seco independientemente del método. Es el trabajo más consistente y no tiene economías de escala significativas.

---

## 3. Capacidad por Operador — Escenarios Reales

> [!tip] 💡 CUÁNTO PUEDE PROCESAR UNA PERSONA POR DÍA

> **Escenario 1 — Operador solo, secado solar + Rocket:**
> ```
> 06:00  Cargar secador solar con frutas del día (45 min trabajo activo)
> 06:45  Encender Rocket con carga de pescado (30 min trabajo activo)
> 07:15  Monitoreo de Rocket cada 2 h + volteo solar cuando pasa cerca
> 12:00  Descarga parcial Rocket + nueva carga (45 min trabajo activo)
> 14:00  Volteo frutas solares (15 min)
> 16:00  Descarga Rocket + enfriamiento (30 min) + nueva carga
> 18:00  Retirar frutas solares al interior (15 min)
> 20:00  Rescoldo nocturno: cargar piezas en fase final (20 min)
>
> TRABAJO ACTIVO TOTAL DEL DÍA: ~3.5–4 horas
> PRODUCTO PROCESADO EN ESE DÍA:
>   Solar: 8–12 kg de frutas o vegetales frescos
>   Rocket: 6–10 kg de carne/pescado frescos
>   TOTAL: 14–22 kg frescos → 4–7 kg de producto seco
>
> UN OPERADOR puede manejar el sistema completo combinado
> mientras hace otras tareas durante los períodos de espera
> ```

> **Escenario 2 — Equipo de 3 personas, procesamiento intensivo:**
> ```
> DIVISIÓN DE ROLES:
> Persona A (Pretratamiento):
>   Triage → lavado → corte → pre-salado/escaldado
>   Capacidad: 20–30 kg de alimento fresco pretratado/día
>
> Persona B (Operador de Rocket):
>   Mantenimiento del fuego + volteo + control de temperatura
>   Capacidad: 8–12 kg de producto seco/día desde la Rocket
>
> Persona C (Empaquetado y almacén):
>   Enfriamiento + acondicionamiento + etiquetado + stock
>   Capacidad: empaqueta lo que produce B y lo que sale del solar
>
> CAPACIDAD DEL EQUIPO DE 3:
>   20–30 kg frescos entrada → 5–9 kg seco almacenado/día
>   Equivalente a 150–270 kg frescos procesados/semana
>   = reserva para 10 personas durante 15–25 semanas de proteína
> ```

---

## 4. Cuellos de Botella por Método

> [!warning] ⚠️ PUNTOS CRÍTICOS DE CAPACIDAD

> **Cuello de botella 1 — El corte:**
> El corte uniforme al grosor correcto es el paso más lento del pretratamiento. Un operador sin práctica corta 3–5 kg/hora. Con práctica y herramienta correcta (mandolina, cuchillo bien afilado, tabla estable): 8–12 kg/hora.
> **Solución:** Entrenamiento previo + herramientas adecuadas + trabajo en equipo (uno corta, uno distribuye en bandejas).

> **Cuello de botella 2 — Capacidad del ahumador/Rocket:**
> La cámara de la Rocket tiene capacidad fija (4–8 kg por ciclo). Aumentar el volumen procesado requiere ciclos sucesivos — no escala linealmente con más personas.
> **Solución:** Construir una cámara más grande (NPE-6.1.8 escala) o usar el solar como sistema paralelo.

> **Cuello de botella 3 — El acondicionamiento post-secado:**
> Los 5–7 días de acondicionamiento previos al sellado crean un inventario de producto "en espera" que no está disponible pero ocupa espacio y requiere monitoreo.
> **Solución:** Sistema de producción continua rotativa — siempre hay lotes en diferentes etapas (secando / acondicionando / empaquetado / consumo).

> **Cuello de botella 4 — La leña en trópico:**
> En Amazonía y Costa húmeda, la recolección y secado de leña para la Rocket es trabajo previo significativo: 2–4 horas de recolección por cada sesión de 8 horas de Rocket.
> **Solución:** Stock de leña seca bajo techo como parte de la preparación — recolectar en días secos, no cuando se necesita.

---

## 5. Calendario de Procesamiento — Temporadas Ecuador

> [!abstract] 📋 PLANIFICACIÓN ESTACIONAL

```mermaid
xychart-beta
    title "Carga de trabajo en deshidratación (horas/semana) por temporada y región"
    x-axis ["Sierra Ene", "Sierra Abr", "Sierra Jul", "Sierra Oct", "Costa Ene", "Costa Abr", "Costa Jul", "Costa Oct"]
    y-axis "Horas/semana para 10 kg seco/sem" 0 --> 25
    bar [18, 22, 10, 15, 22, 25, 14, 18]
```

> | Período | Sierra | Costa | Amazonía | Estrategia recomendada |
> |---------|--------|-------|----------|----------------------|
> | Dic–Mar | Lluvia → más Rocket, menos solar | Temporada húmeda → máxima Rocket | Alta humedad permanente → Rocket siempre | Priorizar secado en interiores |
> | Abr–May | Lluvias fuertes | Temporada húmeda final | Alta humedad | Reducir carga; procesar solo excedentes críticos |
> | Jun–Sep | **ÉPOCA SECA** → solar óptimo | Transición → solar creciente | HR sigue alta | **MÁXIMA PRODUCCIÓN** en Sierra; aumentar stock |
> | Oct–Nov | Inicio lluvias | Costa seca aún | Alta humedad | Procesar antes de las lluvias de Sierra |

> **Regla de estacionalidad Cassandra:**
> En Sierra, la ventana Jun–Sep es la temporada de producción masiva de deshidratados. El resto del año se procesa con Rocket y se consume lo almacenado. **El ratio óptimo: 3 meses de producción intensa → 9 meses de consumo.**

---

## 6. Formación Mínima del Operador

> [!tip] 📋 COMPETENCIAS NECESARIAS

> | Competencia | Tiempo de aprendizaje | Nivel de criticidad |
> |------------|----------------------|---------------------|
> | Test de completitud (peso, visual, táctil) | 2–3 sesiones | 🔴 CRÍTICA |
> | Control de temperatura en Rocket (sin termómetro) | 3–5 sesiones | 🔴 CRÍTICA |
> | Detección de case hardening | 2 sesiones | 🟠 ALTA |
> | Corte uniforme al grosor correcto | 5–10 sesiones | 🟠 ALTA |
> | Gestión del acondicionamiento | 1 sesión teórica + 1 práctica | 🟡 MEDIA |
> | Sistema PEPS en almacén | 1 sesión teórica | 🟡 MEDIA |
>
> **Tiempo total de formación práctica:** 3–4 semanas con supervisión de alguien experimentado, o 6–8 semanas de práctica autónoma con errores controlados.

> [!info] 🔗 REFERENCIAS CRUZADAS
> - **NTAG-6.1** — Guía Antológica de la sección (navegación técnica)
> - **NPE-6.1.8** — Rocket: la infraestructura central del sistema
> - **PC-6.1-T3** — Tabla maestra de tiempos: base para el cálculo de cargas
