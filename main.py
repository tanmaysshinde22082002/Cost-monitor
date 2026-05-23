"""
Agentic RAG Expense Management & Future Planning Assistant
----------------------------------------------------------
• RAG over expense data (CSV)
• Agentic reasoning using LangChain (ReAct)
• Deterministic expense tools (no hallucinations)
• Forecasting with pandas
• Groq LLM (LLaMA 3.1)
• Secure API key via .env
"""

# ===============================
# OPTIONAL: Silence Deprecation Warnings
# ===============================
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

# ===============================
# IMPORTS
# ===============================
import os
import pandas as pd
from dotenv import load_dotenv

from langchain.schema import Document
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.tools import Tool
from langchain.agents import initialize_agent, AgentType
from langchain_groq import ChatGroq


# ===============================
# LOAD ENV VARIABLES
# ===============================
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("❌ GROQ_API_KEY not found in .env file")


# ===============================
# CONFIG
# ===============================
CSV_PATH = os.path.join(os.path.dirname(__file__), "expenses.csv")
VECTOR_DB_PATH = "./expense_vector_db"


# ===============================
# LOAD EXPENSE DATA
# ===============================
print("📥 Loading expense data...")
df = pd.read_csv(CSV_PATH)
df["date"] = pd.to_datetime(df["date"])


# ===============================
# CREATE DOCUMENTS FOR RAG
# ===============================
print("📄 Creating RAG documents...")
documents = []

for _, row in df.iterrows():
    content = f"""
    Date: {row['date'].date()}
    Department: {row['department']}
    Category: {row['category']}
    Amount: {row['amount']}
    Vendor: {row['vendor']}
    Notes: {row.get('notes', '')}
    """

    documents.append(
        Document(
            page_content=content,
            metadata={
                "department": row["department"],
                "category": row["category"],
                "vendor": row["vendor"],
                "date": str(row["date"].date())
            }
        )
    )


# ===============================
# VECTOR STORE (CHROMA)
# ===============================
print("🧠 Initializing vector store...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

if os.path.exists(VECTOR_DB_PATH):
    vectordb = Chroma(
        persist_directory=VECTOR_DB_PATH,
        embedding_function=embeddings
    )
else:
    vectordb = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=VECTOR_DB_PATH
    )
    vectordb.persist()

retriever = vectordb.as_retriever(search_kwargs={"k": 5})


# ===============================
# GROQ LLM
# ===============================
print("⚡ Initializing Groq LLM...")
llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.1-70b-versatiles",
    temperature=0.2
)


# ===============================
# TOOLS (DETERMINISTIC)
# ===============================

def current_total_expense(_: str):
    total = df["amount"].sum()
    return f"💰 Your current total expense is ₹{total:,}"


def expense_analysis(_: str):
    dept_summary = df.groupby("department")["amount"].sum()
    cat_summary = df.groupby("category")["amount"].sum()

    return (
        "📊 Department-wise Expenses:\n"
        f"{dept_summary.to_string()}\n\n"
        "📂 Category-wise Expenses:\n"
        f"{cat_summary.to_string()}"
    )


def expense_forecast(_: str):
    monthly = (
        df.groupby(df["date"].dt.to_period("M"))["amount"]
        .sum()
        .sort_index()
    )

    growth_rate = monthly.pct_change().mean()
    last_value = monthly.iloc[-1]

    forecast = {
        f"Month +{i}": round(last_value * ((1 + growth_rate) ** i), 2)
        for i in range(1, 7)
    }

    return f"📈 6-Month Expense Forecast:\n{forecast}"


current_expense_tool = Tool(
    name="CurrentTotalExpense",
    func=current_total_expense,
    description="Get the current total expense across all departments"
)

expense_tool = Tool(
    name="ExpenseAnalyzer",
    func=expense_analysis,
    description="Analyze expenses by department and category"
)

forecast_tool = Tool(
    name="ExpenseForecast",
    func=expense_forecast,
    description="Forecast future expenses based on historical data"
)


# ===============================
# AGENT (ReAct – STABLE)
# ===============================
print("🤖 Initializing Agent...")

agent = initialize_agent(
    tools=[
        current_expense_tool,
        expense_tool,
        forecast_tool
    ],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)


# ===============================
# MAIN LOOP
# ===============================
print("\n✅ Expense RAG Agent Ready!")
print("💬 Ask questions about expenses, forecasts, or optimizations.")
print("🛑 Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("👋 Exiting...")
        break

    response = agent.invoke({"input": user_input})["output"]
    print("\n🤖 Agent:", response)
    print("-" * 60)
