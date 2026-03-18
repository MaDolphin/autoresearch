from __future__ import annotations

BASE_REQUIREMENTS = """
Required outputs:
- one YAML experiment manifest block
- one concise markdown note
- artifact note if reusable outputs are created
""".strip()


def build_dynamic_prompt(theme: str, objective: str, inputs: list[str], preferred_representation: str | None = None) -> str:
    theme_instructions = {
        "jd_pbc_alignment": "Study alignment between JD requirements and PBC indicators.",
        "skill_overlap": "Study skill and responsibility overlap across roles.",
        "org_network": "Study collaboration networks from communication artifacts.",
        "ai_opportunity": "Study which tasks are candidates for AI augmentation.",
    }
    lead = theme_instructions.get(theme, "Study the assigned HR research theme.")
    representation = preferred_representation or "any useful intermediate representation"
    joined_inputs = ", ".join(inputs) if inputs else "available inputs"
    return (
        f"{lead}\n"
        f"Objective: {objective}\n"
        f"Inputs: {joined_inputs}\n"
        f"Preferred representation: {representation}\n\n"
        f"{BASE_REQUIREMENTS}"
    )
