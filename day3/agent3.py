import requests
from tools3 import calculator, get_weather, summarize_text

def get_user_input():
    return input("Enter command: ")

def decide_tool(user_input):
    prompt = f"""
You are an AI agent. 
Respond with ONLY the name of the tool to use.
Tools: calculator, weather, summarizer, greeting
Input: {user_input}
"""
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "llama3", "prompt": prompt, "stream": False}
        )
        result = response.json()["response"].strip().lower()
        if "calculator" in result: return "calculator"
        if "weather" in result: return "weather"
        if "summarizer" in result: return "summarizer"
        return "greeting"
    except:
        return "unknown"

def execute_tool(tool, user_input):
    if tool == "calculator":
        # Extract only the math part
        expr = "".join(c for c in user_input if c in "0123456789+-*/(). ")
        return calculator(expr.strip())
    elif tool == "weather":
        city = user_input.split()[-1]
        return get_weather(city)
    elif tool == "summarizer":
        return summarize_text(user_input)
    return "Hello! How can I help you?"

def run_agent():
    print("Agent 3 (LLM) Ready. Type 'exit' to quit.")
    while True:
        user_input = get_user_input()
        if user_input.lower() == "exit": break
        tool = decide_tool(user_input)
        output = execute_tool(tool, user_input)
        print(f"\n--- LOG ---\nSelected Tool: {tool}\nOutput: {output}\n-----------")

if __name__ == "__main__":
    run_agent()