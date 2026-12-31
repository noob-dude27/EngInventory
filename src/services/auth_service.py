import hashlib
import secrets
import hmac

class AuthService:
    def hash_password(self, password):
        salt = secrets.token_bytes(16)
        hashed = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf=8"),
            salt,
            600_000
            )
        
        return salt.hex() + ":" + hashed.hex()

    def verify_password(self, password, stored_hash):
        try:
            salt_hex, hash_hex = stored_hash.split(":")
            salt = bytes.fromhex(salt_hex)

            new_hash = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode("utf=8"),
                salt,
                600_000
            )

            return hmac.compare_digest(
                new_hash.hex(),
                hash_hex
            )
        except (ValueError, TypeError):
            return False


if __name__ == "__main__":
    pass