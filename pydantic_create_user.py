from pydantic import BaseModel, EmailStr, Field


class BaseUserSchema(BaseModel):
    """
    Базовая модель пользователя.
    """
    email: EmailStr
    last_name: str = Field(alias="lastName")
    first_name: str = Field(alias="firstName")
    middle_name: str = Field(alias="middleName")
    phone_number: str = Field(alias="phoneNumber")


class UserSchema(BaseUserSchema):
    """
    Модель пользователя.
    """
    id: str


class CreateUserRequestSchema(BaseUserSchema):
    """
    Модель запроса создания пользователя.
    """


class CreateUserResponseSchema(BaseModel):
    """
    Модель ответа создания пользователя.
    """
    user: UserSchema
