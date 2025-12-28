"""
Streamlit Web Interface for Welfare Scheme Chatbot
"""

import streamlit as st
from chatbot import WelfareSchemeBot
import json

# Page configuration
st.set_page_config(
    page_title="Welfare Scheme Eligibility Chatbot",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS with the colorful theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    :root {
        --bg: #00ED64;
        --fg: #000000;
        --bgw: #f5f5f5;
        --p: #c300ff;
        --pi: #ff00f7;
        --bpi: #ff00f728;
        --bp: #d000ff1f;
        --pin: #ffd900;
    }
    
    .stApp {
        background: linear-gradient(135deg, #c300ff 0%, #ff00f7 100%);
        font-family: 'Poppins', sans-serif;
    }
    
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: var(--pin);
        border: 5px solid var(--fg);
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 8px 8px 0px var(--fg);
    }
    
    .main-title {
        font-size: 3.5rem;
        font-weight: 800;
        color: var(--fg);
        margin: 0;
        text-shadow: 3px 3px 0px var(--p);
        letter-spacing: 2px;
    }
    
    .subtitle {
        font-size: 1.2rem;
        color: var(--fg);
        margin-top: 0.5rem;
        font-weight: 600;
    }
    
    .chat-container {
        background: white;
        border: 5px solid var(--fg);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 6px 6px 0px var(--fg);
    }
    
    .user-message {
        background: var(--pin);
        color: var(--fg);
        padding: 1rem 1.5rem;
        border-radius: 15px;
        border: 3px solid var(--fg);
        margin: 1rem 0;
        font-weight: 600;
        box-shadow: 4px 4px 0px var(--fg);
    }
    
    .bot-message {
        background: var(--bgw);
        color: var(--fg);
        padding: 1.5rem;
        border-radius: 15px;
        border: 3px solid var(--fg);
        margin: 1rem 0;
        box-shadow: 4px 4px 0px var(--p);
    }
    
    .scheme-card {
        background: white;
        border: 4px solid var(--fg);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 5px 5px 0px var(--pi);
        transition: transform 0.2s;
    }
    
    .scheme-card:hover {
        transform: translateY(-5px);
        box-shadow: 7px 7px 0px var(--pi);
    }
    
    .scheme-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: var(--p);
        margin-bottom: 0.5rem;
    }
    
    .scheme-detail {
        font-size: 1rem;
        color: var(--fg);
        margin: 0.5rem 0;
        line-height: 1.6;
    }
    
    .profile-box {
        background: var(--pin);
        border: 4px solid var(--fg);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 5px 5px 0px var(--fg);
    }
    
    .profile-item {
        font-size: 1.1rem;
        color: var(--fg);
        font-weight: 600;
        margin: 0.5rem 0;
    }
    
    .stButton>button {
        background: var(--pi);
        color: white;
        border: 4px solid var(--fg);
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-size: 1.2rem;
        font-weight: 700;
        box-shadow: 4px 4px 0px var(--fg);
        transition: all 0.2s;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 6px 6px 0px var(--fg);
    }
    
    .stButton>button:active {
        transform: translateY(2px);
        box-shadow: 0px 0px 0px var(--fg);
    }
    
    .stTextInput>div>div>input {
        border: 3px solid var(--fg);
        border-radius: 12px;
        padding: 1rem;
        font-size: 1.1rem;
        background: white;
    }
    
    .stTextArea>div>div>textarea {
        border: 3px solid var(--fg);
        border-radius: 12px;
        padding: 1rem;
        font-size: 1.1rem;
        background: white;
    }
    
    .example-box {
        background: var(--p);
        color: white;
        border: 3px solid var(--fg);
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: all 0.2s;
        font-weight: 600;
    }
    
    .example-box:hover {
        background: var(--pi);
        transform: translateX(5px);
    }
    
    .stats-box {
        background: var(--bg);
        border: 4px solid var(--fg);
        border-radius: 15px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 5px 5px 0px var(--fg);
    }
    
    .stats-number {
        font-size: 3rem;
        font-weight: 800;
        color: var(--fg);
    }
    
    .stats-label {
        font-size: 1.2rem;
        color: var(--fg);
        font-weight: 600;
    }
    
    .sidebar .sidebar-content {
        background: var(--p);
    }
    
    .info-badge {
        display: inline-block;
        background: var(--pi);
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        border: 2px solid var(--fg);
        font-weight: 600;
        margin: 0.2rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize chatbot
@st.cache_resource
def get_chatbot():
    return WelfareSchemeBot()

bot = get_chatbot()

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'user_profile' not in st.session_state:
    st.session_state.user_profile = None

# Header
st.markdown("""
<div class="main-header">
    <h1 class="main-title">🏛️ Welfare Scheme Finder</h1>
    <p class="subtitle">Discover Government Benefits You're Eligible For</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### 📊 About This Tool")
    st.markdown("""
    This AI-powered chatbot helps Indian citizens identify government welfare schemes they're eligible for.
    
    **How it works:**
    1. Describe your situation in plain language
    2. The bot extracts key details
    3. Get personalized scheme recommendations
    """)
    
    st.markdown("---")
    
    st.markdown("### 🎯 Target Users")
    st.markdown("""
    - 🌾 Farmers
    - 📚 Students
    - 👩 Women & Girl Children
    - 🏘️ Rural Citizens
    - 💰 Low-Income Families
    """)
    
    st.markdown("---")
    
    if st.button("🔄 Clear Chat"):
        st.session_state.messages = []
        st.session_state.user_profile = None
        st.rerun()
    
    st.markdown("---")
    st.markdown("### 📈 Statistics")
    
    # Load schemes count
    try:
        with open('schemes_database.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            schemes_count = len(data.get('schemes', []))
    except:
        schemes_count = 18
    
    st.markdown(f"""
    <div class="stats-box">
        <div class="stats-number">{schemes_count}</div>
        <div class="stats-label">Schemes Available</div>
    </div>
    """, unsafe_allow_html=True)

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 💬 Chat with the Bot")
    
    # Example prompts
    st.markdown("**Try these examples:**")
    examples = [
        "I am a farmer with 2 hectares of land",
        "I have a girl child studying in 10th standard",
        "My family income is low and I am a student",
        "I am a 65 year old senior citizen with low income",
        "I am a woman looking for business loan"
    ]
    
    example_cols = st.columns(1)
    for example in examples:
        if st.button(f"💡 {example}", key=example):
            st.session_state.user_input = example
    
    # Chat input
    user_input = st.text_area(
        "Describe your situation:",
        height=100,
        placeholder="Example: I am a farmer with 2 hectares of land. I have a girl child studying in 10th standard.",
        key="user_input_area"
    )
    
    if st.button("🔍 Find Schemes", type="primary"):
        if user_input:
            # Process input
            with st.spinner("Analyzing your profile..."):
                result = bot.process_input(user_input)
            
            # Store in session
            st.session_state.messages.append({
                'user': user_input,
                'bot': result['response'],
                'profile': result['user_profile'],
                'schemes': result['eligible_schemes']
            })
            st.session_state.user_profile = result['user_profile']
            
            st.rerun()
    
    # Display chat history
    if st.session_state.messages:
        st.markdown("---")
        st.markdown("### 📜 Conversation History")
        
        for idx, msg in enumerate(reversed(st.session_state.messages)):
            st.markdown(f"""
            <div class="user-message">
                <strong>You:</strong> {msg['user']}
            </div>
            """, unsafe_allow_html=True)
            
            # Display profile summary
            if msg['profile']:
                profile_summary = bot.get_profile_summary(msg['profile'])
                st.markdown(f"""
                <div class="profile-box">
                    <strong>📋 Extracted Profile:</strong><br>
                    {profile_summary.replace('\n', '<br>')}
                </div>
                """, unsafe_allow_html=True)
            
            # Display schemes
            if msg['schemes']:
                st.markdown(f"**Found {len(msg['schemes'])} eligible schemes:**")
                
                for i, item in enumerate(msg['schemes'][:5], 1):  # Show top 5
                    scheme = item['scheme']
                    st.markdown(f"""
                    <div class="scheme-card">
                        <div class="scheme-title">{i}. {scheme['scheme_name']}</div>
                        <div class="scheme-detail"><strong>🎯 Sector:</strong> {scheme['sector'].replace('_', ' ').title()}</div>
                        <div class="scheme-detail"><strong>💰 Benefits:</strong> {scheme['benefits']}</div>
                        <div class="scheme-detail"><strong>📝 How to Apply:</strong> {scheme['application_process']}</div>
                        <div class="scheme-detail"><strong>🌐 Website:</strong> <a href="{scheme['official_website']}" target="_blank">{scheme['official_website']}</a></div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="bot-message">
                    {msg['bot']}
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("---")

with col2:
    st.markdown("### 👤 Your Profile")
    
    if st.session_state.user_profile:
        profile = st.session_state.user_profile
        
        st.markdown('<div class="profile-box">', unsafe_allow_html=True)
        
        if profile.get('occupation'):
            st.markdown(f'<span class="info-badge">👔 {profile["occupation"].title()}</span>', unsafe_allow_html=True)
        
        if profile.get('gender'):
            st.markdown(f'<span class="info-badge">👤 {profile["gender"].title()}</span>', unsafe_allow_html=True)
        
        if profile.get('education_level'):
            st.markdown(f'<span class="info-badge">📚 {profile["education_level"]}</span>', unsafe_allow_html=True)
        
        if profile.get('land_holding'):
            st.markdown(f'<span class="info-badge">🌾 {profile["land_holding"]} ha</span>', unsafe_allow_html=True)
        
        if profile.get('annual_income'):
            income = profile['annual_income']
            if isinstance(income, str):
                st.markdown(f'<span class="info-badge">💰 {income.title()} Income</span>', unsafe_allow_html=True)
            else:
                st.markdown(f'<span class="info-badge">💰 ₹{income:,}</span>', unsafe_allow_html=True)
        
        if profile.get('age'):
            st.markdown(f'<span class="info-badge">🎂 {profile["age"]} years</span>', unsafe_allow_html=True)
        
        if profile.get('caste'):
            st.markdown(f'<span class="info-badge">📋 {profile["caste"].upper()}</span>', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("Your profile will appear here after you describe your situation.")
    
    st.markdown("---")
    
    st.markdown("### ℹ️ How to Use")
    st.markdown("""
    1. **Describe yourself** in plain English
    2. Include details like:
       - Your occupation
       - Family income
       - Education level
       - Land ownership (if farmer)
       - Age, gender, category
    3. Click **Find Schemes**
    4. Review your matches!
    """)
    
    st.markdown("---")
    
    st.markdown("### 🔗 Useful Links")
    st.markdown("""
    - [MyScheme Portal](https://www.myscheme.gov.in)
    - [India.gov.in](https://www.india.gov.in)
    - [PM-KISAN](https://pmkisan.gov.in)
    - [Scholarships Portal](https://scholarships.gov.in)
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem; color: white;">
    <p style="font-size: 1.1rem; font-weight: 600;">
        🌟 Empowering Citizens Through Technology 🌟
    </p>
    <p style="font-size: 0.9rem;">
        This is a prototype system. For official information, please visit government portals.
    </p>
</div>
""", unsafe_allow_html=True)
