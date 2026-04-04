from agents.base_agent import BaseAgent
import random

class LearningAgent(BaseAgent):
    def __init__(self, name):
        super().__init__(name)
        self.performance = 0

    def learn(self):
        gain = random.randint(1, 3)
        self.performance += gain
        print(f"[LEARNING] {self.name} improved by {gain}")

    def reflect(self):
        print(f"\n[REFLECTION] {self.name} (Performance Based)")
        if self.performance < 3:
            self.state = "learning"
        elif self.performance < 6:
            self.state = "improving"
        else:
            self.state = "optimized"
