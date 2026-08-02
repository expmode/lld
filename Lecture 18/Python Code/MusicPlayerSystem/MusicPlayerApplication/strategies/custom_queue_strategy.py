from collections import deque

from models.playlist import Playlist
from models.song import Song
from strategies.play_strategy import PlayStrategy


class CustomQueueStrategy(PlayStrategy):
    def __init__(self):
        self.current_playlist: Playlist | None = None
        self.current_index = -1
        self.next_queue: deque[Song] = deque()
        self.prev_stack: list[Song] = []

    def _next_sequential(self) -> Song:
        if self.current_playlist.get_size() == 0:
            raise RuntimeError("Playlist is empty.")
        self.current_index += 1
        return self.current_playlist.get_songs()[self.current_index]

    def _previous_sequential(self) -> Song:
        if self.current_playlist.get_size() == 0:
            raise RuntimeError("Playlist is empty.")
        self.current_index -= 1
        return self.current_playlist.get_songs()[self.current_index]

    def set_playlist(self, playlist: Playlist) -> None:
        self.current_playlist = playlist
        self.current_index = -1
        self.next_queue.clear()
        self.prev_stack.clear()

    def has_next(self) -> bool:
        return (self.current_index + 1) < self.current_playlist.get_size()

    def next(self) -> Song:
        if self.current_playlist is None or self.current_playlist.get_size() == 0:
            raise RuntimeError("No playlist loaded or playlist is empty.")

        if self.next_queue:
            song = self.next_queue.popleft()
            self.prev_stack.append(song)

            for i, playlist_song in enumerate(self.current_playlist.get_songs()):
                if playlist_song is song:
                    self.current_index = i
                    break
            return song

        return self._next_sequential()

    def has_previous(self) -> bool:
        return (self.current_index - 1) > 0

    def previous(self) -> Song:
        if self.current_playlist is None or self.current_playlist.get_size() == 0:
            raise RuntimeError("No playlist loaded or playlist is empty.")

        if self.prev_stack:
            song = self.prev_stack.pop()

            for i, playlist_song in enumerate(self.current_playlist.get_songs()):
                if playlist_song is song:
                    self.current_index = i
                    break
            return song

        return self._previous_sequential()

    def add_to_next(self, song: Song) -> None:
        if song is None:
            raise RuntimeError("Cannot enqueue null song.")
        self.next_queue.append(song)
