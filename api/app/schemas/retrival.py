from pydantic import BaseModel, Field

class Source(BaseModel):
    source:str = Field(Default="unkown", description="")
    page:int | None = Field(description="")
    score: float = Field(description="") 