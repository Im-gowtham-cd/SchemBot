# 🚀 Quick Start Guide

Get the Welfare Scheme Chatbot running in 5 minutes!

## ⚡ Fast Setup

### Step 1: Install Python
Make sure you have Python 3.8+ installed:
```bash
python --version
```

### Step 2: Install Dependencies
```bash
pip install streamlit
```

### Step 3: Run the Web App
```bash
streamlit run app.py
```

That's it! The app will open in your browser at `http://localhost:8501`

## 🎯 Try These Examples

Once the app is running, try these inputs:

### Example 1: Farmer
```
I am a farmer with 2 hectares of land
```
**Expected:** PM-KISAN, Soil Health Card, Fasal Bima schemes

### Example 2: Student
```
I am a student studying in 12th standard from SC category with low income
```
**Expected:** National Scholarship, Post-Matric Scholarship

### Example 3: Girl Child
```
I have a girl child studying in 10th standard
```
**Expected:** Beti Bachao Beti Padhao, Sukanya Samriddhi, Kanya Shiksha

### Example 4: Senior Citizen
```
I am 65 years old with low income
```
**Expected:** Old Age Pension, Ayushman Bharat

### Example 5: Woman Entrepreneur
```
I am a woman looking for business loan
```
**Expected:** MUDRA Yojana, Jan Dhan Yojana

## 🖥️ Command Line Version

Prefer terminal? Run the CLI version:
```bash
python cli_app.py
```

## 🧪 Run Tests

Verify everything works:
```bash
python test_chatbot.py
```

## 📱 Features to Explore

1. **Profile Display**: See extracted information in the sidebar
2. **Example Buttons**: Click quick-start examples
3. **Scheme Cards**: Beautiful cards with all scheme details
4. **Chat History**: Review past conversations
5. **Useful Links**: Direct links to government portals

## 🎨 UI Theme

The interface features a vibrant color scheme:
- **Purple (#c300ff)**: Primary brand color
- **Pink (#ff00f7)**: Accent color
- **Yellow (#ffd900)**: Highlight color
- **Black borders**: Bold, modern design
- **Playful fonts**: Friendly and accessible

## 💡 Tips

1. **Be Specific**: Include occupation, income, education for best results
2. **Natural Language**: Write as you would speak
3. **Multiple Details**: Mention multiple aspects in one message
4. **Check Profile**: Verify extracted information in sidebar
5. **Explore Schemes**: Click website links for official details

## ❓ Troubleshooting

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

### Module Not Found
```bash
pip install -r requirements.txt
```

### Schemes Not Loading
Make sure `schemes_database.json` is in the same directory

## 🔗 Next Steps

- Read `README.md` for full documentation
- Check `SYSTEM_DESIGN.md` for technical details
- Review `schemes_database.json` to see all schemes
- Modify schemes to add more programs

## 📞 Need Help?

- Check the examples in the web interface
- Type 'help' in the CLI version
- Review test cases in `test_chatbot.py`
- Read the full README.md

---

**Happy Exploring! 🎉**
