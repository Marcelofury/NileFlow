#!/bin/bash

# NileFlow - Quick Setup Script for IBM watsonx
# This script helps you set up IBM watsonx Orchestrate quickly

echo "============================================================"
echo "🚀 NileFlow - IBM watsonx Quick Setup"
echo "============================================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Step 1: Check if backend directory exists
echo "📁 Step 1: Checking project structure..."
if [ ! -d "backend" ]; then
    echo -e "${RED}❌ backend directory not found!${NC}"
    echo "Please run this script from the NileFlow root directory"
    exit 1
fi
echo -e "${GREEN}✅ Project structure OK${NC}"
echo ""

# Step 2: Create .env file if it doesn't exist
echo "⚙️  Step 2: Setting up environment configuration..."
if [ ! -f "backend/.env" ]; then
    if [ -f "backend/.env.example" ]; then
        cp backend/.env.example backend/.env
        echo -e "${GREEN}✅ Created backend/.env from template${NC}"
    else
        echo -e "${RED}❌ backend/.env.example not found!${NC}"
        exit 1
    fi
else
    echo -e "${YELLOW}⚠️  backend/.env already exists (keeping existing)${NC}"
fi
echo ""

# Step 3: Check Python virtual environment
echo "🐍 Step 3: Checking Python environment..."
if [ ! -d "backend/venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv backend/venv
    echo -e "${GREEN}✅ Virtual environment created${NC}"
else
    echo -e "${GREEN}✅ Virtual environment exists${NC}"
fi
echo ""

# Step 4: Install backend dependencies
echo "📦 Step 4: Installing backend dependencies..."
source backend/venv/bin/activate
pip install --upgrade pip > /dev/null 2>&1
pip install -r backend/requirements.txt
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Backend dependencies installed${NC}"
else
    echo -e "${RED}❌ Failed to install dependencies${NC}"
    exit 1
fi
echo ""

# Step 5: Check if frontend dependencies are installed
echo "🎨 Step 5: Checking frontend dependencies..."
if [ ! -d "frontend/node_modules" ]; then
    echo "Installing frontend dependencies..."
    cd frontend
    npm install
    cd ..
    echo -e "${GREEN}✅ Frontend dependencies installed${NC}"
else
    echo -e "${GREEN}✅ Frontend dependencies exist${NC}"
fi
echo ""

# Step 6: Display next steps
echo "============================================================"
echo "🎉 Setup Complete!"
echo "============================================================"
echo ""
echo "⏭️  NEXT STEPS:"
echo ""
echo "1️⃣  Get your IBM watsonx credentials:"
echo "   📖 Follow the guide: WATSONX_SETUP.md"
echo ""
echo "   Quick links:"
echo "   - IBM Cloud account: https://cloud.ibm.com/registration"
echo "   - Get API key: https://cloud.ibm.com/iam/apikeys"
echo "   - watsonx projects: https://dataplatform.cloud.ibm.com/"
echo ""
echo "2️⃣  Update your backend/.env file with:"
echo "   - IBM_CLOUD_API_KEY"
echo "   - IBM_WATSONX_PROJECT_ID"
echo "   - IBM_ORCHESTRATE_API_KEY"
echo ""
echo "   Open it with:"
echo -e "   ${YELLOW}nano backend/.env${NC}"
echo ""
echo "3️⃣  Test your watsonx connection:"
echo -e "   ${YELLOW}python3 test_watsonx.py${NC}"
echo ""
echo "4️⃣  Start the backend:"
echo -e "   ${YELLOW}cd backend${NC}"
echo -e "   ${YELLOW}source venv/bin/activate${NC}"
echo -e "   ${YELLOW}uvicorn main:app --reload${NC}"
echo ""
echo "5️⃣  Start the frontend (in a new terminal):"
echo -e "   ${YELLOW}cd frontend${NC}"
echo -e "   ${YELLOW}npm run dev${NC}"
echo ""
echo "6️⃣  Access your app:"
echo "   - Frontend: http://localhost:3000"
echo "   - Backend API: http://localhost:8000"
echo "   - API Docs: http://localhost:8000/docs"
echo ""
echo "============================================================"
echo "📚 Documentation:"
echo "   - Full Setup: WATSONX_SETUP.md"
echo "   - Quick Start: QUICKSTART.md"
echo "   - Project Info: README.md"
echo "============================================================"
echo ""
echo "Team NileBots 🚀"
echo ""
