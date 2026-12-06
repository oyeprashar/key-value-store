import hashlib
import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


class AesEncryption:
    SALT_SIZE = 16
    NONCE_SIZE = 12

    def derive_key(self, password: str, salt: bytes) -> bytes:
        return hashlib.scrypt(
            password.encode("utf-8"),
            salt=salt,
            n=2**17,
            r=8,
            p=1,
            maxmem=256 * 1024 * 1024,
            dklen=32,
        )

    def encrypt(self, password: str, value: str) -> bytes:
        salt = os.urandom(self.SALT_SIZE)
        nonce = os.urandom(self.NONCE_SIZE)
        aes_key = self.derive_key(password, salt)
        ciphertext = AESGCM(aes_key).encrypt(nonce, value.encode("utf-8"), None)
        return salt + nonce + ciphertext

    def decrypt(self, password: str, encrypted_value: bytes) -> str:
        nonce_end = self.SALT_SIZE + self.NONCE_SIZE
        salt = encrypted_value[:self.SALT_SIZE]
        nonce = encrypted_value[self.SALT_SIZE:nonce_end]
        ciphertext = encrypted_value[nonce_end:]
        aes_key = self.derive_key(password, salt)
        plaintext = AESGCM(aes_key).decrypt(nonce, ciphertext, None)
        return plaintext.decode("utf-8")