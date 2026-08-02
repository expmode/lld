from models.playlist import Playlist
from models.song import Song


class PlaylistManager:
    _instance = None

    def __init__(self):
        self.playlists: dict[str, Playlist] = {}

    @classmethod
    def get_instance(cls) -> "PlaylistManager":
        if cls._instance is None:
            cls._instance = PlaylistManager()
        return cls._instance

    def create_playlist(self, name: str) -> None:
        if name in self.playlists:
            raise RuntimeError(f'Playlist "{name}" already exists.')
        self.playlists[name] = Playlist(name)

    def add_song_to_playlist(self, playlist_name: str, song: Song) -> None:
        if playlist_name not in self.playlists:
            raise RuntimeError(f'Playlist "{playlist_name}" not found.')
        self.playlists[playlist_name].add_song_to_playlist(song)

    def get_playlist(self, name: str) -> Playlist:
        if name not in self.playlists:
            raise RuntimeError(f'Playlist "{name}" not found.')
        return self.playlists[name]
