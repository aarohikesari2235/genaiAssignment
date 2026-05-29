# Generative AI for Data Engineering

## Enterprise-style Python project using Gemini API, SQLite, Streamlit, and OOP principles.

---

## 🗂️ Project Structure
```
llm-data-engineering-assignment/
├── app.py                    # Streamlit frontend
├── requirements.txt
├── .env                      # API keys (not committed)
├── database/                 # DB manager + schema
├── llm/                      # Gemini API handler
├── services/                 # Business logic layer
├── prompts/                  # Structured prompt files
├── data/                     # CSV, PDF, DOCX, SQLite DB
├── scripts/                  # Setup and test scripts
└── docs/                     # Documentation
```

---

## ⚙️ Setup Instructions

### 1. Clone / open the project
```bash
cd llm-data-engineering-assignment
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment
Edit `.env` and add your Gemini API key:
```
GEMINI_API_KEY=your_key_here
```

### 5. Initialize the database
```bash
python scripts/setup_database.py
```

### 6. Generate sample documents (optional)
```bash
python scripts/create_sample_docs.py
```

### 7. Run the application
```bash
streamlit run app.py
```

---

## 🔑 Key Features

| Feature | Technology |
|---------|-----------|
| LLM Integration | Google Gemini 1.5 Flash |
| Database | SQLite |
| Frontend | Streamlit |
| Data Processing | Pandas |
| Document Reading | PyPDF2, python-docx |
| Environment Config | python-dotenv |
| Architecture | OOP + Services Layer |

---

## 📋 Sections

1. **Prompt Engineering** - Structured prompts with context, role, task, constraints
2. **Activity Summarization** - JSON-structured summaries from user logs
3. **Data Augmentation** - Synthetic data generation via Gemini
4. **Document Q&A** - PDF/DOCX text extraction + QA
5. **NL to SQL** - Natural language → SQL → SQLite results
6. **Theory Topics** - Vector DBs, Embeddings, RAG, Chunking, MCP

---

## 🛡️ Safety Features
- Only SELECT queries are allowed (SQL injection protection)
- Input validation on all user inputs
- API key stored in environment variables only
- No secrets committed to version control

---

## ☁️ Azure Deployment

See `docs/architecture.md` for Azure deployment instructions.

---

## 👩‍💻 Author
Built as a Module 7 assignment for the Generative AI for Data Engineering course.
