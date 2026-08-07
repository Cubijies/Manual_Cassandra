


```dataviewjs
// ============================================================================
// GANTT DASHBOARD V7.0 - DINÁMICO CON ÍNDICE EXTERNO
// Sistema de seguimiento para Manual de Campo C-L1
// Lee configuración desde _CONFIG_INDICE.md
// ============================================================================

// ═══════════════════════════════════════════════════════════════════════════
// CONFIGURACIÓN BASE (la estructura de capítulos se carga dinámicamente)
// ═══════════════════════════════════════════════════════════════════════════

const CONFIG = {
    // Carpeta donde buscar notas (vacío = todo el vault)
    carpetaNotas: '""',
    
    // Nota de configuración del índice
    notaIndice: "_CONFIG_INDICE",
    
    // Meses en español
    meses: ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", 
            "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"],
    
    // ═══════════════════════════════════════════════════════════════════════
    // COLORES POR ESTADO
    // ═══════════════════════════════════════════════════════════════════════
    colores: {
        completado: { bg: "#22c55e", light: "#dcfce7", icon: "✅" },
        enProgreso: { bg: "#3b82f6", light: "#dbeafe", icon: "🔵" },
        pendiente: { bg: "#f59e0b", light: "#fef3c7", icon: "📝" },
        critico: { bg: "#dc2626", light: "#fee2e2", icon: "🔴" },
        nuevo: { bg: "#8b5cf6", light: "#ede9fe", icon: "🆕" },
        sinIniciar: { bg: "#6b7280", light: "#f3f4f6", icon: "⚪" }
    },
    
    // ═══════════════════════════════════════════════════════════════════════
    // PRIORIDADES
    // ═══════════════════════════════════════════════════════════════════════
    prioridad: {
        "CRITICA": { bg: "#dc2626", light: "#fee2e2", icon: "🔴", valor: 1 },
        "ALTA": { bg: "#f59e0b", light: "#fef3c7", icon: "🟡", valor: 2 },
        "MEDIA": { bg: "#3b82f6", light: "#dbeafe", icon: "🔵", valor: 3 },
        "BAJA": { bg: "#22c55e", light: "#dcfce7", icon: "🟢", valor: 4 },
        // Aliases en minúsculas
        "critica": { bg: "#dc2626", light: "#fee2e2", icon: "🔴", valor: 1 },
        "alta": { bg: "#f59e0b", light: "#fef3c7", icon: "🟡", valor: 2 },
        "media": { bg: "#3b82f6", light: "#dbeafe", icon: "🔵", valor: 3 },
        "baja": { bg: "#22c55e", light: "#dcfce7", icon: "🟢", valor: 4 }
    },
    
    // ═══════════════════════════════════════════════════════════════════════
    // TIPOS DE DOCUMENTO (colores por defecto, se actualizan desde índice)
    // ═══════════════════════════════════════════════════════════════════════
    tipos: {
        "PC": { bg: "#8b5cf6", light: "#ede9fe", nombre: "Protocolo de Campo", icon: "🔷" },
        "PC-T": { bg: "#7c3aed", light: "#ede9fe", nombre: "Protocolo Técnico", icon: "🔬" },
        "NPE": { bg: "#3b82f6", light: "#dbeafe", nombre: "Nota Procedimiento Específico", icon: "📘" },
        "NTA": { bg: "#10b981", light: "#d1fae5", nombre: "Nota Técnica Auxiliar", icon: "📗" },
        "NTAG": { bg: "#f59e0b", light: "#fef3c7", nombre: "Nota Técnica Análisis", icon: "📙" },
        "NTR": { bg: "#06b6d4", light: "#cffafe", nombre: "Nota Técnica Referencia", icon: "📋" },
        "CON": { bg: "#6366f1", light: "#e0e7ff", nombre: "Concepto Fundamental", icon: "💡" },
        "KIR": { bg: "#dc2626", light: "#fee2e2", nombre: "Kit Inicio Rápido", icon: "🚨" },
        "INTRO": { bg: "#059669", light: "#d1fae5", nombre: "Introducción", icon: "📖" },
        "AP": { bg: "#64748b", light: "#f1f5f9", nombre: "Artículo de Apoyo", icon: "📎" }
    },
    
    // ═══════════════════════════════════════════════════════════════════════
    // MAPEO DE ESTADO (del YAML a estado normalizado)
    // ═══════════════════════════════════════════════════════════════════════
    estadosMap: {
        "Completo": "Completado",
        "Completado": "Completado",
        "✅": "Completado",
        "En Progreso": "En Progreso",
        "En progreso": "En Progreso",
        "🔵": "En Progreso",
        "Pendiente": "Pendiente",
        "📝": "Pendiente",
        "Crítico": "Crítico",
        "CRITICO": "Crítico",
        "🔴": "Crítico",
        "Nuevo": "Nuevo",
        "🆕": "Nuevo",
        "Sin Iniciar": "Sin Iniciar",
        "Draft": "Pendiente",
        "Borrador": "Pendiente"
    },
    
    // ═══════════════════════════════════════════════════════════════════════
    // BIOMAS DE ECUADOR
    // ═══════════════════════════════════════════════════════════════════════
    biomas: {
        "Sierra": "#8b5cf6",
        "Sierra Alta": "#7c3aed",
        "Páramo": "#a855f7",
        "Costa": "#06b6d4",
        "Amazonía": "#22c55e",
        "Costa/Amazonía": "#14b8a6",
        "Costa/Sierra": "#6366f1",
        "Valles interandinos": "#a855f7",
        "Manglar": "#0d9488",
        "Todas": "#6b7280",
        "Todos": "#6b7280",
        "General": "#6b7280"
    },
    
    // ═══════════════════════════════════════════════════════════════════════
    // ÍNDICE (se poblará dinámicamente)
    // ═══════════════════════════════════════════════════════════════════════
    indice: {
        proyecto: {
            nombre: "Manual de Campo C-L1",
            version: "2.0",
            totalDocumentos: 909
        },
        volumenes: {},
        capitulos: {}
    }
};

// ═══════════════════════════════════════════════════════════════════════════
// FUNCIONES DE CARGA DEL ÍNDICE DINÁMICO
// ═══════════════════════════════════════════════════════════════════════════

function cargarIndiceDinamico() {
    // Intentar cargar desde la nota de configuración
    // Si no existe, usar el índice por defecto hardcodeado
    
    try {
        // Buscar la nota de configuración
        const configPage = dv.page(CONFIG.notaIndice);
        
        if (configPage) {
            console.log("📚 Configuración de índice encontrada");
            // Aquí podrías parsear YAML del contenido si implementas un parser
            // Por ahora usamos el índice hardcodeado optimizado
        }
    } catch (e) {
        console.log("⚠️ Usando índice por defecto");
    }
    
    // Cargar índice por defecto (basado en tu documento)
    cargarIndiceDefecto();
}

function cargarIndiceDefecto() {
    // ═══════════════════════════════════════════════════════════════════════
    // VOLÚMENES
    // ═══════════════════════════════════════════════════════════════════════
    CONFIG.indice.volumenes = {
        0: { 
            nombre: "Introducción y Kit de Inicio", 
            capitulos: ["INTRO", "KIR"],
            icon: "🏠"
        },
        1: { 
            nombre: "Fundamentos y Producción de Alimentos", 
            capitulos: ["0", "1", "2", "3", "4", "4-A", "4-B", "4-C", "5", "6", "6-B", "6-C", "7", "8", "9", "10"],
            icon: "🌱"
        },
        2: { 
            nombre: "Salud, Tecnología y Sociedad", 
            capitulos: ["11", "12", "13", "14", "15", "16", "17", "18", "19"],
            icon: "⚕️"
        },
        3: { 
            nombre: "Resiliencia Regional", 
            capitulos: ["20", "21", "22", "23", "24", "25", "26", "27", "28", "29"],
            icon: "🌍"
        },
        "A": { 
            nombre: "Apéndice - Base de Conocimiento", 
            capitulos: ["CON"],
            icon: "📚"
        }
    };
    
    // ═══════════════════════════════════════════════════════════════════════
    // CAPÍTULOS (basado en tu índice)
    // ═══════════════════════════════════════════════════════════════════════
    CONFIG.indice.capitulos = {
        // Volumen 0 - Introducción
        "INTRO": { nombre: "Introducción al Manual", total: 4, prioridad: "MEDIA", volumen: 0 },
        "KIR": { nombre: "Kit de Inicio Rápido - 72 Horas", total: 9, prioridad: "CRITICA", volumen: 0 },
        
        // Volumen 1 - Fundamentos
        "0": { nombre: "Cambio de Mentalidad", total: 10, prioridad: "ALTA", volumen: 1 },
        "1": { nombre: "El Suelo", total: 13, prioridad: "ALTA", volumen: 1 },
        "2": { nombre: "El Agua", total: 19, prioridad: "CRITICA", volumen: 1 },
        "3": { nombre: "Diseño del Huerto", total: 7, prioridad: "MEDIA", volumen: 1 },
        "4": { nombre: "El Ciclo de Cultivo", total: 7, prioridad: "ALTA", volumen: 1 },
        "4-A": { nombre: "Cultivos Autóctonos Andinos", total: 15, prioridad: "ALTA", volumen: 1 },
        "4-B": { nombre: "Cultivos Tropicales", total: 9, prioridad: "ALTA", volumen: 1 },
        "4-C": { nombre: "Árboles y Frutales", total: 9, prioridad: "MEDIA", volumen: 1 },
        "5": { nombre: "Semillas", total: 6, prioridad: "ALTA", volumen: 1 },
        "6": { nombre: "Conservación de Alimentos", total: 84, prioridad: "CRITICA", volumen: 1 },
        "6-B": { nombre: "Arte del Lechero (Lácteos)", total: 26, prioridad: "ALTA", volumen: 1 },
        "6-C": { nombre: "Arte del Fermentista", total: 12, prioridad: "ALTA", volumen: 1 },
        "7": { nombre: "Micro-ganadería y Animales", total: 98, prioridad: "CRITICA", volumen: 1 },
        "8": { nombre: "Gestión de Plagas", total: 6, prioridad: "MEDIA", volumen: 1 },
        "9": { nombre: "Seguridad y Defensa", total: 5, prioridad: "MEDIA", volumen: 1 },
        "10": { nombre: "Salud (Introducción)", total: 9, prioridad: "ALTA", volumen: 1 },
        
        // Volumen 2 - Salud y Tecnología
        "11": { nombre: "Salud y Medicina Completo", total: 72, prioridad: "CRITICA", volumen: 2 },
        "12": { nombre: "Energía y Tecnología", total: 38, prioridad: "ALTA", volumen: 2 },
        "13": { nombre: "Refugio y Comunidad", total: 29, prioridad: "ALTA", volumen: 2 },
        "14": { nombre: "Habilidades de Supervivencia", total: 25, prioridad: "ALTA", volumen: 2 },
        "15": { nombre: "Química Aplicada", total: 28, prioridad: "MEDIA", volumen: 2 },
        "16": { nombre: "Refugios de Emergencia", total: 9, prioridad: "ALTA", volumen: 2 },
        "17": { nombre: "Bioquímica Aplicada", total: 10, prioridad: "MEDIA", volumen: 2 },
        "18": { nombre: "Organización Comunitaria", total: 6, prioridad: "MEDIA", volumen: 2 },
        "19": { nombre: "Sistema de Gestión (SGOI)", total: 16, prioridad: "MEDIA", volumen: 2 },
        
        // Volumen 3 - Resiliencia Regional
        "20": { nombre: "Gestión de Desastres", total: 36, prioridad: "CRITICA", volumen: 3 },
        "21": { nombre: "Transporte y Movilidad", total: 32, prioridad: "ALTA", volumen: 3 },
        "22": { nombre: "Comunicaciones", total: 23, prioridad: "ALTA", volumen: 3 },
        "23": { nombre: "Producción Textil", total: 32, prioridad: "MEDIA", volumen: 3 },
        "24": { nombre: "Cerámica y Contenedores", total: 27, prioridad: "MEDIA", volumen: 3 },
        "25": { nombre: "Recursos por Bioma", total: 20, prioridad: "ALTA", volumen: 3 },
        "26": { nombre: "Aceites y Grasas", total: 22, prioridad: "MEDIA", volumen: 3 },
        "27": { nombre: "Economía de Resiliencia", total: 14, prioridad: "MEDIA", volumen: 3 },
        "28": { nombre: "Transmisión del Conocimiento", total: 16, prioridad: "MEDIA", volumen: 3 },
        "29": { nombre: "Cohesión Social", total: 21, prioridad: "ALTA", volumen: 3 },
        
        // Apéndice
        "CON": { nombre: "Conceptos Fundamentales", total: 100, prioridad: "MEDIA", volumen: "A" },
        
        // Auxiliares (para protocolos que no entran en capítulos numerados)
        "A": { nombre: "Protocolos Auxiliares", total: 15, prioridad: "ALTA", volumen: 1 }
    };
    
    // Calcular total esperado
    let total = 0;
    for (const cap of Object.values(CONFIG.indice.capitulos)) {
        total += cap.total || 0;
    }
    CONFIG.indice.proyecto.totalDocumentos = total;
    
    console.log(`📊 Índice cargado: ${Object.keys(CONFIG.indice.capitulos).length} capítulos, ${total} documentos esperados`);
}

// ═══════════════════════════════════════════════════════════════════════════
// FUNCIONES DE DETECCIÓN DE TIPO Y CAPÍTULO
// ═══════════════════════════════════════════════════════════════════════════

function detectarTipoPorID(id) {
    if (!id) return "";
    id = String(id).toUpperCase();
    
    // Orden de prioridad para matching
    const prefijos = [
        "PC-T", "PC-A", // Subtipos primero
        "INTRO", "KIR", "CON", // Especiales
        "NTAG", "NTR", "NTA", "NPE", "PC", "AP" // Generales
    ];
    
    for (const prefijo of prefijos) {
        if (id.startsWith(prefijo + "-") || id.startsWith(prefijo + ".") || id === prefijo) {
            // Normalizar PC-T y PC-A
            if (prefijo === "PC-T" || prefijo === "PC-A") return "PC-T";
            return prefijo;
        }
    }
    
    return "";
}

function detectarCapitulo(id, capituloYAML) {
    // Si viene del YAML, usarlo directamente
    if (capituloYAML && capituloYAML !== "") {
        return String(capituloYAML);
    }
    
    if (!id) return "";
    id = String(id);
    
    // Casos especiales primero
    if (id.startsWith("INTRO")) return "INTRO";
    if (id.startsWith("KIR")) return "KIR";
    if (id.startsWith("CON-") || id.startsWith("CON.")) return "CON";
    
    // Patrón para IDs como "PC-6.7-T1", "NPE-4.5.1", "NTA-0.3.1"
    // Buscar el número de capítulo después del prefijo
    
    // Remover prefijo de tipo
    let sinPrefijo = id.replace(/^(PC-T|PC-A|NTAG|NTR|NTA|NPE|PC|AP)-?/i, "");
    
    // Buscar patrón de capítulo: puede ser "6-B", "4-A", o simplemente "6"
    // Patrones: "6.7", "6-B", "4-A.5", "0.3"
    
    // Primero buscar capítulos con letra (4-A, 4-B, 6-B, etc.)
    const matchLetra = sinPrefijo.match(/^(\d+)-([A-C])/i);
    if (matchLetra) {
        return `${matchLetra[1]}-${matchLetra[2].toUpperCase()}`;
    }
    
    // Buscar número de capítulo simple
    const matchNum = sinPrefijo.match(/^(\d+)/);
    if (matchNum) {
        const num = matchNum[1];
        // Verificar si es un capítulo válido
        if (CONFIG.indice.capitulos[num]) {
            return num;
        }
        // Podría ser subcapítulo, devolver el número principal
        return num;
    }
    
    return "";
}

function detectarVolumen(capitulo) {
    if (!capitulo) return 0;
    
    // Buscar en la configuración de capítulos
    const capConfig = CONFIG.indice.capitulos[capitulo];
    if (capConfig && capConfig.volumen !== undefined) {
        return capConfig.volumen;
    }
    
    // Fallback: determinar por número
    const numMatch = String(capitulo).match(/^(\d+)/);
    if (numMatch) {
        const num = parseInt(numMatch[1]);
        if (num >= 20) return 3;
        if (num >= 11) return 2;
        if (num >= 0) return 1;
    }
    
    // Casos especiales
    if (capitulo === "INTRO" || capitulo === "KIR") return 0;
    if (capitulo === "CON") return "A";
    
    return 0;
}

function getCapituloNombre(capitulo) {
    const config = CONFIG.indice.capitulos[capitulo];
    return config ? config.nombre : "Sin capítulo";
}

function getVolumenNombre(volumen) {
    const config = CONFIG.indice.volumenes[volumen];
    return config ? config.nombre : "Sin volumen";
}

function getVolumenIcon(volumen) {
    const config = CONFIG.indice.volumenes[volumen];
    return config ? config.icon : "📁";
}

// ═══════════════════════════════════════════════════════════════════════════
// INICIALIZAR ÍNDICE
// ═══════════════════════════════════════════════════════════════════════════

cargarIndiceDinamico();

// ═══════════════════════════════════════════════════════════════════════════
// ESTADO GLOBAL
// ═══════════════════════════════════════════════════════════════════════════

if (!window.gv7) {
    const hoy = moment();
    window.gv7 = {
        filtroEstado: "Todos",
        filtroTipo: "Todos",
        filtroBioma: "Todos",
        filtroPrioridad: "Todos",
        filtroVolumen: "Todos",
        filtroCapitulo: "Todos",
        busqueda: "",
        vista: "gantt",
        agrupacion: "capitulo",
        mes: hoy.month(),
        anio: hoy.year(),
        fechaInicio: hoy.clone().subtract(1, 'year').startOf('year').format('YYYY-MM-DD'),
        fechaFin: hoy.clone().add(3, 'months').endOf('month').format('YYYY-MM-DD'),
        gruposAbiertos: new Set(),
        filtrarPorRango: false,
        mostrarSoloPendientes: false,
        mostrarSoloCriticos: false
    };
}

// ═══════════════════════════════════════════════════════════════════════════
// FUNCIONES DE NAVEGACIÓN
// ═══════════════════════════════════════════════════════════════════════════

window.gv7CalPrev = function() {
    window.gv7.mes--;
    if (window.gv7.mes < 0) { window.gv7.mes = 11; window.gv7.anio--; }
    window.renderGV7();
};

window.gv7CalNext = function() {
    window.gv7.mes++;
    if (window.gv7.mes > 11) { window.gv7.mes = 0; window.gv7.anio++; }
    window.renderGV7();
};

window.gv7CalHoy = function() {
    const hoy = moment();
    window.gv7.mes = hoy.month();
    window.gv7.anio = hoy.year();
    window.renderGV7();
};

window.gv7ToggleGrupo = function(grupo) {
    if (window.gv7.gruposAbiertos.has(grupo)) {
        window.gv7.gruposAbiertos.delete(grupo);
    } else {
        window.gv7.gruposAbiertos.add(grupo);
    }
    window.renderGV7();
};

window.gv7ExpandAll = function() {
    const notas = obtenerNotas();
    const { clavesOrdenadas } = agruparNotas(filtrarNotas(notas), window.gv7.agrupacion);
    clavesOrdenadas.forEach(c => window.gv7.gruposAbiertos.add(c));
    window.renderGV7();
};

window.gv7CollapseAll = function() {
    window.gv7.gruposAbiertos.clear();
    window.renderGV7();
};

window.gv7SetRango = function(meses) {
    const hoy = moment();
    window.gv7.fechaInicio = hoy.clone().subtract(Math.floor(meses * 0.7), 'months').startOf('month').format('YYYY-MM-DD');
    window.gv7.fechaFin = hoy.clone().add(Math.ceil(meses * 0.3), 'months').endOf('month').format('YYYY-MM-DD');
    window.renderGV7();
};

window.gv7LimpiarFiltros = function() {
    window.gv7.filtroEstado = "Todos";
    window.gv7.filtroTipo = "Todos";
    window.gv7.filtroBioma = "Todos";
    window.gv7.filtroPrioridad = "Todos";
    window.gv7.filtroVolumen = "Todos";
    window.gv7.filtroCapitulo = "Todos";
    window.gv7.busqueda = "";
    window.gv7.mostrarSoloPendientes = false;
    window.gv7.mostrarSoloCriticos = false;
    window.renderGV7();
};

// ═══════════════════════════════════════════════════════════════════════════
// OBTENER Y PROCESAR NOTAS
// ═══════════════════════════════════════════════════════════════════════════

function obtenerNotas() {
    const hoy = moment();
    const notas = [];
    
    for (let p of dv.pages(CONFIG.carpetaNotas)) {
        try {
            const fileName = String(p.file.name || "");
            
            // Excluir notas de sistema
            if (fileName.includes("Gantt") || 
                fileName.includes("Dashboard") || 
                fileName.includes("_Template") ||
                fileName.includes("_CONFIG") ||
                fileName.startsWith("_")) continue;
            
            // ═══════════════════════════════════════════════════════════════
            // LECTURA DE CAMPOS YAML
            // ═══════════════════════════════════════════════════════════════
            
            // ID del documento
            let id = p.id ? String(p.id) : "";
            if (!id) {
                // Intentar extraer del nombre del archivo
                const matchID = fileName.match(/^([A-Z]+-[\d\w.-]+)/);
                if (matchID) id = matchID[1];
            }
            
            // Título
            let nombre = p.titulo ? String(p.titulo) : fileName;
            
            // Subtítulo (opcional)
            let subtitulo = p.subtitulo ? String(p.subtitulo) : "";
            
            // Alias
            let alias = [];
            if (p.alias && Array.isArray(p.alias)) {
                alias = p.alias.map(a => String(a));
            }
            
            // Tipo (del YAML o detectado del ID)
            let tipoRaw = p.tipo ? String(p.tipo) : "";
            let tipo = normalizarTipo(tipoRaw) || detectarTipoPorID(id);
            
            // Capítulo
            let capituloYAML = p.capitulo ? String(p.capitulo) : "";
            let capitulo = detectarCapitulo(id, capituloYAML);
            
            // Protocolo padre (para NPEs y NTAs)
            let protocoloPadre = p.protocolo_padre ? String(p.protocolo_padre) : "";
            
            // Volumen
            let volumen = detectarVolumen(capitulo);
            
            // Nombres
            let capituloNombre = getCapituloNombre(capitulo);
            let volumenNombre = getVolumenNombre(volumen);
            
            // Bioma
            let bioma = p.bioma ? String(p.bioma) : "";
            
            // Prioridad (del YAML o heredada del capítulo)
            let prioridadRaw = p.prioridad ? String(p.prioridad).toUpperCase() : "";
            let prioridadDoc = prioridadRaw || CONFIG.indice.capitulos[capitulo]?.prioridad || "MEDIA";
            
            // Estado
            let estadoRaw = p.estado ? String(p.estado) : "";
            let estadoNormalizado = CONFIG.estadosMap[estadoRaw] || "";
            
            // Versión
            let version = p.version ? String(p.version) : "";
            
            // Tags
            let tags = [];
            if (p.tags && Array.isArray(p.tags)) {
                tags = p.tags.map(t => String(t).toLowerCase());
            }
            
            // ═══════════════════════════════════════════════════════════════
            // FECHAS
            // ═══════════════════════════════════════════════════════════════
            
            // Fechas del archivo
            let ctimeMs = p.file.ctime;
            let mtimeMs = p.file.mtime;
            if (ctimeMs && typeof ctimeMs === 'object' && ctimeMs.ts) ctimeMs = ctimeMs.ts;
            if (mtimeMs && typeof mtimeMs === 'object' && mtimeMs.ts) mtimeMs = mtimeMs.ts;
            
            const ctime = moment(ctimeMs);
            const mtime = moment(mtimeMs);
            
            // Usar fechas del YAML si existen
            let inicio = ctime.clone();
            let fin = mtime.clone();
            
            if (p.fecha_creacion) {
                const fc = moment(String(p.fecha_creacion));
                if (fc.isValid()) inicio = fc;
            }
            if (p.fecha_modificacion) {
                const fm = moment(String(p.fecha_modificacion));
                if (fm.isValid()) fin = fm;
            }
            
            // Validar fechas
            if (!inicio.isValid()) inicio = moment();
            if (!fin.isValid()) fin = moment();
            if (fin.isBefore(inicio)) { const temp = inicio; inicio = fin; fin = temp; }
            if (fin.diff(inicio, 'hours') < 12) fin = inicio.clone().add(1, 'day');
            
            // ═══════════════════════════════════════════════════════════════
            // DETERMINAR ESTADO VISUAL
            // ═══════════════════════════════════════════════════════════════
            
            const diasInactivo = hoy.diff(mtime, 'days');
            let estado, colorEstado, colorEstadoLight, iconoEstado;
            
            if (estadoNormalizado) {
                // Usar estado del YAML
                switch(estadoNormalizado) {
                    case "Completado":
                        estado = "Completado";
                        colorEstado = CONFIG.colores.completado.bg;
                        colorEstadoLight = CONFIG.colores.completado.light;
                        iconoEstado = CONFIG.colores.completado.icon;
                        break;
                    case "En Progreso":
                        estado = "En Progreso";
                        colorEstado = CONFIG.colores.enProgreso.bg;
                        colorEstadoLight = CONFIG.colores.enProgreso.light;
                        iconoEstado = CONFIG.colores.enProgreso.icon;
                        break;
                    case "Pendiente":
                        estado = "Pendiente";
                        colorEstado = CONFIG.colores.pendiente.bg;
                        colorEstadoLight = CONFIG.colores.pendiente.light;
                        iconoEstado = CONFIG.colores.pendiente.icon;
                        break;
                    case "Crítico":
                        estado = "Crítico";
                        colorEstado = CONFIG.colores.critico.bg;
                        colorEstadoLight = CONFIG.colores.critico.light;
                        iconoEstado = CONFIG.colores.critico.icon;
                        break;
                    case "Nuevo":
                        estado = "Nuevo";
                        colorEstado = CONFIG.colores.nuevo.bg;
                        colorEstadoLight = CONFIG.colores.nuevo.light;
                        iconoEstado = CONFIG.colores.nuevo.icon;
                        break;
                    default:
                        estado = "Sin Iniciar";
                        colorEstado = CONFIG.colores.sinIniciar.bg;
                        colorEstadoLight = CONFIG.colores.sinIniciar.light;
                        iconoEstado = CONFIG.colores.sinIniciar.icon;
                }
            } else {
                // Detectar por contenido del archivo
                const contenido = String(p.file.content || "").length;
                
                if (contenido > 5000) {
                    estado = "Completado";
                    colorEstado = CONFIG.colores.completado.bg;
                    colorEstadoLight = CONFIG.colores.completado.light;
                    iconoEstado = CONFIG.colores.completado.icon;
                } else if (contenido > 500 || diasInactivo <= 7) {
                    estado = "En Progreso";
                    colorEstado = CONFIG.colores.enProgreso.bg;
                    colorEstadoLight = CONFIG.colores.enProgreso.light;
                    iconoEstado = CONFIG.colores.enProgreso.icon;
                } else {
                    estado = "Pendiente";
                    colorEstado = CONFIG.colores.pendiente.bg;
                    colorEstadoLight = CONFIG.colores.pendiente.light;
                    iconoEstado = CONFIG.colores.pendiente.icon;
                }
            }
            
            // ═══════════════════════════════════════════════════════════════
            // COLORES POR TIPO Y PRIORIDAD
            // ═══════════════════════════════════════════════════════════════
            
            const tipoConfig = CONFIG.tipos[tipo] || { bg: "#6b7280", light: "#f3f4f6", nombre: tipo, icon: "📄" };
            const prioConfig = CONFIG.prioridad[prioridadDoc] || CONFIG.prioridad["MEDIA"];
            
            // ═══════════════════════════════════════════════════════════════
            // AGREGAR NOTA AL ARRAY
            // ═══════════════════════════════════════════════════════════════
            
            notas.push({
                // Identificación
                id: id,
                nombre: nombre,
                subtitulo: subtitulo,
                alias: alias,
                path: String(p.file.path),
                carpeta: p.file.folder ? String(p.file.folder) : "/",
                version: version,
                protocoloPadre: protocoloPadre,
                
                // Clasificación
                tipo: tipo,
                tipoNombre: tipoConfig.nombre,
                tipoColor: tipoConfig.bg,
                tipoColorLight: tipoConfig.light,
                tipoIcon: tipoConfig.icon,
                
                // Ubicación en proyecto
                volumen: volumen,
                volumenNombre: volumenNombre,
                capitulo: capitulo,
                capituloNombre: capituloNombre,
                
                // Contexto
                bioma: bioma,
                biomaColor: CONFIG.biomas[bioma] || "#6b7280",
                tags: tags,
                
                // Prioridad
                prioridad: prioridadDoc,
                prioridadIcono: prioConfig.icon,
                prioridadColor: prioConfig.bg,
                prioridadValor: prioConfig.valor || 3,
                
                // Fechas
                inicio: inicio,
                fin: fin,
                ctime: ctime,
                mtime: mtime,
                fechaCreacionStr: p.fecha_creacion ? String(p.fecha_creacion) : "",
                fechaModificacionStr: p.fecha_modificacion ? String(p.fecha_modificacion) : "",
                
                // Estado
                diasInactivo: diasInactivo,
                estado: estado,
                estadoOriginal: estadoRaw,
                colorEstado: colorEstado,
                colorEstadoLight: colorEstadoLight,
                iconoEstado: iconoEstado
            });
            
        } catch (err) {
            console.log("Error procesando nota:", err);
        }
    }
    
    // Ordenar por volumen, capítulo, tipo, prioridad, ID
    return notas.sort((a, b) => {
        // Volumen
        const volA = a.volumen === "A" ? 999 : (typeof a.volumen === 'number' ? a.volumen : 0);
        const volB = b.volumen === "A" ? 999 : (typeof b.volumen === 'number' ? b.volumen : 0);
        if (volA !== volB) return volA - volB;
        
        // Capítulo
        if (a.capitulo !== b.capitulo) return a.capitulo.localeCompare(b.capitulo, undefined, {numeric: true});
        
        // Prioridad
        if (a.prioridadValor !== b.prioridadValor) return a.prioridadValor - b.prioridadValor;
        
        // ID
        return a.id.localeCompare(b.id, undefined, {numeric: true});
    });
}

function normalizarTipo(tipo) {
    if (!tipo) return "";
    tipo = String(tipo).trim();
    
    // Mapeo de nombres completos a abreviaturas
    const mapeo = {
        "Protocolo de Campo": "PC",
        "Protocolo Central": "PC",
        "Nota de Procedimiento Específico": "NPE",
        "Nota Procedimental Específica": "NPE",
        "Nota Técnica Auxiliar": "NTA",
        "Nota Técnica de Análisis General": "NTAG",
        "Nota Técnica de Referencia": "NTR",
        "Nota Atómica Técnica": "NTA",
        "Concepto": "CON",
        "Concepto Fundamental": "CON",
        "Kit de Inicio Rápido": "KIR",
        "Introducción": "INTRO",
        "Apoyo": "AP",
        "Artículo de Apoyo": "AP"
    };
    
    // Si ya es una abreviatura válida
    if (CONFIG.tipos[tipo.toUpperCase()]) {
        return tipo.toUpperCase();
    }
    
    // Buscar en mapeo
    return mapeo[tipo] || "";
}

// ═══════════════════════════════════════════════════════════════════════════
// FILTRAR NOTAS
// ═══════════════════════════════════════════════════════════════════════════

function filtrarNotas(notas) {
    const st = window.gv7;
    const busqueda = String(st.busqueda || "").toLowerCase();
    
    return notas.filter(n => {
        // Búsqueda
        const matchBusqueda = busqueda === "" || 
            n.nombre.toLowerCase().includes(busqueda) || 
            n.id.toLowerCase().includes(busqueda) ||
            n.capituloNombre.toLowerCase().includes(busqueda) ||
            (n.subtitulo && n.subtitulo.toLowerCase().includes(busqueda)) ||
            n.tags.some(t => t.includes(busqueda)) ||
            n.alias.some(a => a.toLowerCase().includes(busqueda));
        
        // Filtros de selección
        const matchEstado = st.filtroEstado === "Todos" || n.estado === st.filtroEstado;
        const matchTipo = st.filtroTipo === "Todos" || n.tipo === st.filtroTipo;
        const matchBioma = st.filtroBioma === "Todos" || n.bioma === st.filtroBioma || n.bioma.includes(st.filtroBioma);
        const matchPrioridad = st.filtroPrioridad === "Todos" || n.prioridad === st.filtroPrioridad;
        const matchVolumen = st.filtroVolumen === "Todos" || String(n.volumen) === String(st.filtroVolumen);
        const matchCapitulo = st.filtroCapitulo === "Todos" || n.capitulo === st.filtroCapitulo;
        
        // Filtros booleanos
        const matchPendientes = !st.mostrarSoloPendientes || n.estado !== "Completado";
        const matchCriticos = !st.mostrarSoloCriticos || n.prioridad === "CRITICA";
        
        // Filtro de rango de fechas
        let enRango = true;
        if (st.filtrarPorRango) {
            const rangoInicio = moment(st.fechaInicio);
            const rangoFin = moment(st.fechaFin);
            enRango = n.fin.isSameOrAfter(rangoInicio, 'day') && n.inicio.isSameOrBefore(rangoFin, 'day');
        }
        
        return matchBusqueda && matchEstado && matchTipo && matchBioma && 
               matchPrioridad && matchVolumen && matchCapitulo && 
               matchPendientes && matchCriticos && enRango;
    });
}

// ═══════════════════════════════════════════════════════════════════════════
// AGRUPAR NOTAS
// ═══════════════════════════════════════════════════════════════════════════

function agruparNotas(notas, tipoAgrupacion) {
    const grupos = {};
    
    for (const nota of notas) {
        let clave;
        switch(tipoAgrupacion) {
            case "volumen":
                const volIcon = getVolumenIcon(nota.volumen);
                clave = `${volIcon} Vol. ${nota.volumen}: ${nota.volumenNombre}`;
                break;
            case "capitulo":
                clave = nota.capitulo ? `📖 Cap. ${nota.capitulo}: ${nota.capituloNombre}` : "📖 Sin capítulo";
                break;
            case "tipo":
                clave = nota.tipo ? `${nota.tipoIcon} ${nota.tipo}: ${nota.tipoNombre}` : "📄 Sin tipo";
                break;
            case "bioma":
                clave = nota.bioma ? `🌍 ${nota.bioma}` : "🌍 Sin bioma";
                break;
            case "prioridad":
                clave = `${nota.prioridadIcono} ${nota.prioridad}`;
                break;
            case "estado":
                clave = `${nota.iconoEstado} ${nota.estado}`;
                break;
            case "carpeta":
            default:
                clave = nota.carpeta === "/" ? "📁 Raíz" : `📂 ${nota.carpeta}`;
        }
        
        if (!grupos[clave]) grupos[clave] = [];
        grupos[clave].push(nota);
    }
    
    // Ordenar claves
    const clavesOrdenadas = Object.keys(grupos).sort((a, b) => {
        if (a.includes("Sin")) return 1;
        if (b.includes("Sin")) return -1;
        return a.localeCompare(b, undefined, {numeric: true});
    });
    
    return { grupos, clavesOrdenadas };
}

// ═══════════════════════════════════════════════════════════════════════════
// ESTADÍSTICAS
// ═══════════════════════════════════════════════════════════════════════════

function getStats(notas) {
    const stats = {
        total: notas.length,
        completado: notas.filter(n => n.estado === "Completado").length,
        enProgreso: notas.filter(n => n.estado === "En Progreso").length,
        pendiente: notas.filter(n => n.estado === "Pendiente").length,
        critico: notas.filter(n => n.estado === "Crítico").length,
        nuevo: notas.filter(n => n.estado === "Nuevo").length,
        porTipo: {},
        porBioma: {},
        porVolumen: {},
        porCapitulo: {},
        porPrioridad: {}
    };
    
    // Por tipo
    for (const tipo of Object.keys(CONFIG.tipos)) {
        stats.porTipo[tipo] = notas.filter(n => n.tipo === tipo).length;
    }
    
    // Por bioma y prioridad
    for (const n of notas) {
        if (n.bioma) stats.porBioma[n.bioma] = (stats.porBioma[n.bioma] || 0) + 1;
        if (n.prioridad) stats.porPrioridad[n.prioridad] = (stats.porPrioridad[n.prioridad] || 0) + 1;
    }
    
    // Por volumen
    for (const vol of Object.keys(CONFIG.indice.volumenes)) {
        stats.porVolumen[vol] = notas.filter(n => String(n.volumen) === String(vol)).length;
    }
    
    // Por capítulo (con info adicional)
    for (const cap of Object.keys(CONFIG.indice.capitulos)) {
        const notasCap = notas.filter(n => n.capitulo === cap);
        const configCap = CONFIG.indice.capitulos[cap];
        stats.porCapitulo[cap] = {
            existentes: notasCap.length,
            total: configCap?.total || 0,
            completados: notasCap.filter(n => n.estado === "Completado").length,
            enProgreso: notasCap.filter(n => n.estado === "En Progreso").length,
            pendiente: notasCap.filter(n => n.estado === "Pendiente" || n.estado === "Crítico").length,
            prioridad: configCap?.prioridad || "MEDIA"
        };
    }
    
    return stats;
}

function getProgresoGlobal(notas) {
    const totalEsperado = CONFIG.indice.proyecto.totalDocumentos;
    const existentes = notas.length;
    const completados = notas.filter(n => n.estado === "Completado").length;
    const enProgreso = notas.filter(n => n.estado === "En Progreso").length;
    const criticos = notas.filter(n => n.prioridad === "CRITICA" && n.estado !== "Completado").length;
    
    return {
        totalEsperado,
        existentes,
        completados,
        enProgreso,
        criticos,
        porcentajeCreacion: Math.round((existentes / totalEsperado) * 100),
        porcentajeCompletado: existentes > 0 ? Math.round((completados / existentes) * 100) : 0,
        porcentajeGlobal: Math.round((completados / totalEsperado) * 100)
    };
}

function getProgresoVolumen(notas, volumen) {
    const volConfig = CONFIG.indice.volumenes[volumen];
    if (!volConfig) return { existentes: 0, total: 0, porcentaje: 0 };
    
    let total = 0;
    for (const cap of volConfig.capitulos) {
        total += CONFIG.indice.capitulos[cap]?.total || 0;
    }
    
    const existentes = notas.filter(n => String(n.volumen) === String(volumen)).length;
    const completados = notas.filter(n => String(n.volumen) === String(volumen) && n.estado === "Completado").length;
    
    return {
        existentes,
        total,
        completados,
        porcentajeCreacion: total > 0 ? Math.round((existentes / total) * 100) : 0,
        porcentajeCompletado: existentes > 0 ? Math.round((completados / existentes) * 100) : 0
    };
}

// ═══════════════════════════════════════════════════════════════════════════
// ESTILOS CSS
// ═══════════════════════════════════════════════════════════════════════════

const estilos = `
<style>
.gv7-container {
    font-family: var(--font-interface);
    background: var(--background-primary);
    border-radius: 12px;
    border: 1px solid var(--background-modifier-border);
    overflow: hidden;
    margin: 10px 0;
}

/* HEADER */
.gv7-header {
    background: linear-gradient(135deg, #059669 0%, #10b981 50%, #34d399 100%);
    color: white;
    padding: 12px 16px;
}

.gv7-header-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10px;
    flex-wrap: wrap;
    gap: 8px;
}

.gv7-header h2 {
    margin: 0;
    font-size: 1rem;
    display: flex;
    align-items: center;
    gap: 8px;
}

.gv7-header-btns { display: flex; gap: 6px; flex-wrap: wrap; }

.gv7-header-btn {
    background: rgba(255,255,255,0.2);
    border: none;
    color: white;
    padding: 5px 10px;
    border-radius: 5px;
    cursor: pointer;
    font-size: 0.7rem;
    transition: background 0.2s;
}

.gv7-header-btn:hover { background: rgba(255,255,255,0.3); }
.gv7-header-btn.active { background: rgba(255,255,255,0.4); }

/* PROGRESO GLOBAL */
.gv7-progreso-global {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
    gap: 12px;
}

.gv7-progreso-item {
    background: rgba(255,255,255,0.15);
    border-radius: 8px;
    padding: 8px 12px;
    text-align: center;
}

.gv7-progreso-num {
    font-size: 1.3rem;
    font-weight: 700;
}

.gv7-progreso-bar {
    width: 100%;
    height: 6px;
    background: rgba(255,255,255,0.3);
    border-radius: 3px;
    overflow: hidden;
    margin: 4px 0;
}

.gv7-progreso-fill {
    height: 100%;
    border-radius: 3px;
    transition: width 0.3s;
}

.gv7-progreso-label {
    font-size: 0.65rem;
    opacity: 0.9;
}

/* STATS */
.gv7-stats {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(65px, 1fr));
    gap: 4px;
    padding: 8px 12px;
    background: var(--background-secondary);
}

.gv7-stat {
    background: var(--background-primary);
    padding: 6px 4px;
    border-radius: 6px;
    text-align: center;
    cursor: pointer;
    border: 2px solid transparent;
    transition: all 0.2s;
}

.gv7-stat:hover { transform: translateY(-1px); box-shadow: 0 2px 6px rgba(0,0,0,0.1); }
.gv7-stat.active { border-color: var(--interactive-accent); }
.gv7-stat-icon { font-size: 0.9rem; }
.gv7-stat-num { font-size: 1rem; font-weight: 700; }
.gv7-stat-label { font-size: 0.55rem; color: var(--text-muted); }

/* TOOLBAR */
.gv7-toolbar {
    display: flex;
    flex-wrap: wrap;
    gap: 5px;
    padding: 6px 12px;
    background: var(--background-primary);
    border-bottom: 1px solid var(--background-modifier-border);
    align-items: center;
}

.gv7-select {
    padding: 4px 6px;
    border-radius: 4px;
    border: 1px solid var(--background-modifier-border);
    background: var(--background-primary);
    color: var(--text-normal);
    font-size: 0.65rem;
    max-width: 120px;
}

.gv7-btn-group {
    display: flex;
    border-radius: 4px;
    overflow: hidden;
    border: 1px solid var(--background-modifier-border);
}

.gv7-btn {
    padding: 4px 8px;
    border: none;
    background: var(--background-primary);
    color: var(--text-normal);
    cursor: pointer;
    font-size: 0.65rem;
    border-right: 1px solid var(--background-modifier-border);
}

.gv7-btn:last-child { border-right: none; }
.gv7-btn:hover { background: var(--background-secondary); }
.gv7-btn.active { background: var(--interactive-accent); color: white; }

.gv7-search {
    padding: 4px 8px;
    border-radius: 4px;
    border: 1px solid var(--background-modifier-border);
    background: var(--background-primary);
    color: var(--text-normal);
    font-size: 0.7rem;
    width: 130px;
}

.gv7-filtro-label {
    font-size: 0.6rem;
    color: var(--text-muted);
    font-weight: 600;
}

/* FILTROS EXTRA */
.gv7-filtros-extra {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    padding: 6px 12px;
    background: var(--background-secondary-alt);
    border-bottom: 1px solid var(--background-modifier-border);
    align-items: center;
}

.gv7-date-range {
    display: flex;
    align-items: center;
    gap: 5px;
    padding: 5px 12px;
    background: var(--background-secondary);
    border-bottom: 1px solid var(--background-modifier-border);
    flex-wrap: wrap;
}

.gv7-date-input {
    padding: 3px 6px;
    border-radius: 4px;
    border: 1px solid var(--background-modifier-border);
    background: var(--background-primary);
    color: var(--text-normal);
    font-size: 0.65rem;
}

.gv7-preset-btn {
    padding: 3px 6px;
    border-radius: 4px;
    border: 1px solid var(--background-modifier-border);
    background: var(--background-primary);
    font-size: 0.6rem;
    cursor: pointer;
}

.gv7-preset-btn:hover { background: var(--background-secondary-alt); }

.gv7-checkbox-label {
    display: flex;
    align-items: center;
    gap: 3px;
    font-size: 0.6rem;
    color: var(--text-muted);
    cursor: pointer;
}

/* TABLA */
.gv7-table-wrap {
    overflow-x: auto;
    max-height: 500px;
    overflow-y: auto;
}

.gv7-table {
    width: 100%;
    border-collapse: collapse;
}

.gv7-table th {
    background: var(--background-secondary);
    padding: 6px 8px;
    text-align: left;
    font-size: 0.6rem;
    font-weight: 600;
    color: var(--text-muted);
    text-transform: uppercase;
    position: sticky;
    top: 0;
    z-index: 10;
}

.gv7-table td {
    padding: 4px 8px;
    border-bottom: 1px solid var(--background-modifier-border);
    font-size: 0.65rem;
    vertical-align: middle;
}

.gv7-table tr:hover { background: var(--background-secondary); }

/* FILAS DE GRUPO */
.gv7-group-row {
    background: var(--background-secondary-alt) !important;
    cursor: pointer;
}

.gv7-group-row:hover { background: var(--background-modifier-hover) !important; }

.gv7-group-cell {
    display: flex;
    align-items: center;
    gap: 6px;
    font-weight: 600;
    font-size: 0.75rem;
    padding: 4px 0;
}

.gv7-group-toggle { font-size: 0.6rem; width: 14px; text-align: center; }
.gv7-group-name { color: var(--text-normal); flex: 1; }

.gv7-group-stats {
    display: flex;
    gap: 8px;
    font-size: 0.55rem;
    color: var(--text-muted);
}

.gv7-group-stat { display: flex; align-items: center; gap: 2px; }

.gv7-progreso-mini {
    width: 60px;
    height: 5px;
    background: var(--background-modifier-border);
    border-radius: 3px;
    overflow: hidden;
}

.gv7-progreso-mini-fill { height: 100%; border-radius: 3px; }

/* NOTAS */
.gv7-nota-row td:first-child { padding-left: 24px; }

.gv7-nota-id {
    font-family: var(--font-monospace);
    font-size: 0.55rem;
    color: var(--text-muted);
    background: var(--background-secondary);
    padding: 2px 4px;
    border-radius: 3px;
    margin-right: 4px;
}

.gv7-nota-link {
    color: var(--text-normal);
    text-decoration: none;
    font-weight: 500;
    font-size: 0.68rem;
}

.gv7-nota-link:hover { color: var(--interactive-accent); text-decoration: underline; }

.gv7-nota-subtitle {
    font-size: 0.52rem;
    color: var(--text-faint);
    margin-top: 1px;
}

.gv7-badge {
    display: inline-block;
    padding: 2px 5px;
    border-radius: 4px;
    font-size: 0.55rem;
    font-weight: 500;
}

/* TIMELINE */
.gv7-timeline {
    position: relative;
    height: 14px;
    background: var(--background-secondary);
    border-radius: 4px;
    min-width: 140px;
}

.gv7-timeline-bar {
    position: absolute;
    height: 10px;
    top: 2px;
    border-radius: 3px;
    cursor: pointer;
    font-size: 0.4rem;
    color: white;
    overflow: hidden;
    white-space: nowrap;
    padding: 0 3px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.2);
    transition: transform 0.15s;
}

.gv7-timeline-bar:hover { transform: scaleY(1.4); z-index: 10; }

.gv7-today-marker {
    position: absolute;
    width: 2px;
    height: 100%;
    background: #ef4444;
    z-index: 5;
}

/* PROGRESO POR CAPÍTULO */
.gv7-cap-progreso {
    padding: 10px 12px;
    background: var(--background-secondary);
    max-height: 450px;
    overflow-y: auto;
}

.gv7-cap-section {
    margin-bottom: 12px;
}

.gv7-cap-section-title {
    font-size: 0.75rem;
    font-weight: 600;
    margin-bottom: 6px;
    padding: 4px 8px;
    background: var(--background-primary);
    border-radius: 4px;
}

.gv7-cap-row {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 0.65rem;
    padding: 3px 0;
}

.gv7-cap-label { 
    flex: 0 0 200px; 
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.gv7-cap-bar { 
    flex: 1; 
    height: 12px; 
    background: var(--background-modifier-border); 
    border-radius: 6px; 
    overflow: hidden; 
}

.gv7-cap-fill { 
    height: 100%; 
    border-radius: 6px; 
    display: flex; 
    align-items: center; 
    justify-content: flex-end; 
    padding-right: 4px; 
    font-size: 0.5rem; 
    color: white; 
    font-weight: 600;
    transition: width 0.3s;
}

.gv7-cap-nums { 
    font-size: 0.6rem; 
    color: var(--text-muted); 
    min-width: 60px; 
    text-align: right;
    font-family: var(--font-monospace);
}

/* CALENDARIO */
.gv7-calendar { padding: 10px 12px; }

.gv7-cal-header {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 8px;
    margin-bottom: 10px;
}

.gv7-cal-nav {
    background: var(--background-secondary);
    border: none;
    padding: 5px 10px;
    border-radius: 4px;
    cursor: pointer;
    font-size: 1rem;
}

.gv7-cal-nav:hover { background: var(--background-secondary-alt); }

.gv7-cal-title { font-size: 0.9rem; font-weight: 600; min-width: 130px; text-align: center; }

.gv7-cal-grid {
    display: grid;
    grid-template-columns: repeat(7, 1fr);
    gap: 3px;
}

.gv7-cal-weekday {
    text-align: center;
    font-size: 0.6rem;
    font-weight: 600;
    color: var(--text-muted);
    padding: 3px 0;
}

.gv7-cal-day {
    min-height: 50px;
    background: var(--background-secondary);
    border-radius: 4px;
    padding: 3px;
}

.gv7-cal-day:hover { background: var(--background-secondary-alt); }
.gv7-cal-day.today { border: 2px solid var(--interactive-accent); }
.gv7-cal-day.other { opacity: 0.4; }
.gv7-cal-day-num { font-weight: 600; font-size: 0.65rem; margin-bottom: 2px; }

.gv7-cal-event {
    padding: 1px 3px;
    margin-bottom: 1px;
    border-radius: 2px;
    font-size: 0.45rem;
    color: white;
    cursor: pointer;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}

.gv7-cal-more { font-size: 0.45rem; color: var(--text-muted); }

/* FOOTER */
.gv7-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 6px 12px;
    background: var(--background-secondary);
    font-size: 0.55rem;
    color: var(--text-muted);
    border-top: 1px solid var(--background-modifier-border);
    flex-wrap: wrap;
    gap: 6px;
}

.gv7-legend { display: flex; gap: 8px; flex-wrap: wrap; }
.gv7-legend-item { display: flex; align-items: center; gap: 3px; }
.gv7-legend-dot { width: 8px; height: 8px; border-radius: 50%; }

.gv7-tipos-legend { display: flex; gap: 4px; flex-wrap: wrap; }
.gv7-tipo-badge { padding: 2px 6px; border-radius: 4px; font-size: 0.5rem; }

/* RESPONSIVE */
@media (max-width: 768px) {
    .gv7-stats { grid-template-columns: repeat(4, 1fr); }
    .gv7-toolbar { flex-direction: column; align-items: stretch; }
    .gv7-filtros-extra { flex-direction: column; }
    .gv7-progreso-global { grid-template-columns: repeat(2, 1fr); }
    .gv7-cap-label { flex: 0 0 150px; }
}
</style>
`;

// ═══════════════════════════════════════════════════════════════════════════
// CREAR HTML
// ═══════════════════════════════════════════════════════════════════════════

function crearHTML(notas, todasNotas) {
    const stats = getStats(notas);
    const progreso = getProgresoGlobal(todasNotas);
    const st = window.gv7;
    const hoy = moment();
    
    const rangoInicio = moment(st.fechaInicio);
    const rangoFin = moment(st.fechaFin);
    const totalDias = Math.max(rangoFin.diff(rangoInicio, 'days'), 1);
    
    const hoyPos = hoy.isBetween(rangoInicio, rangoFin, 'day', '[]') 
        ? ((hoy.diff(rangoInicio, 'days') / totalDias) * 100) : -100;
    
    const { grupos, clavesOrdenadas } = agruparNotas(notas, st.agrupacion);
    
    // ═══════════════════════════════════════════════════════════════════════
    // SELECTORES
    // ═══════════════════════════════════════════════════════════════════════
    
    // Volúmenes
    let volumenesOptions = '<option value="Todos">Todos</option>';
    for (const vol of Object.keys(CONFIG.indice.volumenes)) {
        const icon = getVolumenIcon(vol);
        volumenesOptions += `<option value="${vol}" ${st.filtroVolumen == vol ? 'selected' : ''}>${icon} Vol. ${vol}</option>`;
    }
    
    // Capítulos
    let capitulosOptions = '<option value="Todos">Todos</option>';
    const capsOrdenados = Object.keys(CONFIG.indice.capitulos).sort((a, b) => {
        const aNum = parseInt(a.replace(/\D/g, '')) || 999;
        const bNum = parseInt(b.replace(/\D/g, '')) || 999;
        if (aNum !== bNum) return aNum - bNum;
        return a.localeCompare(b);
    });
    for (const cap of capsOrdenados) {
        capitulosOptions += `<option value="${cap}" ${st.filtroCapitulo === cap ? 'selected' : ''}>Cap. ${cap}</option>`;
    }
    
    // Tipos con conteo
    let tiposOptions = '<option value="Todos">Todos</option>';
    for (const [tipo, config] of Object.entries(CONFIG.tipos)) {
        const count = stats.porTipo[tipo] || 0;
        if (count > 0) {
            tiposOptions += `<option value="${tipo}" ${st.filtroTipo === tipo ? 'selected' : ''}>${config.icon} ${tipo} (${count})</option>`;
        }
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // FILAS DE LA TABLA
    // ═══════════════════════════════════════════════════════════════════════
    
    let filasHTML = '';
    
    for (const grupo of clavesOrdenadas) {
        const notasGrupo = grupos[grupo];
        const estaAbierto = st.gruposAbiertos.has(grupo);
        
        const completados = notasGrupo.filter(n => n.estado === "Completado").length;
        const enProgreso = notasGrupo.filter(n => n.estado === "En Progreso").length;
        const criticos = notasGrupo.filter(n => n.prioridad === "CRITICA" && n.estado !== "Completado").length;
        const porcentaje = notasGrupo.length > 0 ? Math.round((completados / notasGrupo.length) * 100) : 0;
        
        let colorProgreso = "#22c55e";
        if (porcentaje < 30) colorProgreso = "#ef4444";
        else if (porcentaje < 70) colorProgreso = "#f59e0b";
        
        const grupoEsc = grupo.replace(/'/g, "\\'").replace(/"/g, '\\"');
        
        filasHTML += `
        <tr class="gv7-group-row" onclick="window.gv7ToggleGrupo('${grupoEsc}')">
            <td colspan="7">
                <div class="gv7-group-cell">
                    <span class="gv7-group-toggle">${estaAbierto ? '▼' : '▶'}</span>
                    <span class="gv7-group-name">${grupo}</span>
                    <div class="gv7-group-stats">
                        <span class="gv7-group-stat">📄 ${notasGrupo.length}</span>
                        <span class="gv7-group-stat">✅ ${completados}</span>
                        <span class="gv7-group-stat">🔵 ${enProgreso}</span>
                        ${criticos > 0 ? `<span class="gv7-group-stat">🔴 ${criticos}</span>` : ''}
                        <div class="gv7-progreso-mini">
                            <div class="gv7-progreso-mini-fill" style="width: ${porcentaje}%; background: ${colorProgreso};"></div>
                        </div>
                        <span>${porcentaje}%</span>
                    </div>
                </div>
            </td>
        </tr>`;
        
        if (estaAbierto) {
            for (const n of notasGrupo) {
                let startDiff = n.inicio.diff(rangoInicio, 'days');
                if (startDiff < 0) startDiff = 0;
                let endDiff = n.fin.diff(rangoInicio, 'days');
                if (endDiff > totalDias) endDiff = totalDias;
                
                const duracion = Math.max(endDiff - startDiff, 1);
                const left = (startDiff / totalDias) * 100;
                const width = Math.max((duracion / totalDias) * 100, 1);
                
                const pathEsc = n.path.replace(/'/g, "\\'").replace(/"/g, '\\"');
                
                filasHTML += `
                <tr class="gv7-nota-row">
                    <td>
                        <span class="gv7-nota-id">${n.id || '?'}</span>
                        <a class="gv7-nota-link" href="#" onclick="app.workspace.openLinkText('${pathEsc}', '', false); return false;">${n.nombre}</a>
                        ${n.subtitulo ? `<div class="gv7-nota-subtitle">${n.subtitulo}</div>` : ''}
                    </td>
                    <td><span class="gv7-badge" style="background: ${n.tipoColorLight}; color: ${n.tipoColor};">${n.tipoIcon} ${n.tipo}</span></td>
                    <td><span class="gv7-badge" style="background: ${n.colorEstadoLight}; color: ${n.colorEstado};">${n.iconoEstado}</span></td>
                    <td><span title="${n.prioridad}">${n.prioridadIcono}</span></td>
                    <td>${n.bioma ? `<span style="color: ${n.biomaColor};" title="${n.bioma}">◉</span>` : '-'}</td>
                    <td style="font-size:0.55rem; font-family: var(--font-monospace);">${n.mtime.format('DD/MM/YY')}</td>
                    <td>
                        <div class="gv7-timeline">
                            ${hoyPos >= 0 ? `<div class="gv7-today-marker" style="left: ${hoyPos}%;"></div>` : ''}
                            <div class="gv7-timeline-bar" style="left: ${left}%; width: ${width}%; background: ${n.tipoColor};" onclick="event.stopPropagation(); app.workspace.openLinkText('${pathEsc}', '', false)"></div>
                        </div>
                    </td>
                </tr>`;
            }
        }
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // VISTA DE PROGRESO POR CAPÍTULO
    // ═══════════════════════════════════════════════════════════════════════
    
    let progresoCapHTML = '';
    
    for (const [volKey, volConfig] of Object.entries(CONFIG.indice.volumenes)) {
        const volProgreso = getProgresoVolumen(todasNotas, volKey);
        
        progresoCapHTML += `<div class="gv7-cap-section">
            <div class="gv7-cap-section-title">${volConfig.icon} Vol. ${volKey}: ${volConfig.nombre} (${volProgreso.existentes}/${volProgreso.total})</div>`;
        
        for (const cap of volConfig.capitulos) {
            const info = stats.porCapitulo[cap];
            if (!info) continue;
            
            const porcentaje = info.total > 0 ? Math.round((info.existentes / info.total) * 100) : 0;
            const prioIcon = CONFIG.prioridad[info.prioridad]?.icon || '⚪';
            const colorProg = porcentaje < 30 ? "#ef4444" : porcentaje < 70 ? "#f59e0b" : "#22c55e";
            const capNombre = CONFIG.indice.capitulos[cap]?.nombre || cap;
            
            progresoCapHTML += `
            <div class="gv7-cap-row">
                <span class="gv7-cap-label">${prioIcon} ${cap}: ${capNombre}</span>
                <div class="gv7-cap-bar">
                    <div class="gv7-cap-fill" style="width: ${porcentaje}%; background: ${colorProg};">${porcentaje > 15 ? porcentaje + '%' : ''}</div>
                </div>
                <span class="gv7-cap-nums">${info.existentes}/${info.total}</span>
            </div>`;
        }
        
        progresoCapHTML += '</div>';
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // VISTA DE CALENDARIO
    // ═══════════════════════════════════════════════════════════════════════
    
    let calendarHTML = '';
    if (st.vista === 'calendario') {
        const primerDia = moment([st.anio, st.mes, 1]);
        const diasEnMes = primerDia.daysInMonth();
        const offset = primerDia.day();
        
        let diasHTML = '';
        
        // Días del mes anterior
        for (let i = 0; i < offset; i++) {
            const d = primerDia.clone().subtract(offset - i, 'days');
            diasHTML += `<div class="gv7-cal-day other"><div class="gv7-cal-day-num">${d.date()}</div></div>`;
        }
        
        // Días del mes actual
        for (let d = 1; d <= diasEnMes; d++) {
            const fecha = moment([st.anio, st.mes, d]);
            const esHoy = fecha.isSame(hoy, 'day');
            const eventos = notas.filter(n => fecha.isSameOrAfter(n.inicio, 'day') && fecha.isSameOrBefore(n.fin, 'day'));
            
            let evHTML = '';
            eventos.slice(0, 3).forEach(n => {
                const pe = n.path.replace(/'/g, "\\'");
                evHTML += `<div class="gv7-cal-event" style="background: ${n.tipoColor};" onclick="app.workspace.openLinkText('${pe}', '', false)" title="${n.nombre}">${n.id || n.nombre.substring(0,8)}</div>`;
            });
            if (eventos.length > 3) evHTML += `<div class="gv7-cal-more">+${eventos.length - 3} más</div>`;
            
            diasHTML += `<div class="gv7-cal-day ${esHoy ? 'today' : ''}"><div class="gv7-cal-day-num">${d}</div>${evHTML}</div>`;
        }
        
        calendarHTML = `
        <div class="gv7-calendar">
            <div class="gv7-cal-header">
                <button class="gv7-cal-nav" onclick="window.gv7CalPrev()">◀</button>
                <span class="gv7-cal-title">${CONFIG.meses[st.mes]} ${st.anio}</span>
                <button class="gv7-cal-nav" onclick="window.gv7CalNext()">▶</button>
                <button class="gv7-preset-btn" onclick="window.gv7CalHoy()">Hoy</button>
            </div>
            <div class="gv7-cal-grid">
                <div class="gv7-cal-weekday">Dom</div><div class="gv7-cal-weekday">Lun</div><div class="gv7-cal-weekday">Mar</div>
                <div class="gv7-cal-weekday">Mié</div><div class="gv7-cal-weekday">Jue</div><div class="gv7-cal-weekday">Vie</div><div class="gv7-cal-weekday">Sáb</div>
                ${diasHTML}
            </div>
        </div>`;
    }
    
    // ═══════════════════════════════════════════════════════════════════════
    // HTML COMPLETO
    // ═══════════════════════════════════════════════════════════════════════

    return `
${estilos}
<div class="gv7-container">
    <div class="gv7-header">
        <div class="gv7-header-top">
            <h2>📚 ${CONFIG.indice.proyecto.nombre}</h2>
            <div class="gv7-header-btns">
                <button class="gv7-header-btn ${st.mostrarSoloCriticos ? 'active' : ''}" onclick="window.gv7.mostrarSoloCriticos=!window.gv7.mostrarSoloCriticos; window.renderGV7();">🔴 Críticos</button>
                <button class="gv7-header-btn ${st.mostrarSoloPendientes ? 'active' : ''}" onclick="window.gv7.mostrarSoloPendientes=!window.gv7.mostrarSoloPendientes; window.renderGV7();">📝 Pendientes</button>
                <button class="gv7-header-btn" onclick="window.renderGV7()">🔄 Actualizar</button>
            </div>
        </div>
        <div class="gv7-progreso-global">
            <div class="gv7-progreso-item">
                <div class="gv7-progreso-num">${progreso.existentes}/${progreso.totalEsperado}</div>
                <div class="gv7-progreso-bar">
                    <div class="gv7-progreso-fill" style="width: ${progreso.porcentajeCreacion}%; background: #3b82f6;"></div>
                </div>
                <div class="gv7-progreso-label">📄 Creados (${progreso.porcentajeCreacion}%)</div>
            </div>
            <div class="gv7-progreso-item">
                <div class="gv7-progreso-num">${progreso.completados}</div>
                <div class="gv7-progreso-bar">
                    <div class="gv7-progreso-fill" style="width: ${progreso.porcentajeCompletado}%; background: #22c55e;"></div>
                </div>
                <div class="gv7-progreso-label">✅ Completos (${progreso.porcentajeCompletado}%)</div>
            </div>
            <div class="gv7-progreso-item">
                <div class="gv7-progreso-num">${progreso.enProgreso}</div>
                <div class="gv7-progreso-bar">
                    <div class="gv7-progreso-fill" style="width: ${Math.round((progreso.enProgreso/progreso.existentes)*100) || 0}%; background: #f59e0b;"></div>
                </div>
                <div class="gv7-progreso-label">🔵 En Progreso</div>
            </div>
            <div class="gv7-progreso-item">
                <div class="gv7-progreso-num">${progreso.criticos}</div>
                <div class="gv7-progreso-bar">
                    <div class="gv7-progreso-fill" style="width: 100%; background: ${progreso.criticos > 0 ? '#dc2626' : '#22c55e'};"></div>
                </div>
                <div class="gv7-progreso-label">🔴 Críticos Pendientes</div>
            </div>
        </div>
    </div>
    
    <div class="gv7-stats">
        <div class="gv7-stat ${st.filtroEstado === 'Todos' ? 'active' : ''}" onclick="window.gv7.filtroEstado='Todos'; window.renderGV7();">
            <div class="gv7-stat-num">${stats.total}</div>
            <div class="gv7-stat-label">Total</div>
        </div>
        <div class="gv7-stat ${st.filtroEstado === 'Completado' ? 'active' : ''}" onclick="window.gv7.filtroEstado='Completado'; window.renderGV7();">
            <div class="gv7-stat-icon">✅</div>
            <div class="gv7-stat-num">${stats.completado}</div>
            <div class="gv7-stat-label">Completo</div>
        </div>
        <div class="gv7-stat ${st.filtroEstado === 'En Progreso' ? 'active' : ''}" onclick="window.gv7.filtroEstado='En Progreso'; window.renderGV7();">
            <div class="gv7-stat-icon">🔵</div>
            <div class="gv7-stat-num">${stats.enProgreso}</div>
            <div class="gv7-stat-label">Progreso</div>
        </div>
        <div class="gv7-stat ${st.filtroEstado === 'Pendiente' ? 'active' : ''}" onclick="window.gv7.filtroEstado='Pendiente'; window.renderGV7();">
            <div class="gv7-stat-icon">📝</div>
            <div class="gv7-stat-num">${stats.pendiente}</div>
            <div class="gv7-stat-label">Pendiente</div>
        </div>
        ${Object.entries(stats.porTipo).filter(([t,c]) => c > 0).slice(0, 5).map(([tipo, count]) => `
            <div class="gv7-stat ${st.filtroTipo === tipo ? 'active' : ''}" onclick="window.gv7.filtroTipo='${tipo}'; window.renderGV7();" style="border-left: 3px solid ${CONFIG.tipos[tipo]?.bg || '#666'};">
                <div class="gv7-stat-icon">${CONFIG.tipos[tipo]?.icon || '📄'}</div>
                <div class="gv7-stat-num">${count}</div>
                <div class="gv7-stat-label">${tipo}</div>
            </div>
        `).join('')}
    </div>
    
    <div class="gv7-toolbar">
        <div class="gv7-btn-group">
            <button class="gv7-btn ${st.vista === 'gantt' ? 'active' : ''}" onclick="window.gv7.vista='gantt'; window.renderGV7();">📊 Gantt</button>
            <button class="gv7-btn ${st.vista === 'calendario' ? 'active' : ''}" onclick="window.gv7.vista='calendario'; window.renderGV7();">📅 Cal</button>
            <button class="gv7-btn ${st.vista === 'progreso' ? 'active' : ''}" onclick="window.gv7.vista='progreso'; window.renderGV7();">📈 Prog</button>
        </div>
        
        <span class="gv7-filtro-label">Agrupar:</span>
        <select class="gv7-select" onchange="window.gv7.agrupacion=this.value; window.renderGV7();">
            <option value="capitulo" ${st.agrupacion === 'capitulo' ? 'selected' : ''}>Capítulo</option>
            <option value="volumen" ${st.agrupacion === 'volumen' ? 'selected' : ''}>Volumen</option>
            <option value="tipo" ${st.agrupacion === 'tipo' ? 'selected' : ''}>Tipo</option>
            <option value="estado" ${st.agrupacion === 'estado' ? 'selected' : ''}>Estado</option>
            <option value="prioridad" ${st.agrupacion === 'prioridad' ? 'selected' : ''}>Prioridad</option>
            <option value="bioma" ${st.agrupacion === 'bioma' ? 'selected' : ''}>Bioma</option>
        </select>
        
        <button class="gv7-btn" onclick="window.gv7ExpandAll()" title="Expandir todo">▼ Todos</button>
        <button class="gv7-btn" onclick="window.gv7CollapseAll()" title="Colapsar todo">▶ Cerrar</button>
        
        <input type="text" class="gv7-search" placeholder="🔍 Buscar ID, título..." value="${st.busqueda}" oninput="window.gv7.busqueda=this.value; window.renderGV7();">
    </div>
    
    <div class="gv7-filtros-extra">
        <span class="gv7-filtro-label">Vol:</span>
        <select class="gv7-select" onchange="window.gv7.filtroVolumen=this.value; window.renderGV7();">${volumenesOptions}</select>
        
        <span class="gv7-filtro-label">Cap:</span>
        <select class="gv7-select" onchange="window.gv7.filtroCapitulo=this.value; window.renderGV7();">${capitulosOptions}</select>
        
        <span class="gv7-filtro-label">Tipo:</span>
        <select class="gv7-select" onchange="window.gv7.filtroTipo=this.value; window.renderGV7();">${tiposOptions}</select>
        
        <span class="gv7-filtro-label">Prio:</span>
        <select class="gv7-select" onchange="window.gv7.filtroPrioridad=this.value; window.renderGV7();">
            <option value="Todos">Todas</option>
            <option value="CRITICA" ${st.filtroPrioridad === 'CRITICA' ? 'selected' : ''}>🔴 Crítica</option>
            <option value="ALTA" ${st.filtroPrioridad === 'ALTA' ? 'selected' : ''}>🟡 Alta</option>
            <option value="MEDIA" ${st.filtroPrioridad === 'MEDIA' ? 'selected' : ''}>🔵 Media</option>
            <option value="BAJA" ${st.filtroPrioridad === 'BAJA' ? 'selected' : ''}>🟢 Baja</option>
        </select>
        
        <button class="gv7-btn" onclick="window.gv7LimpiarFiltros()" title="Limpiar filtros">🗑️ Reset</button>
    </div>
    
    ${st.vista === 'gantt' ? `
    <div class="gv7-date-range">
        <span class="gv7-filtro-label">📅 Rango:</span>
        <input type="date" class="gv7-date-input" value="${st.fechaInicio}" onchange="window.gv7.fechaInicio=this.value; window.renderGV7();">
        <span>→</span>
        <input type="date" class="gv7-date-input" value="${st.fechaFin}" onchange="window.gv7.fechaFin=this.value; window.renderGV7();">
        <button class="gv7-preset-btn" onclick="window.gv7SetRango(3)">3M</button>
        <button class="gv7-preset-btn" onclick="window.gv7SetRango(6)">6M</button>
        <button class="gv7-preset-btn" onclick="window.gv7SetRango(12)">1A</button>
        <label class="gv7-checkbox-label">
            <input type="checkbox" ${st.filtrarPorRango ? 'checked' : ''} onchange="window.gv7.filtrarPorRango=this.checked; window.renderGV7();">
            Filtrar por rango
        </label>
    </div>
    <div class="gv7-table-wrap">
        <table class="gv7-table">
            <thead>
                <tr>
                    <th style="width: 30%;">📝 Documento</th>
                    <th style="width: 9%;">Tipo</th>
                    <th style="width: 5%;">Est</th>
                    <th style="width: 4%;">Pri</th>
                    <th style="width: 4%;">Bio</th>
                    <th style="width: 8%;">Modif</th>
                    <th style="width: 40%;">Timeline</th>
                </tr>
            </thead>
            <tbody>
                ${filasHTML || '<tr><td colspan="7" style="text-align:center; padding:20px; color:var(--text-muted);">No hay documentos. Crea notas con el YAML correspondiente.</td></tr>'}
            </tbody>
        </table>
    </div>
    ` : st.vista === 'calendario' ? calendarHTML : `
    <div class="gv7-cap-progreso">
        ${progresoCapHTML}
    </div>
    `}
    
    <div class="gv7-footer">
        <div class="gv7-legend">
            <span style="font-weight:600;">Estados:</span>
            <div class="gv7-legend-item"><div class="gv7-legend-dot" style="background: ${CONFIG.colores.completado.bg};"></div>Completo</div>
            <div class="gv7-legend-item"><div class="gv7-legend-dot" style="background: ${CONFIG.colores.enProgreso.bg};"></div>Progreso</div>
            <div class="gv7-legend-item"><div class="gv7-legend-dot" style="background: ${CONFIG.colores.pendiente.bg};"></div>Pendiente</div>
            <div class="gv7-legend-item"><div class="gv7-legend-dot" style="background: ${CONFIG.colores.critico.bg};"></div>Crítico</div>
        </div>
        <div class="gv7-tipos-legend">
            ${Object.entries(CONFIG.tipos).slice(0, 6).map(([t, c]) => `<span class="gv7-tipo-badge" style="background: ${c.light}; color: ${c.bg};">${c.icon} ${t}</span>`).join('')}
        </div>
        <div>📊 ${notas.length} docs mostrados | ⏱️ ${moment().format('HH:mm DD/MM')}</div>
    </div>
</div>
`;
}

// ═══════════════════════════════════════════════════════════════════════════
// FUNCIÓN PRINCIPAL DE RENDERIZADO
// ═══════════════════════════════════════════════════════════════════════════

window.renderGV7 = function() {
    try {
        let todasNotas = obtenerNotas();
        let notas = filtrarNotas(todasNotas);
        const container = document.getElementById('gv7-root');
        if (container) container.innerHTML = crearHTML(notas, todasNotas);
    } catch(err) {
        console.error("Error renderGV7:", err);
        const container = document.getElementById('gv7-root');
        if (container) container.innerHTML = `<div style="padding:20px; color:#ef4444;">Error: ${err.message}</div>`;
    }
};

// ═══════════════════════════════════════════════════════════════════════════
// INICIALIZACIÓN
// ═══════════════════════════════════════════════════════════════════════════

const rootDiv = dv.el('div', '');
rootDiv.id = 'gv7-root';

try {
    let todasNotas = obtenerNotas();
    let notas = filtrarNotas(todasNotas);
    rootDiv.innerHTML = crearHTML(notas, todasNotas);
    console.log(`✅ Dashboard V7 cargado: ${todasNotas.length} notas encontradas`);
} catch(err) {
    rootDiv.innerHTML = `<div style="padding:20px; color:#ef4444; background: #fee2e2; border-radius: 8px;">
        <h3>❌ Error al cargar Dashboard</h3>
        <p>${err.message}</p>
        <pre style="font-size: 0.7rem; overflow: auto;">${err.stack}</pre>
    </div>`;
    console.error("Error inicializando GV7:", err);
}
```
