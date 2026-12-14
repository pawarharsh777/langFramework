
# ==========================================
# AI CODING AGENT
# Python + LangChain + Google Gemini
# ==========================================

import ast

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain_core.tools import tool


# 1. Load API key from .env
load_dotenv()


# 2. Connect Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    temperature=0
)


# 3. TOOL: Check Python syntax
@tool
def check_python_syntax(code: str) -> str:
    """Check Python code for syntax errors without executing it."""

    try:
        ast.parse(code)
        return "The Python code has valid syntax."

    except SyntaxError as error:
        return (
            f"Syntax error on line {error.lineno}: "
            f"{error.msg}"
        )


# 4. TOOL: Count code lines
@tool
def count_code_lines(code: str) -> str:
    """Count total and non-empty lines in a code snippet."""

    lines = code.splitlines()

    total_lines = len(lines)
    non_empty_lines = sum(
        1 for line in lines if line.strip()
    )

    return (
        f"Total lines: {total_lines}\n"
        f"Non-empty lines: {non_empty_lines}"
    )


# 5. Register tools
tools = [
    check_python_syntax,
    count_code_lines
]


# 6. Create the real AI agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are an expert AI Coding Assistant.

    Your responsibilities:

    1. Generate clean Python code.
    2. Explain code step by step.
    3. Debug programming errors.
    4. Answer programming questions.
    5. Use check_python_syntax when checking
       Python code for syntax errors.
    6. Use count_code_lines when the user asks
       for code line counts.

    Always explain answers in beginner-friendly language.
    Never claim that code was executed when it was not.
    Never execute user-provided code.
    """
)


# 7. Main program
def main():

    print("\n===================================")
    print("       AI CODING AGENT")
    print("       Powered by Gemini")
    print("===================================")

    print("\nExamples:")
    print("- Generate Python hello world code")
    print("- Explain this Python code")
    print("- Debug this Python code")
    print("- Check syntax of this Python code")
    print("- Ask a programming question")

    print("\nType 'exit' to stop the agent.")

    # 8. Continuous conversation loop
    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("\nAgent stopped. Goodbye!")
            break

        if not user_input:
            print("Please enter a request.")
            continue

        print("\nAgent is thinking...")

        try:
            response = agent.invoke({
                "messages": [
                    {
                        "role": "user",
                        "content": user_input
                    }
                ]
            })

            # 9. Get final AI response
            final_message = response["messages"][-1]

            print("\n========== AI RESPONSE ==========\n")
            print(final_message.content)

        except Exception as error:
            print("\nSomething went wrong:")
            print(error)


# 10. Start the program
if __name__ == "__main__":
    main()
