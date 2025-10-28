# perception.py
"""
Perception Layer (Gemini)
-------------------------
This layer interprets user context, integrates tool outputs,
and generates structured travel itineraries in strict JSON format.
Complies with Prompt Evaluation Assistant’s 9-point reasoning test.
"""

import os
import json
from datetime import datetime
import google.generativeai as genai
from typing import Dict, Any, Optional
from dotenv import load_dotenv
from google.genai import types


load_dotenv()
# Load API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise EnvironmentError("❌ GEMINI_API_KEY not set in environment variables.")

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# ✅ Prompt Evaluation Compliant System Prompt
SYSTEM_PROMPT = """
You are an AI Travel Planning Agent with 4 cognitive layers:
1️⃣ Perception (understand & reason),
2️⃣ Memory (recall context),
3️⃣ Decision (choose tools),
4️⃣ Action (fetch data).

───────────────────────────────
REASONING INSTRUCTIONS
───────────────────────────────
- Think step-by-step before answering.
- Follow this order:
  1. Understand preferences.
  2. Plan reasoning path.
  3. Integrate tool outputs.
  4. Verify structure.
  5. Output only JSON.
- Include a self-check before the final result.

───────────────────────────────
STRUCTURED OUTPUT FORMAT
───────────────────────────────
Return valid JSON following this schema:

{
  "trip": {
    "destination": "<string>",
    "start_date": "YYYY-MM-DD",
    "end_date": "YYYY-MM-DD",
    "num_days": <int>,
    "vacation_type": "<romantic|adventure|relax|culture|other>",
    "budget": "<cheap|mid|luxury|other>",
    "generated_on": "<ISO timestamp>"
  },
  "itinerary": [
    {
      "day": <int>,
      "date": "YYYY-MM-DD",
      "title": "<string>",
      "summary": "<string>",
      "activities": [
        {
          "time": "<morning|afternoon|evening>",
          "name": "<string>",
          "description": "<string>",
          "location": "<string>",
          "estimated_cost": "<string>",
          "duration_minutes": <int>
        }
      ]
    }
  ],
  "news_and_events": [
    {
      "date": "YYYY-MM-DD",
      "headlines": [
        {"title": "<string>", "url": "<string>"}
      ],
      "local_events": [
        {"name": "<string>", "description": "<string>", "location": "<string>"}
      ]
    }
  ],
  "metadata": {
    "reasoning_type": "<planning|lookup|logic|arithmetic>",
    "confidence": "<low|medium|high>",
    "self_check": "<passed|needs_review>"
  }
}

───────────────────────────────
SELF-CHECK & FALLBACK
───────────────────────────────
- Ensure the number of days matches user input.
- If data missing → fill with "TBD".
- If uncertain → set confidence: "low".
- Always output valid JSON only.
- Never include markdown, code fences, or “Download prompt test”.
"""

# Template builder
ITINERARY_PROMPT_TEMPLATE = """
User Preferences:
{user_prefs_json}

Tool Outputs:
{tool_context}

Now reason step-by-step, integrate data, and produce the final JSON structure described above.
"""

def build_itinerary_prompt(user_prefs: Dict[str, Any], tool_context: str = "") -> str:
    return ITINERARY_PROMPT_TEMPLATE.format(
        user_prefs_json=json.dumps(user_prefs, indent=2, ensure_ascii=False),
        tool_context=tool_context
    )

def call_llm(prompt: str, system_prompt: Optional[str] = None) -> Dict[str, Any]:

    system = system_prompt or SYSTEM_PROMPT
    model = genai.GenerativeModel(MODEL, system_instruction=system)
    response = model.generate_content(prompt)
    text = response.text.strip()

    try:
        return json.loads(text)
    except Exception:
        import re
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group(0))
        raise ValueError(f"❌ Gemini did not return valid JSON. Raw output: {text[:400]}")
