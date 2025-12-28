"""
Eligibility Matching Engine
Matches user profile against scheme eligibility rules
"""

import json
from typing import Dict, List, Any

class EligibilityMatcher:
    """Matches user profiles with eligible government schemes"""
    
    def __init__(self, schemes_file: str = 'schemes_database.json'):
        """Initialize the matcher with schemes database"""
        self.schemes = self._load_schemes(schemes_file)
    
    def _load_schemes(self, schemes_file: str) -> List[Dict]:
        """Load schemes from JSON file"""
        try:
            with open(schemes_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('schemes', [])
        except FileNotFoundError:
            print(f"Error: {schemes_file} not found")
            return []
        except json.JSONDecodeError:
            print(f"Error: Invalid JSON in {schemes_file}")
            return []
    
    def find_eligible_schemes(self, user_profile: Dict[str, Any]) -> List[Dict]:
        """
        Find all schemes the user is eligible for
        
        Args:
            user_profile: User profile dictionary
            
        Returns:
            List of eligible schemes with match details
        """
        eligible_schemes = []
        
        for scheme in self.schemes:
            if self._is_eligible(user_profile, scheme):
                eligible_schemes.append({
                    'scheme': scheme,
                    'match_score': self._calculate_match_score(user_profile, scheme)
                })
        
        # Sort by match score (highest first)
        eligible_schemes.sort(key=lambda x: x['match_score'], reverse=True)
        
        return eligible_schemes
    
    def _is_eligible(self, user_profile: Dict[str, Any], scheme: Dict) -> bool:
        """
        Check if user is eligible for a specific scheme
        
        Args:
            user_profile: User profile dictionary
            scheme: Scheme dictionary
            
        Returns:
            True if eligible, False otherwise
        """
        rules = scheme.get('eligibility_rules', {})
        
        # Check occupation
        if 'occupation' in rules:
            required_occupations = rules['occupation']
            user_occupation = user_profile.get('occupation')
            if user_occupation and required_occupations and user_occupation not in required_occupations:
                return False
        
        # Check gender
        if 'gender' in rules:
            required_genders = rules['gender']
            user_gender = user_profile.get('gender')
            if user_gender and required_genders and 'any' not in required_genders:
                if user_gender not in required_genders:
                    return False
        
        # Check land holding
        if 'max_land' in rules:
            max_land = rules['max_land']
            user_land = user_profile.get('land_holding')
            if user_land is not None and user_land > max_land:
                return False
        
        if 'min_land' in rules:
            min_land = rules['min_land']
            user_land = user_profile.get('land_holding')
            if user_land is not None and user_land < min_land:
                return False
        
        # Check income
        if 'annual_income' in rules:
            max_income = rules['annual_income']
            user_income = user_profile.get('annual_income')
            
            # Handle income level keywords
            if isinstance(user_income, str):
                if user_income == 'low':
                    user_income = 300000  # Assume low income
                elif user_income == 'medium':
                    user_income = 800000
                elif user_income == 'high':
                    user_income = 2000000
            
            if user_income and user_income > max_income:
                return False
        
        # Check age range
        if 'age_range' in rules:
            age_range = rules['age_range']
            user_age = user_profile.get('age')
            if user_age is not None:
                if user_age < age_range[0] or user_age > age_range[1]:
                    return False
        
        # Check education level
        if 'education_level' in rules:
            required_education = rules['education_level']
            user_education = user_profile.get('education_level')
            if user_education and required_education and 'any' not in required_education:
                if user_education not in required_education:
                    return False
        
        # Check caste
        if 'caste' in rules:
            required_castes = rules['caste']
            user_caste = user_profile.get('caste')
            if user_caste and required_castes and 'any' not in required_castes:
                if user_caste not in required_castes:
                    return False
        
        return True
    
    def _calculate_match_score(self, user_profile: Dict[str, Any], scheme: Dict) -> float:
        """
        Calculate how well the user matches the scheme
        Higher score = better match
        
        Args:
            user_profile: User profile dictionary
            scheme: Scheme dictionary
            
        Returns:
            Match score (0-100)
        """
        score = 0
        total_criteria = 0
        
        rules = scheme.get('eligibility_rules', {})
        
        # Check each criterion
        criteria = ['occupation', 'gender', 'education_level', 'caste']
        
        for criterion in criteria:
            if criterion in rules and user_profile.get(criterion):
                total_criteria += 1
                required = rules[criterion]
                user_value = user_profile[criterion]
                
                if isinstance(required, list):
                    if 'any' in required or user_value in required:
                        score += 1
                else:
                    if required == 'any' or user_value == required:
                        score += 1
        
        # Bonus for specific targeting
        target_group = scheme.get('target_group', [])
        if user_profile.get('occupation') in target_group:
            score += 0.5
        if user_profile.get('gender') == 'female' and 'women' in target_group:
            score += 0.5
        
        # Calculate percentage
        if total_criteria > 0:
            return (score / total_criteria) * 100
        else:
            return 50  # Default score if no specific criteria
    
    def format_recommendations(self, eligible_schemes: List[Dict]) -> str:
        """
        Format eligible schemes into a readable response
        
        Args:
            eligible_schemes: List of eligible schemes
            
        Returns:
            Formatted string response
        """
        if not eligible_schemes:
            return (
                "No specific schemes found for the given details.\n\n"
                "Please check the official government portal for more schemes:\n"
                "- https://www.india.gov.in\n"
                "- https://www.myscheme.gov.in\n\n"
                "You can also visit your local government office for assistance."
            )
        
        response = "Based on the information provided, you may be eligible for:\n\n"
        
        for idx, item in enumerate(eligible_schemes, 1):
            scheme = item['scheme']
            response += f"{idx}. {scheme['scheme_name']}\n"
            response += f"   - Sector: {scheme['sector'].replace('_', ' ').title()}\n"
            response += f"   - Benefits: {scheme['benefits']}\n"
            response += f"   - How to apply: {scheme['application_process']}\n"
            response += f"   - Website: {scheme['official_website']}\n\n"
        
        response += "\nFor more details, please visit the official websites or contact your local government office."
        
        return response
