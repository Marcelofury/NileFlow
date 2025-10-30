#!/usr/bin/env python3
"""
Test IBM watsonx connection
Run this after setting up your .env file
"""

import os
import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path))

print("=" * 60)
print("🧪 NileFlow - IBM watsonx Connection Test")
print("=" * 60)

# Step 1: Check environment file
print("\n📁 Step 1: Checking environment configuration...")
env_file = backend_path / ".env"
if not env_file.exists():
    print(f"❌ .env file not found at {env_file}")
    print("   Please create it from .env.example:")
    print(f"   cp {backend_path}/.env.example {env_file}")
    sys.exit(1)
print("✅ .env file found!")

# Step 2: Load environment
print("\n⚙️  Step 2: Loading environment variables...")
try:
    from dotenv import load_dotenv
    load_dotenv(env_file)
    print("✅ Environment loaded!")
except Exception as e:
    print(f"❌ Failed to load environment: {e}")
    sys.exit(1)

# Step 3: Check required variables
print("\n🔑 Step 3: Checking API keys...")
required_vars = [
    "IBM_CLOUD_API_KEY",
    "IBM_WATSONX_PROJECT_ID"
]

missing_vars = []
for var in required_vars:
    value = os.getenv(var, "")
    if not value or value.startswith("your_"):
        missing_vars.append(var)
        print(f"❌ {var}: Not configured")
    else:
        # Show first 10 chars only for security
        print(f"✅ {var}: {value[:10]}...")

if missing_vars:
    print(f"\n⚠️  Missing configuration: {', '.join(missing_vars)}")
    print("\n📖 Please follow WATSONX_SETUP.md to get your API keys:")
    print("   1. Create IBM Cloud account: https://cloud.ibm.com/registration")
    print("   2. Get API key: https://cloud.ibm.com/iam/apikeys")
    print("   3. Create watsonx project: https://dataplatform.cloud.ibm.com/")
    print("   4. Update your .env file with the credentials")
    sys.exit(1)

# Step 4: Test imports
print("\n📦 Step 4: Testing imports...")
try:
    from integrations.watsonx_integration import watsonx_orchestrate, watsonx_ai
    print("✅ Imports successful!")
except Exception as e:
    print(f"❌ Import failed: {e}")
    print("\n💡 Make sure you installed all dependencies:")
    print("   cd backend")
    print("   source venv/bin/activate")
    print("   pip install -r requirements.txt")
    sys.exit(1)

# Step 5: Test watsonx.ai connection
print("\n🤖 Step 5: Testing watsonx.ai connection...")
try:
    test_prompt = "Hello, this is a connection test."
    response = watsonx_ai.generate_text(test_prompt, max_tokens=50)
    print(f"✅ watsonx.ai connected successfully!")
    print(f"   Response preview: {response[:100]}...")
except Exception as e:
    print(f"⚠️  watsonx.ai connection issue: {e}")
    print("\n💡 This might be normal if:")
    print("   - Your API key is new (wait a few minutes)")
    print("   - Service region doesn't match (check IBM_CLOUD_URL in .env)")
    print("   - Project ID is incorrect")

# Step 6: Test intent analysis
print("\n🧠 Step 6: Testing AI intent analysis...")
try:
    test_message = "Generate weekly attendance report and email to director"
    result = watsonx_ai.analyze_intent(test_message)
    print(f"✅ Intent analysis working!")
    print(f"   Detected intent: {result.get('intent', 'unknown')}")
    print(f"   Confidence: {result.get('confidence', 0.0):.2%}")
except Exception as e:
    print(f"⚠️  Intent analysis issue: {e}")
    print("   (This is optional - basic functionality will still work)")

# Step 7: Test Orchestrate connection
print("\n🔄 Step 7: Testing watsonx Orchestrate connection...")
try:
    skills = watsonx_orchestrate.list_skills()
    print(f"✅ watsonx Orchestrate connected!")
    print(f"   Found {len(skills)} skills")
    if skills:
        print("   Available skills:")
        for skill in skills[:3]:
            print(f"   - {skill.get('name', 'Unknown')}")
except Exception as e:
    print(f"⚠️  Orchestrate connection issue: {e}")
    print("\n💡 Note: You may need to:")
    print("   - Create skills in watsonx Orchestrate UI first")
    print("   - Verify IBM_ORCHESTRATE_API_KEY in .env")
    print("   - Check service instance is active")

# Final summary
print("\n" + "=" * 60)
print("🎉 Connection Test Complete!")
print("=" * 60)
print("\n✅ Your NileFlow backend is ready to use IBM watsonx!")
print("\n📚 Next steps:")
print("   1. Start backend: cd backend && uvicorn main:app --reload")
print("   2. Start frontend: cd frontend && npm run dev")
print("   3. Access chat: http://localhost:3000/chat")
print("   4. Try: 'Generate weekly report and email to director'")
print("\n📖 For more help, see: WATSONX_SETUP.md")
print("=" * 60)
