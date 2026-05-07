from pydantic import BaseModel

class MessageResponse(BaseModel):
    #базовый ответ с сообщением
    message: str
    success: bool = True