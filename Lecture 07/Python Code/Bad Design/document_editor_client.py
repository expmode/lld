class DocumentEditor:
    def __init__(self) -> None:
        self.document_elements: list[str] = []
        self.rendered_document = ""

    def add_text(self, text: str) -> None:
        self.document_elements.append(text)

    def add_image(self, image_path: str) -> None:
        self.document_elements.append(image_path)

    def render_document(self) -> str:
        if not self.rendered_document:
            result = []
            for element in self.document_elements:
                if len(element) > 4 and (
                    element.endswith(".jpg") or element.endswith(".png")
                ):
                    result.append(f"[Image: {element}]\n")
                else:
                    result.append(f"{element}\n")
            self.rendered_document = "".join(result)
        return self.rendered_document

    def save_to_file(self) -> None:
        try:
            with open("document.txt", "w", encoding="utf-8") as writer:
                writer.write(self.render_document())
            print("Document saved to document.txt")
        except OSError:
            print("Error: Unable to open file for writing.")


if __name__ == "__main__":
    editor = DocumentEditor()
    editor.add_text("Hello, world!")
    editor.add_image("picture.jpg")
    editor.add_text("This is a document editor.")

    print(editor.render_document())

    editor.save_to_file()
