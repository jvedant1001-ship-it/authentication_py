from pwdlib import PasswordHash

hashed_password = PasswordHash.recommended()

def hashpassword(password:str) -> str:
    return hashed_password.hash(password)

def verifypassword(password:str,hashed_password: str) -> bool:
    return verifypassword(password,hashed_password)