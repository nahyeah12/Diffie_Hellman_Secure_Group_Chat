class Attacker:
    def intercept(self, encrypted_message):
        print("Eve intercepted message!")
        # Try to modify message
        return encrypted_message  # can't decrypt or modify properly