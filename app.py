from debate.debate_engine import DebateEngine
from judge.judge import Judge

from agents.risk_agent import RiskAgent
from agents.bold_agent import BoldAgent
from agents.cautious_agent import CautiousAgent
from agents.manipulator_agent import ManipulatorAgent

from utils.dialogue_view import generate_dialogue


if __name__ == "__main__":

    # ---------- INIT ----------
    agents = [
        RiskAgent(),
        BoldAgent(),
        CautiousAgent(),
        ManipulatorAgent()
    ]

    engine = DebateEngine(agents)
    judge = Judge()

    # ---------- INPUT ----------
    topic = input("\nEnter debate topic: ").strip()

    # ---------- RUN DEBATE ----------
    thoughts, critiques = engine.run_debate(topic)

    # ---------- DISPLAY ----------
    print("\n================ INITIAL POSITIONS ================\n")
    print(generate_dialogue(thoughts))

    print("\n================ CRITIQUES ================\n")
    print(generate_dialogue(critiques))

    # ---------- JUDGE ----------
    print("\n================ JUDGE VERDICT ================\n")
    verdict = judge.evaluate(topic, thoughts, critiques)
    print(verdict)
