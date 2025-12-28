"""
Demo Script - Showcase the Welfare Scheme Chatbot
Run this to see example interactions
"""

from chatbot import WelfareSchemeBot
import time

def print_separator():
    print("\n" + "="*80 + "\n")

def print_header(text):
    print(f"\n{'='*80}")
    print(f"{text:^80}")
    print(f"{'='*80}\n")

def demo_interaction(bot, scenario_name, user_input):
    """Demonstrate a single interaction"""
    print_header(f"SCENARIO: {scenario_name}")
    
    print(f"USER INPUT:")
    print(f"  \"{user_input}\"\n")
    
    print("PROCESSING...")
    time.sleep(0.5)
    
    result = bot.process_input(user_input)
    
    print("\n📋 EXTRACTED PROFILE:")
    profile_summary = bot.get_profile_summary(result['user_profile'])
    print(profile_summary)
    
    print(f"\n✅ FOUND {result['schemes_count']} ELIGIBLE SCHEMES:\n")
    
    if result['schemes_count'] > 0:
        for idx, item in enumerate(result['eligible_schemes'][:3], 1):  # Show top 3
            scheme = item['scheme']
            print(f"{idx}. {scheme['scheme_name']}")
            print(f"   💰 Benefits: {scheme['benefits']}")
            print(f"   🌐 Website: {scheme['official_website']}")
            print()
    else:
        print("No specific schemes found. Please check government portals.")
    
    print_separator()
    input("Press Enter to continue to next scenario...")

def main():
    """Run the demo"""
    print_header("🏛️ WELFARE SCHEME ELIGIBILITY CHATBOT - DEMO")
    
    print("""
This demo showcases the chatbot's ability to:
1. Extract user information from natural language
2. Match users with eligible government schemes
3. Provide personalized recommendations

Let's see it in action!
    """)
    
    input("Press Enter to start the demo...")
    
    # Initialize chatbot
    bot = WelfareSchemeBot()
    
    # Demo scenarios
    scenarios = [
        {
            "name": "Farmer with Small Land Holding",
            "input": "I am a farmer with 2 hectares of land"
        },
        {
            "name": "Girl Child in School",
            "input": "I have a girl child studying in 10th standard"
        },
        {
            "name": "Low-Income Student from SC Category",
            "input": "I am a student studying in 12th standard from SC category with low income"
        },
        {
            "name": "Senior Citizen",
            "input": "I am 65 years old with low income"
        },
        {
            "name": "Woman Entrepreneur",
            "input": "I am a woman looking for business loan for my small shop"
        },
        {
            "name": "Complex Multi-Attribute Case",
            "input": "I am a farmer with 2 hectares of land. I have a girl child studying in 10th standard. My family income is low and I am 45 years old."
        }
    ]
    
    # Run each scenario
    for scenario in scenarios:
        demo_interaction(bot, scenario["name"], scenario["input"])
    
    # Final summary
    print_header("DEMO COMPLETE")
    
    print(f"""
📊 DEMO STATISTICS:
   - Scenarios Demonstrated: {len(scenarios)}
   - Total Schemes in Database: 18
   - Sectors Covered: Agriculture, Education, Health, Social Welfare, Financial
   - Target Users: Farmers, Students, Women, Senior Citizens, Low-Income Families

🎯 KEY FEATURES DEMONSTRATED:
   ✅ Natural language understanding
   ✅ Multi-attribute extraction (occupation, income, age, etc.)
   ✅ Intelligent scheme matching
   ✅ Personalized recommendations
   ✅ Transparent eligibility logic
   ✅ Helpful fallback guidance

🚀 NEXT STEPS:
   1. Run the web interface: streamlit run app.py
   2. Try the CLI version: python cli_app.py
   3. Run tests: python test_chatbot.py
   4. Read documentation: README.md

🌟 SOCIAL IMPACT:
   This chatbot helps Indian citizens discover government benefits they're
   eligible for, reducing confusion and ensuring welfare schemes reach the
   right people.

Thank you for watching the demo!
    """)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nDemo interrupted. Thank you!")
    except Exception as e:
        print(f"\n\nError during demo: {str(e)}")
        print("Please ensure all files are present and try again.")
