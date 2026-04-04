class MonitorAgent:
    def __init__(self, name="Monitor"):
        self.name = name

    def observe(self, agent):
        print(f"\n[MONITOR] Observing {agent.name}")
        if hasattr(agent, "performance"):
            if agent.performance < 2:
                print("Low performance detected!")
            else:
                print("Performance acceptable")

    def enforce(self, agent):
        print(f"[MONITOR] Enforcing rules on {agent.name}")
        if agent.state == "idle":
            agent.state = "active"
