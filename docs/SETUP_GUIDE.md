# 🚀 NileFlow - Complete Setup Guide

## 🎯 Quick Start (Hackathon)

### Prerequisites
- Python 3.10+
- Node.js 18+
- IBM Cloud account (free tier)
- IBM watsonx Orchestrate access

---

## 📦 Installation

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env

# Edit .env file with your credentials
nano .env  # or use your preferred editor
```

### 2. Environment Configuration

Update `.env` with your API keys:

```bash
# IBM watsonx
IBM_CLOUD_API_KEY=your_key_here
IBM_WATSONX_PROJECT_ID=your_project_id
IBM_ORCHESTRATE_API_KEY=your_orchestrate_key

# Google Workspace
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_secret

# Slack (optional)
SLACK_CLIENT_ID=your_slack_client_id
SLACK_CLIENT_SECRET=your_slack_secret
```

### 3. Start Backend Server

```bash
# Make sure you're in the backend directory with venv activated
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend will run at: `http://localhost:8000`
API docs at: `http://localhost:8000/docs`

### 4. Frontend Setup

Open a new terminal:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will run at: `http://localhost:3000`

---

## 🧪 Testing the Application

### Test Backend API

```bash
# Check health endpoint
curl http://localhost:8000/health

# Test workflows endpoint
curl http://localhost:8000/api/v1/workflows/

# Test integrations
curl http://localhost:8000/api/v1/integrations/available
```

### Test Frontend

1. Open `http://localhost:3000` in your browser
2. You should see the NileFlow dashboard
3. Navigate through different pages:
   - Dashboard
   - Workflows
   - AI Chat
   - Integrations
   - Analytics

---

## 🛠️ IBM watsonx Orchestrate Integration

### Getting Started with watsonx

1. **Create IBM Cloud Account**
   - Go to [IBM Cloud](https://cloud.ibm.com)
   - Sign up for free tier

2. **Access watsonx Orchestrate**
   - Navigate to watsonx Orchestrate
   - Create a new project
   - Copy your Project ID and API Key

3. **Configure Digital Skills**
   ```python
   # backend/agents/watsonx_agent.py
   from ibm_watson import AssistantV2
   
   assistant = AssistantV2(
       version='2021-11-27',
       authenticator=IAMAuthenticator(IBM_CLOUD_API_KEY)
   )
   ```

4. **Create Workflows**
   - Use the watsonx Orchestrate UI to create skills
   - Define connectors for Gmail, Sheets, etc.
   - Test skills individually

---

## 📊 Project Structure

```
NileFlow/
├── backend/
│   ├── main.py              # FastAPI app entry point
│   ├── requirements.txt     # Python dependencies
│   ├── .env.example         # Environment template
│   ├── core/
│   │   └── config.py        # App configuration
│   ├── api/
│   │   └── routes/
│   │       ├── auth.py      # Authentication
│   │       ├── workflows.py # Workflow management
│   │       ├── agents.py    # AI agent endpoints
│   │       ├── integrations.py # External services
│   │       └── analytics.py # Analytics & reporting
│   ├── agents/              # AI agent logic
│   └── integrations/        # Service connectors
├── frontend/
│   ├── package.json         # Node dependencies
│   ├── vite.config.ts       # Vite configuration
│   ├── tailwind.config.js   # Tailwind CSS config
│   └── src/
│       ├── main.tsx         # App entry point
│       ├── App.tsx          # Main app component
│       ├── components/
│       │   └── Layout.tsx   # App layout
│       └── pages/
│           ├── Dashboard.tsx
│           ├── Workflows.tsx
│           ├── Chat.tsx
│           ├── Integrations.tsx
│           ├── Analytics.tsx
│           └── Login.tsx
└── docs/
    ├── REQUIREMENTS_ANALYSIS.md
    └── SETUP_GUIDE.md
```

---

## 🔌 Adding Integrations

### Gmail Integration

```python
# backend/integrations/gmail_integration.py
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

def send_email(to, subject, body):
    service = build('gmail', 'v1', credentials=creds)
    message = create_message(to, subject, body)
    service.users().messages().send(
        userId='me',
        body=message
    ).execute()
```

### Google Sheets Integration

```python
# backend/integrations/sheets_integration.py
from googleapiclient.discovery import build

def read_sheet(sheet_id, range_name):
    service = build('sheets', 'v4', credentials=creds)
    result = service.spreadsheets().values().get(
        spreadsheetId=sheet_id,
        range=range_name
    ).execute()
    return result.get('values', [])
```

---

## 🎨 Customization

### Adding New Workflow Types

1. Define in `backend/api/routes/workflows.py`:
   ```python
   class WorkflowType(str, Enum):
       YOUR_NEW_TYPE = "your_new_type"
   ```

2. Create handler in `backend/agents/`:
   ```python
   # your_new_handler.py
   def handle_your_workflow(data):
       # Implementation
       pass
   ```

### Adding New UI Pages

1. Create page component:
   ```typescript
   // frontend/src/pages/YourPage.tsx
   export default function YourPage() {
       return <div>Your content</div>
   }
   ```

2. Add route in `App.tsx`:
   ```typescript
   <Route path="/your-page" element={<YourPage />} />
   ```

---

## 🚀 Deployment

### Deploy Backend to IBM Cloud

```bash
# Install IBM Cloud CLI
curl -fsSL https://clis.cloud.ibm.com/install/linux | sh

# Login
ibmcloud login

# Deploy using Code Engine
ibmcloud ce application create \
  --name nileflow-api \
  --image your-docker-image \
  --port 8000
```

### Deploy Frontend to Vercel

```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
cd frontend
vercel --prod
```

---

## 📝 Hackathon Submission Checklist

- [ ] Working backend API
- [ ] Working frontend dashboard
- [ ] At least 1 complete workflow demo
- [ ] Integration with IBM watsonx Orchestrate
- [ ] GitHub repository published
- [ ] Video demo recorded (3-5 minutes)
- [ ] Slide presentation prepared
- [ ] README.md completed
- [ ] Documentation updated

---

## 🎥 Demo Workflow Example

### "Generate Weekly Report" Demo

1. User opens Chat interface
2. Types: "Generate last week's attendance report and email to director"
3. AI agent:
   - Fetches data from Google Sheets
   - Generates PDF report
   - Sends via Gmail
   - Confirms completion

### Demo Script

```
SCENE 1: Dashboard
"Welcome to NileFlow - built by Team NileBots for the IBM watsonx Orchestrate Hackathon"

SCENE 2: Chat Interface
"Let's ask our AI agent to automate a common task..."
[Type command]
[Show AI processing]
[Show success confirmation]

SCENE 3: Show Result
"The report was generated and emailed in under 10 seconds"
"This would have taken 30 minutes manually"

SCENE 4: Analytics
"NileFlow has already saved our team 156 hours this month"
```

---

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check Python version
python --version  # Should be 3.10+

# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Check .env file exists
cat .env
```

### Frontend won't start
```bash
# Clear cache
rm -rf node_modules package-lock.json
npm install

# Check Node version
node --version  # Should be 18+
```

### watsonx connection fails
- Verify API key in `.env`
- Check IBM Cloud service status
- Ensure project ID is correct

---

## 💡 Tips for Success

1. **Start Simple**: Build one working workflow first
2. **Use Mock Data**: Don't wait for all integrations
3. **Focus on Demo**: Make it look and work great
4. **Record Early**: Do multiple video takes
5. **Test Everything**: Run through demo 3-4 times
6. **Document Well**: Clear README wins points

---

## 📞 Support

- **IBM watsonx Docs**: [watsonx.ai](https://dataplatform.cloud.ibm.com/docs)
- **Hackathon Discord**: Join for Q&A sessions
- **Team NileBots**: Internal coordination

---

## 🏆 Good Luck!

You're building something amazing. Remember:
- Keep it simple
- Make it work
- Show real value
- Present with confidence

**"From manual to magical — NileFlow lets AI handle the routine, so humans can focus on impact."**
