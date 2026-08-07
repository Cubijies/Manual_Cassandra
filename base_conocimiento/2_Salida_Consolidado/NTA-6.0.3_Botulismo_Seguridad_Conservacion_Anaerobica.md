---
título: "NTA-6.0.3 — Botulismo y Seguridad en Conservación Anaeróbica"
código: NTA-6.0.3
capítulo: 6
sección: 6.0
tipo: NTA
subtipo: seguridad-crítica
estado: completo
versión: 1.0
fecha: 2026-06-03
región: Ecuador (Sierra / Costa / Amazonía)
biomas: todos
criticidad: MÁXIMA — riesgo de muerte
conecta_con:
  - NTA-6.0.2
  - PC-6.2
  - NPE-6.2.1
  - NPE-6.2.4
  - PC-6.3
  - PC-6.4
  - PC-6.5
  - PC-6.6
  - NTA-6.2.1
  - NTA-6.3.6
tags:
  - botulismo
  - clostridium-botulinum
  - seguridad-alimentaria
  - conservas-anaeróbicas
  - toxinas
  - doctrina-cassandra
  - emergencia-médica
---

# NTA-6.0.3 — Botulismo y Seguridad en Conservación Anaeróbica

> [!danger] 🚨 DOCUMENTO DE LECTURA OBLIGATORIA
> Esta nota técnica aborda el **único patógeno de conservación con potencial de causar la muerte de toda una familia en una sola comida, sin síntomas de advertencia en el alimento**. El botulismo no huele. No cambia el color. No altera visiblemente la textura. Mata. En un escenario post-colapso sin acceso a UCI y antitoxina, es **100% letal** con alta probabilidad.
>
> **Antes de elaborar cualquier conserva cerrada o anaeróbica, esta NTA debe ser conocida por todos los miembros del grupo.**

---

## 1. El Agente: *Clostridium botulinum*

> [!note] 🔬 MICROBIOLOGÍA — LA CIENCIA DETRÁS
>
> **¿Qué es?** Una bacteria anaerobia estricta, Gram-positiva, formadora de esporas. Existe en forma vegetativa (célula activa) y espora (forma latente extremadamente resistente).
>
> **¿Por qué es única?**
>
> | Característica | Implicación práctica |
> |---------------|---------------------|
> | Anaerobia estricta | Solo crece donde NO hay oxígeno → las conservas cerradas son su hábitat ideal |
> | Formadora de esporas | Las esporas sobreviven ebullición a 100°C por más de 6 horas; requieren 121°C (autoclave) para destrucción confiable |
> | Produce toxina botulínica | La toxina más potente conocida por la biología: DL₅₀ ~1–2 ng/kg en humanos |
> | La toxina es termolábil | La toxina (no la espora) se destruye a 80°C × 10 minutos o 100°C × 1 minuto |
> | Sin indicadores sensoriales | Conservas contaminadas pueden verse, oler y saber normalmente |
>
> **Tipos de toxina:** A, B, E, F (causan botulismo humano). En Ecuador, el tipo A y E son los más documentados en conservas domésticas.

> [!note] 🔬 CICLO DE INFECCIÓN EN CONSERVAS
>
> ```
> Esporas en suelo/alimento
>         ↓
> Alimento ingresa a conserva cerrada
> (ambiente anaeróbico)
>         ↓
> Esporas germinan → forma vegetativa
> (requiere: pH > 4.6, aw > 0.93, temperatura 4–48°C)
>         ↓
> Bacteria crece y produce toxina botulínica
> (10³–10⁸ ng/conserva — dosis letal: 1–2 ng/kg peso)
>         ↓
> Consumo del alimento → absorción en intestino
>         ↓
> Toxina bloquea liberación de acetilcolina
> en unión neuromuscular
>         ↓
> Parálisis flácida descendente → muerte por
> fallo respiratorio (sin ventilador mecánico)
> ```

---

## 2. Condiciones de Crecimiento y Producción de Toxina

> [!warning] ⚠️ LAS CUATRO CONDICIONES QUE PERMITEN EL BOTULISMO
>
> *C. botulinum* produce toxina **solo cuando se cumplen SIMULTÁNEAMENTE las cuatro condiciones siguientes*:
>
> ### Condición 1 — Ambiente anaeróbico
> - Conservas herméticas (tarros sellados, bolsas al vacío, latas)
> - Alimentos enterrados o cubiertos con aceite sin acidificación
> - Interior de carnes ahumadas gruesas o embutidos
> - Bulbos de ajo o hierbas sumergidas en aceite (altísimo riesgo)
>
> ### Condición 2 — pH > 4.6
> - **Esta es la barrera química más importante y controlable**
> - pH ≤ 4.6: *C. botulinum* NO puede crecer ni producir toxina (inhibición completa)
> - pH > 4.6: zona de peligro
>
> | Alimento | pH típico | Riesgo |
> |----------|-----------|--------|
> | Vinagre comercial 5% | 2.4–2.8 | Sin riesgo |
> | Encurtidos en vinagre (correctos) | 3.5–4.2 | Sin riesgo |
> | Fermentados lácticos (correctos) | 3.4–4.0 | Sin riesgo |
> | Tomate (varía por variedad) | 3.8–4.5 | Zona límite — requiere acidificación adicional |
> | Judías verdes, espárragos, maíz | 5.0–6.5 | **Alto riesgo** |
> | Carnes | 5.4–6.2 | **Alto riesgo** |
> | Pescado | 6.0–6.5 | **Muy alto riesgo** |
> | Ajo en aceite sin acidificar | 5.5–6.3 | **Extremo — documentado en muertes** |
>
> ### Condición 3 — Actividad de agua (aw) > 0.93
> - Los alimentos suficientemente secos (aw < 0.93) inhiben el crecimiento
> - El ahumado/secado parcial NO garantiza aw suficientemente baja en el interior de piezas gruesas
> - Carnes curadas con sal seca correctamente aplicada pueden alcanzar aw 0.87–0.92 — zona segura si se mantiene
>
> ### Condición 4 — Temperatura 4–48°C
> - Rango óptimo: 25–37°C (temperatura ambiente ecuatoriana: siempre en rango de riesgo)
> - < 4°C: crecimiento mínimo o nulo (relevante en Sierra alta; impráctible sin refrigeración)
> - > 48°C: muerte de la forma vegetativa (pero las esporas sobreviven)
> - **En Ecuador no hay "invierno que proteja"** — la temperatura ambiente está siempre en rango de producción de toxina

> [!danger] 🚨 REGLA CRÍTICA
> Si un alimento cumple las cuatro condiciones simultáneamente y no está acidificado ni suficientemente seco → **puede tener botulismo aunque parezca y huela perfectamente normal**.

---

## 3. Alimentos de Alto Riesgo en Contexto Ecuatoriano

> [!warning] ⚠️ MAPA DE RIESGO POR TÉCNICA DE CONSERVACIÓN
>
> ```
> RIESGO MÁXIMO ████████████████ Ajo/hierbas en aceite sin acidificar
> (no hacer jamás) ████████████████ Pescado fermentado sin sal suficiente
>                  ████████████████ Conservas de judías/maíz sin olla a presión
>                  ████████████████ Carnes en aceite o grasa sin pH < 4.6
>
> RIESGO ALTO      ████████████░░░░ Carnes ahumadas gruesas (> 5 cm) mal saladas
>                  ████████████░░░░ Embutidos caseros sin nitratos ni sal suficiente
>                  ████████████░░░░ Tomate enlatado sin acidificación adicional
>
> RIESGO MODERADO  ████████░░░░░░░░ Conservas vegetales en vinagre casero < 4% ácido
>                  ████████░░░░░░░░ Fermentados con sal insuficiente (< 2%)
>
> RIESGO BAJO      ████░░░░░░░░░░░░ Encurtidos en vinagre comercial 5% (correctos)
>                  ████░░░░░░░░░░░░ Fermentados lácticos con ≥ 2% sal y pH logrado
>
> SIN RIESGO       ░░░░░░░░░░░░░░░░ Alimentos secos (aw < 0.85)
> (C. botulinum)   ░░░░░░░░░░░░░░░░ pH ≤ 4.6 confirmado
>                  ░░░░░░░░░░░░░░░░ Procesados a 121°C (autoclave)
> ```

> [!danger] 🚨 CASOS DOCUMENTADOS EN ECUADOR Y REGIÓN
> El Ecuador tiene reportes de brotes de botulismo asociados a:
> - Conservas caseras de ají y vegetales en aceite
> - Chicha fermentada con sellado inadecuado (ambiente anaeróbico + pH insuficiente)
> - Carne de cerdo ahumada con curado deficiente
> - Conservas de palmito caseras (pH 5.5–6.0, bajo ácido → zona de máximo riesgo)
>
> **El palmito en conserva casera SIN olla a presión es una de las conservas más peligrosas de la gastronomía ecuatoriana.**

---

## 4. Barreras de Control — Qué Funciona y Qué No

> [!tip] ✅ BARRERAS QUE SÍ FUNCIONAN

> **BARRERA 1 — Acidificación a pH ≤ 4.6 (la más accesible)**
> - Agregar vinagre al 5% en concentración suficiente para llevar el alimento a pH ≤ 4.6
> - Fermentación láctica exitosa hasta pH 3.4–4.0
> - Usar papel tornasol / tiras de pH para verificar (incorporar a suministros Cassandra)
>
> **BARRERA 2 — Deshidratación a aw < 0.93**
> - Secado completo (ver NPE-6.1.0): carnes jerky, frutas deshidratadas, granos
> - La sal en curado seco extrae agua por ósmosis → baja aw (ver NPE-6.2.1)
> - El ahumado contribuye a reducir aw superficial pero NO garantiza aw interna en piezas gruesas
>
> **BARRERA 3 — Temperatura > 121°C (esporas) o destrucción de toxina (80°C × 10 min)**
> - La toxina (no la espora) se destruye calentando el alimento a 80°C por 10 minutos o 100°C por 1 minuto antes de servir
> - **Si existe CUALQUIER duda sobre una conserva → hervir 10 minutos antes de comer**
> - Las esporas sobreviven ebullición → el problema reaparece si la conserva se guarda mal después
>
> **BARRERA 4 — Sal en concentración inhibitoria**
> - Concentraciones de NaCl > 10% inhiben el crecimiento de *C. botulinum*
> - En salazón seca de carnes: > 100 g sal/kg carne (10%) aplicado uniformemente
> - El "curado completo" implica penetración de sal hasta el hueso — verificable por corte

> [!danger] 🚨 BARRERAS QUE NO FUNCIONAN (errores comunes letales)
>
> ❌ **Ebullición de la conserva completa antes de envasar (sin presión):** Mata bacterias y destruye toxina presente, pero NO destruye esporas. Si el tarro se sella y almacena a temperatura ambiente con pH > 4.6, las esporas germinan y producen toxina nueva.
>
> ❌ **Agregar un "poco" de vinagre:** Si no hay medición de pH final, es imposible saber si se alcanzó la barrera de 4.6. El pH depende del poder buffer del alimento (los vegetales con almidón tienen alto poder buffer — resisten la acidificación).
>
> ❌ **El olor y la apariencia normal:** *C. botulinum* no siempre produce gas visible ni cambios organolépticos. Una conserva con tapa convexa (hinchada) indica gas de otras bacterias, no necesariamente botulismo — pero es señal de alarma. La ausencia de gas NO garantiza ausencia de toxina botulínica.
>
> ❌ **"Lo probé y está bien":** La toxina botulínica en pequeñas dosis puede no causar síntomas inmediatos. Los síntomas aparecen 6 horas a 10 días después de la exposición. "Probarlo sin efecto inmediato" no valida la seguridad.
>
> ❌ **El frío de la sierra:** Las temperaturas de la sierra ecuatoriana (10–18°C) ralentizan pero no detienen el crecimiento de *C. botulinum* tipo E, que puede crecer desde 3°C. Solo debajo de 4°C se inhibe de manera confiable.

---

## 5. Protocolo de Verificación Antes de Abrir Una Conserva

> [!tip] 🔍 PROTOCOLO DE INSPECCIÓN EN 5 PASOS
>
> Aplicar a TODA conserva casera antes de abrir, especialmente si fue elaborada por terceros o lleva más de 2 semanas almacenada:
>
> **Paso 1 — Inspección visual de la tapa (tarros de vidrio con tapa metálica):**
> ```
> Tapa CÓNCAVA (hacia adentro) = vacío mantenido = señal positiva
> Tapa PLANA o CONVEXA (hacia afuera) = pérdida de vacío o producción de gas = ALARMA
> ```
> ⚠️ Una tapa cóncava NO garantiza ausencia de botulismo — solo confirma que el vacío fue creado y mantenido.
>
> **Paso 2 — Sonido al abrir:**
> - Sonido de "pop" al romper el sello = vacío presente al momento de apertura = señal positiva
> - Apertura silenciosa o con salida de gas = pérdida del vacío = evaluar con precaución extrema
>
> **Paso 3 — Inspección visual del contenido:**
> - Líquido turbio cuando debería ser claro = actividad microbiana posible
> - Burbujas sin agitación = producción de gas activa = DESECHAR
> - Color inusual del alimento (no atribuible a oxidación normal)
>
> **Paso 4 — Evaluación olfativa:**
> - Olor rancio, putrefacto o inusual = DESECHAR sin probar
> - Olor normal NO descarta botulismo — continuar al paso 5
>
> **Paso 5 — Decisión de seguridad:**
>
> ```
> ¿Hay certeza de que el pH final fue ≤ 4.6? ─── SÍ ──→ Consumir con normalidad
>          │
>          NO o DUDA
>          │
>          ▼
> ¿Tapa convexa, burbujas o olor inusual? ─── SÍ ──→ DESECHAR (no probar)
>          │
>          NO
>          │
>          ▼
> ¿Es conserva de: carnes, pescado, vegetales
> de baja acidez, ajo/hierbas en aceite? ─── SÍ ──→ Hervir 10 min antes de comer
>          │
>          NO (es encurtido/fermentado ácido)
>          │
>          ▼
>         Consumir
> ```

---

## 6. Reconocimiento y Respuesta al Botulismo

> [!danger] 🚨 SÍNTOMAS — RECONOCIMIENTO CLÍNICO
>
> **Período de incubación:** 6 horas – 10 días (promedio: 12–36 horas)
>
> **Síntomas en orden de aparición:**
>
> | Fase | Síntomas | Mecanismo |
> |------|----------|-----------|
> | Temprana (6–24 h) | Náuseas, vómito, malestar general | Absorción intestinal de toxina |
> | Media (12–48 h) | Visión doble (diplopia), párpados caídos (ptosis), dificultad para tragar (disfagia), voz ronca | Bloqueo de ACh en nervios craneales |
> | Tardía (24–96 h) | Debilidad muscular descendente simétrica (cuello, brazos, torso, piernas), dificultad respiratoria | Progresión del bloqueo neuromuscular |
> | Terminal (sin tratamiento) | Parálisis respiratoria completa → muerte por asfixia | Diafragma paralizado |
>
> **Señal distintiva del botulismo:** La parálisis es **DESCENDENTE** (empieza en la cara y baja) y **SIMÉTRICA** (ambos lados iguales). Distingue de otras parálisis.
>
> **Sin fiebre en la mayoría de casos** — la toxina no es inflamatoria.

> [!warning] ⚠️ PROTOCOLO DE RESPUESTA EN ESCENARIO POST-COLAPSO
>
> En un escenario sin acceso a servicios médicos, el botulismo es una emergencia con opciones limitadas:
>
> **Acción 1 — Identificar y aislar la fuente (primeros 30 minutos):**
> - Retirar INMEDIATAMENTE el alimento sospechoso del alcance de todos
> - Identificar quién más comió del mismo alimento y cuándo
> - Guardar una muestra sellada (para identificación posterior si se restablece acceso médico)
> - NO desechar la evidencia — puede ser útil para diagnóstico
>
> **Acción 2 — Inducción del vómito (primeras 2 horas tras ingestión):**
> - SOLO si han pasado menos de 2 horas desde la ingestión y el paciente está consciente
> - No inducir si hay dificultad para tragar (riesgo de aspiración)
> - El carbón activado puede reducir absorción si se tiene en el botiquín Cassandra
>
> **Acción 3 — Posicionamiento y vía aérea:**
> - Posición semisentada (45°) para reducir riesgo de aspiración
> - Si hay dificultad respiratoria: posición de recuperación, monitoreo constante
> - En parálisis respiratoria: ventilación boca a boca (bolsa AMBU si disponible) es el único soporte disponible sin equipo médico
>
> **Acción 4 — Evacuación médica:**
> - El botulismo tiene antitoxina específica que SOLO funciona si se administra antes de que la toxina se una a los receptores nerviosos
> - El tiempo es crítico: cada hora cuenta para el pronóstico
> - Si hay ANY posibilidad de evacuación a un centro médico → PRIORIDAD MÁXIMA
>
> **Pronóstico sin tratamiento médico:**
> - Sin ventilación mecánica: mortalidad 40–70%
> - Con ventilación mecánica y cuidados intensivos: mortalidad < 5%
> - En colapso sin UCI: asumir pronóstico grave

> [!danger] 🚨 LO QUE NO FUNCIONA EN BOTULISMO
> - Los antibióticos NO afectan la toxina ya absorbida (pueden usarse para eliminar bacteria en intestino, pero no revierten la parálisis)
> - Las plantas medicinales NO tienen efecto sobre toxina botulínica
> - El vómito espontáneo posterior NO indica que "ya salió" la toxina — la absorción es rápida
> - "Dormir" al paciente paralizado SIN monitoreo respiratorio es letal (el diafragma se paraliza mientras duerme)

---

## 7. Protocolos Preventivos por Técnica de Conservación

> [!abstract] 📋 GUÍA RÁPIDA POR TÉCNICA

> **ENCURTIDOS EN VINAGRE (Sección 6.4):**
> - Usar vinagre ≥ 5% de acidez acética
> - Proporción mínima: 1 parte vinagre : 1 parte agua (o vinagre puro para mayor seguridad)
> - Verificar pH final ≤ 4.0 con tiras de pH
> - Los vegetales de bajo ácido (judías, maíz, remolacha) requieren mayor proporción de vinagre
> - ✅ Técnica segura si se respeta la acidez

> **FERMENTACIÓN LÁCTICA (Sección 6.3):**
> - La fermentación debe alcanzar pH ≤ 4.0 para considerarse segura
> - El tiempo mínimo varía: curtido 3–7 días a 20°C; kimchi-style 5–10 días en Ecuador
> - No sellar herméticamente DURANTE la fermentación (necesita liberar CO₂)
> - Una vez sellado post-fermentación con pH confirmado ≤ 4.0 → seguro
> - ✅ Técnica segura si se completa la acidificación

> **SALAZÓN Y CURADO (Sección 6.2):**
> - Carnes: mínimo 100 g de sal por kg, aplicado uniformemente, con tiempo suficiente para penetrar hasta el centro
> - Verificar penetración por corte: la carne curada tiene textura y color uniformes hasta el hueso
> - El curado NUNCA garantiza esterilización de esporas — garantiza inhibición de crecimiento si la sal penetra
> - ⚠️ Piezas > 5 cm de grosor: riesgo de zona central insuficientemente curada

> **AHUMADO (Sección 6.5):**
> - El ahumado frío (< 30°C) NO destruye esporas ni mata bacterias — depende de la sal previa
> - El ahumado caliente (> 70°C interno sostenido) destruye la toxina presente pero no las esporas
> - Protocolo seguro: salazón previa 100 g/kg + ahumado caliente hasta 75°C interno + consumo en < 2 semanas
> - ⚠️ Ahumado frío solo sin salazón previa = riesgo alto

> **CONSERVACIÓN EN ACEITE:**
> - Ajo, hierbas, pimientos en aceite SIN acidificación previa = prohibido en Cassandra
> - Si se desea conservar en aceite: acidificar previamente con vinagre hasta pH ≤ 4.0, secar, LUEGO sumergir en aceite
> - El aceite en sí no inhibe *C. botulinum* — lo favorece por crear ambiente anaeróbico
> - 🚫 Esta técnica sin acidificación previa es una de las causas más frecuentes de botulismo doméstico

> **CONSERVAS DE BAJA ACIDEZ EN TARRO:**
> - Palmito, maíz, judías, carnes: REQUIEREN olla a presión (121°C / 15 psi) para destruir esporas
> - Sin olla a presión: no se elaboran conservas herméticas de estos alimentos en Cassandra
> - Alternativa: encurtir en vinagre (acidificar) o fermentar antes de envasar
> - 🚫 La ebullición simple (100°C) no es suficiente para conservas de baja acidez

---

## 8. Tabla de Decisión Rápida — ¿Esta Técnica es Segura?

> [!tip] 🔍 ÁRBOL DE DECISIÓN DE SEGURIDAD

```
¿El alimento es de alta acidez natural (pH < 4.6)?
(Frutas ácidas, encurtidos, fermentados)
         │
         SÍ ──→ ✅ SEGURO para conserva hermética
         │
         NO (carnes, vegetales, pescado, pH > 4.6)
         │
         ▼
¿Se acidifica hasta pH ≤ 4.0 con vinagre o fermentación?
         │
         SÍ ──→ ✅ SEGURO si se verifica con tiras de pH
         │
         NO
         │
         ▼
¿Se seca completamente hasta aw < 0.85?
(Secado correcto — ver NPE-6.1.0)
         │
         SÍ ──→ ✅ SEGURO si no se re-humecta en almacenamiento
         │
         NO
         │
         ▼
¿Se procesa a 121°C en olla a presión 15 psi?
         │
         SÍ ──→ ✅ SEGURO (esporas destruidas)
         │
         NO
         │
         ▼
    🚫 NO ENVASAR HERMÉTICAMENTE ESTE ALIMENTO
    (consumir fresco, o elegir otra técnica de conservación)
```

---

## 9. Suministros Cassandra Relacionados con Botulismo

> [!abstract] 📋 LISTA DE SUMINISTROS PREVENTIVOS
>
> | Suministro | Función | Prioridad |
> |-----------|---------|-----------|
> | Tiras de pH (rango 2–7) | Verificar acidificación antes de envasar | 🔴 CRÍTICA |
> | Vinagre comercial ≥ 5% (reserva mínima 10 L) | Acidificación confiable | 🔴 CRÍTICA |
> | Olla a presión (mínimo 8 L) | Único método de destrucción de esporas sin autoclave | 🟠 ALTA |
> | Sal (reserva mínima 10 kg) | Curado e inhibición microbiana | 🔴 CRÍTICA |
> | Carbón activado (50 g mínimo) | Reducción de absorción en ingestión reciente | 🟡 MEDIA |
> | Termómetro de sonda | Verificar temperatura interna en carnes ahumadas/cocidas | 🟠 ALTA |
> | Bolsa AMBU o resucitador manual | Soporte ventilatorio en parálisis respiratoria | 🟠 ALTA |
>
> **Nota sobre tiras de pH:** Las tiras de papel tornasol son imprecisas (±0.5 pH). Las tiras de pH con escala de color graduada para rango 2–7 cuestan < $2 USD en farmacias o tiendas de acuario (se usan para medir agua de piscinas). Son suficientemente precisas para el objetivo de verificar si pH < 4.6.

---

## 10. Resumen Ejecutivo — Doctrina Cassandra para Botulismo

> [!danger] 🔑 REGLAS ABSOLUTAS DE CASSANDRA — BOTULISMO
>
> 1. **Si el alimento tiene pH > 4.6 y va en tarro cerrado sin olla a presión → no se hace.** No hay excepciones.
>
> 2. **Ajo o hierbas en aceite sin acidificación previa → prohibido absoluto.** Esta técnica mata personas aparentemente sanas en 48 horas.
>
> 3. **Antes de abrir cualquier conserva de baja acidez con dudas: hervir 10 minutos.** Esto destruye la toxina (no las esporas). Si hay duda, se hierve. Si se hierve y hay signos de putrefacción, se desecha.
>
> 4. **No "probar para verificar".** La dosis letal es nanogramos. No hay umbral de seguridad detectable por el paladar.
>
> 5. **El primer síntoma neurológico (visión doble, dificultad para tragar) es una emergencia de evacuación médica.** No esperar a ver si "mejora solo".
>
> 6. **Las tiras de pH no son opcionales — son el instrumento de seguridad más importante del Capítulo 6.** Sin medición de pH, no hay certeza de seguridad en conservas ácidas.

> [!quote] ⚖️ DOCTRINA CASSANDRA
> *"La conservación anaeróbica es el proceso más útil y el más peligroso del manual. La diferencia entre una despensa y un arsenal de veneno está en el pH. Mídelo."*

> [!info] 🔗 REFERENCIAS CRUZADAS
> - **NTA-6.0.2** — Criterios de selección de materias primas (triage inicial)
> - **NPE-6.2.1** — Salazón de carnes (concentraciones y tiempos de curado)
> - **NTA-6.2.1** — Nota técnica de curado seguro
> - **NPE-6.3.1** — Fermentación láctica básica (monitoreo de pH)
> - **NTA-6.3.6** — Seguridad en fermentación
> - **PC-6.4** — Encurtidos en vinagre (proporciones de acidificación)
> - **PC-6.5** — Ahumado (combinación con curado previo)
> - **NPE-A.2.1** — Obtención de sal (sin sal no hay curado seguro)
