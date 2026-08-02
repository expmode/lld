from device.i_audio_output_device import IAudioOutputDevice
from models.song import Song


class AudioEngine:
    def __init__(self):
        self.current_song: Song | None = None
        self.song_is_paused = False

    def get_current_song_title(self) -> str:
        if self.current_song is not None:
            return self.current_song.title
        return ""

    def is_paused(self) -> bool:
        return self.song_is_paused

    def play(self, audio_output_device: IAudioOutputDevice, song: Song) -> None:
        if song is None:
            raise RuntimeError("Cannot play a null song.")

        if self.song_is_paused and song is self.current_song:
            self.song_is_paused = False
            print(f"Resuming song: {song.title}")
            audio_output_device.play_audio(song)
            return

        self.current_song = song
        self.song_is_paused = False
        print(f"Playing song: {song.title}")
        audio_output_device.play_audio(song)

    def pause(self) -> None:
        if self.current_song is None:
            raise RuntimeError("No song is currently playing to pause.")
        if self.song_is_paused:
            raise RuntimeError("Song is already paused.")
        self.song_is_paused = True
        print(f"Pausing song: {self.current_song.title}")
