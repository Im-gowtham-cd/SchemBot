# 🚀 Deployment Guide

Complete guide for deploying the Welfare Scheme Chatbot to production.

## 📋 Deployment Options

### Option 1: Local Deployment (Quickest)
**Best for**: Testing, demos, small-scale usage

```bash
# Install dependencies
pip install streamlit

# Run the app
streamlit run app.py
```

Access at: `http://localhost:8501`

---

### Option 2: Streamlit Cloud (Easiest)
**Best for**: Public demos, prototypes, hackathons

#### Steps:
1. Push code to GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Click "New app"
5. Select your repository and `app.py`
6. Click "Deploy"

**Pros**: Free, automatic HTTPS, easy updates
**Cons**: Limited resources, public by default

---

### Option 3: Heroku (Production-Ready)
**Best for**: Production deployment, custom domain

#### Prerequisites:
- Heroku account
- Heroku CLI installed

#### Files Needed:

**1. Create `Procfile`:**
```
web: sh setup.sh && streamlit run app.py
```

**2. Create `setup.sh`:**
```bash
mkdir -p ~/.streamlit/

echo "\
[general]\n\
email = \"your-email@domain.com\"\n\
" > ~/.streamlit/credentials.toml

echo "\
[server]\n\
headless = true\n\
enableCORS=false\n\
port = $PORT\n\
" > ~/.streamlit/config.toml
```

**3. Update `requirements.txt`:**
```
streamlit>=1.28.0
```

#### Deploy:
```bash
# Login to Heroku
heroku login

# Create app
heroku create welfare-scheme-chatbot

# Deploy
git push heroku main

# Open app
heroku open
```

**Pros**: Reliable, scalable, custom domain
**Cons**: Paid after free tier

---

### Option 4: AWS EC2 (Full Control)
**Best for**: Enterprise deployment, high traffic

#### Steps:

1. **Launch EC2 Instance**
   - Ubuntu 22.04 LTS
   - t2.medium or larger
   - Open port 8501

2. **SSH into instance**
```bash
ssh -i your-key.pem ubuntu@your-ec2-ip
```

3. **Install dependencies**
```bash
sudo apt update
sudo apt install python3-pip
pip3 install streamlit
```

4. **Upload code**
```bash
scp -i your-key.pem -r ./* ubuntu@your-ec2-ip:~/app/
```

5. **Run with systemd**

Create `/etc/systemd/system/welfare-bot.service`:
```ini
[Unit]
Description=Welfare Scheme Chatbot
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/app
ExecStart=/usr/local/bin/streamlit run app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable welfare-bot
sudo systemctl start welfare-bot
```

**Pros**: Full control, scalable, secure
**Cons**: Requires server management

---

### Option 5: Docker Container (Portable)
**Best for**: Consistent deployment across environments

#### Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

#### Build and run:
```bash
# Build image
docker build -t welfare-scheme-bot .

# Run container
docker run -p 8501:8501 welfare-scheme-bot
```

#### Deploy to Docker Hub:
```bash
docker tag welfare-scheme-bot yourusername/welfare-scheme-bot
docker push yourusername/welfare-scheme-bot
```

**Pros**: Portable, consistent, easy scaling
**Cons**: Requires Docker knowledge

---

### Option 6: WhatsApp Bot Integration
**Best for**: Maximum reach, mobile-first users

#### Using Twilio:

1. **Sign up for Twilio**
2. **Get WhatsApp sandbox**
3. **Create webhook endpoint**

**Create `whatsapp_bot.py`:**
```python
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from chatbot import WelfareSchemeBot

app = Flask(__name__)
bot = WelfareSchemeBot()

@app.route("/whatsapp", methods=['POST'])
def whatsapp_reply():
    incoming_msg = request.values.get('Body', '').strip()
    
    # Process with chatbot
    result = bot.process_input(incoming_msg)
    
    # Format response for WhatsApp
    response = MessagingResponse()
    msg = response.message()
    
    # Send profile summary
    profile_summary = bot.get_profile_summary(result['user_profile'])
    msg.body(profile_summary)
    
    # Send schemes (limit to 3 for WhatsApp)
    if result['schemes_count'] > 0:
        schemes_text = f"\n✅ Found {result['schemes_count']} schemes:\n\n"
        for idx, item in enumerate(result['eligible_schemes'][:3], 1):
            scheme = item['scheme']
            schemes_text += f"{idx}. {scheme['scheme_name']}\n"
            schemes_text += f"   {scheme['benefits']}\n\n"
        msg.body(schemes_text)
    
    return str(response)

if __name__ == "__main__":
    app.run(debug=True)
```

**Deploy webhook to Heroku/AWS and configure in Twilio**

**Pros**: Massive reach, no app install needed
**Cons**: Requires Twilio account, SMS costs

---

## 🔒 Security Considerations

### 1. Environment Variables
Store sensitive data in environment variables:
```python
import os
API_KEY = os.getenv('API_KEY')
```

### 2. HTTPS
Always use HTTPS in production:
- Streamlit Cloud: Automatic
- Heroku: Automatic
- AWS: Use Load Balancer with SSL certificate

### 3. Rate Limiting
Prevent abuse with rate limiting:
```python
from streamlit_extras.app_logo import add_logo
import streamlit as st

# Add rate limiting
if 'request_count' not in st.session_state:
    st.session_state.request_count = 0

if st.session_state.request_count > 100:
    st.error("Rate limit exceeded. Please try again later.")
    st.stop()
```

### 4. Input Validation
Sanitize user inputs:
```python
import re

def sanitize_input(text):
    # Remove special characters
    text = re.sub(r'[<>{}]', '', text)
    # Limit length
    text = text[:1000]
    return text
```

---

## 📊 Monitoring & Analytics

### 1. Usage Tracking
Add analytics to track usage:
```python
import json
from datetime import datetime

def log_interaction(user_input, schemes_found):
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'input': user_input,
        'schemes_count': schemes_found
    }
    
    with open('usage_log.json', 'a') as f:
        f.write(json.dumps(log_entry) + '\n')
```

### 2. Error Tracking
Use Sentry for error monitoring:
```bash
pip install sentry-sdk
```

```python
import sentry_sdk
sentry_sdk.init("your-dsn-here")
```

### 3. Performance Monitoring
Track response times:
```python
import time

start_time = time.time()
result = bot.process_input(user_input)
duration = time.time() - start_time

print(f"Processing took {duration:.2f} seconds")
```

---

## 🔄 Continuous Deployment

### GitHub Actions Workflow
Create `.github/workflows/deploy.yml`:
```yaml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    
    - name: Install dependencies
      run: pip install -r requirements.txt
    
    - name: Run tests
      run: python test_chatbot.py
    
    - name: Deploy to Heroku
      uses: akhileshns/heroku-deploy@v3.12.12
      with:
        heroku_api_key: ${{secrets.HEROKU_API_KEY}}
        heroku_app_name: "welfare-scheme-chatbot"
        heroku_email: "your-email@domain.com"
```

---

## 📱 Mobile App Deployment

### React Native Wrapper
Wrap the Streamlit app in a WebView:

```javascript
import React from 'react';
import { WebView } from 'react-native-webview';

export default function App() {
  return (
    <WebView 
      source={{ uri: 'https://your-app-url.streamlit.app' }}
      style={{ flex: 1 }}
    />
  );
}
```

---

## 🌍 Scaling Considerations

### 1. Database Migration
Move from JSON to database:
```python
# Use SQLite for small scale
import sqlite3

# Use PostgreSQL for production
import psycopg2
```

### 2. Caching
Add caching for better performance:
```python
import streamlit as st

@st.cache_data
def load_schemes():
    # Load schemes once
    return schemes
```

### 3. Load Balancing
Use multiple instances behind a load balancer:
- AWS: Application Load Balancer
- Heroku: Multiple dynos
- Docker: Kubernetes cluster

---

## ✅ Pre-Deployment Checklist

- [ ] All tests passing
- [ ] Environment variables configured
- [ ] HTTPS enabled
- [ ] Rate limiting implemented
- [ ] Error tracking setup
- [ ] Analytics configured
- [ ] Backup strategy in place
- [ ] Documentation updated
- [ ] Security audit completed
- [ ] Performance testing done

---

## 🆘 Troubleshooting

### Issue: Port already in use
```bash
# Find process using port 8501
lsof -i :8501

# Kill process
kill -9 <PID>
```

### Issue: Module not found
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Issue: Streamlit not starting
```bash
# Clear cache
streamlit cache clear

# Run with verbose logging
streamlit run app.py --logger.level=debug
```

---

## 📞 Support

For deployment issues:
1. Check logs: `heroku logs --tail` (Heroku)
2. Review documentation: [Streamlit Docs](https://docs.streamlit.io)
3. Community support: [Streamlit Forum](https://discuss.streamlit.io)

---

**Ready to deploy! Choose the option that best fits your needs.**
