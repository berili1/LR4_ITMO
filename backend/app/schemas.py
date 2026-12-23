import re
from pydantic import BaseModel, field_validator
class RegisterRequest(BaseModel):
    login: str
    password: str
    @field_validator("login")
    @classmethod
    def login_rules(cls, v):
        if not re.fullmatch(r"[A-Za-z0-9._-]{3,32}", v):
            raise ValueError("Логин: 3–32 символа; допустимы латиница, цифры, точка, дефис и подчёркивание")
        return v
    @field_validator("password")
    @classmethod
    def password_rules(cls, v):
        if len(v) < 8 or not re.search(r"[A-Z]",v) or not re.search(r"[a-z]",v) or not re.search(r"\d",v) or not re.search(r"[^A-Za-z0-9]",v):
            raise ValueError("Пароль должен содержать минимум 8 символов, заглавную и строчную буквы, цифру и спецсимвол")
        return v
