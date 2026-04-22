import os
import base64
from cryptography.hazmat.primitives.asymmetric import dh, rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

# DH parameters
parameters = dh.generate_parameters(generator=2, key_size=2048)

def generate_dh_keys():
    private = parameters.generate_private_key()
    public = private.public_key()
    return private, public

def generate_shared_key(private_key, peer_public_key):
    shared_key = private_key.exchange(peer_public_key)

    derived_key = HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=None,
        info=b'chat'
    ).derive(shared_key)

    return Fernet(base64.urlsafe_b64encode(derived_key))

# Encryption
def encrypt(key, msg):
    return key.encrypt(msg.encode())

def decrypt(key, cipher):
    return key.decrypt(cipher).decode()

# RSA for authentication
def generate_rsa_keys():
    private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    return private, private.public_key()

def sign(private_key, message):
    return private_key.sign(
        message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

def verify(public_key, message, signature):
    try:
        public_key.verify(
            signature,
            message,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return True
    except:
        return False