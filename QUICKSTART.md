# ⚡ NileFlow - Quick Start Guide (Hackathon)

**Team NileBots | 48-Hour Sprint Guide**

---

## 🎯 Day 1 Goals (Hours 1-24)

### Hours 1-4: Setup & Foundation
- [x] ✅ Project structure created
- [x] ✅ Backend scaffolding (FastAPI)
- [x] ✅ Frontend scaffolding (React + Vite)
- [x] ✅ Documentation framework
- [ ] ⏳ IBM watsonx Orchestrate account setup
- [ ] ⏳ Environment configuration

### Hours 5-12: Core Development
- [ ] Backend: Complete auth system
- [ ] Backend: Implement workflow API
- [ ] Backend: watsonx Orchestrate integration
- [ ] Frontend: Complete Dashboard UI
- [ ] Frontend: Chat interface working

### Hours 13-18: Integration Work
- [ ] Gmail API integration
- [ ] Google Sheets integration
- [ ] Basic workflow execution

### Hours 19-24: First Demo Ready
- [ ] End-to-end workflow working
- [ ] Basic UI polished
- [ ] Initial testing complete

---

## 🚀 Day 2 Goals (Hours 25-48)

### Hours 25-32: Feature Polish
- [ ] Complete all 3 major integrations
- [ ] Analytics dashboard functional
- [ ] Voice interface (if time permits)
- [ ] Error handling & logging

### Hours 33-40: Demo Preparation
- [ ] Video script written
- [ ] Demo data prepared
- [ ] Recording environment setup
- [ ] Practice runs (3-5 times)

### Hours 41-46: Final Sprint
- [ ] Record demo video
- [ ] Create presentation slides
- [ ] Polish documentation
- [ ] GitHub repository cleanup

### Hours 47-48: Submission
- [ ] Final testing
- [ ] Upload video
- [ ] Submit project
- [ ] Celebrate! 🎉

---

## 📋 Critical Path Items

### Must-Have (Essential for Demo)
1. ✅ Working FastAPI backend
2. ✅ React frontend with chat interface
3. ⏳ IBM watsonx Orchestrate connected
4. ⏳ One complete workflow (report generation)
5. ⏳ Gmail integration working
6. ⏳ Google Sheets integration working
7. ⏳ 3-minute demo video

### Nice-to-Have (Bonus Points)
- [ ] Voice interface
- [ ] Mobile-responsive design
- [ ] Analytics dashboard
- [ ] Multiple workflow examples
- [ ] Slack integration

### Can Skip (If Time Runs Out)
- Database persistence (use mock data)
- Full authentication system
- Complex error handling
- Unit tests
- Deployment to production

---

## 🎥 Demo Video Script (3 minutes)

### Intro (30 seconds)
```
"Hi, I'm [Name] from Team NileBots. We built NileFlow - 
an AI-powered operations orchestrator built on IBM watsonx 
Orchestrate that saves organizations 15-20 hours per employee 
every month."
```

### Problem (30 seconds)
```
"Organizations waste 30% of their time on repetitive tasks - 
manual emails, delayed approvals, and report generation. 
This costs businesses billions in lost productivity."
```

### Solution Demo (90 seconds)
```
"Watch how NileFlow solves this:

[Show Dashboard]
'This is our dashboard showing active workflows and time saved.'

[Open Chat]
'I'll ask our AI: Generate last week's attendance report and 
email it to the director.'

[Show AI Processing]
'Within 10 seconds, NileFlow:
- Fetches data from Google Sheets
- Generates a PDF report
- Sends it via Gmail
- Logs the action'

[Show Result]
'Done! A task that took 30 minutes now takes 10 seconds.'
```

### Impact (30 seconds)
```
"NileFlow is powered by IBM watsonx Orchestrate and has 
already saved our pilot users 156 hours. That's $3,000+ in 
value. Built in 48 hours, ready to scale to thousands of 
organizations worldwide.

Thank you!"
```

---

## 🔧 Environment Setup (30 minutes)

### IBM watsonx Orchestrate
1. Go to [IBM Cloud](https://cloud.ibm.com)
2. Create watsonx Orchestrate instance
3. Copy API key and Project ID
4. Add to backend/.env:
   ```bash
   IBM_CLOUD_API_KEY=your_key
   IBM_WATSONX_PROJECT_ID=your_project_id
   ```

### Google Workspace APIs
1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create new project: "NileFlow"
3. Enable APIs: Gmail, Sheets, Drive
4. Create OAuth credentials
5. Add to backend/.env:
   ```bash
   GOOGLE_CLIENT_ID=your_client_id
   GOOGLE_CLIENT_SECRET=your_secret
   ```

### Run the App
```bash
# Terminal 1: Backend
cd backend
source venv/bin/activate
uvicorn main:app --reload

# Terminal 2: Frontend
cd frontend
npm run dev
```

---

## 🐛 Common Issues & Fixes

### Backend won't start
```bash
# Fix: Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### Frontend errors
```bash
# Fix: Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

### IBM watsonx connection fails
- ✅ Check API key is correct
- ✅ Verify project ID
- ✅ Ensure watsonx Orchestrate service is active

### Google API errors
- ✅ OAuth credentials properly configured
- ✅ Redirect URI matches exactly
- ✅ APIs enabled in Google Cloud Console

---

## 📸 Recording Tips

### Setup
- Clean browser (no bookmarks visible)
- Close unnecessary tabs
- Maximize window
- Use Zoom screen recording
- Test audio before recording

### Best Practices
- Speak clearly and slowly
- Show real workflows, not slides
- Keep camera on for intro/outro
- Have 2-3 backup recordings
- Edit out mistakes

### Tools
- **Screen Recording:** OBS Studio (free)
- **Video Editing:** DaVinci Resolve (free)
- **Thumbnails:** Canva
- **Compression:** HandBrake

---

## 🎯 Submission Checklist

### Before Submitting
- [ ] All code pushed to GitHub
- [ ] README.md is complete
- [ ] .env.example provided (no secrets!)
- [ ] Documentation in /docs folder
- [ ] Video uploaded (YouTube/Vimeo)
- [ ] Slides prepared (PDF)
- [ ] Demo deployed (optional but impressive)

### Submission Form Fields
- [ ] Project title: "NileFlow - AI Operations Orchestrator"
- [ ] Short description (145 chars)
- [ ] Long description (1000+ words)
- [ ] Tags: IBM watsonx, AI Agents, Automation, Productivity
- [ ] Category: Business Automation
- [ ] GitHub repository URL
- [ ] Demo video URL
- [ ] Deployment URL (if available)
- [ ] Slide deck URL

---

## 💪 Team Division of Labor

### Developer 1
- Backend API development
- IBM watsonx integration
- Database setup
- API testing

### Developer 2
- Frontend UI development
- Chat interface
- Dashboard design
- User experience

### Both
- Demo script
- Video recording
- Presentation slides
- Documentation

---

## 🏆 Winning Strategy

### What Judges Look For
1. **Application of Technology** (30%)
   - Deep IBM watsonx integration
   - Proper use of Orchestrate features
   - Clean architecture

2. **Presentation** (25%)
   - Clear, compelling demo
   - Professional video
   - Strong storytelling

3. **Business Value** (25%)
   - Real problem solved
   - Measurable impact
   - Clear market need

4. **Originality** (20%)
   - Unique approach
   - Creative use of technology
   - Innovation factor

### How to Score High
- ✅ Show real IBM watsonx Orchestrate usage
- ✅ Demonstrate actual working features
- ✅ Present clear ROI metrics
- ✅ Professional documentation
- ✅ Confident presentation
- ✅ Deploy live demo (bonus!)

---

## 🎯 Final 6 Hours - Priorities

### Hour 43
- Final bug fixes
- Test all workflows
- Prepare demo data

### Hour 44
- Record demo video (3 attempts)
- Select best take

### Hour 45
- Edit video
- Add captions/annotations
- Export and upload

### Hour 46
- Create slide deck
- Write submission text
- Upload to YouTube

### Hour 47
- Final GitHub push
- Clean up documentation
- Submit to platform

### Hour 48
- Submit project
- Backup submission
- Team celebration! 🎉

---

## 🚨 Emergency Backup Plan

If something breaks in final hours:

### Plan A: Simple Demo
- Show UI screenshots
- Walk through code
- Explain architecture
- Demo with mock data

### Plan B: Video Only
- Pre-record successful demo
- Add voiceover explanation
- Show GitHub repository
- Focus on documentation

### Plan C: Presentation
- Strong slide deck
- Technical architecture diagram
- Code walkthrough
- Future vision

---

## 📞 Quick Links

- **Hackathon Platform:** lablab.ai
- **Discord:** Join for Q&A
- **IBM Docs:** [watsonx docs](https://dataplatform.cloud.ibm.com/docs)
- **Submission:** Upload before deadline!

---

## 🎉 You Got This!

**Remember:**
- Focus on working demo > perfect code
- Show, don't tell
- Clear value > complex features
- Confidence > perfection

**"From Manual to Magical!"** 🌊✨

Good luck, Team NileBots! 🚀
