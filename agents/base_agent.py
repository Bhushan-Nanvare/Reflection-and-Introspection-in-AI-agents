class BaseAgent:
    def __init__(self, name):
        self.name = name
        self.state = "idle"
        self.memory = []

    def act(self):
        action = f"{self.name} acting in state: {self.state}"
        print(f"[ACTION] {action}")
        self.memory.append(action)

    def introspect(self):
        print(f"\n[INTROSPECTION] {self.name}")
        print(f"State: {self.state}")
        print(f"Memory Size: {len(self.memory)}")

    def reflect(self):
        print(f"\n[REFLECTION] {self.name}")
        if self.state == "idle":
            self.state = "active"
        elif self.state == "active":
            self.state = "learning"
        else:
            self.state = "optimized"
