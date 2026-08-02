from abc import ABC, abstractmethod


class IImage(ABC):
    @abstractmethod
    def display(self) -> None:
        pass


class RealImage(IImage):
    def __init__(self, file: str) -> None:
        self.filename = file
        print(f"[RealImage] Loading image from disk: {self.filename}")

    def display(self) -> None:
        print(f"[RealImage] Displaying {self.filename}")


class ImageProxy(IImage):
    def __init__(self, file: str) -> None:
        self.filename = file
        self.real_image: RealImage | None = None

    def display(self) -> None:
        if self.real_image is None:
            self.real_image = RealImage(self.filename)
        self.real_image.display()


if __name__ == "__main__":
    image1 = ImageProxy("sample.jpg")
    image1.display()
