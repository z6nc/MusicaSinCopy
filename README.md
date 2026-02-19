# 🎵 YouTube Audio Downloader (MP3)

Un descargador masivo y portable de listas de reproducción de YouTube, desarrollado en Python y optimizado para la automatización de bibliotecas musicales personales.

## 🚀 ¿Qué es?
Es una herramienta de escritorio ligera que permite extraer el audio de videos individuales o listas de reproducción (playlists) completas de YouTube, convirtiéndolos automáticamente a formato **MP3** de alta calidad (192kbps).

## 🛠️ ¿Para qué sirve?
- **Descargas masivas:** Procesa cientos de canciones con un solo clic pegando el enlace de una playlist.
- **Portabilidad total:** No requiere instalación de Python ni configuración de variables de entorno en Windows.
- **Organización automática:** Permite elegir la carpeta de destino mediante una interfaz gráfica.

## 📥 Cómo usarlo (Instalación)
No necesitas instalar nada. El programa está listo para usar en la sección de **Releases**:

1. Ve a la pestaña de [Releases](https://github.com/TU_USUARIO/TU_REPO/releases) y descarga el archivo comprimido.
2. **Importante:** Asegúrate de que el archivo `DescargadorARX.exe` esté en la misma carpeta que `ffmpeg.exe` y `ffprobe.exe`.
3. Ejecuta `DescargadorARX.exe`.

### 📋 Procedimiento de uso:
1. **Copiar URL:** Copia el enlace de un video o una Playlist de YouTube desde tu navegador.
2. **Ingresar URL:** Pégala en la consola cuando el programa te lo solicite.
3. **Elegir Destino:** Se abrirá una ventana para que selecciones la carpeta donde quieres guardar tus canciones.
4. **¡Listo!:** El programa descargará y convertirá todo automáticamente. Al finalizar, presiona Enter para cerrar.

## 📦 Tecnologías y Librerías usadas
Para la construcción de esta herramienta se utilizaron:

- **[Python](https://www.python.org/):** Lenguaje base del proyecto.
- **[yt-dlp](https://github.com/yt-dlp/yt-dlp):** El motor más potente para la extracción de contenido multimedia de YouTube.
- **[FFmpeg](https://ffmpeg.org/):** El estándar de oro en la industria para la conversión y procesamiento de audio/video.
- **[Tkinter](https://docs.python.org/3/library/tkinter.html):** Para la gestión de la interfaz de selección de directorios.
- **[Validators](https://pypi.org/project/validators/):** Para asegurar que las entradas del usuario sean URLs seguras.

## ⭐ Apoya el proyecto
Si esta herramienta te ha sido útil para organizar tu música, por favor **deja tu estrella** en este repositorio. ¡Me motiva a seguir creando herramientas de código abierto!

