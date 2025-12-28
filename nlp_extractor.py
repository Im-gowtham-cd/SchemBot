"""
Natural Language Processing Module
Extracts user profile information from natural language input
"""

import re
from typing import Dict, Any

class NLPExtractor:
    """Extracts key information from user input using keyword matching"""
    
    # Keyword mappings for different attributes
    OCCUPATION_KEYWORDS = {
        'farmer': ['farmer', 'kisan', 'agriculture', 'farming', 'cultivator', 'agricultural'],
        'student': ['student', 'studying', 'school', 'college', 'university', 'education'],
        'homemaker': ['homemaker', 'housewife', 'housewife', 'home maker'],
        'worker': ['worker', 'laborer', 'labour', 'employee', 'job'],
        'self_employed': ['self-employed', 'business', 'entrepreneur', 'trader', 'shopkeeper'],
        'unemployed': ['unemployed', 'jobless', 'no job']
    }
    
    GENDER_KEYWORDS = {
        'female': ['girl', 'woman', 'women', 'female', 'ladki', 'mahila', 'daughter'],
        'male': ['boy', 'man', 'men', 'male', 'son']
    }
    
    EDUCATION_KEYWORDS = {
        'primary': ['primary', 'class 5', 'class 6'],
        'secondary': ['secondary', 'middle school'],
        '10th': ['10th', 'tenth', 'class 10', 'ssc', 'matric'],
        '12th': ['12th', 'twelfth', 'class 12', 'hsc', 'intermediate'],
        'graduate': ['graduate', 'degree', 'bachelor', 'college', 'university'],
        'postgraduate': ['postgraduate', 'master', 'msc', 'mba']
    }
    
    SECTOR_KEYWORDS = {
        'agriculture': ['agriculture', 'farming', 'farm', 'crop', 'soil', 'kisan'],
        'education': ['education', 'school', 'college', 'student', 'studying'],
        'health': ['health', 'medical', 'hospital', 'disease'],
        'women': ['woman', 'women', 'girl', 'female', 'ladki', 'mahila'],
        'social': ['social', 'welfare', 'poor', 'low income', 'needy']
    }
    
    INCOME_KEYWORDS = {
        'low': ['low income', 'income is low', 'poor', 'needy', 'below poverty', 'bpl', 'low'],
        'medium': ['medium income', 'income is medium', 'middle class'],
        'high': ['high income', 'income is high', 'rich', 'wealthy']
    }
    
    CASTE_KEYWORDS = {
        'sc': ['sc', 'scheduled caste'],
        'st': ['st', 'scheduled tribe'],
        'obc': ['obc', 'other backward class'],
        'general': ['general', 'unreserved']
    }
    
    def __init__(self):
        """Initialize the NLP extractor"""
        pass
    
    def extract_profile(self, user_input: str) -> Dict[str, Any]:
        """
        Extract user profile from natural language input
        
        Args:
            user_input: User's natural language input
            
        Returns:
            Dictionary containing extracted user profile
        """
        # Convert to lowercase for matching
        text = user_input.lower()
        
        profile = {
            'occupation': self._extract_occupation(text),
            'gender': self._extract_gender(text),
            'education_level': self._extract_education(text),
            'land_holding': self._extract_land(text),
            'annual_income': self._extract_income(text),
            'sector': self._extract_sector(text),
            'age': self._extract_age(text),
            'caste': self._extract_caste(text),
            'raw_input': user_input
        }
        
        return profile
    
    def _extract_occupation(self, text: str) -> str:
        """Extract occupation from text"""
        for occupation, keywords in self.OCCUPATION_KEYWORDS.items():
            for keyword in keywords:
                if keyword in text:
                    return occupation
        return None
    
    def _extract_gender(self, text: str) -> str:
        """Extract gender from text"""
        for gender, keywords in self.GENDER_KEYWORDS.items():
            for keyword in keywords:
                if keyword in text:
                    return gender
        return None
    
    def _extract_education(self, text: str) -> str:
        """Extract education level from text"""
        for education, keywords in self.EDUCATION_KEYWORDS.items():
            for keyword in keywords:
                if keyword in text:
                    return education
        return None
    
    def _extract_land(self, text: str) -> float:
        """Extract land holding in hectares from text"""
        # Look for patterns like "2 hectares", "2 ha", "2 acres"
        patterns = [
            r'(\d+\.?\d*)\s*hectares?',
            r'(\d+\.?\d*)\s*ha\b',
            r'(\d+\.?\d*)\s*acres?'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                land = float(match.group(1))
                # Convert acres to hectares if needed (1 acre ≈ 0.4047 hectares)
                if 'acre' in pattern:
                    land = land * 0.4047
                return round(land, 2)
        
        return None
    
    def _extract_income(self, text: str) -> str:
        """Extract income level from text"""
        # First check for keyword-based income levels
        for income_level, keywords in self.INCOME_KEYWORDS.items():
            for keyword in keywords:
                if keyword in text:
                    return income_level
        
        # Try to extract numeric income (only if it looks like income context)
        income_pattern = r'(?:income|salary|earn).*?₹?\s*(\d+(?:,\d+)*)\s*(?:rupees?|rs|per year|annual|yearly)?'
        match = re.search(income_pattern, text, re.IGNORECASE)
        if match:
            income_str = match.group(1).replace(',', '')
            try:
                income_val = int(income_str)
                # Only return if it's a reasonable income value (> 10000)
                if income_val > 10000:
                    return income_val
            except ValueError:
                pass
        
        return None
    
    def _extract_sector(self, text: str) -> str:
        """Extract sector from text"""
        for sector, keywords in self.SECTOR_KEYWORDS.items():
            for keyword in keywords:
                if keyword in text:
                    return sector
        return None
    
    def _extract_age(self, text: str) -> int:
        """Extract age from text"""
        # Look for patterns like "25 years old", "age 25", "25 year old"
        patterns = [
            r'(\d+)\s*years?\s*old',
            r'age\s*(\d+)',
            r'(\d+)\s*year\s*old'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return int(match.group(1))
        
        return None
    
    def _extract_caste(self, text: str) -> str:
        """Extract caste category from text"""
        for caste, keywords in self.CASTE_KEYWORDS.items():
            for keyword in keywords:
                if keyword in text:
                    return caste
        return None
    
    def get_missing_fields(self, profile: Dict[str, Any]) -> list:
        """
        Identify missing or unclear fields in the profile
        
        Args:
            profile: User profile dictionary
            
        Returns:
            List of missing field names
        """
        important_fields = ['occupation', 'gender', 'annual_income']
        missing = []
        
        for field in important_fields:
            if profile.get(field) is None:
                missing.append(field)
        
        return missing
