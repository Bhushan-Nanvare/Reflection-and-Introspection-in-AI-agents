class CoordinatorAgent:
    def __init__(self, agents):
        self.agents = agents

    def run_cycle(self):
        print("\n===== SYSTEM CYCLE START =====")

        for agent in self.agents:
            agent.act()

        for agent in self.agents:
            if hasattr(agent, "learn"):
                agent.learn()

        for agent in self.agents:
            agent.reflect()

        for agent in self.agents:
            agent.introspect()

        print("===== SYSTEM CYCLE END =====\n")
