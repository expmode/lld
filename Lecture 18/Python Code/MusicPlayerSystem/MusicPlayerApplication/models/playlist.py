from models.song import Song


class Playlist:
    def __init__(self, name: str):
        self.playlist_name = name
        self.song_list: list[Song] = []

    def get_playlist_name(self) -> str:
        return self.playlist_name

    def get_songs(self) -> list[Song]:
        return self.song_list

    def get_size(self) -> int:
        return len(self.song_list)

    def add_song_to_playlist(self, song: Song) -> None:
        if song is None:
            raise RuntimeError("Cannot add null song to playlist.")
        self.song_list.append(song)
