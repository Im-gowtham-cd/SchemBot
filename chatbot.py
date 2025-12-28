"""
Main Chatbot Module
Orchestrates NLP extraction and eligibility matching
"""

from nlp_extractor import NLPExtractor
from eligibility_matcher import EligibilityMatcher
from typing import Dict, Any

class WelfareSchemeBot:
    """Main chatbot class for welfare scheme eligibility"""
    
    def __init__(self):
        """Initialize the chatbot with NLP and matching components"""
        self.nlp_extractor = NLPExtractor()
        self.eligibility_matcher = EligibilityMatcher()
        self.conversation_history = []
    
    def process_input(self, user_input: str) -> Dict[str, Any]:
        """
        Process user input and return recommendations
        
        Args:
            user_input: User's natural language input
            
        Returns:
            Dictionary containing profile, schemes, and response
        """
        # Extract user profile from input
        user_profile = self.nlp_extractor.extract_profile(user_input)
        
        # Find eligible schemes
        eligible_schemes = self.eligibility_matcher.find_eligible_schemes(user_profile)
        
        # Format response
        response = self.eligibility_matcher.format_recommendations(eligible_schemes)
        
        # Store in conversation history
        self.conversation_history.append({
            'input': user_input,
            'profile': user_profile,
            'schemes_count': len(eligible_schemes),
            'response': response
        })
        
        return {
            'user_profile': user_profile,
            'eligible_schemes': eligible_schemes,
            'response': response,
            'schemes_count': len(eligible_schemes)
        }
    
    def get_profile_summary(self, user_profile: Dict[str, Any]) -> str:
        """
        Generate a summary of extracted user profile
        
        Args:
            user_profile: User profile dictionary
            
        Returns:
            Formatted profile summary
        """
        summary = "Understood! Here's what I gathered:\n\n"
        
        if user_profile.get('occupation'):
            summary += f"• Occupation: {user_profile['occupation'].title()}\n"
        
        if user_profile.get('gender'):
            summary += f"• Gender: {user_profile['gender'].title()}\n"
        
        if user_profile.get('education_level'):
            summary += f"• Education: {user_profile['education_level']}\n"
        
        if user_profile.get('land_holding'):
            summary += f"• Land: {user_profile['land_holding']} hectares\n"
        
        if user_profile.get('annual_income'):
            income = user_profile['annual_income']
            if isinstance(income, str):
                summary += f"• Income: {income.title()}\n"
            else:
                summary += f"• Income: ₹{income:,}\n"
        
        if user_profile.get('age'):
            summary += f"• Age: {user_profile['age']} years\n"
        
        if user_profile.get('caste'):
            summary += f"• Category: {user_profile['caste'].upper()}\n"
        
        # Check for missing important fields
        missing = self.nlp_extractor.get_missing_fields(user_profile)
        if missing:
            summary += f"\n(Some details like {', '.join(missing)} were not provided, but I'll search based on what you shared)\n"
        
        summary += "\n"
        return summary
    
    def get_clarification_questions(self, user_profile: Dict[str, Any]) -> str:
        """
        Generate clarification questions for missing information
        
        Args:
            user_profile: User profile dictionary
            
        Returns:
            Clarification questions string
        """
        missing = self.nlp_extractor.get_missing_fields(user_profile)
        
        if not missing:
            return ""
        
        questions = "To help you better, could you please provide:\n\n"
        
        if 'occupation' in missing:
            questions += "• Your occupation (farmer, student, worker, etc.)\n"
        
        if 'gender' in missing:
            questions += "• Gender information if relevant\n"
        
        if 'annual_income' in missing:
            questions += "• Your approximate annual family income\n"
        
        return questions
