from pydantic import BaseModel, ConfigDict, Field, field_validator


class CompanyBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1, max_length=160)
    website: str | None = Field(default=None, max_length=255)
    location: str | None = Field(default=None, max_length=160)
    notes: str | None = None


class CompanyCreate(CompanyBase):
    pass


class CompanyUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str | None = Field(default=None, min_length=1, max_length=160)
    website: str | None = Field(default=None, max_length=255)
    location: str | None = Field(default=None, max_length=160)
    notes: str | None = None

    @field_validator("name")
    @classmethod
    def name_not_null(cls, v: str | None) -> str | None:
        # Runs only when "name" is actually sent: {"name": null} must be rejected,
        # because the column is NOT NULL.
        if v is None:
            raise ValueError("name cannot be null")
        return v


class CompanyRead(CompanyBase):
    model_config = ConfigDict(from_attributes=True)

    id: int