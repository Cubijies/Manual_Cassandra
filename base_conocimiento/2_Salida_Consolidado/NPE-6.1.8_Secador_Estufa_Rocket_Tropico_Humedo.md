---
título: "NPE-6.1.8 — Construcción de Secador con Estufa Rocket para Trópico Húmedo"
código: NPE-6.1.8
capítulo: 6
sección: 6.1
tipo: NPE
subtipo: infraestructura-deshidratación
estado: completo
versión: 1.0
fecha: 2026-06-04
región: Ecuador — Costa húmeda / Amazonía / Piedemonte
biomas:
  - costa-húmeda
  - amazonía-baja
  - amazonía-alta
  - piedemonte-amazónico
  - estribaciones-occidentales
conecta_con:
  - NPE-6.1.0
  - NPE-6.1.7
  - NPE-6.1.9
  - NPE-6.1.10
  - NPE-6.1.11
  - PC-6.1-T3
  - NTA-6.1.5
  - PC-6.5
tags:
  - estufa-rocket
  - secador-solar
  - deshidratación
  - trópico-húmedo
  - infraestructura
  - construcción
  - Amazonía
  - Costa
  - doctrina-cassandra
---

# NPE-6.1.8 — Construcción de Secador con Estufa Rocket para Trópico Húmedo

> [!abstract] 📋 ALCANCE DE ESTE PROTOCOLO
> En trópico húmedo — Costa ecuatoriana (dic–may) y Amazonía durante todo el año — la humedad relativa permanente (75–95%) hace que el secado solar pasivo sea insuficiente, lento y peligroso: la carne, el pescado y los vegetales desarrollan moho antes de alcanzar actividad de agua segura. Este protocolo resuelve ese problema con la **estufa Rocket integrada a una cámara de deshidratación**: una solución de construcción local, materiales de campo, capaz de procesar grandes volúmenes de alimento con mínimo combustible y sin electricidad.
>
> La estufa Rocket no es una opción de lujo — en Amazonía y Costa húmeda **es la única técnica de deshidratación confiable** disponible sin electricidad.

---

## 1. Fundamento Técnico — Por Qué el Trópico Húmedo Invalida el Secado Solar

> [!note] 🔬 LA CIENCIA DETRÁS
>
> **Presión de vapor y equilibrio higroscópico:** Todo alimento tiende a equilibrar su contenido de agua con la humedad relativa (HR) del aire circundante. La relación se describe mediante las **isotermas de sorción**:
>
> | HR del aire | aw de equilibrio aproximada | Estado del alimento en equilibrio |
> |-------------|----------------------------|-----------------------------------|
> | 95% | 0.95 | Prácticamente fresco — deterioro en horas |
> | 80% | 0.80 | Zona de crecimiento fúngico activo |
> | 70% | 0.70 | Límite mínimo de seguridad microbiológica |
> | 60% | 0.60 | Estabilidad buena |
> | 50% | 0.50 | Estabilidad excelente — meta Sierra |
>
> **Consecuencia directa:** En Amazonía con HR = 85–95%, un alimento expuesto al aire ambiente **nunca puede bajar su aw por debajo de 0.85–0.95**, sin importar cuántos días esté "al sol". El sol calienta la superficie, pero la humedad del aire re-humedece el interior continuamente. El resultado es una corteza aparentemente seca sobre un núcleo con aw > 0.90 — condición ideal para *Clostridium* si se almacena herméticamente (ver NTA-6.0.3).
>
> **Solución: deshidratación forzada por temperatura + flujo de aire caliente y seco.** Al calentar el aire, su capacidad de absorción de vapor de agua aumenta exponencialmente (Ley de Clausius-Clapeyron): aire a 60°C puede transportar ~8 veces más vapor que aire a 20°C. La estufa Rocket genera ese aire caliente; la cámara de secado lo dirige sobre el alimento y lo evacúa cargado de vapor — arrastrando la humedad del alimento hacia afuera de manera continua y controlada.

> [!info] 📐 PRINCIPIO DE LA ESTUFA ROCKET
> La estufa Rocket (diseño Aprovecho Research Center, 1982) se basa en tres principios físicos combinados:
>
> 1. **Cámara de combustión en L:** El combustible (ramas delgadas) se alimenta horizontalmente; el fuego se concentra en el codo vertical → temperatura de llama 600–900°C con madera seca
> 2. **Tiro natural por chimenea interna:** El calor genera convección que aspira aire fresco por abajo y expulsa gases calientes por arriba → combustión completa, mínimo humo
> 3. **Aislamiento del cuerpo:** La masa térmica alrededor de la cámara retiene calor y reduce pérdidas → eficiencia 3–5× mayor que fogón abierto
>
> Integrado a una cámara de secado, ese calor se convierte en flujo de aire caliente y seco dirigido sobre los alimentos.

---

## 2. Diseño del Sistema: Estufa Rocket + Cámara de Secado

> [!example] 🖼️ [IMG-01]
> **Prompt:** Technical field-guide illustration. Cross-section diagram of a Rocket stove integrated with a drying chamber. The rocket stove (L-shaped combustion chamber with vertical chimney) is built from bricks and clay on the left. A horizontal duct connects the stove's heat output to the base of a rectangular wooden drying cabinet on the right. Inside the cabinet: three wire mesh shelves loaded with food slices. Hot air flows upward through the shelves and exits through a screened vent at the top. Arrows show airflow direction. Labels in Spanish: "cámara de combustión", "chimenea", "ducto de calor", "cámara de secado", "bandejas de malla", "salida de vapor", "entrada de aire fresco". Earthy technical illustration style, muted tones, detailed cross-section view.

> [!abstract] 📐 VISTA GENERAL DEL SISTEMA

```
SISTEMA INTEGRADO: ESTUFA ROCKET + CÁMARA DE SECADO
════════════════════════════════════════════════════

  ESTUFA ROCKET          DUCTO          CÁMARA DE SECADO
  ┌─────────────┐      ╔══════╗      ┌──────────────────────┐
  │             │      ║      ║      │  ┌────────────────┐  │
  │  CHIMENEA   │      ║ AIRE ║      │  │ BANDEJA 3 (top)│  │ ← Salida vapor
  │     ↑       │      ║ CAL. ║      │  └────────────────┘  │   (vent superior)
  │  ┌──┴──┐    │      ║  →   ║      │  ┌────────────────┐  │
  │  │CÁMARA│   ├──────╢      ╟──────┤  │ BANDEJA 2      │  │
  │  │ EN L │   │      ║      ║      │  └────────────────┘  │
  │  └──┬──┘    │      ╚══════╝      │  ┌────────────────┐  │
  │     │       │                   │  │ BANDEJA 1(bot) │  │
  │  [LEÑA →]   │                   │  └────────────────┘  │
  │  entrada     │                   │                      │
  └─────────────┘                   └──────────────────────┘
       ↑                                        ↑
  Alimentación                        Entrada aire fresco
  continua ramas                      (base posterior)
  delgadas (Ø < 5 cm)
```

---

## 3. Materiales y Herramientas

> [!tip] 🛠️ LISTA DE MATERIALES — DOS VERSIONES

> **VERSIÓN A — Mampostería (permanente, óptima):**
>
> | Material | Cantidad | Observación |
> |----------|----------|-------------|
> | Ladrillos refractarios o comunes cocidos | 40–60 unidades | Refractarios: duran 5+ años; comunes: 1–2 años con uso intensivo |
> | Adobe o mezcla de barro + paja | 15–20 kg | Para rellenar juntas y revestir; NO usar cemento Portland en cámara de combustión (se agrieta por calor) |
> | Arena gruesa | 5 kg | Mezcla con barro |
> | Madera dura para cámara (opcional) | Tablas 2 cm grosor | Para el cuerpo de la cámara de secado |
> | Malla metálica galvanizada (Ø 3–5 mm) | 2 m² | Bandejas de secado |
> | Tubo metálico o tejas canal | 1 m | Ducto de conexión estufa-cámara |
> | Bisagras + pestillo | 2 pares | Para puerta de cámara |
> | Tela de malla fina (mosquitera) | 0.5 m² | Vent superior (impide insectos) |
> | Termómetro de dial o digital | 1 | Para monitoreo de temperatura interior |

> **VERSIÓN B — Campo (temporal, sin ladrillo):**
>
> | Material | Cantidad | Observación |
> |----------|----------|-------------|
> | Piedras medianas uniformes | 30–40 unidades | Reemplaza ladrillos; menos eficiente térmicamente |
> | Barro mezclado con fibra vegetal | 20 kg | Mortero y revestimiento; fibra = paja, hoja seca, aserrín |
> | Madera verde (para cámara de secado) | Tablas o caña | Caña guadúa: ideal en Amazonía/Costa |
> | Hojas de bijao o palmera | 15–20 hojas grandes | Techo y sellado de la cámara |
> | Ramas de caña o bambú | 10 varas | Bandejas de secado |
> | Tela de yute o costal de fique | 1 m² | Filtro de vent superior |

> **HERRAMIENTAS:**
> ```
> Pala o azadón       → excavación de base y mezcla de barro
> Balde               → mezcla y acarreo
> Nivel de burbuja    → alineación de cámara de combustión
> Sierra o machete    → corte de madera/caña
> Martillo + clavos   → ensamble de cámara de secado
> Metro o cordel      → medidas
> ```

---

## 4. Construcción de la Estufa Rocket

> [!tip] ✅ PASO A PASO — ESTUFA ROCKET

### 4.1 Preparación de la base

```
PASO 1: Selección de ubicación
──────────────────────────────
Superficie: plana, nivelada, no combustible
Distancia mínima de estructuras combustibles: 1.5 m
Orientación: entrada de leña a sotavento del viento
predominante (el viento NO debe golpear directo en
la boca de alimentación → sofoca la llama)

PASO 2: Base de nivelación
──────────────────────────
Excavar 5–10 cm → nivelar → compactar
Colocar capa de piedras planas o ladrillos secos
como base aislante del suelo
(el suelo húmedo absorbe calor → reduce eficiencia)
```

### 4.2 Construcción de la cámara en L

> [!note] 🔬 GEOMETRÍA CRÍTICA
> Las proporciones de la cámara en L determinan el tiro. Si el canal horizontal es demasiado largo respecto al vertical, el tiro se pierde. La relación óptima es: **canal vertical = 2–3× la longitud del canal horizontal**.

```
DIMENSIONES OPERATIVAS (escala doméstica):

  Canal horizontal (alimentación de leña):
  ┌──────────────────────────────────┐
  │← ─ ─ ─ 30–35 cm ─ ─ ─ →│
  │  altura interna: 15–18 cm        │
  │  ancho interno:  12–15 cm        │
  └──────────────────────────────────┘

  Canal vertical (chimenea interna):
  ┌──────────┐
  │↕ 60–80cm │  ← altura mínima 60 cm
  │ 12–15 cm │  ← mismo ancho que horizontal
  │ de ancho  │
  └──────────┘

VISTA LATERAL — CÁMARA EN L:

        ┌───┐   ← salida de gases calientes
        │   │     (aquí conecta el ducto a cámara de secado)
        │   │
        │ ↑ │   canal vertical (60–80 cm)
        │   │
        └─┬─┘
          │
     ─────┘ ← codo (el punto de mayor temperatura)
     │
     │→→→│ canal horizontal (30–35 cm)
     │
     ← boca de alimentación (abierta)
```

### 4.3 Procedimiento de construcción capa por capa

```
CAPA 1 (base):
Ladrillos planos formando el piso del canal horizontal
└── nivelar con barro

CAPA 2–4 (paredes canal horizontal):
Ladrillos en pie formando las paredes laterales
del canal de alimentación de leña
└── juntas selladas con barro

CAPA 5–6 (techo canal horizontal):
Ladrillos planos formando el techo del canal
└── dejar la abertura del codo sin tapar

CAPA 7–14 (paredes canal vertical):
Ladrillos en pie subiendo la chimenea interna
└── las 4 paredes del canal vertical
└── misma sección transversal que el horizontal

CAPA 15+ (masa térmica exterior):
Rellenar el exterior de toda la estructura L
con mezcla de barro + arena + fragmentos de ladrillo
hasta crear un cuerpo sólido
```

> [!warning] ⚠️ PUNTOS CRÍTICOS DE CONSTRUCCIÓN
>
> 1. **Codo de la L:** La junta entre el canal horizontal y el vertical debe ser lo más suave posible — sin ángulo abrupto de 90°. Un codo con curva de 5–8 cm de radio mejora el tiro en ~20%.
>
> 2. **Sin cemento Portland en la cámara de combustión:** El calor (600–900°C) agrieta el cemento Portland en la primera semana de uso. Usar solo barro + arena. Opcionalmente: barro + sal + ceniza (aumenta resistencia térmica).
>
> 3. **Curado de la estufa antes del primer uso real:** Encender 3 fuegos pequeños progresivos (15 min, 30 min, 45 min) con un día de secado entre cada uno. El curado evita agrietamientos por evaporación brusca del agua del barro.
>
> 4. **Boca de alimentación SIN tapa:** La estufa Rocket necesita entrada de aire por la boca de leña. No cerrar. La leña se introduce horizontal y se empuja progresivamente según se consume.

---

## 5. Construcción de la Cámara de Secado

> [!tip] ✅ PASO A PASO — CÁMARA DE SECADO

### 5.1 Dimensiones y diseño

```
CÁMARA DE SECADO — VISTA FRONTAL Y LATERAL

FRONTAL:                        LATERAL:
┌──────────────────────┐        ┌──────────────────┐
│  [VENT sup + malla]  │        │ [vent]           │
│  ┌────────────────┐  │        │ ┌──────────────┐ │
│  │  BANDEJA 3     │  │        │ │  BANDEJA 3   │ │
│  ├────────────────┤  │        │ ├──────────────┤ │
│  │  BANDEJA 2     │  │        │ │  BANDEJA 2   │ │
│  ├────────────────┤  │        │ ├──────────────┤ │
│  │  BANDEJA 1     │  │        │ │  BANDEJA 1   │ │
│  └────────────────┘  │        │ └──────────────┘ │
│  [PUERTA CON BISAGRA]│        │ [entrada calor]  │
└──────────────────────┘        └──────────────────┘

   ← 60–80 cm →                   ← 40–50 cm →
        ↕
     80–100 cm

DIMENSIONES INTERNAS RECOMENDADAS:
Ancho:      60–80 cm
Profundidad: 40–50 cm
Alto total:  80–100 cm
Separación entre bandejas: 20–25 cm (espacio para circulación de aire)
```

### 5.2 Construcción — Versión Alfa (madera)

```
ESTRUCTURA:
Marco de listones de madera dura 5×5 cm
└── ensamble con clavos o tarugos + cola de carpintero
└── revestimiento exterior: tablas de 2 cm o láminas de OSB

BANDEJAS:
Marco de madera 3×3 cm + malla metálica galvanizada
tensada y grapada
└── 3 bandejas deslizantes sobre rieles internos
└── separación regulable

PUERTA FRONTAL:
Marco de madera + tabla o lámina de metal
└── bisagra lateral o superior
└── cierre con pestillo o gancho
└── sello perimetral con tira de goma o espuma
    (reduce fugas de calor → mayor eficiencia)

ENTRADAS Y SALIDAS DE AIRE:
┌─────────────────────────────────────────────────┐
│  Entrada inferior (conexión al ducto de estufa):│
│  Orificio 10×10 cm o tubo metálico Ø 10 cm     │
│  en la base posterior de la cámara              │
│                                                 │
│  Salida superior (vent de vapor):               │
│  Orificio 10×15 cm en el techo o pared superior │
│  cubierto con malla fina (antimosquitos)        │
│  ← NUNCA cerrar durante operación               │
└─────────────────────────────────────────────────┘
```

### 5.3 Construcción — Versión Beta (caña guadúa)

```
ESTRUCTURA DE CAÑA:
4 postes verticales de guadúa (Ø 8–10 cm)
└── hincados en el suelo o sobre base de piedras

PAREDES:
Esterilla de guadúa (caña abierta y aplanada)
o láminas de madera loca / bijao superpuesto

TECHO:
Inclinado en un sentido → escurre lluvia
Lámina de zinc o tejas de bijao en capas gruesas

BANDEJAS:
Varas de caña delgada (Ø 1–2 cm) atadas en paralelo
con espaciado 1–1.5 cm (permite paso de aire)
└── apoyadas en travesaños o clavadas en marco

SELLADO:
Hojas de bijao frescos en paredes externas
(se secan y contraen → sellan juntas)
Barro aplicado en juntas de la base y ducto
```

---

## 6. El Ducto de Conexión

> [!note] 🔬 PRINCIPIO FÍSICO DEL DUCTO
> El ducto conduce el calor de la chimenea interna de la estufa hacia la base de la cámara. Su diseño determina cuánto calor llega y a qué temperatura. Un ducto largo enfría el aire antes de entrar a la cámara. Un ducto corto con buen aislamiento mantiene temperatura.

```
DISEÑO DEL DUCTO:

  ESTUFA                              CÁMARA
  ┌─────┐                            ┌─────┐
  │     │═════════════════════════════│     │
  │     │   DUCTO (30–80 cm largo)    │     │
  └─────┘                            └─────┘

OPCIONES DE MATERIAL PARA EL DUCTO:
┌──────────────────┬────────────────────┬──────────────────┐
│ Material         │ Ventaja            │ Desventaja       │
├──────────────────┼────────────────────┼──────────────────┤
│ Tubo metálico    │ Duradero, sellado  │ Requiere soldad. │
│ (acero/hierro)   │ perfecto           │ o encontrar tubo │
├──────────────────┼────────────────────┼──────────────────┤
│ Tejas canal      │ Materiales locales │ Juntas requieren  │
│ superpuestas     │ fáciles de obtener │ sellado con barro│
├──────────────────┼────────────────────┼──────────────────┤
│ Ladrillos en     │ Sin materiales      │ Trabajo intensivo│
│ canal enterrado  │ adicionales        │ permanente       │
├──────────────────┼────────────────────┼──────────────────┤
│ Caña guadúa      │ Inmediato en campo │ Dura 1–2 temporad│
│ ahumada          │                    │ requiere reemplazo│
└──────────────────┴────────────────────┴──────────────────┘

AISLAMIENTO DEL DUCTO:
Envolver con arcilla + paja (2–3 cm de capa)
→ reduce pérdida de calor en el ducto
→ mantiene temperatura de entrada a la cámara 10–15°C más alta
```

---

## 7. Operación del Sistema

> [!tip] ✅ PROTOCOLO DE OPERACIÓN DIARIA

### 7.1 Arranque

```
SECUENCIA DE ARRANQUE:
1. Verificar que todas las bandejas estén cargadas
   y la puerta cerrada (no arrancar con puerta abierta)

2. Preparar combustible:
   Ramas SECAS, Ø < 5 cm, longitud = largo del canal horizontal
   ─── NUNCA leña húmeda (genera vapor → re-humedece alimentos)
   ─── NUNCA leña con resinas tóxicas para cámara de alimentos:
       pino con alquitrán excesivo, caucho, plástico

3. Encender con material fino (virutas, hojas secas, papel)
   en el codo de la L → soplar suavemente hasta llama establecida

4. Añadir ramas medianas → luego el grueso del combustible
   empujando horizontalmente conforme se consume

5. Esperar 10–15 min hasta que la cámara alcance temperatura
   operativa: 50–70°C interior (medir con termómetro)
```

### 7.2 Temperatura objetivo y control

> [!warning] ⚠️ CONTROL DE TEMPERATURA — CRÍTICO
>
> | Temperatura interior cámara | Efecto | Acción |
> |----------------------------|--------|--------|
> | < 45°C | Secado insuficiente: favorece crecimiento de moho termófilo | Aumentar combustible |
> | **50–65°C** | **ZONA ÓPTIMA:** secado eficiente sin cocción | **Mantener** |
> | 65–75°C | Secado muy rápido: posible endurecimiento superficial (case hardening) que atrapa humedad interior | Reducir combustible o entreabrir vent |
> | > 80°C | Cocción: el alimento se cocina en lugar de secarse. Pérdida de textura y posibles compuestos indeseados en carnes | **Reducir urgente** |
>
> **Control de temperatura sin termómetro (método Gamma):**
> Introducir la mano en la cámara → debe ser tolerable por 5 segundos pero claramente caliente. Si quema inmediatamente → demasiado caliente. Si es apenas tibia → insuficiente.

> [!note] 🔬 CASE HARDENING — EL ERROR TÉCNICO MÁS COSTOSO
> El "case hardening" (endurecimiento superficial) ocurre cuando la temperatura es demasiado alta al inicio del secado: las proteínas y almidones superficiales se desnaturalizan y gelatinizan formando una costra impermeable. Esta costra **atrapa la humedad interior** — el alimento queda seco por fuera y húmedo por dentro, con aw interna > 0.90, pero la costra engaña al evaluador visual. Es uno de los mecanismos más insidiosos de falla de conserva. **Solución: temperatura máxima de 65°C durante las primeras 2 horas de secado.**

### 7.3 Carga de bandejas y flujo de aire

```
DISTRIBUCIÓN ÓPTIMA EN BANDEJAS:

BANDEJA SUPERIOR (más caliente, más seca):
→ Alimentos que toleran más calor: carnes, raíces gruesas
→ O alimentos en fase final de secado (ya parcialmente secos)

BANDEJA MEDIA:
→ Alimentos de grosor medio: frutas en mitades, pescado
→ Rotación a esta posición en el día 2

BANDEJA INFERIOR (más fría, más húmeda):
→ Alimentos delicados: hierbas, flores, vegetales de hoja
→ O alimentos recién cargados, inicio del proceso

ROTACIÓN:
┌─────────────────────────────────────────────────┐
│ Cada 3–4 horas: rotar las bandejas de posición  │
│ Inferior → Media → Superior → (retirar si listo) │
│                                                  │
│ Dentro de cada bandeja: voltear cada pieza       │
│ cada 2–3 horas (uniformidad de secado)           │
└─────────────────────────────────────────────────┘

DENSIDAD DE CARGA:
Las piezas NO deben tocarse entre sí
Espacio mínimo entre piezas: 1–2 cm
El aire debe circular libremente entre cada pieza
```

### 7.4 Alimentación de combustible

```
RITMO DE ALIMENTACIÓN:
Ramas delgadas (Ø 2–3 cm): cada 10–15 min
Ramas medianas (Ø 4–5 cm): cada 20–30 min

SEÑAL DE TEMPERATURA BAJA:
→ Añadir ramas, no soplar (soplar en la cámara
  de conexión introduce ceniza al alimento)

SEÑAL DE TEMPERATURA ALTA:
→ Reducir leña + abrir levemente el vent superior
→ NO abrir la puerta de la cámara durante operación
  (introduce aire frío húmedo que arruina el proceso)
```

---

## 8. Tiempos de Secado con Estufa Rocket en Trópico Húmedo

> [!info] 📊 TABLA DE TIEMPOS OPERATIVOS

> | Alimento | Grosor/Presentación | Tiempo total (50–65°C) | aw objetivo | Señal de listo |
> |----------|--------------------|-----------------------|-------------|----------------|
> | Carne (res/cerdo) en tiras | 0.5–1.0 cm | 6–10 horas | < 0.75 | Rígida, café uniforme, no deja marca húmeda |
> | Pescado entero pequeño | Ø 3–5 cm | 10–16 horas | < 0.75 | Rígido, blanco-amarillo opaco hasta el centro |
> | Pescado en filetes | 1.0–1.5 cm | 8–12 horas | < 0.75 | Rígido, sin traslucidez |
> | Yuca / papa en rodajas | 0.3–0.5 cm | 4–6 horas | < 0.60 | Crujiente, quiebra limpio |
> | Plátano verde en rodajas | 0.3–0.5 cm | 4–7 horas | < 0.60 | Rígido, color crema-beige uniforme |
> | Plátano maduro en tiras | 0.5–1.0 cm | 5–8 horas | < 0.65 | Flexible pero sin humedad superficial |
> | Mango en láminas | 0.5–0.8 cm | 5–8 horas | < 0.65 | Coriáceo, pegajoso pero sin humedad |
> | Papaya en cubos | 1.0–1.5 cm | 6–10 horas | < 0.65 | Firme, translucidez resuelta |
> | Coco rallado | 0.3–0.5 cm capa | 2–4 horas | < 0.65 | Suelto, no apelmazado |
> | Hierbas (hoja entera) | Natural | 1–2 horas | < 0.60 | Crujiente, se pulveriza al tocar |
> | Cacao en grano | Grano entero | 8–12 horas | < 0.65 | Cáscara seca, cotiledon duro |
> | Chontaduro en rodajas | 1.0–1.5 cm | 8–14 horas | < 0.70 | Duro, sin zonas blandas |

> [!warning] ⚠️ LOS TIEMPOS SON ORIENTATIVOS
> Varían según la humedad relativa del ambiente externo, la temperatura interior real de la cámara y el tamaño exacto de los cortes. El **test de peso** es el único criterio confiable: el alimento debe haber perdido ≥ 65% de su peso inicial para carnes y pescados, ≥ 70% para frutas y vegetales almidonados.

---

## 9. Consumo de Combustible y Planificación

> [!info] 📐 EFICIENCIA ENERGÉTICA DE LA ESTUFA ROCKET

```mermaid
xychart-beta
    title "Comparación de consumo de leña (kg/hora) por tipo de fogón"
    x-axis ["Fogón abierto", "Fogón 3 piedras", "Estufa convencional", "Estufa Rocket"]
    y-axis "kg de leña por hora de secado eficiente" 0 --> 5
    bar [4.5, 3.8, 2.5, 1.1]
```

> **Consumo típico de la estufa Rocket para deshidratación:**
> - Sesión de 8 horas de secado: **8–12 kg de ramas secas** (Ø < 5 cm)
> - Equivalente en fogón abierto: 35–40 kg (3–4× más)
> - Capacidad de procesamiento por sesión (cámara estándar 60×50×90 cm): **4–8 kg de alimento fresco** → 1–2.5 kg de producto seco
>
> **Planificación de combustible para trópico húmedo:**
> ```
> Si la sesión de cosecha grande es 1 vez/semana:
> Combustible por semana: 10–15 kg de ramas secas
>
> STOCK MÍNIMO CASSANDRA (para 2 semanas de operación):
> 25–30 kg de leña seca almacenada bajo techo
> (en trópico húmedo, la leña mojada NO sirve y no seca rápido)
>
> REGLA DE COLECCIÓN:
> Por cada kg de alimento que entra al proceso →
> recolectar 1.5 kg de ramas secas como reposición
> ```

> [!tip] 🌿 MADERAS RECOMENDADAS EN ECUADOR
>
> | Región | Maderas óptimas (alta densidad calorífica, poco humo) |
> |--------|------------------------------------------------------|
> | Amazonía | Guayacán, chuncho seco, cedro seco, tagua seca |
> | Costa | Guachapelí, sapote, muyuyo, algarrobo |
> | Piedemonte | Laurel seco, nogal, roble de campo |
>
> **EVITAR absolutamente:** Maderas con látex o resinas tóxicas (caucho, sangre de drago verde, balsa húmeda). El humo de estas maderas deposita compuestos aromáticos policíclicos (PAH) sobre el alimento.

---

## 10. Mantenimiento y Vida Útil del Sistema

> [!abstract] 📋 PROTOCOLO DE MANTENIMIENTO

```
DESPUÉS DE CADA USO (diario):
□ Retirar ceniza de la cámara de combustión
  (la ceniza acumulada obstruye el tiro)
□ Limpiar con trapo húmedo el interior de la cámara de secado
  (grasa y azúcares de alimentos se adhieren a paredes)
□ Inspeccionar bandejas de malla: limpiar residuos,
  verificar que no haya perforaciones (insectos)

SEMANAL:
□ Inspeccionar juntas de barro del cuerpo de la estufa
  → rellenar grietas menores con barro fresco
□ Verificar el ducto de conexión: sin obstrucciones
□ Revisar el sello de la puerta de la cámara

MENSUAL:
□ Re-revestir zonas con desgaste con mezcla de barro
□ En versión caña: inspeccionar cámara por humedad estructural
  → reemplazar hojas de bijao deterioradas
□ Revisar bandejas por corrosión (en zona costera: alta)

VIDA ÚTIL ESTIMADA:
Versión ladrillo + barro:      3–7 años con mantenimiento regular
Versión piedra + barro:        2–4 años
Versión caña (campo temporal): 1 temporada (3–6 meses)
Bandejas de malla metálica:    2–5 años según calidad del galvanizado
```

---

## 11. Integración con Técnicas Adyacentes

> [!info] 🔗 USO COMBINADO CON OTRAS TÉCNICAS DEL CAPÍTULO 6
>
> La estufa Rocket no solo sirve para deshidratación:
>
> **Con PC-6.5 (Ahumado):**
> Añadiendo viruta de madera aromática (naranjo, café, cacao) al combustible en los últimos 30–60 minutos del proceso → el alimento recibe impregnación de humo fría (el ducto enfría el humo antes de llegar a la cámara). Produce un secado-ahumado simultáneo de baja intensidad — especialmente eficaz para pescado y carnes.
>
> **Con NPE-6.3 (Fermentación + Secado):**
> Algunos fermentados requieren secado post-fermentación para conservación a largo plazo (ej. cacao fermentado, yuca fermentada para fariña). La estufa Rocket permite ese segundo secado en trópico húmedo.
>
> **Con PC-6.9 (Granos):**
> El secado de granos recién cosechados (maíz, arroz con cáscara) a 50–55°C por 4–6 horas reduce la humedad de 20–25% a < 13% — umbral de almacenamiento seguro. **La temperatura no debe superar 55°C para granos destinados a semilla** (destruye viabilidad del embrión; ver PC-5.1).

---

## 12. Diagrama de Flujo del Proceso Completo

```mermaid
flowchart TD
    A([ALIMENTO FRESCO\npost-triage VERDE]) --> B[Preparación:\ncorte al grosor correcto\npre-salado si carne/pescado]
    B --> C[Carga en bandejas\nsin superposición]
    C --> D[Arranque estufa Rocket\ncon leña SECA]
    D --> E{Temperatura cámara\nalcanzada?}
    E -->|< 50°C| F[Aumentar combustible\nEsperar 10 min]
    F --> E
    E -->|50–65°C| G[PROCESO DE SECADO\nAlimentación continua\nde combustible]
    G --> H[Cada 2–3 h:\nvoltear piezas]
    H --> I[Cada 3–4 h:\nrotar bandejas]
    I --> J{¿Temperatura\nfuera de rango?}
    J -->|> 65°C| K[Reducir leña\nAbrir vent parcial]
    J -->|< 50°C| L[Añadir leña]
    J -->|50–65°C| M{Test visual:\ntraslucidez resuelta?}
    K --> M
    L --> M
    M -->|NO| G
    M -->|SÍ| N[TEST DE PESO:\npérdida ≥ 65%?]
    N -->|NO| G
    N -->|SÍ| O[Test táctil:\nseco sin marca húmeda?]
    O -->|NO| G
    O -->|SÍ| P[Retirar y enfriar\na temperatura ambiente]
    P --> Q[ALMACENAMIENTO\nsegún PC-6.1-T4]
    Q --> R([RESERVA CONSOLIDADA])
```

---

## 13. Resumen Ejecutivo — Parámetros Operativos

> [!abstract] 📋 PARÁMETROS CASSANDRA — ESTUFA ROCKET + CÁMARA DE SECADO

> | Parámetro | Valor |
> |-----------|-------|
> | Temperatura operativa cámara | 50–65°C |
> | Temperatura máxima absoluta | 75°C (riesgo de case hardening) |
> | Temperatura mínima aceptable | 48°C |
> | Combustible por sesión de 8 h | 8–12 kg de ramas secas (Ø < 5 cm) |
> | Capacidad de carga por sesión | 4–8 kg de alimento fresco |
> | Rendimiento típico (peso seco) | 25–35% del peso fresco (carnes/pescado); 20–30% (frutas/vegetales) |
> | Pérdida de peso mínima aceptable | 65% (carnes/pescado); 70% (frutas/vegetales) |
> | Tiempo de curado del barro | 3 fuegos progresivos antes del uso real |
> | Vida útil versión ladrillo | 3–7 años con mantenimiento |
> | Ventaja vs. fogón abierto | 3–4× menos combustible por kg seco producido |

> [!danger] 🚨 LO QUE INVALIDA TODO EL PROCESO
> 1. **Leña húmeda:** genera vapor que re-humedece el alimento dentro de la cámara
> 2. **Temperature > 80°C:** cocina el alimento en lugar de secarlo — falso secado
> 3. **Piezas superpuestas en bandejas:** el aire no circula, el secado es irregular
> 4. **Almacenar sin test de peso:** el principal vector de falla de conserva en trópico húmedo
> 5. **Abrir la puerta durante operación:** introduce aire frío húmedo — reinicia el proceso desde cero térmicamente

> [!info] 🔗 REFERENCIAS CRUZADAS
> - **NPE-6.1.0** — Fundamentos de deshidratación: parámetros de aw y umbrales
> - **NTA-6.0.3** — Botulismo: riesgos del secado incompleto en conservas herméticas
> - **NTA-6.1.5** — Nota técnica microbiológica del proceso de secado
> - **PC-6.1-T3** — Tabla completa de tiempos y temperaturas por alimento
> - **PC-6.1-T4** — Empaquetado y almacenamiento a largo plazo
> - **PC-6.5** — Ahumado: integración con secado en estufa Rocket
> - **PC-6.9** — Almacenamiento de granos: secado previo de granos húmedos
