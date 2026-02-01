from agents.base_agent import BaseAgent

class BoldAgent(BaseAgent):
    def __init__(self):
        super().__init__("Bold Agent", "Aggressive Strategist", "Over-optimism")
