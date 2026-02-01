class DebateEngine:
    def __init__(self, agents):
        self.agents = agents

    # ---------- PHASE 1: PROMPT GENERATION (kept) ----------
    def generate_thinking_prompts(self, topic):
        """
        Returns raw thinking prompts for inspection/debugging
        """
        return {
            agent.name: agent.think_prompt(topic)
            for agent in self.agents
        }

    # ---------- PHASE 2: THINK ----------
    def run_thinking_phase(self, topic):
        """
        Executes think() for each agent sequentially
        """
        thoughts = {}

        for agent in self.agents:
            print(f"\n--- {agent.name} THINKING ---")
            thoughts[agent.name] = agent.think(topic)

        return thoughts

    # ---------- PHASE 3: CRITIQUE ----------
    def run_critique_phase(self, topic, thoughts):
        """
        Each agent critiques all others
        """
        critiques = {}

        combined_thoughts = "\n".join(
            f"{name}:\n{output}" for name, output in thoughts.items()
        )

        for agent in self.agents:
            print(f"\n--- {agent.name} CRITIQUING ---")
            critiques[agent.name] = agent.critique(topic, combined_thoughts)

        return critiques

    # ---------- FULL PIPELINE ----------
    def run_debate(self, topic):
        thoughts = self.run_thinking_phase(topic)
        critiques = self.run_critique_phase(topic, thoughts)
        return thoughts, critiques
