from abc import ABC, abstractmethod


class FileSystemItem(ABC):
    @abstractmethod
    def ls(self, indent: int) -> None:
        pass

    @abstractmethod
    def open_all(self, indent: int) -> None:
        pass

    @abstractmethod
    def get_size(self) -> int:
        pass

    @abstractmethod
    def cd(self, name: str) -> "FileSystemItem | None":
        pass

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def is_folder(self) -> bool:
        pass


class File(FileSystemItem):
    def __init__(self, name: str, size: int):
        self.name = name
        self.size = size

    def ls(self, indent: int) -> None:
        indent_spaces = " " * indent
        print(indent_spaces + self.name)

    def open_all(self, indent: int) -> None:
        indent_spaces = " " * indent
        print(indent_spaces + self.name)

    def get_size(self) -> int:
        return self.size

    def cd(self, name: str) -> FileSystemItem | None:
        return None

    def get_name(self) -> str:
        return self.name

    def is_folder(self) -> bool:
        return False


class Folder(FileSystemItem):
    def __init__(self, name: str):
        self.name = name
        self.children: list[FileSystemItem] = []

    def add(self, item: FileSystemItem) -> None:
        self.children.append(item)

    def ls(self, indent: int) -> None:
        indent_spaces = " " * indent
        for child in self.children:
            if child.is_folder():
                print(indent_spaces + "+ " + child.get_name())
            else:
                print(indent_spaces + child.get_name())

    def open_all(self, indent: int) -> None:
        indent_spaces = " " * indent
        print(indent_spaces + "+ " + self.name)
        for child in self.children:
            child.open_all(indent + 4)

    def get_size(self) -> int:
        return sum(child.get_size() for child in self.children)

    def cd(self, target: str) -> FileSystemItem | None:
        for child in self.children:
            if child.is_folder() and child.get_name() == target:
                return child
        return None

    def get_name(self) -> str:
        return self.name

    def is_folder(self) -> bool:
        return True


def main() -> None:
    root = Folder("root")
    root.add(File("file1.txt", 1))
    root.add(File("file2.txt", 1))

    docs = Folder("docs")
    docs.add(File("resume.pdf", 1))
    docs.add(File("notes.txt", 1))
    root.add(docs)

    images = Folder("images")
    images.add(File("photo.jpg", 1))
    root.add(images)

    root.ls(0)

    docs.ls(0)

    root.open_all(0)

    cwd = root.cd("docs")
    if cwd is not None:
        cwd.ls(0)
    else:
        print("\nCould not cd into docs\n")

    print(root.get_size())


if __name__ == "__main__":
    main()
