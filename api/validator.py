from pydantic import BaseModel, Field
from typing_extensions import Annotated

class Movie(BaseModel):
    title: Annotated[str,Field(...,min_length=1,description="Movie title used for recommendation",example="Inception")]
