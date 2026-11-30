from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window

from music_library import scan_music
from audio_player import AudioPlayer

Window.clearcolor = (0.04, 0.04, 0.07, 1)

PURPLE = (0.55, 0.25, 0.9, 1)
DARK = (0.08, 0.08, 0.13, 1)


class VibePlayerApp(App):

    def build(self):
        self.player = None
        self.songs = []
        self.current_index = -1

        root = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=10
        )

        title = Label(
            text="[color=bb88ff]VIBE[/color] [color=ffffff]PLAYER[/color]",
            markup=True,
            font_size=27,
            size_hint=(1, 0.10)
        )

        subtitle = Label(
            text="YOUR MUSIC. YOUR VIBE.",
            font_size=12,
            color=(0.7, 0.65, 0.8, 1),
            size_hint=(1, 0.05)
        )

        artwork = Label(
            text="[color=bb88ff]♫[/color]",
            markup=True,
            font_size=90,
            size_hint=(1, 0.25)
        )

        self.song_title = Label(
            text="Select a song",
            font_size=20,
            bold=True,
            size_hint=(1, 0.08)
        )

        self.artist = Label(
            text="Your library",
            font_size=13,
            color=(0.7, 0.65, 0.8, 1),
            size_hint=(1, 0.05)
        )

        controls = GridLayout(
            cols=3,
            spacing=12,
            size_hint=(1, 0.12)
        )

        previous = Button(
            text="⏮",
            background_color=DARK,
            font_size=25
        )

        self.play_btn = Button(
            text="▶",
            background_color=PURPLE,
            font_size=30
        )

        next_btn = Button(
            text="⏭",
            background_color=DARK,
            font_size=25
        )

        previous.bind(on_press=self.previous_song)
        self.play_btn.bind(on_press=self.toggle_play)
        next_btn.bind(on_press=self.next_song)

        controls.add_widget(previous)
        controls.add_widget(self.play_btn)
        controls.add_widget(next_btn)

        library_title = Label(
            text="[color=bb88ff]♫ MUSIC LIBRARY[/color]",
            markup=True,
            font_size=18,
            size_hint=(1, 0.08)
        )

        scroll = ScrollView()

        self.song_list = BoxLayout(
            orientation="vertical",
            spacing=8,
            size_hint_y=None
        )

        self.song_list.bind(
            minimum_height=self.song_list.setter("height")
        )

        scroll.add_widget(self.song_list)

        root.add_widget(title)
        root.add_widget(subtitle)
        root.add_widget(artwork)
        root.add_widget(self.song_title)
        root.add_widget(self.artist)
        root.add_widget(controls)
        root.add_widget(library_title)
        root.add_widget(scroll)

        self.load_songs()

        return root

    def load_songs(self):
        self.songs = scan_music()

        for index, song in enumerate(self.songs):
            item = Button(
                text="♫  " + song["title"],
                size_hint_y=None,
                height=55,
                background_color=DARK
            )

            item.bind(
                on_press=lambda instance, i=index: self.play_song(i)
            )

            self.song_list.add_widget(item)

        if not self.songs:
            self.song_list.add_widget(
                Label(
                    text="No audio files found",
                    size_hint_y=None,
                    height=50
                )
            )

    def play_song(self, index):
        if not self.songs:
            return

        self.current_index = index
        song = self.songs[index]

        self.song_title.text = song["title"]
        self.artist.text = "Playing from your library"

        try:
            if self.player is None:
                self.player = AudioPlayer()

            self.player.play(song["path"])
            self.play_btn.text = "⏸"

        except Exception as error:
            self.artist.text = "Playback error"
            print("Playback error:", error)

    def toggle_play(self, instance):
        if self.player is None:
            if self.songs:
                self.play_song(0)
            return

        if self.play_btn.text == "▶":
            self.player.resume()
            self.play_btn.text = "⏸"
        else:
            self.player.pause()
            self.play_btn.text = "▶"

    def next_song(self, instance):
        if self.songs:
            index = (self.current_index + 1) % len(self.songs)
            self.play_song(index)

    def previous_song(self, instance):
        if self.songs:
            index = (self.current_index - 1) % len(self.songs)
            self.play_song(index)


VibePlayerApp().run()
