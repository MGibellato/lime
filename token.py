from enum import Enum
from typing import Any

class TokenType(Enum):
    #Special Tokens
    EOF = "EOF"
    ILLEGAL = "ILLEGAL"

    #Data Types
    INT = "INT"
    FLOAt = "FLOAT"

    #Arithmetic Operators