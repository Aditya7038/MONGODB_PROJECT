from pydantic import BaseModel , Field
from typing import List , Dict, Annotated


# document format

class MongoDbSchema(BaseModel):
    user_id : int
    bio: Annotated[str,Field(examples=['AI engineer'])]
    interests: Annotated[list[str],Field(examples=[["AI Engineeer",'python']])]
    social_link:Annotated[Dict[str,str],Field(examples = [{'github' : 'https://github.com/username'}])]


#MongoDB itself accepts any document by default, as you saw with the missing fields.
#  It only enforces rules if you set up schema validation separately.
#FastAPI USE PYDANTIC TO  checks the data with the schema