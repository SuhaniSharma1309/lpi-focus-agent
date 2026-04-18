# Overview 
This project is a Python-based AI agent built as part of the LPI Developer Kit – Level 3 submission.

The agent helps users improve their focus and productivity using the SMILE methodology. It takes user input about study habits and distractions, queries LPI tools, and provides structured and explainable advice.


## How It Works
1. The user enters:
    - When they study
    - What distracts them
2. The agent:
    - Connects to the LPI MCP server
    - Calls:
        - query_knowledge
        - get_insights
3. The results are processed and converted into:
    - A clear piece of advice
    - 3 actionable suggestions
    - Source attribution (Explainable AI)


## Setup Instructions

1. Clone LPI Developer Kit
```
git clone https://github.com/Life-Atlas/lpi-developer-kit.git
cd lpi-developer-kit
```

2. Install and Build
```
npm install
npm run build
```

3. Run the Agent
```
python agent.py
```

### OUTPUT 
```
When do you usually study? evening
What distracts you the most? phone

DEBUG: User input → evening, phone

DEBUG: Starting MCP server...
DEBUG: Initializing MCP...

Fetching knowledge from LPI tools...

DEBUG: Calling tool → query_knowledge
DEBUG: Calling tool → get_insights
DEBUG: Sending request to Ollama...
DEBUG: LLM responded

========== RESPONSE ==========

Advice:
Studying at evening with distraction like phone reduces focus due to divided attention.

Suggestions:
1. Keep your phone physically away during study time.
2. Use 25-minute focused sessions (Pomodoro) during evening.
3. Schedule fixed time to use phone after studying.

Sources:
- query_knowledge → focus & distraction principles
- get_insights → productivity improvement strategies

---------- LLM OUTPUT (optional) ----------

 1. Use a timer or app to limit your phone usage during study time in the evening.
2. Turn off notifications on your phone to minimize distractions.
3. Find alternative activities to replace phone use, such as reading a book, going for a walk, or practicing mindfulness exercises.
```