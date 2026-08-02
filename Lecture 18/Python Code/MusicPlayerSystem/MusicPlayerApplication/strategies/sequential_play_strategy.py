from models.playlist import Playlist
from models.song import Song
from strategies.play_strategy import PlayStrategy


class SequentialPlayStrategy(PlayStrategy):
    def __init__(self):
        self.current_playlist: Playlist | None = None
        self.current_index = -1

    def set_playlist(self, playlist: Playlist) -> None:
        self.current_playlist = playlist
        self.current_index = -1

    def has_next(self) -> bool:
        return (self.current_index + 1) < self.current_playlist.get_size()

    def next(self) -> Song:
        if self.current_playlist is None or self.current_playlist.get_size() == 0:
            raise RuntimeError("No playlist loaded or playlist is empty.")
        self.current_index += 1
        return self.current_playlist.get_songs()[self.current_index]

    def has_previous(self) -> bool:
        return (self.current_index - 1) > 0

    def previous(self) -> Song:
        if self.current_playlist is None or self.current_playlist.get_size() == 0:
            raise RuntimeError("No playlist loaded or playlist is empty.")
        self.current_index -= 1
        return self.current_playlist.get_songs()[self.current_index]
