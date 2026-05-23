# 🛠️ Developer Configuration Guide

## Project Setup

### Environment Variables

Create a `.env` file in the project root:

```env
# Required: Groq API Key for LLM
GROQ_API_KEY=your_groq_api_key_here

# Optional: Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True

# Optional: Database Path
VECTOR_DB_PATH=./expense_vector_db
```

### Get Your Groq API Key

1. Visit: https://console.groq.com
2. Sign up for free account
3. Create new API key
4. Add to `.env` file

## Backend Configuration

### Flask Settings

Edit `app.py` to customize:

```python
# Change port
app.run(debug=True, port=5000)

# Change LLM model
llm = ChatGroq(
    model_name="llama-3.1-8b-instant",  # Try: llama-3.1-70b-versatile
    temperature=0.2  # Lower = more deterministic, Higher = more creative
)

# Change embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
```

### Available Groq Models

- `llama-3.1-8b-instant` - Fast & lightweight
- `llama-3.1-70b-versatile` - More capable but slower
- `mixtral-8x7b-32768` - Good performance/speed balance

## Frontend Configuration

### CSS Customization

Edit `static/style.css`:

```css
:root {
    --primary: #6366f1;           /* Main brand color */
    --primary-dark: #4f46e5;      /* Darker shade */
    --secondary: #8b5cf6;         /* Accent color */
    --success: #10b981;           /* Success state */
    --warning: #f59e0b;           /* Warning state */
    --danger: #ef4444;            /* Error state */
    --dark: #1f2937;              /* Text color */
    --light: #f9fafb;             /* Background light */
    --border: #e5e7eb;            /* Border color */
}
```

### Chart Configuration

Modify chart settings in `static/script.js`:

```javascript
// Change chart types
departmentChart = new Chart(ctx, {
    type: 'pie',  // Try: 'bar', 'line', 'radar'
    data: { ... }
});

// Customize colors
backgroundColor: [
    '#667eea',
    '#764ba2',
    '#f093fb',
    // Add more colors...
]
```

## Database Configuration

### Chroma Vector DB

Location: `./expense_vector_db/`

To reset the database:

```bash
rm -rf expense_vector_db/
```

This will force recreation from CSV on next run.

### CSV Format

Expected format for `expenses.csv`:

```csv
date,department,category,amount,vendor,notes
2024-01-05,IT,Cloud,42000,AWS,EC2 compute usage
2024-01-18,Finance,Software,18000,SAP,ERP license renewal
```

**Required Columns:**
- `date` - ISO format (YYYY-MM-DD)
- `department` - Department name
- `category` - Expense category
- `amount` - Numeric amount
- `vendor` - Vendor/provider name
- `notes` - Optional notes

## API Configuration

### CORS Settings

Currently allows all origins. To restrict:

```python
from flask_cors import CORS

CORS(app, resources={
    r"/api/*": {
        "origins": ["https://yourdomain.com"],
        "methods": ["GET", "POST"],
        "allow_headers": ["Content-Type"]
    }
})
```

### Response Format

All API endpoints return JSON:

```json
{
    "data": { ... },
    "error": null,
    "status": "success"
}
```

## Performance Tuning

### Embedding Model Options

```python
# Fast & lightweight
"sentence-transformers/all-MiniLM-L6-v2"

# Better quality
"sentence-transformers/all-mpnet-base-v2"

# Very fast
"sentence-transformers/paraphrase-MiniLM-L6-v2"
```

### LLM Temperature

```python
temperature=0.0   # Deterministic (best for facts)
temperature=0.2   # Conservative (default)
temperature=0.7   # Balanced
temperature=1.0   # Creative
```

### Vector Store K (Number of Results)

```python
retriever = vectordb.as_retriever(search_kwargs={"k": 5})
# Adjust k based on your needs (3-10 recommended)
```

## Debugging

### Enable Verbose Logging

```python
# In app.py
agent = initialize_agent(
    tools=[...],
    llm=llm,
    verbose=True  # Shows agent reasoning
)
```

### Check API Responses

Use browser dev tools (F12) → Network tab to inspect:
- Request payload
- Response status
- Response body

### Test Endpoints

```bash
# Test dashboard endpoint
curl http://localhost:5000/api/dashboard

# Test forecast endpoint
curl http://localhost:5000/api/forecast

# Test chat endpoint
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is total expense?"}'
```

## Deployment

### Production Settings

```python
# app.py changes for production

# Disable debug mode
app.run(debug=False)

# Use production WSGI server
# gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Environment File for Production

```bash
# .env for production
GROQ_API_KEY=...
FLASK_ENV=production
FLASK_DEBUG=False
```

### Docker Support

Add `Dockerfile`:

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

Run with Docker:

```bash
docker build -t cost-monitor .
docker run -p 5000:5000 -e GROQ_API_KEY=... cost-monitor
```

## Troubleshooting

### Issue: LLM is slow
**Solution:** Use faster model `llama-3.1-8b-instant`

### Issue: High vector DB memory usage
**Solution:** Reduce k in retriever or use lighter embeddings

### Issue: Import errors
**Solution:** Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`

### Issue: CORS errors
**Solution:** Check Flask-CORS configuration, ensure headers match

## Monitoring

### Check System Resources

```bash
# Monitor memory usage
top

# Check port 5000
lsof -i :5000

# Check active connections
netstat -an | grep 5000
```

---

**Happy developing! 🚀**
