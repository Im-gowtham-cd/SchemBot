# Implementation Plan: Social Welfare Scheme Eligibility Chatbot

## Overview

This implementation plan breaks down the Social Welfare Scheme Eligibility Chatbot into discrete, incremental tasks. The approach follows a bottom-up strategy: building core components first (NLP Extractor, Scheme Database, Eligibility Matcher), then integrating them into the Chatbot interface, adding multilingual support, implementing real-time data integration with government APIs, and finally implementing comprehensive testing with property-based tests.

## Tasks

- [ ] 1. Set up project structure and dependencies
  - Create Python project with proper directory structure (src/, tests/, data/)
  - Set up requirements.txt with dependencies: spaCy, Flask, pytest, hypothesis
  - Initialize scheme database JSON file with sample schemes
  - Create configuration file for system settings
  - _Requirements: 10.1, 10.5_

- [ ] 2. Implement NLP Extractor core functionality
  - [ ] 2.1 Create NLPExtractor class with extract_attributes method
    - Implement keyword matching for occupations (farmer, student, teacher, worker)
    - Add regular expressions for numerical extraction (age, income, land size)
    - Implement education level detection (Class 10, 12, graduate)
    - Add gender detection from keywords
    - _Requirements: 1.1, 1.2, 1.3, 1.4_

  - [ ] 2.2 Write property test for occupation extraction
    - **Property 1: Attribute extraction completeness**
    - **Validates: Requirements 1.2**

  - [ ] 2.3 Write property test for numerical value extraction
    - **Property 2: Numerical value extraction**
    - **Validates: Requirements 1.3**

  - [ ] 2.4 Write property test for family information extraction
    - **Property 3: Family information extraction**
    - **Validates: Requirements 1.4**

  - [ ] 2.5 Write unit tests for NLP edge cases
    - Test empty input, very long input, special characters
    - Test various numerical formats and education level variations
    - _Requirements: 1.1, 1.2, 1.3, 1.4_

- [ ] 3. Implement Scheme Database component
  - [ ] 3.1 Create SchemeDatabase class with JSON storage
    - Implement load_schemes method to read from JSON file
    - Implement get_all_schemes method
    - Implement get_scheme_by_id method
    - Implement get_schemes_by_sector method
    - Add validation for required fields
    - _Requirements: 2.1, 2.2, 2.3, 2.4_

  - [ ] 3.2 Write property test for scheme data validation
    - **Property 5: Scheme data structure validation**
    - **Validates: Requirements 2.1, 2.4**

  - [ ] 3.3 Write property test for eligibility criteria support
    - **Property 6: Eligibility criteria type support**
    - **Validates: Requirements 2.2**

  - [ ] 3.4 Write property test for sector organization
    - **Property 7: Sector organization**
    - **Validates: Requirements 2.3**

  - [ ] 3.5 Write unit tests for database operations
    - Test loading valid and malformed JSON
    - Test scheme retrieval by ID and sector
    - _Requirements: 2.1, 2.2, 2.3_

- [ ] 4. Populate scheme database with sample data
  - Add at least 18 diverse government schemes from the existing schemes_database.json
  - Include PM-KISAN, Ayushman Bharat, Sukanya Samriddhi, scholarships, pension schemes
  - Cover agriculture, education, health, social welfare, financial inclusion sectors
  - Ensure each scheme has complete eligibility criteria and application links
  - Use real benefit amounts and official government websites
  - _Requirements: 2.5_

- [ ] 5. Implement Eligibility Matcher component
  - [ ] 5.1 Create EligibilityMatcher class with matching logic
    - Implement check_eligibility method for criteria validation
    - Implement calculate_match_score method with scoring algorithm
    - Implement match_schemes method with ranking
    - Add support for range-based criteria (income, age, land)
    - Filter schemes with score > 0.3 and return top 5
    - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5_

  - [ ] 5.2 Write property test for mandatory criteria enforcement
    - **Property 8: Mandatory criteria enforcement**
    - **Validates: Requirements 3.2**

  - [ ] 5.3 Write property test for match score ranking
    - **Property 9: Match score ranking**
    - **Validates: Requirements 3.3**

  - [ ] 5.4 Write property test for range-based criteria
    - **Property 10: Range-based criteria validation**
    - **Validates: Requirements 3.5**

  - [ ] 5.5 Write property test for partial match fallback
    - **Property 11: Partial match fallback**
    - **Validates: Requirements 3.4**

  - [ ] 5.6 Write property test for complete scheme evaluation
    - **Property 12: Complete scheme evaluation**
    - **Validates: Requirements 3.1**

  - [ ] 5.7 Write unit tests for eligibility matching
    - Test exact matches, partial matches, no matches
    - Test range boundaries (income at max, age at min/max)
    - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5_

- [ ] 6. Checkpoint - Ensure core components work together
  - Verify NLP Extractor extracts attributes correctly
  - Verify Scheme Database loads and retrieves schemes
  - Verify Eligibility Matcher ranks schemes properly
  - Run all tests and ensure they pass
  - Ask the user if questions arise

- [ ] 7. Implement Chatbot interface and conversation flow
  - [ ] 7.1 Create Chatbot class with component integration
    - Initialize with NLPExtractor, EligibilityMatcher, SchemeDatabase
    - Implement process_query method for end-to-end flow
    - Implement format_response method for scheme presentation
    - Implement generate_clarifying_question for incomplete profiles
    - Add conversation state management (INITIAL, GATHERING_INFO, etc.)
    - _Requirements: 4.1, 4.2, 4.3, 4.4, 6.1, 6.2, 6.3, 6.4, 6.5_

  - [ ] 7.2 Write property test for response content completeness
    - **Property 13: Response content completeness**
    - **Validates: Requirements 4.1, 4.2**

  - [ ] 7.3 Write property test for response size limiting
    - **Property 14: Response size limiting**
    - **Validates: Requirements 4.4**

  - [ ] 7.4 Write property test for scheme detail completeness
    - **Property 15: Scheme detail completeness**
    - **Validates: Requirements 7.2, 7.4**

  - [ ] 7.5 Write property test for incomplete profile handling
    - **Property 16: Incomplete profile handling**
    - **Validates: Requirements 1.5, 6.1**

  - [ ] 7.6 Write property test for single question generation
    - **Property 17: Single question generation**
    - **Validates: Requirements 6.2**

  - [ ] 7.7 Write property test for context persistence
    - **Property 18: Context persistence**
    - **Validates: Requirements 6.3**

  - [ ] 7.8 Write property test for profile update re-matching
    - **Property 19: Profile update triggers re-matching**
    - **Validates: Requirements 6.4**

  - [ ] 7.9 Write property test for scheme lookup by name
    - **Property 20: Scheme lookup by name**
    - **Validates: Requirements 7.1**

  - [ ] 7.10 Write unit tests for chatbot integration
    - Test end-to-end flow: query → extraction → matching → response
    - Test conversation state transitions
    - Test clarifying question generation
    - _Requirements: 4.1, 4.2, 4.3, 4.4, 6.1, 6.2, 6.3_

- [ ] 8. Implement multilingual support for Kannada
  - [ ] 8.1 Create Kannada keyword dictionary and translation function
    - Add common Kannada terms (kisan, vidyarthi, mahila, balika, etc.)
    - Implement translate_keywords function for pre-processing
    - Integrate translation into NLP Extractor pipeline
    - _Requirements: 5.1, 5.2, 5.3, 5.5_

  - [ ] 8.2 Write property test for multilingual keyword recognition
    - **Property 4: Multilingual keyword recognition**
    - **Validates: Requirements 5.3**

  - [ ] 8.3 Write unit tests for multilingual support
    - Test Kannada keyword translation: "kisan" → "farmer"
    - Test mixed language queries (code-switching)
    - Test unsupported language handling
    - _Requirements: 5.1, 5.2, 5.3, 5.5_

- [ ] 9. Implement privacy and security features
  - [ ] 9.1 Add session management with data cleanup
    - Implement session context storage
    - Implement session end cleanup to clear user data
    - Add anonymization for logging
    - _Requirements: 8.1, 8.2, 8.4_

  - [ ] 9.2 Write property test for session data cleanup
    - **Property 21: Session data cleanup**
    - **Validates: Requirements 8.1, 8.2**

  - [ ] 9.3 Write property test for log anonymization
    - **Property 22: Log anonymization**
    - **Validates: Requirements 8.4**

  - [ ] 9.4 Write unit tests for privacy features
    - Test session cleanup removes all user data
    - Test logs don't contain PII
    - _Requirements: 8.1, 8.2, 8.4_

- [ ] 10. Implement error handling and robustness
  - [ ] 10.1 Add comprehensive error handling
    - Handle unparseable input with helpful messages
    - Handle database errors with retry logic
    - Handle no matches found with fallback suggestions
    - Implement fuzzy matching for typos in occupation/scheme names
    - Add graceful error handling for unexpected errors
    - _Requirements: 9.1, 9.2, 9.3, 9.4, 9.5_

  - [ ] 10.2 Write property test for unparseable input handling
    - **Property 23: Unparseable input handling**
    - **Validates: Requirements 9.1**

  - [ ] 10.3 Write property test for extraction failure fallback
    - **Property 24: Extraction failure fallback**
    - **Validates: Requirements 9.3**

  - [ ] 10.4 Write property test for fuzzy matching
    - **Property 25: Fuzzy matching for typos**
    - **Validates: Requirements 9.4**

  - [ ] 10.5 Write property test for graceful error handling
    - **Property 26: Graceful error handling**
    - **Validates: Requirements 9.5**

  - [ ] 10.6 Write unit tests for error handling
    - Test various error conditions and recovery mechanisms
    - Test error messages are user-friendly
    - _Requirements: 9.1, 9.2, 9.3, 9.4, 9.5_

- [ ] 11. Checkpoint - Ensure all core functionality is complete
  - Run full test suite (unit tests and property tests)
  - Verify all 26 properties pass with 100+ iterations
  - Test end-to-end scenarios manually
  - Ask the user if questions arise

- [ ] 12. Create CLI interface for testing
  - [ ] 12.1 Implement command-line interface
    - Create CLI script that accepts user queries
    - Display formatted responses in terminal
    - Support multi-turn conversations
    - Add commands for viewing scheme details
    - _Requirements: 10.5_

  - [ ] 12.2 Write integration tests for CLI
    - Test CLI accepts input and produces output
    - Test multi-turn conversation flow
    - _Requirements: 10.5_

- [ ] 13. Create web interface with Flask
  - [ ] 13.1 Implement Flask web application
    - Create Flask app with routes for chat interface
    - Implement REST API endpoints for queries
    - Create HTML/CSS/JavaScript frontend for chat UI
    - Add session management for web users
    - Make interface mobile-responsive
    - _Requirements: 10.1, 10.4_

  - [ ] 13.2 Write integration tests for web interface
    - Test API endpoints return correct responses
    - Test session management works correctly
    - _Requirements: 10.1_

- [ ] 14. Final testing and refinement
  - [ ] 14.1 Run comprehensive test suite
    - Execute all unit tests and verify > 85% line coverage
    - Execute all property tests with 100+ iterations each
    - Execute integration tests for CLI and web interfaces
    - _Requirements: All_

  - [ ] 14.2 Manual testing with realistic scenarios
    - Test with farmer queries (PM-KISAN, Kisan Credit Card)
    - Test with student queries (scholarships, education schemes)
    - Test with mixed language queries (English + Kannada)
    - Test error scenarios (typos, incomplete info, no matches)
    - _Requirements: All_

  - [ ] 14.3 Performance testing
    - Verify response time < 500ms for typical queries
    - Test with large scheme database (100+ schemes)
    - _Requirements: All_

- [ ] 15. Documentation and deployment preparation
  - Create README with setup instructions and usage examples
  - Document API endpoints and CLI commands
  - Add inline code documentation and docstrings
  - Create deployment guide for Flask app
  - _Requirements: 10.1, 10.2, 10.5_

## Notes

- All tasks are required for comprehensive implementation
- Each task references specific requirements for traceability
- Checkpoints ensure incremental validation at key milestones
- Property tests validate universal correctness properties across many inputs (now includes 30 properties)
- Unit tests validate specific examples, edge cases, and error conditions
- Both testing approaches are complementary and provide comprehensive coverage
- The implementation follows a bottom-up approach: core components → integration → interfaces → real-time data
- Multilingual support starts with Kannada keywords and can be extended later
- Privacy and security features ensure user data is handled responsibly
- Error handling makes the system robust and user-friendly
- Real-time data integration ensures users always get current scheme information
- API integration includes fallback mechanisms for reliability
- The system maintains backward compatibility with existing JSON database


- [ ] 16. Implement real-time data integration with government APIs
  - [ ] 16.1 Create APIClient class for government API integration
    - Implement fetch_schemes_from_myscheme method with authentication
    - Implement fetch_schemes_from_datagovin method
    - Add HTTP request handling with timeout and retry logic
    - Implement exponential backoff for failed requests
    - Add API response transformation to internal schema
    - _Requirements: 11.1, 11.4_

  - [ ] 16.2 Implement data validation for API responses
    - Create schema validator for API responses
    - Validate required fields (scheme_id, name, sector, eligibility, benefits)
    - Validate data types and formats
    - Implement data sanitization to prevent injection attacks
    - _Requirements: 11.5_

  - [ ] 16.3 Implement caching layer for API data
    - Create in-memory cache with TTL (5 minutes)
    - Implement persistent cache using SQLite or enhanced JSON
    - Add cache invalidation logic (time-based and event-based)
    - Implement fallback to cached data on API failure
    - _Requirements: 11.2, 11.4, 11.10_

  - [ ] 16.4 Implement automatic data refresh mechanism
    - Create background task for scheduled refresh (default: 24 hours)
    - Implement incremental update logic (only fetch changed schemes)
    - Add atomic database updates to prevent partial state
    - Track data freshness with timestamps
    - _Requirements: 11.3, 11.7_

  - [ ] 16.5 Implement manual refresh functionality
    - Add admin endpoint for manual data refresh
    - Create CLI command for data synchronization
    - Implement progress tracking and status reporting
    - Add refresh history logging
    - _Requirements: 11.9_

  - [ ] 16.6 Implement data freshness tracking and reporting
    - Track last_updated timestamp for each scheme
    - Store data source metadata (API vs cached)
    - Display data freshness to users on request
    - Alert users when data is stale (> 7 days)
    - _Requirements: 11.7_

  - [ ] 16.7 Ensure backward compatibility with JSON database
    - Support both API-fetched and JSON-based schemes
    - Merge API data with local JSON schemes
    - Maintain existing JSON format for fallback
    - Test system works with API disabled
    - _Requirements: 11.10_

  - [ ] 16.8 Write property test for API data validation
    - **Property 27: API data validation**
    - **Validates: Requirements 11.5**

  - [ ] 16.9 Write property test for fallback mechanism
    - **Property 28: Fallback mechanism**
    - **Validates: Requirements 11.4**

  - [ ] 16.10 Write property test for data freshness tracking
    - **Property 29: Data freshness tracking**
    - **Validates: Requirements 11.7**

  - [ ] 16.11 Write property test for backward compatibility
    - **Property 30: Backward compatibility**
    - **Validates: Requirements 11.10**

  - [ ] 16.12 Write unit tests for API integration
    - Test API client with mock responses
    - Test retry logic and exponential backoff
    - Test cache hit/miss scenarios
    - Test fallback to cached data on API failure
    - Test data validation with invalid API responses
    - _Requirements: 11.1, 11.2, 11.3, 11.4, 11.5_

  - [ ] 16.13 Write integration tests for real-time data
    - Test end-to-end API fetch and database update
    - Test automatic refresh scheduling
    - Test manual refresh via admin endpoint
    - Test system behavior with API unavailable
    - _Requirements: 11.1, 11.3, 11.4, 11.9_

- [ ] 17. Configure API credentials and settings
  - Create configuration file for API settings
  - Set up environment variables for API keys
  - Configure refresh intervals and cache TTL
  - Add API rate limiting configuration
  - Document API setup process for deployment
  - _Requirements: 11.1, 11.3_

- [ ] 18. Checkpoint - Verify real-time data integration
  - Test API client fetches data from myScheme API
  - Verify automatic refresh works on schedule
  - Test fallback to cached data when API fails
  - Verify data freshness tracking displays correctly
  - Run all real-time data property tests
  - Ask the user if questions arise

- [ ] 19. Update documentation for real-time data features
  - Document API integration setup and configuration
  - Add troubleshooting guide for API failures
  - Document cache management and refresh procedures
  - Add examples of manual refresh commands
  - Update README with real-time data capabilities
  - _Requirements: 11.1, 11.3, 11.9_
