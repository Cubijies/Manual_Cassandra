Estructura para capítulo
/CAPITULO_6_KIT/
|
|-- index.html  <-- ESTE ES TU ARCHIVO PRINCIPAL DE APERTURA
|
|-- /assets/
|   |-- manual.pdf
|   |-- presentacion.pdf
|   |-- podcast.mp3
|   |-- video.mp4
|   |-- style.css
|   |-- logo.png

Estructura general
/MANUAL_DE_CAMPO_COMPLETO/
|
|-- index.html  <-- TU PÁGINA DE INICIO PRINCIPAL, EL DASHBOARD MAESTRO
|
|-- /assets/
|   |-- style.css
|   |-- logo.png
|   |-- script.js
|
|-- /capitulo_06/
|   |-- index.html  <-- El dashboard específico del Capítulo 6
|   |-- /assets/
|   |   |-- manual_cap6.pdf
|   |   |-- presentacion_cap6.pdf
|   |   |-- podcast_cap6.mp3
|   |   |-- video_cap6.mp4
|   |   |-- simulador_cap6.html
|
|-- /capitulo_07/
|   |-- index.html  <-- El dashboard específico del Capítulo 7
|   |-- /assets/
|   |   |-- manual_cap7.pdf
|   |   |-- ...etc.
|
|-- ... (y así para cada capítulo)

Index html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Manual de Campo para la Resiliencia Sistémica - Dashboard Maestro</title>
    <!-- (Aquí iría el <link> a tu archivo style.css y las fuentes) -->
    <style>
        /* (Aquí irían los estilos CSS para el banner y las tarjetas,
           similares a los que ya te he proporcionado) */
    </style>
</head>
<body>

    <div class="manual-header-banner">
        <h1>Manual de Campo para la Resiliencia Sistémica</h1>
        <p>Un compendio de conocimiento para la autosuficiencia.</p>
    </div>

    <main class="dashboard-grid">

        <!-- PLANTILLA DE TARJETA DE CAPÍTULO (Copia y pega este bloque para cada nuevo capítulo) -->
        <a href="capitulo_06/index.html" class="chapter-card">
            <div class="card-icon">[Icono SVG de un frasco de conserva]</div>
            <div class="card-title">Capítulo 6: Conservación de Alimentos</div>
            <div class="card-description">Técnicas de baja tecnología para transformar la cosecha en una despensa segura y duradera. Incluye secado, fermentación, curado y más.</div>
        </a>
        <!-- FIN DE LA PLANTILLA -->

        <a href="capitulo_07/index.html" class="chapter-card">
            <div class="card-icon">[Icono SVG de un animal]</div>
            <div class="card-title">Capítulo 7: Micro-ganadería</div>
            <div class="card-description">Integración de animales pequeños para la producción de proteína y fertilidad, incluyendo faenado y aprovechamiento de subproductos.</div>
        </a>

        <!-- Y así sucesivamente para los capítulos 8, 9, 10, 11, etc. -->
        
    </main>

    <footer>
        <p>Proyecto "Piedra Rosetta" - Versión Compilada 1.0</p>
    </footer>

</body>
</html>

### **Prompt para Crear el Dashboard en Otro Chat**

Cuando estés listo para trabajar en un nuevo capítulo en otro chat, puedes usar este prompt:
---
"Hola, vamos a crear el **Dashboard de Capítulo** para el **Capítulo [Número]: [Título del Capítulo]** de nuestro 'Manual de Campo para la Resiliencia Sistémica'.

Te proporciono la plantilla de código HTML que hemos diseñado. Por favor, toma esta plantilla y adáptala para el capítulo actual, actualizando las siguientes secciones marcadas como <!-- EDITAR -->:

1. El <title> de la página.
    
2. El <h1> (título) y el <p> (descripción) de la cabecera.
    
3. Todos los nombres de archivo en los enlaces href y las fuentes src para que correspondan a los nuevos activos de este capítulo (ej. manual_cap7.pdf, podcast_cap7.mp3, etc.).
4. Y también, añade una séptima tarjeta para la 'Biblioteca de Referencia', con enlaces a los siguientes libros: [lista de libros]    
---
Aquí está la plantilla base:  
[Pega aquí el código HTML completo que te acabo de dar]."
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    
    <!-- EDITAR: Título de la página -->
    <title>Capítulo 6: Conservación de Alimentos</title>
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Merriweather:wght@400;700&family=Lato:wght@400;700;900&family=Roboto+Mono&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --bg-color: #1a1a1b;
            --secondary-bg: #212122;
            --border-color: #343536;
            --text-color: #c5c6c7;
            --text-strong: #d7dadc;
            --primary-color: #4db8ff;
            --accent-color: #50E3C2; /* Un verde menta para contraste */
        }
        body {
            font-family: 'Lato', sans-serif;
            line-height: 1.7;
            color: var(--text-color);
            background-color: var(--bg-color);
            margin: 0;
            padding: 2rem;
        }
        .container {
            max-width: 1100px;
            margin: 0 auto;
        }
        .chapter-header {
            text-align: center;
            margin-bottom: 3rem;
            padding-bottom: 1.5rem;
            border-bottom: 1px solid var(--border-color);
        }
        .chapter-header .chapter-number {
            font-family: 'Roboto Mono', monospace;
            font-size: 1rem;
            color: var(--primary-color);
            margin-bottom: 0.5rem;
            text-transform: uppercase;
        }
        .chapter-header h1 {
            font-family: 'Merriweather', serif;
            font-size: 3rem;
            color: var(--text-strong);
            margin: 0;
        }
        .chapter-header p {
            font-size: 1.2rem;
            color: var(--text-color);
            max-width: 700px;
            margin: 0.5rem auto 0;
        }
        .asset-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
        }
        .asset-card {
            background-color: var(--secondary-bg);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 1.5rem;
            display: flex;
            flex-direction: column;
            transition: all 0.3s ease;
        }
        .asset-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            border-color: var(--accent-color);
        }
        .asset-card .asset-icon {
            font-size: 2.5rem;
            color: var(--accent-color);
            margin-bottom: 1rem;
        }
        .asset-card h2 {
            font-family: 'Lato', sans-serif;
            font-weight: 900;
            font-size: 1.3rem;
            color: var(--text-strong);
            margin: 0 0 0.5rem 0;
        }
        .asset-card p {
            margin: 0 0 1.5rem 0;
            flex-grow: 1;
        }
        .asset-button {
            display: inline-block;
            text-decoration: none;
            padding: 10px 20px;
            background-color: var(--accent-color);
            color: var(--bg-color);
            font-weight: 700;
            border-radius: 5px;
            text-align: center;
            transition: background-color 0.2s;
        }
        .asset-button:hover {
            background-color: white;
        }
        .modal {
            display: none;
            position: fixed;
            z-index: 1000;
            left: 0; top: 0;
            width: 100%; height: 100%;
            background-color: rgba(0,0,0,0.8);
            justify-content: center;
            align-items: center;
        }
        .modal-content {
            padding: 20px;
            background: var(--secondary-bg);
            max-width: 80vw;
            max-height: 80vh;
            overflow: auto;
            position: relative;
        }
        .modal-close {
            position: absolute;
            top: 15px; right: 25px;
            color: white;
            font-size: 30px;
            font-weight: bold;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <div class="container">
        <header class="chapter-header">
            <!-- ... (título del capítulo) ... -->
        </header>

        <main class="asset-grid">

            <!-- Activo 1: Manual PDF -->
            <div class="asset-card">
                <!-- ... -->
                <a href="assets/manual_cap6.pdf" target="_blank" class="asset-button">Leer Manual</a>
            </div>

            <!-- Activo 2: Presentación -->
            <div class="asset-card">
                <!-- ... -->
                <a href="assets/presentacion_cap6.pdf" target="_blank" class="asset-button">Ver Presentación</a>
            </div>

            <!-- Activo 3: Podcast -->
            <div class="asset-card">
                <!-- ... -->
                <a href="#" class="asset-button" onclick="openModal('audio-modal')">Escuchar Podcast</a>
            </div>

            <!-- Activo 4: Video Tutorial -->
            <div class="asset-card">
                <!-- ... -->
                <a href="#" class="asset-button" onclick="openModal('video-modal')">Ver Video</a>
            </div>

            <!-- Activo 5: Simulador -->
            <div class="asset-card">
                <!-- ... -->
                <a href="assets/simulador_cap6.html" target="_blank" class="asset-button">Iniciar Simulación</a>
            </div>

            <!-- Activo 6: Manual HTML Completo -->
            <div class="asset-card">
                <!-- ... -->
                <a href="../Manual_Completo.html" target="_blank" class="asset-button">Explorar Archivo</a>
            </div>

            <!-- === NUEVA TARJETA AÑADIDA === -->
            <div class="asset-card">
                <div class="asset-icon">📚</div>
                <h2>Biblioteca de Referencia</h2>
                <p>Accede a los libros y manuales fundamentales recomendados para este capítulo. Recursos completos para un estudio en profundidad y consulta técnica.</p>
                
                <!-- EDITAR: Enlace al primer libro PDF -->
                <a href="assets/bibliografia/Libro_Ejemplo_1.pdf" target="_blank" class="asset-button" style="margin-bottom: 10px;">Abrir "Libro Ejemplo 1"</a>
                
                <!-- EDITAR: Copia y pega esta línea para cada libro adicional -->
                <a href="assets/bibliografia/Libro_Ejemplo_2.pdf" target="_blank" class="asset-button" style="margin-bottom: 10px;">Abrir "Libro Ejemplo 2"</a>
            </div>
            <!-- === FIN DE LA NUEVA TARJETA === -->

        </main>
    </div>

    <!-- Modales para Audio y Video -->
    <div id="audio-modal" class="modal" onclick="closeModal('audio-modal')">
        <div class="modal-content" onclick="event.stopPropagation()">
            <span class="modal-close" onclick="closeModal('audio-modal')">&times;</span>
            <h2>Podcast: Capítulo 6</h2>
            <!-- EDITAR: Nombre del archivo de Audio -->
            <audio controls style="width: 100%;" src="assets/podcast_cap6.mp3"></audio>
        </div>
    </div>

    <div id="video-modal" class="modal" onclick="closeModal('video-modal')">
        <div class="modal-content" onclick="event.stopPropagation()">
            <span class="modal-close" onclick="closeModal('video-modal')">&times;</span>
            <h2>Video: Capítulo 6</h2>
            <!-- EDITAR: Nombre del archivo de Video -->
            <video controls style="width: 100%;" src="assets/video_cap6.mp4"></video>
        </div>
    </div>

    <script>
        function openModal(modalId) {
            document.getElementById(modalId).style.display = "flex";
        }
        function closeModal(modalId) {
            const modal = document.getElementById(modalId);
            modal.style.display = "none";
            // Detener la reproducción de audio/video al cerrar
            const media = modal.querySelector('audio, video');
            if (media) {
                media.pause();
                media.currentTime = 0;
            }
        }
    </script>
</body>
</html>

### **Plantilla de Código para el index.html de un Capítulo**

**Instrucciones:**

1. Dentro de la carpeta de un capítulo (ej. capitulo_06/), crea un archivo de texto y nómbralo index.html.
    
2. Copia y pega el siguiente código completo en ese archivo.
    
3. Edita las secciones marcadas con <!-- EDITAR --> para que coincidan con el capítulo específico.