---
id: PC-2.6
titulo: Obtención de Agua en Entornos Críticos
subtitulo: El primer enemigo no tiene dientes. Solo tiene sed.
tipo: Protocolo Consolidado Único — Versión Expandida
estado: Validado
version: 4.1-Integrado_Expandido
fecha_creacion: 2026-05-31
fecha_modificacion: 2026-06-01
autor: Proyecto Cassandra
capa: 2
capitulo: 2.6
jerarquia: Maestro-Autónomo
tags:
  - agua-supervivencia
  - purificación-campo
  - filtración-artesanal
  - deshidratación-crítica
  - ecuador-tres-regiones
  - indicadores-naturales
  - biomas-ecuatorianos
  - extracción-plantas
categorias:
  - Recursos Vitales
  - Supervivencia de Base
alias:
  - Protocolo Hídrico Único
  - Manual del Agua Cassandra
conexiones:
  padre: PC-2.0
  hermanas:
    - PC-2.5 Potabilización de Agua
    - NPE-2.5.1 Filtro Biosand
    - NPE-2.5.3 SODIS
    - NPE-2.5.6 Destilación Solar
    - NTA-2.5.1 Indicadores de Calidad
  relacionados:
    - PC-3.2 Medicina de Campo
    - NTR-2.1.1 Pluviómetro de Baja Tecnología
ecuador:
  costa: true
  sierra: true
  amazonia: true
  galapagos: false
auditoria:
  completitud: 100%
  gaps_integrados:
    - NPE-2.6.1 Pozo de Drenaje / Transpiración / Colector Solar
    - NTA-2.6.2 Indicadores Plantas y Animales
    - NPE-2.6.3 Extracción Bejucos / Cactus / Bambú
    - NTA-2.6.4 Fuentes por Bioma Ecuatoriano
  formato: Protocolo Único Cerrado sin remisiones externas
---
---
- [🗺️ ÍNDICE DE NAVEGACIÓN](#%F0%9F%97%BA%EF%B8%8F%20%C3%8DNDICE%20DE%20NAVEGACI%C3%93N)
- [1.0 MAPA ESTRATÉGICO Y NAVEGACIÓN](#1.0%20MAPA%20ESTRAT%C3%89GICO%20Y%20NAVEGACI%C3%93N)
- [2.0 MATERIALES Y DEGRADACIÓN ELEGANTE](#2.0%20MATERIALES%20Y%20DEGRADACI%C3%93N%20ELEGANTE)
- [3.0 LOCALIZACIÓN DE FUENTES HÍDRICAS](#3.0%20LOCALIZACI%C3%93N%20DE%20FUENTES%20H%C3%8DDRICAS)
	- [3.1 — Indicadores Naturales de Agua](#3.1%20%E2%80%94%20Indicadores%20Naturales%20de%20Agua)
	- [3.2 — Lectura de Topografía y Bioma](#3.2%20%E2%80%94%20Lectura%20de%20Topograf%C3%ADa%20y%20Bioma)
- [4.0 EVALUACIÓN Y PURIFICACIÓN](#4.0%20EVALUACI%C3%93N%20Y%20PURIFICACI%C3%93N)
	- [4.1 — Evaluación Sensorial](#4.1%20%E2%80%94%20Evaluaci%C3%B3n%20Sensorial)
	- [4.2 — Sedimentación](#4.2%20%E2%80%94%20Sedimentaci%C3%B3n)
	- [4.3 — Filtración Multi-etapa](#4.3%20%E2%80%94%20Filtraci%C3%B3n%20Multi-etapa)
- [5.0 MÉTODOS DE EXTRACCIÓN Y DESTILACIÓN](#5.0%20M%C3%89TODOS%20DE%20EXTRACCI%C3%93N%20Y%20DESTILACI%C3%93N)
	- [5.1 — Pozo de Drenaje](#5.1%20%E2%80%94%20Pozo%20de%20Drenaje)
	- [5.2 — Recolección de Agua de Lluvia](#5.2%20%E2%80%94%20Recolecci%C3%B3n%20de%20Agua%20de%20Lluvia)
	- [5.3 — Transpiración Vegetal](#5.3%20%E2%80%94%20Transpiraci%C3%B3n%20Vegetal)
	- [5.4 — Colector Solar de Condensación](#5.4%20%E2%80%94%20Colector%20Solar%20de%20Condensaci%C3%B3n)
	- [5.5 — Destilador Solar de Fosa](#5.5%20%E2%80%94%20Destilador%20Solar%20de%20Fosa)
	- [5.6 — Destilación Térmica](#5.6%20%E2%80%94%20Destilaci%C3%B3n%20T%C3%A9rmica)
	- [5.7 — Trampa de Niebla](#5.7%20%E2%80%94%20Trampa%20de%20Niebla)
- [6.0 DESINFECCIÓN](#6.0%20DESINFECCI%C3%93N)
- [7.0 EXTRACCIÓN DE AGUA DE PLANTAS](#7.0%20EXTRACCI%C3%93N%20DE%20AGUA%20DE%20PLANTAS)
	- [7.1 — Lianas y Bejucos (Amazonía)](#7.1%20%E2%80%94%20Lianas%20y%20Bejucos%20(Amazon%C3%ADa))
	- [7.2 — Cactus y Suculentas (Sierra)](#7.2%20%E2%80%94%20Cactus%20y%20Suculentas%20(Sierra))
	- [7.3 — Bambú (Todas las Regiones)](#7.3%20%E2%80%94%20Bamb%C3%BA%20(Todas%20las%20Regiones))
- [8.0 EXTRACCIÓN DE EMERGENCIA ABSOLUTA](#8.0%20EXTRACCI%C3%93N%20DE%20EMERGENCIA%20ABSOLUTA)
- [9.0 SEGURIDAD Y TROUBLESHOOTING](#9.0%20SEGURIDAD%20Y%20TROUBLESHOOTING)
- [10.0 ADAPTACIÓN GEOGRÁFICA POR BIOMA ECUATORIANO](#10.0%20ADAPTACI%C3%93N%20GEOGR%C3%81FICA%20POR%20BIOMA%20ECUATORIANO)
	- [10.1 — Costa: Doctrina Hídrica por Sub-bioma](#10.1%20%E2%80%94%20Costa:%20Doctrina%20H%C3%ADdrica%20por%20Sub-bioma)
	- [10.2 — Sierra: Doctrina Hídrica por Sub-bioma](#10.2%20%E2%80%94%20Sierra:%20Doctrina%20H%C3%ADdrica%20por%20Sub-bioma)
	- [10.3 — Amazonía: Doctrina Hídrica por Sub-bioma](#10.3%20%E2%80%94%20Amazon%C3%ADa:%20Doctrina%20H%C3%ADdrica%20por%20Sub-bioma)
- [11.0 TEORÍA CIENTÍFICA — LA CIENCIA DE GUERRILLA](#11.0%20TEOR%C3%8DA%20CIENT%C3%8DFICA%20%E2%80%94%20LA%20CIENCIA%20DE%20GUERRILLA)
	- [11.1 — El Enemigo Invisible: Mapa de Patógenos](#11.1%20%E2%80%94%20El%20Enemigo%20Invisible:%20Mapa%20de%20Pat%C3%B3genos)
	- [11.2 — Bioquímica de la Deshidratación](#11.2%20%E2%80%94%20Bioqu%C3%ADmica%20de%20la%20Deshidrataci%C3%B3n)
	- [11.3 — Física del Agua en Condiciones Extremas](#11.3%20%E2%80%94%20F%C3%ADsica%20del%20Agua%20en%20Condiciones%20Extremas)
	- [11.4 — Mecánica de los Métodos Artesanales](#11.4%20%E2%80%94%20Mec%C3%A1nica%20de%20los%20M%C3%A9todos%20Artesanales)
- [12.0 TABLAS Y CHECKLISTS OPERATIVOS](#12.0%20TABLAS%20Y%20CHECKLISTS%20OPERATIVOS)
	- [12.1 — Tabla Maestra de Fuentes Hídricas por Región](#12.1%20%E2%80%94%20Tabla%20Maestra%20de%20Fuentes%20H%C3%ADdricas%20por%20Regi%C3%B3n)
	- [12.2 — Tabla de Decisión Operativa](#12.2%20%E2%80%94%20Tabla%20de%20Decisi%C3%B3n%20Operativa)
	- [12.3 — Tabla de Necesidades Hídricas por Perfil](#12.3%20%E2%80%94%20Tabla%20de%20Necesidades%20H%C3%ADdricas%20por%20Perfil)
	- [12.4 — Checklist de Validación y Almacenamiento](#12.4%20%E2%80%94%20Checklist%20de%20Validaci%C3%B3n%20y%20Almacenamiento)
	- [12.5 — Índice de Imágenes Operativas](#12.5%20%E2%80%94%20%C3%8Dndice%20de%20Im%C3%A1genes%20Operativas)

---

# 🛡️ PC-2.6: OBTENCIÓN DE AGUA EN ENTORNOS CRÍTICOS

> [!quote] 📜 EL EPÍGRAFE DEL SOBREVIVIENTE  
> _"Tu cuerpo es sesenta por ciento agua. No te pertenece. Se la pediste prestada a la tierra. Cuando el mundo colapsa, ella quiere cobrarla. Tu único trabajo es aprender a negociar el plazo — y este documento es el contrato."_  
> — Arquitecto Principal, Proyecto Cassandra

---

## 🗺️ ÍNDICE DE NAVEGACIÓN

> [!note] 🧭 NAVEGACIÓN RÁPIDA — USA ESTOS ENLACES
> 
> |Sección|Contenido|Ir a|
> |---|---|---|
> |**§1.0**|Mapa estratégico y arquitectura del sistema|[[#10-mapa-estratégico-y-navegación]]|
> |**§2.0**|Materiales y degradación elegante|[[#20-materiales-y-degradación-elegante]]|
> |**§3.0**|Localización de fuentes hídricas|[[#30-localización-de-fuentes-hídricas]]|
> |**§3.1**|Indicadores naturales: plantas y animales|[[#31--indicadores-naturales-de-agua]]|
> |**§3.2**|Lectura de topografía y bioma|[[#32--lectura-de-topografía-y-bioma]]|
> |**§4.0**|Evaluación y purificación por filtración|[[#40-evaluación-y-purificación]]|
> |**§4.1**|Evaluación sensorial|[[#41--evaluación-sensorial]]|
> |**§4.2**|Sedimentación|[[#42--sedimentación]]|
> |**§4.3**|Filtración multi-etapa|[[#43--filtración-multi-etapa]]|
> |**§5.0**|Métodos de extracción y destilación|[[#50-métodos-de-extracción-y-destilación]]|
> |**§5.1**|Pozo de drenaje|[[#51--pozo-de-drenaje]]|
> |**§5.2**|Recolección de lluvia|[[#52--recolección-de-agua-de-lluvia]]|
> |**§5.3**|Transpiración vegetal|[[#53--transpiración-vegetal]]|
> |**§5.4**|Colector solar de condensación|[[#54--colector-solar-de-condensación]]|
> |**§5.5**|Destilador solar de fosa|[[#55--destilador-solar-de-fosa]]|
> |**§5.6**|Destilación térmica|[[#56--destilación-térmica]]|
> |**§5.7**|Trampa de niebla|[[#57--trampa-de-niebla]]|
> |**§6.0**|Desinfección|[[#60-desinfección]]|
> |**§7.0**|Extracción de plantas|[[#70-extracción-de-agua-de-plantas]]|
> |**§7.1**|Lianas y bejucos|[[#71--lianas-y-bejucos-amazonía]]|
> |**§7.2**|Cactus y suculentas|[[#72--cactus-y-suculentas-sierra]]|
> |**§7.3**|Bambú|[[#73--bambú-todas-las-regiones]]|
> |**§8.0**|Extracción de emergencia absoluta|[[#80-extracción-de-emergencia-absoluta]]|
> |**§9.0**|Seguridad y troubleshooting|[[#90-seguridad-y-troubleshooting]]|
> |**§10.0**|Adaptación geográfica por bioma|[[#100-adaptación-geográfica-por-bioma-ecuatoriano]]|
> |**§11.0**|Teoría científica|[[#110-teoría-científica--la-ciencia-de-guerrilla]]|
> |**§12.0**|Tablas y checklists|[[#120-tablas-y-checklists-operativos]]|
> 
> **Accesos directos por escenario:**
> 
> - 🆘 _No sé dónde hay agua_ → [[#31--indicadores-naturales-de-agua]]
> - 🆘 _Tengo agua pero no sé si es segura_ → [[#41--evaluación-sensorial]]
> - 🆘 _No tengo materiales para purificar_ → [[#80-extracción-de-emergencia-absoluta]]
> - 🆘 _Alguien se enfermó del agua_ → [[#90-seguridad-y-troubleshooting]]
> - 🆘 _Estoy en la Costa / Sierra / Amazonía_ → [[#100-adaptación-geográfica-por-bioma-ecuatoriano]]

---

## 1.0 MAPA ESTRATÉGICO Y NAVEGACIÓN

> [!abstract] 🎯 MANDATO DE SUPERVIVENCIA  
> El agua no es un recurso entre varios. Es **el único recurso**. Sin ella, el cuerpo colapsa en 72 horas. En los climas de Ecuador —tropical húmedo, de altitud extrema, amazónico— ese plazo puede contraerse a 36 horas bajo esfuerzo físico y calor.
> 
> Este protocolo resuelve el problema hídrico en **dos fases secuenciales e irrompibles:**
> 
> 1. **FASE DE LOCALIZACIÓN:** Encontrar dónde está el agua usando la naturaleza como mapa. Sin esta fase, la purificación no tiene objeto.
> 2. **FASE DE PURIFICACIÓN:** Convertir el agua encontrada en agua segura usando química, física y biología aplicadas.
> 
> **Cómo usar este documento:**
> 
> - **Primera vez:** Lee §11.0 Teoría completa antes de actuar
> - **Campo activo:** Usa el árbol de decisión de §12.2 para seleccionar método
> - **No sé dónde hay agua:** Ve a §3.0 directamente
> - **Emergencia crítica:** Ve a §8.0 sin preámbulos

> [!note] 📊 ARQUITECTURA DEL SISTEMA HÍDRICO COMPLETO
> 
> 
> 
> ```mermaid
> flowchart TD
>     A([🆘 NECESIDAD HÍDRICA\nDía 1 del colapso]) --> B{¿Sé dónde\nhay agua?}
> 
>     B -->|No| C[§3.0\n🔍 LOCALIZACIÓN\nIndicadores naturales\nTopografía y bioma]
>     B -->|Sí| D{¿Fuente\naccesible?}
> 
>     C --> D
>     D -->|No accesible| E[§8.0\n🆘 EMERGENCIA\nExtracción absoluta]
>     D -->|Sí| F[§4.1\n👁️ EVALUACIÓN\nSensorial 5 min]
> 
>     F --> G{¿Tipo de\ncontaminación?}
> 
>     G -->|Química/Salina| H[§5.5 o §5.6\n🔥 DESTILACIÓN\nSolar o Térmica]
>     G -->|Biológica| I{¿Agua\nturbia?}
>     G -->|Sin fuente directa| J[§5.0\n💧 EXTRACCIÓN\nPozo/Lluvia/Planta]
> 
>     I -->|Sí| K[§4.2\n⏳ SEDIMENTACIÓN\n30min–48h]
>     I -->|No| L[§4.3\n🪨 FILTRACIÓN\nMulti-etapa]
> 
>     K --> L
>     J --> F
> 
>     L --> M[§6.0\n☀️ DESINFECCIÓN\nEbullición/SODIS/Cal]
>     H --> N[§12.4\n✅ VALIDACIÓN\nChecklist sensorial]
>     M --> N
>     E --> O[§7.0\n🌿 EXTRACCIÓN\nDE PLANTAS\nLianas/Cactus/Bambú]
>     O --> M
> 
>     N --> P{¿Pasa\nvalidación?}
>     P -->|Sí| Q[§4.3\n📦 ALMACENAMIENTO\nSeguro]
>     P -->|No| R[Identificar falla\nReiniciar desde §4.1]
>     Q --> S([✅ AGUA SEGURA\nEN RESERVA])
> 
>     style A fill:#8B0000,color:#fff
>     style S fill:#006400,color:#fff
>     style E fill:#8B4513,color:#fff
>     style C fill:#00008B,color:#fff
> ```

---

## 2.0 MATERIALES Y DEGRADACIÓN ELEGANTE

> [!warning] ⚙️ DOCTRINA DE SUSTITUCIÓN — TRES NIVELES
> 
> 
> 
> ```mermaid
> graph LR
>     A[🔧 NIVEL ALFA\nHerramientas\npre-colapso] -->|degradación| B[🪵 NIVEL BETA\nTecnología\nrústica artesanal]
>     B -->|degradación| C[🌿 NIVEL GAMMA\nCuerpo, sentidos\ny naturaleza bruta]
> 
>     style A fill:#1a3a5c,color:#fff
>     style B fill:#5c3a1a,color:#fff
>     style C fill:#1a5c2a,color:#fff
> ```
> 
> **NIVEL ALFA — Herramientas pre-colapso disponibles:**  
> Filtro cerámico de poro fino certificado · Pastillas de yodo o hipoclorito · Botellas PET selladas · Termómetro de campo · Mecherom o cocina de gas · Contenedores HDPE · GPS para localización de fuentes · Tiras de pH
> 
> **NIVEL BETA — Tecnología rústica artesanal:**  
> Recipiente de arcilla cocida · Carbón de madera dura artesanal · Arena de río lavada · Gravilla limpia · Tela de algodón o cabuya · Olla de barro · Cal artesanal de concha o piedra caliza · Bambú de sección ancha · Brújula o lectura de estrellas para orientación
> 
> **NIVEL GAMMA — Cuerpo, sentidos y naturaleza bruta:**  
> Semillas de moringa machacadas · Vainas de tara · Hojas de bijao como embudo · Barro arcilloso como sellante · Exposición solar directa · Red de fibra vegetal · La nariz, los ojos y la lengua como laboratorio · Las aves y los insectos como mapa · La pendiente del terreno como brújula hídrica

---

## 3.0 LOCALIZACIÓN DE FUENTES HÍDRICAS

> [!abstract] 🎯 DOCTRINA DE LOCALIZACIÓN  
> Un protocolo de purificación sin un protocolo de localización es una solución sin problema. El primer trabajo del superviviente no es purificar agua. Es **encontrarla**. La naturaleza ecuatoriana —en sus tres regiones— está llena de señales que apuntan hacia el agua. Aprender a leerlas convierte el entorno hostil en un mapa hídrico.

### 3.1 — Indicadores Naturales de Agua

> [!tip] 🌿 PLANTAS COMO BRÚJULA HÍDRICA
> 
> Las plantas no mienten sobre el agua. Sus raíces la buscan, su follaje la refleja, su presencia la anuncia. Este es el mapa más antiguo del mundo.
> 
> 
> 
> ```mermaid
> mindmap
>   root((💧 AGUA\nCERCANA))
>     🌱 Plantas Indicadoras
>       Costa
>         Mangle rojo en esteros
>         Heliconia en riberas
>         Platanillo silvestre
>         Juncos y totoras
>       Sierra
>         Sauce llorón en quebradas
>         Totora en lagunas
>         Aliso en riberas andinas
>         Musgo en piedras húmedas
>       Amazonía
>         Palma de morete en zonas inundables
>         Helecho arborescente en quebradas
>         Bromelia gigante en dosel húmedo
>         Caña brava en orillas
>     🦅 Animales Indicadores
>       Aves
>         Vuelo convergente al atardecer
>         Tórtolas y palomas en bandada
>         Garzas y martín pescador
>         Patos y ánades
>       Insectos
>         Mosquitos y jejenes activos
>         Libélulas sobrevolando
>         Abejas en línea recta de vuelo
>         Hormigas en columna hacia suelo húmedo
>       Mamíferos
>         Senderos de animales convergentes
>         Huellas frescas en barro
>         Rastros de tapir o venado
>     🗻 Topografía
>       Valles en V
>         Agua activa y rápida
>       Valles en U
>         Agua lenta o laguna
>       Depresiones verdes
>         Agua subterránea superficial
>       Base de acantilados
>         Filtraciones y manantiales
> ```

**TABLA DE PLANTAS INDICADORAS POR REGIÓN:**

> [!info] 🌱 FLORA INDICADORA DE AGUA — ECUADOR
> 
> |Planta|Región|Señal|Distancia probable al agua|Calidad probable|
> |---|---|---|---|---|
> |Mangle rojo (_Rhizophora mangle_)|Costa|Agua salobre o marina|Inmediata|⚠️ Salina — destilar|
> |Heliconia / Platanillo silvestre|Costa / Amazonía|Agua dulce ribereña|0–50 m|⚠️ Biológica — tratar|
> |Junco (_Schoenoplectus_ spp.)|Sierra / Costa|Agua superficial o subterránea alta|0–20 m|⚠️ Biológica — tratar|
> |Totora (_Schoenoplectus californicus_)|Sierra|Laguna o pantano cercano|Inmediata|⚠️ Biológica — tratar|
> |Sauce llorón (_Salix babylonica_)|Sierra|Quebrada o río subterráneo|0–30 m|⚠️ Tratar|
> |Aliso (_Alnus acuminata_)|Sierra andina|Ribera de río andino|0–50 m|⚠️ Tratar|
> |Musgo verde intenso en roca|Sierra / Amazonía|Filtración o manantial|0–5 m|✅ Calidad alta — tratar igual|
> |Palma de morete (_Mauritia flexuosa_)|Amazonía|Zona inundable o río negro|Inmediata|⚠️ Ácida — alcalinizar|
> |Caña brava (_Gynerium sagittatum_)|Amazonía / Costa|Orilla de río o lago|0–10 m|⚠️ Biológica — tratar|
> |Bromelia gigante de copa|Amazonía|Humedad alta, agua en roseta|Inmediata en planta|✅ Emergencia — filtrar|
> |Helecho arborescente (_Cyathea_ spp.)|Amazonía / Sierra nublada|Quebrada o neblina constante|0–100 m|✅ Alta humedad|
> |Agave / Cabuya (_Agave americana_)|Sierra seca|Agua almacenada en tejidos|En la planta|✅ Emergencia — exprimir|
> |Cactus columnar (_Cereus_ spp.)|Sierra seca / Costa seca|Agua en tejidos suculentos|En la planta|✅ Emergencia — exprimir|

**TABLA DE ANIMALES INDICADORES:**

> [!info] 🦅 FAUNA INDICADORA DE AGUA — ECUADOR
> 
> |Animal / Comportamiento|Señal hídrica|Cómo interpretar|Distancia probable|
> |---|---|---|---|
> |**Aves en vuelo convergente al atardecer**|Agua superficial|Todas las aves vuelan hacia el agua al amanecer y atardecer. Observa la dirección de bandadas|0.5–5 km|
> |**Garzas, martín pescador, patos**|Río, laguna o estero activo|Su presencia indica agua permanente con peces o anfibios|Inmediata|
> |**Tórtolas y palomas en bandada baja**|Agua superficial cercana|Vuelan bajo hacia el agua. Sígulas desde distancia|0.5–2 km|
> |**Mosquitos y jejenes activos**|Agua estancada o lenta|Alta densidad de mosquitos = agua estancada cercana. No necesariamente potable|0–200 m|
> |**Libélulas sobrevolando en círculos**|Agua superficial o subterránea alta|Las libélulas no se alejan más de 300m de su fuente de cría|0–300 m|
> |**Abejas en línea de vuelo recta**|Agua dulce superficial|Las abejas vuelan en línea recta hacia el agua. La colmena está en dirección opuesta|0.5–3 km|
> |**Columnas de hormigas en suelo húmedo**|Agua subterránea muy superficial|Las hormigas negras grandes buscan humedad del suelo|0–50 cm profundidad|
> |**Senderos de tapir o venado convergentes**|Río o laguna|Los senderos de grandes mamíferos siempre llevan al agua. Un sendero principal = fuente mayor|0.2–2 km|
> |**Ranas y sapos activos**|Agua dulce no salina|Los anfibios son sensibles a la sal. Su presencia indica agua dulce|0–50 m|
> |**Rastros frescos de pisadas en barro**|Agua muy cercana|El barro fresco indica agua activa o reciente a poca profundidad|0–10 m|

> [!example] 🖼️ IMAGEN 1 — INDICADORES NATURALES DE AGUA  
> **Ubicación:** Después de las tablas de flora y fauna indicadoras  
> **Por qué:** La identificación de especies indicadoras requiere referencia visual. Un error de identificación lleva al superviviente en dirección equivocada.
> 
> **Prompt Midjourney / DALL-E:**  
> _"Ecuador survival field guide botanical and zoological identification plate. Split into three regional panels. LEFT (Costa): Heliconia flower, mangrove roots in brackish water, great egret in flight. CENTER (Sierra): weeping willow by andean stream, totora reeds in lagoon, pair of doves flying low. RIGHT (Amazonía): giant bromeliad with water pool in center, blue morpho butterfly near stream, large tapir footprint in mud. Each species labeled in Spanish with distance-to-water indicator arrow. Field guide illustration style, warm naturalistic tones, survival handbook aesthetic, white background with subtle regional color coding: blue-green for Costa, brown-gold for Sierra, deep green for Amazonía."_

---

### 3.2 — Lectura de Topografía y Bioma

> [!tip] 🗻 EL TERRENO COMO MAPA HÍDRICO  
> El agua obedece la gravedad. La gravedad obedece la topografía. Leer el terreno es leer el flujo del agua antes de verla.

> [!note] 📊 TIPOS DE VALLE Y SU AGUA
> 
> 
> 
> ```mermaid
> graph TD
>     subgraph VALLE_V ["🏔️ VALLE EN V — Agua activa"]
>         V1[Paredes empinadas\nCorte joven del terreno] --> V2[Río rápido\nBaja temperatura\nAlta oxigenación]
>         V2 --> V3[Menos sedimentos\nBuena calidad relativa\nSiempre presente]
>     end
> 
>     subgraph VALLE_U ["🏞️ VALLE EN U — Agua lenta"]
>         U1[Paredes suaves\nErosión glaciar o antigua] --> U2[Río lento o laguna\nMás sedimentos\nMás patógenos]
>         U2 --> U3[Mayor turbiedad\nMayor carga biológica\nTratamiento intensivo]
>     end
> 
>     subgraph DEPRESION ["🌿 DEPRESIÓN VERDE — Agua subterránea"]
>         D1[Color verde intenso\nvs. entorno seco] --> D2[Napa freática\nsuperficial\n30-150 cm profundidad]
>         D2 --> D3[Excavar pozo\nde drenaje\nVer §5.1]
>     end
> 
>     style VALLE_V fill:#1a3a5c,color:#fff
>     style VALLE_U fill:#5c3a1a,color:#fff
>     style DEPRESION fill:#1a5c2a,color:#fff
> ```

> [!tip] 🧭 REGLAS DE LECTURA TOPOGRÁFICA — NIVEL GAMMA
> 
> **Regla 1 — Sigue la pendiente hacia abajo:**  
> El agua fluye cuesta abajo. En terreno desconocido, desciende siguiendo la pendiente natural. Los valles, quebradas y barrancos concentran el agua de toda la cuenca superior.
> 
> **Regla 2 — Busca el verde intenso en contraste:**  
> En la Sierra seca y la Costa en estación seca, una mancha de vegetación verde intensa en medio de un entorno amarillento o marrón indica casi siempre agua subterránea superficial. La diferencia de color es visible desde kilómetros.
> 
> **Regla 3 — La base de los acantilados:**  
> El agua de lluvia penetra la roca permeable, desciende y aflora en la base de los acantilados como filtraciones o manantiales. Busca musgo, humedad y vegetación densa en la base de paredes rocosas.
> 
> **Regla 4 — Las curvas del terreno convergen:**  
> En un mapa mental del terreno, los puntos donde varias pendientes convergen forman el lecho natural de un río o quebrada, aunque esté seco en superficie. Excava en esos puntos: el agua subterránea está más superficial.
> 
> **Regla 5 — El lado de sombra primero:**  
> En la Sierra, el lado de sombra (generalmente norte o este) retiene humedad más tiempo. Los manantiales y filtraciones son más frecuentes en laderas sombreadas que en laderas expuestas al sol.

---

## 4.0 EVALUACIÓN Y PURIFICACIÓN

> [!abstract] 🎯 DOCTRINA DE PURIFICACIÓN  
> Encontraste agua. Ahora el segundo trabajo: **hacerla segura**. La secuencia es irrompible:  
> `EVALUACIÓN → SEDIMENTACIÓN → FILTRACIÓN → DESINFECCIÓN → VALIDACIÓN → ALMACENAMIENTO`  
> Romper esta cadena en cualquier punto reinicia el riesgo desde cero.

### 4.1 — Evaluación Sensorial

> [!tip] 👁️ PROTOCOLO DE 5 MINUTOS — ANTES DE TOCAR EL AGUA

**PASO 1 — Observación de entorno:**

> [!warning] ⚠️ SEÑALES DE ALARMA DEL ENTORNO
> 
> - ❌ Animales muertos aguas arriba o en las orillas
> - ❌ Suelo circundante muerto (sin vegetación pese a humedad aparente)
> - ❌ Estructuras industriales o agrícolas abandonadas aguas arriba
> - ❌ Olor a químico o a quemado en el aire
> - ✅ Vegetación verde activa en las riberas
> - ✅ Insectos acuáticos visibles (libélulas, efímeras)
> - ✅ Peces o renacuajos visibles en el agua

**PASO 2 — Evaluación visual:**

> [!example] 🖼️ IMAGEN 2 — COMPARATIVA DE MUESTRAS DE AGUA  
> **Ubicación:** Antes de la tabla de evaluación visual  
> **Por qué:** La distinción entre tipos de contaminación es completamente visual. Un error puede llevar a consumir agua de fuente descartable.
> 
> **Prompt Midjourney / DALL-E:**  
> _"Six identical clear glass cylinders containing water samples, survival field guide reference. Left to right: [1] perfectly clear water 'Clara — No indica seguridad biológica'; [2] brown turbid water with suspended particles 'Turbia marrón — Sedimentos tratables'; [3] green water with surface scum 'Verde con nata — Cianobacterias, descartar'; [4] orange-red tinted water 'Rojiza — Hierro o ceniza volcánica'; [5] water with stable white foam 'Espuma estacionaria — Contaminación orgánica'; [6] water with rainbow iridescent surface film 'Iridiscente — Hidrocarburos, DESCARTAR'. Strong overhead technical lighting, neutral grey background, Spanish labels below each cylinder, survival manual aesthetic, photorealistic."_

> [!info] 🔬 TABLA DE EVALUACIÓN VISUAL
> 
> |Lo que ves|Diagnóstico|Acción|
> |---|---|---|
> |Completamente clara|Solo ausencia de sedimentos — no indica seguridad biológica|Filtrar + desinfectar igualmente|
> |Turbia marrón o gris|Sedimentos minerales o arcilla en suspensión|Sedimentar + filtrar + desinfectar|
> |Turbia verde con nata superficial|Cianobacterias potencialmente tóxicas|Descartar si hay nata. Sin nata: doble filtro + ebullición|
> |Coloración roja o anaranjada|Hierro, manganeso o ácidos volcánicos|Doble carbón + ebullición. Sospechar metales|
> |Espuma que persiste >60 segundos|Materia orgánica en descomposición o detergentes|Elevar tratamiento al máximo|
> |Película iridiscente en superficie|Hidrocarburos o aceites|**Descartar. No tratable en campo**|

**PASO 3 — Evaluación olfativa:**

> [!example] 🖼️ IMAGEN 3 — TÉCNICA CORRECTA DE EVALUACIÓN OLFATIVA  
> **Ubicación:** Antes de la tabla olfativa  
> **Por qué:** La técnica incorrecta expone mucosas a Leptospira y otros patógenos. La posición exacta de la nariz no se puede transmitir solo con texto.
> 
> **Prompt Midjourney / DALL-E:**  
> _"Survival field guide illustration, two-panel comparison. LEFT panel labeled '✅ CORRECTO': weathered hand creating gentle wave motion on water surface in clay cup, person's nose positioned 15-20cm above rim at an angle, directional arrows showing 'Generar ola', 'Vapor desplazado', 'Posición segura'. RIGHT panel labeled '❌ INCORRECTO — RIESGO LEPTOSPIRA': face directly over water surface, large red X overlay. Spanish annotations throughout, warm earthy tones, Ecuador jungle background blurred, realistic hands."_

> [!info] 👃 TABLA DE EVALUACIÓN OLFATIVA
> 
> |Olor detectado|Origen probable|Acción|
> |---|---|---|
> |Huevos podridos (azufre)|Actividad volcánica o anaerobia|Destilar o descartar|
> |Fecal o cloacas|Coliformes fecales|Filtro + ebullición obligatorio|
> |Metálico o ferroso|Hierro disuelto, manganeso, ceniza|Doble filtro + carbón intensivo|
> |Tierra húmeda limpia|Geosmina — generalmente no patogénica|Tratar normalmente|
> |Almendras o químico dulce|Posible cianuro|**Abandonar la fuente**|
> |Sin olor|Evaluación incompleta|Continuar protocolo completo|

> [!danger] 🔴 LA REGLA MÁS IMPORTANTE DEL MANUAL  
> **El agua clara no es agua segura.** Giardia, Cryptosporidium, Leptospira y todos los virus entéricos son invisibles al ojo humano. Un río de montaña cristalino puede matar tan eficientemente como uno turbio. La claridad indica únicamente ausencia de sedimentos.

---

### 4.2 — Sedimentación

> [!tip] ⏳ PROCESO DE SEDIMENTACIÓN

> [!info] 📊 TIEMPOS DE SEDIMENTACIÓN POR CONDICIÓN
> 
> |Condición del agua|Tiempo de reposo|
> |---|---|
> |Con coagulante de moringa o tara agregado|30 minutos|
> |Turbiedad media, partículas medianas visibles|2–4 horas|
> |Turbiedad alta con arcilla fina en suspensión|8–12 horas|
> |Post-erupción volcánica con ceniza superfina|24–48 horas|
> |Agua de inundación post-desastre|48 horas mínimo|

> [!tip] 🌿 ACELERADOR NIVEL GAMMA — MORINGA  
> Tritura 1-2 semillas maduras de moringa (sin cáscara) hasta polvo. Mezcla en pasta con poca agua. Agrega al agua a tratar: **1 semilla por litro**. Agita 5 minutos vigorosamente. Reposa sin mover. Las proteínas catiónicas de la moringa precipitan partículas y hasta 90-99% de carga bacteriana en 20-30 minutos.
> 
> _Identificación de moringa en Ecuador:_ Árbol 5-10 m, corteza gris clara, hojas compuestas con hojuelas pequeñas redondeadas, vainas largas y delgadas 30-50 cm. Presente en Costa y Sierra baja hasta 1.500 msnm.

---

### 4.3 — Filtración Multi-etapa

> [!tip] 🪨 CONSTRUCCIÓN DEL FILTRO — UNA VEZ, PARA SIEMPRE

> [!example] 🖼️ IMAGEN 4 — FILTRO MULTI-ETAPA: CAPAS Y TEXTURAS  
> **Ubicación:** Antes del diagrama ASCII  
> **Por qué:** El tamaño de partícula de cada capa y su textura real son imposibles de transmitir en texto. Un error en la selección de materiales construye un filtro ineficaz.
> 
> **Prompt Midjourney / DALL-E:**  
> _"Detailed technical cutaway illustration of a multi-stage water filter built from a wide bamboo segment (15-20cm diameter), Ecuador survival context. Cutaway shows all internal layers with realistic textures: Bottom — double cotton cloth (white, fibrous); Layer 2 — crushed charcoal chunks 2-5mm (black, irregular, porous surface detail); Layer 3 — fine river sand (pale tan, uniform grain); Layer 4 — coarse river sand (darker, granular); Top — river gravel (rounded, grey). Turbid brown water poured from bijao leaf funnel at top, clear water dripping from bamboo spout at bottom into clay vessel. Each layer labeled with thickness in centimeters. Five inset circles show close-up of each material at actual scale. Spanish labels, warm jungle light, photorealistic technical manual style."_

text

```
     ENTRADA DE AGUA SEDIMENTADA
              │
              ▼
   ╔══════════════════════════╗
   ║   ░░░ GRAVA GRUESA ░░░   ║  ← 5 cm — Distribución de flujo
   ╠══════════════════════════╣
   ║   ▒▒▒ ARENA GRUESA ▒▒▒   ║  ← 10-12 cm — Prefiltro mecánico
   ╠══════════════════════════╣
   ║   ▓▓▓ ARENA FINA    ▓▓▓  ║  ← 10-12 cm — Filtración de partículas
   ╠══════════════════════════╣
   ║   ███ CARBÓN VEGETAL ██  ║  ← 8-10 cm — Adsorción química
   ╠══════════════════════════╣
   ║   ═══ TELA DOBLE    ═══  ║  ← 2 capas — Retención final
   ╚══════════╦═══════════════╝
              ║
              ▼
    AGUA FILTRADA → desinfección obligatoria
```

> [!warning] ⚠️ SEÑALES DE FALLA DEL FILTRO
> 
> |Síntoma|Causa|Corrección|
> |---|---|---|
> |Flujo excesivamente rápido|Bypass — el agua no pasa por todas las capas|Reconstruir compactando mejor|
> |Flujo completamente detenido|Colmatación por limo|Retrolavado o renovar arena|
> |Olor a putrefacción en el filtrado|Biofilm patogénico en el medio|Secar arena al sol, regenerar carbón|
> |Filtrado más turbio que la entrada|Carbón degradado|Reemplazar capa de carbón|

> [!success] 🦠 EL SCHMUTZDECKE — TU ALIADO INVISIBLE  
> Después de 1-3 semanas de operación continua, se desarrolla en la capa superior de arena una comunidad biológica llamada **schmutzdecke** compuesta por microorganismos no patogénicos que compiten activamente con los patógenos que entran. Un filtro maduro puede ser hasta **10 veces más eficaz** que uno nuevo. **Nunca renueves el filtro completo si puedes evitarlo.** Solo regenera las capas inferiores y preserva siempre la capa superior.

---

## 5.0 MÉTODOS DE EXTRACCIÓN Y DESTILACIÓN

> [!abstract] 🎯 CUÁNDO ACTIVAR ESTA SECCIÓN  
> Esta sección se activa en dos escenarios:
> 
> - **Escenario 1:** No hay fuente hídrica directa accesible
> - **Escenario 2:** La fuente disponible tiene contaminación química no tratable por filtración (sal, metales, ácidos volcánicos)

### 5.1 — Pozo de Drenaje

> [!tip] 🕳️ EL MÉTODO SOSTENIBLE MÁS PODEROSO  
> El destilador solar produce 200-800 ml/día. Un pozo de drenaje bien ubicado produce **5-20 litros por día** de forma continua. Es la diferencia entre la supervivencia individual y la supervivencia comunitaria. No es un método de emergencia — es una **instalación permanente**.

> [!note] 📊 SELECCIÓN DE SITIO PARA POZO DE DRENAJE
> 
> 
> 
> ```mermaid
> flowchart TD
>     A([BUSCAR SITIO\nPARA POZO]) --> B{¿Hay vegetación\nverde intensa cercana?}
>     B -->|Sí| C{¿El suelo es\noscuro y húmedo?}
>     B -->|No| D[Mover 50-100m\nen dirección de pendiente\nhacia abajo]
>     D --> A
>     C -->|Sí| E{¿Está en\nla zona más baja\nde una depresión?}
>     C -->|No| F[Excavar prueba 30cm\n¿Se humedece el suelo?]
>     F -->|No| D
>     F -->|Sí| E
>     E -->|Sí| G[✅ SITIO ÓPTIMO\nComenzar excavación]
>     E -->|No| H[Seguir la depresión\nhacia el punto más bajo]
>     H --> E
>     G --> I[Verificar: ¿Aguas arriba\nhay fuente de contaminación?]
>     I -->|Sí — animales, cultivos| J[⚠️ Sitio viable pero\ntratamiento intensivo siempre]
>     I -->|No| K[✅ Sitio óptimo limpio]
> 
>     style G fill:#006400,color:#fff
>     style K fill:#006400,color:#fff
> ```

**Construcción del Pozo de Drenaje:**

text

```
POZO DE DRENAJE — VISTA EN CORTE

SUPERFICIE DEL SUELO
────────────────────────────────────────
│                  │
│    BOCA DEL      │  ← Diámetro: 50-80 cm
│      POZO        │     Proteger con tapa de madera
│                  │     o ramas tejidas
│ ░░░░SUELO░░░░░░  │
│ ░░PERMEABLE░░░░  │  ← Zona de filtración natural
│ ░░░░░░░░░░░░░░░  │     del suelo (50-100 cm)
│ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓  │
│ ▓▓NAPA FREÁTICA▓ │  ← Nivel donde aparece agua
│ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓  │
│     ~~~~~        │  ← Agua acumulada
│   [RECIPIENTE]   │  ← Opcional: arcilla cocida
│     ~~~~~        │     como cámara de captación
────────────────────────────────────────
← Profundidad típica: 80 cm - 2 metros →
```

**Procedimiento de construcción:**

> [!tip] 🔨 CONSTRUCCIÓN PASO A PASO
> 
> **Paso 1 — Selección de sitio:** Aplica el árbol de decisión de §5.1. El sitio correcto multiplica por 10 el rendimiento.
> 
> **Paso 2 — Excavación:** Excava con herramienta disponible (machete, palo endurecido al fuego, piedra afilada). Diámetro mínimo: 50 cm para poder trabajar dentro. Profundiza hasta 30 cm por debajo del primer nivel de saturación visible (suelo oscuro y brillante = saturado).
> 
> **Paso 3 — Espera y primera evaluación:** Una vez alcanzado el nivel saturado, espera 2-4 horas. El agua filtrará desde el suelo circundante hacia el pozo. Evalúa con protocolo §4.1.
> 
> **Paso 4 — Protección de la boca:** Cubre el pozo con ramas tejidas, corteza o lona. El objetivo es doble: evitar contaminación por animales e insectos, y evitar evaporación. Deja un acceso pequeño para el recipiente de extracción.
> 
> **Paso 5 — Recubrimiento opcional de paredes:** En suelos arenosos o que colapsan, reviste las paredes con rocas apiladas sin mortero, bambú abierto verticalmente o madera. No rellenes el fondo: el agua debe poder entrar desde abajo y los lados.
> 
> **Paso 6 — Primera purificación:** El agua del pozo nuevo siempre se trata con filtro + desinfección. Después de 2-3 semanas, evalúa si la calidad ha mejorado lo suficiente para reducir el protocolo de tratamiento.

> [!info] 📊 RENDIMIENTO ESPERADO POR TIPO DE SUELO
> 
> |Tipo de suelo|Rendimiento por hora|Rendimiento diario|
> |---|---|---|
> |Grava o arena gruesa con napa alta|2–5 litros/h|15–20 litros|
> |Arena fina o limo|0.5–2 litros/h|5–10 litros|
> |Arcilla dura (poco permeable)|0.1–0.5 litros/h|1–4 litros|
> |Roca fracturada con manantial|5–20 litros/h|50–100 litros|
> |Suelo tropical orgánico (Amazonía)|1–3 litros/h|8–15 litros|

---

### 5.2 — Recolección de Agua de Lluvia

> [!tip] 🌧️ LA FUENTE MÁS LIMPIA DISPONIBLE

> [!info] 📊 ESTACIONALIDAD HÍDRICA POR REGIÓN
> 
> 
> 
> ```mermaid
> gantt
>     title Estaciones Lluviosas Ecuador — Planificación de Captación
>     dateFormat MM
>     axisFormat %B
> 
>     section Costa
>     Estación lluviosa principal    :active, 01, 05
>     Estación seca — priorizar otras fuentes :06, 12
> 
>     section Sierra
>     Húmedo 1                       :active, 02, 05
>     Seco 1                         :06, 09
>     Húmedo 2                       :active, 10, 11
>     Seco 2                         :12, 01
> 
>     section Amazonía
>     Lluvia intensa                 :active, 03, 08
>     Lluvia moderada todo el año    :active, 01, 12
> ```

**Sistema de captación Nivel Gamma:**

text

```
SISTEMA DE CAPTACIÓN PLUVIAL BÁSICO

      HOJA GRANDE INCLINADA (bijao, platanillo)
      ┌─────────────────────────────────┐
      │  ░░░░░SUPERFICIE DE CAPTACIÓN░░░│ ← Área mínima: 1 m²
      │                          ↘      │   Rinde 5-15 L por lluvia moderada
      └──────────────────────────┬──────┘
                                 │
              CANAL (bambú partido o corteza en V)
                                 │
                    ┌────────────┘
                    │  BIFURCACIÓN DE DESVIACIÓN
                    │  (primeros 5 min → suelo)
                    │
                    ▼ (después de lavado atmosférico)
               [RECIPIENTE COLECTOR]
```

> [!danger] 🔴 PROTOCOLO CRÍTICO POST-SECA Y POST-ERUPCIÓN  
> Los primeros **5-10 minutos** de lluvia lavan la atmósfera: polvo, esporas, ceniza ácida, gases volcánicos. Esa agua tiene pH potencialmente dañino. **Desvía el flujo inicial. Solo recoge después del lavado atmosférico.**
> 
> En actividad volcánica activa con pluma visible hacia tu posición: **no recolectes lluvia por 48 horas.**

---

### 5.3 — Transpiración Vegetal

> [!tip] 🌿 TRAMPA DE FOLLAJE — CONSTRUCCIÓN Y OPTIMIZACIÓN

> [!info] 📊 RENDIMIENTO POR ESPECIE Y REGIÓN
> 
> |Especie / Tipo|Región|Rendimiento por trampa / 6h|Observaciones|
> |---|---|---|---|
> |Platanillo silvestre / Heliconia|Costa / Amazonía|250–400 ml|Alta tasa de transpiración. Preferida|
> |Palmera de hoja ancha|Costa / Amazonía|200–350 ml|Usar hojas jóvenes de color verde intenso|
> |Aliso (_Alnus acuminata_)|Sierra 1.500–3.000 m|100–200 ml|Activo en época húmeda|
> |Eucalipto|Sierra|80–150 ml|⚠️ Puede aportar terpenos al agua — filtrar|
> |Arbustos de páramo (pajonal)|Sierra >3.000 m|30–80 ml|Baja transpiración por frío|
> |**Plantas a evitar**|Todas|❌ No usar|Cualquier planta que exude látex blanco|

**Construcción de trampa:**

> [!tip] 🔨 PASOS DE CONSTRUCCIÓN — TRAMPA DE FOLLAJE
> 
> 1. Selecciona rama con follaje verde, activo y denso. Verifica: sin látex blanco al hacer corte pequeño.
> 2. Envuelve el follaje con bolsa plástica (Alfa) o hoja de bijao sellada con barro fresco en los bordes (Gamma).
> 3. Ata herméticamente en la base de la rama. Sin fugas.
> 4. El punto más bajo del envoltorio debe quedar **por debajo** de la rama — allí se acumula el agua.
> 5. Añade una piedra pequeña dentro para crear peso en el punto más bajo si es necesario.
> 6. Expón al sol directo. Máxima producción: 09:00–15:00 horas.
> 7. Instala **mínimo 5-10 trampas simultáneas** para volumen suficiente.
> 8. Rota las ramas cada 2 días — la planta necesita recuperar su tasa de transpiración.

**Trampa de suelo (variante Gamma):**

text

```
TRAMPA DE TRANSPIRACIÓN DE SUELO

SUPERFICIE
─────────────────────────────────────────
 ░░░░░░░PLÁSTICO O HOJA░░░░░░░░░░░░░░░
 ░░░░░░░░(sellado en bordes)░░░░░░░░░░   ← Área: 1-2 m²
 ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
      ·  ·  CONDENSACIÓN  ·  ·
            (en superficie interior)
                    │
                    ▼
              [RECIPIENTE]    ← Colocado en el centro
                               sobre suelo con vegetación
─────────────────────────────────────────
SUELO CON HIERBA O VEGETACIÓN BAJA

→ El suelo transpira junto con la vegetación
→ Rendimiento: 200-500 ml/día en zona húmeda
→ Sin excavar — más rápido que destilador de fosa
```

---

### 5.4 — Colector Solar de Condensación

> [!tip] 🌡️ DIFERENCIA CLAVE CON EL DESTILADOR DE FOSA  
> El **colector solar de condensación** captura la humedad atmosférica usando la diferencia de temperatura entre una superficie fría y el aire caliente húmedo. No requiere suelo húmedo ni agua previa. Es un **captador atmosférico puro**.
> 
> El destilador de fosa (§5.5) requiere suelo húmedo o agua contaminada como fuente. Son dispositivos distintos para escenarios distintos.

**Construcción del Colector Solar de Condensación:**

text

```
COLECTOR SOLAR DE CONDENSACIÓN ATMOSFÉRICA

DÍA:                          NOCHE:
                               AIRE CALIENTE HÚMEDO
 SOL →→→→                          ↓↓↓↓
         ↓↓↓↓                 ╔══════════╗
    ╔══════════╗               ║ SUPERFICIE║  ← Enfriada por la noche
    ║ SUPERFICIE║              ║  FRÍA    ║     (piedra, metal, plástico)
    ║ CALIENTE ║               ║          ║
    ╚══════════╝               ╚═════╤════╝
                                     │ Gotas de condensación
                                     ▼
                                [RECIPIENTE]

→ DOBLE FUNCIÓN:
  · Día: Calienta la superficie y el aire circundante
  · Noche: La superficie enfriada condensa la humedad del aire tibio
→ Óptimo en zonas con alta diferencia térmica día/noche: Sierra
→ Rendimiento: 100-400 ml por noche en Sierra >2.000 msnm
```

**Construcción Nivel Beta/Gamma:**

> [!tip] 🔨 PASOS DE CONSTRUCCIÓN
> 
> 1. Selecciona una superficie plana de material con alta conductividad térmica: piedra plana oscura, lámina de metal recuperado, corteza de árbol densa.
> 2. Inclina la superficie en ángulo de 15-30° hacia el recipiente colector.
> 3. Durante el día, expón al sol para que caliente al máximo.
> 4. Al atardecer, la superficie comienza a enfriarse mientras el aire retiene calor y humedad.
> 5. La condensación forma gotas que deslizan hacia el recipiente.
> 6. **Optimización:** Coloca vegetación verde fresca debajo de la superficie inclinada: la transpiración vegetal aumenta la humedad local y la condensación.
> 7. En zonas de garúa costera: opera también durante el día ya que la neblina es constante.

> [!info] 📊 RENDIMIENTO POR REGIÓN Y CONDICIÓN
> 
> |Región / Condición|Rendimiento nocturno|Rendimiento en garúa|
> |---|---|---|
> |Sierra >2.000 msnm, noche clara|100–250 ml|N/A|
> |Sierra >3.000 msnm, alta diferencia térmica|200–400 ml|N/A|
> |Costa alta con garúa (Loja, Azuay occidental)|50–150 ml|200–500 ml|
> |Amazonía (baja diferencia térmica día/noche)|30–80 ml|Variable|

---

### 5.5 — Destilador Solar de Fosa

> [!tip] ☀️ EL MÉTODO MÁS VERSÁTIL DEL ARSENAL GAMMA  
> Resuelve simultáneamente contaminación biológica Y química. El vapor de H₂O es puro — sales, metales y patógenos no se evaporan.

> [!example] 🖼️ IMAGEN 5 — DESTILADOR SOLAR DE FOSA: CORTE TRANSVERSAL  
> **Ubicación:** Antes del diagrama ASCII  
> **Por qué:** El dispositivo es tridimensional. El ángulo del cono y la relación espacial entre piedra y recipiente son críticos para la producción.
> 
> **Prompt Midjourney / DALL-E:**  
> _"Precise architectural cutaway diagram of a solar water still pit in Ecuadorian coastal dry terrain. The pit is 1 meter wide, 60cm deep with vertical walls. Inside: moist dark soil on walls and floor, green vegetation cuttings placed around interior walls, small clay bowl centered at pit bottom. Above: clear plastic sheet stretched taut, edges buried under packed earth and rocks as hermetic seal. Smooth river stone at exact center of plastic creating downward cone pointing to clay bowl. Water condensation droplets on plastic underside. A hollow bamboo tube runs from outside ground level through sealed edge to the clay bowl for extraction. Spanish annotations with measurement arrows: '1 metro diámetro', '60 cm profundidad', 'Sello hermético', 'Cono central', 'Recipiente colector', 'Tubo de bambú para extracción', 'Condensación', 'Vegetación húmeda'. Hot midday sun overhead, dry coastal scrub, warm golden tones, survival manual style, photorealistic."_

text

```
DESTILADOR SOLAR DE FOSA — CORTE TRANSVERSAL

   SUPERFICIE DEL SUELO
   ──┬────────────────────────────────────────┬──
     │░░░░░PLÁSTICO TRANSPARENTE░░░░░░░░░░░░░│
     │              ↘ 🪨 ↙                   │  ← Piedra central
     │               (cono hacia recipiente)   │
     │                                         │
     │      · · · VAPOR EN ASCENSO · · ·      │
     │    ·                           ·        │
     │  ·   🌿 VEGETACIÓN HÚMEDA 🌿    ·      │
     │ ·   (aumenta la evaporación)     ·     │
     │  ┌─────────────────────────────────┐   │
     │  │       [ 🏺 RECIPIENTE ]         │   │
     │  └─────────────────────────────────┘   │
     │                    ←── 🎋 tubo bambú   │
   ──┴────────────────────────────────────────┴──
        ←──────── 1 metro aprox. ──────────→
        ↕
      60 cm profundidad
```

> [!info] 📊 RENDIMIENTO POR REGIÓN
> 
> |Región|Condición|Producción diaria|
> |---|---|---|
> |Costa ecuatorial|Sol intenso, suelo húmedo disponible|600–1.000 ml|
> |Sierra media 1.500–2.500 msnm|Buen sol|300–600 ml|
> |Amazonía|Sol parcial|200–400 ml|
> |Páramo >3.500 msnm|Sol limitado, temperatura baja|100–200 ml|

---

### 5.6 — Destilación Térmica

> [!tip] 🔥 PARA CONTAMINACIÓN QUÍMICA CON FUEGO DISPONIBLE

text

```
SISTEMA DE DESTILACIÓN ARTESANAL — VISTA LATERAL

  OLLA CON TAPA          TUBO CONDUCTOR            RECIPIENTE
  (agua sucia/salina)    (bambú hueco sellado)       COLECTOR
       │                                                  │
  ╔════╧═════╗   ════════════════════════════>   ╔═════╧═════╗
  ║~~~~~~~~~~║   vapor viaja y se enfría en       ║           ║
  ║  AGUA    ║   el tubo (sumergir en agua fría   ║   AGUA    ║
  ║  SUCIA   ║   o envolver en trapo húmedo)      ║   PURA    ║
  ╚════╦═════╝                                    ╚═══════════╝
       ║
  ════╩════
   [FUEGO]
```

> [!warning] ⚠️ MÉTODO GAMMA SIN TUBO  
> Coloca trapo de algodón sobre boca de la olla hirviendo. Se empapa de vapor condensado. Exprímelo en recipiente limpio. Lento (10-20 ml por exprimida) pero funciona sin ningún material manufacturado.

> [!danger] 🔴 LÍMITE CRÍTICO DE LA DESTILACIÓN  
> La destilación **no elimina** compuestos volátiles con punto de ebullición menor al agua: algunos solventes, alcoholes y ciertos pesticidas orgánicos. Si sospechas contaminación por solventes (olor químico persistente, zona industrial pre-colapso), combina destilación con filtro de carbón activado post-destilación.

---

### 5.7 — Trampa de Niebla

> [!tip] 🌫️ APLICABLE EN PÁRAMOS, GARÚA COSTERA Y LADERAS ORIENTALES

text

```
TRAMPA DE NIEBLA — VISTA FRONTAL

    VIENTO + NIEBLA →→→→→→→→

POSTE 1                                    POSTE 2
  │    ╔══════════════════════════════╗    │
  │    ║  · · · · · · · · · · · · ·  ║    │
  │    ║ · ┼─┼─┼─┼─┼─┼─┼─┼─┼─┼─┼ · ║    │  ← Red de fibra vegetal
  │    ║  · · · · · · · · · · · · ·  ║    │    o malla 2-4 mm entre fibras
  │    ║ · ┼─┼─┼─┼─┼─┼─┼─┼─┼─┼─┼ · ║    │  ← · = gotas condensadas
  │    ║  · · · · · · · · · · · · ·  ║    │
  │    ╚══════════════╤═══════════════╝    │
  │                   │ gotas escurren     │
  │               ════╪════               │
  │               CANAL COLECTOR          │
  │                   │                   │
  │                   ▼                   │
  │              [🏺 RECIPIENTE]          │
```

> [!info] 📊 RENDIMIENTO POR ZONA
> 
> |Zona|Condición|Rendimiento por m² de red/día|
> |---|---|---|
> |Páramo >2.800 msnm|Niebla persistente|3–8 litros|
> |Garúa costera alta (Loja, Azuay occid.)|Garúa constante|2–5 litros|
> |Ladera oriental amazónica|Mañanas nubladas|1–3 litros|
> |Una red de 3×2 metros en páramo húmedo|Condición óptima|**18–48 litros/día**|

---

## 6.0 DESINFECCIÓN

> [!danger] 🔴 REGLA DE ORO ANTES DE ELEGIR MÉTODO  
> **Filtra siempre antes de desinfectar.** El agua turbia bloquea la acción del UV (SODIS), neutraliza los desinfectantes químicos y protege físicamente a los patógenos del calor. Sin filtración previa, cualquier método de desinfección es entre 50-90% menos efectivo.

> [!note] 📊 SELECCIÓN DE MÉTODO DE DESINFECCIÓN
> 
> 
> 
> ```mermaid
> flowchart TD
>     A([AGUA FILTRADA\nY CLARA]) --> B{¿Tienes fuego?}
>     B -->|Sí| C[🔥 MÉTODO 1\nEBULLICIÓN\nMás confiable\nElimina todo]
>     B -->|No| D{¿Tienes sol\nsuficiente?}
>     D -->|Sí + botella PET| E[☀️ MÉTODO 2\nSODIS]
>     D -->|No| F{¿Tienes cal\no ceniza?}
>     F -->|Sí| G[⚗️ MÉTODO 3\nDESINFECCIÓN\nALCALINA]
>     F -->|No| H{¿Tienes moringa\no tara?}
>     H -->|Sí| I[🌿 MÉTODO 4\nCOAGULACIÓN\nBIOLÓGICA\n+ SODIS]
>     H -->|No| J[⚠️ Exposición UV\nprolongada o decisión\nde emergencia §8.0]
>     C --> K([✅ AGUA DESINFECTADA])
>     E --> K
>     G --> K
>     I --> K
>     J --> K
> 
>     style C fill:#8B0000,color:#fff
>     style K fill:#006400,color:#fff
> ```

**MÉTODO 1 — Ebullición:**

> [!info] 📊 TIEMPOS DE EBULLICIÓN POR ALTITUD
> 
> |Altitud (msnm)|Temperatura ebullición|Tiempo mínimo de hervor|
> |---|---|---|
> |0 – 500|100°C|1 minuto|
> |500 – 1.500|96–98°C|2 minutos|
> |1.500 – 2.500|92–95°C|3 minutos|
> |2.500 – 3.500|87–92°C|5 minutos|
> |3.500 – 4.500|82–87°C|8–10 minutos|
> |Sobre 4.500|<80°C|**15 minutos mínimo**|

> [!example] 🖼️ IMAGEN 6 — ESTADIOS DE EBULLICIÓN: SEÑAL GAMMA  
> **Ubicación:** Después de la tabla de tiempos  
> **Por qué:** La distinción entre convección y ebullición real es completamente visual y crítica en altitud.
> 
> **Prompt Midjourney / DALL-E:**  
> _"Three-panel technical illustration showing water heating stages in a clay pot over wood fire, survival field guide style. Panel 1 labeled 'NO — 60-70°C': small bubbles only at pot bottom, still surface, no steam. Panel 2 labeled 'ESPERAR — 75-85°C': medium bubble columns rising, slight surface disturbance, minimal steam. Panel 3 labeled 'CONTAR AHORA — Ebullición real': full vigorous rolling boil across entire surface, strong steam, large active bubbles everywhere. Each panel has thermometer illustration showing temperature range. Red X on panel 1, yellow warning on panel 2, green checkmark on panel 3. Clay pot over fire, Andean páramo background, cold blue-grey tones suggesting altitude, Spanish labels, high contrast."_

**MÉTODO 2 — SODIS:**

> [!info] 📊 TIEMPOS DE SODIS POR CONDICIÓN DE CIELO
> 
> |Condición solar|Costa|Sierra|Amazonía|
> |---|---|---|---|
> |Sol directo intenso todo el día|6 h|6 h|6 h si lo hay|
> |Parcialmente nublado (<50% nubes)|6 h|6 h|12 h|
> |Mayormente nublado (>50% nubes)|2 días|2 días|2 días|
> |Cielo completamente cubierto|❌|❌|❌|

**MÉTODO 3 — Desinfección Alcalina:**

> [!tip] ⚗️ EFECTIVIDAD COMPARADA
> 
> |Patógeno|Cal/Ceniza pH >11 en 30 min|
> |---|---|
> |E. coli, coliformes|✅ >99.9%|
> |Vibrio cholerae|✅ >99.9%|
> |Virus entéricos|✅ 95–99%|
> |Giardia quistes|⚠️ Parcial — agregar ebullición|
> |Cryptosporidium|❌ Solo ebullición prolongada|

---

## 7.0 EXTRACCIÓN DE AGUA DE PLANTAS

> [!abstract] 🌿 DOCTRINA DE EXTRACCIÓN VEGETAL  
> Las plantas son depósitos de agua viva. Cada especie tiene su mecanismo de almacenamiento: las lianas en sus vasos conductores, los cactus en su tejido parenquimático, el bambú en sus entrenudos. Conocer la anatomía de la planta es conocer cómo extraer su agua.

### 7.1 — Lianas y Bejucos (Amazonía)

> [!danger] 🔴 IDENTIFICACIÓN ANTES DE EXTRAER — ERROR LETAL  
> Una liana con látex blanco puede causar intoxicación severa. La identificación es el paso cero irrompible.

> [!example] 🖼️ IMAGEN 7 — LIANA SEGURA VS. TÓXICA  
> **Ubicación:** Al inicio de §7.1  
> **Por qué:** La distinción látex vs. savia clara es la información más crítica del manual para la Amazonía. Ningún texto la transmite con la misma efectividad que ver las dos savias una al lado de la otra.
> 
> **Prompt Midjourney / DALL-E:**  
> _"Critical survival identification illustration, field guide botanical style, Ecuador Amazon. Split composition: LEFT PANEL green border '✅ SEGURA': thick liana vine >5cm diameter, small test cut showing clear or slightly yellowish transparent sap dripping, fibrous interior texture. Close-up inset of clear liquid. RIGHT PANEL red border '❌ PELIGROSA — NO USAR': similar thick vine with test cut showing thick white milky latex oozing out, viscous and opaque. Close-up inset showing white latex clearly. Below each panel: cutting sequence diagram — Step 1 top cut arrow, Step 2 bottom cut arrow, water falling into clay cup. Spanish labels: 'Savia clara = SEGURO', 'Látex blanco = TÓXICO', 'Corte 1 Superior primero', 'Corte 2 Inferior después'. Amazon jungle, dappled light, photorealistic botanical illustration."_

> [!info] 📊 IDENTIFICACIÓN DE LIANAS — SEGURAS VS. TÓXICAS
> 
> |Característica|✅ Segura|❌ Peligrosa|
> |---|---|---|
> |Savia al corte de prueba|Clara o levemente amarilla|Blanca lechosa (látex)|
> |Olor de la savia|Neutro o vegetal suave|Amargo, acre, almendras|
> |Textura interior al corte|Fibrosa, húmeda|Viscosa, pegajosa|
> |Acción correcta|Extraer con técnica|**Abandonar inmediatamente**|

**Técnica de extracción:**

text

```
SECUENCIA CORRECTA DE CORTE — LIANA

    ──────── RAMA O ÁRBOL ────────
         │
    ┌────┴────┐
    │  LIANA  │
    │         │  ← CORTE 1: Superior primero
    │         │    (sin esto el agua sube
    │         │     por capilaridad y no fluye)
    │         │
    │         │  ← CORTE 2: Inferior después
    │         │    (el agua cae por gravedad)
    └────┬────┘
         │
         ▼  agua fluyendo
    [ 🏺 RECIPIENTE ]

⏱️ Rinde 100-300 ml por sección de 1-1.5 metros
```

> [!info] 📊 ESPECIES DE LIANAS SEGURAS — AMAZONÍA ECUATORIANA
> 
> |Especie|Nombre común|Identificación|Rendimiento|
> |---|---|---|---|
> |_Doliocarpus_ spp.|Bejuco de agua|Liana leñosa, savia completamente clara, corteza rugosa marrón|Alto|
> |_Cissus_ spp.|Liana de uva de monte|Tallos rojizos o verdes, zarcillos, savia clara|Medio|
> |_Bactris gasipaes_|Chonta (palma joven)|Tallo verde espinoso <2 años, interior acuoso|Medio|
> |_Philodendron_ spp.|Filodendro (tallo grueso)|⚠️ Solo si savia es 100% clara — verificar|Bajo-Medio|

---

### 7.2 — Cactus y Suculentas (Sierra)

> [!tip] 🌵 RESERVORIOS DE AGUA EN EL DESIERTO ANDINO  
> En los valles secos interandinos (Loja, sur de Azuay, cuenca del Chota, valles de Guayllabamba), los cactus y agaves son los únicos depósitos de agua durante la estación seca. Reconocerlos es la diferencia entre la vida y la muerte en esa región.

> [!info] 📊 ESPECIES DE SUCULENTAS — SIERRA ECUATORIANA SECA
> 
> |Especie|Nombre común|Región|Agua disponible|Técnica de extracción|
> |---|---|---|---|---|
> |_Opuntia_ spp.|Tuna / Nopal|Valles secos interandinos|Alta|Cortar paleta, pelar, machacar, exprimir|
> |_Cereus_ spp.|Cactus columnar|Loja, Santa Elena|Media-Alta|Cortar sección, machacar interior, exprimir|
> |_Agave americana_|Cabuya / Agave|Sierra seca generalizada|Alta|Cortar penca basal, machacar fibra, exprimir|
> |_Echinopsis_ spp.|Cactus erizo|Chimborazo, Bolívar|Baja-Media|Solo emergencia — interior acuoso|
> |_Furcraea_ spp.|Cabuya blanca|Sierra media|Media|Similar al agave|

**Técnica de extracción por especie:**

> [!tip] 🔨 EXTRACCIÓN DE CACTUS COLUMNAR
> 
> 1. Selecciona una sección del tronco de tamaño manejable (30-50 cm)
> 2. Corta horizontalmente con machete. El corte limpio expone el tejido parenquimático acuoso
> 3. Pela la corteza exterior espinosa (gruesa, verde oscuro)
> 4. El interior es una pulpa acuosa verde-blanquecina con mucílagos
> 5. Machaca la pulpa con piedra sobre superficie plana
> 6. Exprímela a través de tela en recipiente
> 7. **El líquido obtenido tiene mucílagos y azúcares vegetales** — no es agua pura pero hidrata
> 8. ⚠️ En exceso puede ser laxante por los mucílagos. Límite: 500 ml/día en emergencia

> [!tip] 🔨 EXTRACCIÓN DE AGAVE / CABUYA
> 
> 1. Selecciona una penca basal madura (verde intensa, no amarillenta)
> 2. Corta en la base con machete. Una penca grande puede pesar 2-5 kg
> 3. Secciona la penca en fragmentos de 20-30 cm
> 4. Machaca cada fragmento contra una roca con otra roca o el machete
> 5. Las fibras liberan el líquido interior
> 6. Exprime a través de tela. Rinde 200-600 ml por penca grande
> 7. Sabor ligeramente amargo — normal. Filtrar antes de consumir

> [!warning] ⚠️ ADVERTENCIAS CRÍTICAS — SUCULENTAS
> 
> - El líquido de suculentas **no es agua purificada** — contiene compuestos orgánicos
> - En exceso causa malestar gastrointestinal por mucílagos
> - **Evita cactus con savia de color** (amarilla, rojiza): puede indicar compuestos tóxicos
> - El agave fermentado (chicha de cabuya) tiene alcohol — no es una fuente hídrica

---

### 7.3 — Bambú (Todas las Regiones)

> [!tip] 🎋 EL DEPÓSITO DE AGUA MÁS SUBESTIMADO

> [!info] 📊 IDENTIFICACIÓN DE BAMBÚ JOVEN VS. MADURO
> 
> |Característica|Bambú Joven ✅|Bambú Maduro ❌|
> |---|---|---|
> |Color del tallo|Verde intenso brillante|Verde opaco, grisáceo o amarillento|
> |Textura de la pared|Suave al tacto|Rugosa, con líquenes|
> |Sonido al golpear|Sordo (relleno de agua)|Hueco y resonante|
> |Nudos|Cercanos entre sí|Separados, prominentes|
> |Interior al corte|Acuoso, húmedo|Seco o vacío|
> |Edad aproximada|<1 año|>1–2 años|

**Técnica de extracción:**

> [!tip] 🔨 EXTRACCIÓN DE AGUA DE BAMBÚ JOVEN
> 
> 1. Localiza un tallo de bambú joven (verde intenso, sonido sordo al golpear)
> 2. Haz un corte en ángulo de 45° justo por encima de un nudo
> 3. El entrenudo queda como un recipiente natural sellado por el nudo inferior
> 4. Inclina el tallo hacia un recipiente — el agua sale por el corte en ángulo
> 5. **Rendimiento por entrenudo:** 50-300 ml según especie y tamaño
> 6. Una sección de bambú joven con 4-6 entrenudos puede rendir 200-800 ml totales

> [!info] 📊 ESPECIES DE BAMBÚ EN ECUADOR Y RENDIMIENTO
> 
> |Especie|Nombre local|Región|Tamaño entrenudo|Rendimiento hídrico|
> |---|---|---|---|---|
> |_Guadua angustifolia_|Guadúa|Costa / Amazonía baja|Grande (40-60 cm)|Alto — 200-300 ml|
> |_Bambusa_ spp.|Bambú de jardín|Costa / Sierra baja|Mediano|Medio — 100-200 ml|
> |_Chusquea_ spp.|Suro / Carrizo|Sierra andina|Pequeño (10-20 cm)|Bajo — 30-80 ml|
> |_Phyllostachys_ spp.|Bambú chino (naturalizado)|Sierra media|Mediano|Medio — 80-150 ml|

> [!warning] ⚠️ BAMBÚ COMO RECIPIENTE DE ALMACENAMIENTO  
> Los entrenudos de bambú maduro (secos) son excelentes recipientes de almacenamiento para agua tratada. Córtalos entre nudos, sella el extremo inferior con barro o cera vegetal, y usa como cantimplora de campo. Capacidad: 300-800 ml por entrenudo de guadúa.

---

## 8.0 EXTRACCIÓN DE EMERGENCIA ABSOLUTA

> [!danger] 🔴 UMBRAL DE ACTIVACIÓN — LEE ESTO PRIMERO  
> Activa este protocolo **únicamente** cuando:
> 
> - No has orinado en más de 8 horas
> - La orina es color ámbar oscuro o marrón
> - Tienes mareo al ponerte de pie
> - Llevas más de 24 horas sin ingesta hídrica
> 
> **En ese umbral, cualquier fuente de agua — incluso de calidad dudosa — puede ser preferible a la deshidratación severa.** El riesgo de patógenos es diferido. El riesgo de deshidratación severa es inmediato e irreversible.

> [!info] 📊 FUENTES DE EMERGENCIA POR REGIÓN
> 
> |Región|Fuente|Obtención|Calidad|Tratamiento|
> |---|---|---|---|---|
> |**COSTA**|Coco verde|Abrir coco inmaduro|✅ Estéril|Ninguno necesario|
> |**COSTA**|Pozo de playa (zona supralitoral)|Excavar 50-200 cm tierra adentro de la marea alta|⚠️ Salobre|Destilar o filtrar si es dulce|
> |**COSTA**|Lluvia directa|Captar en cualquier superficie limpia|✅ Alta|Descartar primeros 5 min|
> |**SIERRA**|Rocío matutino 04:00-07:00h|Trapo sobre vegetación y piedras, exprimir|✅ Limpio|Mínimo|
> |**SIERRA**|Suelo húmedo excavado|Excavar 30-60 cm en zona de vegetación activa|⚠️ Media|Filtrar + desinfectar|
> |**SIERRA**|Suculentas y cactus|Ver §7.2|⚠️ Orgánicos|Filtrar|
> |**AMAZONÍA**|Lianas seguras|Ver §7.1|✅ Relativamente limpio|Filtrar si es posible|
> |**AMAZONÍA**|Bromeliáceas grandes|Inclinar roseta sobre recipiente|⚠️ Orgánicos|Filtrar siempre|
> |**AMAZONÍA**|Bambú joven|Ver §7.3|✅ Buena|Mínimo|
> |**TODAS**|Transpiración vegetal|Ver §5.3|✅ Alta|Mínimo|

---

## 9.0 SEGURIDAD Y TROUBLESHOOTING

> [!danger] 🔴 EL PUNTO DE NO RETORNO — INTOXICACIÓN HÍDRICA ACTIVA  
> Si tras consumir agua tratada aparecen en las primeras 6-24 horas: diarrea acuosa profusa, vómito incoercible, fiebre alta, ictericia o sangre en heces:
> 
> 1. Suspender consumo de esa fuente para toda la comunidad
> 2. Iniciar SRO: 1L agua + 8 cucharaditas azúcar + 1 cucharadita sal
> 3. Elevar nivel de tratamiento de la fuente
> 4. Aislar los casos — contaminación fecal puede propagarse

> [!info] 📊 TABLA MAESTRA DE RESOLUCIÓN DE PROBLEMAS
> 
> |Síntoma observado|Diagnóstico probable|Acción correctiva|
> |---|---|---|
> |Agua filtrada sigue turbia|Arena colmatada o carbón agotado|Renovar capas del filtro; aumentar sedimentación|
> |Agua clara pero con olor a tierra|Geosmina (generalmente no patogénica)|Renovar carbón; generalmente inocuo|
> |Agua con sabor metálico persistente|Hierro, manganeso o ceniza volcánica|Segunda capa de carbón; descartar si hay fumarolas|
> |SODIS aplicado y persiste diarrea|Nubosidad insuficiente o turbidez alta|Ebullición; pre-filtrar mejor antes de SODIS|
> |Flujo del filtro detenido|Colmatación por limo|Retrolavado o renovación de arena|
> |Destilador solar sin producción|Suelo seco o sello deficiente|Re-excavar en zona húmeda; sellar bordes|
> |Agua de cal con sabor amargo extremo|pH demasiado alto (>12)|Dilución 1:1; reposar 2h más al aire|
> |Liana sin producción|Especie equivocada o estación seca|Cambiar liana; verificar ausencia de látex|
> |Diarrea grasa 3-7 días, sin fiebre|Giardia crónica probable|Ajo machacado 3 dientes/día; SRO; revisar filtro|
> |Diarrea con sangre + fiebre alta|Shigella o ameba invasiva|SRO agresivo; aislamiento; fuente comprometida|
> |Pozo de drenaje sin agua tras 4 horas|Napa freática muy profunda o suelo impermeable|Mover sitio siguiendo indicadores de §3.1|
> |Bambú interior seco|Tallo maduro, no joven|Buscar tallos más verdes y brillantes|
> |Destilación térmica produce poco|Fuga de vapor en el sistema|Revisar sellado de tapa y conexión de tubo|

---

## 10.0 ADAPTACIÓN GEOGRÁFICA POR BIOMA ECUATORIANO

> [!abstract] 🗺️ DOCTRINA DE ADAPTACIÓN REGIONAL  
> Las tres regiones de Ecuador no son bloques homogéneos. Dentro de cada una existen sub-biomas con disponibilidad hídrica radicalmente diferente. Un protocolo que no distingue entre el bosque seco de Santa Elena y el bosque húmedo de Esmeraldas — ambos en la Costa — puede ser letal.

> [!note] 📊 MAPA DE BIOMAS Y DISPONIBILIDAD HÍDRICA
> 
> 
> 
> ```mermaid
> graph TD
>     subgraph COSTA ["🌊 REGIÓN COSTA"]
>         C1[Bosque Húmedo\nNoroccidental\nEsmeraldas] -->|Alta disponibilidad| CA[Ríos permanentes\nLluvia abundante\nVegetación densa]
>         C2[Bosque Seco\nManabí / Santa Elena] -->|CRÍTICO| CB[Solo garúa\nen estación seca\nPozos salobres]
>         C3[Manglar\nEsteros] -->|Salino| CC[Solo destilación\nNunca consumo directo]
>         C4[Costa inundable\nGuayas] -->|Riesgo alto| CD[Post-inundación:\nTriple tratamiento]
>     end
> 
>     subgraph SIERRA ["🏔️ REGIÓN SIERRA"]
>         S1[Bosque Andino\nHúmedo 1500-3000m] -->|Media-Alta| SA[Ríos activos\nManantiales\nNeblina frecuente]
>         S2[Valles Secos\nInterandinos] -->|CRÍTICO| SB[Agua escasa\nSuculentas\nPozos profundos]
>         S3[Páramo\n3000-4500m] -->|Media| SC[Lagunas\nNeblina\nEbullición extendida]
>         S4[Zona Volcánica\nActiva] -->|PELIGROSO| SD[Fluoruros\nÁcidos\nProtocolo especial]
>     end
> 
>     subgraph AMAZONIA ["🌿 REGIÓN AMAZONÍA"]
>         A1[Bosque de\nTierra Firme] -->|Alta| AA[Ríos blancos\nBuen tratamiento\nLianas disponibles]
>         A2[Bosque Inundable\nVárzea] -->|Alta riesgo| AB[Agua de inundación\nTriple tratamiento\nLeptospira]
>         A3[Bosque de\nMoretales] -->|Alta| AC[Palmas acuíferas\nRíos negros\nAlcalinizar]
>         A4[Bosque de\nEstribaciones] -->|Muy alta| AD[Neblina permanente\nCaptar niebla\nExcelente calidad]
>     end
> 
>     style COSTA fill:#1a4a6b,color:#fff
>     style SIERRA fill:#4a3a1a,color:#fff
>     style AMAZONIA fill:#1a4a2a,color:#fff
> ```

### 10.1 — Costa: Doctrina Hídrica por Sub-bioma

> [!tip] 🌊 COSTA — REGLAS POR SUB-BIOMA

> [!info] 📊 BOSQUE HÚMEDO NOROCCIDENTAL (Esmeraldas, norte de Manabí)
> 
> **Amenaza dominante:** Contaminación biológica en ríos con alta carga orgánica  
> **Estacionalidad:** Lluvia casi todo el año — captación pluvial es fuente primaria  
> **Fuentes disponibles:** Ríos, lluvia, transpiración vegetal abundante, lagunas costeras  
> **Protocolo base:** Filtro multi-etapa + ebullición. Moringa ampliamente disponible como coagulante  
> **Alerta especial:** Leptospira presente todo el año por humedad constante — protección dérmica siempre

> [!danger] 🔴 BOSQUE SECO (Manabí central, Santa Elena, sur de Esmeraldas)
> 
> **Amenaza dominante:** Escasez absoluta en estación seca (junio-noviembre)  
> **Solución prioritaria en estación seca:** La garúa (neblina costera) es la **única fuente natural disponible** en muchas zonas. Sin trampa de niebla, no hay agua.  
> **Fuentes disponibles:** Garúa, pozos someros (verificar salinidad), cactus y suculentas costeras, agua de lluvia en estación húmeda  
> **Protocolo base:** Trampa de niebla como instalación permanente + colector solar + destilación de agua salobre si hay pozos  
> **Regla de Santa Elena:** Cualquier agua de pozo a menos de 5 km del litoral en zona baja debe considerarse salobre hasta verificación. Destilar por defecto.

> [!danger] 🔴 MANGLAR Y ESTEROS
> 
> **Amenaza dominante:** Salinidad de 3.5% — letal en consumo sostenido  
> **Regla absoluta:** Nunca consumir agua de estero o manglar sin destilación completa  
> **Fuente alternativa cercana:** En los esteros existen islas de vegetación con agua dulce subterránea superficial. Buscar zona con vegetación no halófita (sin adaptaciones al salitre: hojas brillantes cerosas, raíces aéreas de mangle).  
> **Protocolo base:** Destilador solar de fosa obligatorio. Colector solar de condensación como complemento nocturno.

> [!warning] ⚠️ COSTA INUNDABLE (Guayas, Los Ríos, El Oro en temporada)
> 
> **Post-inundación:** El agua de inundación concentra aguas negras, suelos contaminados y cadáveres de animales. Cóctel patogénico de máxima densidad.  
> **Protocolo obligatorio:** Sedimentación 48h + Filtro multi-etapa + Ebullición + Desinfección alcalina  
> **Leptospira:** En agua de inundación costera, la probabilidad de Leptospira es muy alta. **Protección dérmica completa** antes de cualquier contacto con el agua, incluso para lavado.

---

### 10.2 — Sierra: Doctrina Hídrica por Sub-bioma

> [!tip] 🏔️ SIERRA — REGLAS POR SUB-BIOMA

> [!info] 📊 BOSQUE ANDINO HÚMEDO (1.500-3.000 msnm)
> 
> **Disponibilidad:** Alta — ríos activos, manantiales, neblina frecuente  
> **Amenaza dominante:** Giardia y coliformes por ganadería histórica en las cuencas  
> **Fuentes disponibles:** Manantiales (mejor calidad), ríos (tratar siempre), neblina (trampa), lluvia  
> **Protocolo base:** Manantial en cabecera de quebrada + ebullición con corrección de altitud  
> **Señal de manantial limpio:** Musgo verde intenso en la roca alrededor de la salida de agua, sin olor, temperatura fresca constante

> [!danger] 🔴 VALLES INTERANDINOS SECOS (Chota, Guayllabamba, Jubones, Catamayo)
> 
> **Disponibilidad:** CRÍTICA en estación seca (junio-septiembre)  
> **Amenaza dominante:** Escasez absoluta + agua de acequia con agroquímicos históricos  
> **Fuentes disponibles:** Pozos artesanales profundos (2-10m), suculentas y cactus, agua de acequia (desconfiar por agroquímicos)  
> **Protocolo base:** Pozo de drenaje como instalación prioritaria + extracción de suculentas + colector solar nocturno  
> **Alerta de agroquímicos:** El agua de acequia en valles con historia agrícola intensa puede contener nitratos, fosfatos y pesticidas que no son eliminables por ebullición ni filtro artesanal. Destilar como única opción.

> [!warning] ⚠️ PÁRAMO (3.000-4.500 msnm)
> 
> **Disponibilidad:** Media — lagunas, riachuelos, neblina frecuente  
> **Amenaza dominante:** Cryptosporidium + ebullición insuficiente por altitud  
> **Fuentes disponibles:** Lagunas de páramo, riachuelos, ojos de agua en base de formaciones rocosas, neblina  
> **Protocolo base:** Ebullición extendida (15 min mínimo sobre 4.000m) + trampa de niebla permanente  
> **El rocío del páramo:** Entre 04:00-07:00h, las hojas del pajonal y las plantas del páramo acumulan rocío visible. Un trapo barriendo la vegetación puede rendir 100-300 ml en una hora. Microbiológicamente limpio.

> [!danger] 🔴 ZONA VOLCÁNICA ACTIVA (radio 50 km de Cotopaxi, Tungurahua, Sangay, Pichincha)
> 
> **En erupción activa:** No usar agua de lluvia ni ríos en trayectoria de la pluma volcánica durante 48-72 horas post-evento  
> **Contaminantes específicos:**
> 
> - **Dióxido de azufre disuelto:** pH 3-4 (agua ácida) — alcalinizar con cal antes de cualquier tratamiento
> - **Fluoruros:** Tóxicos acumulativos — **no eliminables por ebullición ni filtración estándar** — solo destilación
> - **Ceniza superfina:** Sedimentación 24-48h antes de filtrar
> 
> **Protocolo post-erupción:**
> 
> 1. Sedimentación 48h
> 2. Alcalinización con cal (neutralizar acidez)
> 3. Doble filtro con carbón intensivo
> 4. Ebullición extendida según altitud
> 5. Si hay acceso a destilación: preferir siempre por fluoruros

---

### 10.3 — Amazonía: Doctrina Hídrica por Sub-bioma

> [!tip] 🌿 AMAZONÍA — REGLAS POR SUB-BIOMA

> [!info] 📊 BOSQUE DE TIERRA FIRME (Napo, Pastaza, Morona Santiago)
> 
> **Disponibilidad:** Alta — ríos blancos permanentes, lluvia casi constante  
> **Amenaza dominante:** Alta carga de parásitos y bacterias en ríos blancos con sedimentos  
> **Protocolo base:** Sedimentación + Filtro multi-etapa + Ebullición  
> **Mantenimiento del filtro:** Renovar cada 3-5 días — la humedad del 90% pudre los medios filtrantes rápidamente  
> **Lianas disponibles:** Bejuco de agua (_Doliocarpus_) ampliamente presente — fuente de emergencia confiable

> [!warning] ⚠️ BOSQUE INUNDABLE / VÁRZEA (orillas del Napo, Pastaza en crecida)
> 
> **En período de inundación:** El bosque inundable mezcla agua de río con material del suelo del bosque  
> **Leptospira:** Probabilidad extremadamente alta — toda la fauna silvestre excreta al agua durante la inundación  
> **Protocolo obligatorio:** Triple tratamiento + protección dérmica completa  
> **Fuente alternativa:** Durante inundación, buscar zonas elevadas con pozos de emergencia o bromeliáceas en el dosel

> [!info] 📊 BOSQUE DE MORETALES (zonas bajas con palma de morete _Mauritia flexuosa_)
> 
> **Característica:** La presencia de morete indica zona permanentemente inundable — agua siempre disponible  
> **Calidad del agua:** Generalmente aguas negras con pH 3.5-5.0 (ácidas por ácidos húmicos)  
> **Protocolo base:** Alcalinizar con cal (1 cucharada por 10L) + Filtro + Ebullición  
> **La palma de morete:** Sus frutos son fuente de alimento. Las raíces no son fuente hídrica directa. El agua que rodea los moretales es la fuente a tratar.

> [!success] ✅ BOSQUE DE ESTRIBACIONES ORIENTALES (laderas orientales de los Andes, 500-2.000 msnm)
> 
> **El bioma con mejor disponibilidad hídrica de Ecuador**  
> **Característica:** Neblina permanente casi todo el año + lluvia intensa + ríos activos  
> **Protocolo base:** Trampa de niebla como fuente primaria + filtro + desinfección mínima  
> **Calidad del agua de neblina:** Excelente — no requiere desinfección química en ambiente no contaminado, solo filtración de partículas  
> **Fuentes disponibles:** Neblina (trampa), lluvia (captación directa), ríos de estribación (aguas relativamente limpias de cabecera)

> [!info] 📊 ESTACIONALIDAD HÍDRICA AMAZÓNICA
> 
> |Período|Condición|Fuente prioritaria|Riesgo principal|
> |---|---|---|---|
> |Marzo–Agosto (lluvias intensas)|Inundaciones frecuentes|Captación pluvial directa|Leptospira en zonas bajas|
> |Septiembre–Febrero (relativo seco)|Ríos en nivel normal|Ríos blancos + lianas|Parásitos en agua de río|
> |Post-lluvia intensa (48h)|Máxima turbidez de ríos|Lianas + bromeliáceas|Alta carga de sedimentos y patógenos|

---

## 11.0 TEORÍA CIENTÍFICA — LA CIENCIA DE GUERRILLA

> [!quote] 📜 POR QUÉ ESTÁ AQUÍ ESTA SECCIÓN  
> _"Si todo lo demás falla — si los materiales se acaban, si el método estándar no aplica — el conocimiento científico es tu protocolo de improvisación. Quien entiende el por qué puede construir el cómo desde cero."_

### 11.1 — El Enemigo Invisible: Mapa de Patógenos

> [!note] 📊 CLASIFICACIÓN Y ELIMINACIÓN DE PATÓGENOS HÍDRICOS
> 
> 
> 
> ```mermaid
> graph LR
>     subgraph BACTERIAS ["🦠 BACTERIAS 1-10μm"]
>         B1[Vibrio cholerae\nCosta cálida] --> BE[Eliminación:\n✅ Ebullición\n✅ SODIS\n✅ Cal pH>9]
>         B2[Leptospira\nInundaciones] --> BE
>         B3[E. coli / Salmonella\nRíos contaminados] --> BE
>     end
> 
>     subgraph VIRUS ["🔬 VIRUS 0.02-0.3μm"]
>         V1[Hepatitis A\nVía fecal-oral] --> VE[Eliminación:\n✅ Ebullición\n✅ SODIS\n✅ Cal\n❌ Filtro artesanal]
>         V2[Norovirus\nAgua estancada] --> VE
>         V3[Rotavirus\nAguas negras] --> VE
>     end
> 
>     subgraph PROTOZOOS ["🧫 PROTOZOOS — Quistes resistentes"]
>         P1[Giardia lamblia\nRíos de montaña] --> PE[Eliminación:\n✅ Ebullición\n✅ Filtro ≤1μm\n❌ Cloro\n❌ Cal]
>         P2[Cryptosporidium\nEl más resistente] --> PE2[Eliminación:\n✅ Ebullición prolongada\n❌ Casi todo lo demás]
>         P3[Entamoeba\nRíos contaminados] --> PE
>     end
> 
>     style BACTERIAS fill:#8B0000,color:#fff
>     style VIRUS fill:#00008B,color:#fff
>     style PROTOZOOS fill:#4B0082,color:#fff
> ```

> [!example] 🖼️ IMAGEN 8 — CUATRO MECANISMOS CIENTÍFICOS DE PURIFICACIÓN  
> **Ubicación:** Al inicio de §11.0  
> **Por qué:** Los mecanismos moleculares (UV-A dañando ADN, osmosis, turbidez bloqueando UV, ebullición en altitud) son abstractos pero fundamentales para improvisar. Una infografía los hace intuitivos.
> 
> **Prompt Midjourney / DALL-E:**  
> _"Four-panel scientific infographic in survival manual style, dark navy background, Spanish labels, Ecuador context. Panel 1 'Turbidez protege patógenos': microscopic view showing bacteria hiding inside clay particle clusters, UV rays blocked by particles before reaching bacteria, arrows showing blockage. Panel 2 'Agua salina mata por osmosis': cell membrane diagram showing water molecules moving OUT of body cells toward high-concentration salt solution, arrows showing osmosis direction, kidneys shown struggling. Panel 3 'Ebullición en altitud': mountain cross-section with altitude markers (500m to 4500m), water boiling at lower temperatures shown with thermometers, bacteria surviving at lower temperatures with countdown timer. Panel 4 'UV-A destruye ADN en SODIS': PET bottle cross-section, UV rays entering, hitting bacteria DNA strand, creating thymine dimer bond shown as molecular link, bacteria shown unable to divide with X symbol. Each panel self-contained, bright accent colors, photorealistic scientific illustration style."_

---

### 11.2 — Bioquímica de la Deshidratación

> [!example] 🖼️ IMAGEN 9 — SIGNO DE TURGENCIA CUTÁNEA  
> **Ubicación:** Antes de la tabla de progresión de deshidratación  
> **Por qué:** Es el único diagnóstico clínico de campo sin instrumentos. Sin imagen, el lector no sabe exactamente dónde pellizcar ni cómo leer el resultado.
> 
> **Prompt Midjourney / DALL-E:**  
> _"Medical field guide illustration showing skin turgor test for dehydration assessment without instruments. Three-panel comparison. Panel 1 labeled 'HIDRATADO — Normal': hand pinching skin on back of another hand, skin immediately returning flat. Time indicator: '<1 segundo'. Green checkmark. Panel 2 labeled 'DESHIDRATACIÓN MODERADA — Actuar': same test, skin fold remaining raised 2-3 seconds, partially elevated. Yellow warning. Time: '2-3 segundos'. Panel 3 labeled 'DESHIDRATACIÓN SEVERA — EMERGENCIA': skin fold clearly elevated, tent-like, persisting >5 seconds. Red emergency symbol. Time: '>5 segundos'. Exact pinch location shown with circle annotation on dorsum of hand. Spanish labels throughout. Clean medical illustration on neutral background, realistic skin tones, survival handbook format."_

> [!info] 📊 PROGRESIÓN DE LA DESHIDRATACIÓN — SEÑALES Y UMBRALES
> 
> |Nivel|Pérdida de peso en agua|Señales observables|Capacidad de decisión|Acción|
> |---|---|---|---|---|
> |Leve|1–2%|Sed, orina amarilla|✅ Normal|Hidratar normalmente|
> |Moderada|3–5%|Orina ámbar, boca seca, fatiga, mareo postural|⚠️ Reducida|Hidratar urgente, reducir actividad|
> |Severa|6–8%|Orina marrón o ausente, confusión, taquicardia|❌ Comprometida|Emergencia — agua inmediata aunque sea dudosa|
> |Crítica|>9%|Sin elasticidad en piel, delirio, colapso|❌ Nula|Irreversible sin intervención médica|

> [!danger] 🔴 EL BUCLE MORTAL  
> En deshidratación severa, la función cognitiva se deteriora justo cuando el superviviente más necesita pensar claramente. Este es el argumento más fuerte para hidratarse preventivamente. **Nunca llegues al umbral severo.**

---

### 11.3 — Física del Agua en Condiciones Extremas

> [!note] 📊 FÍSICA DE LA EBULLICIÓN EN ALTITUD
> 
> 
> 
> ```mermaid
> xychart-beta
>     title "Temperatura de Ebullición vs. Altitud en Ecuador"
>     x-axis ["0m", "500m", "1000m", "1500m", "2000m", "2500m", "3000m", "3500m", "4000m", "4500m"]
>     y-axis "Temperatura °C" 78 --> 102
>     line [100, 98.3, 96.7, 95.1, 93.4, 91.8, 90.2, 88.6, 86.9, 85.3]
> ```

> [!info] 📊 POR QUÉ CADA MÉTODO FUNCIONA — REFERENCIA RÁPIDA
> 
> |Método|Mecanismo activo|Lo que elimina|Lo que NO elimina|
> |---|---|---|---|
> |**Ebullición**|Temperatura letal + tiempo|Todo — bacterias, virus, protozoos|Compuestos químicos, metales, sal|
> |**SODIS**|UV-A daña ADN microbiano + temperatura|Bacterias, virus, Giardia|Cryptosporidium parcial, químicos, sal|
> |**Filtro artesanal**|Retención mecánica + adsorción en carbón|Sedimentos, partículas, compuestos orgánicos|Virus, sales, metales pesados disueltos|
> |**Cal / Ceniza**|pH >11 destruye membranas celulares|Bacterias, virus|Cryptosporidium, metales, sal|
> |**Moringa**|Floculación electrostática|Sedimentos, bacterias asociadas a partículas|Virus libres, químicos disueltos|
> |**Destilación**|Separación por cambio de estado|Todo lo que no se evapora (sales, metales, patógenos)|Compuestos volátiles (solventes, algunos pesticidas)|
> |**Carbón activado**|Adsorción en superficie porosa|Compuestos orgánicos, cloro, mejora sabor|Patógenos biológicos (no los mata), sales|

---

### 11.4 — Mecánica de los Métodos Artesanales

> [!tip] ⚗️ EL SCHMUTZDECKE — EL FILTRO VIVO  
> El fenómeno más poderoso del filtro artesanal ocurre después de 1-3 semanas de operación: en la capa superior de arena se desarrolla el **schmutzdecke** — una comunidad de microorganismos no patogénicos que compiten activamente con los patógenos que entran al filtro, producen bacteriocinas (antibióticos naturales) y directamente fagocitan bacterias patogénicas. Un filtro maduro puede ser **10 veces más eficaz** que uno nuevo.

> [!tip] 🌿 LA MORINGA — PROTEÍNA QUE LIMPIA AGUA  
> Las semillas de Moringa oleífera contienen proteínas catiónicas (polipéptido MO2.1) con carga eléctrica positiva. Las partículas coloidales en suspensión tienen carga negativa. La atracción electrostática forma puentes entre partículas — floculación — que precipitan al fondo arrastrando hasta 90-99% de la carga bacteriana asociada a sedimentos. **No es un desinfectante — es un pre-tratamiento brillante.**

> [!tip] 🌵 POR QUÉ LOS CACTUS ALMACENAN AGUA  
> El tejido parenquimático de los cactus y suculentas es altamente especializado: células con vacuolas gigantes que pueden ocupar hasta el 90% del volumen celular, rodeadas de mucílagos que evitan la pérdida de agua por evaporación. El mucílago — un polisacárido complejo — es lo que da al líquido extraído su textura ligeramente viscosa y su efecto laxante leve en exceso. Es agua biológicamente pura del punto de vista hídrico, pero lleva consigo los compuestos de la planta.

---

## 12.0 TABLAS Y CHECKLISTS OPERATIVOS

### 12.1 — Tabla Maestra de Fuentes Hídricas por Región

> [!info] 📊 FUENTES HÍDRICAS — ECUADOR COMPLETO
> 
> |Región|Sub-bioma|Fuente|Viabilidad|Amenaza primaria|Método prioritario|
> |---|---|---|---|---|---|
> |Costa|Bosque húmedo noroccidental|Río|⚠️|Coliformes / Vibrio|Filtro + Ebullición|
> |Costa|Bosque húmedo noroccidental|Lluvia|✅|Acidez inicial 5 min|Descartar primeros 5 min|
> |Costa|Bosque seco|Garúa|✅|Escasez|Trampa de niebla|
> |Costa|Bosque seco|Pozo somero|⚠️|Salinidad posible|Verificar + destilar si salino|
> |Costa|Manglar / Estero|Agua de estero|❌|Salinidad 3.5%|Destilación obligatoria|
> |Costa|Costa inundable|Agua de inundación|❌❌|Cóctel patogénico total|Triple tratamiento|
> |Sierra|Bosque andino húmedo|Manantial de cabecera|✅|Giardia|Ebullición|
> |Sierra|Bosque andino húmedo|Río andino|⚠️|Coliformes / Giardia|Filtro + Ebullición|
> |Sierra|Valle seco interandino|Pozo artesanal|⚠️|Agroquímicos / Nitratos|Destilación|
> |Sierra|Valle seco interandino|Suculentas|✅ emergencia|Mucílagos en exceso|Exprimir + filtrar|
> |Sierra|Páramo|Laguna|⚠️|Cryptosporidium|Ebullición 15 min|
> |Sierra|Páramo|Neblina|✅|Escasez|Trampa de niebla|
> |Sierra|Zona volcánica|Río post-erupción|❌|Fluoruros / pH ácido|Descartar o destilar|
> |Amazonía|Tierra firme|Río aguas blancas|⚠️|Parásitos / sedimentos|Sedimentación + Filtro + Ebullición|
> |Amazonía|Tierra firme|Liana segura|✅|Especie equivocada|Identificación previa|
> |Amazonía|Bosque inundable|Agua de inundación|❌❌|Leptospira / cóctel|Triple tratamiento|
> |Amazonía|Moretales|Río aguas negras|⚠️|pH 3.5–5.0 ácido|Alcalinización + Filtro + Ebullición|
> |Amazonía|Estribaciones orientales|Neblina|✅|Escasez en época seca|Trampa de niebla|
> |Amazonía|Estribaciones orientales|Lluvia|✅|Contaminación de follaje|Colectar lejos de árboles|

---

### 12.2 — Tabla de Decisión Operativa

> [!info] 📊 ÁRBOL DE DECISIÓN — RECURSOS DISPONIBLES → MÉTODO ÓPTIMO
> 
> |Recursos disponibles|Altitud|Tipo de agua / Escenario|Método recomendado|Tiempo total|
> |---|---|---|---|---|
> |Olla + fuego|<2.500 msnm|Cualquiera|Filtrar + Hervir 2-3 min|1–2 h|
> |Olla + fuego|2.500–4.000 msnm|Cualquiera|Filtrar + Hervir 8-10 min|1–2 h|
> |Olla + fuego|>4.000 msnm|Cualquiera|Filtrar + Hervir **15 min**|2–3 h|
> |Botella PET + sol directo|Costa / Sierra baja|Filtrada y clara|SODIS 6 horas|6 h|
> |Botella PET + cielo parcial|Amazonía / nublado|Filtrada y clara|SODIS 2 días o ebullición|48 h|
> |Solo plástico + sol + suelo húmedo|Cualquiera|Salina o química|Destilador de fosa|6–10 h|
> |Cal o ceniza disponible|Cualquiera|Clara o pre-filtrada|Alcalinización + 2.5h reposo|3 h|
> |Moringa + filtro + sol|Costa / Amazonía|Turbia, sin fuego|Floculación + Filtro + SODIS|8–10 h|
> |Solo vegetación + suelo|Páramo / garúa costera|Sin fuente visible|Trampa de niebla + colector solar|4–8 h|
> |Solo vegetación|Amazonía densa|Sin fuente visible|Lianas + Bromeliáceas|1–3 h|
> |Zona seca de Sierra|Valle interandino seco|Sin agua superficial|Pozo de drenaje + suculentas|2–4 h excavación|
> |Nada — emergencia absoluta|Costa|Sin nada|Coco verde + pozo de playa|30–60 min|
> |Nada — emergencia absoluta|Sierra seca|Sin nada|Rocío + agave + suelo húmedo|1–3 h|
> |Nada — emergencia absoluta|Amazonía|Sin nada|Lianas seguras + bambú joven|30 min|

---

### 12.3 — Tabla de Necesidades Hídricas por Perfil

> [!info] 📊 CONSUMO MÍNIMO VITAL — POR PERFIL FISIOLÓGICO
> 
> |Perfil|Condición|Mínimo diario|Señal de alarma|Señal crítica|
> |---|---|---|---|---|
> |Adulto sano|Reposo, temperatura moderada|2.0 L|Orina ámbar / 8h sin orinar|Mareo, confusión|
> |Adulto sano|Trabajo físico / calor extremo|4.0–6.0 L|Calambres musculares|Taquicardia|
> |Adulto sano|Sierra fría >3.000 msnm|3.0–4.0 L|Labios secos, somnolencia|Hipotermia + deshidratación|
> |Niño 5-12 años|Actividad normal|1.5–2.0 L|Irritabilidad|Sin lágrimas al llorar|
> |Niño <5 años|Cualquier condición|1.0–1.5 L|**Prioridad absoluta de reserva**|Emergencia pediátrica|
> |Embarazada|Cualquier condición|3.0–3.5 L|Contracciones prematuras|Emergencia obstétrica|
> |Adulto con fiebre o herida|Infección activa|+1.0–1.5 L adicional|Fiebre ≥38.5°C sin sudoración|Sepsis|
> |Anciano ≥65 años|Cualquier condición|2.5 L mínimo|Confusión súbita|Insuficiencia renal|

> [!info] 📊 SEÑALES DE CONTAMINACIÓN HÍDRICA Y RESPUESTA SIN MEDICAMENTOS
> 
> |Síntoma y patrón|Patógeno probable|Tiempo aparición|Acción de campo|
> |---|---|---|---|
> |Diarrea acuosa sin sangre ni fiebre|Giardia / Rotavirus|24–72h|SRO: 1L agua + 8 cdtas azúcar + 1 cdta sal|
> |Diarrea con sangre + fiebre >38°C|Salmonella / Shigella|12–48h|SRO + aislar fuente + elevar tratamiento|
> |Ictericia + fiebre + dolor en pantorrillas|Leptospira|2–30 días|Reposo. SRO. Notificar comunidad.|
> |Vómito projectile + diarrea sin fiebre alta|Cólera / Norovirus|6–24h|SRO 500 ml/h. Aislamiento estricto.|
> |Diarrea grasa + flatulencia crónica|Giardia crónica|1–3 semanas|Ajo machacado 3 dientes/día. SRO.|
> |Diarrea profusa sin respuesta a tratamiento|Cryptosporidium probable|1–12 días|Solo SRO. Ebullición máxima.|

---

### 12.4 — Checklist de Validación y Almacenamiento

> [!success] ✅ BLOQUE A — EVALUACIÓN SENSORIAL DEL AGUA TRATADA
> 
> - [ ]  Visualmente clara (puedes leer texto a través de 10 cm de agua en recipiente)
> - [ ]  Sin olor a sulfuro, cloacas, metálico o químico artificial
> - [ ]  Sin sabor marcadamente salado, amargo extremo o metálico persistente
> - [ ]  Sin película iridiscente o espuma estacionaria en la superficie
> - [ ]  Sin partículas visibles en suspensión

> [!success] ✅ BLOQUE B — VALIDACIÓN DEL SISTEMA DE FILTRACIÓN
> 
> - [ ]  Se descartaron los primeros 2 litros del filtro nuevo o regenerado
> - [ ]  El flujo es constante y moderado (ni bypass rápido ni detenido)
> - [ ]  El filtro fue renovado en los últimos 5 días (Amazonía) o 15 días (otras regiones)
> - [ ]  No hay olor a putrefacción en el cuerpo del filtro
> - [ ]  Las capas están en orden correcto sin mezcla entre ellas

> [!success] ✅ BLOQUE C — CONFIRMACIÓN DEL MÉTODO DE DESINFECCIÓN
> 
> - [ ]  **Ebullición:** ¿Hervor vigoroso de superficie el tiempo correcto según altitud?
> - [ ]  **SODIS:** ¿Sol directo suficiente? ¿Tiempo completo? ¿Agua clara antes de exponer?
> - [ ]  **Alcalina:** ¿Tiempo de contacto mínimo 30 min? ¿Reposo 2h al aire?
> - [ ]  En todos los casos: ¿El agua fue filtrada antes de desinfectar?

> [!success] ✅ BLOQUE D — VALIDACIÓN DE ALMACENAMIENTO
> 
> - [ ]  Recipiente enjuagado con agua tratada caliente
> - [ ]  Recipiente cerrado o sellado (tela atada, corcho, tapón, cera)
> - [ ]  Almacenado a la sombra, fuera del alcance de insectos y roedores
> - [ ]  Marcado con tiempo de tratamiento (muesca, línea, nudo)
> - [ ]  Se consumirá en máximo 24h (Costa/Amazonía) o 48h (Sierra fría)
> - [ ]  El cazo de extracción está limpio y es de uso exclusivo para el agua

> [!danger] 🔴 SI ALGÚN ÍTEM DEL BLOQUE C FALLA  
> No declares el agua segura. Identifica la fase de falla en §9.0. Reinicia desde esa fase. El agua que no pasa la validación no es agua — es un riesgo con apariencia de agua.

---

### 12.5 — Índice de Imágenes Operativas

> [!info] 🖼️ REGISTRO COMPLETO DE ACTIVOS VISUALES
> 
> |ID|Ubicación en el documento|Descripción|Criticidad|
> |---|---|---|---|
> |IMG-01|§3.1 — Indicadores naturales|Flora y fauna indicadora por región|🔴 Alta|
> |IMG-02|§4.1 — Evaluación sensorial|Comparativa 6 muestras de agua|🔴 Alta|
> |IMG-03|§4.1 — Evaluación olfativa|Técnica correcta vs. incorrecta|🔴 Alta|
> |IMG-04|§4.3 — Filtración multi-etapa|Filtro de bambú con capas y texturas|🟡 Media|
> |IMG-05|§5.5 — Destilador solar de fosa|Corte transversal completo|🟡 Media|
> |IMG-06|§6.0 — Desinfección Método 1|Tres estadios de ebullición|🔴 Alta|
> |IMG-07|§7.1 — Lianas y bejucos|Liana segura vs. tóxica|🔴 Crítica|
> |IMG-08|§11.0 — Teoría científica|Cuatro mecanismos de purificación|🟡 Media|
> |IMG-09|§11.2 — Bioquímica deshidratación|Signo de turgencia cutánea|🔴 Alta|