from abc import ABC, abstractmethod


class Iterator(ABC):
    @abstractmethod
    def has_next(self) -> bool:
        pass

    @abstractmethod
    def next(self):
        pass


class Iterable(ABC):
    @abstractmethod
    def get_iterator(self) -> Iterator:
        pass


class LinkedList(Iterable):
    def __init__(self, value: int) -> None:
        self.data = value
        self.next: LinkedList | None = None

    def get_iterator(self) -> Iterator:
        return LinkedListIterator(self)


class BinaryTree(Iterable):
    def __init__(self, value: int) -> None:
        self.data = value
        self.left: BinaryTree | None = None
        self.right: BinaryTree | None = None

    def get_iterator(self) -> Iterator:
        return BinaryTreeInorderIterator(self)


class Song:
    def __init__(self, title: str, artist: str) -> None:
        self.title = title
        self.artist = artist


class Playlist(Iterable):
    def __init__(self) -> None:
        self.songs: list[Song] = []

    def add_song(self, song: Song) -> None:
        self.songs.append(song)

    def get_iterator(self) -> Iterator:
        return PlaylistIterator(self.songs)


class LinkedListIterator(Iterator):
    def __init__(self, head: LinkedList) -> None:
        self.current = head

    def has_next(self) -> bool:
        return self.current is not None

    def next(self) -> int:
        val = self.current.data
        self.current = self.current.next
        return val


class BinaryTreeInorderIterator(Iterator):
    def __init__(self, root: BinaryTree) -> None:
        self.stk: list[BinaryTree] = []
        self._push_lefts(root)

    def _push_lefts(self, node: BinaryTree | None) -> None:
        while node is not None:
            self.stk.append(node)
            node = node.left

    def has_next(self) -> bool:
        return len(self.stk) > 0

    def next(self) -> int:
        node = self.stk.pop()
        val = node.data
        if node.right is not None:
            self._push_lefts(node.right)
        return val


class PlaylistIterator(Iterator):
    def __init__(self, songs: list[Song]) -> None:
        self.vec = songs
        self.index = 0

    def has_next(self) -> bool:
        return self.index < len(self.vec)

    def next(self) -> Song:
        song = self.vec[self.index]
        self.index += 1
        return song


if __name__ == "__main__":
    linked_list = LinkedList(1)
    linked_list.next = LinkedList(2)
    linked_list.next.next = LinkedList(3)

    iterator1 = linked_list.get_iterator()

    print("LinkedList contents: ", end="")
    while iterator1.has_next():
        print(f"{iterator1.next()} ", end="")
    print()

    root = BinaryTree(2)
    root.left = BinaryTree(1)
    root.right = BinaryTree(3)

    iterator2 = root.get_iterator()

    print("BinaryTree inorder: ", end="")
    while iterator2.has_next():
        print(f"{iterator2.next()} ", end="")
    print()

    playlist = Playlist()
    playlist.add_song(Song("Admirin You", "Karan Aujla"))
    playlist.add_song(Song("Husn", "Anuv Jain"))

    iterator3 = playlist.get_iterator()

    print("Playlist songs:")
    while iterator3.has_next():
        song = iterator3.next()
        print(f"  {song.title} by {song.artist}")
