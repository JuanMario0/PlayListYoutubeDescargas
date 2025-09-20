
import os
import yt_dlp

# URL de la playlist (cambia esto por la tuya)
playlist_url = "https://youtube.com/playlist?list=PLIAXtzDUuDx_aw9pZnzh-iVq6-h6l3mmX&si=hOSy0VyUNEund9_i"
download_path = "videos_playlist"
# Carpeta destino

if not os.path.exists(download_path):
    os.makedirs(download_path)

ydl_opts = {
    'outtmpl': os.path.join(download_path, '%(title)s.%(ext)s'),
    'format': 'mp4[ext=mp4][vcodec!=none][acodec!=none]/best',
    'merge_output_format': None,  # no usa ffmpeg
    'ignoreerrors': True,         # 👈 sigue aunque haya videos eliminados
    'continue_dl': True           # 👈 si se corta la conexión, reanuda
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([playlist_url])