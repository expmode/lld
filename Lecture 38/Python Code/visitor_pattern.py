from abc import ABC, abstractmethod


class FileSystemVisitor(ABC):
    @abstractmethod
    def visit_text(self, file: "TextFile") -> None:
        pass

    @abstractmethod
    def visit_image(self, file: "ImageFile") -> None:
        pass

    @abstractmethod
    def visit_video(self, file: "VideoFile") -> None:
        pass


class FileSystemItem(ABC):
    def __init__(self, item_name: str) -> None:
        self.name = item_name

    def get_name(self) -> str:
        return self.name

    @abstractmethod
    def accept(self, visitor: FileSystemVisitor) -> None:
        pass


class TextFile(FileSystemItem):
    def __init__(self, file_name: str, file_content: str) -> None:
        super().__init__(file_name)
        self.content = file_content

    def get_content(self) -> str:
        return self.content

    def accept(self, visitor: FileSystemVisitor) -> None:
        visitor.visit_text(self)


class ImageFile(FileSystemItem):
    def accept(self, visitor: FileSystemVisitor) -> None:
        visitor.visit_image(self)


class VideoFile(FileSystemItem):
    def accept(self, visitor: FileSystemVisitor) -> None:
        visitor.visit_video(self)


class SizeCalculationVisitor(FileSystemVisitor):
    def visit_text(self, file: TextFile) -> None:
        print(f"Calculating size for TEXT file: {file.get_name()}")

    def visit_image(self, file: ImageFile) -> None:
        print(f"Calculating size for IMAGE file: {file.get_name()}")

    def visit_video(self, file: VideoFile) -> None:
        print(f"Calculating size for VIDEO file: {file.get_name()}")


class CompressionVisitor(FileSystemVisitor):
    def visit_text(self, file: TextFile) -> None:
        print(f"Compressing TEXT file: {file.get_name()}")

    def visit_image(self, file: ImageFile) -> None:
        print(f"Compressing IMAGE file: {file.get_name()}")

    def visit_video(self, file: VideoFile) -> None:
        print(f"Compressing VIDEO file: {file.get_name()}")


class VirusScanningVisitor(FileSystemVisitor):
    def visit_text(self, file: TextFile) -> None:
        print(f"Scanning TEXT file: {file.get_name()}")

    def visit_image(self, file: ImageFile) -> None:
        print(f"Scanning IMAGE file: {file.get_name()}")

    def visit_video(self, file: VideoFile) -> None:
        print(f"Scanning VIDEO file: {file.get_name()}")


if __name__ == "__main__":
    img1 = ImageFile("sample.jpg")

    img1.accept(SizeCalculationVisitor())
    img1.accept(CompressionVisitor())
    img1.accept(VirusScanningVisitor())

    vid1 = VideoFile("test.mp4")
    vid1.accept(CompressionVisitor())
