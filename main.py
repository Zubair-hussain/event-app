# main.py
"""
Main Orchestrator
Connects all four cognitive layers.
"""

from memory import create_session, update_session
from decision import decide_queries, build_tool_context
from action import run_all_tools
from perception import build_itinerary_prompt, call_llm
from datetime import datetime
import uuid

def generate_itinerary(user_prefs: dict):
    user_id = str(uuid.uuid4())
    create_session(user_id, user_prefs)

    queries = decide_queries(user_prefs)
    tool_outputs = run_all_tools(queries)
    context = build_tool_context(tool_outputs)

    prompt = build_itinerary_prompt(user_prefs, context)
    itinerary = call_llm(prompt)

    update_session(user_id, {
        "timestamp": datetime.utcnow().isoformat(),
        "queries": list(queries.values())
    })

    return itinerary
