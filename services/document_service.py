import PyPDF2
import docx
from llm.gemini_handler import GeminiHandler


class DocumentService:
    """
    Reads PDF or DOCX files, extracts text,
    and answers user questions based on document content.
    """

    def __init__(self):
        self.llm = GeminiHandler()

    def _load_prompt(self) -> str:
        with open("prompts/document_qa_prompt.txt", "r", encoding="utf-8") as f:
            return f.read()

    @staticmethod
    def extract_text_from_pdf(pdf_path: str) -> str:
        """Extract all text from a PDF file."""
        text = []
        with open(pdf_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text.append(page_text)
        return "\n".join(text)

    @staticmethod
    def extract_text_from_docx(docx_path: str) -> str:
        """Extract all paragraphs from a DOCX file."""
        doc = docx.Document(docx_path)
        return "\n".join([para.text for para in doc.paragraphs if para.text.strip()])

    def extract_text(self, file_path: str) -> str:
        """Auto-detect file type and extract text."""
        if file_path.endswith(".pdf"):
            return self.extract_text_from_pdf(file_path)
        elif file_path.endswith(".docx"):
            return self.extract_text_from_docx(file_path)
        else:
            raise ValueError("Unsupported file type. Use PDF or DOCX.")

    def answer_question(self, file_path: str, question: str) -> str:
        """
        Extract document text, then ask Gemini to answer
        the question based solely on the document content.
        """
        document_text = self.extract_text(file_path)
        base_prompt = self._load_prompt()

        # Truncate to avoid token limits
        truncated_text = document_text[:8000]

        full_prompt = (
            f"{base_prompt}\n\n"
            f"Document Content:\n{truncated_text}\n\n"
            f"Question: {question}\nAnswer:"
        )
        return self.llm.generate(full_prompt)
