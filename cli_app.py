"""
Command Line Interface for Welfare Scheme Chatbot
"""

from chatbot import WelfareSchemeBot
import sys

def print_banner():
    """Print welcome banner"""
    print("\n" + "="*70)
    print("🏛️  WELFARE SCHEME ELIGIBILITY CHATBOT  🏛️".center(70))
    print("="*70)
    print("\nHelping Indian citizens discover government benefits\n")
    print("Target Users: Farmers, Students, Women, Rural Citizens, Low-Income Families")
    print("="*70 + "\n")

def print_examples():
    """Print example inputs"""
    print("📝 Example inputs:")
    print("  • I am a farmer with 2 hectares of land")
    print("  • I have a girl child studying in 10th standard")
    print("  • My family income is low and I am a student")
    print("  • I am a 65 year old senior citizen with low income")
    print("  • I am a woman looking for business loan")
    print()

def main():
    """Main CLI application"""
    print_banner()
    
    # Initialize chatbot
    bot = WelfareSchemeBot()
    
    print("Type 'help' for examples, 'quit' to exit\n")
    
    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            # Handle commands
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Thank you for using Welfare Scheme Chatbot!")
                print("For more information, visit: https://www.myscheme.gov.in\n")
                break
            
            if user_input.lower() in ['help', 'examples']:
                print_examples()
                continue
            
            # Process input
            print("\n🔍 Analyzing your profile...\n")
            result = bot.process_input(user_input)
            
            # Display profile summary
            print("="*70)
            profile_summary = bot.get_profile_summary(result['user_profile'])
            print(profile_summary)
            
            # Display schemes
            print("="*70)
            if result['schemes_count'] > 0:
                print(f"\n✅ Found {result['schemes_count']} eligible schemes:\n")
                
                for idx, item in enumerate(result['eligible_schemes'], 1):
                    scheme = item['scheme']
                    print(f"{idx}. {scheme['scheme_name']}")
                    print(f"   Sector: {scheme['sector'].replace('_', ' ').title()}")
                    print(f"   Benefits: {scheme['benefits']}")
                    print(f"   How to Apply: {scheme['application_process']}")
                    print(f"   Website: {scheme['official_website']}")
                    print()
            else:
                print("\n❌ No specific schemes found for the given details.")
                print("\nPlease check the official government portals:")
                print("  • https://www.india.gov.in")
                print("  • https://www.myscheme.gov.in")
                print("\nYou can also visit your local government office for assistance.\n")
            
            print("="*70 + "\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 Thank you for using Welfare Scheme Chatbot!\n")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            print("Please try again with a different input.\n")

if __name__ == "__main__":
    main()
