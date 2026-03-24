from passlib.context import CryptContext

pWd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str):
    return pWd_context.hash(password)

def verify(plain_password, hashed_password):
    return pWd_context.verify(plain_password, hashed_password)