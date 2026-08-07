---

tipo: configuracion
descripcion: Índice maestro del Manual de Campo C-L1
fecha_actualizacion: 2025-01-15

bibliografia_detectada:
---

# Configuración del Índice Maestro

```dataview
TABLE WITHOUT ID
  key as "Campo",
  value as "Valor"
FROM ""
WHERE file.name = this.file.name
LIMIT 0
````

## Datos del Proyecto (YAML para el Script)



```YAML
proyecto:
  nombre: "Manual de Campo C-L1"
  version: "2.0 Reestructurada"
  total_documentos_esperados: 909

volumenes:
  0:
    nombre: "Introducción y Kit de Inicio"
    capitulos: ["INTRO", "KIR"]
  1:
    nombre: "Fundamentos y Producción de Alimentos"
    capitulos: ["0", "1", "2", "3", "4", "4-A", "4-B", "4-C", "5", "6", "6-B", "6-C", "7", "8", "9", "10"]
  2:
    nombre: "Salud, Tecnología y Sociedad"
    capitulos: ["11", "12", "13", "14", "15", "16", "17", "18", "19"]
  3:
    nombre: "Resiliencia Regional"
    capitulos: ["20", "21", "22", "23", "24", "25", "26", "27", "28", "29"]
  A:
    nombre: "Apéndice - Base de Conocimiento"
    capitulos: ["CON"]

capitulos:
  INTRO:
    nombre: "Introducción al Manual"
    total: 4
    prioridad: "MEDIA"
    volumen: 0
  KIR:
    nombre: "Kit de Inicio Rápido - Primeras 72 Horas"
    total: 9
    prioridad: "CRITICA"
    volumen: 0
  "0":
    nombre: "Cambio de Mentalidad"
    total: 10
    prioridad: "ALTA"
    volumen: 1
  "1":
    nombre: "El Suelo"
    total: 13
    prioridad: "ALTA"
    volumen: 1
  "2":
    nombre: "El Agua"
    total: 19
    prioridad: "CRITICA"
    volumen: 1
  "3":
    nombre: "Diseño del Huerto"
    total: 7
    prioridad: "MEDIA"
    volumen: 1
  "4":
    nombre: "El Ciclo de Cultivo"
    total: 7
    prioridad: "ALTA"
    volumen: 1
  "4-A":
    nombre: "Cultivos Autóctonos Andinos"
    total: 15
    prioridad: "ALTA"
    volumen: 1
  "4-B":
    nombre: "Cultivos Tropicales de Subsistencia"
    total: 9
    prioridad: "ALTA"
    volumen: 1
  "4-C":
    nombre: "Árboles y Frutales de Subsistencia"
    total: 9
    prioridad: "MEDIA"
    volumen: 1
  "5":
    nombre: "Semillas"
    total: 6
    prioridad: "ALTA"
    volumen: 1
  "6":
    nombre: "Conservación de Alimentos"
    total: 84
    prioridad: "CRITICA"
    volumen: 1
  "6-B":
    nombre: "El Arte del Lechero (Lácteos)"
    total: 26
    prioridad: "ALTA"
    volumen: 1
  "6-C":
    nombre: "El Arte del Fermentista"
    total: 12
    prioridad: "ALTA"
    volumen: 1
  "7":
    nombre: "Micro-ganadería y Producción Animal"
    total: 98
    prioridad: "CRITICA"
    volumen: 1
  "8":
    nombre: "Gestión de Plagas y Enfermedades"
    total: 6
    prioridad: "MEDIA"
    volumen: 1
  "9":
    nombre: "Seguridad y Defensa"
    total: 5
    prioridad: "MEDIA"
    volumen: 1
  "10":
    nombre: "Salud y Medicina (Introducción)"
    total: 9
    prioridad: "ALTA"
    volumen: 1
  "11":
    nombre: "Salud y Medicina de Resiliencia (Completo)"
    total: 72
    prioridad: "CRITICA"
    volumen: 2
  "12":
    nombre: "Energía y Tecnología Apropiada"
    total: 38
    prioridad: "ALTA"
    volumen: 2
  "13":
    nombre: "Refugio, Comunidad y Organización"
    total: 29
    prioridad: "ALTA"
    volumen: 2
  "14":
    nombre: "Habilidades de Supervivencia"
    total: 25
    prioridad: "ALTA"
    volumen: 2
  "15":
    nombre: "Química Aplicada y de Resiliencia"
    total: 28
    prioridad: "MEDIA"
    volumen: 2
  "16":
    nombre: "Refugios de Emergencia"
    total: 9
    prioridad: "ALTA"
    volumen: 2
  "17":
    nombre: "Bioquímica Aplicada"
    total: 10
    prioridad: "MEDIA"
    volumen: 2
  "18":
    nombre: "Organización y Gestión Comunitaria"
    total: 6
    prioridad: "MEDIA"
    volumen: 2
  "19":
    nombre: "Sistema de Gestión Operativa Integral"
    total: 16
    prioridad: "MEDIA"
    volumen: 2
  "20":
    nombre: "Gestión de Desastres Naturales"
    total: 36
    prioridad: "CRITICA"
    volumen: 3
  "21":
    nombre: "Transporte y Movilidad"
    total: 32
    prioridad: "ALTA"
    volumen: 3
  "22":
    nombre: "Comunicaciones de Resiliencia"
    total: 23
    prioridad: "ALTA"
    volumen: 3
  "23":
    nombre: "Producción Textil y Vestimenta"
    total: 32
    prioridad: "MEDIA"
    volumen: 3
  "24":
    nombre: "Cerámica y Contenedores"
    total: 27
    prioridad: "MEDIA"
    volumen: 3
  "25":
    nombre: "Recursos Específicos por Bioma"
    total: 20
    prioridad: "ALTA"
    volumen: 3
  "26":
    nombre: "Producción de Aceites y Grasas"
    total: 22
    prioridad: "MEDIA"
    volumen: 3
  "27":
    nombre: "Economía de Resiliencia"
    total: 14
    prioridad: "MEDIA"
    volumen: 3
  "28":
    nombre: "Transmisión del Conocimiento"
    total: 16
    prioridad: "MEDIA"
    volumen: 3
  "29":
    nombre: "Cohesión Social en Crisis"
    total: 21
    prioridad: "ALTA"
    volumen: 3
  CON:
    nombre: "Conceptos Fundamentales"
    total: 100
    prioridad: "MEDIA"
    volumen: "A"

tipos_documento:
  PC:
    nombre: "Protocolo de Campo"
    color: "#8b5cf6"
    icono: "🔷"
  NPE:
    nombre: "Nota de Procedimiento Específico"
    color: "#3b82f6"
    icono: "📘"
  NTA:
    nombre: "Nota Técnica Auxiliar"
    color: "#10b981"
    icono: "📗"
  NTAG:
    nombre: "Nota Técnica de Análisis General"
    color: "#f59e0b"
    icono: "📙"
  NTR:
    nombre: "Nota Técnica de Referencia"
    color: "#06b6d4"
    icono: "📋"
  CON:
    nombre: "Concepto Fundamental"
    color: "#6366f1"
    icono: "💡"
  KIR:
    nombre: "Kit de Inicio Rápido"
    color: "#dc2626"
    icono: "🚨"
  INTRO:
    nombre: "Introducción"
    color: "#059669"
    icono: "📖"
  PC-T:
    nombre: "Protocolo Técnico"
    color: "#7c3aed"
    icono: "🔬"
  AP:
    nombre: "Artículo de Apoyo"
    color: "#64748b"
    icono: "📎"
```


