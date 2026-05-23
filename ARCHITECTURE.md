# 🏗️ Cost Monitor - Architecture & Design

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     USER INTERFACE (Browser)                │
│                    HTML5 + CSS3 + JavaScript                │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Dashboard | AI Assistant | Forecast | Navigation    │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ HTTP/JSON
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                      FLASK WEB SERVER                       │
│                      (Backend - app.py)                     │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Routes:                                             │   │
│  │  • GET  /              → HTML Template               │   │
│  │  • GET  /api/dashboard → Expense Analytics           │   │
│  │  • POST /api/chat      → AI Agent Response           │   │
│  │  • GET  /api/forecast  → 6-Month Projection          │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────────┬────────────────────────────────────────┘
                     │
           ┌─────────┴─────────┐
           │                   │
           ▼                   ▼
    ┌──────────────┐    ┌──────────────────┐
    │ Pandas DataFrame   │ LangChain Agent │
    │ (expenses.csv)     │ (ReAct Pattern) │
    └──────────────┘    └────────┬─────────┘
           │                     │
           │              ┌──────┴──────────┐
           │              │                 │
           ▼              ▼                 ▼
    ┌──────────────┐  ┌────────────┐  ┌──────────┐
    │ CSV Data     │  │ Tools:     │  │ Groq LLM │
    │ (Structured) │  │ • Total    │  │ LLaMA 3.1│
    └──────────────┘  │ • Analysis │  │ 8B/70B   │
                      │ • Forecast │  └──────────┘
                      └────┬───────┘
                           │
                           ▼
                    ┌────────────────┐
                    │ Chroma Vector  │
                    │ Database (RAG) │
                    │ (embeddings)   │
                    └────────────────┘
```

## Data Flow

### 1. Dashboard Load
```
Browser → GET /api/dashboard
         ↓
    Flask endpoint
         ↓
    Load expenses.csv → Pandas processing
         ↓
    Calculate totals, breakdowns, recent
         ↓
    Return JSON
         ↓
Browser → Render charts & tables
```

### 2. Chat Interaction
```
User Types Question
         ↓
Browser → POST /api/chat {message}
         ↓
    Flask receives message
         ↓
    LangChain Agent initializes
         ↓
    Agent evaluates tools:
    • CurrentTotalExpense
    • ExpenseAnalyzer
    • ExpenseForecast
         ↓
    Groq LLM (LLaMA 3.1) processes
         ↓
    Chroma retrieves relevant expense data (RAG)
         ↓
    Agent formulates response
         ↓
    Return response JSON
         ↓
Browser → Display in chat
```

### 3. Forecast Generation
```
Browser → GET /api/forecast
         ↓
    Calculate monthly totals
         ↓
    Compute growth rate
         ↓
    Project 6 months forward
         ↓
    Return forecast data
         ↓
Browser → Render line chart
```

## Component Interaction

```
Frontend Components          Backend Components        External Services
─────────────────────────────────────────────────────────────────────────

Navigation                   
├─ Dashboard ────────────→ Dashboard API ────────→ Pandas
├─ Chat ─────────────────→ Chat API ──────────→ LangChain
└─ Forecast ────────────→ Forecast API ────────→ Groq LLM

UI Rendering                                      Chroma Vector DB
├─ Charts ──────────────→ JavaScript processing
├─ Tables ──────────────→ Data formatting       
└─ Messages ────────────→ DOM manipulation
```

## Technology Layers

### Presentation Layer
- HTML5 (Structure)
- CSS3 (Styling - Gradients, Flexbox, Grid)
- JavaScript (Interactivity)
- Chart.js (Visualizations)

### Application Layer
- Flask (HTTP Server)
- Flask-CORS (Cross-origin support)
- Route handlers
- JSON serialization

### AI/Intelligence Layer
- LangChain (Orchestration)
- Groq (LLM Provider)
- ReAct Agent (Reasoning pattern)
- Vector embeddings

### Data Layer
- Pandas (In-memory processing)
- CSV (Data source)
- Chroma (Vector database)
- HuggingFace Embeddings

## Request/Response Flow

### API Request Example
```json
Request: POST /api/chat
Header: Content-Type: application/json
Body: {
  "message": "What's the total expense?"
}

Response:
{
  "response": "Your current total expense is ₹565,000.00 across all departments. The highest spending is in IT (Cloud services), followed by Operations and other departments."
}
```

### Error Handling
```
Client Error → Server catches → JSON response
{
  "error": "Invalid request",
  "status": 400
}
```

## Scalability Considerations

### Current Setup (Development)
- Single Flask instance
- In-memory data processing
- Vector DB persisted to disk

### Production Upgrade Path
```
Flask Dev → Gunicorn (4 workers)
         → Load balancer (NGINX)
         → Multiple instances
         
Chroma Vector DB → Persistent DB (PostgreSQL)
                → Distributed cache (Redis)
                
CSV data → Database
        → Real-time sync
```

## Security Architecture

```
User Input → Validation → Sanitization → Processing → Output
     ↓           ↓            ↓
  CORS      Input type    Injection       Response
  check      check         check          encoding
```

## Performance Optimization Points

| Component | Optimization |
|-----------|--------------|
| Frontend | Charts debounced, lazy loading |
| Backend | Response caching, indexed vectors |
| AI | Temperature tuning, model selection |
| Database | Embedding caching, k optimization |

---

**Architecture designed for clarity, maintainability, and scalability! 🚀**
