from crypto_utils import *

class User:
    def __init__(self, name):
        self.name = name

        self.dh_private, self.dh_public = generate_dh_keys()
        self.rsa_private, self.rsa_public = generate_rsa_keys()

        self.shared_keys = {}

    def establish_key(self, other):
        key = generate_shared_key(self.dh_private, other.dh_public)
        self.shared_keys[other.name] = key

    def send(self, receiver, msg):
        key = self.shared_keys[receiver.name]

        encrypted = encrypt(key, msg)
        signature = sign(self.rsa_private, encrypted)

        return encrypted, signature

    def receive(self, sender, encrypted, signature):
        key = self.shared_keys[sender.name]

        if not verify(sender.rsa_public, encrypted, signature):
            return "⚠️ Message tampered! MITM detected."

        return decrypt(key, encrypted)