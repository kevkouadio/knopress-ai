"""Load every file in documents/ for the blood pressure guide."""

from pathlib import Path

DOCUMENTS = Path(__file__).resolve().parent / "documents"
EXPECTED_COUNT = 7


def load_documents():
    """Read each document and return {"name", "text"} for every file."""
    loaded = []
    for path in sorted(DOCUMENTS.iterdir()):
        if not path.is_file() or path.name.startswith("."):
            continue
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            text = _read_pdf(path)
        elif suffix in {".txt", ".md"}:
            text = path.read_text(encoding="utf-8")
        else:
            continue
        loaded.append({"name": path.name, "text": text})
    return loaded


def _read_pdf(path):
    from pypdf import PdfReader

    reader = PdfReader(str(path))
    return "\n".join((page.extract_text() or "") for page in reader.pages)


documents = load_documents()
assert len(documents) == EXPECTED_COUNT, (
    f"Expected {EXPECTED_COUNT} documents, got {len(documents)}"
)
assert all(item["text"].strip() for item in documents), "A document came back empty"

if __name__ == "__main__":
    words = sum(len(item["text"].split()) for item in documents)
    print(f"Loaded {len(documents)} documents, about {words} words.")
    for item in documents:
        print(f"- {item['name']} ({len(item['text'].split())} words)")
