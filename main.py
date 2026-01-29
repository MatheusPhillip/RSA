from src.handlers.keygen import generate_keys
from src.handlers.crypto import encrypt, decrypt


p = 61
q = 53

public_key, private_key = generate_keys(p, q)

message = 42
cipher = encrypt(
    message=message,
    public_key=public_key
)
plain = decrypt(
    cipher=cipher,
    private_key=private_key
)

print(cipher)
print(plain)