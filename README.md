# 💰 Cost Monitor - AI Expense Management Assistant

A full-stack AI-powered expense management system with an interactive web interface and intelligent chatbot assistant.

## 🎯 Project Overview

**Cost Monitor** is an agentic RAG (Retrieval-Augmented Generation) application that helps organizations:

- **📊 Analyze Expenses**: View spending by department, category, and vendor
- **🤖 Chat with AI**: Ask questions about expenses using natural language
- **📈 Forecast Spending**: Get 6-month expense projections based on historical data
- **🔍 Intelligent Retrieval**: RAG-powered search over expense data
- **📱 Beautiful Dashboard**: Modern, responsive web interface

### Tech Stack

- **Backend**: Flask + LangChain + Groq LLM
- **Frontend**: HTML5 + CSS3 + Vanilla JavaScript + Chart.js
- **AI**: LangChain ReAct Agent with Groq (LLaMA 3.1)
- **Database**: Chroma Vector DB + Pandas
- **Embeddings**: HuggingFace Sentence Transformers

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.10+
- Groq API Key (get one free at [console.groq.com](https://console.groq.com))

### Step 1: Clone & Install Dependencies

```bash
cd /path/to/Cost-monitor

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Configure Environment

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### Step 3: Run the Application

```bash
python app.py
```

The application will start at `http://localhost:5000`

---

## 📚 Usage

### Dashboard
- View total expenses across all departments
- See spending breakdown by department and category
- Check recent high-value transactions
- Visual charts and analytics

### AI Assistant
Ask natural language questions like:
- "What's the total expense?"
- "Which department spends the most?"
- "Forecast the next 3 months of expenses"
- "Analyze IT department spending"
- "What's our biggest expense category?"

### Forecast
- See 6-month expense projections
- Track spending trends
- Make informed budget decisions

---

## 📂 Project Structure

```
Cost-monitor/
├── app.py                      # Flask backend & API
├── main.py                     # CLI version (original)
├── expenses.csv                # Sample expense data
├── requirements.txt            # Python dependencies
├── expense_vector_db/          # Chroma vector database
├── templates/
│   └── index.html              # Main HTML template
└── static/
    ├── style.css               # Styling
    └── script.js               # Frontend JavaScript
```

---

## 🔌 API Endpoints

### GET `/`
- Returns the main dashboard page

### GET `/api/dashboard`
- Returns total expenses, department/category breakdown, recent transactions

### POST `/api/chat`
- **Body**: `{ "message": "Your question here" }`
- **Returns**: AI agent response

### GET `/api/forecast`
- Returns 6-month expense forecast

---

## 🎨 Features

✅ Real-time expense analysis  
✅ AI-powered Q&A interface  
✅ Beautiful, responsive UI  
✅ Chart visualizations (Department & Category)  
✅ Expense forecasting  
✅ Recent transactions tracking  
✅ Mobile-friendly design  
✅ Smooth animations & transitions  

---

## 🔧 Customization

### Modify Expense Data
Edit `expenses.csv` with your own data:
```csv
date,department,category,amount,vendor,notes
2024-01-05,IT,Cloud,42000,AWS,EC2 compute usage
...
```

### Change LLM Model
In `app.py`, modify the model:
```python
llm = ChatGroq(
    model_name="llama-3.1-70b-versatile",  # Change this
    temperature=0.2
)
```

### Customize Frontend
- Modify colors in `static/style.css` (`:root` section)
- Update chart types in `static/script.js`
- Adjust layout in `templates/index.html`

---

## 🐛 Troubleshooting

### Issue: GROQ_API_KEY not found
**Solution**: Ensure `.env` file is created with a valid Groq API key

### Issue: Port 5000 already in use
**Solution**: Change port in `app.py`
```python
app.run(debug=True, port=5001)  # Use different port
```

### Issue: Slow AI responses
**Solution**: Use faster Groq model or reduce agent verbosity

---

## 📄 License

This project is open source and available under the MIT License.

---

## 🤝 Contributing

Contributions are welcome! Feel free to submit issues and enhancement requests.

---

## 📧 Support

For issues or questions, please open an issue in the repository.

---

**Made with ❤️ using AI & Python**