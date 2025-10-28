# decision.py
"""
Decision-Making Layer
Determines which Serper queries to execute.
"""

from typing import Dict, Any

def decide_queries(prefs: Dict[str, Any]) -> Dict[str, str]:
    dest = prefs["destination"]
    start, end = prefs["start_date"], prefs["end_date"]
    return {
        "web_search": f"top tourist attractions in {dest}",
        "news_search": f"major news or local events in {dest} between {start} and {end}",
        "places_search": f"best restaurants and cafes in {dest}"
    }

def build_tool_context(tools_output: Dict[str, Any]) -> str:
    context = []
    for k, v in tools_output.items():
        items = [f"- {item['title']}" for item in v[:5]]
        context.append(f"{k.upper()}:\n" + "\n".join(items))
    return "\n\n".join(context)
