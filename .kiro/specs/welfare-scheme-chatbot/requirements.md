# Requirements Document

## Introduction

The Social Welfare Scheme Eligibility Chatbot is an AI-driven assistant designed to help Indian citizens discover government welfare schemes they are eligible for and guide them through the application process. The system addresses the critical problem of low awareness and uptake of government benefits, particularly in rural areas, by providing an accessible, natural language interface in English and Kannada.

## Glossary

- **Scheme**: A government welfare program offering benefits to eligible citizens
- **Eligibility_Criteria**: Specific conditions (age, income, occupation, etc.) that determine if a citizen qualifies for a scheme
- **NLP_Extractor**: Natural language processing component that extracts user attributes from conversational input
- **Eligibility_Matcher**: Component that matches user profiles against scheme eligibility criteria
- **User_Profile**: Collection of user attributes (occupation, income, education level, etc.) extracted from queries
- **Chatbot**: The conversational interface that interacts with users
- **Scheme_Database**: Structured repository of government schemes with eligibility information

## Requirements

### Requirement 1: Natural Language Query Processing

**User Story:** As a citizen, I want to describe my situation in natural language, so that I can easily find relevant schemes without understanding technical eligibility criteria.

#### Acceptance Criteria

1. WHEN a user submits a query in English, THE NLP_Extractor SHALL extract relevant attributes (occupation, income, land ownership, education level, family composition)
2. WHEN a user mentions occupation keywords (farmer, student, woman, senior citizen), THE NLP_Extractor SHALL identify and categorize the occupation type
3. WHEN a user provides numerical information (age, income, land size, class/grade), THE NLP_Extractor SHALL extract and normalize these values
4. WHEN a user query contains family information (children, dependents, gender), THE NLP_Extractor SHALL extract family composition attributes
5. WHEN extraction is ambiguous or incomplete, THE Chatbot SHALL ask clarifying questions to gather missing information

### Requirement 2: Scheme Database Management

**User Story:** As a system administrator, I want to maintain a structured database of government schemes, so that the chatbot can provide accurate and up-to-date information.

#### Acceptance Criteria

1. THE Scheme_Database SHALL store scheme information including name, sector, eligibility criteria, benefits, and application links
2. WHEN storing eligibility criteria, THE Scheme_Database SHALL support multiple criteria types (occupation, income range, age range, education level, gender, location)
3. THE Scheme_Database SHALL organize schemes by sector (agriculture, education, healthcare, women & child welfare, housing)
4. WHEN a scheme is added or updated, THE Scheme_Database SHALL validate that all required fields are present
5. THE Scheme_Database SHALL support at least 10 diverse schemes covering different sectors and eligibility criteria

### Requirement 3: Eligibility Matching

**User Story:** As a citizen, I want the system to identify schemes I'm eligible for based on my profile, so that I don't miss benefits I qualify for.

#### Acceptance Criteria

1. WHEN a User_Profile is provided, THE Eligibility_Matcher SHALL compare it against all schemes in the database
2. WHEN matching criteria, THE Eligibility_Matcher SHALL return schemes where the user meets all mandatory eligibility conditions
3. WHEN multiple schemes match, THE Eligibility_Matcher SHALL rank them by relevance (number of criteria matched)
4. WHEN no schemes match exactly, THE Eligibility_Matcher SHALL return schemes with partial matches and explain missing criteria
5. THE Eligibility_Matcher SHALL handle range-based criteria (income brackets, age ranges, land size limits)

### Requirement 4: Response Generation

**User Story:** As a citizen, I want to receive clear, actionable information about eligible schemes, so that I can understand my options and know how to apply.

#### Acceptance Criteria

1. WHEN schemes are found, THE Chatbot SHALL present scheme names, brief descriptions, and key benefits
2. WHEN displaying schemes, THE Chatbot SHALL include application links or next steps for each scheme
3. WHEN no schemes are found, THE Chatbot SHALL provide a helpful message and suggest checking the government portal
4. THE Chatbot SHALL limit responses to the top 5 most relevant schemes to avoid overwhelming users
5. WHEN presenting schemes, THE Chatbot SHALL use simple, non-technical language accessible to rural citizens

### Requirement 5: Multilingual Support

**User Story:** As a Kannada-speaking citizen, I want to interact with the chatbot in my native language, so that language barriers don't prevent me from accessing welfare information.

#### Acceptance Criteria

1. THE Chatbot SHALL accept queries in both English and Kannada
2. WHEN a query contains Kannada text, THE NLP_Extractor SHALL detect the language and process it appropriately
3. THE Chatbot SHALL recognize common occupation terms in both English and Kannada (farmer/kisan, student/vidyarthi)
4. WHEN responding in Kannada, THE Chatbot SHALL provide scheme information in Kannada
5. THE Chatbot SHALL support mixed-language queries (code-switching between English and Kannada)

### Requirement 6: Conversational Flow Management

**User Story:** As a citizen unfamiliar with government schemes, I want the chatbot to guide me through providing relevant information, so that I can get accurate results even if I don't know what details to share.

#### Acceptance Criteria

1. WHEN a user query lacks sufficient information, THE Chatbot SHALL ask targeted follow-up questions
2. WHEN gathering information, THE Chatbot SHALL ask one question at a time to avoid overwhelming users
3. THE Chatbot SHALL maintain conversation context across multiple exchanges
4. WHEN a user provides additional information, THE Chatbot SHALL update the User_Profile and re-run matching
5. THE Chatbot SHALL allow users to restart or modify their profile at any point in the conversation

### Requirement 7: Scheme Information Retrieval

**User Story:** As a citizen, I want to get detailed information about specific schemes, so that I can understand if they're right for me and how to apply.

#### Acceptance Criteria

1. WHEN a user asks about a specific scheme by name, THE Chatbot SHALL retrieve and display full scheme details
2. THE Chatbot SHALL provide information about eligibility criteria, benefits, application process, and required documents
3. WHEN asked about application steps, THE Chatbot SHALL provide step-by-step guidance
4. THE Chatbot SHALL include official government links for verification and application
5. WHEN scheme information is unavailable, THE Chatbot SHALL acknowledge the limitation and suggest alternative resources

### Requirement 8: Data Privacy and Security

**User Story:** As a citizen, I want my personal information to be handled securely, so that my privacy is protected while using the service.

#### Acceptance Criteria

1. THE Chatbot SHALL not store personally identifiable information beyond the current session
2. WHEN a session ends, THE Chatbot SHALL clear all user profile data
3. THE Chatbot SHALL not require authentication or registration for basic scheme discovery
4. WHEN logging interactions for improvement, THE Chatbot SHALL anonymize all user data
5. THE Chatbot SHALL display a privacy notice explaining data handling practices

### Requirement 9: Error Handling and Robustness

**User Story:** As a citizen with limited technical knowledge, I want the chatbot to handle my mistakes gracefully, so that I can still get the information I need.

#### Acceptance Criteria

1. WHEN a user input cannot be parsed, THE Chatbot SHALL provide a helpful error message and example queries
2. WHEN the Scheme_Database is unavailable, THE Chatbot SHALL display an appropriate error message and suggest retry
3. WHEN NLP extraction fails, THE Chatbot SHALL fall back to guided question-based information gathering
4. THE Chatbot SHALL handle typos and common misspellings in occupation and scheme names
5. WHEN an unexpected error occurs, THE Chatbot SHALL log the error and provide a user-friendly message

### Requirement 10: Accessibility and Deployment

**User Story:** As a rural citizen with limited internet access, I want to access the chatbot through multiple channels, so that I can get information regardless of my connectivity or device.

#### Acceptance Criteria

1. THE Chatbot SHALL be accessible through a web interface
2. THE Chatbot SHALL be deployable on messaging platforms (WhatsApp, Telegram)
3. THE Chatbot SHALL function on low-bandwidth connections with minimal data usage
4. THE Chatbot SHALL be accessible on mobile devices with responsive design
5. THE Chatbot SHALL provide a command-line interface for testing and telecenter deployment


### Requirement 11: Real-Time Data Integration

**User Story:** As a system administrator, I want the chatbot to fetch real-time scheme data from government APIs, so that users always receive the most current and accurate information about welfare schemes.

#### Acceptance Criteria

1. THE Chatbot SHALL integrate with government scheme APIs (myScheme API, data.gov.in) to fetch real-time scheme information
2. WHEN scheme data is fetched from APIs, THE Scheme_Database SHALL update its local cache with the latest information
3. THE Chatbot SHALL implement automatic data refresh at configurable intervals (default: daily)
4. WHEN API calls fail, THE Chatbot SHALL fall back to cached local data and log the failure
5. THE Chatbot SHALL validate API response data against the expected schema before updating the database
6. WHEN new schemes are added via API, THE Chatbot SHALL automatically incorporate them into the matching process
7. THE Chatbot SHALL track data freshness and display last update timestamp to users when requested
8. WHEN scheme eligibility criteria change via API updates, THE Chatbot SHALL reflect these changes in matching logic
9. THE Chatbot SHALL support manual data refresh triggered by administrators
10. THE Chatbot SHALL maintain backward compatibility with the existing JSON-based scheme database
