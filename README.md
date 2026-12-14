# 🤖 AI Coding Agent

An AI-powered coding assistant built using **Python, LangChain, and Google Gemini**. It uses an agent-based architecture that allows the AI model to understand user requests, select appropriate tools, and provide programming assistance.

## 🚀 Features

- **Code Generation:** Generate Python code from natural-language instructions.
- **Code Explanation:** Understand Python code with beginner-friendly explanations.
- **Code Debugging:** Identify programming errors and suggest corrections.
- **Programming Q&A:** Ask questions about programming concepts.
- **Python Syntax Checker:** Detect syntax errors without executing code.
- **Code Line Counter:** Count total and non-empty lines in Python code.
- **Tool Calling:** Gemini dynamically decides when to use available tools.
- **Continuous Interaction:** Ask multiple questions without restarting the application.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | Agent framework |
| Google Gemini | AI language model |
| langchain-google-genai | Gemini integration |
| python-dotenv | Environment variable management |
| AST | Python syntax validation |

## 📁 Project Structure

```text
AI-Coding-Agent/
│
├── main.py
├── .env
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

> Never upload your `.env` file or API key to GitHub.

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/AI-Coding-Agent.git
```

### 2. Open the project folder

```bash
cd AI-Coding-Agent
```

### 3. Install dependencies

If the repository contains `pyproject.toml` and `uv.lock`, run:

```bash
uv sync
```

Alternatively, install the packages using pip:

```bash
pip install langchain langchain-google-genai python-dotenv
```

### 4. Configure Google Gemini API

Get your API key from:

https://aistudio.google.com/apikey

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Replace the placeholder with your actual API key.

### 5. Run the application

Using uv:

```bash
uv run main.py
```

Or using Python:

```bash
python main.py
```

## 💻 Usage

After starting the application, enter your programming request.

### Example 1: Generate Code

**Input:**
```text
Generate Python code to print Hello World.
```

### Example 2: Explain Code

**Input:**
```text
Explain this code:
for i in range(5):
    print(i)
```

### Example 3: Debug Code

**Input:**
```text
Debug this Python code:
print("Hello"
```

### Example 4: Check Python Syntax

**Input:**
```text
Check the syntax of this code:
print("Hello"
```

### Example 5: Count Code Lines

**Input:**
```text
Count the lines in this code:
print("Hello")
print("World")
```

To exit the application:

```text
exit
```

## 🧠 How It Works

The project follows an AI agent architecture:

1. The user submits a programming request.
2. Google Gemini processes the request.
3. The LangChain agent decides whether a tool is needed.
4. The selected Python tool performs its task.
5. The tool returns its result to the AI agent.
6. Gemini generates the final response.

### Agent Architecture

```text
           User Request
                |
                v
          LangChain Agent
                |
                v
          Google Gemini
                |
          Tool Selection
                |
        +-------+-------+
        |               |
        v               v
   Syntax Checker   Line Counter
        |               |
        +-------+-------+
                |
                v
         Tool Result
                |
                v
         Gemini Response
                |
                v
           User Output
```

## 🔐 Security

- Store API keys in `.env`.
- Never commit API keys to GitHub.
- Do not execute untrusted generated code.
- The syntax checker parses code without executing it.

## 🔮 Future Improvements

- Add more programming languages.
- Add an advanced debugging tool.
- Integrate a code execution environment with sandboxing.
- Add project file analysis.
- Implement conversation memory.
- Build a web interface using Streamlit or React.
- Add automated code evaluation and testing.

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Submit a pull request.

## 👨‍💻 Author

**Harshvardhan Pawar**

- GitHub: https://github.com/pawarharsh777

---

⭐ If you find this project useful, consider giving it a star!

**Built with Python, LangChain, and Google Gemini.**
