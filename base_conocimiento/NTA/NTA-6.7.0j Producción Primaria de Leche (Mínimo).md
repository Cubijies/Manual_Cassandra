---
id: NTA-6.7.0j
titulo: Producción Primaria de Leche (Mínimo)
subtitulo: Ordeño e higiene básica de la leche
tipo: NTA
capitulo: "6"
seccion: "6.7"
version: 1.0-Piedra_Rosetta
estado: Completo
fecha_creacion: 2026-01-23
fecha_modificacion: 2026-02-12
prioridad: CRÍTICA
nivel_criticidad: VITAL
complejidad: Básico
dificultad: Media
nivel_riesgo: Alto
categorias:
  - Lácteos
  - Ordeño
  - Producción Primaria
  - Higiene
tags:
  - piedra-rosetta
  - ordeno
  - leche
  - higiene
  - produccion-primaria
  - vaca
  - cabra
alias:
  - Ordeño Básico
  - Producción de Leche
  - Milking Basics
conexiones:
  padre:
    - "[[PC-6.7]]"
  hermanas:
    - "[[PC-6.7-T3]]"
    - "[[PC-7.1]]"
  hijas: []
protocolo_padre: "[[PC-6.7]]"
prerequisitos:
  - "[[PC-6.7]]"
conceptos_relacionados:
  - "[[PC-7.1]]"
  - "[[CON-50]]"
usado_en:
  - "[[NPE-6.7.1]]"
  - "[[NPE-6.7.3]]"
advertencia: |
  La calidad del producto final depende de la calidad
  de la leche. Leche contaminada = productos contaminados.
  La higiene del ordeño es TAN importante como la
  higiene del procesamiento.
contexto_aplicacion: |
  Guía básica de producción primaria de leche: técnica
  de ordeño manual, higiene pre y post ordeño, manejo
  de la leche recién ordeñada, enfriamiento, y detección
  de mastitis y leche anormal.
ambito_geografico:
  zona_primaria: Universal
  zonas_aplicacion:
    - Costa (0-500 msnm)
    - Sierra (2000-3500 msnm)
    - Amazonía (200-1000 msnm)
clima_optimo:
  temperatura: ""
  humedad_relativa: ""
requerimientos:
  tiempo_total: 30-60 min por ordeño
  tiempo_estimado: 2 horas estudio
  personas_requeridas: 1
  materiales_criticos:
    - Animal en lactancia
    - Balde de ordeño limpio
    - Agua limpia y paños
  herramientas:
    - Balde de acero inoxidable o plástico
    - Colador/filtro
    - Recipiente de almacenamiento
  conocimientos_previos:
    - "[[PC-7.1]]"
relevancia_supervivencia:
  justificacion: |
    Sin leche de calidad no hay lácteos de calidad.
    El ordeño higiénico es la base de toda la cadena
    de producción láctea.
  valor_estrategico:
    - Base de toda producción
    - Prevención de enfermedades
    - Calidad del producto
  vida_util: Permanente (habilidad)
riesgos_principales:
  - Contaminación de la leche
  - Mastitis no detectada
  - Leche de mala calidad
bibliografia:
  - FAO Manual de Ordeño
  - Dairy Farming Basics
fuentes_tradicionales: Práctica universal de ordeño
bibliografia_detectada:
  - RosaDDetal_2017
  - ProyectoCassandra_2024
---
---


> [!danger] 🐄 **NOTA SOBRE PRODUCCIÓN PRIMARIA DE LECHE**
> 
> Producir tu propia leche es uno de los pasos más significativos hacia la autosuficiencia alimentaria. Sin embargo, los animales son **seres vivos que dependen completamente de ti**. Esta responsabilidad no puede tomarse a la ligera.
> 
> | Realidad | Implicación | **365 días/año** |
> |---|---|---|
> | No hay vacaciones del ordeño | **2 veces al día** | Rutina inflexible |
> | **Alimentación diaria** | Costo continuo | **Emergencias médicas** |
> | Pueden ocurrir a cualquier hora | **Compromiso de años** | No es proyecto temporal |
> **Esta nota proporciona fundamentos mínimos. La experiencia práctica y la mentoría de productores locales son irreemplazables.**

---

# 🐄 NTA-6.7.0j: Producción Primaria de Leche (Mínimo)

## Fundamentos de Manejo de Animales Lecheros para Autosuficiencia

---

> [!quote] 📜 **Epígrafe**
> 
> *"La vaca no es una máquina de leche; es un ser vivo que requiere cuidado, respeto y conocimiento. Quien entiende esto y acepta la responsabilidad, será recompensado con el alimento más completo que la naturaleza ofrece. Quien lo olvida, causará sufrimiento al animal y fracasará en su empresa."*
> 
> — Fundamentos para el Manual de Campo

---

> [!abstract]- 📖 **Narrativa Introductoria: El Pacto Antiguo** *(Click para expandir)*
> 
> ### 🐄 Diez Mil Años de Compañerismo
> 
> Hace aproximadamente 10,000 años, en algún lugar del Creciente Fértil, los humanos comenzaron a mantener cabras y ovejas no solo para carne, sino para su leche. Poco después, las vacas se unieron a este pacto. Este fue uno de los desarrollos más transformadores de la historia humana.
> 
> La leche permitió:
> 
> -   **Alimento continuo** sin matar al animal
> -   **Proteína de alta calidad** durante todo el año
> -   **Productos conservables** (queso, yogur, mantequilla)
> -   **Uso de tierras marginales** donde no crecen cultivos
> 
> ### 🏡 La Granja de Subsistencia Tradicional
> 
> Durante milenios, la imagen típica de autosuficiencia incluía:
> 
> ``` GRANJA DE SUBSISTENCIA TRADICIONAL
> 
> ```
> ┌─────────────────────────────────────────────┐
> | │                                             │ | │   🏠 CASA                                   │ |
> |---|---|
> | │                                             │ | │   🐄 1-2 VACAS          🐐 3-5 CABRAS      │ |
> | │      o                      o               │ | │   🐑 5-10 OVEJAS                           │ |
> | │                                             │ | │   🌾 HUERTO + CAMPO                        │ |
> | │                                             │ | │   🐷 CERDOS (usan suero)                   │ |
> | │                                             │ | │   🐔 GALLINAS                              │ |
> | │                                             │ | └─────────────────────────────────────────────┘ |
> | Sistema integrado donde cada elemento | apoya a los demás |
> ```
> 
> ```
> 
> ### 📉 La Pérdida del Conocimiento
> 
> | En el siglo XX, la producción de leche se industrializó: | Era |
> |---|---|
> | Producción típica | Conocimiento familiar |
> | 1900 | Mayoría de familias rurales tenían animales |
> | Universal | 1950 |
> | Especialización creciente | Común en zonas rurales |
> | 1980 | Granjas industriales dominan |
> | Raro | 2020 |
> | Casi toda leche es industrial | Casi perdido |
> Hoy, muy pocas personas saben ordeñar una cabra o cuidar una vaca lechera. Este conocimiento, que era universal, casi ha desaparecido en dos generaciones.
> 
> ### 🔄 Recuperando el Conocimiento
> 
> Esta nota busca preservar los **fundamentos mínimos** necesarios para:
> 
> -   Elegir el animal adecuado para tu situación
> -   Proporcionar cuidado básico
> -   Ordeñar higiénicamente
> -   Reconocer problemas de salud
> -   Mantener producción a pequeña escala
> 
> No reemplaza años de experiencia, pero proporciona la base sobre la cual construir.
> 
> ### ⚠️ Una Advertencia Sincera
> 
> | Antes de adquirir animales lecheros, considera honestamente: | Pregunta |
> |---|---|
> | Si la respuesta es "no"... | ¿Puedo comprometerme a ordeñar 2x/día, 365 días/año? |
> | Reconsidera o busca alternativas | ¿Tengo espacio adecuado (pastura, refugio)? |
> | No es viable | ¿Puedo costear alimentación continua? |
> | Busca fuentes de alimento primero | ¿Tengo acceso a veterinario (o estoy dispuesto a aprender)? |
> | El animal sufrirá | ¿Tengo plan para cuando el animal no produzca leche? |
> | Piensa en ciclo completo | ¿Mi familia está de acuerdo con este compromiso? |
> | Conflictos asegurados | Si todas las respuestas son "sí", continúa leyendo. |
---

## 📑 Contenido de Esta Nota

```toc
min_depth: 1
max_depth: 3
```

---

# 🥛 1.0 FUNDAMENTOS DE LA PRODUCCIÓN LECHERA

## 1.1 ¿Cómo Producen Leche los Animales?

> [!info]- 📖 **Fisiología Básica de la Lactancia**
> 
> La producción de leche es un proceso biológico que ocurre **después del parto** y requiere estímulo continuo.
> 
> ### El Ciclo Básico
> 
> | Etapa | Descripción | Duración típica |
> |---|---|---|
> | **Gestación** | Animal preñado, no produce leche | 5-9 meses según especie |
> | **Parto** | Nace la cría | 1 día |
> | **Calostro** | Primera leche, para la cría | 3-5 días |
> | **Lactancia** | Producción de leche comercial | 5-10 meses |
> | **Secado** | Dejar de ordeñar, descanso | 1-2 meses |
> | **Nueva gestación** | Reinicio del ciclo | — |
> ``` CICLO DE LACTANCIA
> 
> ```
> | GESTACIÓN               LACTANCIA            SECADO | (sin leche)              (con leche)         (sin leche) | ─────────────────────┬─────────────────────────┬─────────── |
> |---|---|---|
> | │                         │ | ▼                         ▼ | PARTO                     SECADO |
> | │                         │ | │                         │ | Producción           │     ╭─────────╮        │ |
> | de leche:     0      │    ╱           ╲       │      0 | │   ╱             ╲      │ | │  ╱               ╲     │ |
> | │ ╱                 ╲    │ | │╱                   ╲   │ | ─────────────────────┴─────────────────────┴──┴─────────── |
> | │                    │ | └────── 7-10 meses ──┘ | Período de ordeño |
> ```
> 
> ```
> 
> ### Implicaciones Prácticas
> 
> | Realidad | Consecuencia |
> |---|---|
> | **Necesita parir para producir** | Debes manejar reproducción |
> | **Producción disminuye con tiempo** | Pico al inicio, baja gradualmente |
> | **Período seco necesario** | 2-4 meses/año sin leche |
> | **Cría nace cada ciclo** | Debes tener plan para crías |
---

## 1.2 Producción Esperada por Especie

> [!abstract]- 📊 **Cuánta Leche Esperar**
> 
> | Especie | Producción diaria (promedio) | Lactancia (meses) |
> |---|---|---|
> | Leche/año | **Cabra (buena lechera)** | 2-4 litros |
> | 8-10 | 600-1,200 L | **Vaca (raza lechera)** |
> | 15-25 litros | 10 | 4,500-7,500 L |
> | **Vaca (doble propósito)** | 8-15 litros | 8-10 |
> | 2,400-4,500 L | **Oveja (raza lechera)** | 1-2 litros |
> | 5-7 | 150-400 L | **Búfala** |
> | 5-10 litros | 9-10 | 1,500-3,000 L |
> ### Producción para Familia Típica
> 
> ``` NECESIDADES vs. PRODUCCIÓN
> 
> ```
> | Familia de 4 personas: | Consumo estimado: 2-3 litros/día | OPCIÓN A: 1 CABRA BUENA |
> |---|---|---|
> | ┌─────────────────────────────────┐ | │ Producción: 2-3 L/día          │ | │ Cubre: Consumo diario          │ |
> | │ Excedente: Poco o nada         │ | └─────────────────────────────────┘ | OPCIÓN B: 2-3 CABRAS |
> | ┌─────────────────────────────────┐ | │ Producción: 4-8 L/día          │ | │ Cubre: Consumo + queso/yogur   │ |
> | │ Excedente: Para conservar      │ | └─────────────────────────────────┘ | OPCIÓN C: 1 VACA PEQUEÑA |
> | ┌─────────────────────────────────┐ | │ Producción: 8-15 L/día         │ | │ Cubre: Todo + excedente        │ |
> | │ Nota: Mucha leche, puede       │ | │       sobrar (cerdos, ternero) │ | └─────────────────────────────────┘ |
> ```
> 
> ```

---

## 1.3 La Realidad del Compromiso

> [!warning]- ⚠️ **Lo Que Nadie Te Dice**
> 
> ### Rutina Diaria Típica
> 
> | Hora | Actividad | Duración | **5:00-6:00 AM** | Primer ordeño |
> |---|---|---|---|---|
> | 30-60 min | — | Alimentar, dar agua | 15-30 min | — |
> | Limpieza de instalaciones | 15-30 min | **Durante el día** | Supervisión, pastura | Variable |
> | **5:00-6:00 PM** | Segundo ordeño | 30-60 min | — | Alimentar, dar agua |
> | 15-30 min | — | Revisar animales | 15 min | **Total: 2-4 horas diarias, todos los días del año.** |
> ### Costos Ocultos
> 
> | Costo | Descripción |
> |---|---|
> | **Alimentación** | Heno, grano, minerales (constante) |
> | **Veterinario** | Emergencias, vacunas, desparasitantes |
> | **Instalaciones** | Cercas, refugio, comederos |
> | **Equipos** | Ordeño, almacenamiento, procesamiento |
> | **Transporte** | Llevar animal al veterinario, comprar alimento |
> | **Reproducción** | Semental o inseminación artificial |
> | **Tiempo** | Tu recurso más valioso |
> ### Las Dificultades Reales
> 
> | Situación | Realidad |
> |---|---|
> | **Enfermedad** | Puede ocurrir a medianoche |
> | **Clima extremo** | Igual hay que ordeñar |
> | **Vacaciones** | Necesitas quien te reemplace |
> | **Precio del alimento** | Fluctúa, puede subir mucho |
> | **Muerte del animal** | Pérdida emocional y económica |
> | **Crías machos** | Hay que decidir qué hacer con ellos |
---

## 1.4 Beneficios de la Producción Propia

> [!success]- ✅ **Por Qué Vale la Pena**
> 
> | Beneficio | Detalle |
> |---|---|
> | **Leche fresca diaria** | Calidad superior, recién ordeñada |
> | **Control total** | Sabes qué come el animal |
> | **Productos derivados** | Queso, yogur, mantequilla, ghee |
> | **Independencia alimentaria** | No dependes del mercado |
> | **Fertilizante** | Estiércol para huerto |
> | **Conexión con la tierra** | Ritmo natural, satisfacción |
> | **Educación** | Para toda la familia |
> | **Excedentes** | Posible venta o trueque |
> | **Ciclo cerrado** | Suero para cerdos, estiércol para pastos |
> ``` CICLO INTEGRADO DE LA GRANJA LECHERA
> 
> ```
>        PASTOS/HUERTO
> | │ | ▼ Alimento | ┌───────────┐ |
> |---|---|---|
> | │  ANIMAL   │────────▶ ESTIÉRCOL | │  LECHERO  │              │ | └─────┬─────┘              │ |
> | │                    ▼ | ▼              FERTILIZA | LECHE             PASTOS/HUERTO |
> | │ | ┌────────┼────────┐ | │        │        │ |
> | ▼        ▼        ▼ | CONSUMO   QUESO   MANTEQUILLA | DIRECTO     │ |
> | │ | ▼ | SUERO ──────▶ CERDOS/GALLINAS |
> ```
> 
> ```

---

# 🐐 2.0 SELECCIÓN DE ESPECIE Y RAZA

## 2.1 Comparación de Especies Lecheras

> [!abstract]- 📊 **¿Qué Animal Elegir?**
> 
> | Factor | CABRA |
> |---|---|
> | VACA | OVEJA |
> | **Espacio necesario** | ⭐ Poco |
> | ⭐⭐⭐ Mucho | ⭐⭐ Moderado |
> | **Costo inicial** | ⭐ Bajo |
> | ⭐⭐⭐ Alto | ⭐⭐ Moderado |
> | **Costo alimentación** | ⭐ Bajo |
> | ⭐⭐⭐ Alto | ⭐⭐ Moderado |
> | **Producción de leche** | ⭐⭐ Media |
> | ⭐⭐⭐ Alta | ⭐ Baja |
> | **Facilidad de manejo** | ⭐⭐⭐ Fácil |
> | ⭐⭐ Requiere experiencia | ⭐⭐ Moderado |
> | **Calidad de leche** | ⭐⭐⭐ Excelente |
> | ⭐⭐⭐ Excelente | ⭐⭐⭐ Muy rica |
> | **Uso en terreno difícil** | ⭐⭐⭐ Excelente |
> | ⭐ Limitado | ⭐⭐⭐ Excelente |
> | **Resistencia** | ⭐⭐⭐ Alta |
> | ⭐⭐ Variable | ⭐⭐⭐ Alta |
> | **Para principiantes** | ⭐⭐⭐ Ideal |
> | ⭐ Difícil | ⭐⭐ Posible |
> ``` ÁRBOL DE DECISIÓN: ¿QUÉ ANIMAL?
> 
> ```
> ¿Cuánto espacio tienes?
>          │
> ┌────────┴────────┐
> │                 │
> ```
> 
> POCO MUCHO (<0.5 ha) (>1 ha) │ │ ▼ ▼ CABRAS ¿Experiencia previa? (2-3) │ ┌───────┴───────┐ │ │ NO SÍ │ │ ▼ ▼ CABRAS VACA (empezar) (si prefieres) │ ▼ Después de 1-2 años considerar vaca ```

---

## 2.2 Factores de Decisión Detallados

> [!abstract]- 📋 **Análisis por Factor**
> 
> ### Espacio Disponible
> 
> | Animal | Espacio mínimo (pastura) | Espacio óptimo |
> |---|---|---|
> | **Cabra** | 200-400 m² por animal | 1,000+ m² por animal |
> | **Vaca** | 2,000-4,000 m² por animal | 5,000-10,000 m² |
> | **Oveja** | 300-500 m² por animal | 1,000+ m² por animal |
> ### Clima
> 
> | Clima | Mejor opción | Consideraciones |
> |---|---|---|
> | **Tropical húmedo** | Cabras (adaptadas), búfalos | Vacas europeas sufren calor |
> | **Tropical seco** | Cabras | Resistentes a escasez |
> | **Templado** | Cualquiera | Zona ideal |
> | **Frío/Montaña** | Vacas, ovejas | Cabras necesitan refugio |
> | **Árido** | Cabras, camellos | Menor necesidad de agua |
> ### Terreno
> 
> | Tipo de terreno | Mejor animal | Por qué |
> |---|---|---|
> | **Plano con pasto** | Vaca | Pastoreo eficiente |
> | **Montañoso/rocoso** | Cabra | Trepadoras naturales |
> | **Arbustivo/bosque** | Cabra | Ramonean arbustos |
> | **Pastos cortos** | Oveja | Pastoreo al ras |
> | **Húmedo/pantanoso** | Búfalo | Adaptado a agua |
> ### Inversión Inicial
> 
> Animal
> 
> | Costo animal (aproximado) | Instalaciones mínimas | **Cabra lechera** |
> |---|---|---|
> | $100-400 USD | $200-500 | **Vaca lechera** |
> | $800-2,500 USD | $500-1,500 | **Oveja lechera** |
> | $150-400 USD | $200-500 | *Precios muy variables según región y raza* |
---

## 2.3 Recomendación para Principiantes

> [!success]- ⭐ **Comienza con Cabras**
> 
> Para la mayoría de principiantes, las **cabras** son la mejor opción inicial:
> 
> | Ventaja para principiantes | Explicación | **Tamaño manejable** |
> |---|---|---|
> | Fácil de controlar, menos intimidante | **Menor inversión** | Si fallas, pérdida menor |
> | **Menor espacio** | Viable en propiedades pequeñas | **Menor consumo** |
> | Costo de alimentación menor | **Personalidad** | Inteligentes, forman vínculo |
> | **Producción adecuada** | Suficiente para familia | **Doble propósito** |
> | Leche + carne | **Comunidad** | Muchos criadores dispuestos a ayudar |
> ### Estrategia Sugerida
> 
> | Año | Acción | **Año 0** |
> |---|---|---|
> | Buscar mentor, aprender teoría, visitar granjas | **Año 1** | Adquirir 2 cabras lecheras (ya paridas, en producción) |
> | **Año 2** | Aprender reproducción, primera cría propia | **Año 3** |
> | Expandir a 3-4 cabras si funciona | **Año 4+** | Considerar vaca si deseas más producción |
> ``` CURVA DE APRENDIZAJE
> 
> ```
> | Habilidad | ▲ |
> |---|---|
> | │                         ╭──────────── | │                    ╭────╯ |
> | │               ╭────╯ | │          ╭────╯ |
> | │     ╭────╯ | │ ────╯ |
> | │ | └─────────────────────────────────────────▶ Tiempo |
> | │        │        │        │        │ | Año 1   Año 2    Año 3    Año 4    Año 5 |
> | Empezar con    Reproducción   Considerar | cabras         primera vez    vaca |
> ```
> 
> ```

---

# 🐐 3.0 CARACTERÍSTICAS DE CABRAS LECHERAS

## 3.1 Por Qué Cabras

> [!info] 📖 **La Cabra como Animal Lechero**
> 
> Las cabras han sido llamadas "la vaca del pobre" — pero esto es injusto. Son animales extraordinarios perfectamente adaptados a producción de pequeña escala.
> 
> | Característica | Beneficio |
> |---|---|
> | **Tamaño pequeño** | 30-70 kg vs. 400-700 kg de una vaca |
> | **Eficiencia alimenticia** | Producen más leche por kg de alimento |
> | **Adaptabilidad** | Prosperan en condiciones difíciles |
> | **Ramoneo** | Comen arbustos, maleza, hojas de árboles |
> | **Inteligencia** | Aprenden rápido, reconocen rutinas |
> | **Sociabilidad** | Necesitan compañía (mínimo 2) |
> | **Longevidad productiva** | 8-12 años de producción |
---

## 3.2 Razas de Cabras Lecheras

> [!abstract]- 📊 **Principales Razas**
> 
> ### Razas Especializadas en Leche
> 
> | Raza | Origen |
> |---|---|
> | Producción (L/día) | Características |
> | **Saanen** | Suiza |
> | 3-4 | Blancas, altas productoras, sensibles al sol |
> | **Alpina** | Alpes |
> | 2.5-3.5 | Variados colores, rústicas, buenas productoras |
> | **Toggenburg** | Suiza |
> | 2-3 | Marrones con marcas blancas, dóciles |
> | **Nubia (Anglo-Nubian)** | Inglaterra/África |
> | 2-3 | Orejas largas, leche muy grasa (5%+) |
> | **LaMancha** | EE.UU. |
> | 2-3 | Sin orejas visibles, dóciles |
> | **Murciano-Granadina** | España |
> | 2-2.5 | Negras, adaptadas a climas secos |
> | **Sable** | Sudáfrica |
> | 2.5-3.5 | Coloridas, buenas productoras |
> ### Razas de Doble Propósito (Leche + Carne)
> 
> | Raza | Producción (L/día) | Notas |
> |---|---|---|
> | **Boer (cruzada)** | 1-2 | Principalmente carne, algo de leche |
> | **Criollas locales** | 0.5-1.5 | Adaptadas, rústicas, menor producción |
> | **Mestizas** | Variable | Según cruza |
> ``` PRODUCCIÓN POR RAZA
> 
> ```
> | Saanen     ████████████████████ 4 L | Alpina     ███████████████████  3.5 L |
> |---|---|
> | Nubia      ███████████████      3 L | LaMancha   ██████████████       2.8 L |
> | Toggenburg █████████████        2.5 L | Criolla    ████████             1.5 L |
> | Nota: Producciones promedio, hay mucha | variación individual |
> ```
> 
> ```

---

## 3.3 Selección de una Cabra Lechera

> [!abstract]- 📋 **Qué Buscar al Comprar**
> 
> ### Características Físicas Deseables
> 
> | Parte del cuerpo | Buscar | Evitar |
> |---|---|---|
> | **Ubre** | Bien adherida, dos pezones simétricos | Caída, pezones extra, asimétrica |
> | **Pezones** | Tamaño medio, apuntan abajo | Muy grandes, muy pequeños, hacia afuera |
> | **Cuerpo** | Triangular (ancha atrás) | Rectangular o estrecha |
> | **Patas** | Rectas, fuertes | Arqueadas, débiles |
> | **Pelaje** | Brillante, limpio | Opaco, con parásitos |
> | **Ojos** | Brillantes, alertas | Opacos, descarga |
> | **Nariz** | Limpia | Descarga, costras |
> | **Actitud** | Curiosa, activa | Letárgica, apartada del grupo |
> ### Historial a Preguntar
> 
> | Pregunta | Por qué importa |
> |---|---|
> | ¿Cuántos partos ha tenido? | Experiencia del animal |
> | ¿Producción en lactancia anterior? | Predicción de producción |
> | ¿Historia de mastitis? | Problema recurrente |
> | ¿Vacunas y desparasitantes? | Estado sanitario |
> | ¿Por qué la vende? | Detectar problemas ocultos |
> | ¿Puedo verla ordeñar? | Comportamiento real |
> ``` CONFORMACIÓN IDEAL DE CABRA LECHERA
> 
> ```
> | Vista lateral: | ┌──╮ | ╱    ╲ Cabeza alerta |
> |---|---|---|
> | │  ●   │ | ╰──────╯ | │   │ |
> | ╭────┴───┴────╮ | ╱               ╲ | ╱                 ╲ Cuerpo triangular |
> | │                   │ (más ancha atrás) | │     ╭─────────╮   │ | │     │         │   │ |
> | ╰─────┤  UBRE   ├───╯ | │  bien   │ | ┴   │ adherida│   ┴ Patas rectas |
> | │   ╰────┬────╯   │ y fuertes | │        │        │ | ───┴────────┴────────┴─── |
> ```
> 
> ```

---

## 3.4 Datos Reproductivos de Cabras

> [!abstract]- 📊 **Ciclo Reproductivo**
> 
> | Parámetro | Valor | Notas | **Pubertad** | 6-8 meses |
> |---|---|---|---|---|
> | No servir antes de 7-8 meses | **Peso mínimo para servicio** | 60-70% peso adulto | ~30-40 kg según raza | **Ciclo estral** |
> | 21 días (18-24) | Período entre celos | **Duración del celo** | 24-48 horas | Momento de montar/inseminar |
> | **Gestación** | 150 días (5 meses) | 145-157 días | **Crías por parto** | 1-3 |
> | Gemelos común, trillizos posible | **Estación de cría** | Otoño (climas templados) | En trópicos puede ser todo el año | **Lactancia** |
> | 8-10 meses | Después del parto | **Período seco** | 2 meses | Antes del siguiente parto |
> ``` CALENDARIO ANUAL TÍPICO (HEMISFERIO NORTE)
> 
> ```
> MES:    E  F  M  A  M  J  J  A  S  O  N  D
> | ──────────────────────────────────────────── | CELO:                           ████████████ |
> |---|---|
> | MONTA:                             ███ | GESTACIÓN:                          ├──────── |
> | PARTO:   ───────┤ | LACTANCIA: ████████████████████████ |
> | SECADO:                              ████ | Ejemplo: Monta en octubre → Parto en marzo |
> | → Lactancia marzo-diciembre | → Seca enero-febrero |
> ```
> 
> ```

---

## 3.5 Producción de Leche de Cabra

> [!abstract]- 📊 **Características de la Leche de Cabra**
> 
> | Parámetro | Cabra | Vaca (comparación) |
> |---|---|---|
> | **Grasa** | 3.5-4.5% | 3.5-4% |
> | **Proteína** | 3.2-3.5% | 3.2-3.4% |
> | **Lactosa** | 4.5% | 4.8% |
> | **Glóbulos de grasa** | Pequeños (más digestible) | Más grandes |
> | **Color** | Blanco (sin betacaroteno) | Amarillento |
> | **Sabor** | Más fuerte si mal manejada | Más suave |
> ### Factores que Afectan el Sabor
> 
> | Factor | Efecto en sabor | Manejo |
> |---|---|---|
> | **Macho cerca** | Sabor "caprino" fuerte | Separar macho de hembras |
> | **Alimentación** | Ciertos pastos dan sabor | Evitar crucíferas en exceso |
> | **Higiene de ordeño** | Contaminación = mal sabor | Limpiar ubre, equipos limpios |
> | **Enfriamiento lento** | Lipólisis = rancio | Enfriar rápido |
> | **Mastitis** | Salado, desagradable | Tratar infección |
> **Nota:** La leche de cabra bien manejada tiene sabor suave y agradable. El "sabor a cabra" fuerte indica mal manejo, no es inherente.

---

# 🐄 4.0 CARACTERÍSTICAS DE VACAS LECHERAS

## 4.1 Por Qué Vacas

> [!info]- 📖 **La Vaca como Animal Lechero**
> 
> Las vacas producen significativamente más leche que las cabras, pero requieren más recursos y experiencia.
> 
> | Característica | Implicación |
> |---|---|
> | **Alta producción** | 15-25+ litros/día |
> | **Gran tamaño** | 400-700 kg, requiere más espacio |
> | **Mayor consumo** | 15-25 kg materia seca/día |
> | **Inversión alta** | Compra, alimentación, instalaciones |
> | **Manejo más complejo** | Tamaño impone respeto |
> | **Un solo ternero** | Usualmente (gemelos raros) |
> | **Ciclo más largo** | Gestación 9 meses |
---

## 4.2 Razas de Vacas Lecheras

> [!abstract]- 📊 **Principales Razas**
> 
> ### Razas Especializadas en Leche
> 
> | Raza | Origen | Producción (L/día) |
> |---|---|---|
> | Características | **Holstein-Friesian** | Holanda |
> | 25-35 | Blanco y negro, máxima producción | **Jersey** |
> | Isla de Jersey | 15-20 | Pequeña, leche muy grasa (5%+) |
> | **Pardo Suizo** | Suiza | 20-25 |
> | Gris-marrón, robusta, longeva | **Guernsey** | Isla de Guernsey |
> | 15-20 | Dorada, leche amarilla rica | **Ayrshire** |
> | Escocia | 18-22 | Roja y blanca, rústica |
> ### Razas de Doble Propósito (Recomendadas para Pequeña Escala)
> 
> | Raza | Producción (L/día) | Ventajas |
> |---|---|---|
> | **Normanda** | 15-20 | Leche + carne, rústica |
> | **Montbéliarde** | 18-22 | Adaptable, buena fertilidad |
> | **Simmental** | 15-20 | Carne + leche, grande |
> | **Criolla local** | 5-12 | Adaptada, resistente, menor producción |
> | **Cruza con cebuíno** | 8-15 | Trópicos, resistencia al calor |
> ``` PRODUCCIÓN POR RAZA
> 
> ```
> Holstein    ██████████████████████████████████ 30 L
> | Pardo Suizo ████████████████████████           22 L | Jersey      ██████████████████                 18 L | Normanda    ████████████████                   16 L |
> |---|---|---|
> | Criolla     ██████████                         10 L | Nota: Más producción = más exigencia en | alimentación y manejo |
> ```
> 
> ```

---

## 4.3 Recomendación para Pequeña Escala

> [!success]- ⭐ **Razas Recomendadas para Autosuficiencia**
> 
> Para producción familiar, las razas de **alta producción industrial** (Holstein) suelen ser problemáticas:
> 
> Holstein (industrial)
> 
> | Razas doble propósito | Muy alta producción |
> |---|---|
> | Producción moderada suficiente | Muy alta exigencia nutricional |
> | Menos exigentes | Problemas de fertilidad |
> | Mejor fertilidad | Vida productiva corta |
> | Mayor longevidad | Sensibles a condiciones |
> | Más rústicas | **Mejor opción:** Jersey, Pardo Suizo, o raza local adaptada. |
> ### Por Qué Jersey para Pequeña Escala
> 
> | Ventaja | Detalle |
> |---|---|
> | **Tamaño menor** | 350-450 kg (más manejable) |
> | **Eficiencia** | Menos comida por litro de leche |
> | **Leche rica** | 5%+ grasa, ideal para queso/mantequilla |
> | **Dócil** | Temperamento tranquilo |
> | **Longevidad** | Muchos años productivos |
> | **Fertilidad** | Menos problemas reproductivos |
---

## 4.4 Datos Reproductivos de Vacas

> [!abstract]- 📊 **Ciclo Reproductivo**
> 
> | Parámetro | Valor | Notas |
> |---|---|---|
> | **Pubertad** | 10-14 meses | Según raza y nutrición |
> | **Peso mínimo para servicio** | 60% peso adulto | ~300-350 kg razas grandes |
> | **Ciclo estral** | 21 días (18-24) | — |
> | **Duración del celo** | 12-18 horas | Ventana corta |
> | **Gestación** | 280 días (9 meses) | 270-290 días |
> | **Crías por parto** | 1 | Gemelos 2-3% |
> | **Lactancia** | 10 meses | Objetivo comercial |
> | **Período seco** | 2 meses | 60 días antes del parto |
> | **Intervalo entre partos** | 12-13 meses | Objetivo ideal |
> ``` CALENDARIO ANUAL TÍPICO
> 
> ```
> AÑO 1:
> 
> | MES:    E  F  M  A  M  J  J  A  S  O  N  D | ──────────────────────────────────────────── | PARTO:  █ |
> |---|---|---|
> | LACTANCIA: ███████████████████████████████ | AÑO 2: | MES:    E  F  M  A  M  J  J  A  S  O  N  D |
> | ──────────────────────────────────────────── | LACTANCIA: █████████████████████████ | SECADO:                            ██████ |
> | GESTACIÓN: ───────────────────────────────█ | PARTO:                                    █ | Objetivo: Un parto cada 12-13 meses |
> ```
> 
> ```

---

## 4.5 Manejo del Ternero

> [!warning]- ⚠️ **Decisiones sobre el Ternero**
> 
> A diferencia de las cabras (donde los cabritos se destetan pronto), con las vacas hay varias opciones:
> 
> ### Opciones de Manejo
> 
> | Sistema | Descripción | Ventajas | Desventajas | **Separación total** |
> |---|---|---|---|---|
> | Ternero apartado al nacer, alimentado con biberón | Toda la leche disponible | Más trabajo, menos natural | **Amamantamiento restringido** | Ternero con madre parte del día |
> | Natural, menos trabajo | Menos leche para humanos | **Ordeño con ternero** | Ternero estimula bajada, se aparta, ordeñas | Bajada fácil |
> | Requiere manejo | **Sin ordeño (cría natural)** | Ternero toma toda la leche | Mínimo trabajo | No hay leche para humanos |
> **Para pequeña escala:** El sistema de "ordeño con ternero" es tradicional y práctico:
> 
> 1.  Ternero está con la madre durante la noche
> | 2.  Por la mañana, separas ternero | 3.  Ternero estimula bajada de leche, luego lo apartas | 4.  Ordeñas (el ternero ya estimuló la eyección) |
> |---|---|---|
> | 5.  Dejas al ternero tomar lo restante | 6.  Durante el día, ternero apartado o con madre según edad | 7.  Por la tarde, repites (o dejas ternero con madre) |
---

# 🐑 5.0 CARACTERÍSTICAS DE OVEJAS LECHERAS

## 5.1 Por Qué Ovejas

> [!info] 📖 **La Oveja como Animal Lechero**
> 
> Las ovejas lecheras son menos comunes que cabras o vacas, pero producen leche excepcional para queso.
> 
> | Característica | Valor |
> |---|---|
> | **Producción** | 1-3 litros/día |
> | **Duración lactancia** | 5-7 meses (más corta) |
> | **Riqueza de leche** | Muy alta (7-8% grasa, 5-6% proteína) |
> | **Uso principal** | Quesos premium (Roquefort, Pecorino, Manchego) |
> | **Manejo** | Similar a cabras, más gregarias |
> | **Terreno** | Pasturas, terreno difícil |
---

## 5.2 Razas de Ovejas Lecheras

> [!abstract]- 📊 **Principales Razas**
> 
> | Raza | Origen |
> |---|---|
> | Producción (L/lactancia) | Notas |
> | **Lacaune** | Francia |
> | 300-400 | Roquefort, alta producción |
> | **Awassi** | Medio Oriente |
> | 200-350 | Adaptada a climas secos |
> | **East Friesian** | Alemania |
> | 400-600 | Máxima producción, delicada |
> | **Manchega** | España |
> | 150-200 | Queso Manchego, rústica |
> | **Sarda** | Cerdeña |
> | 150-200 | Pecorino, adaptada |
> | **Assaf** | Israel |
> | 350-450 | Cruza Awassi × E. Friesian |
> | **Churra** | España |
> | 120-180 | Tradicional española |
> ### Rendimiento en Queso
> 
> Leche
> 
> | Rendimiento queso | Comparación | Oveja (10L) |
> |---|---|---|
> | ~2 kg queso | Excelente | Cabra (10L) |
> | ~1.2-1.5 kg queso | Bueno | Vaca (10L) |
> | ~1 kg queso | Estándar | La leche de oveja produce **el doble de queso** por litro que la de vaca. |
---

## 5.3 Datos Reproductivos de Ovejas

> [!abstract]- 📊 **Ciclo Reproductivo**
> 
> | Parámetro | Valor | Notas |
> |---|---|---|
> | **Pubertad** | 6-9 meses | — |
> | **Ciclo estral** | 17 días (14-19) | — |
> | **Duración del celo** | 24-36 horas | — |
> | **Gestación** | 150 días (5 meses) | 147-153 días |
> | **Crías por parto** | 1-3 | Gemelos común en razas lecheras |
> | **Estación de cría** | Otoño (días cortos) | Algunas razas todo el año |
> | **Lactancia** | 5-7 meses | Más corta que cabras |
> | **Período seco** | 2-3 meses | — |
> **Nota:** La lactancia más corta significa menos tiempo de ordeño por año, pero la riqueza de la leche compensa.

---

## 5.4 Comparación Rápida de las Tres Especies

> [!abstract]- 📊 **Tabla Comparativa Final**
> 
> | Aspecto | CABRA |
> |---|---|
> | VACA | OVEJA |
> | **Producción diaria** | 2-4 L |
> | 15-25 L | 1-3 L |
> | **Duración lactancia** | 8-10 meses |
> | 10 meses | 5-7 meses |
> | **Gestación** | 5 meses |
> | 9 meses | 5 meses |
> | **Crías/parto** | 1-3 |
> | 1 | 1-3 |
> | **Grasa en leche** | 3.5-4.5% |
> | 3.5-4% | 6-8% |
> | **Proteína en leche** | 3.2-3.5% |
> | 3.2-3.4% | 5-6% |
> | **Peso adulto** | 40-80 kg |
> | 400-700 kg | 50-90 kg |
> | **Espacio necesario** | Poco |
> | Mucho | Poco-medio |
> | **Para principiantes** | ⭐⭐⭐ Ideal |
> | ⭐ Difícil | ⭐⭐ Posible |
> | **Inversión inicial** | Baja |
> | Alta | Media |
> | **Queso (rendimiento)** | Medio |
> | Bajo | Alto |
> | **Mejor para** | Leche fresca, queso |
> | Volumen, crema | Queso premium |
> [!abstract] 🖼️ **Comparación de Animales Lecheros**
> 
> ![](Pasted%20image%2020260102171610.png)

---

# 🌾 6.0 ALIMENTACIÓN Y NUTRICIÓN

## 6.1 Principios Básicos de Nutrición

> [!info]- 📖 **Lo Que Necesitan los Animales Lecheros**
> 
> Un animal lechero tiene altas demandas nutricionales. La leche no "aparece mágicamente" — es producida a partir de lo que el animal come.
> 
> | Necesidad | Para qué | Fuente |
> |---|---|---|
> | **Energía** | Producir leche, mantener temperatura, moverse | Pastos, granos, heno |
> | **Proteína** | Producir proteína de la leche, músculos | Leguminosas, granos, concentrados |
> | **Fibra** | Digestión saludable (rumiantes) | Pastos, heno, rastrojo |
> | **Agua** | Componente principal de la leche (~87%) | Agua limpia abundante |
> | **Minerales** | Calcio para leche, fósforo, sal, etc. | Sales minerales, pastos variados |
> | **Vitaminas** | Funciones metabólicas | Sol (vit. D), pastos verdes |
> ``` BALANCE NUTRICIONAL
> 
> ```
> | ENTRADA                           SALIDA | ═══════                           ══════ |
> |---|---|
> | ┌─────────────────┐              ┌─────────────────┐ | │    ALIMENTO     │              │     LECHE       │ |
> | │                 │              │                 │ | │ • Energía       │              │ • Agua 87%      │ |
> | │ • Proteína      │    →→→       │ • Grasa 4%      │ | │ • Fibra         │   Animal     │ • Proteína 3%   │ |
> | │ • Minerales     │   convierte  │ • Lactosa 5%    │ | │ • Vitaminas     │              │ • Minerales 1%  │ |
> | │                 │              │                 │ | └─────────────────┘              └─────────────────┘ |
> | + | ┌─────────────────┐              ┌─────────────────┐ |
> | │      AGUA       │              │   MANTENIMIENTO │ | │   (abundante)   │              │   + GESTACIÓN   │ |
> | └─────────────────┘              │   + CRECIMIENTO │ | └─────────────────┘ |
> | Si la entrada es insuficiente → menos leche | o el animal usa sus reservas → pierde condición |
> ```
> 
> ```

---

## 6.2 Sistemas de Alimentación

> [!abstract]- 📊 **Tres Sistemas Básicos**
> 
> | Sistema | Descripción |
> |---|---|
> | Ventajas | Desventajas |
> | **Pastoreo puro** | Animal come solo pasto |
> | Mínimo costo, natural | Producción limitada, estacional |
> | **Pastoreo + suplemento** | Pasto más grano/concentrado |
> | Balance, buena producción | Requiere comprar insumos |
> | **Estabulación** | Todo alimento llevado al animal |
> | Control total, alta producción | Alto costo, más trabajo |
> ### Para Autosuficiencia: Pastoreo + Suplemento
> 
> ``` SISTEMA RECOMENDADO PARA PEQUEÑA ESCALA
> 
> ```
> | PASTOS/RAMONEO | (base, 60-80%) | │ |
> |---|---|---|
> | ▼ | ┌──────────────────────────────┐ | │         ANIMAL               │ |
> | │                              │ | │   Base: Pastura/ramoneo      │ | │   + Heno (cuando no hay      │ |
> | │     pasto fresco)            │ | │   + Grano/concentrado        │ | │     (según producción)       │ |
> | │   + Minerales (siempre)      │ | │   + Agua (a voluntad)        │ | │                              │ |
> | └──────────────────────────────┘ | │ | ▼ |
> | PRODUCCIÓN | (según genética | y alimentación) |
> ```
> 
> ```

---

## 6.3 Alimentación de Cabras

> [!abstract]- 📋 **Alimentación de Cabras Lecheras**
> 
> Las cabras son **ramoneadoras** naturales — prefieren hojas, arbustos y plantas variadas sobre pastos.
> 
> ### Alimentos Naturales (Preferidos)
> 
> | Tipo | Ejemplos | Notas |
> |---|---|---|
> | **Hojas de árboles** | Morera, sauce, álamo, frutales | Muy apetecidas |
> | **Arbustos** | Zarzas, rosales silvestres | Las espinas no las detienen |
> | **Malezas** | Ortigas, cardos, hierbas variadas | Aprovechan lo que otros no |
> | **Pastos** | Menos preferidos pero los comen | Si no hay otra opción |
> | **Heno** | Alfalfa, gramíneas | Invierno o sequía |
> ### Ración Diaria Típica (Cabra de 60 kg, 3 L leche)
> 
> | Alimento | Cantidad | Notas |
> |---|---|---|
> | **Pasto/ramoneo** | 4-6 horas acceso | Base de la dieta |
> | **Heno de buena calidad** | 1-2 kg | Si no hay pasto fresco |
> | **Grano/concentrado** | 0.5-1 kg | Según producción |
> | **Sal mineral** | Libre acceso | Específica para cabras |
> | **Agua limpia** | 4-8 litros | Siempre disponible |
> ``` REGLA DEL GRANO PARA CABRAS
> 
> ```
> Por cada litro de leche producido:
> 
> | Producción        Grano adicional | ══════════        ════════════════ | Primeros 2 L      → Cubierto por pasto |
> |---|---|---|
> | Cada L adicional  → + 300-400g grano | Ejemplo: | Cabra produciendo 4 L/día: |
> - 2 L base = pasto
> - 2 L extra × 350g = 700g grano/día
> ```
> 
> ```
> 
> ### Alimentos Tóxicos para Cabras
> 
> Planta
> 
> | Toxicidad | **Adelfa/Laurel rosa** | ⚠️ MORTAL |
> |---|---|---|
> | **Rododendro/Azalea** | ⚠️ MORTAL | **Tejo** |
> | ⚠️ MORTAL | **Cicuta** | ⚠️ MORTAL |
> | **Hiedra (en exceso)** | Tóxica | **Hojas de cerezo (marchitas)** |
> | Tóxicas | **Hojas de aguacate** | Tóxicas |
> | **Ruibarbo (hojas)** | Tóxico | > [!danger] **Regla:** Si no estás seguro de una planta, no la ofrezcas. |
---

## 6.4 Alimentación de Vacas

> [!abstract]- 📋 **Alimentación de Vacas Lecheras**
> 
> Las vacas son **pastoreadores** — prefieren pastos de buena calidad.
> 
> ### Consumo de Materia Seca
> 
> | Peso de la vaca | Consumo MS/día | Como % del peso |
> |---|---|---|
> | 400 kg | 10-14 kg | 2.5-3.5% |
> | 500 kg | 12-17 kg | 2.5-3.5% |
> | 600 kg | 15-20 kg | 2.5-3.5% |
> ### Ración Diaria Típica (Vaca de 500 kg, 15 L leche)
> 
> | Alimento | Cantidad | Notas |
> |---|---|---|
> | **Pasto fresco de calidad** | 40-60 kg | O equivalente en heno |
> | **Heno** | 8-12 kg | Si no hay pasto fresco |
> | **Concentrado/grano** | 4-6 kg | Según producción |
> | **Sal mineral** | 100-150 g/día | O libre acceso |
> | **Agua limpia** | 50-100 litros | ¡Mucha agua! |
> ``` REGLA DEL GRANO PARA VACAS
> 
> ```
> Por cada litro de leche producido:
> 
> | Producción        Grano adicional | ══════════        ════════════════ | Primeros 8-10 L   → Cubierto por buen pasto |
> |---|---|---|
> | Cada L adicional  → + 300-400g grano | Ejemplo: | Vaca produciendo 20 L/día: |
> - 10 L base = pasto
> - 10 L extra × 350g = 3.5 kg grano/día
> ```
> 
> ```
> 
> ### Calidad del Pasto Importa
> 
> | Calidad del pasto | Producción soportada sin grano |
> |---|---|
> | Excelente (joven, verde) | 12-15 L/día |
> | Bueno | 8-12 L/día |
> | Regular | 5-8 L/día |
> | Pobre (seco, maduro) | 3-5 L/día |
---

## 6.5 Alimentación de Ovejas

> [!abstract]- 📋 **Alimentación de Ovejas Lecheras**
> 
> Las ovejas son **pastoreadores** que prefieren pastos cortos y tiernos.
> 
> ### Ración Diaria Típica (Oveja de 70 kg, 2 L leche)
> 
> | Alimento | Cantidad | Notas |
> |---|---|---|
> | **Pasto de calidad** | 4-6 kg (fresco) | Base de la dieta |
> | **Heno** | 1.5-2.5 kg | Si no hay pasto |
> | **Concentrado** | 0.5-1 kg | Según producción |
> | **Sal mineral** | Libre acceso | Para ovejas |
> | **Agua limpia** | 4-8 litros | Siempre disponible |
> ### Necesidades Especiales de Ovejas
> 
> | Nutriente | Importancia | Fuente | **Cobre** |
> |---|---|---|---|
> | ⚠️ CUIDADO: tóxico en exceso | Usar minerales para OVINOS | **Selenio** | Deficiencia común |
> | Suplemento según zona | **Vitamina E** | Con selenio | Pastos verdes |
> > [!warning] **Importante:** Los minerales para vacas o cabras pueden tener demasiado cobre para ovejas. Usar SIEMPRE minerales formulados para ovinos.

---

## 6.6 El Agua: El Nutriente Olvidado

> [!warning]- ⚠️ **El Agua Es Crítica**
> 
> La leche es ~87% agua. Sin agua suficiente, la producción cae dramáticamente.
> 
> | Animal | Consumo de agua/día | En clima caliente |
> |---|---|---|
> | **Cabra** | 4-8 litros | Hasta 12 litros |
> | **Vaca** | 50-100 litros | Hasta 150 litros |
> | **Oveja** | 4-8 litros | Hasta 12 litros |
> ### Requisitos del Agua
> 
> | Requisito | Por qué | **Limpia** |
> |---|---|---|
> | Agua sucia = enfermedad | **Fresca** | No estancada |
> | **Disponible siempre** | No racionar | **Accesible** |
> | Que puedan llegar fácil | **Cantidad suficiente** | No competencia |
> ``` EFECTO DE LA DESHIDRATACIÓN
> 
> ```
> | Reducción de agua disponible: | 100% agua    ████████████████████ 100% producción | 90% agua     ████████████████     80% producción |
> |---|---|---|
> | 80% agua     ████████████         60% producción | 70% agua     ████████             40% producción | Pequeña restricción = Gran impacto |
> ```
> 
> ```

---

## 6.7 Minerales y Sales

> [!abstract]- 📋 **Suplementación Mineral**
> 
> Los animales lecheros tienen altas demandas de minerales, especialmente calcio.
> 
> ### Minerales Esenciales
> 
> | Mineral | Función | Síntomas de deficiencia | **Calcio** |
> |---|---|---|---|
> | Huesos, leche, contracciones | Fiebre de leche, debilidad | **Fósforo** | Con calcio, energía |
> | Bajo apetito, debilidad | **Sal (NaCl)** | Equilibrio hídrico | Pérdida de apetito, pelo opaco |
> | **Magnesio** | Músculos, nervios | Tetania, convulsiones | **Selenio** |
> | Antioxidante, músculos | Músculo blanco, debilidad | **Cobre** | Sangre, pelo, inmunidad |
> | Pelo decolorado, anemia | **Zinc** | Piel, reproducción | Piel gruesa, problemas de pezuña |
> ### Formas de Suplementar
> 
> | Método | Ventajas | Desventajas |
> |---|---|---|
> | **Bloque de sal mineral** | Fácil, autoservicio | Consumo variable |
> | **Mineral suelto (libre acceso)** | Mejor consumo | Puede desperdiciarse |
> | **Mezclado en concentrado** | Consumo controlado | Requiere preparar mezcla |
> | **Inyectable (selenio, etc.)** | Dosis exacta | Requiere saber inyectar |
> > [!warning] **Recordatorio:** Usar minerales específicos para cada especie. Los de vacas pueden ser tóxicos para ovejas (exceso de cobre).

---

## 6.8 Alimentación Estacional

> [!abstract]- 📋 **Adaptación a las Estaciones**
> 
> ``` CICLO ANUAL DE ALIMENTACIÓN (Clima Templado)
> 
> ```
> | PRIMAVERA              VERANO | ══════════             ══════ | ┌─────────────┐       ┌─────────────┐ |
> |---|---|---|
> | │ 🌱 Pasto    │       │ ☀️ Pasto    │ | │ abundante   │       │ puede secar │ | │             │       │             │ |
> | │ Poco grano  │       │ Más grano   │ | │ necesario   │       │ si sequía   │ | │             │       │             │ |
> | │ ¡Cuidado    │       │ Sombra y    │ | │ timpanismo! │       │ agua extra  │ | └─────────────┘       └─────────────┘ |
> | OTOÑO                  INVIERNO | ══════                 ════════ | ┌─────────────┐       ┌─────────────┐ |
> | │ 🍂 Pasto    │       │ ❄️ Sin      │ | │ disminuye   │       │ pasto       │ | │             │       │             │ |
> | │ Transición  │       │ Heno +      │ | │ a heno      │       │ concentrado │ | │             │       │             │ |
> | │ Preparar    │       │ Reservas    │ | │ reservas    │       │ críticas    │ | └─────────────┘       └─────────────┘ |
> ```
> 
> ```
> 
> ### Planificación de Reservas
> 
> Para invierno de 4 meses
> 
> | Cabra | Vaca | Oveja |
> |---|---|---|
> | **Heno necesario** | 200-300 kg | 1,500-2,000 kg |
> | 200-300 kg | **Grano/concentrado** | 60-120 kg |
> | 500-700 kg | 60-90 kg | **Regla:** Siempre tener 20% más de reservas de lo calculado. |
---

# 🏠 7.0 INSTALACIONES MÍNIMAS

## 7.1 Principios de las Instalaciones

> [!info] 📖 **Lo Mínimo Necesario**
> 
> Los animales lecheros necesitan protección básica, pero no instalaciones lujosas. Lo esencial:
> 
> | Necesidad | Propósito |
> |---|---|
> | **Refugio del clima** | Lluvia, viento, sol extremo |
> | **Área de descanso seca** | Evitar mastitis, problemas de pezuñas |
> | **Comederos** | Alimentación sin desperdicio |
> | **Bebederos** | Agua limpia accesible |
> | **Cercas** | Contener animales, proteger de predadores |
> | **Área de ordeño** | Limpia, cómoda para ordeñar |
---

## 7.2 Refugio/Cobertizo

> [!abstract]- 📋 **Diseño de Refugio Básico**
> 
> ### Dimensiones Mínimas
> 
> | Animal | Espacio techado mínimo | Espacio de ejercicio |
> |---|---|---|
> | **Cabra** | 1.5-2 m² por animal | 5-10 m² por animal |
> | **Vaca** | 6-10 m² por animal | 20-50 m² por animal |
> | **Oveja** | 1.5-2 m² por animal | 5-10 m² por animal |
> ### Características del Refugio
> 
> | Característica | Requisito | Por qué |
> |---|---|---|
> | **Techo** | Impermeable, con pendiente | Drenar lluvia |
> | **Piso** | Elevado o drenado | Evitar humedad |
> | **Ventilación** | Abierto al menos un lado | Evitar humedad, amoníaco |
> | **Orientación** | Espalda al viento dominante | Protección |
> | **Cama** | Paja, viruta, material absorbente | Confort, limpieza |
> ``` REFUGIO BÁSICO TRES LADOS
> 
> ```
> Vista superior:
> 
> | ┌─────────────────────────────────┐ | │                                 │ | │    PARED POSTERIOR              │ ← Contra viento |
> |---|---|---|
> | │    (sólida)                     │ | │                                 │ | ├─────────┐           ┌───────────┤ |
> | │         │           │           │ | │  PARED  │           │  PARED    │ | │  LATERAL│           │  LATERAL  │ |
> | │         │           │           │ | └─────────┘           └───────────┘ | ↓ |
> | ABIERTO | (orientado al sur | en hemisferio norte) |
> | Vista lateral: | ╱─────────────────────────╲ | ╱                           ╲  TECHO |
> | ╱                             ╲ (pendiente) | ╱                               ╲ | ┌────┴─────────────────────────────────┴────┐ |
> | │                                           │ | │            ÁREA TECHADA                   │ | │                                           │ |
> | │      (cama de paja en el piso)            │ | │                                           │ | └───────────────────────────────────────────┘ |
> | │                             │ | PARED                          ABIERTO | POSTERIOR                       (entrada) |
> ```
> 
> ```
> 
> ### Materiales Posibles
> 
> | Material | Ventajas | Desventajas |
> |---|---|---|
> | **Madera** | Fácil de trabajar, aislante | Puede pudrirse |
> | **Lámina metálica** | Durable, económica | Caliente en verano, ruidosa |
> | **Adobe/barro** | Económico, aislante | Requiere mantenimiento |
> | **Piedra** | Muy durable | Costoso, lento de construir |
> | **Pacas de paja** | Muy aislante, económico | Temporal, puede humedecerse |
---

## 7.3 Cercas

> [!abstract]- 📋 **Sistemas de Cercado**
> 
> ### Requisitos por Especie
> 
> | Animal | Altura mínima |
> |---|---|
> | Tipo recomendado | Notas |
> | **Cabra** | 1.2-1.5 m |
> | Malla, eléctrico, paneles | ⚠️ Son escapistas |
> | **Vaca** | 1.0-1.2 m |
> | Alambre, eléctrico, madera | Menos problemáticas |
> | **Oveja** | 1.0 m |
> | Malla, eléctrico | Necesitan malla abajo |
> ### Tipos de Cercas
> 
> | Tipo | Costo | Durabilidad |
> |---|---|---|
> | Efectividad | **Malla de alambre** | Medio |
> | Alta | Excelente | **Alambre de púas** |
> | Bajo | Alta | Buena (no para cabras) |
> | **Eléctrico** | Bajo-medio | Media |
> | Excelente (si funciona) | **Paneles de madera** | Alto |
> | Alta | Excelente | **Seto vivo** |
> | Muy bajo | Muy alta | Variable (toma años) |
> ``` CERCA DE MALLA PARA CABRAS
> 
> ```
> | ▲ | │ 1.5 m |
> |---|---|
> | │         ┌────────────────────────┐ | │         │ ════════════════════   │ ← Alambre arriba |
> | │         │ ████████████████████   │ | │         │ ████████████████████   │ |
> | │         │ ████ MALLA █████████   │ | │         │ ████████████████████   │ |
> | │         │ ████████████████████   │ | ▼         │ ════════════════════   │ ← Alambre abajo |
> | ─ ─ ─ ─ ─┴────────────────────────┴─ ─ ─ ─ | SUELO |
> | Postes cada 2-3 metros | Malla enterrada 15 cm (evita cavar) |
> ```
> 
> ```
> 
> ### Cerca Eléctrica (Económica y Efectiva)
> 
> | Componente | Función | **Energizador** |
> |---|---|---|
> | Genera pulsos eléctricos | **Alambre conductor** | Transmite electricidad |
> | **Aisladores** | Evitan cortocircuito en postes | **Varilla de tierra** |
> | Completa el circuito | **Postes** | Sostienen el alambre |
> > [!warning] **Entrenamiento:** Los animales deben aprender a respetar la cerca eléctrica. Una vez que reciben un shock, la respetan.

---

## 7.4 Comederos y Bebederos

> [!abstract]- 📋 **Diseño de Comederos**
> 
> ### Tipos de Comederos
> 
> | Tipo | Mejor para | Ventajas |
> |---|---|---|
> | **Pesebre en pared** | Heno, concentrado | Poco desperdicio |
> | **Comedero de canaleta** | Grano, concentrado | Fácil de limpiar |
> | **Red de heno** | Heno | Mínimo desperdicio |
> | **Rueda/aro de heno** | Pacas redondas | Autoservicio |
> ### Dimensiones
> 
> | Animal | Espacio de comedero/animal | Altura del comedero |
> |---|---|---|
> | **Cabra** | 35-45 cm | 50-60 cm del suelo |
> | **Vaca** | 60-75 cm | 60-80 cm del suelo |
> | **Oveja** | 35-45 cm | 30-40 cm del suelo |
> ``` COMEDERO TIPO PESEBRE PARA CABRAS
> 
> ```
> | Vista frontal: | ┌───────────────────────┐ |
> |---|---|
> | │    BARRA ANTI-        │ ← Evita que entren | │    TREPADO            │   al comedero |
> | ├───────────────────────┤ | │                       │ |
> | │     ████████████      │ ← Heno o alimento | │     ████████████      │ |
> | │                       │ | └───────────────────────┘ |
> | ↑ | 50-60 cm del suelo |
> | Vista lateral: | ┌─────┐ |
> | │     │ ← Barra | ┌────┴─────┴────┐ |
> | ╱                 ╲ | ╱    COMEDERO       ╲ |
> | │                     │ | └──────────┬──────────┘ |
> | │ | SOPORTE |
> ```
> 
> ```
> 
> ### Bebederos
> 
> | Tipo | Ventajas | Desventajas |
> |---|---|---|
> | **Cubeta/balde** | Simple, económico | Se voltea, se ensucia |
> | **Pileta de concreto** | Durable | Costoso, fijo |
> | **Bebedero automático** | Agua siempre fresca | Requiere presión de agua |
> | **Barril con flotador** | Económico, buena capacidad | Requiere instalación |
> > [!warning] **Limpieza:** Lavar bebederos al menos cada 2-3 días. Agua sucia = enfermedad.

---

## 7.5 Área de Ordeño

> [!abstract]- 📋 **Espacio para Ordeñar**
> 
> Un área dedicada al ordeño mejora la higiene y facilita la rutina.
> 
> ### Características Esenciales
> 
> | Característica | Por qué |
> |---|---|
> | **Piso limpiable** | Higiene |
> | **Techo** | Protección de lluvia |
> | **Iluminación** | Ver bien la ubre |
> | **Agua cerca** | Lavar manos, equipos, ubre |
> | **Comedero para distracción** | Animal tranquilo |
> | **Sujeción segura** | Animal no se mueve |
> ### Plataforma de Ordeño para Cabras/Ovejas
> 
> ``` PLATAFORMA DE ORDEÑO (CABRAS/OVEJAS)
> 
> ```
> | Vista lateral: | ┌─────────────────────────────┐ | │    COMEDERO/DISTRACCIÓN     │ |
> |---|---|---|
> | └─────────────────────────────┘ | │ | ┌─────┴─────┐ |
> | │ CEPO DE   │ ← Sujeta cabeza | │ CABEZA    │ | └───────────┘ |
> | ┌─────────────────────────────────────┐ | │                                     │ | │          PLATAFORMA                 │ |
> | │          (animal parado)            │ ← 40-50 cm alto | │                                     │ | └─────────────────────────────────────┘ |
> | │                                     │ | │              PATAS                  │ | │                                     │ |
> | ───────────────────────────────────────── | SUELO | La altura permite ordeñar sin agacharse |
> | Vista superior: | ┌─────────────────────────────────────┐ | │                                     │ |
> | │           PLATAFORMA                │ | │         120 cm × 50 cm              │ | │                                     │ |
> | │    ┌───┐                            │ | │    │ C │ ← Cepo de cabeza           │ | └────┴───┴────────────────────────────┘ |
> | │ | ↓ | COMEDERO |
> ```
> 
> ```
> 
> ### Área de Ordeño para Vacas
> 
> | Para vacas, no se usa plataforma. Opciones: | Sistema |
> |---|---|
> | Descripción | **Atada en pesebre** |
> | Vaca atada en su lugar habitual | **Corral de ordeño** |
> | Área específica con sujeción | **Móvil/campo** |
> | Ordeñar donde esté (tradicional) | El mínimo: un lugar limpio donde la vaca esté tranquila y sujeta. |
---

## 7.6 Resumen de Instalaciones por Especie

> [!abstract] 📊 **Lista de Verificación de Instalaciones**
> 
> ### Para 2-3 Cabras
> 
> | Elemento | Especificación | Prioridad |
> |---|---|---|
> | Refugio techado | 4-6 m² | Esencial |
> | Área de ejercicio | 30-50 m² | Esencial |
> | Cerca (perimetral) | 1.2-1.5 m altura | Esencial |
> | Comedero | 1-1.5 m longitud | Esencial |
> | Bebedero | 20-40 litros | Esencial |
> | Plataforma de ordeño | 1 | Muy útil |
> | Almacén de alimento | Seco, protegido | Esencial |
> ### Para 1 Vaca
> 
> | Elemento | Especificación | Prioridad |
> |---|---|---|
> | Refugio techado | 8-12 m² | Esencial |
> | Pastura/ejercicio | 2,000-5,000 m² | Esencial |
> | Cerca (perimetral) | 1.0-1.2 m altura | Esencial |
> | Comedero/pesebre | 1 m longitud | Esencial |
> | Bebedero | 80-150 litros | Esencial |
> | Área de ordeño | Limpia, con sujeción | Esencial |
> | Almacén de heno | Grande (2+ toneladas) | Esencial |
---

# ✋ 8.0 TÉCNICA DE ORDEÑO

## 8.1 Principios del Ordeño

> [!info]- 📖 **La Fisiología de la Bajada de Leche**
> 
> La leche no "sale sola". El animal debe **soltar** la leche a través de un reflejo hormonal.
> 
> | Etapa | Qué ocurre | Tiempo |
> |---|---|---|
> | **Estímulo** | Tocar ubre, lavar, presencia del ordeñador | — |
> | **Señal al cerebro** | Nervios envían mensaje | Segundos |
> | **Liberación de oxitocina** | Hormona liberada en sangre | 30-60 seg |
> | **Contracción de células** | Células empujan leche hacia pezón | — |
> | **Bajada de leche** | Leche disponible para extraer | 5-7 minutos |
> | **Fin del reflejo** | Oxitocina disminuye | ~7 minutos |
> ``` REFLEJO DE BAJADA DE LECHE
> 
> ```
> | ESTÍMULO              CEREBRO              UBRE | ┌─────────┐          ┌─────────┐          ┌─────────┐ |
> |---|---|
> | │ Tocar   │  ─────▶  │ Libera  │  ─────▶  │ Células │ | │ ubre,   │  nervios │oxitocina│ sangre   │contraen │ |
> | │ lavar   │          │         │          │         │ | └─────────┘          └─────────┘          └─────────┘ |
> | │ | ▼ |
> | ┌─────────┐ | │  LECHE  │ |
> | │ BAJA AL │ | │  PEZÓN  │ |
> | └─────────┘ | ¡IMPORTANTE! |
> | El reflejo dura solo ~7 minutos | Ordeñar eficientemente dentro de ese tiempo |
> ```
> 
> ```
> 
> ### Implicaciones Prácticas
> 
> | Factor | Efecto | Recomendación |
> |---|---|---|
> | **Estrés** | Inhibe oxitocina | Ambiente tranquilo |
> | **Dolor** | Inhibe oxitocina | Ordeño suave |
> | **Rutina** | Favorece reflejo | Misma hora, mismo orden |
> | **Presencia de cría** | Estimula fuertemente | Usar si hay problemas de bajada |
> | **Tiempo prolongado** | Reflejo termina | Ordeñar eficientemente |
---

## 8.2 Higiene Pre-Ordeño

> [!abstract]- 📋 **Preparación para el Ordeño**
> 
> ### Preparación del Ordeñador
> 
> | Paso | Acción | 1 |
> |---|---|---|
> | Usar ropa limpia | 2 | Atar cabello si es largo |
> | 3 | Lavar manos con agua y jabón | 4 |
> | Secar con toalla limpia | 5 | No tocar nada sucio antes de ordeñar |
> ### Preparación del Animal
> 
> | Paso | Acción | Por qué |
> |---|---|---|
> | 1 | Cepillar flancos y ubre (en seco) | Remover suciedad suelta |
> | 2 | Lavar ubre con agua tibia | Limpiar, estimular bajada |
> | 3 | Secar ubre con toalla limpia | Evitar agua en leche |
> | 4 | **Descartar primeros chorros** | Contienen más bacterias |
> | 5 | Inspeccionar leche descartada | Detectar mastitis |
> ``` SECUENCIA DE LIMPIEZA DE UBRE
> 
> ```
> | 1. CEPILLADO            2. LAVADO              3. SECADO | (en seco)               (agua tibia)           (toalla) |
> |---|---|
> | ╭───────╮             ╭───────╮              ╭───────╮ | ╱ ▓▓▓▓▓▓▓ ╲  ────▶    ╱ ░░░░░░░ ╲   ────▶   ╱ ═══════ ╲ |
> | │ ▓▓▓▓▓▓▓▓▓ │         │ ░░💧░░░░░ │         │ ═════════ │ | │ ▓ UBRE ▓▓ │         │ ░░💧░░░░░ │         │ ═ SECA ══ │ |
> | ╲ ▓▓▓▓▓▓▓ ╱           ╲ ░░░░░░░ ╱           ╲ ═══════ ╱ | ╰───┬───╯             ╰───┬───╯             ╰───┬───╯ |
> | │                     │                     │ | Remover              Limpiar               Secar |
> | suciedad             y estimular           bien | 2. DESCARTAR PRIMEROS CHORROS |
> | ⬇️ ⬇️ ⬇️  (2-3 chorros de cada pezón) | Observar: ¿Color normal? ¿Grumos? ¿Sangre? |
> ```
> 
> ```
> 
> ### Inspección de Primeros Chorros
> 
> | Observación | Significado | Acción |
> |---|---|---|
> | Leche blanca, fluida | Normal | Continuar ordeño |
> | Grumos, coágulos | Mastitis | No mezclar, tratar |
> | Color amarillento | Posible infección | Separar, evaluar |
> | Sangre | Lesión o mastitis | Separar, evaluar |
> | Aguada, clara | Final de lactancia o problema | Evaluar |
---

## 8.3 Técnica de Ordeño Manual

> [!abstract]- 📋 **Cómo Ordeñar Correctamente**
> 
> ### Posición del Ordeñador
> 
> | Animal | Posición |
> |---|---|
> | **Cabra en plataforma** | Sentado en banco al lado |
> | **Cabra en suelo** | Agachado o sentado bajo |
> | **Vaca** | Sentado en banco, lado derecho tradicional |
> | **Oveja** | Similar a cabra |
> ### Técnica de Agarre y Extracción
> 
> ``` TÉCNICA DE ORDEÑO MANUAL
> 
> ```
> PASO 1: AGARRAR
> 
> | Mano envuelve base del pezón | Índice y pulgar cierran arriba | (atrapan leche en el pezón) |
> |---|---|---|
> | ┌─── Base del pezón | │ | ▼ |
> | ╭───╮ | │ ░░░ │ ← Pulgar + índice | │ ░░░ │    cierran primero |
> | │ ░░░ │ | │ ░░░ │ ← Luego medio | │ ░░░ │ |
> | │ ░░░ │ ← Luego anular | │ ░░░ │ | ╰─┬─╯ ← Finalmente meñique |
> | │ | ▼ | LECHE |
> | SALE | PASO 2: CERRAR DESDE ARRIBA | 1. Índice + pulgar (cierran arriba) |
> | 2. Dedo medio cierra | 3. Anular cierra | 4. Meñique cierra |
> | = Ondulación de arriba a abajo | = Leche expulsada por la punta | PASO 3: LIBERAR Y REPETIR |
> | Abrir mano completamente | Permitir que pezón se llene de nuevo | Repetir |
> ```
> 
> ```
> 
> ### Errores Comunes
> 
> | Error | Problema | Corrección |
> |---|---|---|
> | **Tirar del pezón** | Dolor, lesión | Solo apretar, no tirar |
> | **No cerrar arriba primero** | Leche sube en vez de bajar | Cerrar índice+pulgar primero |
> | **Apretar ubre en vez de pezón** | Inefectivo, puede dañar | Solo apretar pezón |
> | **Ordeño muy lento** | Reflejo termina | Practicar para ser eficiente |
> | **Dejar leche residual** | Mastitis, baja producción | Ordeñar completamente |
> | **Uñas largas** | Lesionan pezón | Mantener uñas cortas |
> ### Secuencia de Ordeño
> 
> | Paso | Acción | Tiempo aproximado | 1 |
> |---|---|---|---|
> | Preparar animal (lavar, secar) | 2-3 minutos | 2 | Descartar primeros chorros |
> | 30 segundos | 3 | Ordeñar primer par de pezones | 3-5 minutos |
> | 4 | Ordeñar segundo par (si 4 pezones) | 3-5 minutos | 5 |
> | Verificar que esté vacío | 1 minuto | 6 | Post-sellado (si se usa) |
> | 30 segundos | 7 | Liberar animal | — |
> [!abstract] 🖼️ **Técnica de Ordeño Manual**
> 
> ![](Pasted%20image%2020260102171813.png)

---

## 8.4 Post-Ordeño

> [!abstract]- 📋 **Cuidados Después del Ordeño**
> 
> ### Sellado de Pezones
> 
> Después del ordeño, el esfínter del pezón queda abierto por ~30 minutos. Esto permite entrada de bacterias.
> 
> | Opción | Descripción |
> |---|---|
> | **Sellador comercial** | Yodo u otro desinfectante en recipiente de inmersión |
> | **Solución casera** | Yodo diluido (0.5-1%) |
> | **Mantener parada** | Animal de pie 30 min (no acostarse en suciedad) |
> | **Alimentar después** | Mientras come, no se acuesta |
> ``` SELLADO DE PEZONES (DIP)
> 
> ```
> | PEZÓN | │ | ▼ |
> |---|---|---|
> | ╭─────╮ | │     │ | │     │ |
> | │     │ | ╰──┬──╯ | │ |
> | ┌─────┴─────┐ | │░░░░░░░░░░░│ | │░ SELLADOR░│ ← Sumergir pezón |
> | │░░░░░░░░░░░│    en solución | └───────────┘ | Dejar secar, no enjuagar |
> ```
> 
> ```
> 
> ### Manejo de la Leche
> 
> | Paso | Acción | Por qué |
> |---|---|---|
> | 1 | Colar inmediatamente | Remover pelos, suciedad |
> | 2 | Enfriar rápido | Detener crecimiento bacteriano |
> | 3 | Almacenar refrigerada | Preservar calidad |
> | 4 | Usar o procesar pronto | Máxima frescura |
> > [!warning] **Enfriamiento crítico:** La leche debe pasar de 37°C a <10°C lo más rápido posible. Cada hora a temperatura ambiente duplica las bacterias.

---

## 8.5 Frecuencia y Horarios de Ordeño

> [!abstract]- 📋 **Cuándo y Cuántas Veces Ordeñar**
> 
> ### Frecuencia Estándar
> 
> | Animal | Frecuencia ideal | Mínimo aceptable | **Cabra alta producción** | 2 veces/día |
> |---|---|---|---|---|
> | 1 vez/día (baja producción) | **Cabra baja producción** | 1-2 veces/día | 1 vez/día | **Vaca** |
> | 2 veces/día | 1 vez (con ternero) | **Oveja** | 2 veces/día | 1 vez/día (común) |
> ### Horarios Recomendados
> 
> | Sistema | Horarios | Intervalo |
> |---|---|---|
> | **2 ordeños estricto** | 6:00 AM / 6:00 PM | 12 horas |
> | **2 ordeños flexible** | 5:00-7:00 AM / 5:00-7:00 PM | 10-14 horas |
> | **1 ordeño** | 6:00-7:00 AM | 24 horas |
> ``` EFECTO DEL INTERVALO DE ORDEÑO
> 
> ```
> | 12 HORAS / 12 HORAS (ideal) | ├─────────────┼─────────────┤ |
> |---|---|
> | 6 AM         6 PM          6 AM | Ordeño       Ordeño        Ordeño |
> | │            │             │ | 50%          50%           50% |
> | leche        leche         leche | 8 HORAS / 16 HORAS (desigual) |
> | ├────────┼────────────────────┤ | 6 AM     2 PM               6 AM |
> | Ordeño   Ordeño             Ordeño | │        │                  │ |
> | 35%      65%                35% | leche    leche              leche |
> | Intervalos desiguales = producción desigual | Mayor riesgo de mastitis con intervalos largos |
> ```
> 
> ```
> 
> ### La Importancia de la Rutina
> 
> Factor
> 
> | Efecto de cambiar | **Horario** |
> |---|---|
> | Estrés, menor producción | **Persona que ordeña** |
> | Puede afectar bajada | **Lugar** |
> | Puede afectar bajada | **Orden de animales** |
> | Estrés si se altera | **Regla:** Los animales son criaturas de rutina. Mantener consistencia. |
---

## 8.6 Equipos de Ordeño

> [!abstract]- 📋 **Equipos Necesarios**
> 
> ### Equipo Básico Manual
> 
> | Elemento | Especificación | Uso |
> |---|---|---|
> | **Balde de ordeño** | Acero inoxidable, 5-15 L | Recibir leche |
> | **Colador** | Malla fina o tela quesera | Filtrar leche |
> | **Toallas** | Tela, individuales por animal | Lavar/secar ubre |
> | **Recipiente con agua tibia** | Para lavar ubre | Preparación |
> | **Sellador (opcional)** | Solución yodada | Post-ordeño |
> | **Banco/taburete** | Para sentarse | Comodidad |
> | **Recipientes de almacenamiento** | Vidrio o acero, con tapa | Guardar leche |
> ``` EQUIPO BÁSICO DE ORDEÑO
> 
> ```
> | ┌─────────────────────────────────────────┐ | │                                         │ | │   🪣 BALDE         🧴 SELLADOR         │ |
> |---|---|---|
> | │   (acero inox.)    (yodo diluido)      │ | │                                         │ | │   🧽 TOALLAS       💧 AGUA TIBIA       │ |
> | │   (limpias)        (para lavar)        │ | │                                         │ | │   🪑 BANCO         🥛 COLADOR          │ |
> | │   (para sentar)    (malla fina)        │ | │                                         │ | │   🫙 FRASCOS                           │ |
> | │   (almacenamiento)                     │ | │                                         │ | └─────────────────────────────────────────┘ |
> ```
> 
> ```
> 
> ### Limpieza de Equipos
> 
> | Paso | Acción |
> |---|---|
> | 1 | Enjuagar con agua tibia inmediatamente |
> | 2 | Lavar con agua caliente y detergente |
> | 3 | Cepillar todas las superficies |
> | 4 | Enjuagar con agua limpia |
> | 5 | Sanitizar (agua hirviendo o solución) |
> | 6 | Escurrir boca abajo |
> | 7 | Almacenar en lugar limpio, seco |
> > [!warning] **Nunca:** Dejar equipos sin lavar. La leche seca es muy difícil de limpiar y alberga bacterias.

---

## 8.7 Tabla de Tiempos de Ordeño

> [!abstract] ⏱️ **Tiempos Esperados**
> 
> Animal
> 
> | Preparación | Ordeño | Post-ordeño |
> |---|---|---|
> | Total | **Cabra (experiencia)** | 2 min |
> | 5-8 min | 2 min | 10-12 min |
> | **Cabra (principiante)** | 5 min | 15-20 min |
> | 2 min | 22-27 min | **Vaca (experiencia)** |
> | 3 min | 10-15 min | 3 min |
> | 16-21 min | **Vaca (principiante)** | 5 min |
> | 25-35 min | 3 min | 33-43 min |
> | **Oveja** | 2 min | 5-8 min |
> | 2 min | 9-12 min | **Nota:** Los tiempos mejoran dramáticamente con práctica. |
---

# 🏥 9.0 SALUD Y BIENESTAR

## 9.1 Principios de Salud Animal

> [!info]- 📖 **Prevención sobre Tratamiento**
> 
> En el manejo de animales lecheros, la **prevención** es infinitamente más importante que el tratamiento. Un animal enfermo produce menos leche, cuesta dinero en veterinario, y puede morir.
> 
> | Enfoque | Costo | Efectividad |
> |---|---|---|
> | **Prevención** | Bajo, continuo | Muy alta |
> | **Detección temprana** | Bajo-medio | Alta |
> | **Tratamiento tardío** | Alto | Variable, a veces falla |
> ``` PIRÁMIDE DE SALUD ANIMAL
> 
> ```
>                ╱╲
> | ╱  ╲ | ╱ ❌ ╲ |
> |---|---|
> | ╱MUERTE╲ | ╱────────╲ |
> | ╱   ⚠️     ╲ | ╱ TRATAMIENTO╲ |
> | ╱──────────────╲ | ╱    🔍          ╲ |
> | ╱ DETECCIÓN TEMPRANA╲ | ╱────────────────────╲ |
> | ╱       ✅              ╲ | ╱     PREVENCIÓN          ╲ |
> | ╱ (nutrición, higiene,      ╲ | ╱   vacunas, manejo)          ╲ |
> | ╱────────────────────────────────╲ | La base ancha = donde invertir más esfuerzo |
> ```
> 
> ```

---

## 9.2 Observación Diaria: Tu Herramienta Principal

> [!abstract]- 📋 **Qué Observar Cada Día**
> 
> El productor atento detecta problemas **antes** de que sean graves.
> 
> ### Lista de Observación Diaria
> 
> | Aspecto | Normal | Anormal (actuar) |
> |---|---|---|
> | **Actitud** | Alerta, curiosa, activa | Apartada, deprimida, quieta |
> | **Apetito** | Come con ganas | Rechaza alimento, come poco |
> | **Rumia** | Rumiando regularmente | No rumia (emergencia en rumiantes) |
> | **Ojos** | Brillantes, limpios | Opacos, descarga, hinchados |
> | **Nariz** | Húmeda, limpia | Descarga, costras, seca |
> | **Respiración** | Tranquila, sin ruido | Rápida, ruidosa, tos |
> | **Postura** | Parada normal, camina bien | Cojea, encorvada, no se levanta |
> | **Pelaje/lana** | Brillante, liso | Opaco, erizado, caída |
> | **Estiércol** | Consistencia normal | Diarrea, muy duro, sangre |
> | **Orina** | Color normal, fluye bien | Oscura, sangre, difícil |
> | **Ubre** | Simétrica, suave | Hinchada, dura, caliente, roja |
> | **Leche** | Blanca, fluida | Grumos, sangre, aguada |
> ``` ANIMAL SANO vs. ANIMAL ENFERMO
> 
> ```
> | SANO                           ENFERMO | ════                           ═══════ | 😊 Activa, curiosa             😔 Apartada, quieta |
> |---|---|---|
> | 🍽️ Come con apetito            🍽️ No come o come poco | 🔄 Rumia regularmente          🔄 No rumia (¡urgente!) | 👁️ Ojos brillantes             👁️ Ojos opacos, descarga |
> | 🦵 Camina normal               🦵 Cojea, no se levanta | 🌡️ Temperatura normal          🌡️ Fiebre o hipotermia | (38-39.5°C)                    (>40°C o <37°C) |
> ```
> 
> ```

---

## 9.3 Problemas de Salud Más Comunes

### 9.3.1 Mastitis

> [!danger]- ⚠️ **Mastitis: El Enemigo Principal**
> 
> La **mastitis** (infección de la ubre) es el problema más común y costoso en animales lecheros.
> 
> | Tipo | Signos | Gravedad |
> |---|---|---|
> | **Subclínica** | Sin signos visibles, solo baja producción | Oculta, dañina |
> | **Clínica leve** | Grumos en leche, ubre ligeramente hinchada | Tratar pronto |
> | **Clínica severa** | Ubre muy hinchada, roja, caliente, fiebre | Urgente |
> | **Gangrenosa** | Ubre azul/negra, fría | Emergencia vital |
> | **Prevención:** | Medida | Cómo |
> | Higiene de ordeño | Lavar ubre, manos limpias | Ordeño completo |
> | No dejar leche residual | Sellado post-ordeño | Desinfectante en pezones |
> | Cama limpia y seca | Cambiar frecuentemente | Ordeñar enfermas al final |
> | No contaminar otras | Descartar primeros chorros | Inspeccionar leche |
> | **Detección:** | Método | Cómo funciona |
> | **Observación de primeros chorros** | Grumos, color anormal | **Palpación de ubre** |
> | Dureza, calor, dolor | **Prueba de California (CMT)** | Reactivo espesa si hay células |
> | **Producción reducida** | Cuarto afectado produce menos | **Tratamiento básico (consultar veterinario):** |
> | Acción | Descripción | Ordeñar frecuentemente |
> | Vaciar cuarto afectado 4-6x/día | Antibiótico intramamario | Según veterinario |
> | Antiinflamatorio | Reduce dolor e hinchazón | Separar leche |
> | No mezclar con leche sana | No consumir leche | Durante tratamiento + período de retiro |
---

### 9.3.2 Parásitos

> [!abstract]- 📋 **Parásitos Internos y Externos**
> 
> #### Parásitos Internos (Gusanos)
> 
> | Tipo | Ubicación |
> |---|---|
> | Signos | **Gusanos gastrointestinales** |
> | Estómago, intestinos | Diarrea, pérdida peso, anemia |
> | **Gusanos pulmonares** | Pulmones |
> | Tos, respiración difícil | **Fasciola (duela)** |
> | Hígado | Debilidad, edema bajo mandíbula |
> | **Tenias** | Intestinos |
> | Segmentos en heces | **Prevención y control:** |
> | Medida | Descripción |
> | Rotación de pastos | No pastar mismo lugar seguido |
> | Desparasitación estratégica | Antes de lluvias, después de partos |
> | Análisis de heces | Verificar carga parasitaria |
> | Nutrición adecuada | Animales fuertes resisten mejor |
> | No sobrepastoreo | Menos contacto con larvas |
> #### Parásitos Externos
> 
> | Parásito | Signos | Control |
> |---|---|---|
> | **Garrapatas** | Visibles, anemia si muchas | Baños, pour-on, rotación |
> | **Piojos** | Rascado, pelo maltratado | Baños, polvo insecticida |
> | **Moscas** | Irritación, lesiones | Trampas, higiene, repelentes |
> | **Ácaros de sarna** | Costras, pérdida de pelo | Tratamiento veterinario |
---

### 9.3.3 Problemas Metabólicos

> [!abstract]- 📋 **Trastornos Metabólicos**
> 
> #### Fiebre de Leche (Hipocalcemia)
> 
> | Aspecto | Detalle | **Cuándo** |
> |---|---|---|
> | Alrededor del parto (24-72 horas) | **Causa** | Calcio sanguíneo bajo |
> | **Signos** | Debilidad, no se levanta, temblores, muerte | **Tratamiento** |
> | Calcio IV o subcutáneo (URGENTE) | **Prevención** | Dieta baja calcio preparto, magnesio |
> #### Cetosis (Acetonemia)
> 
> | Aspecto | Detalle | **Cuándo** |
> |---|---|---|
> | Inicio de lactancia (2-8 semanas postparto) | **Causa** | Déficit energético severo |
> | **Signos** | Baja apetito, baja producción, aliento dulce | **Tratamiento** |
> | Glucosa, propilenglicol | **Prevención** | Nutrición adecuada preparto y postparto |
> #### Timpanismo (Empaste)
> 
> | Aspecto | Detalle | **Cuándo** |
> |---|---|---|
> | Después de comer leguminosas tiernas (alfalfa, trébol) | **Causa** | Gas atrapado en rumen |
> | **Signos** | Abdomen izquierdo muy hinchado, dificultad respirar | **Tratamiento** |
> | Aceite, trocar (punción), movimiento | **Prevención** | Heno antes de pastura, no pastura mojada |
---

### 9.3.4 Problemas de Pezuñas

> [!abstract] 📋 **Cuidado de Pezuñas**
> 
> | Las pezuñas crecen continuamente y necesitan mantenimiento. | Problema | Causa |
> |---|---|---|
> | Signos | Prevención | **Sobrecrecimiento** |
> | Falta de desgaste | Pezuñas largas, curvas | Recorte regular |
> | **Podredumbre** | Humedad, bacterias | Olor fétido, cojera |
> | Mantener seco, zinc | **Absceso** | Herida infectada |
> | Cojera severa, calor | Limpieza, drenaje | **Laminitis** |
> | Exceso grano, toxinas | Cojera, postura anormal | Dieta balanceada |
> | **Recorte de pezuñas:** | Frecuencia | Animal |
> | Cada 2-3 meses | Cabras | Cada 4-6 meses |
> | Vacas (según desgaste) | Cada 2-3 meses | Ovejas |
---

## 9.4 Programa Sanitario Básico

> [!abstract]- 📋 **Calendario Sanitario Anual**
> 
> | Acción | Frecuencia | Cuándo |
> |---|---|---|
> | **Observación diaria** | Diario | Cada ordeño |
> | **Desparasitación** | 2-4 veces/año | Según zona y análisis |
> | **Vacunas** | Anual o según programa | Antes de partos |
> | **Recorte de pezuñas** | Cada 2-3 meses | Regular |
> | **Vitaminas (ADE)** | 2-3 veces/año | Cambio estación |
> | **Revisión dental (vacas)** | Anual | Antes de invierno |
> | **Examen de ubre** | Mensual | Palpación profunda |
> | **Pesaje** | Trimestral | Monitorear condición |
> ### Vacunas Comunes (Consultar Veterinario Local)
> 
> | Enfermedad | Importancia | Comentario |
> |---|---|---|
> | **Clostridiosis** | ⚠️ Alta | Enterotoxemia, tétanos, etc. |
> | **Brucelosis** | ⚠️ Alta | Zoonosis, abortos |
> | **Carbunco** | Variable | Según zona |
> | **Rabia** | Variable | Si hay riesgo en zona |
> | **Fiebre aftosa** | Obligatoria en muchos países | Según regulación |
> > [!warning] **Importante:** Consultar con veterinario local sobre vacunas obligatorias y recomendadas en tu zona.

---

## 9.5 Cuándo Llamar al Veterinario

> [!danger]- ⚠️ **Situaciones que Requieren Veterinario**
> 
> | Situación | Urgencia | Animal no se levanta | 🔴 EMERGENCIA |
> |---|---|---|---|
> | Parto difícil (>2 horas esfuerzo) | 🔴 EMERGENCIA | Abdomen muy hinchado (timpanismo) | 🔴 EMERGENCIA |
> | Fiebre alta (>40°C) | 🔴 URGENTE | No come hace 24+ horas | 🔴 URGENTE |
> | Mastitis severa (ubre roja, fiebre) | 🔴 URGENTE | Diarrea con sangre | 🔴 URGENTE |
> | Cojera severa | 🟡 Pronto | Tos persistente | 🟡 Pronto |
> | Pérdida de peso inexplicable | 🟡 Programar | Problemas de fertilidad | 🟡 Programar |
> ``` REGLA DE ORO
> 
> ```
> | ╔═══════════════════════════════════════╗ | ║                                       ║ |
> |---|---|
> | ║   Si no sabes qué hacer:              ║ | ║                                       ║ |
> | ║   → LLAMA AL VETERINARIO              ║ | ║                                       ║ |
> | ║   Es mejor llamar "por nada"          ║ | ║   que perder un animal                ║ |
> | ║                                       ║ | ╚═══════════════════════════════════════╝ |
> ```
> 
> ```

---

## 9.6 Botiquín Básico

> [!abstract] 📋 **Suministros de Emergencia**
> 
> | Elemento | Uso |
> |---|---|
> | **Termómetro rectal** | Tomar temperatura |
> | **Jeringas (varios tamaños)** | Administrar medicamentos |
> | **Agujas (varios calibres)** | Con jeringas |
> | **Yodo (solución)** | Desinfectar heridas, ombligos |
> | **Spray para heridas** | Cubrir heridas |
> | **Calcio (botella)** | Fiebre de leche |
> | **Antiinflamatorio** | Según veterinario |
> | **Antibiótico intramamario** | Mastitis (con prescripción) |
> | **Desparasitante** | Según veterinario |
> | **Electrolitos orales** | Diarrea |
> | **Aceite mineral** | Timpanismo leve |
> | **Guantes largos** | Partos, exámenes |
> | **Vendas, gasa** | Heridas |
> | **Tijeras, navaja** | Varios usos |
> | **Linterna** | Emergencias nocturnas |
> > [!warning] **Nota:** Muchos medicamentos requieren prescripción veterinaria. Establece relación con veterinario ANTES de necesitarlo.

---

# 🔄 10.0 REPRODUCCIÓN Y CICLO PRODUCTIVO

## 10.1 Entendiendo el Ciclo Reproductivo

> [!info]- 📖 **Sin Cría No Hay Leche**
> 
> Los animales lecheros solo producen leche después de parir. Esto significa que debes manejar la reproducción.
> 
> ``` CICLO DE PRODUCCIÓN
> 
> ```
> | ┌────────────────────────────────────────────────────┐ | │                                                    │ | │    MONTA/      GESTACIÓN        PARTO      LACTANCIA |
> |---|---|---|
> | │    INSEMINACIÓN                   │ | │       │                           │            │ | │       │      ┌─────────┐          │            │ |
> | │       └─────▶│ 5-9 meses├─────────┴────────────┘ | │              │ (según   │ | │              │ especie) │ |
> | │              └─────────┘ | │                                      │ | │    ◄──────────────────────────────────┘ |
> | │           (ciclo se repite) | │                                                    │ | └────────────────────────────────────────────────────┘ |
> | Para tener leche continua: | → Preñar durante lactancia | → O tener varios animales en diferentes etapas |
> ```
> 
> ```

---

## 10.2 Detección del Celo (Estro)

> [!abstract]- 📋 **Signos de Celo**
> 
> El **celo** es el período en que la hembra acepta al macho y puede quedar preñada.
> 
> | Signo | Cabra | Vaca |
> |---|---|---|
> | Oveja | **Duración del celo** | 24-48 horas |
> | 12-18 horas | 24-36 horas | **Ciclo (días entre celos)** |
> | 21 días | 21 días | 17 días |
> | **Inquietud** | ✅ | ✅ |
> | ✅ | **Monta a otras** | ✅ |
> | ✅ | ✅ | **Se deja montar** |
> | ✅ | ✅ | ✅ |
> | **Vocalización** | ✅ Balido frecuente | Mugido |
> | Variable | **Descarga vulvar** | Clara, mucosa |
> | Clara, mucosa | Menos evidente | **Vulva hinchada** |
> | ✅ | ✅ | ✅ |
> | **Menos apetito** | A veces | A veces |
> | A veces | **Cola levantada** | ✅ |
> | ✅ | ✅ | **Busca al macho** |
> | ✅ | ✅ | ✅ |
> ``` MOMENTO ÓPTIMO PARA MONTA/INSEMINACIÓN
> 
> ```
> | INICIO         MITAD           FIN | DEL CELO       DEL CELO        DEL CELO |
> |---|---|
> | ├──────────────┼───────────────┤ | │              │               │ |
> | │   ████████████████████████   │ | │   █ PERÍODO FÉRTIL █████████ │ |
> | │   ████████████████████████   │ | │              │               │ |
> | └──────────────┴───────────────┘ | ▲ |
> | │ | MEJOR MOMENTO |
> | (mitad a final del celo) | Regla práctica: |
> | "Celo en la mañana → servir en la tarde" | "Celo en la tarde → servir la mañana siguiente" |
> ```
> 
> ```

---

## 10.3 Opciones de Reproducción

> [!abstract]- 📋 **¿Cómo Preñar a tus Animales?**
> 
> | Método | Ventajas | Desventajas |
> |---|---|---|
> | **Macho propio** | Siempre disponible, natural | Costo mantenerlo, endogamia |
> | **Macho prestado/alquilado** | Sin costo de mantenimiento | Disponibilidad, transporte |
> | **Servicio en otra granja** | Acceso a buenos machos | Transporte de hembra |
> | **Inseminación artificial** | Acceso a genética superior | Requiere técnico, detectar celo |
> ### Consideraciones para Pequeña Escala
> 
> | Situación | Recomendación | 1-3 cabras |
> |---|---|---|
> | Buscar macho prestado o servicio | 4+ cabras | Considerar macho propio |
> | 1 vaca | Inseminación artificial o servicio | 2+ vacas |
> | Toro propio puede valer la pena | > [!warning] **Sobre mantener machos:** | > |
> > -   Los machos cabríos huelen MUY fuerte (afecta sabor de leche si están cerca)
> > -   Los toros son PELIGROSOS
> > -   Los carneros pueden ser agresivos
> > -   Requieren instalaciones separadas

---

## 10.4 Gestación

> [!abstract]- 📋 **Cuidados Durante la Gestación**
> 
> | Período | Duración | Cuidados especiales | **Gestación temprana** | Primer tercio |
> |---|---|---|---|---|
> | Nutrición normal, evitar estrés | **Gestación media** | Segundo tercio | Nutrición normal, monitorear condición | **Gestación tardía** |
> | Último tercio | Aumentar nutrición, preparar para parto | **Pre-parto** | Últimas 2-3 semanas | Dieta especial, área de parto |
> ### Preparación para el Parto
> 
> | Semanas antes | Acción | 6-8 semanas |
> |---|---|---|
> | Secar (dejar de ordeñar) | 4 semanas | Vacunas de refuerzo (clostridiosis) |
> | 2-3 semanas | Reducir grano, aumentar fibra | 2 semanas |
> | Preparar área de parto (limpia, seca) | 1 semana | Observar signos de parto inminente |
> ### Signos de Parto Inminente
> 
> | Signo | Tiempo antes del parto |
> |---|---|
> | Ubre se llena ("encalostrar") | 1-4 semanas |
> | Ligamentos pélvicos se relajan | 24-48 horas |
> | Vulva hinchada, relajada | 24-48 horas |
> | Descarga mucosa | 24 horas |
> | Inquietud, se aparta | 12-24 horas |
> | Contracciones visibles | Horas |
> | Bolsa de aguas visible | Parto en curso |
---

## 10.5 El Parto

> [!abstract]- 📋 **Parto Normal**
> 
> ### Etapas del Parto
> 
> | Etapa | Descripción | Duración normal |
> |---|---|---|
> | **Preparación** | Contracciones leves, inquietud | 2-6 horas |
> | **Dilatación** | Bolsa de aguas aparece | 30 min - 2 horas |
> | **Expulsión de cría** | Cría sale | 15-60 minutos |
> | **Expulsión de placenta** | Placenta sale | 1-8 horas |
> ### Presentación Normal
> 
> ``` POSICIÓN NORMAL DEL FETO
> 
> ```
> ┌─────────────────────────────────────┐
> | │                                     │ | │    Patas delanteras primero         │ | │    con cabeza encima                │ |
> |---|---|---|
> | │                                     │ | │         ╭──────╮                    │ | │        ╱ CABEZA ╲                   │ |
> | │       │    ◠◡   │                   │ | │        ╲  ╭──╮ ╱                    │ | │         ╰─┤  ├─╯                    │ |
> | │           │  │                      │ | │      ┌────┴──┴────┐                 │ | │      │   PATAS    │                 │ |
> | │      │ DELANTERAS │                 │ | │      └────────────┘                 │ | │            ↓                        │ |
> | │      (salen primero)                │ | │                                     │ | └─────────────────────────────────────┘ |
> ```
> 
> ```
> 
> ### Cuándo Intervenir
> 
> | Situación | Acción |
> |---|---|
> | Bolsa visible >30 min sin progreso | Revisar posición |
> | Solo una pata visible | Buscar la otra, corregir |
> | Cabeza sin patas | Empujar, buscar patas |
> | Cola primero (de nalgas) | Puede necesitar ayuda |
> | 2+ horas de esfuerzo sin cría | LLAMAR VETERINARIO |
> | Cría atrapada en cadera | Tirar suavemente, girar |
> > [!danger] **¡EMERGENCIA!** Si después de 2 horas de esfuerzo activo no hay progreso, LLAMA AL VETERINARIO. Un parto prolongado puede matar a la madre y la cría.

---

## 10.6 Cuidado del Recién Nacido

> [!abstract]- 📋 **Primeras Horas de Vida**
> 
> | Tiempo | Acción | Por qué |
> |---|---|---|
> | **Inmediato** | Verificar que respira | Si no, limpiar nariz, frotar |
> | **Inmediato** | Dejar que madre lo lama | Estimula, vincula |
> | **15-30 min** | Desinfectar ombligo (yodo) | Previene infecciones |
> | **1-2 horas** | Verificar que mame calostro | CRÍTICO para supervivencia |
> | **6 horas** | Segundo mamado de calostro | Reforzar inmunidad |
> | **24 horas** | Verificar que orina y defeca | Función normal |
> ### El Calostro: No Negociable
> 
> | Aspecto | Importancia | **Qué es** |
> |---|---|---|
> | Primera leche, rica en anticuerpos | **Cuándo** | Primeras 24 horas (mejor primeras 6) |
> | **Por qué** | Sin él, cría no tiene inmunidad | **Cantidad** |
> | 10% del peso corporal en 24 horas | **Si la madre no tiene** | Buscar calostro de otra hembra o congelado |
> > [!warning] **Sin calostro = muerte probable.** La cría nace sin anticuerpos. El calostro se los da. Después de 24 horas, el intestino ya no puede absorberlos.

---

## 10.7 Manejo de la Cría y Ordeño

> [!abstract]- 📋 **Opciones de Manejo**
> 
> ### Opción 1: Cría con la Madre (Natural)
> 
> | Ventaja | Desventaja |
> |---|---|
> | Mínimo trabajo | Menos leche para humanos |
> | Natural | Destete más difícil |
> | Cría fuerte | — |
> ### Opción 2: Separación y Biberón
> 
> | Ventaja | Desventaja | Toda la leche |
> |---|---|---|
> | Mucho trabajo (4-6 tomas/día) | Control total | Cría más vulnerable |
> ### Opción 3: Sistema Mixto (Recomendado para Pequeña Escala)
> 
> ``` SISTEMA MIXTO
> 
> ```
> | NOCHE              MAÑANA              DÍA | ┌─────────┐       ┌─────────┐        ┌─────────┐ | │ Cría    │       │ Separar │        │ Cría    │ |
> |---|---|---|
> | │ con     │  →→→  │ cría    │  →→→   │ separada│ | │ madre   │       │ Ordeñar │        │ o con   │ | │         │       │         │        │ madre   │ |
> | └─────────┘       └─────────┘        └─────────┘ | │ | ▼ |
> | LECHE PARA | HUMANOS | Variaciones: |
> - Primeras 2-4 semanas: cría siempre con madre
> - Luego: separar de noche, ordeñar mañana
> - O: separar de día, dejar juntas de noche
> ```
> 
> ```
> 
> ### Destete
> 
> | Especie | Edad mínima destete | Peso mínimo |
> |---|---|---|
> | **Cabrito** | 8-12 semanas | 2.5-3x peso nacimiento |
> | **Ternero** | 8-12 semanas (intensivo) o 6-8 meses (natural) | — |
> | **Cordero** | 8-12 semanas | 2.5-3x peso nacimiento |
---

## 10.8 El Secado (Fin de Lactancia)

> [!abstract]- 📋 **Cómo Secar Correctamente**
> 
> El "secado" es el proceso de dejar de ordeñar para que la ubre descanse antes del próximo parto.
> 
> | Paso | Acción | 1 |
> |---|---|---|
> | Reducir concentrado 2 semanas antes | 2 | Reducir frecuencia de ordeño (de 2x a 1x) |
> | 3 | Ordeño final completo | 4 |
> | Aplicar sellador de pezones (si hay) | 5 | NO ordeñar aunque se llene |
> | 6 | Reducir alimento y agua ligeramente | 7 |
> | Vigilar ubre (no debe inflamarse) | 8 | Después de 1 semana, ubre regresa a normal |
> ``` PROCESO DE SECADO
> 
> ```
> Semana -2     Semana -1      Día 0        Semana +1
> 
> | PRODUCCIÓN    REDUCIR        ÚLTIMO       NO | NORMAL        FRECUENCIA     ORDEÑO       ORDEÑAR | █████████     ███████        █████ |
> |---|---|---|
> | █████████     ███████        █████        Vigilar | █████████     ███████        Sellador     No tocar | Reducir alimentación progresivamente |
> ```
> 
> ```
> 
> > [!warning] **Después del último ordeño:** La ubre se llenará y estará tensa. Esto es normal. NO ordeñes aunque te dé lástima. La presión interna detiene la producción.

---

# 🔧 11.0 SOLUCIÓN DE PROBLEMAS

## 11.1 Problemas de Producción

> [!abstract] 📋 **Baja Producción de Leche**
> 
> | Problema | Causa probable | Solución |
> |---|---|---|
> | Producción baja desde el inicio | Genética, primera lactancia | Paciencia; mejora con lactancias |
> | Producción cayó de repente | Cambio alimentación, estrés, enfermedad | Revisar dieta, revisar salud |
> | Producción baja gradualmente | Normal hacia fin de lactancia | Planificar secado y nueva cría |
> | Una teta produce menos | Mastitis subclínica | Prueba CMT, posible tratamiento |
> | Leche "no baja" | Estrés, falta de estímulo | Rutina, tranquilidad, cría estimula |
---

## 11.2 Problemas de Comportamiento

> [!abstract] 📋 **Comportamiento Durante Ordeño**
> 
> | Problema | Causa | Solución |
> |---|---|---|
> | Patea durante ordeño | Dolor, miedo, mala experiencia | Paciencia, suavidad, distracción con comida |
> | No se queda quieta | Falta de entrenamiento | Sujetar bien, rutina consistente |
> | Se niega a subir a plataforma | No está acostumbrada | Entrenamiento gradual con premios |
> | Retiene leche | Estrés, ausencia de cría | Tranquilidad, traer cría si necesario |
> | Agresiva | Dolor, dominancia | Identificar causa, manejo firme pero gentil |
---

## 11.3 Problemas de Alimentación

> [!abstract] 📋 **Problemas Nutricionales**
> 
> | Problema | Signos | Solución |
> |---|---|---|
> | Pérdida de condición corporal | Costillas y huesos visibles | Aumentar alimento, desparasitar |
> | Sobrepeso | Grasa excesiva, fertilidad reducida | Reducir concentrado, más ejercicio |
> | Diarrea | Heces líquidas | Revisar alimentación, parásitos, infección |
> | Pelo opaco | Falta brillo, se cae | Minerales, desparasitar, revisar nutrición |
> | Pica (come cosas raras) | Minerales faltantes | Suplementar minerales |
---

## 11.4 Problemas Reproductivos

> [!abstract] 📋 **Problemas de Fertilidad**
> 
> | Problema | Causa posible | Acción |
> |---|---|---|
> | No muestra celo | Preñada, quistes, nutrición pobre | Verificar preñez, revisar condición |
> | Celo pero no preña | Momento incorrecto, macho infértil | Verificar momento, cambiar macho |
> | Aborta | Infección, trauma, nutrición | Veterinario, investigar causa |
> | Retención de placenta | Deficiencia minerales, infección | Veterinario (no tirar) |
> | Parto difícil repetido | Macho muy grande, hembra pequeña | Cambiar macho, esperar más madurez |
---

# 📊 12.0 TABLAS DE REFERENCIA RÁPIDA

## 12.1 Tabla Maestra: Parámetros por Especie

> [!abstract] 📊 **Comparación Rápida**
> 
> | Parámetro | CABRA |
> |---|---|
> | VACA | OVEJA |
> | **Peso adulto** | 40-80 kg |
> | 400-700 kg | 50-90 kg |
> | **Producción diaria** | 2-4 L |
> | 15-25 L | 1-3 L |
> | **Lactancia** | 8-10 meses |
> | 10 meses | 5-7 meses |
> | **Gestación** | 150 días |
> | 280 días | 150 días |
> | **Ciclo estral** | 21 días |
> | 21 días | 17 días |
> | **Duración celo** | 24-48 h |
> | 12-18 h | 24-36 h |
> | **Crías/parto** | 1-3 |
> | 1 | 1-3 |
> | **Consumo MS/día** | 2-4 kg |
> | 12-20 kg | 2-4 kg |
> | **Consumo agua/día** | 4-8 L |
> | 50-100 L | 4-8 L |
> | **Temp. corporal** | 38.5-40°C |
> | 38-39.5°C | 38.5-40°C |
---

## 12.2 Calendario Anual

> [!abstract]- 📊 **Calendario de Manejo (Ejemplo)**
> 
> ``` MES: E F M A M J J A S O N D ════════════════════════════════════════════════════════
> 
> PARTOS (si monta en otoño): ███████ E-F-M
> 
> LACTANCIA: ████████████████████████████████████████ E─────────────────────────────────N
> 
> MONTA/SERVICIO: ████████ S-O-N
> 
> SECADO: ████ N-D
> 
> DESPARASITACIÓN: █ █ █ █ E A J O
> 
> VACUNAS: █████ █████ preparto preparto
> 
> RECORTE PEZUÑAS: █ █ █ █ E A J O ```

---

## 12.3 Tabla de Alimentación

> [!abstract] 📊 **Raciones Aproximadas**
> 
> | Animal | Pasto/Ramoneo | Heno | Concentrado | Mineral |
> |---|---|---|---|---|
> | Agua | **Cabra (3L)** | 4-6 h | 1-2 kg | 0.5-1 kg |
> | Libre | 4-8 L | **Vaca (15L)** | 8+ h | 8-12 kg |
> | 4-6 kg | 100g | 50-100 L | **Oveja (2L)** | 4-6 h |
> | 1.5-2 kg | 0.5-0.8 kg | Libre | 4-8 L | **Nota:** Ajustar según condición corporal y producción real. |
---

## 12.4 Tabla de Temperaturas Normales

> [!abstract] 🌡️ **Temperaturas Corporales**
> 
> | Animal | Normal |
> |---|---|
> | Fiebre | Hipotermia |
> | **Cabra** | 38.5-40°C |
> | \>40.5°C | <38°C |
> | **Vaca** | 38-39.5°C |
> | \>39.5°C | <37.5°C |
> | **Oveja** | 38.5-40°C |
> | \>40.5°C | <38°C |
> | **Cría recién nacida** | 38.5-39.5°C |
> | \>40°C | <38°C (urgente) |
---

# ✅ 13.0 CHECKLISTS

## 13.1 Checklist Diario

> [!abstract] ☑️ **Lista de Verificación Diaria**
> 
> | ✓ | Tarea | Mañana | Tarde | ☐ |
> |---|---|---|---|---|
> | Observar actitud de todos los animales | ✓ | ✓ | ☐ | Verificar agua (limpia, suficiente) |
> | ✓ | ✓ | ☐ | Alimentar (pasto, heno, grano) | ✓ |
> | ✓ | ☐ | Ordeñar (preparar, ordeñar, limpiar) | ✓ | ✓ |
> | ☐ | Inspeccionar primeros chorros | ✓ | ✓ | ☐ |
> | Post-sellado de pezones | ✓ | ✓ | ☐ | Limpiar equipos de ordeño |
> | ✓ | ✓ | ☐ | Revisar cercas (si hay salida) | ✓ |
> | — | ☐ | Verificar refugio (cama seca) | — | ✓ |
---

## 13.2 Checklist Semanal

> [!abstract] ☑️ **Lista de Verificación Semanal**
> 
> | ✓ | Tarea |
> |---|---|
> | ☐ | Limpiar a fondo comederos y bebederos |
> | ☐ | Cambiar cama si es necesario |
> | ☐ | Revisar pezuñas (necesitan recorte?) |
> | ☐ | Revisar condición corporal (muy flaca? muy gorda?) |
> | ☐ | Verificar inventario de alimento |
> | ☐ | Revisar cercas completas |
> | ☐ | Pesar producción de leche (registro) |
---

## 13.3 Checklist Mensual

> [!abstract] ☑️ **Lista de Verificación Mensual**
> 
> | ✓ | Tarea |
> |---|---|
> | ☐ | Palpación profunda de ubres (detectar masas) |
> | ☐ | Prueba de mastitis (CMT) si disponible |
> | ☐ | Recorte de pezuñas si necesario |
> | ☐ | Verificar programa de desparasitación |
> | ☐ | Revisar registros de producción |
> | ☐ | Planificar para próximo mes |
> | ☐ | Verificar stock de medicamentos/suministros |
---

## 13.4 Checklist Pre-Parto

> [!abstract] ☑️ **Lista de Verificación para Parto**
> 
> | ✓ | Semanas antes | Tarea |
> |---|---|---|
> | ☐ | 6-8 | Secar el animal |
> | ☐ | 4 | Vacunas de refuerzo |
> | ☐ | 2-3 | Preparar área de parto |
> | ☐ | 2 | Reducir grano, aumentar fibra |
> | ☐ | 1 | Verificar botiquín de parto |
> | ☐ | 1 | Tener número de veterinario a mano |
> | ☐ | Día | Observar signos de parto |
> | ☐ | Parto | Asistir solo si necesario |
> | ☐ | Post | Calostro en primeras 6 horas |
> | ☐ | Post | Desinfectar ombligo |
---

# 📖 14.0 GLOSARIO

> [!abstract] 📖 **Términos Clave**
> 
> | Término | Definición |
> |---|---|
> | **Calostro** | Primera leche después del parto, rica en anticuerpos |
> | **Celo (estro)** | Período en que la hembra acepta al macho |
> | **Destete** | Separar cría de la madre, dejar de mamar |
> | **Lactancia** | Período de producción de leche |
> | **Mastitis** | Infección de la ubre |
> | **Ordeño** | Extracción manual o mecánica de leche |
> | **Oxitocina** | Hormona que causa la bajada de leche |
> | **Período seco** | Tiempo sin ordeñar antes del parto |
> | **Ramoneo** | Comer hojas, arbustos (característico de cabras) |
> | **Rumiante** | Animal que regurgita y remastica (vaca, cabra, oveja) |
> | **Secado** | Proceso de cesar la producción de leche |
> | **Servicio** | Monta o inseminación |
> | **Timpanismo** | Acumulación de gas en el rumen (emergencia) |
---

# 🔗 15.0 CONEXIONES Y REFERENCIAS

## 15.1 Documentos Relacionados

> [!abstract] 📚 **Conexiones Internas**
> 
> | Documento | Relación | [[PC-6.7]] |
> |---|---|---|
> | Protocolo maestro de lácteos | [[NTA-6.7.0k]] | Leches de cabra y oveja (pendiente) |
> | [[NTA-6.7.0g]] | Leches de camélidos andinos | [[NTA-6.7.0h]] |
> | Leches de équidos y kumis | [[PC-6.7-T3]] | Higiene y sanitización |
> | [[NTA-6.7.0i]] | Iniciación de cultivos | [[NPE-6.7.3]] |
> | Producción de queso fresco | [[NPE-6.7.5]] | Mantequilla |
---

## 15.2 Diagrama: El Sistema Completo

> [!abstract]- 📊 **Sistema Integrado de Producción Lechera**
> 
> ```
> ╔═══════════════════════════════════════════════════════════════════╗
> ║ SISTEMA INTEGRADO DE PRODUCCIÓN LECHERA ║
> ╚═══════════════════════════════════════════════════════════════════╝
> ```
> | │ | ▼ |
> |---|---|
> | ┌──────────────────────────────────────────────────┐ | │                                                  │ |
> | │              ANIMAL LECHERO                      │ | │                                                  │ |
> | │   ┌──────────┐      ┌──────────┐                │ | │   │ NUTRICIÓN│ ──▶  │PRODUCCIÓN│                │ |
> | │   └──────────┘      └─────┬────┘                │ | │                           │                      │ |
> | │   ┌──────────┐            │                      │ | │   │  SALUD   │            │                      │ |
> | │   └──────────┘            │                      │ | │                           │                      │ |
> | │   ┌──────────┐            │                      │ | │   │REPRODUCC.│ ◀──────────┘                      │ |
> | │   └──────────┘   (ciclo continúa)               │ | │                                                  │ |
> | └──────────────────────┬───────────────────────────┘ | │ |
> | ┌─────────────┴─────────────┐ | │                           │ |
> | ▼                           ▼ | LECHE                      ESTIÉRCOL |
> | │                           │ | ┌────────┴────────┐                  │ |
> | │        │        │                  │ | ▼        ▼        ▼                  ▼ |
> ```
> 
> YOGUR QUESO MANTEQUILLA COMPOST │ │ ▼ │ SUERO ──▶ CERDOS │ │ ◄────────────────────────────┘ FERTILIZA PASTOS ```
> 
> [!abstract] 🖼️ **El Ciclo Completo de Producción Lechera**
> 
> ![](Pasted%20image%2020260102172329.png)

---

# 📋 16.0 CIERRE Y VERIFICACIÓN

## 16.1 Resumen Ejecutivo

> [!success] ✅ **Resumen de NTA-6.7.0j**
> 
> Esta nota cubre los fundamentos mínimos para producción de leche a pequeña escala:
> 
> | Sección | Contenido clave | 1-2 |
> |---|---|---|
> | Fundamentos y selección de especie | 3-5 | Características de cabras, vacas y ovejas |
> | 6 | Alimentación y nutrición | 7 |
> | Instalaciones mínimas | 8 | Técnica de ordeño |
> | 9 | Salud y bienestar | 10 |
> | Reproducción y ciclo productivo | 11 | Solución de problemas |
> **Mensaje central:** La producción de leche para autoconsumo es posible y gratificante, pero requiere compromiso serio, conocimiento básico, y respeto por los animales. Comenzar con cabras es la mejor opción para principiantes.

---

## 16.2 Los 10 Mandamientos del Productor Lechero Pequeño

> [!abstract]- 🎯 **Principios Fundamentales**
> 
> ```
> ╔════════════════════════════════════════════════════════════╗
> ║ 10 MANDAMIENTOS DEL PRODUCTOR LECHERO ║
> ╠════════════════════════════════════════════════════════════╣
> ║ ║
> ║ 1. COMPROMISO PRIMERO ║
> ║ → 365 días al año, sin excusas ║
> ║ ║
> ║ 2. EMPEZAR PEQUEÑO ║
> ║ → 2 cabras antes que 1 vaca ║
> ║ ║
> ║ 3. OBSERVAR SIEMPRE ║
> ║ → Los ojos del amo engordan al ganado ║
> ║ ║
> ║ 4. PREVENIR MEJOR QUE CURAR ║
> ║ → Higiene, nutrición, vacunas ║
> ║ ║
> ║ 5. RUTINA ES REINA ║
> ║ → Misma hora, mismo orden, misma forma ║
> ║ ║
> ║ 6. AGUA LIMPIA SIEMPRE ║
> ║ → Sin agua no hay leche ║
> ║ ║
> ║ 7. HIGIENE EN EL ORDEÑO ║
> ║ → Manos limpias, ubre limpia, equipos limpios ║
> ║ ║
> ║ 8. CALOSTRO NO ES NEGOCIABLE ║
> ║ → Primeras 6 horas, sin excepción ║
> ║ ║
> ║ 9. CONOCER TUS LÍMITES ║
> ║ → Llamar al veterinario cuando no sepas ║
> ║ ║
> ║ 10. BUSCAR MENTOR ║
> ║ → Un productor experimentado vale oro ║
> ║ ║
> ╚════════════════════════════════════════════════════════════╝
> ```

---

> [!quote] 📜 **Cierre**
> 
> *"El animal lechero no es una máquina de la que extraemos un producto. Es un ser vivo con el que establecemos un pacto: nosotros le damos alimento, refugio, cuidado y respeto. Ella nos da leche — el alimento más completo que existe. Este intercambio ha sostenido a la humanidad por diez mil años. Quien lo entiende y lo honra, encontrará en la producción lechera una de las experiencias más satisfactorias de la vida rural."*
> 
> — NTA-6.7.0j, Producción Primaria de Leche (Mínimo)
