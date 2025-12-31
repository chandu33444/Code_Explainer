---
title: Universal Code Explainer
emoji: 💡
colorFrom: purple
colorTo: indigo
sdk: gradio
sdk_version: 5.16.1
app_file: app.py
pinned: false
---

# 💡 Universal Code Explainer

A beautiful, language-agnostic code explanation tool powered by Hugging Face AI models and Gradio.

## ✨ Features

- 🌐 **Multi-language Support**: Works with Python, JavaScript, Java, C++, Go, Rust, and more
- 🎨 **Beautiful UI**: Modern, gradient-based design with smooth interactions
- 🚀 **Powered by AI**: Uses Hugging Face's GLM-4.7 model via Router API
- 📚 **Built-in Examples**: Try sample code snippets instantly
- 💬 **Clear Explanations**: Get step-by-step breakdowns of any code

## 🎯 What It Does

1. **Paste Code** - Any programming language
2. **Click Explain** - AI analyzes your code
3. **Get Insights** - Understand what the code does, key logic, functions, and more

## 📋 Prerequisites

- Python 3.8 or higher
- Hugging Face account with API token

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Hugging Face API Token

#### Get Your Token
1. Go to [Hugging Face Settings → Access Tokens](https://huggingface.co/settings/tokens)
2. Create a **Read** token
3. Copy the token

#### Set Environment Variable

**Windows (PowerShell):**
```powershell
setx HF_TOKEN "your_hf_token_here"
```

**Windows (Command Prompt):**
```cmd
set HF_TOKEN=your_hf_token_here
```

**Mac / Linux:**
```bash
export HF_TOKEN="your_hf_token_here"
```

**Or use a `.env` file:**
```bash
cp .env.example .env
# Edit .env and add your token
```

### 3. Run the Application

```bash
python app.py
```

The app will launch at: **http://localhost:7860**

## 📁 Project Structure

```
CodeExplainer_gradio/
│
├── app.py              # Main application
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
└── README.md          # This file
```

## 🎨 UI Features

- **Gradient Headers**: Eye-catching purple gradient design
- **Code Editor**: Syntax-highlighted input area
- **Examples**: Pre-loaded code snippets to try
- **Responsive Layout**: Works on desktop and mobile
- **Error Handling**: Clear error messages for troubleshooting

## 🔧 Customization

### Change the AI Model

Edit `app.py` and modify the model name:

```python
response = client.chat.completions.create(
    model="your-preferred-model",  # Change this
    messages=[...],
    temperature=0.3,
    max_tokens=600
)
```

### Adjust Explanation Length

Modify `max_tokens` in the API call:

```python
max_tokens=600  # Increase for longer explanations
```

### Customize Prompt

Edit the `prompt` variable in the `explain_code()` function to change how the AI explains code.

## 🐛 Troubleshooting

### "HF_TOKEN environment variable not set"
- Make sure you've set the environment variable
- Restart your terminal/PowerShell after setting it
- Or create a `.env` file with your token

### "Error: 401 Unauthorized"
- Your token might be invalid or expired
- Generate a new token from Hugging Face

### "Model not accessible"
- Check your internet connection
- Verify the model name is correct
- Some models may require additional permissions

## 📚 Example Inputs

### Java Loop
```java
for(int i = 0; i < 5; i++) {
    System.out.println(i);
}
```

### Python Recursion
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
```

### JavaScript Async
```javascript
const fetchData = async () => {
    const response = await fetch('https://api.example.com/data');
    const data = await response.json();
    return data;
}
```

## 🌟 Tech Stack

- **Python** - Backend logic
- **Gradio** - Web UI framework
- **OpenAI SDK** - API client for Hugging Face
- **Hugging Face Router** - AI model inference
- **GLM-4.7** - Language model

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork, modify, and improve this project!

---

**Built with ❤️ using Gradio and Hugging Face**
