import random

from models.playlist import Playlist
from models.song import Song
from strategies.play_strategy import PlayStrategy


class RandomPlayStrategy(PlayStrategy):
    def __init__(self):
        self.current_playlist: Playlist | None = None
        self.remaining_songs: list[Song] = []
        self.history: list[Song] = []

    def set_playlist(self, playlist: Playlist) -> None:
        self.current_playlist = playlist
        if self.current_playlist is None or self.current_playlist.get_size() == 0:
            return

        self.remaining_songs = list(self.current_playlist.get_songs())
        self.history = []

    def has_next(self) -> bool:
        return self.current_playlist is not None and len(self.remaining_songs) > 0

    def next(self) -> Song:
        if self.current_playlist is None or self.current_playlist.get_size() == 0:
            raise RuntimeError("No playlist loaded or playlist is empty.")
        if not self.remaining_songs:
            raise RuntimeError("No songs left to play")

        idx = random.randint(0, len(self.remaining_songs) - 1)
        selected_song = self.remaining_songs[idx]

        last_index = len(self.remaining_songs) - 1
        self.remaining_songs[idx] = self.remaining_songs[last_index]
        self.remaining_songs.pop()

        self.history.append(selected_song)
        return selected_song

    def has_previous(self) -> bool:
        return len(self.history) > 0

    def previous(self) -> Song:
        if not self.history:
            raise RuntimeError("No previous song available.")
        return self.history.pop()
