from kivy.core.audio import SoundLoader


class AudioPlayer:

    def __init__(self):
        self.sound = None
        self.current_song = None
        self.is_paused = False

    def play(self, path):
        self.stop()

        self.sound = SoundLoader.load(path)

        if self.sound is None:
            print("Unable to load audio:", path)
            return False

        self.sound.play()
        self.current_song = path
        self.is_paused = False
        return True

    def pause(self):
        if self.sound:
            self.sound.stop()
            self.is_paused = True

    def resume(self):
        if self.sound and self.is_paused:
            self.sound.play()
            self.is_paused = False

    def stop(self):
        if self.sound:
            self.sound.stop()
            self.sound = None

        self.current_song = None
        self.is_paused = False

    def set_volume(self, value):
        if self.sound:
            self.sound.volume = max(0.0, min(1.0, float(value)))
