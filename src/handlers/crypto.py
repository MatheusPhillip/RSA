from typing import Any

def encrypt(message: int, public_key: tuple[int]) -> int:
    coprime, n = public_key
    return pow(message, coprime, n)

def decrypt(cipher: int, private_key: tuple[int]) -> int:
    mod_inverse_coprime, n = private_key
    return pow(cipher, mod_inverse_coprime, n)