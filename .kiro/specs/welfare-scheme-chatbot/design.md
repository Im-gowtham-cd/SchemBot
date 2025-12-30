# Design Document: Social Welfare Scheme Eligibility Chatbot

## Overview

The Social Welfare Scheme Eligibility Chatbot is a natural language processing system that connects Indian citizens with government welfare schemes they're eligible for. The system uses a modular architecture with three core components: an NLP Extractor for understanding user queries, an Eligibility Matcher for finding relevant schemes, and a Chatbot interface for managing conversations.

The design emphasizes simplicity and accessibility, using rule-based NLP with keyword matching and entity extraction rather than complex ML models. This approach ensures the system is lightweight, interpretable, and can run on resource-constrained environments while still providing valuable assistance to citizens.

## Architecture

The system follows a pipeline architecture with clear separation of concerns:

```
User Input → NLP Extractor → User Profile → Eligibility Matcher → Ranked Schemes → Response Generator → User Output
                                                    ↓
                                            Scheme Database
```

### Component Interaction Flow

1. **Input Processing**: User submits a natural language query through the Chatbot interface
2. **Attribute Extraction**: NLP Extractor parses the query and extracts user attributes (occupation, income, etc.)
3. **Profile Building**: Extracted attributes are assembled into a User Profile dictionary
4. **Scheme Matching**: Eligibility Matcher compares the profile against all schemes in the database
5. **Ranking**: Matching schemes are scored and ranked by relevance
6. **Response Generation**: Top schemes are formatted into a user-friendly response
7. **Output**: Chatbot presents the results to the user

### Technology Stack

- **Language**: Python 3.8+
- **NLP Library**: spaCy for entity extraction and text processing
- **Data Storage**: JSON file for scheme database
- **Web Interface**: Flask for web deployment
- **CLI Interface**: Python CLI for testing and telecenter deployment
- **Translation**: Simple dictionary-based approach for Kannada keywords

## Components and Interfaces

### 1. NLP Extractor

**Purpose**: Extract structured attributes from unstructured natural language queries.

**Interface**:
```python
class NLPExtractor:
    def extract_attributes(query: str) -> dict:
        """
        Extract user attributes from natural language query.
        
        Args:
            query: User's natural language input
            
        Returns:
            Dictionary with extracted attributes:
            {
                'occupation': str | None,
                'income': float | None,
                'land_size': float | None,
                'education_level': str | None,
                'age': int | None,
                'gender': str | None,
                'children': list[dict] | None,
                'location': str | None
            }
        """
```

**Implementation Strategy**:
- Keyword matching for occupations (farmer, student, teacher, etc.)
- Regular expressions for numerical values (income, age, land size)
- Pattern matching for education levels (Class 10, 12th standard, graduate)
- Gender detection from keywords (girl child, woman, female, male)
- Multilingual keyword dictionary for Kannada terms

**Key Methods**:
- `_detect_occupation(text)`: Identifies occupation from keywords
- `_extract_numbers(text)`: Extracts numerical values with context
- `_detect_education(text)`: Identifies education level mentions
- `_extract_family_info(text)`: Parses family composition details
- `_normalize_attributes(attrs)`: Standardizes extracted values

### 2. Scheme Database

**Purpose**: Store and retrieve government scheme information with eligibility criteria.

**Data Model Example (PM-KISAN Scheme)**:
```python
{
    "scheme_id": "pm_kisan",
    "name": "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
    "sector": "agriculture",
    "description": "Income support scheme for small and marginal farmers",
    "benefits": "₹6,000 per year (₹2,000 in 3 installments) as income support",
    "eligibility": {
        "occupation": ["farmer"],
        "income_max": null,
        "income_min": null,
        "age_min": null,
        "age_max": null,
        "education_level": null,
        "gender": null,
        "land_max": 2.0,  # hectares
        "location": null,
        "other_criteria": ["small and marginal farmers"]
    },
    "application_link": "https://pmkisan.gov.in",
    "documents_required": ["Aadhaar card", "Land ownership documents", "Bank account details"]
}
```

**Interface**:
```python
class SchemeDatabase:
    def load_schemes(filepath: str) -> list[dict]:
        """Load schemes from JSON file."""
        
    def get_all_schemes() -> list[dict]:
        """Return all schemes in database."""
        
    def get_scheme_by_id(scheme_id: str) -> dict | None:
        """Retrieve specific scheme by ID."""
        
    def get_schemes_by_sector(sector: str) -> list[dict]:
        """Filter schemes by sector."""
```

### 3. Eligibility Matcher

**Purpose**: Match user profiles against scheme eligibility criteria and rank results.

**Interface**:
```python
class EligibilityMatcher:
    def match_schemes(user_profile: dict, schemes: list[dict]) -> list[tuple[dict, float]]:
        """
        Match user profile against schemes and return ranked results.
        
        Args:
            user_profile: Dictionary of user attributes
            schemes: List of scheme dictionaries
            
        Returns:
            List of (scheme, score) tuples sorted by score descending
        """
        
    def calculate_match_score(user_profile: dict, scheme: dict) -> float:
        """
        Calculate match score between user profile and scheme.
        
        Returns:
            Score between 0.0 and 1.0 indicating match quality
        """
        
    def check_eligibility(user_profile: dict, criteria: dict) -> tuple[bool, list[str]]:
        """
        Check if user meets eligibility criteria.
        
        Returns:
            (is_eligible, missing_criteria)
        """
```

**Matching Algorithm**:
1. For each scheme, check if user meets mandatory criteria
2. Calculate match score based on:
   - Number of criteria matched / Total criteria (base score)
   - Bonus for exact occupation match (+0.2)
   - Bonus for sector relevance (+0.1)
3. Filter schemes with score > 0.3 (at least 30% match)
4. Sort by score descending
5. Return top 5 schemes

**Eligibility Rules**:
- Income: User income must be ≤ scheme's income_max (if specified)
- Age: User age must be within [age_min, age_max] range (if specified)
- Occupation: User occupation must be in scheme's occupation list (if specified)
- Education: User education level must match or exceed requirement (if specified)
- Land: User land size must be ≤ scheme's land_max (if specified)
- Gender: User gender must match scheme requirement (if specified)

### 4. Chatbot Interface

**Purpose**: Manage conversation flow, handle user interactions, and coordinate components.

**Interface**:
```python
class Chatbot:
    def __init__(self, extractor: NLPExtractor, matcher: EligibilityMatcher, 
                 database: SchemeDatabase):
        """Initialize chatbot with required components."""
        
    def process_query(query: str, session_context: dict = None) -> str:
        """
        Process user query and return response.
        
        Args:
            query: User's natural language input
            session_context: Optional conversation context
            
        Returns:
            Formatted response string
        """
        
    def format_response(schemes: list[tuple[dict, float]]) -> str:
        """Format matched schemes into user-friendly response."""
        
    def generate_clarifying_question(user_profile: dict) -> str | None:
        """Generate follow-up question if profile is incomplete."""
```

**Conversation States**:
- `INITIAL`: Waiting for first query
- `GATHERING_INFO`: Asking clarifying questions
- `PRESENTING_RESULTS`: Showing matched schemes
- `SCHEME_DETAILS`: Providing detailed information about specific scheme

**Response Templates**:
- Schemes found: "Based on your profile, you may be eligible for: [list of schemes]"
- No schemes found: "I couldn't find schemes matching your exact criteria, but you may check..."
- Clarifying question: "To help you better, could you tell me [missing information]?"
- Error: "I'm having trouble understanding. Could you try rephrasing?"

### 5. Multilingual Support

**Purpose**: Enable Kannada language support through keyword translation.

**Implementation**:
```python
KANNADA_KEYWORDS = {
    'kisan': 'farmer',
    'vidyarthi': 'student',
    'mahila': 'woman',
    'balika': 'girl',
    'vayassu': 'age',
    'aay': 'income',
    # ... more mappings
}

def translate_keywords(text: str) -> str:
    """Replace Kannada keywords with English equivalents."""
```

**Approach**:
- Maintain a dictionary of common Kannada terms and their English equivalents
- Pre-process queries by replacing Kannada keywords before NLP extraction
- For full Kannada support, integrate Google Translate API (future enhancement)
- Response generation can use template-based translation for common phrases

## Data Models

### User Profile
```python
{
    'occupation': str | None,        # farmer, student, teacher, etc.
    'income': float | None,          # Annual income in rupees
    'land_size': float | None,       # Land ownership in hectares
    'education_level': str | None,   # Class 10, 12, Graduate, etc.
    'age': int | None,               # Age in years
    'gender': str | None,            # male, female, other
    'children': list[dict] | None,   # [{'age': int, 'gender': str, 'education': str}]
    'location': str | None,          # State or district
    'raw_query': str                 # Original user input
}
```

### Scheme
```python
{
    'scheme_id': str,
    'name': str,
    'sector': str,
    'description': str,
    'benefits': str,
    'eligibility': {
        'occupation': list[str] | None,
        'income_max': float | None,
        'income_min': float | None,
        'age_min': int | None,
        'age_max': int | None,
        'education_level': list[str] | None,
        'gender': str | None,
        'land_max': float | None,
        'location': list[str] | None,
        'other_criteria': list[str]
    },
    'application_link': str,
    'documents_required': list[str]
}
```

### Match Result
```python
{
    'scheme': dict,           # Full scheme object
    'score': float,           # Match score 0.0-1.0
    'matched_criteria': list[str],  # Criteria that matched
    'missing_criteria': list[str]   # Criteria not met
}
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### NLP Extraction Properties

**Property 1: Attribute extraction completeness**
*For any* query containing occupation keywords from the supported list, the NLP_Extractor should extract and correctly categorize the occupation type.
**Validates: Requirements 1.2**

**Property 2: Numerical value extraction**
*For any* query containing numerical information (age, income, land size), the NLP_Extractor should extract and normalize these values to standard units.
**Validates: Requirements 1.3**

**Property 3: Family information extraction**
*For any* query containing family composition details (children, dependents, gender), the NLP_Extractor should extract these attributes into structured format.
**Validates: Requirements 1.4**

**Property 4: Multilingual keyword recognition**
*For any* supported Kannada occupation term, the NLP_Extractor should map it to the correct English equivalent before extraction.
**Validates: Requirements 5.3**

### Scheme Database Properties

**Property 5: Scheme data structure validation**
*For any* scheme added to the database, all required fields (name, sector, eligibility, benefits, application_link) must be present and non-empty.
**Validates: Requirements 2.1, 2.4**

**Property 6: Eligibility criteria type support**
*For any* combination of eligibility criteria types (occupation, income, age, education, gender, land, location), the Scheme_Database should store and retrieve them correctly.
**Validates: Requirements 2.2**

**Property 7: Sector organization**
*For any* scheme in the database, retrieving schemes by sector should return all and only schemes matching that sector.
**Validates: Requirements 2.3**

### Eligibility Matching Properties

**Property 8: Mandatory criteria enforcement**
*For any* user profile and scheme, if the scheme is returned as a match, the user profile must satisfy all mandatory eligibility criteria of that scheme.
**Validates: Requirements 3.2**

**Property 9: Match score ranking**
*For any* set of matching schemes, they should be ordered by match score in descending order (highest score first).
**Validates: Requirements 3.3**

**Property 10: Range-based criteria validation**
*For any* user profile with numerical attributes (age, income, land size) and scheme with range-based criteria, the matcher should correctly evaluate whether the user falls within the specified ranges.
**Validates: Requirements 3.5**

**Property 11: Partial match fallback**
*For any* user profile where no schemes match all criteria, the matcher should return schemes with partial matches (score > 0.3) rather than an empty result set.
**Validates: Requirements 3.4**

**Property 12: Complete scheme evaluation**
*For any* user profile, the eligibility matcher should evaluate all schemes in the database, not skipping any schemes during the matching process.
**Validates: Requirements 3.1**

### Response Generation Properties

**Property 13: Response content completeness**
*For any* set of matched schemes, the formatted response should include scheme name, description, benefits, and application link for each scheme.
**Validates: Requirements 4.1, 4.2**

**Property 14: Response size limiting**
*For any* result set with more than 5 schemes, the chatbot response should contain at most 5 schemes (the top-ranked ones).
**Validates: Requirements 4.4**

**Property 15: Scheme detail completeness**
*For any* specific scheme requested by name, the detailed response should include eligibility criteria, benefits, application process, required documents, and official links.
**Validates: Requirements 7.2, 7.4**

### Conversation Flow Properties

**Property 16: Incomplete profile handling**
*For any* user profile missing critical attributes (occupation or income), the chatbot should generate a clarifying question to gather the missing information.
**Validates: Requirements 1.5, 6.1**

**Property 17: Single question generation**
*For any* incomplete user profile, the chatbot should generate at most one clarifying question per interaction, not multiple questions simultaneously.
**Validates: Requirements 6.2**

**Property 18: Context persistence**
*For any* conversation with multiple exchanges, information extracted in earlier exchanges should be retained and available in the user profile for subsequent matching.
**Validates: Requirements 6.3**

**Property 19: Profile update triggers re-matching**
*For any* user profile that receives additional information, the eligibility matcher should be invoked again with the updated profile to find newly relevant schemes.
**Validates: Requirements 6.4**

**Property 20: Scheme lookup by name**
*For any* valid scheme name in the database, when a user requests information about that scheme, the chatbot should retrieve and display the complete scheme details.
**Validates: Requirements 7.1**

### Privacy and Security Properties

**Property 21: Session data cleanup**
*For any* user session, when the session ends, all user profile data and conversation context should be cleared from memory.
**Validates: Requirements 8.1, 8.2**

**Property 22: Log anonymization**
*For any* interaction logged for system improvement, the log entry should not contain personally identifiable information (specific names, addresses, phone numbers).
**Validates: Requirements 8.4**

### Error Handling Properties

**Property 23: Unparseable input handling**
*For any* user input that cannot be parsed by the NLP_Extractor (no attributes extracted), the chatbot should return a helpful error message with example queries.
**Validates: Requirements 9.1**

**Property 24: Extraction failure fallback**
*For any* query where NLP extraction fails to identify key attributes, the chatbot should fall back to asking guided questions to gather information.
**Validates: Requirements 9.3**

**Property 25: Fuzzy matching for typos**
*For any* occupation or scheme name with minor typos (1-2 character differences), the system should recognize and match it to the correct term using fuzzy string matching.
**Validates: Requirements 9.4**

**Property 26: Graceful error handling**
*For any* unexpected error during processing, the chatbot should log the error details and return a user-friendly message without exposing technical details.
**Validates: Requirements 9.5**

## Error Handling

### Error Categories

**1. Input Parsing Errors**
- **Cause**: User input contains no recognizable attributes
- **Handling**: Return friendly error message with examples: "I couldn't understand that. Try something like: 'I am a farmer with 2 hectares of land' or 'I have a daughter in 10th standard'"
- **Recovery**: Prompt user to rephrase or offer guided question flow

**2. Database Errors**
- **Cause**: Scheme database file not found or corrupted
- **Handling**: Log error, return message: "I'm having trouble accessing scheme information. Please try again in a moment."
- **Recovery**: Attempt to reload database, fall back to cached schemes if available

**3. No Matches Found**
- **Cause**: User profile doesn't match any schemes (even partially)
- **Handling**: Return encouraging message: "I couldn't find specific schemes for your situation, but you may find relevant programs at [government portal link]"
- **Recovery**: Suggest broadening search or checking general eligibility portals

**4. Incomplete Profile**
- **Cause**: User query lacks critical information for matching
- **Handling**: Ask targeted clarifying question: "To help you better, could you tell me your occupation?" or "What is your approximate annual income?"
- **Recovery**: Collect missing information through conversation

**5. Multilingual Processing Errors**
- **Cause**: Kannada text cannot be processed or translated
- **Handling**: Attempt keyword-based fallback, ask user to provide information in English if needed
- **Recovery**: Use bilingual keyword dictionary for common terms

**6. Session Management Errors**
- **Cause**: Session context lost or corrupted
- **Handling**: Start fresh conversation, inform user: "Let's start over. How can I help you find government schemes?"
- **Recovery**: Initialize new session with empty context

### Error Logging

All errors should be logged with:
- Timestamp
- Error type and message
- User query (anonymized)
- System state at time of error
- Stack trace (for debugging)

Logs should be stored locally and reviewed periodically for system improvement.

## Testing Strategy

### Overview

The testing strategy employs a dual approach combining unit tests for specific scenarios and property-based tests for universal correctness properties. This ensures both concrete functionality and general robustness across diverse inputs.

### Property-Based Testing

**Framework**: Hypothesis (Python property-based testing library)

**Configuration**:
- Minimum 100 iterations per property test
- Each test tagged with format: `# Feature: welfare-scheme-chatbot, Property N: [property text]`
- Custom generators for domain-specific data (user profiles, schemes, queries)

**Test Generators**:

```python
# Generate random user profiles
@st.composite
def user_profile_strategy(draw):
    return {
        'occupation': draw(st.sampled_from(['farmer', 'student', 'teacher', 'worker', None])),
        'income': draw(st.one_of(st.none(), st.floats(min_value=0, max_value=1000000))),
        'age': draw(st.one_of(st.none(), st.integers(min_value=0, max_value=100))),
        'land_size': draw(st.one_of(st.none(), st.floats(min_value=0, max_value=50))),
        # ... other attributes
    }

# Generate random schemes
@st.composite
def scheme_strategy(draw):
    return {
        'scheme_id': draw(st.text(min_size=1)),
        'name': draw(st.text(min_size=1)),
        'sector': draw(st.sampled_from(['agriculture', 'education', 'healthcare'])),
        # ... other fields
    }

# Generate queries with embedded attributes
@st.composite
def query_with_occupation_strategy(draw):
    occupation = draw(st.sampled_from(['farmer', 'student', 'teacher']))
    templates = [
        f"I am a {occupation}",
        f"I work as a {occupation}",
        f"My occupation is {occupation}"
    ]
    return draw(st.sampled_from(templates)), occupation
```

**Property Test Examples**:

```python
# Property 8: Mandatory criteria enforcement
@given(user_profile_strategy(), st.lists(scheme_strategy(), min_size=1))
def test_mandatory_criteria_enforcement(user_profile, schemes):
    # Feature: welfare-scheme-chatbot, Property 8: Mandatory criteria enforcement
    matcher = EligibilityMatcher()
    matches = matcher.match_schemes(user_profile, schemes)
    
    for scheme, score in matches:
        is_eligible, missing = matcher.check_eligibility(user_profile, scheme['eligibility'])
        assert is_eligible, f"Matched scheme has unmet criteria: {missing}"

# Property 1: Attribute extraction completeness
@given(query_with_occupation_strategy())
def test_occupation_extraction(query, expected_occupation):
    # Feature: welfare-scheme-chatbot, Property 1: Attribute extraction completeness
    extractor = NLPExtractor()
    profile = extractor.extract_attributes(query)
    assert profile['occupation'] == expected_occupation
```

### Unit Testing

**Framework**: pytest

**Test Categories**:

**1. NLP Extraction Tests**
- Test specific occupation keywords: "farmer", "kisan", "student"
- Test numerical extraction: "2 hectares", "Rs 50000 annual income", "age 45"
- Test education levels: "10th standard", "Class 12", "graduate"
- Test edge cases: empty input, very long input, special characters

**2. Eligibility Matching Tests**
- Test exact matches: user meets all criteria
- Test partial matches: user meets some criteria
- Test no matches: user meets no criteria
- Test range boundaries: income exactly at max, age at min/max
- Test missing criteria: scheme has no income requirement

**3. Response Generation Tests**
- Test formatting with 1, 3, 5, 10 schemes
- Test empty result set
- Test scheme detail formatting
- Test error message generation

**4. Chatbot Integration Tests**
- Test end-to-end flow: query → extraction → matching → response
- Test conversation state management
- Test clarifying question generation
- Test session cleanup

**5. Database Tests**
- Test loading valid JSON
- Test handling malformed JSON
- Test scheme retrieval by ID and sector
- Test validation of required fields

**6. Multilingual Tests**
- Test Kannada keyword translation: "kisan" → "farmer"
- Test mixed language queries
- Test unsupported language handling

### Test Data

**Real Government Schemes** (18 schemes from schemes_database.json):

**Agriculture Sector:**
1. **PM-KISAN**: ₹6,000/year income support for farmers with ≤2 hectares land
2. **Soil Health Card Scheme**: Free soil testing and fertilizer recommendations for farmers
3. **Pradhan Mantri Fasal Bima Yojana**: Crop insurance with up to 50% premium subsidy

**Education Sector:**
4. **Sukanya Samriddhi Yojana**: 7.6% p.a. savings account for girl child (age 0-10)
5. **Beti Bachao Beti Padhao**: Educational support and incentives for girl child
6. **National Scholarship Scheme**: ₹500-₹10,000/month for SC/ST/OBC students
7. **Post-Matric Scholarship**: Tuition fees and maintenance for SC/ST students (12th+)
8. **Kanya Shiksha Pravesh Yojana**: Free education and stipend for girl students

**Health Sector:**
9. **Ayushman Bharat (PMJAY)**: ₹5 lakh health insurance for families earning <₹5 lakh

**Social Welfare:**
10. **Bhamashah Card Scheme**: Direct cash transfer and benefits for women
11. **Pradhan Mantri Ujjwala Yojana**: Free LPG connection for low-income families
12. **National Family Benefit Scheme**: ₹10,000 assistance on breadwinner's death

**Financial Inclusion:**
13. **Pradhan Mantri Jan Dhan Yojana**: Free bank account with insurance benefits
14. **Pradhan Mantri MUDRA Yojana**: Collateral-free loans up to ₹10 lakh for small business

**Social Security:**
15. **Atal Pension Yojana**: Guaranteed pension ₹1,000-₹5,000/month after age 60
16. **Indira Gandhi National Old Age Pension**: ₹500-₹1,000/month for seniors (60+)
17. **Indira Gandhi National Widow Pension**: ₹500-₹1,000/month for widows (40+)
18. **Indira Gandhi National Disability Pension**: ₹500-₹1,000/month for disabled persons

### Test Coverage Goals

- Line coverage: > 85%
- Branch coverage: > 80%
- Property tests: All 26 properties implemented
- Unit tests: All critical paths and edge cases
- Integration tests: All component interactions

### Continuous Testing

- Run unit tests on every code change
- Run property tests before commits
- Run full test suite in CI/CD pipeline
- Monitor test execution time (property tests may be slower)
- Review and update tests when requirements change

## Implementation Notes

### Development Phases

**Phase 1: Core Components**
- Implement NLP Extractor with keyword matching
- Create Scheme Database with JSON storage
- Build Eligibility Matcher with scoring algorithm

**Phase 2: Chatbot Interface**
- Implement conversation flow management
- Add response generation and formatting
- Integrate all components

**Phase 3: Multilingual Support**
- Add Kannada keyword dictionary
- Implement keyword translation
- Test with bilingual queries

**Phase 4: Testing & Refinement**
- Write property-based tests
- Write unit tests
- Fix bugs and refine matching algorithm

**Phase 5: Deployment**
- Create web interface with Flask
- Add CLI interface
- Deploy and test with real users

### Performance Considerations

- **NLP Extraction**: O(n) where n is query length - very fast
- **Scheme Matching**: O(m) where m is number of schemes - acceptable for < 1000 schemes
- **Response Generation**: O(k) where k is number of matches - limited to 5, very fast
- **Overall latency**: Target < 500ms for typical query

### Scalability

- Current design handles up to 1000 schemes efficiently
- For larger databases (10,000+ schemes), consider:
  - Indexing schemes by sector and occupation
  - Caching frequently accessed schemes
  - Using a proper database (SQLite, PostgreSQL) instead of JSON
  - Pre-filtering schemes before detailed matching

### Future Enhancements

**1. Machine Learning Integration**
- Train classifier for better intent recognition
- Use embeddings for semantic similarity matching
- Implement feedback loop to improve recommendations

**2. Advanced NLP**
- Use spaCy's dependency parsing for complex queries
- Add named entity recognition for locations and organizations
- Support more languages (Hindi, Tamil, Telugu)

**3. Personalization**
- Remember user preferences across sessions (with consent)
- Learn from user feedback on scheme relevance
- Provide proactive notifications for new schemes

**4. Integration**
- Connect to live government scheme APIs
- Enable direct application submission
- Integrate with document verification services

**5. Analytics**
- Track most searched schemes
- Identify gaps in scheme coverage
- Generate reports for policy makers


## Real-Time Data Integration

### Overview

The system integrates with government APIs to fetch real-time scheme data, ensuring users always receive current information. The architecture uses a caching layer with automatic refresh to balance data freshness with system performance.

### Architecture

```
Government APIs → API Client → Data Validator → Scheme Database Cache → Eligibility Matcher
     ↓                                                    ↓
myScheme API                                      Local JSON Fallback
data.gov.in
```

### API Client Component

**Purpose**: Fetch scheme data from government APIs and handle API communication.

**Interface**:
```python
class APIClient:
    def fetch_schemes_from_myscheme() -> list[dict]:
        """Fetch schemes from myScheme government API."""
        
    def fetch_schemes_from_datagovin() -> list[dict]:
        """Fetch schemes from data.gov.in API."""
        
    def validate_api_response(response: dict) -> bool:
        """Validate API response against expected schema."""
        
    def transform_api_data(api_data: dict) -> dict:
        """Transform API response to internal scheme format."""
```

**Implementation Strategy**:
- Use requests library for HTTP calls with timeout and retry logic
- Implement exponential backoff for failed API calls
- Cache API responses with TTL (Time To Live)
- Support multiple API sources with fallback priority
- Transform different API formats to unified internal schema

### Data Refresh Strategy

**Automatic Refresh**:
- Scheduled refresh every 24 hours (configurable)
- Background task using threading or celery
- Incremental updates to minimize data transfer
- Atomic database updates to prevent partial state

**Manual Refresh**:
- Admin endpoint to trigger immediate refresh
- CLI command for manual data sync
- Progress tracking and status reporting

**Fallback Mechanism**:
- Primary: Real-time API data
- Secondary: Cached API data (< 7 days old)
- Tertiary: Local JSON database
- Always maintain last known good state

### Data Validation

**Schema Validation**:
```python
SCHEME_SCHEMA = {
    "required_fields": ["scheme_id", "name", "sector", "eligibility", "benefits"],
    "optional_fields": ["application_link", "documents_required", "last_updated"],
    "eligibility_fields": ["occupation", "income_max", "age_min", "age_max", "gender"]
}
```

**Validation Rules**:
- All required fields must be present and non-empty
- Numerical fields must be valid numbers
- Date fields must be in ISO format
- URLs must be valid and accessible
- Reject invalid data and log errors

### API Sources

**1. myScheme API (https://www.myscheme.gov.in)**
- Comprehensive database of central and state schemes
- RESTful API with JSON responses
- Requires API key (free registration)
- Rate limit: 1000 requests/day

**2. data.gov.in API**
- Open government data platform
- Multiple datasets for different scheme categories
- No authentication required
- Rate limit: 500 requests/hour

**3. State Government APIs**
- Karnataka schemes: https://sevasindhu.karnataka.gov.in
- Other states can be added incrementally
- Varies by state implementation

### Caching Strategy

**Cache Layers**:
1. **Memory Cache**: In-memory dict for active session (5 minutes TTL)
2. **Database Cache**: SQLite/JSON for persistent storage (24 hours TTL)
3. **Fallback Cache**: Last known good data (no expiry)

**Cache Invalidation**:
- Time-based: Automatic after TTL expires
- Event-based: Manual refresh or API update notification
- Selective: Update only changed schemes

### Data Freshness Tracking

**Metadata**:
```python
{
    "last_updated": "2024-01-15T10:30:00Z",
    "data_source": "myscheme_api",
    "scheme_count": 150,
    "api_version": "v2.1",
    "next_refresh": "2024-01-16T10:30:00Z"
}
```

**User Visibility**:
- Display "Last updated: X hours ago" in responses
- Show data source (API vs cached) on request
- Alert users if data is stale (> 7 days)

### Error Handling

**API Failures**:
- Network timeout: Retry 3 times with exponential backoff
- Invalid response: Log error, use cached data
- Rate limit exceeded: Queue request for later
- Authentication failure: Alert admin, use fallback

**Data Quality Issues**:
- Missing required fields: Skip scheme, log warning
- Invalid data types: Attempt conversion, skip if fails
- Duplicate schemes: Merge based on scheme_id
- Conflicting data: Prefer API data over cached

### Performance Optimization

**Strategies**:
- Async API calls using asyncio/aiohttp
- Parallel fetching from multiple sources
- Incremental updates (only fetch changed schemes)
- Compression for API responses
- Connection pooling for repeated requests

**Monitoring**:
- Track API response times
- Monitor cache hit rates
- Log failed API calls
- Alert on data staleness

### Security Considerations

**API Keys**:
- Store in environment variables, not code
- Rotate keys periodically
- Use separate keys for dev/prod
- Never log API keys

**Data Validation**:
- Sanitize all API responses
- Prevent injection attacks
- Validate URLs before storing
- Check data integrity with checksums

### Configuration

**Settings**:
```python
API_CONFIG = {
    "myscheme": {
        "base_url": "https://api.myscheme.gov.in/v2",
        "api_key": os.getenv("MYSCHEME_API_KEY"),
        "timeout": 30,
        "retry_count": 3
    },
    "refresh_interval": 86400,  # 24 hours in seconds
    "cache_ttl": 3600,  # 1 hour
    "fallback_enabled": True,
    "max_schemes": 1000
}
```

### Correctness Properties for Real-Time Data

**Property 27: API data validation**
*For any* scheme data fetched from APIs, all required fields must be present and valid before being added to the database.
**Validates: Requirements 11.5**

**Property 28: Fallback mechanism**
*For any* API failure, the system should fall back to cached data and continue functioning without user-visible errors.
**Validates: Requirements 11.4**

**Property 29: Data freshness tracking**
*For any* scheme in the database, the system should track and report when the data was last updated.
**Validates: Requirements 11.7**

**Property 30: Backward compatibility**
*For any* existing JSON-based scheme, the system should continue to work correctly even after API integration is enabled.
**Validates: Requirements 11.10**
