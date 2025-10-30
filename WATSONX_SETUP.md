# 🔌 IBM watsonx Orchestrate Connection Guide

## 📋 Prerequisites

Before connecting to IBM watsonx Orchestrate, you need:
- IBM Cloud account (free tier available)
- watsonx Orchestrate service instance
- API credentials

---

## 🚀 Step 1: Create IBM Cloud Account

### A. Sign Up
1. Go to [https://cloud.ibm.com/registration](https://cloud.ibm.com/registration)
2. Fill in your details:
   - Email address
   - Password
   - Country/Region
3. Verify your email
4. Complete account setup

### B. Upgrade to Pay-As-You-Go (Optional but Recommended)
1. Go to [https://cloud.ibm.com/account](https://cloud.ibm.com/account)
2. Click "Upgrade" to enable full features
3. Add payment method (you'll stay in free tier for most usage)

---

## 🤖 Step 2: Create watsonx Orchestrate Instance

### A. Access watsonx Orchestrate
1. Log in to [IBM Cloud Console](https://cloud.ibm.com)
2. Click **Catalog** in top navigation
3. Search for "**watsonx Orchestrate**"
4. Click on the service

### B. Create Service Instance
1. Select your region (e.g., **Dallas** or **Frankfurt**)
2. Choose pricing plan:
   - **Lite** (Free) - Good for testing
   - **Plus** - For production
3. Give it a name: `nileflow-orchestrate`
4. Click **Create**

### C. Get Service Credentials
1. After creation, click on your service instance
2. Go to **Service credentials** tab
3. Click **New credential**
4. Name it: `nileflow-credentials`
5. Click **Add**
6. Click **View credentials** and copy the JSON

---

## 🔑 Step 3: Get Your API Keys

### A. IBM Cloud API Key
1. Go to [https://cloud.ibm.com/iam/apikeys](https://cloud.ibm.com/iam/apikeys)
2. Click **Create an IBM Cloud API key**
3. Name: `nileflow-api-key`
4. Description: "NileFlow watsonx integration"
5. Click **Create**
6. **Copy and save** the API key immediately (you can't see it again!)

### B. watsonx Project ID
1. Go to [https://dataplatform.cloud.ibm.com/](https://dataplatform.cloud.ibm.com/)
2. Click **Projects** → **New project**
3. Choose **Create an empty project**
4. Name: `NileFlow`
5. Click **Create**
6. Once created, copy the **Project ID** from the URL or project settings

---

## ⚙️ Step 4: Configure Your Backend

### A. Update .env File

```bash
cd /home/top-g/Desktop/NileFlow/backend
nano .env  # or use your preferred editor
```

### B. Add These Credentials

```bash
# IBM Cloud
IBM_CLOUD_API_KEY=your_api_key_here
IBM_CLOUD_URL=https://us-south.ml.cloud.ibm.com

# watsonx.ai
IBM_WATSONX_PROJECT_ID=your_project_id_here

# watsonx Orchestrate
IBM_ORCHESTRATE_API_KEY=your_orchestrate_api_key_here
IBM_ORCHESTRATE_URL=https://api.watsonx.orchestrate.ibm.com

# Database (use default for now)
DATABASE_URL=postgresql://nileflow:nileflow123@localhost:5432/nileflow

# Security
SECRET_KEY=your-super-secret-key-change-this
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Google Workspace (optional for now)
GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=

# Slack (optional for now)
SLACK_CLIENT_ID=
SLACK_CLIENT_SECRET=

# Redis (optional for now)
REDIS_URL=redis://localhost:6379/0

# Environment
ENVIRONMENT=development
DEBUG=true
```

**Save the file** (Ctrl+X, then Y, then Enter in nano)

---

## 🧪 Step 5: Test the Connection

### A. Install Additional Dependencies

```bash
cd /home/top-g/Desktop/NileFlow/backend
source venv/bin/activate
pip install ibm-watson ibm-watsonx-ai ibm-cloud-sdk-core
```

### B. Create Test Script

```bash
cat > test_watsonx.py << 'EOF'
"""Test IBM watsonx connection"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Test imports
try:
    from integrations.watsonx_integration import watsonx_orchestrate, watsonx_ai
    print("✅ Imports successful!")
except Exception as e:
    print(f"❌ Import failed: {e}")
    exit(1)

# Test connection
print("\n🔌 Testing watsonx.ai connection...")
try:
    test_prompt = "Hello, this is a test."
    response = watsonx_ai.generate_text(test_prompt, max_tokens=50)
    print(f"✅ watsonx.ai connected! Response: {response[:100]}...")
except Exception as e:
    print(f"❌ watsonx.ai connection failed: {e}")

# Test intent analysis
print("\n🧠 Testing intent analysis...")
try:
    result = watsonx_ai.analyze_intent("Generate weekly report and email to director")
    print(f"✅ Intent analysis working! Intent: {result.get('intent')}")
except Exception as e:
    print(f"⚠️ Intent analysis issue: {e}")

print("\n✨ All tests completed!")
EOF
```

### C. Run the Test

```bash
python test_watsonx.py
```

**Expected Output:**
```
✅ Imports successful!
✅ WatsonxAIClient initialized successfully
✅ WatsonxOrchestrateClient initialized successfully

🔌 Testing watsonx.ai connection...
✅ Text generated successfully (127 chars)
✅ watsonx.ai connected! Response: Hello! This is a test response...

🧠 Testing intent analysis...
✅ Intent analyzed: report_generation
✅ Intent analysis working! Intent: report_generation

✨ All tests completed!
```

---

## 🔧 Step 6: Update Backend Routes to Use watsonx

The integration is already built into your backend! Here's what's connected:

### A. AI Agent Chat (already integrated)
```python
# backend/api/routes/agents.py uses watsonx
from integrations.watsonx_integration import watsonx_ai

# When user sends message, it analyzes intent
intent_result = watsonx_ai.analyze_intent(user_message)
```

### B. Workflow Execution (ready to use)
```python
# backend/api/routes/workflows.py can use watsonx Orchestrate
from integrations.watsonx_integration import watsonx_orchestrate

# Execute workflow through Orchestrate
result = watsonx_orchestrate.execute_workflow(workflow_id, input_data)
```

---

## 🎯 Step 7: Create Your First Skill in watsonx Orchestrate

### A. Access watsonx Orchestrate Builder
1. Go to [https://dataplatform.cloud.ibm.com/](https://dataplatform.cloud.ibm.com/)
2. Open your **NileFlow** project
3. Click **Add to project** → **watsonx Orchestrate**

### B. Create "Report Generator" Skill
1. Click **Create new skill**
2. Name: `generate_weekly_report`
3. Description: "Generates and emails weekly reports"
4. Add inputs:
   - `report_type` (string)
   - `recipient_email` (string)
   - `date_range` (string)
5. Add action steps:
   - Connect to Google Sheets
   - Process data
   - Generate PDF
   - Send via Gmail
6. Save and test

### C. Use the Skill from NileFlow

```python
# In your backend
from integrations.watsonx_integration import watsonx_orchestrate

result = watsonx_orchestrate.execute_skill(
    skill_name="generate_weekly_report",
    parameters={
        "report_type": "attendance",
        "recipient_email": "director@company.com",
        "date_range": "last_7_days"
    }
)
```

---

## 🚀 Step 8: Start Your Backend

```bash
cd /home/top-g/Desktop/NileFlow/backend
source venv/bin/activate
uvicorn main:app --reload
```

**Check:**
- Backend running at: http://localhost:8000
- API docs at: http://localhost:8000/docs
- Health check: http://localhost:8000/health

---

## 🎨 Step 9: Start Your Frontend

Open a **new terminal**:

```bash
cd /home/top-g/Desktop/NileFlow/frontend
npm run dev
```

**Access:**
- Frontend at: http://localhost:3000

---

## ✅ Verification Checklist

- [ ] IBM Cloud account created
- [ ] watsonx Orchestrate service instance created
- [ ] API keys obtained and saved
- [ ] Project ID copied
- [ ] `.env` file updated with credentials
- [ ] Additional packages installed (`ibm-watson`, `ibm-watsonx-ai`)
- [ ] Test script runs successfully
- [ ] Backend starts without errors
- [ ] Frontend loads properly
- [ ] Can access chat interface

---

## 🐛 Troubleshooting

### Issue: "Authentication failed"
**Solution:**
```bash
# Verify your API key
echo $IBM_CLOUD_API_KEY

# Try regenerating it at:
# https://cloud.ibm.com/iam/apikeys
```

### Issue: "Module not found: ibm_watson"
**Solution:**
```bash
source venv/bin/activate
pip install ibm-watson ibm-watsonx-ai ibm-cloud-sdk-core requests
```

### Issue: "Project ID not found"
**Solution:**
1. Go to https://dataplatform.cloud.ibm.com/
2. Click on your project
3. Look in URL: `...projects/<PROJECT_ID>/...`
4. Copy that ID to your `.env` file

### Issue: "Connection timeout"
**Solution:**
```bash
# Check your internet connection
ping cloud.ibm.com

# Verify region URL matches your instance region
# Dallas: https://us-south.ml.cloud.ibm.com
# Frankfurt: https://eu-de.ml.cloud.ibm.com
```

---

## 🎉 You're Connected!

Your NileFlow backend is now connected to IBM watsonx Orchestrate!

### What You Can Do Now:
1. ✅ Chat with AI-powered assistant
2. ✅ Create and execute workflows
3. ✅ Use natural language commands
4. ✅ Leverage Granite models for intelligence
5. ✅ Build custom skills in Orchestrate

### Next Steps:
1. Create demo workflow in watsonx Orchestrate UI
2. Test workflow execution via your API
3. Record demo video showing the integration
4. Submit to hackathon!

---

## 📚 Useful Links

- **IBM Cloud Console:** https://cloud.ibm.com
- **watsonx Platform:** https://dataplatform.cloud.ibm.com
- **API Documentation:** https://cloud.ibm.com/apidocs
- **watsonx Orchestrate Docs:** https://www.ibm.com/docs/en/watsonx/orchestrate
- **Support:** https://cloud.ibm.com/unifiedsupport/supportcenter

---

**Need help?** Check the hackathon Discord or IBM documentation!

**Team NileBots** 🚀
