import os
from openai import OpenAI
import gradio as gr
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

# Initialize Hugging Face client
client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ.get("HF_TOKEN", ""),
)

def explain_code(code_input, hf_token):
    """
    Explains the provided code using Hugging Face LLM.
    """
    if not code_input.strip():
        return "⚠️ Please provide some code to explain."
    
    # Prioritize user input token, fallback to environment variable
    token = hf_token.strip() if hf_token and hf_token.strip() else os.environ.get("HF_TOKEN")
    
    if not token:
        return "❌ Error: Hugging Face API Token is missing. Please enter it in the field above or set it in the .env file."
    
    try:
        # Initialize client with current token
        temp_client = OpenAI(
            base_url="https://router.huggingface.co/v1",
            api_key=token,
        )
        
        system_message = (
            "You are a specialized code structure analyzer. You must ONLY provide the programming language, "
            "a technical line-by-line explanation, and 2-3 actionable suggestions for improvement. "
            "You are strictly forbidden from including any preamble, internal reasoning, or meta-commentary. "
            "Start your response IMMEDIATELY with '1. **Language**'."
        )
        
        user_prompt = f"""Explain this code:
```
{code_input}
```

REQUIRED STRUCTURE:
1. **Language**: [Name of the language]
2. **Line-by-Line Explanation**:
   - [Line/Block of Code]: [Technical Explanation]
   - ...
3. **Suggestions**:
   - [Suggestion 1]
   - [Suggestion 2]
   - [Suggestion 3] (Optional)
"""
        
        response = temp_client.chat.completions.create(
            model="zai-org/GLM-4.7",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.1,
            max_tokens=1000 # Increased max_tokens slightly for the extra section
        )
        
        message = response.choices[0].message
        result = message.content.strip() if message.content else ""
        
        # Handle reasoning-based models or empty content
        if not result and hasattr(message, 'reasoning_content') and message.reasoning_content:
            result = message.reasoning_content.strip()
        
        if not result:
            result = "Error: API returned empty content. Please try another code snippet."
            
        # Cleanup: AI models sometimes include planning/drafting. 
        # We look for the LAST occurrence of our header to get the final polished version.
        header_key = "1. **Language**"
        if header_key in result:
            result = result[result.rfind(header_key):]
        
        # FINAL INDENTATION & SPACING FIX:
        # Strip all leading whitespace and add a gap before 2. and 3.
        import re
        lines = result.split('\n')
        fixed_lines = []
        for line in lines:
            stripped_line = line.lstrip()
            match = re.match(r'^(\d+)\.', stripped_line)
            if match:
                num = int(match.group(1))
                # Add a newline gap before sections 2 and 3 for better readability
                if num > 1 and fixed_lines and fixed_lines[-1] != "":
                    fixed_lines.append("")
                fixed_lines.append(stripped_line)
            else:
                fixed_lines.append(line)
        
        return "\n".join(fixed_lines).strip()
        
    except Exception as e:
        return f"❌ Error: {type(e).__name__}: {str(e)}"

# Custom CSS for premium dark theme
custom_css = """
body, .gradio-container {
    background-color: #0f172a !important;
    color: #f8fafc !important;
}

#main-container {
    max-width: 1200px;
    margin: 0 auto;
    background-color: #0f172a;
}

/* UNIVERSAL TEXT COLOR FIX */
.gradio-container h1, 
.gradio-container h2, 
.gradio-container h3, 
.gradio-container p, 
.gradio-container span, 
.gradio-container li, 
.gradio-container strong, 
.gradio-container b,
.gradio-container label,
.prose * {
    color: #f8fafc !important;
}

#header {
    text-align: center;
    background: linear-gradient(135deg, #818cf8 0%, #c084fc 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.5rem;
    font-weight: 800;
}

#subtitle, #subtitle * {
    text-align: center;
    color: #94a3b8 !important;
    margin-bottom: 2.5rem !important;
    font-size: 1.1rem;
}

.explain-btn {
    background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%) !important;
    border: none !important;
    color: white !important;
    font-weight: 600 !important;
    padding: 0.8rem 2.5rem !important;
    border-radius: 0.75rem !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06) !important;
}

.explain-btn:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 20px 25px -5px rgba(99, 102, 241, 0.4) !important;
    filter: brightness(1.1);
}

#examples-section {
    margin-top: 3rem;
    padding: 2rem;
    background: rgba(30, 41, 59, 0.5);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 1rem;
    backdrop-filter: blur(10px);
}

.gallery-item {
    background: #1e293b !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
}

.gallery-item * {
    color: #cbd5e1 !important;
}

/* Force dark mode for inputs and textareas */
textarea, input {
    background-color: #1e293b !important;
    color: #f8fafc !important;
    border-color: #334155 !important;
}

/* Fix for Gradio 5 labels (e.g., "Paste Your Code Here") */
.block label, .block .label, .block label span, [class*="label"], [class*="label"] span {
    background-color: #1e293b !important;
    color: #f8fafc !important;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1) !important;
}

/* Fix for focus state where labels become invisible */
/* Force them to stay dark even when focused */
.block:focus-within label, .block:focus-within .label, .block:focus-within span {
    background-color: #1e293b !important;
    color: #f8fafc !important;
}

/* Ensure the parent block also looks right */
.block {
    background-color: #1e293b !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 0.75rem !important;
    overflow: hidden !important;
}

/* CLARITY FIX FOR TEXT AREAS AND CODE EDITOR */
textarea, .cm-content, .cm-gutter, .cm-editor {
    font-size: 14px !important;
    font-family: 'Fira Code', 'Monaco', 'Consolas', monospace !important;
    line-height: 1.6 !important;
    color: #cbd5e1 !important; /* High contrast base color */
}

/* Balance visual heights (Explanation textarea has extra padding/header height) */
.cm-editor {
    min-height: 420px !important;
    height: 420px !important;
}

textarea {
    min-height: 400px !important; /* Reduced slightly to match visual height */
    height: 400px !important;
}

/* Fix for CodeMirror (Gradio Code component) Gutters */
.cm-gutters {
    background-color: #0f172a !important;
    min-height: 420px !important;
    border-right: 1px solid rgba(255, 255, 255, 0.1) !important;
    color: #64748b !important;
}

.cm-activeLineGutter {
    background-color: #1e293b !important;
}

#footer, #footer * {
    color: #94a3b8 !important;
    text-align: center;
}

#footer hr {
    border-color: rgba(255, 255, 255, 0.1) !important;
}
"""

# Build the Gradio interface with a dark theme
with gr.Blocks(title="Universal Code Explainer", css=custom_css, theme=gr.themes.Soft(primary_hue="indigo", neutral_hue="slate")) as demo:
    with gr.Column(elem_id="main-container"):
        gr.Markdown("# 💡 Universal Code Explainer", elem_id="header")
        gr.Markdown(
            "Paste code from **any programming language** and get a clear, beginner-friendly explanation powered by AI.",
            elem_id="subtitle"
        )
        
        with gr.Row():
            hf_token_input = gr.Textbox(
                label="🔑 Hugging Face API Token",
                placeholder="Paste your hf_... token here (or leave blank if using .env)",
                type="password",
                container=True,
                scale=2
            )
        
        with gr.Row():
            with gr.Column(scale=1):
                code_input = gr.Code(
                    label="📝 Paste Your Code Here",
                    language="python",
                    lines=15
                )
                
                explain_btn = gr.Button(
                    "🚀 Explain Code",
                    variant="primary",
                    elem_classes="explain-btn"
                )
            
            with gr.Column(scale=1):
                output = gr.Textbox(
                    label="📖 Code Explanation",
                    lines=15
                )
        
        # Examples section
        with gr.Column(elem_id="examples-section"):
            gr.Markdown("### 📚 Try These Examples")
            gr.Examples(
                examples=[
                    ["""for(int i = 0; i < 5; i++) {
    System.out.println(i);
}"""],
                    ["""def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)"""],
                    ["""const fetchData = async () => {
    const response = await fetch('https://api.example.com/data');
    const data = await response.json();
    return data;
}"""],
                    ["""fn main() {
    let numbers = vec![1, 2, 3, 4, 5];
    let sum: i32 = numbers.iter().sum();
    println!("Sum: {}", sum);
}"""]
                ],
                inputs=code_input,
                label="Click any example to try it"
            )
        
        # Footer
        gr.Markdown(
            """
            ---
            **💡 Tips:**
            - Works with any programming language
            - Paste snippets or full functions
            - Get step-by-step explanations
            
            **🔧 Powered by:** Hugging Face Router API + GLM-4.7 Model
            """,
            elem_id="footer"
        )
        
        # Connect the button to the function
        explain_btn.click(
            fn=explain_code,
            inputs=[code_input, hf_token_input],
            outputs=output
        )

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False
    )
