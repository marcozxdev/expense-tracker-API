from pydantic import BaseModel, ConfigDict
from typing import Optional
from enum import Enum
from datetime import date

class Category(str, Enum):
    comestibles = "comestibles"
    ocio = "ocio"
    electronica = "electronica"
    servicios_publicos = "servicios_publicos"
    ropa = "ropa"
    salud = "salud"
    otros = "otros"
    


class ResponseBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# --- USER ---
class UserCreate(BaseModel):
    name: str
    email: str
    password: str
        
    

class UserResponse(ResponseBase):
    # ¿qué le devuelves al cliente? (pista: nunca la contraseña)
    name: str
    email: str
    id: int

class LoginRequest(BaseModel):
    email: str
    password: str

class TokenResponse(ResponseBase):
    # ¿qué devuelves tras un login exitoso?
    token: str
    token_type: str = "bearer"

# --- EXPENSE ---
class ExpenseCreate(BaseModel):
    # campos requeridos para crear un gasto
    amount: float
    description: str
    category: Category
    date: date # formato YYYY-MM-DD
    
    

class ExpenseUpdate(BaseModel):
    # igual pero todos Optional
    amount: Optional[float] = None
    description: Optional[str] = None
    category: Optional[Category] = None
    dates: Optional[date] = None # formato YYYY-MM-DD

class ExpenseResponse(ResponseBase):
    id: int
    amount: float
    description: str
    category: Category
    date: date # formato YYYY-MM-DD
    user_id: int
    
