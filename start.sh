#!/bin/bash

# NileFlow - Quick Start (After Getting IBM Credentials)

echo "============================================================"
echo "🚀 NileFlow - Starting Your Application"
echo "============================================================"
echo ""

# Check if .env file has been configured
if grep -q "your_ibm_cloud_api_key_here" backend/.env 2>/dev/null; then
    echo "⚠️  WARNING: You need to configure IBM credentials first!"
    echo ""
    echo "📝 Follow these steps:"
    echo ""
    echo "1. Get IBM Cloud API key:"
    echo "   https://cloud.ibm.com/iam/apikeys"
    echo ""
    echo "2. Create watsonx project:"
    echo "   https://dataplatform.cloud.ibm.com/"
    echo ""
    echo "3. Edit backend/.env file:"
    echo "   nano backend/.env"
    echo ""
    echo "4. Replace these values:"
    echo "   IBM_CLOUD_API_KEY=your_actual_key"
    echo "   IBM_WATSONX_PROJECT_ID=your_project_id"
    echo ""
    echo "5. Then run this script again!"
    echo ""
    echo "📖 See WATSONX_SETUP.md for detailed instructions"
    echo "============================================================"
    exit 1
fi

echo "✅ Configuration file found!"
echo ""

# Test the connection
echo "🧪 Testing IBM watsonx connection..."
python3 test_watsonx.py
if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Connection test failed!"
    echo "📖 Check WATSONX_SETUP.md for troubleshooting"
    exit 1
fi

echo ""
echo "============================================================"
echo "🎉 Ready to start!"
echo "============================================================"
echo ""
echo "Open TWO terminal windows:"
echo ""
echo "📍 Terminal 1 - Backend:"
echo "   cd /home/top-g/Desktop/NileFlow/backend"
echo "   source venv/bin/activate"
echo "   uvicorn main:app --reload"
echo ""
echo "📍 Terminal 2 - Frontend:"
echo "   cd /home/top-g/Desktop/NileFlow/frontend"
echo "   npm run dev"
echo ""
echo "Then access:"
echo "   - Frontend: http://localhost:3000"
echo "   - Backend:  http://localhost:8000/docs"
echo ""
echo "============================================================"
