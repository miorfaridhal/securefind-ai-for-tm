# 🔒 SecureFind AI

**AI Security Findings Explainer for Telekom Malaysia (Internal Demo)**

SecureFind AI is a Streamlit web application that uses AI to analyze and explain security scan results, vulnerability reports, and audit findings in clear, executive-friendly language.

## 📋 Features

- **Simple Interface**: Single-page application with clean, professional design
- **AI-Powered Analysis**: Automatically analyzes security findings and provides structured insights
- **Sample Data**: Pre-loaded examples for High, Medium, and Low risk scenarios
- **Executive-Friendly**: Translates technical security jargon into business impact
- **Structured Output**: Five clear sections:
  - Executive Summary
  - What This Means
  - Key Findings (Simplified)
  - What Should Be Fixed First
  - Recommended Next Actions

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Anthropic API key (get one at https://console.anthropic.com/)

### Installation

1. **Clone or download this project**
   ```bash
   cd securefind-ai
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Copy the example environment file
   cp .env.example .env
   
   # Edit .env and add your Anthropic API key
   # ANTHROPIC_API_KEY=your_actual_api_key_here
   ```

5. **Run the application**
   ```bash
   streamlit run securefind_ai.py
   ```

6. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - If not, navigate to the URL shown in your terminal

## 📖 Usage

### Using Sample Data

1. Click one of the sample buttons:
   - **Load Sample – High Risk**: Critical vulnerabilities and security incidents
   - **Load Sample – Medium Risk**: Security gaps and audit findings
   - **Load Sample – Low Risk**: Minor security hygiene issues

2. Click **"Explain Security Findings"** button

3. View the AI-generated analysis in five structured sections

### Using Your Own Data

1. Paste your security scan output, vulnerability report, or audit findings into the text area

2. Click **"Explain Security Findings"** button

3. Review the AI analysis and recommendations

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root with the following:

```env
ANTHROPIC_API_KEY=your_api_key_here
```

### Streamlit Configuration (Optional)

Create `.streamlit/config.toml` for custom settings:

```toml
[theme]
primaryColor = "#E2231A"  # TM Red
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"

[server]
port = 8501
headless = false
```

## 📁 Project Structure

```
securefind-ai/
│
├── securefind_ai.py      # Main Streamlit application
├── requirements.txt      # Python dependencies
├── .env.example         # Environment variable template
├── .gitignore           # Git ignore rules
├── README.md            # This file
└── setup.sh             # Quick setup script
```

## 🔐 Security Notes

- **Never commit your `.env` file** to version control
- Keep your Anthropic API key secret
- This is an internal demo tool - use appropriate access controls in production
- Review AI outputs before sharing with stakeholders

## 🛠️ Development

### Using Real AI (Production Mode)

The app currently uses simulated AI responses for demo purposes. To enable real AI analysis:

1. Ensure your `ANTHROPIC_API_KEY` is set in `.env`

2. Update the `call_ai_api()` function in `securefind_ai.py`:

```python
import os
from anthropic import Anthropic

def call_ai_api(findings_text):
    """Call the Anthropic API to analyze security findings."""
    
    client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    
    prompt = f"""You are SecureFind AI, an expert security analyst assistant for Telekom Malaysia.
    
    [Rest of the prompt as shown in the code...]
    """
    
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4000,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    return message.content[0].text
```

### Customizing Sample Data

Edit the `SAMPLE_HIGH_RISK`, `SAMPLE_MEDIUM_RISK`, and `SAMPLE_LOW_RISK` variables in `securefind_ai.py` to use your own sample security findings.

## 🐛 Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError: No module named 'streamlit'`
- **Solution**: Run `pip install -r requirements.txt`

**Issue**: API key errors
- **Solution**: Ensure your `.env` file exists and contains a valid `ANTHROPIC_API_KEY`

**Issue**: Port already in use
- **Solution**: Run `streamlit run securefind_ai.py --server.port 8502` to use a different port

**Issue**: Slow AI responses
- **Solution**: This is normal for complex analyses. The AI typically takes 5-15 seconds to generate comprehensive reports.

## 📊 Sample Output

The AI provides structured analysis in these sections:

1. **Executive Summary**: High-level overview of security posture
2. **What This Means**: Business impact in non-technical language
3. **Key Findings**: Top 3-5 issues simplified for executives
4. **What Should Be Fixed First**: Prioritized action items
5. **Recommended Next Actions**: Concrete steps for the security team

## 📝 License

Internal use only - Telekom Malaysia Demo/Prototype

## 🤝 Support

For issues or questions:
- Internal TM InfoSec Team
- Project maintainer: [Your contact info]

## ⚠️ Disclaimer

**Internal Prototype – For Demonstration Only**

This tool is designed for internal demonstration and testing purposes. Always verify AI-generated security recommendations with qualified security professionals before taking action.

---

**Built with Streamlit and Claude AI**
