from kivy.utils import platform
from kivy.storage.jsonstore import JsonStore
import os


MUSIC_EXTENSIONS = (
    ".mp3",
    ".wav",
    ".ogg",
    ".m4a",
    ".flac",
    ".aac",
)


def scan_music():
    songs = []

    if platform == "android":
        try:
            from jnius import autoclass

            Environment = autoclass("android.os.Environment")
            Music = Environment.getExternalStoragePublicDirectory(
                Environment.DIRECTORY_MUSIC
            )

            music_folder = str(Music.getAbsolutePath())

            if os.path.exists(music_folder):
                for root, dirs, files in os.walk(music_folder):
                    for file in files:
                        if file.lower().endswith(MUSIC_EXTENSIONS):
                            songs.append({
                                "title": os.path.splitext(file)[0],
                                "path": os.path.join(root, file)
                            })

        except Exception as error:
            print("Android music scan error:", error)

    else:
        music_folder = os.path.expanduser("~/storage/shared/Music")

        if os.path.exists(music_folder):
            for root, dirs, files in os.walk(music_folder):
                for file in files:
                    if file.lower().endswith(MUSIC_EXTENSIONS):
                        songs.append({
                            "title": os.path.splitext(file)[0],
                            "path": os.path.join(root, file)
                        })

    return songs
