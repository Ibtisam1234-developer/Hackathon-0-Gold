import os
import json
import time

class CircuitBreaker:
    def __init__(self, service_name):
        self.service_name = service_name
        self.state_file = "Vault/circuit_breaker_state.json"
        self.failure_threshold = 5
        self.reset_timeout = 900 # 15 minutes

    def record_failure(self):
        state = self._load_state()
        state[self.service_name]["failures"] = state[self.service_name].get("failures", 0) + 1
        state[self.service_name]["last_failure"] = time.time()
        self._save_state(state)

    def record_success(self):
        state = self._load_state()
        state[self.service_name]["failures"] = 0
        self._save_state(state)

    def is_open(self):
        state = self._load_state()
        failures = state[self.service_name].get("failures", 0)
        last_failure = state[self.service_name].get("last_failure", 0)

        if failures >= self.failure_threshold:
            if time.time() - last_failure < self.reset_timeout:
                return True
            else:
                # Reset if timeout passed (half-open behavior)
                return False
        return False

    def _load_state(self):
        if not os.path.exists(self.state_file):
            return {self.service_name: {"failures": 0, "last_failure": 0}}
        with open(self.state_file, "r") as f:
            return json.load(f)

    def _save_state(self, state):
        with open(self.state_file, "w") as f:
            json.dump(state, f)
