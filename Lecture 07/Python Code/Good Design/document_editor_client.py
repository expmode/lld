from abc import ABC, abstractmethod


class DocumentElement(ABC):
    @abstractmethod
    def render(self) -> str:
        pass


class TextElement(DocumentElement):
    def __init__(self, text: str) -> None:
        self.text = text

    def render(self) -> str:
        return self.text


class ImageElement(DocumentElement):
    def __init__(self, image_path: str) -> None:
        self.image_path = image_path

    def render(self) -> str:
        return f"[Image: {self.image_path}]"


class NewLineElement(DocumentElement):
    def render(self) -> str:
        return "\n"


class TabSpaceElement(DocumentElement):
    def render(self) -> str:
        return "\t"


class Document:
    def __init__(self) -> None:
        self.document_elements: list[DocumentElement] = []

    def add_element(self, element: DocumentElement) -> None:
        self.document_elements.append(element)

    def render(self) -> str:
        result = []
        for element in self.document_elements:
            result.append(element.render())
        return "".join(result)


class Persistence(ABC):
    @abstractmethod
    def save(self, data: str) -> None:
        pass


class FileStorage(Persistence):
    def save(self, data: str) -> None:
        try:
            with open("document.txt", "w", encoding="utf-8") as out_file:
                out_file.write(data)
            print("Document saved to document.txt")
        except OSError:
            print("Error: Unable to open file for writing.")


class DBStorage(Persistence):
    def save(self, data: str) -> None:
        pass


class DocumentEditor:
    def __init__(self, document: Document, storage: Persistence) -> None:
        self.document = document
        self.storage = storage
        self.rendered_document = ""

    def add_text(self, text: str) -> None:
        self.document.add_element(TextElement(text))

    def add_image(self, image_path: str) -> None:
        self.document.add_element(ImageElement(image_path))

    def add_new_line(self) -> None:
        self.document.add_element(NewLineElement())

    def add_tab_space(self) -> None:
        self.document.add_element(TabSpaceElement())

    def render_document(self) -> str:
        if not self.rendered_document:
            self.rendered_document = self.document.render()
        return self.rendered_document

    def save_document(self) -> None:
        self.storage.save(self.render_document())


if __name__ == "__main__":
    document = Document()
    persistence: Persistence = FileStorage()

    editor = DocumentEditor(document, persistence)

    editor.add_text("Hello, world!")
    editor.add_new_line()
    editor.add_text("This is a real-world document editor example.")
    editor.add_new_line()
    editor.add_tab_space()
    editor.add_text("Indented text after a tab space.")
    editor.add_new_line()
    editor.add_image("picture.jpg")

    print(editor.render_document())

    editor.save_document()
