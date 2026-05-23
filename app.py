"""
Flask backend for Expense Management & Future Planning Assistant
Serves the frontend and provides REST API endpoints for the agent
"""

import os
import json
import pandas as pd
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

from langchain.schema import Document
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.tools import Tool
from langchain.agents import initialize_agent, AgentType
from langchain_groq import ChatGroq

import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

# ===============================
# LOAD ENV VARIABLES
# ===============================
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("❌ GROQ_API_KEY not found in .env file")

# ===============================
# FLASK APP
# ===============================
app = Flask(__name__)
CORS(app)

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

# ===============================
# GROQ LLM
# ===============================
print("⚡ Initializing Groq LLM...")
llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.1-8b-instant",
    temperature=0.2
)

# ===============================
# TOOLS (DETERMINISTIC)
# ===============================

def current_total_expense(_: str):
    total = df["amount"].sum()
    return f"Your current total expense is ₹{total:,.2f}"

def expense_analysis(_: str):
    dept_summary = df.groupby("department")["amount"].sum().to_dict()
    cat_summary = df.groupby("category")["amount"].sum().to_dict()
    
    return json.dumps({
        "by_department": dept_summary,
        "by_category": cat_summary
    })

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
    
    return json.dumps(forecast)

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
# AGENT (ReAct)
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
    verbose=False,
    max_iterations=60,
    max_execution_time=200,
    handle_parsing_errors=True
)

# Simple in-memory cache to avoid re-processing identical queries repeatedly
chat_cache = {}

# ===============================
# ROUTES
# ===============================

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/dashboard", methods=["GET"])
def get_dashboard():
    """Get dashboard data: total expenses, department breakdown, recent transactions"""
    try:
        total = float(df["amount"].sum())
        dept_summary = df.groupby("department")["amount"].sum().to_dict()
        cat_summary = df.groupby("category")["amount"].sum().to_dict()
        recent = df.nlargest(5, "amount")[["date", "department", "category", "amount", "vendor"]].to_dict("records")
        
        # Format dates
        for item in recent:
            item["date"] = str(item["date"].date())
        
        return jsonify({
            "total_expense": total,
            "by_department": dept_summary,
            "by_category": cat_summary,
            "recent_transactions": recent
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/chat", methods=["POST"])
def chat():
    """Chat with the expense agent"""
    try:
        data = request.json
        user_input = data.get("message", "").strip()
        
        if not user_input:
            return jsonify({"error": "Empty message"}), 400
        # Return cached response for identical queries
        if user_input in chat_cache:
            return jsonify({"response": chat_cache[user_input]})

        try:
            # Prefer the simple .run interface if available
            if hasattr(agent, "run"):
                response = agent.run(user_input)
            else:
                result = agent.invoke({"input": user_input})
                if isinstance(result, dict):
                    response = result.get("output") or result.get("text") or str(result)
                else:
                    response = str(result)
        except Exception as agent_error:
            # If agent fails, try deterministic fallbacks for common queries
            error_msg = str(agent_error).lower()
            lower = user_input.lower()
            if "iteration" in error_msg or "time limit" in error_msg or "limit" in error_msg:
                if "total" in lower or "sum" in lower:
                    response = current_total_expense("")
                elif "forecast" in lower or "predict" in lower:
                    response = expense_forecast("")
                elif "department" in lower or "category" in lower or "analy" in lower:
                    response = expense_analysis("")
                else:
                    response = "The question was too complex for the agent to process. Please try a simpler question like:\n• What's the total expense?\n• Which department spends the most?\n• Show me the forecast"
            else:
                response = f"Error processing request: {str(agent_error)}"

        # Cache and return response
        chat_cache[user_input] = response
        return jsonify({"response": response})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/forecast", methods=["GET"])
def get_forecast():
    """Get 6-month expense forecast"""
    try:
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
        
        return jsonify(forecast)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    print("✅ Flask backend ready!")
    app.run(debug=True, port=5000)
