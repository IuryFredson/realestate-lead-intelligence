from pydantic import BaseModel, EmailStr, Field


class LeadCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, max_length=30)
    source: str = Field(default="unknown", max_length=60)
    message: str | None = None


class LeadOut(BaseModel):
    id: int
    name: str
    email: str | None
    phone: str | None
    source: str
    message: str | None

    model_config = {"from_attributes": True}