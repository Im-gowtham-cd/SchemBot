# Social Welfare Scheme Eligibility Chatbot - System Design

## 1. Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interface Layer                      │
│              (CLI / Streamlit Web Interface)                 │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│              Natural Language Processing                     │
│         (Keyword Extraction & Profile Building)             │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│              User Profile Module                            │
│    (Temporary Profile Creation from Extracted Data)         │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│         Eligibility Matching Engine                         │
│    (Rule-Based Comparison with Scheme Database)             │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│         Scheme Knowledge Base                               │
│    (JSON/CSV Database of Government Schemes)                │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│         Response Generation & Formatting                    │
│    (Personalized Recommendations & Guidance)                │
└─────────────────────────────────────────────────────────────┘
```

## 2. Data Models

### 2.1 User Profile Schema
```json
{
  "occupation": "farmer|student|homemaker|worker|other",
  "gender": "male|female|other",
  "education_level": "primary|secondary|10th|12th|graduate|other",
  "land_holding": "number (in hectares)",
  "annual_income": "number (in rupees)",
  "sector": "agriculture|education|health|social|other",
  "age": "number",
  "family_size": "number",
  "state": "string",
  "caste": "general|obc|sc|st",
  "employment_status": "employed|self-employed|unemployed|student"
}
```

### 2.2 Scheme Schema
```json
{
  "scheme_id": "unique_identifier",
  "scheme_name": "string",
  "sector": "string",
  "target_group": ["farmer", "student", "women"],
  "eligibility_rules": {
    "occupation": ["farmer"],
    "min_land": 0,
    "max_land": 5,
    "max_income": 500000,
    "education_level": ["any"],
    "age_range": [18, 100],
    "gender": ["any"],
    "caste": ["any"]
  },
  "benefits": "string",
  "application_process": "string",
  "official_website": "string"
}
```

## 3. Core Modules

### 3.1 NLP Module (Keyword Extraction)
- Extract occupation, gender, education, land, income, sector
- Use simple regex and keyword matching
- Handle variations (farmer = kisan, girl = ladki)
- Build user profile from extracted data

### 3.2 Eligibility Matching Engine
- Compare user profile against each scheme's eligibility rules
- Use AND logic for multiple conditions
- Return matching schemes with confidence scores
- Handle edge cases (missing data, ambiguous inputs)

### 3.3 Scheme Database
- Store 15-20 popular government schemes
- Cover sectors: agriculture, education, women, social welfare
- Include real scheme details (PM-KISAN, Soil Health Card, etc.)

### 3.4 Response Generator
- Format recommendations in simple, clear language
- Provide scheme name, benefits, and application info
- Include fallback guidance for no matches
- Maintain conversational tone

## 4. Technology Stack

| Component | Technology |
|-----------|-----------|
| Backend | Python 3.8+ |
| NLP | NLTK / spaCy (lightweight) |
| Web UI | Streamlit (optional) |
| Database | JSON / CSV |
| Deployment | Local / Cloud (Heroku/AWS) |

## 5. Data Flow

```
User Input
    ↓
NLP Module (Extract Keywords)
    ↓
Build User Profile
    ↓
Load Scheme Database
    ↓
Eligibility Matching Engine
    ↓
Filter Matching Schemes
    ↓
Generate Response
    ↓
Display to User
```

## 6. Eligibility Matching Logic

```python
def is_eligible(user_profile, scheme):
    for rule_key, rule_value in scheme['eligibility_rules'].items():
        user_value = user_profile.get(rule_key)
        
        if not matches(user_value, rule_value):
            return False
    
    return True
```

## 7. Error Handling & Edge Cases

| Case | Handling |
|------|----------|
| Missing data | Use "any" or skip that condition |
| Ambiguous input | Ask clarifying questions |
| No matches | Suggest checking official portals |
| Invalid input | Politely ask for clarification |

## 8. Scalability Considerations

- **Phase 1**: Rule-based matching (current)
- **Phase 2**: Add ML-based NLP for better extraction
- **Phase 3**: Integrate real government APIs
- **Phase 4**: Multilingual support (Hindi, Kannada, etc.)
- **Phase 5**: Mobile app & WhatsApp integration

## 9. Testing Strategy

- Unit tests for NLP extraction
- Integration tests for eligibility matching
- Test cases for edge scenarios
- User acceptance testing with target users

## 10. Deployment Options

1. **CLI**: Simple command-line interface
2. **Streamlit Web**: Interactive web dashboard
3. **API**: REST API for third-party integration
4. **Mobile**: WhatsApp bot or mobile app (future)
