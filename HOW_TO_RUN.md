# 🚀 How to Run the Welfare Scheme Chatbot

Complete guide to run the project in different ways.

## 📋 Quick Summary

You now have **3 different ways** to run the Welfare Scheme Chatbot:

1. **🌐 HTML Website** (Recommended - Beautiful UI)
2. **💻 Streamlit Web App** (Simple and Fast)
3. **⌨️ Command Line Interface** (Terminal-based)

---

## 🌐 Option 1: HTML Website (Recommended)

### Features
- Beautiful colorful theme (purple/pink/yellow)
- Interactive chat interface
- Animated background elements
- Mobile responsive design
- Multiple sections (Chat, Examples, Schemes, About)

### How to Run
```bash
# Method 1: Easy start (recommended)
python run_website.py

# Method 2: Manual start
pip install flask flask-cors
python flask_app.py

# Then open browser to: http://localhost:5000
```

### Files Used
- `index.html` - Main webpage
- `style.css` - Colorful theme
- `script.js` - Interactive functionality
- `flask_app.py` - Backend server

---

## 💻 Option 2: Streamlit Web App

### Features
- Clean, modern interface
- Real-time chat
- Profile visualization
- Scheme recommendations
- Built-in examples

### How to Run
```bash
# Install Streamlit
pip install streamlit

# Run the app
streamlit run app.py

# Opens automatically in browser at: http://localhost:8501
```

### Files Used
- `app.py` - Streamlit application

---

## ⌨️ Option 3: Command Line Interface

### Features
- Terminal-based interaction
- No browser required
- Fast and lightweight
- Perfect for servers

### How to Run
```bash
# Direct run
python cli_app.py

# Follow the prompts in terminal
```

### Files Used
- `cli_app.py` - CLI application

---

## 🧪 Testing & Demo

### Run Tests
```bash
python test_chatbot.py
```

### Run Demo
```bash
python demo.py
```

---

## 📦 Installation Requirements

### Minimal Setup (CLI only)
```bash
# No additional packages needed
python cli_app.py
```

### Streamlit Setup
```bash
pip install streamlit
streamlit run app.py
```

### Full Website Setup
```bash
pip install flask flask-cors streamlit
python run_website.py
```

### All Features
```bash
pip install -r requirements.txt
```

---

## 🎯 Which Option to Choose?

### Choose **HTML Website** if you want:
- ✅ Beautiful, colorful interface
- ✅ Professional presentation
- ✅ Mobile-friendly design
- ✅ Multiple sections and features
- ✅ Best for demos and showcasing

### Choose **Streamlit** if you want:
- ✅ Quick setup and running
- ✅ Clean, modern interface
- ✅ Built-in features
- ✅ Easy to modify
- ✅ Good for prototyping

### Choose **CLI** if you want:
- ✅ No browser required
- ✅ Fastest startup
- ✅ Minimal resources
- ✅ Server environments
- ✅ Quick testing

---

## 🔧 Troubleshooting

### Port Already in Use
```bash
# For Flask (port 5000)
lsof -ti:5000 | xargs kill -9

# For Streamlit (port 8501)
lsof -ti:8501 | xargs kill -9
```

### Missing Dependencies
```bash
# Install all requirements
pip install -r requirements.txt

# Or install individually
pip install streamlit flask flask-cors
```

### Python Version
Make sure you have Python 3.8 or higher:
```bash
python --version
```

---

## 📁 File Structure

```
welfare-scheme-chatbot/
│
├── 🌐 HTML WEBSITE
│   ├── index.html              # Main webpage
│   ├── style.css               # Colorful theme
│   ├── script.js               # Frontend logic
│   ├── flask_app.py            # Backend server
│   └── run_website.py          # Easy startup
│
├── 💻 STREAMLIT APP
│   └── app.py                  # Streamlit interface
│
├── ⌨️ CLI APP
│   └── cli_app.py              # Terminal interface
│
├── 🧠 CORE LOGIC
│   ├── chatbot.py              # Main orchestrator
│   ├── nlp_extractor.py        # NLP processing
│   └── eligibility_matcher.py  # Scheme matching
│
├── 📊 DATA
│   └── schemes_database.json   # 18 government schemes
│
├── 🧪 TESTING
│   ├── test_chatbot.py         # Test suite
│   └── demo.py                 # Interactive demo
│
└── 📚 DOCUMENTATION
    ├── README.md               # Main documentation
    ├── WEBSITE_README.md       # Website-specific guide
    ├── HOW_TO_RUN.md          # This file
    └── [other docs...]
```

---

## 🎉 Example Usage

### Try These Inputs (Any Interface)

1. **Farmer Scenario**
   ```
   I am a farmer with 2 hectares of land
   ```

2. **Student Scenario**
   ```
   I am a student studying in 12th standard from SC category with low income
   ```

3. **Girl Child Scenario**
   ```
   I have a girl child studying in 10th standard
   ```

4. **Senior Citizen Scenario**
   ```
   I am 65 years old with low income
   ```

5. **Complex Scenario**
   ```
   I am a farmer with 2 hectares of land. I have a girl child studying in 10th standard. My family income is low.
   ```

---

## 🌟 Recommended Workflow

### For First Time Users
1. Start with **HTML Website**: `python run_website.py`
2. Try the example scenarios
3. Explore all sections (Chat, Examples, Schemes, About)

### For Development
1. Run tests: `python test_chatbot.py`
2. Try CLI: `python cli_app.py`
3. Test Streamlit: `streamlit run app.py`
4. Run website: `python run_website.py`

### For Demos/Presentations
1. Use **HTML Website** for best visual impact
2. Have example scenarios ready
3. Show mobile responsiveness
4. Demonstrate different user types

---

## 📞 Need Help?

### Quick Fixes
- **Can't install packages?** Try `pip install --user -r requirements.txt`
- **Port in use?** Kill the process or use different port
- **Browser won't open?** Manually go to the URL shown
- **Slow performance?** Try CLI version for fastest response

### Documentation
- **Full Guide**: Read `README.md`
- **Website Details**: Read `WEBSITE_README.md`
- **Technical Details**: Read `SYSTEM_DESIGN.md`
- **Quick Start**: Read `QUICKSTART.md`

---

## ✅ Success Checklist

Before running, ensure you have:
- [x] Python 3.8+ installed
- [x] All project files downloaded
- [x] Dependencies installed (`pip install -r requirements.txt`)
- [x] Port 5000 (Flask) or 8501 (Streamlit) available
- [x] Internet connection (for some features)

---

## 🎯 Final Recommendation

**For the best experience with your requested colorful theme:**

```bash
python run_website.py
```

This will give you the beautiful HTML website with:
- ✨ Vibrant purple/pink/yellow theme
- 🎨 Animated background elements
- 📱 Mobile-responsive design
- 💬 Interactive chat interface
- 🎯 Professional presentation

**Perfect for demos, showcasing, and real-world usage!**

---

**🚀 Ready to go! Choose your preferred option and start helping citizens find government benefits!**