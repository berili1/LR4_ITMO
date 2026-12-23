from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from .config import ARGON2_TIME_COST, ARGON2_MEMORY_COST, ARGON2_PARALLELISM
hasher = PasswordHasher(time_cost=ARGON2_TIME_COST, memory_cost=ARGON2_MEMORY_COST, parallelism=ARGON2_PARALLELISM)
def hash_password(password: str) -> str: return hasher.hash(password)
def verify_password(encoded: str, password: str) -> bool:
    try: return hasher.verify(encoded, password)
    except VerifyMismatchError: return False
