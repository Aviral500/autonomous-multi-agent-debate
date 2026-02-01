from utils.llm import run_llm


class Judge:
    def __init__(self):
        self.name = "Judge"

    def judge_prompt(self, topic, thoughts, critiques):
        thoughts_text = "\n".join(
            f"{agent}:\n{output}" for agent, output in thoughts.items()
        )

        critiques_text = "\n".join(
            f"{agent}:\n{output}" for agent, output in critiques.items()
        )

        return f"""
You are the neutral Judge.
You do NOT argue or take sides.

Topic:
{topic}

----------------
AGENT THOUGHTS:
----------------
{thoughts_text}

----------------
AGENT CRITIQUES:
----------------
{critiques_text}

IMPORTANT:
Respond ONLY in the format below.

FORMAT:
SUMMARY:
(What this debate was really about)

STRONGEST ARGUMENTS:
- Agent Name: reason
- Agent Name: reason

WEAKEST REASONING:
- Agent Name: explanation

UNCERTAINTY LEVEL:
(Low / Medium / High)

NO GOOD OPTION?
(Yes / No + short explanation)

FINAL SYNTHESIS:
(A balanced, human-readable conclusion)
"""

    def evaluate(self, topic, thoughts, critiques):
        """
        Runs the judge prompt through the LLM
        """
        prompt = self.judge_prompt(topic, thoughts, critiques)
        return run_llm(prompt)
