from pydantic import BaseModel


class chatrequestmodel(BaseModel):
    user_message: str
    conv_id: int
  