from agents.learning_agent import LearningAgent
from agents.monitor_agent import MonitorAgent
from agents.coordinator_agent import CoordinatorAgent

agent1 = LearningAgent("Agent-A")
agent2 = LearningAgent("Agent-B")

monitor = MonitorAgent()

system = CoordinatorAgent([agent1, agent2])

for i in range(3):
    print(f"\n--- Cycle {i+1} ---")
    system.run_cycle()

    monitor.observe(agent1)
    monitor.enforce(agent1)

    monitor.observe(agent2)
    monitor.enforce(agent2)
