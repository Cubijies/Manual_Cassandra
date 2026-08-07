---

id: NPE-9.1.2
titulo: Establecimiento de Sistemas de Alarma Perimetral de Baja Tecnología
subtitulo: Detección temprana de intrusos
tipo: NPE
capitulo: "9"
seccion: 9.1.2
version: 1.0-Piedra_Rosetta
estado: Pendiente
fecha_creacion: 2026-01-15
fecha_modificacion: 2026-01-25
prioridad: ALTA
nivel_criticidad: VITAL
complejidad: Intermedio
dificultad: Media
nivel_riesgo: Bajo
categorias:
  - Seguridad
  - Defensa
  - Alarmas
  - Detección
tags:
  - piedra-rosetta
  - alarma
  - perimetro
  - deteccion
  - baja-tecnologia
  - tripwire
alias:
  - Alarmas Perimetrales
  - Trip Wire Alarms
  - Detección de Intrusos
conexiones:
  padre:
    - "[[PC-9.1]]"
  hermanas:
    - "[[NPE-9.1.1]]"
    - "[[NPE-9.1.3]]"
    - "[[NPE-9.1.4]]"
  hijas: []
protocolo_padre: "[[PC-9.1]]"
prerequisitos:
  - "[[PC-9.1]]"
conceptos_relacionados: []
usado_en:
  - "[[PC-13.3]]"
  - "[[NPE-13.3.1]]"
advertencia: |
  Las alarmas perimetrales generan falsas alarmas
  (animales, viento). Deben calibrarse. Todos los
  residentes deben conocer ubicación para no activarlas.
  Los animales de granja (perros, gansos) son
  excelentes alarmas naturales.
contexto_aplicacion: |
  Sistemas de alerta temprana sin electricidad:
  cuerdas con latas/campanas, trampas de ruido,
  perros guardianes, gansos (muy efectivos), y
  observadores humanos. El objetivo es TIEMPO
  de aviso, no detener intrusos.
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
  tiempo_total: Horas a días
  tiempo_estimado: 1 día instalación básica
  personas_requeridas: 2
  materiales_criticos:
    - Cuerda o alambre fino
    - Latas, campanas, o elementos ruidosos
    - Perros o gansos (ideal)
  herramientas:
    - Estacas
    - Cuerda
    - Elementos sonoros
  conocimientos_previos:
    - "[[PC-9.1]]"
relevancia_supervivencia:
  justificacion: |
    La detección temprana proporciona tiempo crucial
    para respuesta. Sistemas simples de alarma son
    efectivos y no requieren tecnología. Los animales
    guardianes son insustituibles.
  valor_estrategico:
    - Tiempo de aviso
    - Bajo costo
    - Sin electricidad
    - Animales como alarma viva
  vida_util: Permanente (conocimiento)
riesgos_principales:
  - Falsas alarmas frecuentes
  - Fatiga de alerta
  - Activación por propios
bibliografia:
  - Primitive Security Systems
  - Homestead Security
fuentes_tradicionales: Tradición de vigilancia rural

bibliografia_detectada:
---

