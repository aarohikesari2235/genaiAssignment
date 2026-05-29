"""
app.py - Main Streamlit Application
Enterprise-style Generative AI for Data Engineering
"""
import os
import streamlit as st
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

# ── Auto-initialize database (schema + seed) on every startup ────────────────
from database.db_manager import DatabaseManager
DatabaseManager().initialize()

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="GenAI Data Engineering",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Hide anchor link icons on all headings
st.markdown(
    "<style>h1 a, h2 a, h3 a, h4 a, h5 a, h6 a { display: none !important; }</style>",
    unsafe_allow_html=True,
)

# ── Sidebar navigation ────────────────────────────────────────────────────────
st.sidebar.title("🤖 GenAI Data Engineering")
st.sidebar.markdown("---")
section = st.sidebar.radio(
    "Navigate to",
    [
        "🏠 Home",
        "1️⃣ Prompt Engineering",
        "2️⃣ Activity Summarization",
        "3️⃣ Data Augmentation",
        "4️⃣ Document Q&A",
        "5️⃣ NL to SQL",
    ],
)
st.sidebar.markdown("---")
st.sidebar.caption("Powered by Gemini 2.5 Flash")


# ── Helper: lazy-load services (cache them) ───────────────────────────────────
@st.cache_resource
def get_query_service():
    from services.query_service import QueryService
    return QueryService()

@st.cache_resource
def get_summary_service():
    from services.activity_summary_service import ActivitySummaryService
    return ActivitySummaryService()

@st.cache_resource
def get_augmentation_service():
    from services.augmentation_service import AugmentationService
    return AugmentationService()

@st.cache_resource
def get_document_service():
    from services.document_service import DocumentService
    return DocumentService()


# ══    ════════════════════════════════════════════════════════════════════════════
# SECTION: HOME
# ══════════════════════════════════════════════════════════════════════════════
if section == "🏠 Home":
    # ── Hero ──────────────────────────────────────────────────────────────────
    st.markdown(
        """
        <div style="
            background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
            border-radius: 16px;
            padding: 3rem 2.5rem 2.5rem;
            text-align: center;
            margin-bottom: 2rem;
        ">
            <h1 style="
                color: #ffffff;
                font-size: 3rem;
                font-weight: 800;
                letter-spacing: -0.5px;
                margin-bottom: 0.5rem;
            ">🤖 GenAI for Data Engineering</h1>
            <p style="
                color: #a8d8ea;
                font-size: 1.25rem;
                font-weight: 400;
                margin: 0;
            ">Automating Data Engineering Workflows using Generative AI</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Intro ─────────────────────────────────────────────────────────────────
    st.markdown(
        """
        <p style="font-size:1.05rem; color:#444; text-align:center; margin-bottom:2rem;">
        This platform integrates <strong>Google Gemini</strong> into real-world data engineering tasks —
        from intelligent log summarization and synthetic data generation to document Q&amp;A and
        natural-language SQL — all powered by structured prompt engineering.
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    # ── Feature cards ─────────────────────────────────────────────────────────
    st.markdown("<p style='font-size:1.3rem;font-weight:700;color:#222;margin-bottom:0.8rem;'>🗂️ What\'s Inside</p>", unsafe_allow_html=True)

    CARD_STYLE = (
        "background:{bg};border-radius:12px;padding:1.2rem 1.4rem;"
        "border-left:5px solid {accent};margin-bottom:0.5rem;"
    )

    def card(icon, title, desc, bg="#f7f9fc", accent="#4a90d9"):
        st.markdown(
            f'<div style="{CARD_STYLE.format(bg=bg, accent=accent)}">' +
            f"<p style='margin:0 0 0.3rem;font-weight:700;font-size:1rem;color:#222;'>{icon} {title}</p>" +
            f"<p style='margin:0;color:#555;font-size:0.95rem;'>{desc}</p></div>",
            unsafe_allow_html=True,
        )

    col1, col2 = st.columns(2)
    with col1:
        card("📝", "Prompt Engineering",
             "Five production-ready prompt templates — role, task, constraints, examples, and output format all defined.",
             bg="#eef4fb", accent="#4a90d9")
        card("📊", "Activity Summarization",
             "Paste raw user-activity logs and receive a structured JSON summary with trends and anomaly flags.",
             bg="#edf7f0", accent="#27ae60")
        card("🧬", "Data Augmentation",
             "Upload any CSV and let Gemini synthesize statistically realistic extra rows — then download instantly.",
             bg="#fdf6ec", accent="#e67e22")
    with col2:
        card("📄", "Document Q&A",
             "Upload a PDF or DOCX and ask any question — Gemini answers strictly from the document content.",
             bg="#fdf0f8", accent="#8e44ad")
        card("🗄️", "NL to SQL",
             "Type a question in plain English — Gemini writes the SQL, explains it, and executes it on the live database.",
             bg="#f0fafa", accent="#16a085")

    st.markdown("---")
    st.caption("👈 Select a section from the sidebar to get started.")




# ══════════════════════════════════════════════════════════════════════════════
# SECTION 1: PROMPT ENGINEERING
# ══════════════════════════════════════════════════════════════════════════════
elif section == "1️⃣ Prompt Engineering":
    st.title("1️⃣ Prompt Engineering Fundamentals")
    st.markdown("""
    Good prompts contain: **Context · Role · Task · Constraints · Format · Examples**
    
    Browse all 5 structured prompts used in this project:
    """)

    prompts = {
        "Activity Summary": "prompts/activity_summary_prompt.txt",
        "Data Augmentation": "prompts/data_augmentation_prompt.txt",
        "Document Q&A": "prompts/document_qa_prompt.txt",
        "NL to SQL Generation": "prompts/sql_generation_prompt.txt",
        "SQL Optimization": "prompts/sql_optimization_prompt.txt",
    }

    selected = st.selectbox("Select a prompt to view:", list(prompts.keys()))
    try:
        with open(prompts[selected], "r", encoding="utf-8") as f:
            content = f.read()
        st.code(content, language="text")
    except FileNotFoundError:
        st.error("Prompt file not found.")

    st.markdown("---")
    st.info(
        "💡 These prompts are used across the other sections: "
        "Activity Summary is in **2️⃣**, Data Augmentation in **3️⃣**, "
        "Document Q&A in **4️⃣**, and NL→SQL in **5️⃣**."
    )


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 2: ACTIVITY SUMMARIZATION
# ══════════════════════════════════════════════════════════════════════════════
elif section == "2️⃣ Activity Summarization":
    st.title("2️⃣ Programmatic LLM Chat – Activity Summarization")
    st.markdown(
        "Send user activity logs to **Gemini** and receive a clean, **structured JSON summary**. "
        "Fill in the form below — no JSON knowledge required!"
    )
    st.markdown("---")

    # ── Default activity logs (matching assignment example) ───────────────────
    DEFAULT_LOGS = [
        {"user": "User A", "action": "logged in and purchased a laptop", "amount_spent": 1200},
        {"user": "User B", "action": "logged in but did not make any purchase", "amount_spent": 0},
        {"user": "User C", "action": "purchased a phone", "amount_spent": 800},
    ]

    if "activity_logs" not in st.session_state:
        st.session_state.activity_logs = DEFAULT_LOGS.copy()

    # ── Step 1: input form ────────────────────────────────────────────────────
    st.subheader("📥 Step 1 — Add User Activity")

    with st.form("add_activity_form", clear_on_submit=True):
        fc1, fc2, fc3 = st.columns([2, 4, 2])
        new_user   = fc1.text_input("User Name", placeholder="e.g. User D")
        new_action = fc2.text_input("Action / Description",
                                    placeholder="e.g. logged in and purchased a tablet")
        new_amount = fc3.number_input("Amount Spent ($)", min_value=0, value=0, step=50)
        add_clicked = st.form_submit_button("➕ Add Entry")

    if add_clicked:
        if new_user.strip():
            st.session_state.activity_logs.append(
                {"user": new_user.strip(),
                 "action": new_action.strip(),
                 "amount_spent": int(new_amount)}
            )
            st.success(f"Added **{new_user.strip()}** to the activity log.")
        else:
            st.warning("Please enter a user name before adding.")

    # ── Step 2: review table ──────────────────────────────────────────────────
    st.subheader("📋 Step 2 — Review Activity Log")

    if st.session_state.activity_logs:
        df_logs = pd.DataFrame(st.session_state.activity_logs)
        df_logs.index = df_logs.index + 1
        df_logs.columns = ["User", "Action", "Amount Spent ($)"]
        st.dataframe(df_logs, use_container_width=True)

        if st.button("🔄 Reset to Default"):
            st.session_state.activity_logs = DEFAULT_LOGS.copy()
            st.rerun()
    else:
        st.info("No activity entries yet. Add at least one entry above.")

    st.markdown("---")

    # ── Step 3: send to Gemini ────────────────────────────────────────────────
    st.subheader("🤖 Step 3 — Analyse with Gemini")

    if st.button("🚀 Send to Gemini & Get Structured JSON", type="primary",
                 disabled=len(st.session_state.activity_logs) == 0):
        with st.spinner("Calling Gemini API …"):
            try:
                service = get_summary_service()
                result  = service.summarize(st.session_state.activity_logs)

                st.success("Gemini responded successfully!")
                st.markdown("---")
                st.subheader("📤 Output: Structured JSON Summary")

                # Key metrics
                m1, m2, m3 = st.columns(3)
                m1.metric("👥 Total Users",       result.get("total_users",       "N/A"))
                m2.metric("🛒 Purchasing Users",  result.get("purchasing_users",  "N/A"))
                m3.metric("💰 Total Revenue ($)", result.get("total_revenue",     "N/A"))

                # Summary sentence
                st.markdown("#### 📝 Summary")
                st.info(result.get("summary", "—"))

                # Insights list
                st.markdown("#### 💡 Insights")
                for insight in result.get("insights", []):
                    st.markdown(f"- {insight}")

                # Raw JSON
                with st.expander("🔍 Full JSON (as returned by Gemini)"):
                    st.json(result)

            except Exception as e:
                st.error(f"Error: {e}")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 3: DATA AUGMENTATION
# ══════════════════════════════════════════════════════════════════════════════
elif section == "3️⃣ Data Augmentation":
    st.title("3️⃣ Data Generation & Augmentation")
    st.markdown("Upload a CSV file, choose how many rows to generate, and download the result.")
    st.markdown("---")

    uploaded_csv = st.file_uploader("📂 Upload your CSV file", type=["csv"])

    if uploaded_csv:
        # Save uploaded file to data/ folder
        input_csv_path = f"data/uploaded_{uploaded_csv.name}"
        with open(input_csv_path, "wb") as _f:
            _f.write(uploaded_csv.getvalue())

        df_original = pd.read_csv(input_csv_path)

        st.markdown("**Preview of uploaded data:**")
        st.dataframe(df_original, use_container_width=True)
        st.caption(f"{len(df_original)} rows · {len(df_original.columns)} columns")

        st.markdown("---")
        num_rows = st.slider("Number of new rows to generate:", 5, 50, 15)
        output_path = f"data/generated_{uploaded_csv.name}"

        if st.button("🚀 Generate with Gemini", type="primary"):
            with st.spinner(f"Generating {num_rows} new rows …"):
                try:
                    service = get_augmentation_service()
                    df_aug = service.augment(
                        input_csv=input_csv_path,
                        output_csv=output_path,
                        num_rows=num_rows,
                    )

                    st.success(f"✅ Done! Saved to `{output_path}`")

                    st.markdown("**Generated rows:**")
                    df_new = df_aug.iloc[len(df_original):]
                    st.dataframe(df_new, use_container_width=True)
                    st.caption(f"{len(df_new)} new rows")

                    st.markdown("**Full augmented dataset:**")
                    st.dataframe(df_aug, use_container_width=True)
                    st.caption(f"{len(df_aug)} total rows")

                    st.download_button(
                        "⬇️ Download Augmented CSV",
                        df_aug.to_csv(index=False).encode(),
                        file_name=f"generated_{uploaded_csv.name}",
                        mime="text/csv",
                    )
                except Exception as e:
                    st.error(f"Error: {e}")
    else:
        st.info("ℹ️ Upload a CSV file above to get started.")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 4: DOCUMENT Q&A
# ══════════════════════════════════════════════════════════════════════════════
elif section == "4️⃣ Document Q&A":
    st.title("4️⃣ Document Querying – PDF & DOCX")
    st.markdown("Upload a **PDF** or **DOCX** file, then ask questions about its content.")

    uploaded_file = st.file_uploader("Upload a document", type=["pdf", "docx"])

    if uploaded_file:
        # Save to temp location
        temp_path = f"data/uploaded_{uploaded_file.name}"
        with open(temp_path, "wb") as f:
            f.write(uploaded_file.read())

        with st.spinner("Extracting text..."):
            try:
                service = get_document_service()
                text = service.extract_text(temp_path)
                st.success(f"✅ Extracted {len(text)} characters from document.")
                with st.expander("📄 View Extracted Text (first 2000 chars)"):
                    st.text(text[:2000])
            except Exception as e:
                st.error(f"Text extraction error: {e}")
                text = None

        if text:
            question = st.text_input("Ask a question about this document:", placeholder="What is this document about?")
            if st.button("Ask Gemini") and question:
                with st.spinner("Getting answer from Gemini..."):
                    try:
                        answer = service.answer_question(temp_path, question)
                        st.markdown("### 💬 Answer")
                        st.info(answer)
                    except Exception as e:
                        st.error(f"Error: {e}")
    else:
        st.info("ℹ️ Upload a PDF or DOCX file to start asking questions.")
        # Demo with sample document if it exists
        if os.path.exists("data/sample_document.pdf"):
            st.markdown("---")
            st.subheader("Or use the sample document:")
            question = st.text_input("Question for sample_document.pdf:", placeholder="What are the main topics?")
            if st.button("Ask Gemini (Sample Doc)") and question:
                with st.spinner("Answering..."):
                    try:
                        service = get_document_service()
                        answer = service.answer_question("data/sample_document.pdf", question)
                        st.info(answer)
                    except Exception as e:
                        st.error(f"Error: {e}")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 5: NL TO SQL
# ══════════════════════════════════════════════════════════════════════════════
elif section == "5️⃣ NL to SQL":
    st.title("5️⃣ Natural Language → SQL")
    st.markdown(
        "Type a question in plain English → Gemini generates a SQL query → "
        "query executes on **`data/sales.db`** (SQLite) → results displayed below."
    )
    st.markdown("---")

    # ── Show actual DB contents so user can confirm data exists ───────────────
    with st.expander("🗄️ View Database Contents (what's actually in data/sales.db)", expanded=False):
        try:
            _db = DatabaseManager()
            _cols, _rows = _db.execute_query("SELECT * FROM customer ORDER BY customer_id")
            st.markdown("**customer table** — 25 rows")
            st.dataframe(pd.DataFrame(_rows, columns=_cols), use_container_width=True)

            _cols2, _rows2 = _db.execute_query("SELECT * FROM sales ORDER BY sale_id")
            st.markdown("**sales table** — 50 rows")
            st.dataframe(pd.DataFrame(_rows2, columns=_cols2), use_container_width=True)
        except Exception as _e:
            st.error(f"Could not read database: {_e}")

    # ── Input ─────────────────────────────────────────────────────────────────
    st.subheader("🗣️ Step 1 — Ask in Plain English")
    example_questions = [
        "highest sales amount done by a customer in last 3 days",
        "Show me the top 5 customers by total spending",
        "Which products were sold in January 2024?",
        "How many sales happened per month?",
        "List all customers who bought a Laptop",
        "What is the total revenue from Smartphone sales?",
        "Which customer joined most recently?",
        "Show average sale amount per product",
    ]
    selected_example = st.selectbox(
        "Pick an example or type your own below:",
        ["— type your own —"] + example_questions
    )
    user_question = st.text_input(
        "Your question:",
        value=selected_example if selected_example != "— type your own —" else "",
        placeholder="e.g. highest sales amount done by a customer in last 3 days",
    )

    if st.button("🔍 Generate SQL & Run Query", type="primary"):
        if not user_question.strip():
            st.warning("Please enter a question.")
        else:
            with st.spinner("Generating SQL with Gemini and executing on data/sales.db …"):
                try:
                    service = get_query_service()
                    sql, df, msg = service.run_nl_query(user_question)

                    st.markdown("---")

                    # ── Step 2: Generated SQL ─────────────────────────────────
                    st.subheader("🧾 Step 2 — SQL Generated by Gemini")
                    st.code(sql, language="sql")

                    # ── Step 3: executed on actual DB ─────────────────────────
                    st.subheader("📊 Step 3 — Results from data/sales.db")
                    if df is not None and not df.empty:
                        st.success(f"✅ Query executed successfully — {len(df)} row(s) returned.")
                        st.dataframe(df, use_container_width=True)
                    else:
                        st.info("No results for the query.")

                    # ── Step 4: SQL Optimization (on demand) ─────────────────
                    st.session_state["last_sql"] = sql

                except Exception as e:
                    st.error(f"Error: {e}")

    # Show optimize button only after a query has been generated
    if st.session_state.get("last_sql"):
        st.markdown("---")
        if st.button("⚡ Optimize SQL", type="secondary"):
            with st.spinner("Asking Gemini for optimization tips …"):
                try:
                    optimization = get_query_service().optimize_sql(st.session_state["last_sql"])
                    st.subheader("⚡ SQL Optimization Suggestions")
                    st.markdown(optimization)
                except Exception as e:
                    st.error(f"Optimization error: {e}")