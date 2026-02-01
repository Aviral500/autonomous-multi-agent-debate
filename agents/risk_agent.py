from agents.base_agent import BaseAgent

class RiskAgent(BaseAgent):
    def __init__(self):
        super().__init__("Risk Agent", "Risk Analyst", "Worst-case focus")
