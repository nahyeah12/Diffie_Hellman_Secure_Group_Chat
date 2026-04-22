class Attacker:
    def intercept(self, encrypted):
        # Attacker tries to modify message
        fake = encrypted[:-5] + b'abcde'
        return fake