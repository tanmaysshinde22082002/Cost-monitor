# ✅ Getting Started Checklist

## Pre-Flight Check

- [ ] Python 3.10+ installed
- [ ] Git installed (optional, for version control)
- [ ] Internet connection (for Groq API)
- [ ] Terminal/command line access

## Installation Steps

### 1. Get API Key
- [ ] Visit https://console.groq.com
- [ ] Create free account
- [ ] Generate API key
- [ ] Copy the key (you'll need it soon)

### 2. Prepare Files
- [ ] Navigate to project directory
- [ ] Verify `expenses.csv` exists
- [ ] Check `main.py` is present

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
- [ ] Installation completed without errors
- [ ] All packages installed successfully

### 4. Configure Environment
- [ ] Create `.env` file in project root
- [ ] Add: `GROQ_API_KEY=your_key_here`
- [ ] Replace with your actual API key
- [ ] Save the file

### 5. Start the Application

**Option A: Direct Run**
```bash
python app.py
```
- [ ] App starts successfully
- [ ] See "Flask backend ready!" message
- [ ] Running on http://localhost:5000

**Option B: Using Setup Script**
```bash
chmod +x setup.sh
./setup.sh
python app.py
```

### 6. Open in Browser
- [ ] Open web browser
- [ ] Go to http://localhost:5000
- [ ] Homepage loads successfully
- [ ] See dashboard with expense data

## First Time User Tasks

### Explore Dashboard
- [ ] Total expense displayed
- [ ] Department chart renders
- [ ] Category chart renders
- [ ] Recent transactions visible

### Try AI Assistant
- [ ] Click "AI Assistant" tab
- [ ] Type a question (e.g., "What's the total expense?")
- [ ] Click Send
- [ ] Get AI response

Example questions to try:
- [ ] "What's my total expense?"
- [ ] "Which department spends the most?"
- [ ] "What's the forecast for next month?"
- [ ] "Analyze the IT department spending"

### Check Forecast
- [ ] Click "Forecast" tab
- [ ] See 6-month projection chart
- [ ] View forecast table below

## Customization (Optional)

### Change Expense Data
- [ ] Edit `expenses.csv`
- [ ] Add your own expense records
- [ ] Follow CSV format:
  ```csv
  date,department,category,amount,vendor,notes
  ```
- [ ] Restart Flask app
- [ ] Dashboard updates with new data

### Customize Colors
- [ ] Open `static/style.css`
- [ ] Find `:root { ... }` section
- [ ] Change color values
- [ ] Refresh browser (Ctrl+R / Cmd+R)

### Adjust LLM Model
- [ ] Open `app.py`
- [ ] Find `model_name="llama-3.1-8b-instant"`
- [ ] Try: `llama-3.1-70b-versatile` (better but slower)
- [ ] Save and restart Flask

## Troubleshooting

### Port 5000 Already in Use
- [ ] Edit `app.py`
- [ ] Change `port=5000` to `port=5001`
- [ ] Restart Flask

### GROQ_API_KEY Not Found
- [ ] Check `.env` file exists
- [ ] Verify file is in project root
- [ ] Confirm `GROQ_API_KEY=...` is there
- [ ] Restart Flask app

### Slow AI Responses
- [ ] Using `llama-3.1-8b-instant` for speed
- [ ] Check internet connection
- [ ] Verify Groq API status at console.groq.com

### Frontend Not Loading
- [ ] Clear browser cache (Ctrl+Shift+Delete)
- [ ] Try different browser
- [ ] Check console (F12) for errors
- [ ] Verify Flask is running

## Documentation Files

Read these for more info:
- [ ] **README.md** - Complete project documentation
- [ ] **QUICKSTART.md** - 5-minute setup guide
- [ ] **DEVELOPER_CONFIG.md** - Configuration details
- [ ] **ARCHITECTURE.md** - System design
- [ ] **FRONTEND_SUMMARY.md** - What was added

## Next Steps

### For Users
- [ ] Explore dashboard features
- [ ] Try different AI questions
- [ ] Add your own expense data
- [ ] Share with team members

### For Developers
- [ ] Study `app.py` architecture
- [ ] Review `static/script.js` logic
- [ ] Explore `static/style.css` design
- [ ] Customize for your needs

### For Advanced Users
- [ ] Set up database for scalability
- [ ] Deploy using Docker
- [ ] Add authentication
- [ ] Integrate with accounting software

## Quick Commands Reference

```bash
# Start the app
python app.py

# Start with debug mode off
# (edit app.py first)
python app.py

# Run original CLI version
python main.py

# View logs
# Check terminal window running Flask

# Stop the app
# Press Ctrl+C in terminal
```

## Support Resources

- 🔑 **API Key Issues**: https://console.groq.com/docs/quickstart
- 📚 **LangChain Docs**: https://python.langchain.com
- 🐍 **Python**: https://python.org
- 💬 **Common Issues**: See README.md troubleshooting

## Success Indicators

✅ Dashboard loads with expense data  
✅ AI responds to questions naturally  
✅ Forecast shows projection curve  
✅ Charts render properly  
✅ All tabs navigate smoothly  

## You're All Set! 🎉

Your Cost Monitor is ready to use!

- Dashboard → Analyze expenses
- AI Assistant → Ask questions
- Forecast → Plan ahead

**Enjoy managing your expenses intelligently!**

---

Last updated: May 2026
