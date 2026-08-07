---
id: NTA-4.6.4
titulo: Procesamiento Post-Cosecha de Granos Andinos
subtitulo: Secado, limpieza, y almacenamiento de quinua, amaranto y chocho
tipo: Nota Técnica Ampliada
capitulo: 4-A
seccion: "4.6"
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-21
fecha_modificacion: 2026-01-21
prioridad: ALTA
nivel_criticidad: IMPORTANTE
complejidad: Intermedio
dificultad: Media
nivel_riesgo: Bajo
categorias:
  - Procesamiento
  - Post-Cosecha
  - Granos Andinos
  - Almacenamiento
tags:
  - piedra-rosetta
  - post-cosecha
  - secado
  - limpieza
  - almacenamiento
  - granos-andinos
alias:
  - Andean Grain Processing
  - Post-Harvest Processing
  - Procesamiento de Granos
conexiones:
  padre:
    - "[[PC-4.6]]"
  hermanas:
    - "[[NTA-4.6.5]]"
    - "[[NTA-4.6.6]]"
    - "[[NTA-4.6.7]]"
  hijas: []
protocolo_padre: "[[PC-4.6]]"
prerequisitos: []
conceptos_relacionados:
  - "[[PC-6.9]]"
usado_en:
  - "[[PC-4.6]]"
  - "[[PC-6.9]]"
advertencia: |
  Los granos mal secados desarrollan hongos y se pierden.
  La humedad de almacenamiento debe ser menor al 12%.
  En clima húmedo, puede ser necesario secado con fuego.
contexto_aplicacion: |
  Técnicas de procesamiento post-cosecha para granos andinos:
  trilla (manual o con pisoteo), venteado, tamizado, secado
  al sol o con calor, y almacenamiento en condiciones que
  prevengan plagas y hongos.
ambito_geografico:
  zona_primaria: Ecuador
  zonas_aplicacion:
    - Sierra ecuatoriana
clima_optimo: {}
requerimientos:
  tiempo_total: 3-7 días post-cosecha
  tiempo_estimado: Variable según cantidad
  personas_requeridas: 1
  materiales_criticos:
    - Área de secado
    - Contenedores herméticos
  herramientas:
    - Tamices
    - Costales
  conocimientos_previos: []
relevancia_supervivencia:
  justificacion: |
    El procesamiento correcto determina si la cosecha dura
    meses o años. Los granos bien procesados son reserva
    de largo plazo.
  valor_estrategico:
    - Conservación a largo plazo
    - Prevención de pérdidas
    - Calidad del producto
  vida_util: Años si se procesa bien
riesgos_principales:
  - Humedad residual alta
  - Infestación de gorgojos
  - Hongos (aflatoxinas)
  - Germinación por humedad
bibliografia:
  - INIAP - Post-Cosecha
  - FAO - Grain Storage
fuentes_tradicionales: Técnicas tradicionales de trojas andinas
bibliografia_detectada:
  - MamaniMElChuoPreparacinUsoyAlmacenamiento_1978
---
---
# 🌾 NTA-4.6.4: PROCESAMIENTO POST-COSECHA DE GRANOS ANDINOS

> [!quote] 📜 EL EPÍGRAFE DEL SOBREVIVIENTE *"La cosecha no termina cuando cortas la planta. Apenas comienza. El grano que queda en el campo se pudre; el que se guarda húmedo se enmohece; el que se trilla mal se pierde; el que se almacena sin cuidado alimenta ratones y gorgojos. El verdadero agricultor no es solo quien siembra: es quien sabe llevar el fruto del campo a la boca sin perder ni un grano en el camino."* — Sabiduría campesina andina

---

## 📑 Contenido de Este Documento

---

## 🧭 1.0 PORTAL DE NAVEGACIÓN Y PROPÓSITO

### 1.1 El Mandato de Supervivencia

**¿Por qué el procesamiento post-cosecha es CRÍTICO?**

En un escenario post-colapso, cada grano cosechado representa semanas de trabajo, tierra ocupada y esperanza invertida. Perder la cosecha por mal procesamiento es perder TODO ese esfuerzo.

> [!danger] ⚠️ PÉRDIDAS POST-COSECHA EN CONDICIONES TRADICIONALES
> 
> | Etapa | Pérdida Típica |
> |---|---|
> | Causa Principal | Cosecha tardía |
> | 5-15% | Desgrane, pájaros, lluvia |
> | Secado inadecuado | 10-25% |
> | Moho, germinación | Trilla mal hecha |
> | 5-10% | Granos rotos, no separados |
> | Limpieza deficiente | 3-5% |
> | Granos mezclados con basura | Almacenamiento malo |
> | 10-40% | Gorgojos, humedad, roedores |
> | **TOTAL POTENCIAL** | **30-90%** |
> | **De la cosecha puede perderse** | **Con buen procesamiento, las pérdidas bajan a 5-15%** |
**OBJETIVO DE ESTA NOTA:**

Dominar las técnicas de procesamiento post-cosecha para: 1. **SECAR** correctamente los granos 2. **TRILLAR** sin dañar ni perder 3. **LIMPIAR** eliminando impurezas 4. **ALMACENAR** para meses o años

> [!success] 🎯 LO QUE APRENDERÁS
> 
> | Habilidad | Resultado | Secado óptimo |
> |---|---|---|
> | Granos que no se enmohezcan | Trilla eficiente | Mínima pérdida, granos enteros |
> | Limpieza por venteo | Granos puros sin paja | Almacenamiento seguro |
> | Reservas para años | Protección contra plagas | Sin gorgojos ni ratones |
---

### 1.2 Mapa del Ecosistema

> [!note]- 🗺️ DIAGRAMA DE NAVEGACIÓN (Expandir)
> 
> ```mermaid graph TB subgraph COSECHA A[Corte en Campo] --> B[Secado en Campo] end
> 
> ```
> | subgraph PROCESAMIENTO | B --> C[Trilla] | C --> D[Venteo/Limpieza] |
> |---|---|---|
> | D --> E[Secado Final] | end | subgraph TRATAMIENTOS_ESPECIALES |
> | E --> F{¿Qué grano?} | F -->|Quinua| G[Lavado Saponinas] | F -->|Chocho| H[Desamargado] |
> | F -->|Otros| I[Directo a almacén] | end | subgraph ALMACENAMIENTO |
> | G --> J[Almacenamiento] | H --> J | I --> J |
> | J --> K[Consumo o Siembra] | end | style A fill:#90EE90 |
> | style J fill:#FFD700 | style G fill:#87CEEB | style H fill:#FF6B6B |
> ```
> 
> ```

---

### 1.3 Prerrequisitos y Aplicabilidad

**ESTA NOTA APLICA A:**

Grano

Referencia de Cultivo

Tratamiento Especial

Quinua

[[NPE-4.6.1]]

Lavado de saponinas

Amaranto

[[NPE-4.6.2]]

Ninguno

Cañihua

[[NTA-4.6.6]]

Ninguno

Chocho

[[NPE-4.6.3]]

Desamargado (ver nota específica)

Maíz

[[NTA-4.6.5]]

Nixtamalización (opcional)

---

### 1.4 Visión General del Flujo

> [!tip]- 📊 FLUJO COMPLETO DE PROCESAMIENTO (Expandir)
> 
> ``` FLUJO DE PROCESAMIENTO POST-COSECHA ═══════════════════════════════════════════════════════════════
> 
> CAMPO ÁREA DE PROCESO ALMACÉN ═════ ═══════════════ ═══════ │ │ │ ▼ │ │ ┌─────────┐ │ │ │ CORTE │ │ │ │ │ Plantas con │ │ │ │ granos │ │ └────┬────┘ │ │ │ │ │ ▼ │ │ ┌─────────┐ │ │ │ SECADO │ 5-14 días │ │ │ EN │ En parvas │ │ │ CAMPO │ o tendales │ │ └────┬────┘ │ │ │ │ │ │ ════════════════► │ │ │ Transporte │ │ │ ▼ │ │ ┌─────────┐ │ │ │ TRILLA │ Separar granos │ │ │ │ de panojas/vainas │ │ └────┬────┘ │ │ │ │ │ ▼ │ │ ┌─────────┐ │ │ │ VENTEO │ Limpiar │ │ │ │ impurezas │ │ └────┬────┘ │ │ │ │ │ ▼ │ │ ┌─────────┐ │ │ │ SECADO │ Humedad │ │ │ FINAL │ <12-14% │ │ └────┬────┘ │ │ │ │ │ │ ════════════════► │ │ │ A almacén │ │ │ ▼ │ │ ┌─────────┐ │ │ │ALMACÉN │ │ │ │SEGURO │ │ │ └─────────┘ │ │ │ │ │ ▼ │ │ ┌─────────┐ │ │ │CONSUMO │ │ │ │O │ │ │ │SIEMBRA │ │ │ └─────────┘
> 
> ═══════════════════════════════════════════════════════════════
> 
> TIEMPOS TÍPICOS:
> 
> Secado en campo: 5-14 días Trilla: 1-3 horas por 10 kg Venteo: 30-60 min por 10 kg Secado final: 3-7 días
> 
> TOTAL desde corte hasta almacén: 10-25 días
> 
> ═══════════════════════════════════════════════════════════════ ```

---

## 🌡️ 2.0 FUNDAMENTOS DEL SECADO

### 2.1 La Ciencia del Secado de Granos

> [!abstract]- 🔬 ¿POR QUÉ SECAR? (Expandir)
> 
> **EL PROBLEMA DE LA HUMEDAD:**
> 
> Los granos recién cosechados contienen 20-40% de humedad. A ese nivel: - Los hongos crecen rápidamente - Las semillas pueden germinar - Los insectos se reproducen más - La respiración del grano consume nutrientes
> 
> ``` RELACIÓN ENTRE HUMEDAD Y DETERIORO ═══════════════════════════════════════════════════════════════
> 
> HUMEDAD ACTIVIDAD VIDA DE RIESGO DEL GRANO BIOLÓGICA ALMACÉN ─────────────────────────────────────────────────────────────
> 
> > 25% 🔴 MUY ALTA Días Germinación Hongos activos Pudrición total Insectos activos
> 
> 18-25% 🟠 ALTA Semanas Moho visible Hongos crecen Calentamiento Insectos activos
> 
> 14-18% 🟡 MODERADA 1-3 meses Deterioro lento Hongos lentos Pérdida de calidad Insectos posibles
> 
> 12-14% 🟢 BAJA 6-12 meses Seguro con cuidados Hongos inhibidos  
> Insectos lentos
> 
> <12% ✅ MUY BAJA 1-5 años Almacenamiento Hongos inactivos largo plazo Insectos inactivos seguro
> 
> ═══════════════════════════════════════════════════════════════
> 
> META: Reducir humedad a 12-14% para almacenamiento seguro
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **HUMEDAD OBJETIVO POR GRANO:**
> 
> | Grano | Humedad Óptima | Máxima Aceptable |
> |---|---|---|
> | Quinua | 12% | 14% |
> | Amaranto | 11-12% | 13% |
> | Cañihua | 12% | 14% |
> | Chocho | 13% | 15% |
> | Maíz | 12-13% | 14% |
---

### 2.2 Métodos de Secado

> [!example]- ☀️ TÉCNICAS DE SECADO (Expandir)
> 
> **MÉTODO 1: SECADO EN PARVAS (En campo)**
> 
> ``` SECADO EN PARVAS TRADICIONAL ═══════════════════════════════════════════════════════════════
> 
> Las "parvas" son montones ordenados de plantas cosechadas que se dejan secar en el campo.
> 
> CONSTRUCCIÓN DE PARVA:
> 
> ```
> | ╱╲ | ╱  ╲ | ╱    ╲         PANOJAS/VAINAS |
> |---|---|---|
> | ╱      ╲        hacia arriba | ╱        ╲       (protegidas) | ╱──────────╲ |
> | ╱────────────╲ | ╱──────────────╲ | ╱────────────────╲   TALLOS |
> | ╱──────────────────╲  inclinados | ╱────────────────────╲ hacia afuera | ▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔ |
> | │ | Sobre piedras/palos | (evita contacto suelo húmedo) |
> ```
> 
> VENTAJAS: ✓ Protege panojas de lluvia ✓ Ventilación natural ✓ Fácil de cubrir con plástico si llueve
> 
> DESVENTAJAS: ✗ Requiere espacio en campo ✗ Vulnerable a pájaros ✗ Más lento que tendal
> 
> DURACIÓN: 7-14 días según clima
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **MÉTODO 2: SECADO EN TENDAL (Extendido)**
> 
> ``` SECADO EN TENDAL ═══════════════════════════════════════════════════════════════
> 
> El tendal es una superficie limpia donde se extienden las plantas o granos para secar al sol.
> 
> MATERIALES PARA TENDAL: • Lona plástica (más común) • Estera de totora • Piso de cemento limpio • Piso de tierra apisonada
> 
> ```
>    ☀️☀️☀️☀️☀️☀️☀️☀️☀️
> 
> | ┌─────────────────────────────────────┐ | │ ░░░░░░  ░░░░░░  ░░░░░░  ░░░░░░    │ | │ ░░░░░░  ░░░░░░  ░░░░░░  ░░░░░░    │  Panojas o granos |
> |---|---|---|
> | │ ░░░░░░  ░░░░░░  ░░░░░░  ░░░░░░    │  en capa fina | └─────────────────────────────────────┘ | LONA O SUPERFICIE LIMPIA |
> ```
> 
> REGLAS: 1. Capa fina (5-10 cm máximo) 2. Voltear 2-3 veces al día 3. Cubrir por las noches (rocío) 4. Proteger si amenaza lluvia
> 
> DURACIÓN: 3-7 días para panojas 2-4 días para grano suelto
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **MÉTODO 3: SECADO BAJO TECHO (Época lluviosa)**
> 
> ``` SECADO BAJO TECHO ═══════════════════════════════════════════════════════════════
> 
> Cuando hay lluvias frecuentes, secar bajo techo con buena ventilación.
> 
> ```
> | ╔═══════════════════════════════════════╗ | ║           T E C H O                   ║ | ╚═══════════════════════════════════════╝ |
> |---|---|---|
> | │ | ┌────────────────────────────────────────┐ | │                                        │ |
> | │     ░░░░░░░░░░░░░░░░░░░░░░░░░░░       │ | │     ░░░░░░░░░░░░░░░░░░░░░░░░░░░       │ | │                                        │ |
> | │  ═══►  VENTILACIÓN  ═══►              │ | │                                        │ | └────────────────────────────────────────┘ |
> | │              │ | Ventana 1      Ventana 2 | (entrada)      (salida) |
> ```
> 
> CLAVES: • Buena circulación de aire • Capa más fina que al sol • Voltear más frecuentemente • Puede tomar el doble de tiempo
> 
> DURACIÓN: 7-14 días
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **COMPARACIÓN DE MÉTODOS:**
> 
> | Método | Tiempo |
> |---|---|
> | Ventajas | Desventajas |
> | Parva | 7-14 días |
> | Protege de lluvia ligera | Lento, ocupa campo |
> | Tendal sol | 3-7 días |
> | Rápido, eficiente | Vulnerable a lluvia |
> | Bajo techo | 7-14 días |
> | Seguro de lluvia | Lento, requiere espacio |
> [!example]- 🖼️ IMAGEN 1: MÉTODOS DE SECADO COMPARADOS
> 
> ![](Pasted%20image%2020260114212927.png)

---

### 2.3 Pruebas de Secado (Sin Instrumentos)

> [!important]- 🔍 CÓMO SABER SI ESTÁ SECO (Expandir)
> 
> Sin medidores de humedad, usamos los sentidos:
> 
> **PRUEBAS CASERAS DE SECADO:**
> 
> ``` PRUEBAS DE SECADO PARA GRANOS ═══════════════════════════════════════════════════════════════
> 
> PRUEBA 1: DEL DIENTE 🦷 ───────────────────────
> 
> ```
> Tomar un grano → Morder con los dientes
> 
> ✅ SECO:   Cruje fuerte, se rompe limpio
>           Suena como arena/vidrio
> 
> ❌ HÚMEDO: Se aplasta, es pastoso
>           No hace ruido, se pega
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> PRUEBA 2: DE LA UÑA 💅 ──────────────────────
> 
> ```
> Presionar grano con la uña del pulgar
> 
> ✅ SECO:   La uña no penetra
>           El grano rebota
> 
> ❌ HÚMEDO: La uña marca el grano
>           Queda hendidura
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> PRUEBA 3: DEL FRASCO 🫙 ───────────────────────
> 
> ```
> ┌─────────────────┐
> | │  ●●●●●●●●●●●●●  │    1. Llenar frasco con granos | │  ●●●●●●●●●●●●●  │    2. Tapar herméticamente |
> |---|---|
> | │  ●●●●●●●●●●●●●  │    3. Poner al sol 3-4 horas | └───────┬─────────┘    4. Revisar paredes |
> | │ | ▼ |
> | ✅ SECO:   Sin gotitas en paredes | Vidrio limpio por dentro |
> | ❌ HÚMEDO: Gotitas de condensación | Vidrio empañado |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> PRUEBA 4: DEL SONIDO 👂 ───────────────────────
> 
> ```
> Agitar un puñado de granos cerca del oído
> 
> ✅ SECO:   Sonido seco, como maraca
>           Los granos se separan fácil
> 
> ❌ HÚMEDO: Sonido apagado
>           Los granos se pegan entre sí
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> PRUEBA 5: PARA PANOJAS ANTES DE TRILLAR ────────────────────────────────────────
> 
> ```
> Doblar el tallo de la panoja
> 
> ✅ SECO:   El tallo se QUIEBRA (cruje)
> 
> ❌ HÚMEDO: El tallo se DOBLA (flexible)
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **TABLA RESUMEN:**
> 
> | Prueba | Grano Seco |
> |---|---|
> | Grano Húmedo | Diente |
> | Cruje y rompe | Aplasta y pega |
> | Uña | No marca |
> | Deja hendidura | Frasco |
> | Sin condensación | Gotitas en vidrio |
> | Sonido | Seco, claro |
> | Apagado | Tallo |
> | Se quiebra | Se dobla |
> | > [!tip] 💡 REGLA DE ORO "Si tienes duda, sigue secando" | > |
> > Es mejor sobre-secar ligeramente que guardar húmedo. El grano demasiado seco puede rehidratarse; el mohoso se pierde.

---

## 🔨 3.0 TÉCNICAS DE TRILLA

### 3.1 Fundamentos de la Trilla

> [!abstract]- 🔬 ¿QUÉ ES LA TRILLA? (Expandir)
> 
> **DEFINICIÓN:** La trilla es el proceso de separar los granos de las estructuras que los contienen (panojas, vainas, espigas).
> 
> **PRINCIPIOS FÍSICOS:**
> 
> ``` MECANISMOS DE TRILLA ═══════════════════════════════════════════════════════════════
> 
> 1.  IMPACTO ─────────
> 
> Golpear las panojas/vainas contra una superficie o con un instrumento
> 
> ```
> | ╔════════╗ | ║ PALO   ║ ────►  ░░░░░  ──── ●●●●● | ╚════════╝        Panoja      Granos |
> |---|---|---|
> | │               │         sueltos | GOLPE              │ | IMPACTO |
> ```
> 
> 2.  FRICCIÓN ─────────
> 
> Frotar las panojas/vainas para desprender granos
> 
> ```
>     ░░░░░ ←──── FROTAR ────→ ░░░░░
> | Manos                    Manos | │                    │ | └──────── ▼ ────────┘ |
> |---|---|---|
> | ●●●●● | Granos | caen |
> ```
> 
> 3.  PISOTEO ─────────
> 
> Caminar sobre las panojas secas
> 
> ```
> | 🦶      🦶      🦶 | │       │       │ | ▼       ▼       ▼ |
> |---|---|---|
> | ░░░░░░░░░░░░░░░░░░░░░░░░░ | Capa de panojas/vainas | │       │       │ |
> | ▼       ▼       ▼ | ●●●●●●●●●●●●●●●●●●●●●●● | Granos se desprenden |
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **CONSIDERACIONES POR TIPO DE GRANO:**
> 
> | Grano | Estructura | Dificultad |
> |---|---|---|
> | Método Preferido | **Quinua** | Panoja compacta |
> | Media | Golpeo + frotado | **Amaranto** |
> | Panoja suelta | Fácil | Frotado manual |
> | **Cañihua** | Panoja muy pequeña | Difícil |
> | Frotado cuidadoso | **Chocho** | Vainas |
> | Fácil | Golpeo, desvainado | **Maíz** |
> | Mazorca | Fácil | Desgranado manual |
---

### 3.2 Métodos de Trilla Manual

> [!tip]- 🔧 TÉCNICAS DE TRILLA POR GRANO (Expandir)
> 
> **TRILLA DE QUINUA:**
> 
> ``` TRILLA DE QUINUA ═══════════════════════════════════════════════════════════════
> 
> MÉTODO 1: GOLPEO CON PALOS (Garrote) ─────────────────────────────────────
> 
> Materiales: • Palos de madera dura (1.5-2 m) • Lona o piso limpio
> 
> ```
> ┌─────────────────────────────────────┐
> | │  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │  Panojas secas | │  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │  en capa de 20 cm | └─────────────────────────────────────┘ |
> |---|---|---|
> | │ | ╔═════════╧═════════╗ | ║   PALO/GARROTE    ║ |
> | ╚═══════════════════╝ | │ | ▼ |
> | Golpear rítmicamente | Voltear el material | Repetir hasta separar |
> ```
> 
> MÉTODO 2: PISOTEO ──────────────────
> 
> ```
> | ┌─────────────────────────────────────┐ | │  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │ | │  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │ |
> |---|---|---|
> | │        🦶    🦶    🦶               │ | │  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │ | └─────────────────────────────────────┘ |
> | Caminar sobre las panojas | Con zapatos limpios o descalzo | Voltear y repetir |
> ```
> 
> MÉTODO 3: FROTADO EN COSTAL ────────────────────────────
> 
> ```
> ┌─────────────────────────┐
> | │      COSTAL             │ | │      ░░░░░░░░           │  Meter panojas |
> |---|---|
> | │      ░░░░░░░░           │  en costal | │      ░░░░░░░░           │ |
> | └─────────────────────────┘ | │ |
> | ▼ | Frotar el costal entre manos |
> | o pisar suavemente | Útil para pequeñas cantidades |
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **TRILLA DE AMARANTO:**
> 
> ``` TRILLA DE AMARANTO ═══════════════════════════════════════════════════════════════
> 
> ⚠️ El amaranto es MÁS FÁCIL de trillar que la quinua Los granos se desprenden con poca fuerza
> 
> MÉTODO PREFERIDO: FROTADO MANUAL ─────────────────────────────────
> 
> ```
> | ┌─────────────────────────┐ | │        🤲              │ |
> |---|---|
> | │     ░░░░░░░░           │   Frotar panojas | │     ░░●●●░░░           │   entre las manos |
> | │        ▼               │ | │      ●●●●●             │   Los granos caen |
> | └─────────────────────────┘ | Suave, sin fuerza excesiva |
> | Los granos son muy pequeños (1 mm) | Cuidado de no perderlos |
> ```
> 
> MÉTODO ALTERNATIVO: GOLPEO SUAVE ─────────────────────────────────
> 
> ```
> | Golpear panojas contra el borde | de un balde o canasta |
> |---|---|
> | ░░░░░░░ | │ |
> | ▼  Golpear | ┌──────────────┐ |
> | │              │ | │    ●●●●●●    │  Granos caen |
> | │    ●●●●●●    │  en el recipiente | └──────────────┘ |
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **TRILLA DE CHOCHO:**
> 
> ``` TRILLA DE CHOCHO (Desvainado) ═══════════════════════════════════════════════════════════════
> 
> Las vainas de chocho se abren naturalmente cuando están muy secas, o se pueden abrir manualmente.
> 
> MÉTODO 1: DESVAINADO NATURAL ─────────────────────────────
> 
> ```
> | Dejar vainas secar completamente | Se abren solas y liberan granos |
> |---|---|
> | Recoger del piso/lona | ┌───────┐       ┌───────┐ |
> | │○○○○○○○│  →    │       │  + ○○○○○○○ | │       │       │       │    Granos |
> | └───────┘       └───────┘    sueltos | Vaina seca     Vaina vacía |
> ```
> 
> MÉTODO 2: GOLPEO EN COSTAL ───────────────────────────
> 
> ```
> | Meter vainas secas en costal | Golpear con palo | Vainas se rompen, granos salen |
> |---|---|---|
> | ┌────────────────┐ | │ COSTAL        │ | │ ┌──┐┌──┐┌──┐  │ |
> | │ │VV││VV││VV│  │  Vainas | │ └──┘└──┘└──┘  │ | └───────┬────────┘ |
> | │ | GOLPEAR | │ |
> | ▼ | ○○○○○○○○○○ | Granos sueltos |
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **TRILLA DE MAÍZ:**
> 
> ``` DESGRANADO DE MAÍZ ═══════════════════════════════════════════════════════════════
> 
> MÉTODO 1: MANUAL (Tradicional) ───────────────────────────────
> 
> ```
> Frotar una mazorca contra otra
> | o usar el olote de una para desgranar otra | 🌽 ←──── frotar ────→ 🌽 | │ |
> |---|---|---|
> | ▼ | ●●●●●●●●● | Granos sueltos |
> ```
> 
> MÉTODO 2: CON DESGRANADORA MANUAL ──────────────────────────────────
> 
> ```
> | Tubo o aro metálico | Pasar la mazorca por el agujero | ┌──┬────────┬──┐ |
> |---|---|---|
> | │  │ ═════  │  │  Aro metálico | └──┴────┬───┴──┘ | │ |
> | 🌽 ▼    Mazorca pasa | │ | ●●●●●   Granos caen |
> ```
> 
> MÉTODO 3: GOLPEO EN COSTAL ───────────────────────────
> 
> ```
> Para grandes cantidades
> Meter mazorcas en costal
> Golpear con palo
> Desgranar en masa
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> [!example]- 🖼️ IMAGEN 2: TÉCNICAS DE TRILLA MANUAL
> 
> ![](Pasted%20image%2020260114213128.png)

---

### 3.3 Área y Equipamiento para Trilla

> [!note]- 🏗️ PREPARACIÓN DEL ÁREA DE TRILLA (Expandir)
> 
> **LA "ERA" O ÁREA DE TRILLA:**
> 
> ``` CONSTRUCCIÓN DEL ÁREA DE TRILLA ═══════════════════════════════════════════════════════════════
> 
> OPCIÓN 1: LONA SOBRE PISO ──────────────────────────
> 
> ```
> ┌───────────────────────────────────────┐
> | │                                       │ | │          LONA PLÁSTICA               │ |
> |---|---|
> | │          (4 x 4 metros)               │ | │                                       │ |
> | │     Bordes levantados                │ | │     para que no se vuelen            │ |
> | │     los granos                       │ | │                                       │ |
> | └───────────────────────────────────────┘ | Colocar en lugar: |
> • Plano
> • Limpio
> • Con sombra parcial si hace mucho calor
> • Protegido del viento fuerte
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> OPCIÓN 2: PISO DE TIERRA APISONADA ───────────────────────────────────
> 
> ```
> | Tradicional: "era" permanente | 1. Nivelar área (4 x 4 m mínimo) |
> |---|---|
> | 2. Apisonar con pisón de madera | 3. Humedecer ligeramente |
> | 4. Dejar secar y endurecer | 5. Barrer muy limpio antes de usar |
> | Ventaja: Permanente, no se vuela | Desventaja: Puede contaminar con tierra |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> OPCIÓN 3: PISO DE CEMENTO ──────────────────────────
> 
> ```
> Si está disponible (patio, vereda, cancha)
> 
> • Barrer muy bien
> • Puede estar al sol o bajo techo
> • Superficie dura facilita el golpeo
> 
> Mejor superficie para trilla
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **HERRAMIENTAS PARA TRILLA:**
> 
> | Herramienta | Uso |
> |---|---|
> | Material | Fabricación |
> | **Garrotes** | Golpear panojas |
> | Madera dura | 1.5-2 m largo, 5 cm diámetro |
> | **Lona** | Base de trabajo |
> | Plástico grueso | 4x4 m mínimo |
> | **Costales** | Trillar dentro |
> | Yute o polipropileno | Resistentes |
> | **Escoba** | Reunir granos |
> | Fibra vegetal | Tradicional |
> | **Recipientes** | Recoger granos |
> | Baldes, canastas | Varios tamaños |
> | **Cedazo grueso** | Separar paja grande |
> | Madera + malla | Ver siguiente sección |
---

## 🌬️ 4.0 LIMPIEZA Y VENTEO

### 4.1 Principios del Venteo

> [!abstract]- 💨 LA CIENCIA DEL VENTEO (Expandir)
> 
> **¿QUÉ ES EL VENTEO?**
> 
> El venteo es la técnica de usar el viento para separar los granos (pesados) de la paja y polvo (livianos).
> 
> ``` PRINCIPIO FÍSICO DEL VENTEO ═══════════════════════════════════════════════════════════════
> 
> ```
> | VIENTO | ═══════════► | Punto de caída |
> |---|---|---|
> | │ | ▼ | ┌────────┐ |
> | │ ●●░░●● │  ← Mezcla de granos + paja | │ ░░●●░░ │ | └────┬───┘ |
> | │ | │  Dejar caer | │ |
> | ▼ | ════════╧════════ | │ |
> | ┌──────┴──────┐ | │             │ | ▼             ▼ |
> ```
> 
> GRANOS PAJA (pesados) (liviana) caen aquí vuela más lejos │ │ ●●●●●●● ░░░░░░░░░░ │ │ LIMPIOS SE BOTA
> 
> ═══════════════════════════════════════════════════════════════
> 
> FACTORES QUE AFECTAN:
> 
> • Peso del grano: Más pesado = cae más recto • Velocidad del viento: Más viento = más separación • Altura de caída: Más alto = más tiempo para separar • Cantidad por vez: Menos = mejor separación
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **VIENTO IDEAL:**
> 
> | Condición | Velocidad | Resultado |
> |---|---|---|
> | Sin viento | 0 | No funciona |
> | Brisa suave | 5-10 km/h | Ideal para granos pequeños |
> | Viento moderado | 10-20 km/h | Ideal para granos medianos |
> | Viento fuerte | \>20 km/h | Puede volar los granos |
> > [!tip] 💡 MEJOR MOMENTO En la sierra ecuatoriana, el viento suele ser más constante: - En las tardes (2-5 PM) - En lugares elevados o laderas - En época seca (junio-septiembre)

---

### 4.2 Técnicas de Venteo

> [!example]- 🌪️ MÉTODOS DE VENTEO (Expandir)
> 
> **MÉTODO 1: VENTEO CON BANDEJA (Pequeñas cantidades)**
> 
> ``` VENTEO CON BANDEJA ═══════════════════════════════════════════════════════════════
> 
> ```
>                    VIENTO SUAVE
> | ═══════════════► | Persona de pie | │ |
> |---|---|---|
> | │  ← Bandeja/batea con granos + paja | │ | ┌────┴────┐ |
> | │ ●●░░●●░ │    Altura: 1.0-1.5 m | │ ░●●░░●● │    del suelo | └─────────┘ |
> | │ | │  Dejar caer lentamente | │  en chorro fino |
> | ▼ | ════════════════════ | │ |
> | ┌──────┴──────┐ | │             │ | ▼             ▼ |
> ```
> 
> ●●●●●●● ░░░░░░░ GRANOS PAJA (abajo) (más lejos)
> 
> PROCEDIMIENTO: 1. Llenar bandeja con mezcla 2. Levantar a altura del pecho/hombros 3. Inclinar y dejar caer lentamente 4. Los granos caen directo, la paja vuela 5. Recoger granos, repetir 3-4 veces
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **MÉTODO 2: VENTEO CON DOS RECIPIENTES**
> 
> ``` VENTEO VERTIENDO ENTRE RECIPIENTES ═══════════════════════════════════════════════════════════════
> 
> ```
> | VIENTO | ═══════════► |
> |---|---|
> | ┌───────┐ | │●●░░●●│  Recipiente alto |
> | │░░●●░░│  con mezcla | └───┬───┘ |
> | │ | │ Verter |
> | │ lentamente | ▼ |
> | ┌───────┐ | │       │  Recipiente vacío |
> | │●●●●●●│  abajo | │●●●●●●│ |
> | └───────┘ | │ |
> | ├────── ░░░░░ Paja vuela | │ |
> | ▼ | GRANOS LIMPIOS |
> ```
> 
> Repetir varias veces El recipiente de arriba va quedando vacío El de abajo va acumulando granos limpios
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **MÉTODO 3: VENTEO EN COSTAL CON AGUJEROS**
> 
> ``` VENTEO SACUDIENDO COSTAL ═══════════════════════════════════════════════════════════════
> 
> ```
> | ┌─────────────────────┐ | │      COSTAL         │ |
> |---|---|
> | │   (con agujeros     │ | │    en la base)      │ |
> | │                     │ | │  ●●●●●●●●●●●●●●●●  │  Granos |
> | │  ░░░░░░░░░░░░░░░░  │  + paja | │  ○  ○  ○  ○  ○  ○  │  ← Agujeros |
> | └─────────┬───────────┘ | │ |
> | │ Sacudir | ▼ |
> | ●●●●●●●●●●●●●●●●      Granos caen | por agujeros |
> | ░░░░░░░░░░░░░░░░      Paja queda | en el costal |
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **COMPARACIÓN DE MÉTODOS:**
> 
> | Método | Cantidad |
> |---|---|
> | Eficiencia | Requiere Viento |
> | Bandeja | Pequeña (1-5 kg) |
> | Alta | Sí |
> | Dos recipientes | Pequeña-Media |
> | Media | Sí |
> | Costal | Media (5-20 kg) |
> | Media | Útil pero no esencial |
> | Aventadora mecánica | Grande |
> | Muy alta | No |
---

### 4.3 Cernido y Clasificación

> [!note]- 🔲 TAMIZADO PARA LIMPIEZA FINA (Expandir)
> 
> Después del venteo, puede quedar material que no voló. El cernido elimina impurezas por diferencia de tamaño.
> 
> **CONSTRUCCIÓN DE CEDAZOS/ZARANDAS:**
> 
> ``` CONSTRUCCIÓN DE ZARANDA CASERA ═══════════════════════════════════════════════════════════════
> 
> MATERIALES: • 4 listones de madera (50-60 cm) • Malla metálica o plástica • Clavos o tornillos • Grapas
> 
> TAMAÑO DE MALLA SEGÚN GRANO:
> 
> ┌────────────────────────────────────────────────────────────┐ │ GRANO MALLA PARA MALLA PARA │ │ RETENER GRANO PASAR GRANO │ │ (eliminar basura) (retener basura) │ ├────────────────────────────────────────────────────────────┤ │ Quinua 2-3 mm 1.5-2 mm │ │ Amaranto 1-1.5 mm 0.8-1 mm │ │ Cañihua 1-1.5 mm 0.8-1 mm │ │ Chocho 8-10 mm 6-8 mm │ │ Maíz 10-12 mm 8-10 mm │ └────────────────────────────────────────────────────────────┘
> 
> CONSTRUCCIÓN:
> 
> ```
>    ┌──────────────────────────────────┐
> | │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│ ← Marco de madera | │░╔══════════════════════════════╗░│ | │░║                              ║░│ |
> |---|---|---|
> | │░║    MALLA                     ║░│    Fijar con | │░║    ╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬   ║░│    grapas | │░║    ╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬   ║░│ |
> | │░║    ╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬   ║░│ | │░║                              ║░│ | │░╚══════════════════════════════╝░│ |
> | │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│ ← Marco inferior | └──────────────────────────────────┘ | 50-60 cm |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> USO DEL CEDAZO:
> 
> ```
> PASO 1: Malla gruesa (retiene basura grande)
> 
> | ┌──────────────────┐ | │ ░░ ● ● ░ ● ● ░░ │  Mezcla | │═══╬═╬═╬═╬═╬═╬═══│  Malla gruesa |
> |---|---|---|
> | └────────┬─────────┘ | │ | ▼ |
> | ●●●●●●●●●●       (granos + polvo pasan) | ░░░░░░░░░░       (basura grande queda arriba) | PASO 2: Malla fina (retiene granos, pasa polvo) |
> | ┌──────────────────┐ | │ ●●●●●●●●●● · · │  Granos + polvo fino | │═══╬═╬═╬═╬═╬═╬═══│  Malla fina |
> | └────────┬─────────┘ | │ | ▼ |
> | · · · · · · ·    (polvo pasa) | ●●●●●●●●●●       (granos quedan arriba) | = GRANOS LIMPIOS |
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **SISTEMA DE DOBLE CERNIDO:**
> 
> | Paso | Malla | Qué Queda Arriba |
> |---|---|---|
> | Qué Pasa | 1° | Gruesa |
> | Basura grande (botar) | Granos + polvo | 2° |
> | Fina | GRANOS LIMPIOS (guardar) | Polvo (botar) |
> [!example]- 🖼️ IMAGEN 3: VENTEO Y CERNIDO
> 
> ![](Pasted%20image%2020260114213338.png)

---

## 🌡️ 5.0 SECADO FINAL Y VERIFICACIÓN

### 5.1 Secado Post-Trilla

> [!note]- ☀️ SECADO FINAL DE GRANOS LIMPIOS (Expandir)
> 
> Después de trillar y limpiar, los granos pueden haber absorbido humedad o no estar completamente secos. El secado final es crítico antes del almacenamiento.
> 
> **PROCEDIMIENTO DE SECADO FINAL:**
> 
> ``` SECADO FINAL DE GRANOS LIMPIOS ═══════════════════════════════════════════════════════════════
> 
> PREPARACIÓN:
> 
> ```
> | 1. Extender granos en capa FINA | ☀️☀️☀️☀️☀️☀️☀️☀️☀️ | ┌─────────────────────────────────────┐ |
> |---|---|---|
> | │ ●  ●  ●  ●  ●  ●  ●  ●  ●  ●  ●  │ | │ ●  ●  ●  ●  ●  ●  ●  ●  ●  ●  ●  │ | └─────────────────────────────────────┘ |
> | LONA LIMPIA O PLÁSTICO | Capa de máximo 2-3 cm de espesor | (Más fino = seca más rápido) |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> MANTENIMIENTO:
> 
> ```
> | 2. Voltear cada 1-2 horas | ┌─────────────────────────────────────┐ |
> |---|---|
> | │ ●  ●  ●  ●  ●  ●  ●  ●  ●  ●  ●  │ | │     ↻ VOLTEAR ↻                   │ |
> | │ ●  ●  ●  ●  ●  ●  ●  ●  ●  ●  ●  │ | └─────────────────────────────────────┘ |
> | Usar rastrillo de madera o manos limpias | Exponer todas las caras de los granos |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> PROTECCIÓN:
> 
> ```
> | 3. Cubrir por las noches | 🌙 NOCHE: |
> |---|---|
> | ╔═══════════════════════════════════════╗ | ║         PLÁSTICO/LONA                ║ |
> | ╠═══════════════════════════════════════╣ | │ ●  ●  ●  ●  ●  ●  ●  ●  ●  ●  ●     │ |
> | └─────────────────────────────────────────┘ | Proteger del rocío y la humedad nocturna |
> | Destapar apenas salga el sol | 4. Recoger si amenaza lluvia |
> | ⚠️ Tener recipientes listos para emergencia | La lluvia arruina el trabajo de secado |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> DURACIÓN TÍPICA:
> 
> │ Condición │ Días de Secado Final │ ├────────────────────┼──────────────────────┤ │ Sol fuerte, seco │ 2-3 días │ │ Sol moderado │ 3-5 días │ │ Nublado/intermit. │ 5-7 días │ │ Bajo techo │ 7-14 días │
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **SEÑALES DE SECADO COMPLETO:**
> 
> | Prueba | Resultado Correcto | Diente |
> |---|---|---|
> | Cruje, se rompe limpio | Uña | No se marca |
> | Frasco (3h sol) | Sin condensación | Sonido |
> | Seco, como arena | Peso | Estable (no sigue perdiendo) |
---

### 5.2 Tratamiento Solar Contra Plagas

> [!important]- 🔆 SOLARIZACIÓN (Expandir)
> 
> El sol intenso no solo seca, también mata huevos y larvas de insectos. Este tratamiento preventivo es crucial antes del almacenamiento.
> 
> ``` TRATAMIENTO SOLAR ANTI-PLAGAS ═══════════════════════════════════════════════════════════════
> 
> PRINCIPIO:
> 
> ```
> Temperaturas >50°C matan huevos de insectos
> El sol directo sobre capa fina de granos
> puede alcanzar 55-65°C
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> PROCEDIMIENTO:
> 
> ```
> | 1. Elegir día muy soleado | (Mejor: época seca, mediodía) |
> |---|---|
> | 2. Extender granos en capa MUY fina | ☀️☀️☀️ SOL INTENSO ☀️☀️☀️ |
> | ┌─────────────────────────────────────┐ | │ ●   ●   ●   ●   ●   ●   ●   ●   ● │  Capa de 1 cm |
> | └─────────────────────────────────────┘  o menos | SUPERFICIE OSCURA |
> | (absorbe más calor) | 3. Sobre superficie oscura si es posible |
>    • Plástico negro
>    • Lona oscura
>    • Piso de cemento
> 
> 4. Exponer 4-6 horas en el momento más caliente
>    (10 AM - 4 PM)
> 
> 5. Voltear a mitad del tratamiento
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> VERIFICACIÓN DE TEMPERATURA:
> 
> ```
> Sin termómetro:
> 
> • Tocar los granos con el dorso de la mano
> • Si es demasiado caliente para mantener la mano
>   = temperatura suficiente para matar plagas
> 
> • Los granos deben estar "quemantes" al tacto
>   pero sin dañarse
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> FRECUENCIA:
> 
> ```
> • Antes de almacenar: OBLIGATORIO (1 vez)
> • Durante almacenamiento: Cada 2-3 meses
>   (sacar, solear, volver a guardar)
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> > [!tip] 💡 DOBLE BENEFICIO La solarización: 1. Mata huevos y larvas de gorgojos 2. Reduce humedad residual 3. No usa químicos 4. Es gratuita
> > 
> > Es la mejor protección preventiva contra plagas de almacén.

---

## 📦 6.0 ALMACENAMIENTO SEGURO

### 6.1 Principios del Almacenamiento

> [!abstract]- 🏺 FUNDAMENTOS DE CONSERVACIÓN (Expandir)
> 
> **LOS 4 ENEMIGOS DEL GRANO ALMACENADO:**
> 
> ``` ENEMIGOS DEL GRANO EN ALMACÉN ═══════════════════════════════════════════════════════════════
> 
> ```
> 1. HUMEDAD
> | ───────── | 💧 ──► Hongos ──► Moho ──► Micotoxinas ──► ☠️ |
> |---|---|
> | Prevención: Secar bien (<14%), lugar seco | 2. INSECTOS |
> | ───────── | 🐛 ──► Reproducción ──► Plaga ──► Pérdida total |
> | Prevención: Solarizar, hierbas repelentes | 3. ROEDORES |
> | ───────── | 🐀 ──► Comen granos ──► Contaminan con heces |
> | Prevención: Contenedores herméticos, gatos | 4. TEMPERATURA ALTA |
> | ───────────────── | 🌡️ ──► Acelera reproducción insectos |
> | ──► Acelera oxidación | Prevención: Lugar fresco, oscuro |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> CONDICIONES IDEALES DE ALMACENAMIENTO:
> 
> ┌─────────────────────────────────────────────────────────────┐ │ │ │ HUMEDAD DEL GRANO: < 12-14% │ │ HUMEDAD AMBIENTE: < 65% │ │ TEMPERATURA: 10-20°C (fresco) │ │ LUZ: Oscuridad │ │ VENTILACIÓN: Mínima (evitar intercambio) │ │ CONTENEDOR: Hermético o semi-hermético │ │ │ └─────────────────────────────────────────────────────────────┘
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **VIDA ÚTIL SEGÚN CONDICIONES:**
> 
> | Condición | Vida Útil | Calidad |
> |---|---|---|
> | Óptima (seco, fresco, hermético) | 2-5 años | Excelente |
> | Buena (seco, ambiente controlado) | 1-2 años | Buena |
> | Regular (algo de humedad, calor) | 6-12 meses | Aceptable |
> | Mala (húmedo, caliente, abierto) | 1-3 meses | Deterioro rápido |
---

### 6.2 Contenedores para Almacenamiento

> [!tip]- 🫙 TIPOS DE CONTENEDORES (Expandir)
> 
> **COMPARACIÓN DE CONTENEDORES:**
> 
> | Contenedor | Hermeticidad | Durabilidad | Costo | Capacidad |
> |---|---|---|---|---|
> | **Tinaja de barro** | Media | Alta | Bajo | 20-100 kg |
> | **Bidón plástico** | Alta | Media | Medio | 20-60 kg |
> | **Caneca metálica** | Alta | Alta | Alto | 50-200 kg |
> | **Costal de yute** | Baja | Baja | Muy bajo | 50-80 kg |
> | **Bolsa gruesa doble** | Media | Baja | Bajo | 10-50 kg |
> | **Silo metálico** | Alta | Muy alta | Alto | 200+ kg |
> ``` CONTENEDORES TRADICIONALES Y MODERNOS ═══════════════════════════════════════════════════════════════
> 
> 1.  TINAJA DE BARRO (Tradicional) ─────────────────────────────────
>     
>     ```
>        ┌───────┐
>        │ TAPA  │
>        └───┬───┘
>     ```
>     
>     ┌──────────┴──────────┐ │ │ Ventajas: │ ●●●●●●●●●● │ • Respira (regula humedad) │ ●●●●●●●●●● │ • Mantiene fresco │ ●●●●●●●●●● │ • Tradicional, durable │ ●●●●●●●●●● │ │ ●●●●●●●●●● │ Desventajas: │ │ • Pesada, frágil └─────────────────────┘ • No totalmente hermética
>     
>     SOBRE TARIMA (15-20 cm del suelo)
>     
> 
> ═══════════════════════════════════════════════════════════════
> 
> 2.  BIDÓN PLÁSTICO (Práctico) ─────────────────────────────
>     
>     ╔═══════════════════╗ ║ TAPA ROSCA ║ Ventajas: ╠═══════════════════╣ • Hermético ║ ║ • Liviano ║ ●●●●●●●●●●● ║ • Fácil de mover ║ ●●●●●●●●●●● ║ ║ ●●●●●●●●●●● ║ Desventajas: ║ ●●●●●●●●●●● ║ • Puede condensar ║ ║ • Degradable con sol ╚═══════════════════╝
>     
>     Usar bidones de ALIMENTOS (no químicos) Color oscuro o guardar en sombra
>     
> 
> ═══════════════════════════════════════════════════════════════
> 
> 3.  CANECA METÁLICA (Muy seguro) ─────────────────────────────────
>     
>     ╔═══════════════════╗ ║ TAPA HERMÉTICA ║ Ventajas: ╠═══════════════════╣ • Muy hermético ║ ║ • Contra roedores ║ ●●●●●●●●●●● ║ • Muy durable ║ ●●●●●●●●●●● ║ ║ ●●●●●●●●●●● ║ Desventajas: ║ ●●●●●●●●●●● ║ • Caro ║ ●●●●●●●●●●● ║ • Puede oxidar ║ ║ • Pesado ╚═══════════════════╝
>     
>     Interior limpio y seco Verificar que no haya óxido
>     
> 
> ═══════════════════════════════════════════════════════════════
> 
> 4.  COSTAL CON BOLSA INTERIOR (Económico) ─────────────────────────────────────────
>     
>     ┌───────────────────┐ │ COSTAL YUTE │ Ventajas: │ ┌─────────────┐ │ • Barato │ │ BOLSA │ │ • Apilable │ │ PLÁSTICA │ │ • Disponible │ │ ●●●●●●●● │ │ │ │ ●●●●●●●● │ │ Desventajas: │ │ ●●●●●●●● │ │ • Roedores pueden roer │ └─────────────┘ │ • Menos hermético └───────────────────┘ • Corta duración
>     
>     Cerrar bien la bolsa interior Coser el costal exterior Revisar regularmente
>     
> 
> ═══════════════════════════════════════════════════════════════ ```

---

### 6.3 Protección Natural Contra Plagas

> [!important]- 🌿 REPELENTES NATURALES (Expandir)
> 
> **PLANTAS REPELENTES DE INSECTOS:**
> 
> | Planta | Parte Usada |
> |---|---|
> | Efectividad | Cantidad |
> | **Muña** (Minthostachys) | Hojas secas |
> | ★★★★★ Excelente | 2-3% del peso |
> | **Eucalipto** | Hojas secas |
> | ★★★★☆ Muy buena | 2-3% del peso |
> | **Marco** (Ambrosia) | Ramas secas |
> | ★★★★☆ Muy buena | Capa en fondo |
> | **Ají seco** | Molido grueso |
> | ★★★★☆ Muy buena | 1% del peso |
> | **Ceniza** | De madera |
> | ★★★☆☆ Buena | Capa superior |
> | **Pimienta negra** | Granos |
> | ★★★☆☆ Buena | 0.5% del peso |
> | **Laurel** | Hojas secas |
> | ★★★☆☆ Buena | 1-2% del peso |
> ``` SISTEMA DE ALMACENAMIENTO CON REPELENTES ═══════════════════════════════════════════════════════════════
> 
> ```
> | ┌───────┐ | │ TAPA  │ |
> |---|---|
> | └───┬───┘ | ┌────────────────┬─┴─┬────────────────┐ |
> | │░░░░░░░░░░░░░░░░│   │░░░░░░░░░░░░░░░░│ ← CENIZA (3-5 cm) | │░░░░░░░░░░░░░░░░│   │░░░░░░░░░░░░░░░░│   Absorbe humedad |
> | ├────────────────┴───┴────────────────┤   Repele insectos | │                                      │ |
> | │  ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●  │ | │  ●●●●🌿●●●●●●🌿●●●●●●●🌿●●●●●●●●  │ ← GRANOS con |
> | │  ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●  │   MUÑA dispersa | │  ●●●●●●🌿●●●●●●●🌿●●●●●●🌿●●●●●  │   (2-3% del peso) |
> | │  ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●  │ | │  ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●  │ |
> | │  ●●●●🌿●●●●●●🌿●●●●●●●🌿●●●●●●●●  │ | │  ●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●●  │ |
> | │                                      │ | ├──────────────────────────────────────┤ |
> | │  🌿🌿🌿🌿🌿 MUÑA/EUCALIPTO 🌿🌿🌿🌿🌿 │ ← CAMA DE HIERBAS | │  🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿🌿  │   (5-8 cm) |
> | ├──────────────────────────────────────┤   Primera barrera | │  🌶️🌶️🌶️ AJÍ MOLIDO 🌶️🌶️🌶️🌶️🌶️🌶️ │ ← AJÍ opcional |
> | └──────────────────────────────────────┘   (base) | │                    │ |
> | ▼                    ▼ | Sobre TARIMA           Lugar FRESCO, |
> | (15-20 cm del          SECO, OSCURO | suelo) |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> PREPARACIÓN DE MUÑA PARA ALMACENAMIENTO:
> 
> ```
> 1. Cosechar muña fresca
> 2. Secar a la sombra 3-5 días
> 3. Desmenuzar hojas (no tallos gruesos)
> 4. Mezclar con los granos (2-3%)
> 5. Poner capas adicionales arriba y abajo
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> RENOVACIÓN:
> 
> ```
> Cada 3-4 meses:
> • Sacar granos
> • Solear (tratamiento solar)
> • Renovar hierbas repelentes
> • Volver a guardar
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> > [!success] 💡 LA MUÑA ES EL MEJOR REPELENTE La muña (*Minthostachys mollis*) es la planta más efectiva: - Crece silvestre en la sierra ecuatoriana - Sus aceites esenciales repelen gorgojos - También se usa como té medicinal - Renovar cada 3-4 meses
> > 
> > Si no hay muña, usar eucalipto + ají como alternativa.
> 
> [!example]- 🖼️ IMAGEN 4: SISTEMA DE ALMACENAMIENTO
> 
> ![](Pasted%20image%2020260114213955.png)

---

### 6.4 Inspección y Mantenimiento

> [!note]- 🔍 MONITOREO DEL ALMACÉN (Expandir)
> 
> **CALENDARIO DE INSPECCIÓN:**
> 
> | Frecuencia | Acción | Qué Buscar | **Semanal** | Inspección visual |
> |---|---|---|---|---|
> | Insectos, humedad, roedores | **Mensual** | Revisión completa | Muestreo, olor, temperatura | **Trimestral** |
> | Tratamiento solar | Sacar, solear, renovar hierbas | **Semestral** | Inventario y rotación | Usar lo más antiguo primero |
> ``` CHECKLIST DE INSPECCIÓN MENSUAL ═══════════════════════════════════════════════════════════════
> 
> INSPECCIÓN VISUAL:
> 
> □ ¿Hay insectos visibles en la superficie? □ ¿Hay telarañas (polillas)? □ ¿Hay polvo fino (señal de gorgojos)? □ ¿Hay granos con agujeros? □ ¿Hay signos de roedores (heces, mordeduras)? □ ¿Hay moho visible?
> 
> ═══════════════════════════════════════════════════════════════
> 
> PRUEBA DE OLOR:
> 
> □ Abrir contenedor y oler
> 
> ```
> ✅ Normal: Olor neutro, a grano seco
> ⚠️ Alerta: Olor rancio (oxidación)
> ❌ Problema: Olor a humedad/moho
> ❌ Problema: Olor fermentado
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> PRUEBA DE TACTO:
> 
> □ Meter la mano al centro del contenedor
> 
> ```
> ✅ Normal: Fresco, granos sueltos
> ⚠️ Alerta: Tibio (actividad de insectos)
> ❌ Problema: Caliente (infestación activa)
> ❌ Problema: Húmedo, granos pegados
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> MUESTREO:
> 
> ```
> 1. Tomar puñado de diferentes niveles
> 2. Extender en superficie blanca
> 3. Buscar:
>    • Insectos vivos o muertos
>    • Granos dañados (agujeros)
>    • Partículas extrañas
>    • Cambio de color
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> ACCIÓN SI HAY PROBLEMAS:
> 
> │ Problema │ Acción Inmediata │ ├───────────────────┼──────────────────────────────────────┤ │ Insectos visibles │ Sacar, solear 6+ horas, cernir │ │ Olor rancio │ Consumir pronto, no guardar más │ │ Olor a moho │ Evaluar extensión, posible pérdida │ │ Granos calientes │ Sacar urgente, solear, tratar │ │ Humedad │ Secar completamente, buscar fuente │ │ Roedores │ Cambiar contenedor, sellar, trampas │
> 
> ═══════════════════════════════════════════════════════════════ ```

---

## 🌾 7.0 TÉCNICAS ESPECÍFICAS POR GRANO

### 7.1 Procesamiento de Quinua

> [!example]- 🌾 QUINUA: PROCESO COMPLETO (Expandir)
> 
> ``` PROCESAMIENTO COMPLETO DE QUINUA ═══════════════════════════════════════════════════════════════
> 
> RESUMEN DEL FLUJO:
> 
> ```
> | COSECHA ──► SECADO ──► TRILLA ──► VENTEO ──► SECADO FINAL | │                                              │ | │          ┌────────────────────────────────────┘ |
> |---|---|---|
> | │          │ | │          ▼ | │      LAVADO DE SAPONINAS ←─── OBLIGATORIO |
> | │          │ | │          ▼ | └────► ALMACENAMIENTO o CONSUMO |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> ESPECIFICIDADES DE LA QUINUA:
> 
> 1.  COSECHA ───────── • Cortar cuando panoja esté seca • Grano duro, no se aplasta con uña • Preferir mañana (menos desgrane)
>     
> 2.  SECADO EN PARVA ───────────────── • Panojas hacia arriba (proteger del agua) • 7-14 días según clima • El tallo debe quebrarse, no doblarse
>     
> 3.  TRILLA ─────── • Golpeo con garrotes (más común) • O pisoteo con pies • Sobre lona limpia • Los granos se desprenden pero queda paja
>     
> 4.  VENTEO ─────── • Aprovechar brisa suave • Dejar caer de altura del pecho • Paja vuela, granos caen • Repetir 3-4 veces
>     
> 5.  CERNIDO ──────── • Malla gruesa: elimina restos de panoja • Malla fina: retiene grano, pasa polvo
>     
> 6.  SECADO FINAL ───────────── • Capa fina al sol • 2-4 días • Prueba del diente: cruje = listo
>     
> 7.  LAVADO DE SAPONINAS (ANTES DE CONSUMIR) ────────────────────────────────────────
>     
> 
> ⚠️ La quinua tiene saponinas amargas
> 
> Proceso: ┌─────────────────────────────────────┐ │ QUINUA + AGUA (1:3) │ │ Frotar vigorosamente │ │ Observar espuma │ │ Escurrir agua │ │ REPETIR 5-7 veces │ │ Hasta que NO haga espuma │ └─────────────────────────────────────┘
> 
> Señal de lavado completo: • Sin espuma • Agua clara • Sabor neutro (probar 1 grano crudo)
> 
> 8.  ALMACENAMIENTO ─────────────── • Grano seco (<14% humedad) • Con hierbas repelentes • Contenedor hermético o semi-hermético • Duración: 2-5 años
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **RENDIMIENTOS ESPERADOS:**
> 
> | Etapa | Entrada | Salida |
> |---|---|---|
> | Pérdida | Cosecha | 100 kg planta |
> | 100 kg | 0% | Secado |
> | 100 kg | 60-70 kg | 30-40% (agua) |
> | Trilla | 60 kg | 20-25 kg grano |
> | Normal | Limpieza | 25 kg |
> | 22-24 kg | 3-5% | Almacenaje (1 año) |
> | 24 kg | 22-23 kg | 3-5% |
---

### 7.2 Procesamiento de Amaranto

> [!example]- 🌺 AMARANTO: PROCESO SIMPLIFICADO (Expandir)
> 
> ``` PROCESAMIENTO DE AMARANTO ═══════════════════════════════════════════════════════════════
> 
> ✅ VENTAJA: MÁS FÁCIL que quinua • Granos se desprenden fácilmente • NO requiere lavado de saponinas • Listo para consumir después de limpiar
> 
> ═══════════════════════════════════════════════════════════════
> 
> FLUJO SIMPLIFICADO:
> 
> ```
> COSECHA ──► SECADO ──► TRILLA ──► VENTEO ──► LISTO
>                                      │
>                                      ▼
>                           ALMACENAMIENTO o CONSUMO
>                           (Sin lavado necesario)
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> ESPECIFICIDADES:
> 
> 1.  COSECHA ───────── • Las panojas cuelgan, son distintivas • Cortar cuando empiezan a secarse • Granos se caen fácilmente = casi maduro • Cosechar en la mañana (menos pérdida)
>     
> 2.  SECADO ─────── • Colgar panojas bajo techo • O extender en tendal • 5-10 días • Las panojas se vuelven quebradizas
>     
> 3.  TRILLA ─────── • FROTADO MANUAL es suficiente • Frotar panojas entre las manos • Los granos caen solos • Golpeo suave si es necesario
>     
> 
> ⚠️ CUIDADO: Granos muy pequeños (1 mm) Usar recipiente para recoger
> 
> 4.  VENTEO ─────── • VIENTO SUAVE (granos muy livianos) • Altura baja (no volar granos) • Verter entre dos recipientes • Repetir varias veces
>     
> 5.  CERNIDO ──────── • Malla MUY FINA (1-1.5 mm) • Importante para eliminar polvo
>     
> 6.  ALMACENAMIENTO ─────────────── • Igual que otros granos • Con hierbas repelentes • Duración: 1-3 años
>     
> 
> ═══════════════════════════════════════════════════════════════
> 
> LISTO PARA USAR:
> 
> ```
> • Cocinar directamente
> • Tostar para hacer "pop"
> • Moler para harina
> • Añadir a sopas
> 
> ¡No necesita lavado previo!
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```

---

### 7.3 Procesamiento de Chocho

> [!danger]- 🫘 CHOCHO: COSECHA + DESAMARGADO OBLIGATORIO (Expandir)
> 
> ``` PROCESAMIENTO DE CHOCHO ═══════════════════════════════════════════════════════════════
> 
> ⚠️ ADVERTENCIA: El chocho tiene DOS fases de procesamiento
> 
> FASE 1: COSECHA Y ALMACENAMIENTO (Grano seco amargo) FASE 2: DESAMARGADO (Antes de consumir)
> 
> ═══════════════════════════════════════════════════════════════
> 
> FASE 1: COSECHA Y SECADO ─────────────────────────
> 
> ```
> | COSECHA ──► SECADO ──► DESVAINADO ──► LIMPIEZA ──► ALMACÉN | │                                                │ | │                                                │ |
> |---|---|---|
> | └────────────────────────────────────────────────┘ | GRANO SECO AMARGO (TÓXICO) | Puede almacenarse así por años |
> ```
> 
> 1.  COSECHA ───────── • Cuando vainas estén secas y amarillas • Algunas se abren solas • Cortar plantas o arrancar vainas
>     
> 2.  SECADO ─────── • Extender plantas al sol • O colgar bajo techo • 7-14 días hasta muy secas • Las vainas crujen y se abren
>     
> 3.  DESVAINADO ─────────── • Manual: abrir vainas, sacar granos • Golpeo: meter en costal, golpear con palo • Las vainas secas se rompen fácilmente
>     
> 4.  LIMPIEZA ────────── • Venteo para eliminar restos de vaina • Cernido para eliminar piedras, tierra
>     
> 5.  ALMACENAMIENTO ─────────────── • Grano seco (<15% humedad) • Con hierbas repelentes • ETIQUETAR COMO "AMARGO - NO COMER SIN DESAMARGAR" • Duración: 3+ años
>     
> 
> ═══════════════════════════════════════════════════════════════
> 
> FASE 2: DESAMARGADO (Cuando se va a consumir) ──────────────────────────────────────────────
> 
> Ver nota detallada: [[NPE-4.6.3 Cultivo y Desamargado de Chocho-Tarwi]]
> 
> RESUMEN:
> 
> ```
> DÍA 0:   HIDRATAR (12-16 horas en agua)
> | DÍA 1:   COCINAR (1-2 horas, botar agua) | DÍA 2-7: LAVAR en agua corriente | O cambiar agua 3-4 veces/día |
> |---|---|---|
> | PRUEBA:  Probar 1 grano - debe ser SUAVE, no amargo | ⚠️ Si está amargo = SEGUIR LAVANDO | ❌ NUNCA consumir si está amargo |
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> > [!danger] 🚨 RECORDATORIO DE SEGURIDAD **El grano seco almacenado sigue siendo TÓXICO**
> > 
> > -   SIEMPRE etiquetar como amargo
> > -   Mantener fuera del alcance de niños
> > -   El desamargado es OBLIGATORIO antes de consumir
> > -   No hay atajos seguros

---

### 7.4 Procesamiento de Maíz

> [!example]- 🌽 MAÍZ: DESGRANADO Y CONSERVACIÓN (Expandir)
> 
> ``` PROCESAMIENTO DE MAÍZ ANDINO ═══════════════════════════════════════════════════════════════
> 
> FLUJO:
> 
> ```
> | COSECHA ──► SECADO ──► DESGRANADO ──► LIMPIEZA ──► ALMACÉN | │                            │ |
> |---|---|
> | │                            ▼ | │                     OPCIONAL: |
> | │                     NIXTAMALIZACIÓN | │                     (para mote, tortillas) |
> | │ | └── CHOCLO (maíz tierno) ──► Consumo fresco |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> TIPOS DE COSECHA:
> 
> 1.  CHOCLO (Tierno) ──────────────── • Cosecha temprana (grano lechoso) • Consumir en 2-3 días • Hervir, asar, en sopas • NO se almacena seco
>     
> 2.  MAÍZ SECO (Grano) ────────────────── • Cosecha cuando mazorcas secas • Hojas secas, granos duros • Para mote, tostado, harina, chicha
>     
> 
> ═══════════════════════════════════════════════════════════════
> 
> PROCESO PARA MAÍZ SECO:
> 
> 1.  COSECHA ───────── • Cuando hojas de mazorca estén secas • Granos duros al presionar • Se puede dejar secar en planta • O cosechar y secar bajo techo
>     
> 2.  SECADO ─────── • Colgar mazorcas en lugar ventilado • O amontonar en capas • 3-6 semanas hasta muy seco • La "tusa" (olote) debe estar dura y liviana
>     
>     ```
>     ┌─────────────────────────────┐
> | │  🌽  🌽  🌽  🌽  🌽         │ | │    ╲│╱╲│╱╲│╱╲│╱╲│╱         │  Mazorcas | │     │   │   │   │   │       │  colgadas |
> |---|---|---|
> | │     │   │   │   │   │       │ | └─────────────────────────────┘ | Lugar seco, ventilado |
>     ```
>     
> 3.  DESGRANADO ───────────
>     
> 
> MÉTODO MANUAL: • Frotar una mazorca contra otra • Los granos caen
> 
> MÉTODO CON OLOTE: • Usar el olote de una mazorca • Para frotar y desgranar otras
> 
> MÉTODO GOLPEO: • Meter mazorcas en costal • Golpear con palo
> 
> 4.  LIMPIEZA ────────── • Ventear para eliminar restos • Cernir con malla gruesa (8-10 mm)
>     
> 5.  ALMACENAMIENTO ─────────────── • Grano seco (<14%) • Con hierbas repelentes • Contenedor hermético • Duración: 2-5 años
>     
> 
> ALTERNATIVA: Almacenar en mazorca • Más protección natural • Ocupa más espacio • Desgranar cuando se necesite
> 
> ═══════════════════════════════════════════════════════════════
> 
> NIXTAMALIZACIÓN (Opcional, para mote):
> 
> ```
> Ver [[NTA-4.6.5 Variedades de Maíz Andino]]
> 
> Proceso con cal/ceniza que:
> • Afloja la cáscara
> • Mejora nutrición (libera niacina)
> • Permite hacer mote, tortillas, tamales
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> [!example]- 🖼️ IMAGEN 5: FLUJOS DE PROCESAMIENTO POR GRANO
> 
> ![](Pasted%20image%2020260114214240.png)

---

## 🛠️ 8.0 HERRAMIENTAS Y EQUIPAMIENTO

### 8.1 Kit Básico de Procesamiento

> [!tip]- 🧰 HERRAMIENTAS ESENCIALES (Expandir)
> 
> **LISTA DE HERRAMIENTAS MÍNIMAS:**
> 
> | Herramienta | Uso |
> |---|---|
> | Material | Cantidad |
> | **Lonas/Plásticos** | Secado, trilla |
> | Polietileno grueso | 2-3 (4x4m) |
> | **Garrotes** | Trillar |
> | Madera dura | 2-4 |
> | **Cedazos** | Cernir |
> | Madera + malla | 2 (grueso y fino) |
> | **Bandejas/Bateas** | Ventear |
> | Madera o plástico | 2-3 |
> | **Costales** | Almacenar, trillar |
> | Yute, polipropileno | 10-20 |
> | **Escoba** | Reunir granos |
> | Fibra vegetal | 1-2 |
> | **Baldes** | Recoger, lavar |
> | Plástico | 3-4 |
> | **Recipientes herméticos** | Almacenar |
> | Plástico, metal, barro | Según necesidad |
> | **Cuerdas** | Atar, colgar |
> | Natural o sintética | 20-30 m |
> | **Estacas** | Construir parvas |
> | Madera | 10-20 |
> ``` KIT BÁSICO DE PROCESAMIENTO ═══════════════════════════════════════════════════════════════
> 
> PARA SECADO:
> 
> ```
> | ┌─────────────────────────┐ | │  LONA PLÁSTICA (4x4m)   │    Para tendal |
> |---|---|
> | │  ═══════════════════    │ | └─────────────────────────┘ |
> | ┌─────────────────────────┐ | │  CUERDAS + ESTACAS      │    Para parvas y |
> | │  ═══════════════════    │    estructuras | └─────────────────────────┘ |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> PARA TRILLA:
> 
> ```
> | ╔════════════════════════╗ | ║      GARROTE           ║    Madera dura |
> |---|---|
> | ║   ═══════════════════  ║    1.5-2 m largo | ╚════════════════════════╝ |
> | ┌─────────────────────────┐ | │  COSTAL RESISTENTE      │    Para trillar dentro |
> | │  ═══════════════════    │ | └─────────────────────────┘ |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> PARA LIMPIEZA:
> 
> ```
> | ┌─────────────────────────┐ | │  BANDEJA/BATEA          │    Para ventear |
> |---|---|
> | │     ╭───────────╮       │ | │     │           │       │ |
> | │     ╰───────────╯       │ | └─────────────────────────┘ |
> | ┌─────────────────────────┐ | │  CEDAZO GRUESO          │    Malla 3-4 mm |
> | │  ┌─╬╬╬╬╬╬╬╬╬╬╬─┐       │    Elimina basura | │  └─────────────┘        │ |
> | └─────────────────────────┘ | ┌─────────────────────────┐ |
> | │  CEDAZO FINO            │    Malla 1-2 mm | │  ┌─╬╬╬╬╬╬╬╬╬╬╬─┐       │    Retiene grano |
> | │  └─────────────┘        │ | └─────────────────────────┘ |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> PARA ALMACENAMIENTO:
> 
> ```
> ┌─────────────────────────┐
> | │  TINAJA/BIDÓN/CANECA    │    Contenedor hermético | │       ┌───┐             │    o semi-hermético |
> |---|---|
> | │       │   │             │ | │       │   │             │ |
> | │       └───┘             │ | └─────────────────────────┘ |
> | ┌─────────────────────────┐ | │  HIERBAS REPELENTES     │    Muña, eucalipto, |
> | │  🌿 🌿 🌿 🌿 🌿         │    ají, ceniza | └─────────────────────────┘ |
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```

---

### 8.2 Construcción de Herramientas

> [!note]- 🔧 FABRICACIÓN CASERA (Expandir)
> 
> **CONSTRUCCIÓN DE CEDAZO:**
> 
> ``` CONSTRUCCIÓN DE CEDAZO/ZARANDA ═══════════════════════════════════════════════════════════════
> 
> MATERIALES: • 4 listones de madera (50-60 cm × 5 cm × 2 cm) • Malla metálica o plástica (tamaño según grano) • Clavos o tornillos • Grapas o tachuelas
> 
> PASOS:
> 
> 1.  CORTAR LISTONES
> 
> ├──────────────────────────┤ 60 cm (2 piezas) ├────────────────────┤ 50 cm (2 piezas)
> 
> 2.  ARMAR MARCO
> 
> ┌──────────────────────────────────┐ │ │ │ │ Clavar o │ │ atornillar │ │ esquinas │ │ └──────────────────────────────────┘
> 
> 3.  FIJAR MALLA
> 
> ┌──────────────────────────────────┐ │ ╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬ │ │ ╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬ │ Grapar malla │ ╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬ │ por debajo │ ╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬ │ del marco │ ╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬ │ └──────────────────────────────────┘
> 
> Tensar bien para que no se hunda
> 
> 4.  REFORZAR (opcional)
> 
> ┌──────────────────────────────────┐ │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│ Listón adicional │ ╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬ │ sobre la malla │ ╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬ │ en el borde │ ╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬╬ │ │░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│ └──────────────────────────────────┘
> 
> ═══════════════════════════════════════════════════════════════
> 
> TAMAÑOS DE MALLA:
> 
> │ Propósito │ Tamaño Malla │ ├────────────────────────────┼──────────────┤ │ Retener quinua │ 2-3 mm │ │ Pasar quinua, ret. basura │ 3-4 mm │ │ Retener amaranto │ 1-1.5 mm │ │ Pasar amaranto │ 2 mm │ │ Retener maíz │ 8-10 mm │ │ Retener chocho │ 6-8 mm │
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> **GARROTE PARA TRILLA:**
> 
> ``` CONSTRUCCIÓN DE GARROTE ═══════════════════════════════════════════════════════════════
> 
> MATERIAL: • Rama recta de madera dura • 1.5-2 metros de largo • 4-6 cm de diámetro
> 
> MADERAS RECOMENDADAS: • Eucalipto (abundante) • Capulí • Nogal • Cualquier madera dura local
> 
> PREPARACIÓN:
> 
> ```
> | 5. Cortar rama recta | ╔════════════════════════════════════════╗ |
> |---|---|
> | ║                                        ║ | ╚════════════════════════════════════════╝ |
> | 1.5 - 2 metros | 6. Quitar corteza (evita astillas) |
> | 7. Secar (2-4 semanas) | 8. Lijar extremos (comodidad al agarrar) |
> | 9. Opcional: Marcar un extremo para | saber cuál es el mango |
> ```
> 
> USO:
> 
> ```
> | ╔═══════════════════════════════════╗ | ║   MANGO                           ║ | ╚═══════════════════════════════════╝ |
> |---|---|---|
> | │ | │  Agarrar aquí | │ |
> | ▼ | ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ | Panojas sobre lona |
> | Golpear con movimiento de arco | Alternar lados | Ritmo constante |
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```

---

## 🧘 9.0 EL FACTOR HUMANO

### 9.1 Organización del Trabajo

> [!quote] 💭 SABIDURÍA PARA EL PROCESAMIENTO *"El grano en el campo es promesa; el grano en el almacén es seguridad. Entre uno y otro hay días de trabajo que no pueden apurarse ni descuidarse. El sol seca cuando quiere, no cuando tú quieres. El viento viene cuando viene. La paciencia del agricultor no es pasividad: es saber que hay tiempos que no se pueden forzar, solo aprovechar."*

### 9.2 Trabajo Comunitario (Minga)

> [!success]- 👥 LA MINGA DE COSECHA Y TRILLA (Expandir)
> 
> **VENTAJAS DEL TRABAJO COMUNITARIO:**
> 
> | Aspecto | Trabajo Solo | Minga Comunitaria |
> |---|---|---|
> | Velocidad | Lento | 5-10 veces más rápido |
> | Fatiga | Alta | Distribuida |
> | Equipo | Limitado | Compartido |
> | Conocimiento | Individual | Colectivo |
> | Moral | Puede decaer | Se mantiene alta |
> | Costo | Todo uno | Se comparte |
> ``` ORGANIZACIÓN DE MINGA DE TRILLA ═══════════════════════════════════════════════════════════════
> 
> ROLES TÍPICOS:
> 
> ```
> | COORDINADOR | │ |
> |---|---|
> | ├── GRUPO DE TRILLA (4-6 personas) | │       │ |
> | │       ├── Golpeadores con garrotes | │       └── Volteadores de material |
> | │ | ├── GRUPO DE LIMPIEZA (2-4 personas) |
> | │       │ | │       ├── Venteadores |
> | │       └── Cernidores | │ |
> | ├── GRUPO DE SECADO (2-3 personas) | │       │ |
> | │       ├── Extender granos | │       └── Voltear periódicamente |
> | │ | └── APOYO (2-3 personas) |
> | │ | ├── Preparar alimentos |
> | ├── Traer agua | └── Cuidar niños |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> ORGANIZACIÓN ROTATIVA:
> 
> ```
> | Cada familia del grupo organiza minga cuando | es su cosecha. |
> |---|---|
> | Familia A cosecha → Todos ayudan | Familia B cosecha → Todos ayudan |
> | Familia C cosecha → Todos ayudan | ... |
> | RECIPROCIDAD: Nadie trabaja solo, | nadie se queda sin ayuda |
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> ELEMENTOS DE LA MINGA:
> 
> ```
> | ✓ Trabajo compartido | ✓ Comida comunitaria (la familia anfitriona provee) | ✓ Chicha o bebida tradicional |
> |---|---|---|
> | ✓ Música y conversación | ✓ Transmisión de conocimientos | ✓ Fortalecimiento de lazos |
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> > [!tip] 💡 LA MINGA ES MÁS QUE TRABAJO La minga no es solo eficiencia: es comunidad, es cultura, es la forma andina de decir "no estás solo".
> > 
> > En un escenario post-colapso, recuperar la minga puede ser la diferencia entre sobrevivir aislados o prosperar juntos.

---

### 9.3 Manejo de Pérdidas

> [!warning]- 😔 SI ALGO SALE MAL (Expandir)
> 
> **PROBLEMAS COMUNES Y SOLUCIONES:**
> 
> | Problema | Causa | Solución |
> |---|---|---|
> | Prevención | Grano enmohece | Guardó húmedo |
> | Separar, secar, evaluar | Secar bien antes de guardar | Gorgojos |
> | No solarizó, sin repelentes | Solear, cernir, renovar hierbas | Tratamiento solar + repelentes |
> | Ratones | Contenedor no seguro | Cambiar contenedor, trampas |
> | Contenedores herméticos | Grano germina | Muy húmedo al guardar |
> | Pérdida parcial o total | Verificar humedad | Pérdida en trilla |
> | Técnica inadecuada | Mejorar para próxima vez | Práctica, lona bien colocada |
> ``` EVALUACIÓN DE GRANO DAÑADO ═══════════════════════════════════════════════════════════════
> 
> SI ENCUENTRAS PROBLEMAS:
> 
> ```
> 1. EVALUAR EXTENSIÓN
>    ────────────────────
>    • ¿Qué porcentaje está afectado?
>    • ¿El daño está localizado o general?
>    • ¿Hay olor a moho?
> 
> 2. DECIDIR ACCIÓN
>    ────────────────
> 
>    < 10% afectado:
>    • Separar partes dañadas
>    • Solear el resto
>    • Renovar repelentes
>    • Consumir pronto
> 
>    10-30% afectado:
>    • Separar cuidadosamente
>    • El resto puede usarse para animales
>    • O sembrar si germina
> 
>    > 30% afectado o con moho:
>    • Evaluar si algo es salvable
>    • Considerar pérdida
>    • Compostar o quemar
>    • APRENDER de la experiencia
> ```
> 
> ═══════════════════════════════════════════════════════════════
> 
> MOHO = PELIGRO
> 
> ```
> ❌ NUNCA consumir granos con moho visible
> ❌ NUNCA "lavar y usar" granos mohosos
> ❌ NUNCA mezclar granos mohosos con buenos
> 
> Las micotoxinas:
> • Son invisibles
> • No se destruyen con cocción
> • Causan enfermedades graves
> ```
> 
> ═══════════════════════════════════════════════════════════════ ```
> 
> > [!info] 🕊️ MENSAJE DE CONSUELO
> > 
> > *"Perder parte de la cosecha es doloroso, pero es parte de aprender. Los agricultores más sabios son los que más han perdido y han seguido adelante.*
> > 
> > *Cada pérdida enseña: secar más, revisar mejor, proteger bien. La próxima cosecha será más segura porque aprendiste de esta.*
> > 
> > *No te culpes. Aprende. Continúa."*

---

## 🔗 10.0 CONEXIONES Y NAVEGACIÓN

### 10.1 Glosario de Términos

Término

Definición

**Trilla**

Separar granos de la planta seca

**Venteo**

Limpiar granos usando el viento

**Parva**

Montón ordenado de plantas para secar

**Tendal**

Superficie para secar granos al sol

**Era**

Área preparada para trillar

**Garrote**

Palo para golpear en la trilla

**Cedazo/Zaranda**

Marco con malla para cernir

**Solarización**

Tratamiento solar contra plagas

**Minga**

Trabajo comunitario recíproco

**Desgrane**

Caída prematura de granos

### 10.2 Tiempos de Referencia

Grano

Secado Campo

Trilla

Limpieza

Secado Final

Total

Quinua

7-14 días

2-4 h/10kg

1-2 h/10kg

3-5 días

12-22 días

Amaranto

5-10 días

1-2 h/10kg

1 h/10kg

2-4 días

8-16 días

Chocho

7-14 días

1-2 h/10kg

1 h/10kg

3-5 días

12-22 días

Maíz

14-30 días

2-3 h/10kg

1 h/10kg

3-7 días

20-40 días

### 10.3 Navegación Rápida

> [!info] 🧭 MAPA DE NAVEGACIÓN
> 
> **VOLVER A:** - [[PC-4.6 Granos Andinos]] ← Protocolo del capítulo - [[Índice-Proyecto-Cassandra]] ← Índice general
> 
> **NOTAS DE CULTIVO ESPECÍFICAS:** - [[NPE-4.6.1 Cultivo de Quinua]] - [[NPE-4.6.2 Cultivo de Amaranto-Kiwicha]] - [[NPE-4.6.3 Cultivo y Desamargado de Chocho-Tarwi]] - [[NTA-4.6.5 Variedades de Maíz Andino]]
> 
> **RELACIONADOS:** - [[NTA-4.6.7 El Sistema de Chakra Andina]] → Policultivo integrado - [[NTA-4.9.1 Banco de Semillas Comunitario]] → Conservación de semillas

---

> [!quote] 🕊️ NOTA DE ESPERANZA FINAL *"El procesamiento post-cosecha es el puente entre el campo y la mesa, entre el trabajo de meses y el alimento de años. Es el arte de transformar lo perecedero en duradero, lo vulnerable en seguro.*
> 
> *Nuestros abuelos perfeccionaron estas técnicas durante milenios, sin electricidad, sin plástico, sin químicos. Solo tenían el sol, el viento, las plantas y su ingenio. Y con eso alimentaron civilizaciones.*
> 
> *Cuando aprendas a secar, trillar, limpiar y almacenar tus granos, estarás recuperando un conocimiento que casi se perdió. Estarás cerrando un círculo que comenzó hace miles de años en estos mismos Andes.*
> 
> *El grano bien guardado es paz. Es la certeza de que, pase lo que pase, hay comida esperando. Es la libertad de no depender de nadie para lo más básico: alimentarte.*
> 
> *Aprende bien. Practica mucho. Y transmite este conocimiento. Porque los granos que guardes hoy pueden ser la semilla de mañana."*

---

**FIN DE NTA-4.6.4**
