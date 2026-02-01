from agents.base_agent import BaseAgent

class CautiousAgent(BaseAgent):
    def __init__(self):
        super().__init__("Cautious Agent", "Conservative Planner", "Risk aversion")
