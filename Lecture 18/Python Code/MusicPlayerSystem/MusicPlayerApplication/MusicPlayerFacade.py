from core.audio_engine import AudioEngine
from enums.device_type import DeviceType
from enums.play_strategy_type import PlayStrategyType
from managers.device_manager import DeviceManager
from managers.playlist_manager import PlaylistManager
from managers.strategy_manager import StrategyManager
from models.playlist import Playlist
from models.song import Song
from strategies.play_strategy import PlayStrategy


class MusicPlayerFacade:
    _instance = None

    def __init__(self):
        self.loaded_playlist: Playlist | None = None
        self.play_strategy: PlayStrategy | None = None
        self.audio_engine = AudioEngine()

    @classmethod
    def get_instance(cls) -> "MusicPlayerFacade":
        if cls._instance is None:
            cls._instance = MusicPlayerFacade()
        return cls._instance

    def connect_device(self, device_type: DeviceType) -> None:
        DeviceManager.get_instance().connect(device_type)

    def set_play_strategy(self, strategy_type: PlayStrategyType) -> None:
        self.play_strategy = StrategyManager.get_instance().get_strategy(strategy_type)

    def load_playlist(self, name: str) -> None:
        self.loaded_playlist = PlaylistManager.get_instance().get_playlist(name)
        if self.play_strategy is None:
            raise RuntimeError("Play strategy not set before loading.")
        self.play_strategy.set_playlist(self.loaded_playlist)

    def play_song(self, song: Song) -> None:
        if not DeviceManager.get_instance().has_output_device():
            raise RuntimeError("No audio device connected.")
        device = DeviceManager.get_instance().get_output_device()
        self.audio_engine.play(device, song)

    def pause_song(self, song: Song) -> None:
        if self.audio_engine.get_current_song_title() != song.title:
            raise RuntimeError(
                f'Cannot pause "{song.title}"; not currently playing.'
            )
        self.audio_engine.pause()

    def play_all_tracks(self) -> None:
        if self.loaded_playlist is None:
            raise RuntimeError("No playlist loaded.")
        while self.play_strategy.has_next():
            next_song = self.play_strategy.next()
            device = DeviceManager.get_instance().get_output_device()
            self.audio_engine.play(device, next_song)
        print(f"Completed playlist: {self.loaded_playlist.get_playlist_name()}")

    def play_next_track(self) -> None:
        if self.loaded_playlist is None:
            raise RuntimeError("No playlist loaded.")
        if self.play_strategy.has_next():
            next_song = self.play_strategy.next()
            device = DeviceManager.get_instance().get_output_device()
            self.audio_engine.play(device, next_song)
        else:
            print(f"Completed playlist: {self.loaded_playlist.get_playlist_name()}")

    def play_previous_track(self) -> None:
        if self.loaded_playlist is None:
            raise RuntimeError("No playlist loaded.")
        if self.play_strategy.has_previous():
            prev_song = self.play_strategy.previous()
            device = DeviceManager.get_instance().get_output_device()
            self.audio_engine.play(device, prev_song)
        else:
            print(f"Completed playlist: {self.loaded_playlist.get_playlist_name()}")

    def enqueue_next(self, song: Song) -> None:
        self.play_strategy.add_to_next(song)
