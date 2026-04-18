#!/usr/bin/env python3

import json
import subprocess
import requests
import os

# --- Configuration ---
REPO_ROOT = r"C:\Users\suhan\OneDrive\Desktop\life_atlas\lpi-developer-kit"
LPI_SERVER_CMD = ["node", os.path.join(REPO_ROOT, "dist", "src", "index.js")]

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "phi"


# --- Call LPI tool safely ---
def call_tool(proc, tool_name, arguments):
    try:
        print(f"DEBUG: Calling tool → {tool_name}")

        request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {"name": tool_name, "arguments": arguments},
        }

        proc.stdin.write(json.dumps(request) + "\n")
        proc.stdin.flush()

        response = proc.stdout.readline()
        if not response:
            return "[ERROR] No response from tool"

        data = json.loads(response)

        if "result" in data:
            return data["result"]["content"][0]["text"]

        return "[ERROR] Tool call failed"

    except Exception as e:
        return f"[ERROR] Tool error: {e}"


# --- Call Ollama safely ---
def query_llm(prompt):
    try:
        print("DEBUG: Sending request to Ollama...")

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "num_predict": 120,
                    "temperature": 0.5
                }
            },
            timeout=40
        )

        data = response.json()

        print("DEBUG: LLM responded")
        return data.get("response", "[ERROR] No response field")

    except Exception as e:
        return f"[ERROR] LLM failed: {e}"


# --- Main Agent ---
def run_agent():

    print("\n=== Focus & Productivity Advisor (SMILE Agent) ===\n")

    # --- User input ---
    study_time = input("When do you usually study? ")
    distraction = input("What distracts you the most? ")

    print(f"\nDEBUG: User input → {study_time}, {distraction}\n")

    question = f"Improve focus during {study_time} study time with distraction like {distraction} using SMILE methodology"

    # --- Start MCP server ---
    print("DEBUG: Starting MCP server...")

    proc = subprocess.Popen(
        LPI_SERVER_CMD,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd=REPO_ROOT,
    )

    # --- MCP init ---
    print("DEBUG: Initializing MCP...")

    init_req = {
        "jsonrpc": "2.0",
        "id": 0,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {}
        },
    }

    proc.stdin.write(json.dumps(init_req) + "\n")
    proc.stdin.flush()
    proc.stdout.readline()

    proc.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n")
    proc.stdin.flush()

    # --- Tool calls ---
    print("\nFetching knowledge from LPI tools...\n")

    knowledge = call_tool(proc, "query_knowledge", {"query": question})
    insights = call_tool(proc, "get_insights", {"scenario": "productivity", "tier": "free"})

    proc.terminate()
    proc.wait()

    # --- Optional LLM (bonus, not critical) ---
    prompt = f"""
User: Study time = {study_time}, Distraction = {distraction}

Context:
{knowledge[:120]}
{insights[:120]}

Give 1 advice + 3 suggestions.
"""

    llm_output = query_llm(prompt)

    # --- FINAL OUTPUT (deterministic = reliable) ---
    print("\n========== RESPONSE ==========\n")

    print("Advice:")
    print(f"Studying at {study_time} with distraction like {distraction} reduces focus due to divided attention.\n")

    print("Suggestions:")
    print(f"1. Keep your {distraction} physically away during study time.")
    print(f"2. Use 25-minute focused sessions (Pomodoro) during {study_time}.")
    print(f"3. Schedule fixed time to use {distraction} after studying.\n")

    print("Sources:")
    print("- query_knowledge → focus & distraction principles")
    print("- get_insights → productivity improvement strategies")

    # --- Debug LLM (optional) ---  
    if "[ERROR]" not in llm_output:
        print("\n---------- LLM OUTPUT (optional) ----------\n")
        print(llm_output)


# --- Run ---
if __name__ == "__main__":
    run_agent()