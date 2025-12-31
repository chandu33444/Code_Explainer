# 🚀 Quick Setup Guide

## Step 1: Get Your Hugging Face Token

1. Visit: https://huggingface.co/settings/tokens
2. Click "Create new token"
3. Select "Read" access
4. Copy the token

## Step 2: Set Environment Variable

### Option A: PowerShell (Permanent)
```powershell
setx HF_TOKEN "your_token_here"
```
**Important:** After running this, restart your terminal/PowerShell for the change to take effect.

### Option B: Current Session Only (Temporary)
```powershell
$env:HF_TOKEN = "your_token_here"
```

### Option C: Using .env file (Recommended for Development)
1. Create a `.env` file in this directory
2. Add this line:
```
HF_TOKEN=your_token_here
```
3. Update `app.py` to load from .env:
```python
from dotenv import load_dotenv
load_dotenv()  # Add this at the top of app.py
```

## Step 3: Run the Application

```bash
python app.py
```

## Step 4: Open in Browser

The app will automatically open at: **http://localhost:7860**

---

## ✅ Verification

To verify your token is set correctly:

```powershell
echo $env:HF_TOKEN
```

If it shows your token, you're ready to go!

---

## 🎯 Next Steps

1. Set your HF_TOKEN (choose one method above)
2. Run `python app.py`
3. Paste any code and click "Explain Code"
4. Enjoy AI-powered code explanations!
