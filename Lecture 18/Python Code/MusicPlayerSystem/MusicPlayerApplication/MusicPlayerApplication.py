from enums.device_type import DeviceType
from enums.play_strategy_type import PlayStrategyType
from managers.playlist_manager import PlaylistManager
from models.song import Song
from MusicPlayerFacade import MusicPlayerFacade


class MusicPlayerApplication:
    _instance = None

    def __init__(self):
        self.song_library: list[Song] = []

    @classmethod
    def get_instance(cls) -> "MusicPlayerApplication":
        if cls._instance is None:
            cls._instance = MusicPlayerApplication()
        return cls._instance

    def create_song_in_library(self, title: str, artist: str, path: str) -> None:
        new_song = Song(title, artist, path)
        self.song_library.append(new_song)

    def find_song_by_title(self, title: str) -> Song | None:
        for song in self.song_library:
            if song.title == title:
                return song
        return None

    def create_playlist(self, playlist_name: str) -> None:
        PlaylistManager.get_instance().create_playlist(playlist_name)

    def add_song_to_playlist(self, playlist_name: str, song_title: str) -> None:
        song = self.find_song_by_title(song_title)
        if song is None:
            raise RuntimeError(f'Song "{song_title}" not found in library.')
        PlaylistManager.get_instance().add_song_to_playlist(playlist_name, song)

    def connect_audio_device(self, device_type: DeviceType) -> None:
        MusicPlayerFacade.get_instance().connect_device(device_type)

    def select_play_strategy(self, strategy_type: PlayStrategyType) -> None:
        MusicPlayerFacade.get_instance().set_play_strategy(strategy_type)

    def load_playlist(self, playlist_name: str) -> None:
        MusicPlayerFacade.get_instance().load_playlist(playlist_name)

    def play_single_song(self, song_title: str) -> None:
        song = self.find_song_by_title(song_title)
        if song is None:
            raise RuntimeError(f'Song "{song_title}" not found.')
        MusicPlayerFacade.get_instance().play_song(song)

    def pause_current_song(self, song_title: str) -> None:
        song = self.find_song_by_title(song_title)
        if song is None:
            raise RuntimeError(f'Song "{song_title}" not found.')
        MusicPlayerFacade.get_instance().pause_song(song)

    def play_all_tracks_in_playlist(self) -> None:
        MusicPlayerFacade.get_instance().play_all_tracks()

    def play_previous_track_in_playlist(self) -> None:
        MusicPlayerFacade.get_instance().play_previous_track()

    def queue_song_next(self, song_title: str) -> None:
        song = self.find_song_by_title(song_title)
        if song is None:
            raise RuntimeError(f'Song "{song_title}" not found.')
        MusicPlayerFacade.get_instance().enqueue_next(song)
