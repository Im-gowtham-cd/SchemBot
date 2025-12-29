// Welfare Scheme Chatbot JavaScript

// Import the chatbot logic (we'll simulate this with embedded logic)
class WelfareSchemeBot {
    constructor() {
        this.schemes = [];
        this.loadSchemes();
    }

    async loadSchemes() {
        // Load schemes from JSON file
        try {
            const response = await fetch('schemes_database.json');
            const data = await response.json();
            this.schemes = data.schemes;
            this.displayAllSchemes();
        } catch (error) {
            console.error('Error loading schemes:', error);
            // Fallback to embedded schemes
            this.schemes = this.getFallbackSchemes();
            this.displayAllSchemes();
        }
    }

    getFallbackSchemes() {
        return [
            {
                "scheme_id": "pm_kisan",
                "scheme_name": "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
                "sector": "agriculture",
                "target_group": ["farmer"],
                "eligibility_rules": {
                    "occupation": ["farmer"],
                    "max_land": 2,
                    "caste": ["any"],
                    "gender": ["any"]
                },
                "benefits": "₹6,000 per year (₹2,000 in 3 installments) as income support",
                "application_process": "Apply through local agriculture office or online at pmkisan.gov.in",
                "official_website": "https://pmkisan.gov.in"
            },
            {
                "scheme_id": "sukanya_samriddhi",
                "scheme_name": "Sukanya Samriddhi Yojana",
                "sector": "education",
                "target_group": ["girl_child"],
                "eligibility_rules": {
                    "gender": ["female"],
                    "age_range": [0, 10],
                    "caste": ["any"]
                },
                "benefits": "High-interest savings account (7.6% p.a.) for girl child education and marriage",
                "application_process": "Open account at post office or authorized banks",
                "official_website": "https://www.indiapost.gov.in"
            },
            {
                "scheme_id": "national_scholarship",
                "scheme_name": "National Scholarship Scheme",
                "sector": "education",
                "target_group": ["student"],
                "eligibility_rules": {
                    "occupation": ["student"],
                    "education_level": ["10th", "12th", "graduate"],
                    "annual_income": 450000,
                    "caste": ["sc", "st", "obc"]
                },
                "benefits": "₹500-₹10,000 per month based on category and merit",
                "application_process": "Apply online at scholarships.gov.in",
                "official_website": "https://scholarships.gov.in"
            },
            {
                "scheme_id": "ayushman_bharat",
                "scheme_name": "Ayushman Bharat - PMJAY",
                "sector": "health",
                "target_group": ["low_income"],
                "eligibility_rules": {
                    "annual_income": 500000,
                    "caste": ["any"],
                    "gender": ["any"]
                },
                "benefits": "₹5 lakh health insurance coverage per family per year",
                "application_process": "Register through PMJAY portal or empaneled hospitals",
                "official_website": "https://pmjay.gov.in"
            }
        ];
    }

    extractProfile(userInput) {
        const text = userInput.toLowerCase();
        const profile = {};

        // Extract occupation
        if (text.includes('farmer') || text.includes('kisan') || text.includes('agriculture') || text.includes('farming')) {
            profile.occupation = 'farmer';
        } else if (text.includes('student') || text.includes('studying') || text.includes('school') || text.includes('college')) {
            profile.occupation = 'student';
        } else if (text.includes('business') || text.includes('entrepreneur') || text.includes('self-employed')) {
            profile.occupation = 'self_employed';
        }

        // Extract gender
        if (text.includes('girl') || text.includes('woman') || text.includes('women') || text.includes('female') || text.includes('daughter')) {
            profile.gender = 'female';
        } else if (text.includes('boy') || text.includes('man') || text.includes('men') || text.includes('male') || text.includes('son')) {
            profile.gender = 'male';
        }

        // Extract education level
        if (text.includes('10th') || text.includes('tenth') || text.includes('class 10')) {
            profile.education_level = '10th';
        } else if (text.includes('12th') || text.includes('twelfth') || text.includes('class 12')) {
            profile.education_level = '12th';
        } else if (text.includes('graduate') || text.includes('degree') || text.includes('bachelor')) {
            profile.education_level = 'graduate';
        }

        // Extract land holding
        const landMatch = text.match(/(\d+\.?\d*)\s*hectares?/);
        if (landMatch) {
            profile.land_holding = parseFloat(landMatch[1]);
        }

        // Extract income
        if (text.includes('low income') || text.includes('income is low') || text.includes('poor') || text.includes('needy')) {
            profile.annual_income = 'low';
        } else if (text.includes('medium income') || text.includes('middle class')) {
            profile.annual_income = 'medium';
        }

        // Extract age
        const ageMatch = text.match(/(\d+)\s*years?\s*old/) || text.match(/age\s*(\d+)/);
        if (ageMatch) {
            profile.age = parseInt(ageMatch[1]);
        }

        // Extract caste
        if (text.includes('sc') || text.includes('scheduled caste')) {
            profile.caste = 'sc';
        } else if (text.includes('st') || text.includes('scheduled tribe')) {
            profile.caste = 'st';
        } else if (text.includes('obc') || text.includes('other backward class')) {
            profile.caste = 'obc';
        }

        return profile;
    }

    findEligibleSchemes(profile) {
        const eligibleSchemes = [];

        for (const scheme of this.schemes) {
            if (this.isEligible(profile, scheme)) {
                eligibleSchemes.push({
                    scheme: scheme,
                    match_score: this.calculateMatchScore(profile, scheme)
                });
            }
        }

        // Sort by match score
        eligibleSchemes.sort((a, b) => b.match_score - a.match_score);
        return eligibleSchemes;
    }

    isEligible(profile, scheme) {
        const rules = scheme.eligibility_rules;

        // Check occupation
        if (rules.occupation && profile.occupation) {
            if (!rules.occupation.includes(profile.occupation)) {
                return false;
            }
        }

        // Check gender
        if (rules.gender && profile.gender) {
            if (!rules.gender.includes('any') && !rules.gender.includes(profile.gender)) {
                return false;
            }
        }

        // Check land holding
        if (rules.max_land && profile.land_holding) {
            if (profile.land_holding > rules.max_land) {
                return false;
            }
        }

        // Check income
        if (rules.annual_income && profile.annual_income) {
            let userIncome = profile.annual_income;
            if (typeof userIncome === 'string') {
                if (userIncome === 'low') userIncome = 300000;
                else if (userIncome === 'medium') userIncome = 800000;
                else if (userIncome === 'high') userIncome = 2000000;
            }
            if (userIncome > rules.annual_income) {
                return false;
            }
        }

        // Check age range
        if (rules.age_range && profile.age) {
            if (profile.age < rules.age_range[0] || profile.age > rules.age_range[1]) {
                return false;
            }
        }

        // Check education level
        if (rules.education_level && profile.education_level) {
            if (!rules.education_level.includes('any') && !rules.education_level.includes(profile.education_level)) {
                return false;
            }
        }

        // Check caste
        if (rules.caste && profile.caste) {
            if (!rules.caste.includes('any') && !rules.caste.includes(profile.caste)) {
                return false;
            }
        }

        return true;
    }

    calculateMatchScore(profile, scheme) {
        let score = 50; // Base score

        // Bonus for occupation match
        if (scheme.eligibility_rules.occupation && profile.occupation) {
            if (scheme.eligibility_rules.occupation.includes(profile.occupation)) {
                score += 30;
            }
        }

        // Bonus for target group match
        if (scheme.target_group) {
            if (profile.occupation && scheme.target_group.includes(profile.occupation)) {
                score += 20;
            }
            if (profile.gender === 'female' && scheme.target_group.includes('women')) {
                score += 15;
            }
        }

        return Math.min(score, 100);
    }

    processInput(userInput) {
        const profile = this.extractProfile(userInput);
        const eligibleSchemes = this.findEligibleSchemes(profile);
        
        return {
            user_profile: profile,
            eligible_schemes: eligibleSchemes,
            schemes_count: eligibleSchemes.length
        };
    }

    displayAllSchemes() {
        const schemesGrid = document.getElementById('schemes-grid');
        if (!schemesGrid) return;

        schemesGrid.innerHTML = '';

        this.schemes.forEach(scheme => {
            const schemeCard = document.createElement('div');
            schemeCard.className = 'scheme-card';
            schemeCard.innerHTML = `
                <div class="scheme-title">${scheme.scheme_name}</div>
                <div class="scheme-detail"><strong>Sector:</strong> ${scheme.sector.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase())}</div>
                <div class="scheme-detail"><strong>Benefits:</strong> ${scheme.benefits}</div>
                <div class="scheme-detail"><strong>How to Apply:</strong> ${scheme.application_process}</div>
                <div class="scheme-detail"><strong>Website:</strong> <a href="${scheme.official_website}" target="_blank">${scheme.official_website}</a></div>
            `;
            schemesGrid.appendChild(schemeCard);
        });
    }
}

// Initialize the chatbot
const bot = new WelfareSchemeBot();

// UI Functions
function showSection(sectionName) {
    // Hide all sections
    const sections = document.querySelectorAll('.content-section');
    sections.forEach(section => section.classList.remove('active'));

    // Show selected section
    const targetSection = document.getElementById(`${sectionName}-section`);
    if (targetSection) {
        targetSection.classList.add('active');
    }

    // Update navigation buttons
    const navButtons = document.querySelectorAll('.nav-btn');
    navButtons.forEach(btn => btn.classList.remove('active'));
    
    const activeBtn = Array.from(navButtons).find(btn => 
        btn.textContent.toLowerCase().includes(sectionName.toLowerCase())
    );
    if (activeBtn) {
        activeBtn.classList.add('active');
    }
}

function setInput(text) {
    const userInput = document.getElementById('user-input');
    userInput.value = text;
    userInput.focus();
}

function tryScenario(text) {
    showSection('chat');
    setInput(text);
    setTimeout(() => {
        sendMessage();
    }, 500);
}

function sendMessage() {
    const userInput = document.getElementById('user-input');
    const chatMessages = document.getElementById('chat-messages');
    const loading = document.getElementById('loading');
    const profileDisplay = document.getElementById('profile-display');
    
    const message = userInput.value.trim();
    if (!message) return;

    // Clear welcome message if it exists
    const welcomeMessage = chatMessages.querySelector('.welcome-message');
    if (welcomeMessage) {
        welcomeMessage.remove();
    }

    // Add user message
    const userMessageDiv = document.createElement('div');
    userMessageDiv.className = 'user-message';
    userMessageDiv.innerHTML = `<strong>You:</strong> ${message}`;
    chatMessages.appendChild(userMessageDiv);

    // Show loading
    loading.classList.remove('hidden');
    
    // Clear input
    userInput.value = '';

    // Process message (simulate delay)
    setTimeout(() => {
        const result = bot.processInput(message);
        
        // Hide loading
        loading.classList.add('hidden');

        // Display profile
        displayProfile(result.user_profile);

        // Display results
        displayResults(result);

        // Scroll to bottom
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }, 1500);
}

function displayProfile(profile) {
    const profileDisplay = document.getElementById('profile-display');
    const profileContent = document.getElementById('profile-content');
    
    if (Object.keys(profile).length === 0) {
        profileDisplay.classList.add('hidden');
        return;
    }

    let profileHTML = '';
    
    if (profile.occupation) {
        profileHTML += `<span class="profile-item">Occupation: ${profile.occupation.charAt(0).toUpperCase() + profile.occupation.slice(1)}</span>`;
    }
    
    if (profile.gender) {
        profileHTML += `<span class="profile-item">Gender: ${profile.gender.charAt(0).toUpperCase() + profile.gender.slice(1)}</span>`;
    }
    
    if (profile.education_level) {
        profileHTML += `<span class="profile-item">Education: ${profile.education_level}</span>`;
    }
    
    if (profile.land_holding) {
        profileHTML += `<span class="profile-item">Land: ${profile.land_holding} hectares</span>`;
    }
    
    if (profile.annual_income) {
        const income = typeof profile.annual_income === 'string' 
            ? profile.annual_income.charAt(0).toUpperCase() + profile.annual_income.slice(1) + ' Income'
            : `₹${profile.annual_income.toLocaleString()}`;
        profileHTML += `<span class="profile-item">Income: ${income}</span>`;
    }
    
    if (profile.age) {
        profileHTML += `<span class="profile-item">Age: ${profile.age} years</span>`;
    }
    
    if (profile.caste) {
        profileHTML += `<span class="profile-item">Category: ${profile.caste.toUpperCase()}</span>`;
    }

    profileContent.innerHTML = profileHTML;
    profileDisplay.classList.remove('hidden');
}

function displayResults(result) {
    const chatMessages = document.getElementById('chat-messages');
    
    if (result.schemes_count > 0) {
        const resultDiv = document.createElement('div');
        resultDiv.className = 'bot-message';
        resultDiv.innerHTML = `<strong>Found ${result.schemes_count} eligible schemes:</strong>`;
        chatMessages.appendChild(resultDiv);

        // Display top 5 schemes
        result.eligible_schemes.slice(0, 5).forEach((item, index) => {
            const scheme = item.scheme;
            const schemeDiv = document.createElement('div');
            schemeDiv.className = 'scheme-card';
            schemeDiv.innerHTML = `
                <div class="scheme-title">${index + 1}. ${scheme.scheme_name}</div>
                <div class="scheme-detail"><strong>Sector:</strong> ${scheme.sector.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase())}</div>
                <div class="scheme-detail"><strong>Benefits:</strong> ${scheme.benefits}</div>
                <div class="scheme-detail"><strong>How to Apply:</strong> ${scheme.application_process}</div>
                <div class="scheme-detail"><strong>Website:</strong> <a href="${scheme.official_website}" target="_blank">${scheme.official_website}</a></div>
            `;
            chatMessages.appendChild(schemeDiv);
        });
    } else {
        const noResultDiv = document.createElement('div');
        noResultDiv.className = 'bot-message';
        noResultDiv.innerHTML = `
            <strong>No specific schemes found for the given details.</strong><br><br>
            Please check the official government portals for more schemes:<br>
            • <a href="https://www.india.gov.in" target="_blank">India.gov.in</a><br>
            • <a href="https://www.myscheme.gov.in" target="_blank">MyScheme Portal</a><br><br>
            You can also visit your local government office for assistance.
        `;
        chatMessages.appendChild(noResultDiv);
    }
}

// Event listeners
document.addEventListener('DOMContentLoaded', function() {
    // Enter key to send message
    const userInput = document.getElementById('user-input');
    userInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });

    // Initialize with chat section
    showSection('chat');
});

// Auto-resize textarea
function autoResize(textarea) {
    textarea.style.height = 'auto';
    textarea.style.height = textarea.scrollHeight + 'px';
}

// Add auto-resize to textarea
document.addEventListener('DOMContentLoaded', function() {
    const textarea = document.getElementById('user-input');
    textarea.addEventListener('input', function() {
        autoResize(this);
    });
});