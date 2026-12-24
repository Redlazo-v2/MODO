from pydantic import BaseModel


class WebhookRequest(BaseModel):
    client_id: str
    user_id: str
    conversacion_id: str
    message: str


class WebhookResponse(BaseModel):
    conversacion_id: str
    status: str
    response: str | None = None


class GetResponseOut(BaseModel):
    conversacion_id: str
    response: str | None
    status: str


class ClientCreate(BaseModel):
    client_id: str
    nombre: str
    system_prompt: str = ""
    modelo: str = "openai/gpt-6-luna"
    tools_config: dict | None = None


class ClientOut(BaseModel):
    client_id: str
    nombre: str
    system_prompt: str
    modelo: str
    tools_config: dict | None

    model_config = {"from_attributes": True}
