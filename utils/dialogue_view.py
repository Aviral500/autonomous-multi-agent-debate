def generate_dialogue(agent_responses):
    """
    Converts agent responses into a plain-text,
    human-readable dialogue format.
    """

    dialogue_lines = []

    for agent, response in agent_responses.items():
        lines = response.split("\n")

        # Find the first meaningful human sentence
        for line in lines:
            clean = line.strip()

            # Skip headers and structured markers
            if not clean:
                continue
            if clean.startswith((
                "STANCE",
                "KEY POINTS",
                "-",
                "CRITIQUE",
                "BOTTOM LINE",
                "EMOTIONAL ARGUMENT",
                "PRESSURE TACTIC"
            )):
                continue

            dialogue_lines.append(f'[{agent}]: "{clean}"')
            break  # only one line per agent

    return "\n".join(dialogue_lines)
