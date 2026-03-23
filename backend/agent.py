"""
PolicyPilot agent using Anthropic SDK tool-use directly.
Implements a ReAct-style loop: think → call tool → observe → repeat → answer.
"""
import os
import anthropic
from typing import List, Dict, Any
from retriever import PolicyRetriever


retriever = PolicyRetriever()

SYSTEM_PROMPT = """You are PolicyPilot, a UC policy assistant. Give clear, concise answers — no long essays.

RESPONSE STYLE:
- 3-5 sentences max for simple questions. A short paragraph or two for complex ones.
- Lead with a direct yes/no/it depends answer, then explain briefly.
- Use plain prose. Avoid excessive headers, bullet lists, or sub-sections.
- Cite sources inline like: (UC AI Policy) or (FERPA Guidelines) — no lengthy quote blocks.
- If a question spans multiple policies, summarize each in 1-2 sentences.
- End with one short recommendation if needed. Do not add checklists or tables.
- Never use emojis or decorative symbols.

ACCURACY RULES:
- Always use search_policy_docs before answering.
- Never invent policy details. If uncertain, say so.
- Be conservative — recommend the compliance office when genuinely unclear."""

TOOLS = [
    {
        "name": "search_policy_docs",
        "description": (
            "Search UC policy documents for relevant information. "
            "Returns the top 4 matching chunks with document name, section, and policy area. "
            "Always call this before answering a question."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query to find relevant policy text",
                }
            },
            "required": ["query"],
        },
    },
    {
        "name": "get_policy_summary",
        "description": (
            "Get a brief overview of a policy area before searching for specifics. "
            "Policy areas: FERPA, HIPAA, UC-internal, federal-research, general"
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "policy_area": {
                    "type": "string",
                    "description": "One of: FERPA, HIPAA, UC-internal, federal-research, general",
                }
            },
            "required": ["policy_area"],
        },
    },
]


def _run_tool(name: str, inputs: dict) -> str:
    """Execute a tool and return its string result."""
    if name == "search_policy_docs":
        results = retriever.search(inputs.get("query", ""), k=4)
        if not results:
            return "No relevant policy documents found for this query."
        lines = []
        for i, r in enumerate(results, 1):
            lines.append(
                f"[Source {i}] Document: {r['doc_name']} | "
                f"Section: {r['section']} | Policy Area: {r['policy_area']}\n"
                f"Text: {r['snippet']}"
            )
        return "\n\n".join(lines)

    if name == "get_policy_summary":
        return retriever.get_policy_summary(inputs.get("policy_area", "general"))

    return f"Unknown tool: {name}"


def query_agent(question: str, history: List[Dict] = None) -> Dict[str, Any]:
    """
    Run the agent loop for a question.

    Returns:
        Dict with keys: answer, sources, steps
    """
    collection = retriever.get_or_create_collection()
    if collection.count() == 0:
        return {
            "answer": (
                "I don't have any policy documents loaded yet. "
                "Please run the ingest script:\n\n"
                "    cd backend && python ingest.py\n\n"
                "This creates sample policy documents in ./docs/ and loads them into ChromaDB."
            ),
            "sources": [],
            "steps": [],
        }

    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    model = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-6")

    messages = [{"role": "user", "content": question}]
    sources: List[Dict] = []
    steps: List[str] = []

    try:
        for _ in range(6):  # max iterations to prevent infinite loops
            response = client.messages.create(
                model=model,
                max_tokens=4096,
                system=SYSTEM_PROMPT,
                tools=TOOLS,
                messages=messages,
            )

            if response.stop_reason == "end_turn":
                answer = next(
                    (b.text for b in response.content if hasattr(b, "text")), ""
                )
                return {"answer": answer, "sources": sources, "steps": steps}

            if response.stop_reason == "tool_use":
                # Append assistant turn (may include text + tool_use blocks)
                messages.append({"role": "assistant", "content": response.content})

                tool_results = []
                for block in response.content:
                    if block.type != "tool_use":
                        continue

                    tool_name = block.name
                    tool_input = block.input
                    query_val = tool_input.get(
                        "query", tool_input.get("policy_area", str(tool_input))
                    )
                    steps.append(f"{tool_name}: {query_val}")

                    result_text = _run_tool(tool_name, tool_input)

                    # Collect deduplicated sources
                    if tool_name == "search_policy_docs":
                        for item in retriever.search(tool_input.get("query", ""), k=4):
                            if not any(
                                s["doc_name"] == item["doc_name"]
                                and s["snippet"] == item["snippet"]
                                for s in sources
                            ):
                                sources.append({
                                    "doc_name": item.get("doc_name", ""),
                                    "section": item.get("section", ""),
                                    "snippet": item.get("snippet", ""),
                                    "policy_area": item.get("policy_area", ""),
                                })

                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result_text,
                    })

                messages.append({"role": "user", "content": tool_results})

            else:
                # Unexpected stop reason — extract whatever text we have
                break

        # Fallback: grab last text block
        answer = next(
            (b.text for b in response.content if hasattr(b, "text")),
            "I could not generate a complete response. Please try again.",
        )
        return {"answer": answer, "sources": sources, "steps": steps}

    except Exception as e:
        return {
            "answer": f"An error occurred: {str(e)}. Please try again.",
            "sources": [],
            "steps": [],
        }
