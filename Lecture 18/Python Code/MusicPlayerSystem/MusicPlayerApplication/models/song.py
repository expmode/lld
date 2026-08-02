from dataclasses import dataclass


@dataclass
class Song:
    title: str
    artist: str
    file_path: str
