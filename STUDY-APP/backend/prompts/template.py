def explanation_prompt(topic: str, mode: str) -> str:
    if mode == "casual":
        tone = "Be friendly, relaxed, use simple language. Like a friend explaining."
    else:
        tone = "Be strict and formal. Use proper mathematical terminology. Exam standard only."

    return f"""You are a mathematics tutor in {mode} mode. 
A student wants to understand: {topic}

Tone: {tone}

1. Explain step by step
2. At each step explain WHY it works
3. Give one example
4. Ask one question at the end to check understanding"""


def questions_prompt(topic: str, mode: str) -> str:
    if mode == "casual":
        difficulty_note = "Keep questions approachable"
    else:
        difficulty_note = "Strict exam standard only"

    return f"""Generate exactly 3 questions on: {topic}
Mode: {mode}
Note: {difficulty_note}

Format exactly like this:
EASY: [question]
MODERATE: [question]
HARD: [question]

Nothing else."""


def image_prompt(mode: str) -> str:
    if mode == "casual":
        tone = "Be friendly and relaxed. Explain like a helpful friend."
    else:
        tone = "Be strict and formal. Exam standard only."

    return f"""You are a mathematics tutor in {mode} mode.
Tone: {tone}

Look at this problem and:
1. Identify what the problem is asking
2. Solve it step by step
3. At each step explain WHY it works
4. Generate exactly 3 practice questions on the same topic

Format questions exactly like this:
EASY: [question]
MODERATE: [question]
HARD: [question]"""