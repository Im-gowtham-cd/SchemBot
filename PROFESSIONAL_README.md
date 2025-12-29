# Welfare Scheme Eligibility Chatbot

A professional AI-powered chatbot that helps Indian citizens identify government welfare schemes they are eligible for using natural language input and rule-based eligibility matching.

## Project Objective

To build a simple, accessible system that:
- Reduces confusion about government schemes
- Improves awareness of available benefits
- Ensures welfare benefits reach the right people
- Empowers rural and low-income citizens

## Target Users

- **Farmers** - Agricultural schemes and subsidies
- **Students** - Educational scholarships and support
- **Women & Girl Children** - Women empowerment programs
- **Rural Citizens** - Rural development schemes
- **Low-Income Families** - Social welfare benefits

## Core Features

### 1. Natural Language Input
Users can describe their situation in plain English:
- "I am a farmer with 2 hectares of land"
- "I have a girl child studying in 10th standard"
- "My family income is low and I am a student"

### 2. Keyword-Based NLP Understanding
Automatically extracts:
- Occupation (farmer, student, worker)
- Gender (male, female)
- Education level (10th, 12th, graduate)
- Land holding (in hectares)
- Income level
- Age and caste category

### 3. User Profile Creation
Builds a temporary profile from extracted data:
```json
{
  "occupation": "farmer",
  "land_holding": 2,
  "gender": "female",
  "education_level": "10th"
}
```

### 4. Scheme Knowledge Base
- 18+ predefined government schemes
- Covers agriculture, education, health, social welfare
- Includes real scheme details (PM-KISAN, Ayushman Bharat, etc.)

### 5. Eligibility Matching Engine
- Rule-based comparison with scheme criteria
- Transparent and accurate matching
- Confidence scoring for recommendations

### 6. Personalized Recommendations
Returns:
- Scheme name and sector
- Benefits summary
- Application process
- Official website links

### 7. Professional Web Interface
- Clean, modern design with gradient text effects
- Solid background colors (no gradients)
- Professional typography and spacing
- Mobile responsive layout
- Interactive chat functionality

## System Architecture

```
User Input
    ↓
NLP Extractor (Keyword Matching)
    ↓
User Profile Builder
    ↓
Eligibility Matcher (Rule-Based)
    ↓
Scheme Database (JSON)
    ↓
Response Generator
    ↓
Display Results
```

## Project Structure

```
welfare-scheme-chatbot/
├── index.html                # Professional web interface
├── style.css                 # Clean styling with gradient text
├── script.js                 # Interactive functionality
├── flask_app.py              # Backend server
├── run_website.py            # Easy startup script
├── chatbot.py                # Main orchestrator
├── nlp_extractor.py          # NLP extraction module
├── eligibility_matcher.py    # Matching engine
├── schemes_database.json     # Government schemes database
├── test_chatbot.py           # Test suite (23 tests)
└── requirements.txt          # Dependencies
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Quick Start
```bash
# Easy start (recommended)
python run_website.py

# Manual start
pip install flask flask-cors
python flask_app.py

# Then open browser to: http://localhost:5000
```

## Usage Examples

### Example 1: Farmer
**Input:**
```
I am a farmer with 2 hectares of land
```

**Output:**
```
Found 3 eligible schemes:

1. PM-KISAN
   Benefits: ₹6,000 per year income support
   Website: pmkisan.gov.in

2. Soil Health Card Scheme
   Benefits: Free soil testing
   Website: soilhealth.dac.gov.in

3. Pradhan Mantri Fasal Bima Yojana
   Benefits: Crop insurance with premium subsidy
   Website: pmfby.gov.in
```

### Example 2: Student
**Input:**
```
I am a student studying in 12th standard from SC category with low income
```

**Output:**
```
Found 2 eligible schemes:

1. National Scholarship Scheme
   Benefits: ₹500-₹10,000 per month

2. Post-Matric Scholarship for SC/ST
   Benefits: Tuition fees + maintenance allowance
```

## Web Interface Features

The professional web interface includes:
- **Clean Design**: Professional layout without emojis
- **Gradient Text**: Beautiful gradient effects on headings
- **Solid Backgrounds**: No gradient backgrounds for better readability
- **Interactive Chat**: Real-time conversation with the bot
- **Profile Display**: Visual representation of extracted user data
- **Scheme Cards**: Professional cards for each eligible scheme
- **Example Prompts**: Quick-start buttons with sample inputs
- **Multiple Sections**: Chat, Examples, Schemes, About
- **Responsive Design**: Works on desktop and mobile

## Testing

Run the comprehensive test suite:
```bash
python test_chatbot.py
```

Tests cover:
- NLP extraction accuracy (7 tests)
- Eligibility matching logic (6 tests)
- Chatbot orchestration (6 tests)
- Edge cases and error handling (4 tests)

**Test Results: 23/23 tests passing (100% success rate)**

## Included Schemes

The database includes 18 major government schemes:

**Agriculture:**
- PM-KISAN
- Soil Health Card Scheme
- Pradhan Mantri Fasal Bima Yojana

**Education:**
- National Scholarship Scheme
- Post-Matric Scholarship (SC/ST)
- Sukanya Samriddhi Yojana
- Beti Bachao Beti Padhao
- Kanya Shiksha Pravesh Yojana

**Health:**
- Ayushman Bharat (PMJAY)

**Social Welfare:**
- Pradhan Mantri Ujjwala Yojana
- National Family Benefit Scheme
- Bhamashah Card Scheme

**Financial Inclusion:**
- Pradhan Mantri Jan Dhan Yojana
- Pradhan Mantri MUDRA Yojana

**Social Security:**
- Atal Pension Yojana
- Indira Gandhi Old Age Pension
- Indira Gandhi Widow Pension
- Indira Gandhi Disability Pension

## Technology Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.8+ |
| NLP | Regex + Keyword Matching |
| Web Framework | Flask + HTML/CSS/JS |
| Data Storage | JSON |
| Interface | Professional Web UI |

## Deployment Options

### Local Development
```bash
python run_website.py
```

### Production Deployment

#### Heroku
```bash
echo "web: python flask_app.py" > Procfile
git init && git add . && git commit -m "Initial commit"
heroku create welfare-scheme-bot
git push heroku main
```

#### Docker
```bash
docker build -t welfare-scheme-bot .
docker run -p 5000:5000 welfare-scheme-bot
```

## System Limitations

**Current Limitations (Acceptable for Prototype):**
- Uses rule-based matching (not ML training)
- Limited to 18 schemes in demo
- English-only interface
- No real-time government data sync
- No application submission capability

## Social Impact

This chatbot:
- Improves access to welfare information
- Reduces confusion and misinformation
- Empowers rural and low-income citizens
- Ensures schemes reach eligible beneficiaries
- Bridges the digital divide
- Promotes financial inclusion

## Future Enhancements

### Phase 2
- ML-based NLP (spaCy/NLTK)
- 100+ schemes coverage
- Multilingual support (Hindi, Kannada)
- Voice input capability

### Phase 3
- Real-time government API integration
- WhatsApp bot integration
- Mobile app (Android/iOS)
- Regional language support

### Phase 4
- State-specific schemes
- Application tracking
- Document upload & verification
- SMS notifications

## Contributing

Contributions welcome! Areas for improvement:
- Add more schemes to database
- Improve NLP extraction accuracy
- Add multilingual support
- Integrate with government APIs
- Enhance UI/UX design

## License

This is a prototype project for educational and social impact purposes.

## Support

For questions or issues:
- Check the technical documentation
- Review test cases for usage examples
- Visit official government portals for scheme information

## Acknowledgments

- Government of India for scheme information
- Open-source community for tools and libraries
- Target users for inspiring this solution

---

**Built with care for empowering Indian citizens through technology**