from utils.llm import run_llm


class BaseAgent:
    def __init__(self, name, role, bias):
        self.name = name
        self.role = role
        self.bias = bias

    def think_prompt(self, topic):
        return f"""
You are the {self.name}.

Role: {self.role}
Bias: {self.bias}

Rules:
- Think independently
- Do not agree by default
- Attack assumptions from your bias

IMPORTANT:
Respond ONLY in the format below.

FORMAT:
STANCE: (Strongly For / Against / Conditional)

KEY POINTS:
- Point 1 (short, clear)
- Point 2
- Point 3

CRITIQUE OF COMMON ASSUMPTION:
(One short paragraph)

BOTTOM LINE:
(One sentence)

Topic:
{topic}
"""

    def critique_prompt(self, topic, others):
        return f"""
You are the {self.name}.

Others argued:
{others}

Rules:
- Do not agree unless unavoidable
- Challenge logic and assumptions

IMPORTANT:
Respond ONLY in the format below.

FORMAT:
MAIN DISAGREEMENT:
(one sentence)

WHY OTHERS ARE WRONG:
- Reason 1
- Reason 2

RISK THEY IGNORED:
(one short paragraph)

Topic:
{topic}
"""

    def think(self, topic):
        """
        Main debate response
        """
        prompt = self.think_prompt(topic)
        return run_llm(prompt)

    def critique(self, topic, others):
        """
        Critique phase response
        """
        prompt = self.critique_prompt(topic, others)
        return run_llm(prompt)
