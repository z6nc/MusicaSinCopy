import yt_dlp
import os
import sys
import validators  
from tkinter import Tk, filedialog

def obtener_ruta_recursos():
    # Si el programa está empaquetado en un EXE
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    # Si el programa se corre como un script normal .py
    return os.path.dirname(os.path.abspath(__file__))

BASE_DIR = obtener_ruta_recursos()
# Definimos la ruta al ejecutable de ffmpeg que pusiste en tu carpeta
FFMPEG_PATH = os.path.join(BASE_DIR, "ffmpeg.exe")




# 1. Pedir la URL primero
intentos = 0
max_intentos = 3
URL_PLAYLIST = ""

while intentos < max_intentos:
    URL_PLAYLIST = input(f"\n[{intentos + 1}/{max_intentos}] Ingresa tu PlayList o video : ").strip()

    if not URL_PLAYLIST:
        print("No ingresaste nada. Saliendo...")
        exit()
    if validators.url(URL_PLAYLIST):
        print("URL válida. Procediendo...")
        break  # Rompe el bucle porque ya tenemos una URL correcta
    else:
        intentos += 1
        restantes = max_intentos - intentos
        print(f"URL inválida. Te quedan {restantes} intentos.")

if not validators.url(URL_PLAYLIST):
    print("\nDemasiados intentos fallidos. Cerrando programa.")
    exit()


# 2. Función para elegir carpeta
def SeleccionarCarpeta():
    root = Tk()
    root.withdraw() 
    root.attributes('-topmost', True) # Fuerza la ventana al frente
    ruta = filedialog.askdirectory()
    root.destroy() # Cierra completamente la instancia de Tkinter
    return ruta

RUTA_SAVE = SeleccionarCarpeta()


if not RUTA_SAVE:
    print("No seleccionaste ninguna carpeta. Saliendo...")
    exit()


# 3. Configuración de yt-dlp 
opciones = {
    'format': 'bestaudio/best',
    'outtmpl': os.path.join(RUTA_SAVE, '%(title)s.%(ext)s'),
    
    # --- CONFIGURACIÓN PARA MP3 Y PORTABILIDAD ---
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }],
    'ffmpeg_location': FFMPEG_PATH, # Aquí le dices que use TU ffmpeg.exe
}




# 4. Función para descargar el audio
def descargar_audio(url, opciones):
    with yt_dlp.YoutubeDL(opciones) as ydl:
       ydl.download([url])
       opciones['outtmpl'] = os.path.join(RUTA_SAVE, '%(title)s.%(ext)s')
# 5. Ejecutar
descargar_audio(URL_PLAYLIST, opciones)

# Al final de todo tu script:
print("\n--- Proceso finalizado ---")
input("Presiona Enter para cerrar esta ventana...")