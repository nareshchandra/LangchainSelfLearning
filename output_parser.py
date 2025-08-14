from typing import Any, Dict, List
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

class Summary(BaseModel):
    summaary:str =Field(description="Summary")
    facts:List[str] = Field(description="List of facts about the person")

    def to_Dict(self) -> Dict[str, Any]:
        return {
            "summary": self.summaary,
            "facts": self.facts
        }
    
summary_parser = PydanticOutputParser(pydantic_object=Summary)