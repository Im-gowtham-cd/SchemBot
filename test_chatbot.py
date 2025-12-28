"""
Test Suite for Welfare Scheme Chatbot
"""

import unittest
from nlp_extractor import NLPExtractor
from eligibility_matcher import EligibilityMatcher
from chatbot import WelfareSchemeBot

class TestNLPExtractor(unittest.TestCase):
    """Test cases for NLP extraction"""
    
    def setUp(self):
        self.extractor = NLPExtractor()
    
    def test_farmer_extraction(self):
        """Test extraction of farmer profile"""
        text = "I am a farmer with 2 hectares of land"
        profile = self.extractor.extract_profile(text)
        
        self.assertEqual(profile['occupation'], 'farmer')
        self.assertEqual(profile['land_holding'], 2.0)
    
    def test_student_extraction(self):
        """Test extraction of student profile"""
        text = "I am a student studying in 10th standard"
        profile = self.extractor.extract_profile(text)
        
        self.assertEqual(profile['occupation'], 'student')
        self.assertEqual(profile['education_level'], '10th')
    
    def test_gender_extraction(self):
        """Test gender extraction"""
        text = "I have a girl child"
        profile = self.extractor.extract_profile(text)
        
        self.assertEqual(profile['gender'], 'female')
    
    def test_income_extraction(self):
        """Test income level extraction"""
        text = "My family has low income"
        profile = self.extractor.extract_profile(text)
        
        self.assertEqual(profile['annual_income'], 'low')
    
    def test_age_extraction(self):
        """Test age extraction"""
        text = "I am 65 years old"
        profile = self.extractor.extract_profile(text)
        
        self.assertEqual(profile['age'], 65)
    
    def test_caste_extraction(self):
        """Test caste category extraction"""
        text = "I belong to SC category"
        profile = self.extractor.extract_profile(text)
        
        self.assertEqual(profile['caste'], 'sc')
    
    def test_complex_extraction(self):
        """Test extraction from complex input"""
        text = "I am a farmer with 2 hectares of land. I have a girl child studying in 10th standard. My family income is low."
        profile = self.extractor.extract_profile(text)
        
        self.assertEqual(profile['occupation'], 'farmer')
        self.assertEqual(profile['land_holding'], 2.0)
        self.assertEqual(profile['gender'], 'female')
        self.assertEqual(profile['education_level'], '10th')
        self.assertEqual(profile['annual_income'], 'low')

class TestEligibilityMatcher(unittest.TestCase):
    """Test cases for eligibility matching"""
    
    def setUp(self):
        self.matcher = EligibilityMatcher()
    
    def test_farmer_eligibility(self):
        """Test farmer scheme matching"""
        profile = {
            'occupation': 'farmer',
            'land_holding': 2.0,
            'annual_income': 'low'
        }
        
        schemes = self.matcher.find_eligible_schemes(profile)
        
        # Should find PM-KISAN and other farmer schemes
        self.assertGreater(len(schemes), 0)
        
        # Check if PM-KISAN is in results
        scheme_names = [s['scheme']['scheme_name'] for s in schemes]
        self.assertTrue(any('PM-KISAN' in name for name in scheme_names))
    
    def test_student_eligibility(self):
        """Test student scheme matching"""
        profile = {
            'occupation': 'student',
            'education_level': '12th',
            'annual_income': 400000,
            'caste': 'sc'
        }
        
        schemes = self.matcher.find_eligible_schemes(profile)
        
        # Should find scholarship schemes
        self.assertGreater(len(schemes), 0)
    
    def test_girl_child_eligibility(self):
        """Test girl child scheme matching"""
        profile = {
            'gender': 'female',
            'education_level': '10th',
            'age': 15
        }
        
        schemes = self.matcher.find_eligible_schemes(profile)
        
        # Should find girl child education schemes
        self.assertGreater(len(schemes), 0)
    
    def test_senior_citizen_eligibility(self):
        """Test senior citizen scheme matching"""
        profile = {
            'age': 65,
            'annual_income': 250000
        }
        
        schemes = self.matcher.find_eligible_schemes(profile)
        
        # Should find old age pension
        self.assertGreater(len(schemes), 0)
    
    def test_no_match(self):
        """Test case with no matching schemes"""
        profile = {
            'occupation': 'unknown',
            'annual_income': 10000000  # Very high income
        }
        
        schemes = self.matcher.find_eligible_schemes(profile)
        
        # May or may not find schemes depending on criteria
        self.assertIsInstance(schemes, list)
    
    def test_land_limit(self):
        """Test land holding limits"""
        profile = {
            'occupation': 'farmer',
            'land_holding': 10.0  # More than PM-KISAN limit
        }
        
        schemes = self.matcher.find_eligible_schemes(profile)
        
        # PM-KISAN should not be in results (max 2 hectares)
        scheme_names = [s['scheme']['scheme_name'] for s in schemes]
        pm_kisan_found = any('PM-KISAN' in name for name in scheme_names)
        
        # PM-KISAN has max 2 hectares limit
        self.assertFalse(pm_kisan_found)

class TestChatbot(unittest.TestCase):
    """Test cases for main chatbot"""
    
    def setUp(self):
        self.bot = WelfareSchemeBot()
    
    def test_process_farmer_input(self):
        """Test processing farmer input"""
        result = self.bot.process_input("I am a farmer with 2 hectares of land")
        
        self.assertIn('user_profile', result)
        self.assertIn('eligible_schemes', result)
        self.assertIn('response', result)
        self.assertEqual(result['user_profile']['occupation'], 'farmer')
    
    def test_process_student_input(self):
        """Test processing student input"""
        result = self.bot.process_input("I am a student studying in 12th standard from SC category")
        
        self.assertEqual(result['user_profile']['occupation'], 'student')
        self.assertEqual(result['user_profile']['education_level'], '12th')
        self.assertEqual(result['user_profile']['caste'], 'sc')
    
    def test_profile_summary(self):
        """Test profile summary generation"""
        profile = {
            'occupation': 'farmer',
            'land_holding': 2.0,
            'gender': 'male',
            'annual_income': 'low'
        }
        
        summary = self.bot.get_profile_summary(profile)
        
        self.assertIn('Farmer', summary)
        self.assertIn('2.0 hectares', summary)
        self.assertIn('Male', summary)
    
    def test_conversation_history(self):
        """Test conversation history tracking"""
        self.bot.process_input("I am a farmer")
        self.bot.process_input("I am a student")
        
        self.assertEqual(len(self.bot.conversation_history), 2)
    
    def test_empty_input(self):
        """Test handling of empty input"""
        result = self.bot.process_input("")
        
        # Should still return valid structure
        self.assertIn('user_profile', result)
        self.assertIn('eligible_schemes', result)
    
    def test_complex_scenario(self):
        """Test complex real-world scenario"""
        input_text = """
        I am a farmer with 2 hectares of land. 
        I have a girl child studying in 10th standard. 
        My family income is low and I am 45 years old.
        """
        
        result = self.bot.process_input(input_text)
        
        # Should extract multiple attributes
        profile = result['user_profile']
        self.assertEqual(profile['occupation'], 'farmer')
        self.assertEqual(profile['land_holding'], 2.0)
        self.assertEqual(profile['gender'], 'female')
        self.assertEqual(profile['education_level'], '10th')
        self.assertEqual(profile['age'], 45)
        
        # Should find multiple schemes
        self.assertGreater(result['schemes_count'], 0)

class TestEdgeCases(unittest.TestCase):
    """Test edge cases and error handling"""
    
    def setUp(self):
        self.bot = WelfareSchemeBot()
    
    def test_multilingual_keywords(self):
        """Test Hindi/regional language keywords"""
        result = self.bot.process_input("I am a kisan with 2 hectares")
        
        # Should recognize 'kisan' as farmer
        self.assertEqual(result['user_profile']['occupation'], 'farmer')
    
    def test_acres_to_hectares(self):
        """Test conversion of acres to hectares"""
        extractor = NLPExtractor()
        profile = extractor.extract_profile("I have 5 acres of land")
        
        # 5 acres ≈ 2.02 hectares
        self.assertIsNotNone(profile['land_holding'])
        self.assertLess(profile['land_holding'], 3)
    
    def test_numeric_income(self):
        """Test numeric income extraction"""
        extractor = NLPExtractor()
        profile = extractor.extract_profile("My annual income is ₹400000")
        
        self.assertEqual(profile['annual_income'], 400000)
    
    def test_missing_data(self):
        """Test handling of missing data"""
        result = self.bot.process_input("I need help")
        
        # Should still process without errors
        self.assertIsNotNone(result['user_profile'])
        self.assertIsNotNone(result['response'])

def run_tests():
    """Run all tests"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestNLPExtractor))
    suite.addTests(loader.loadTestsFromTestCase(TestEligibilityMatcher))
    suite.addTests(loader.loadTestsFromTestCase(TestChatbot))
    suite.addTests(loader.loadTestsFromTestCase(TestEdgeCases))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Tests Run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("="*70)
    
    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_tests()
    exit(0 if success else 1)
