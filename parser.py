# pyrefly: ignore [missing-import]
from pydantic import BaseModel, field_validator
from typing import List
from datetime import datetime

# TODO: Define the Item model
# fields: name (str), price (float)


# TODO: Define the Receipt model
# fields: merchant_name (str), date (datetime), total_amount (float), items (List[Item])
# Hint: You will need a @field_validator('total_amount', mode='before') to strip the '$' sign before Pydantic converts it to a float.


def parse_receipt_with_llm(ocr_text: str) -> BaseModel:
    """
    (Optional) In a real app, you would pass `ocr_text` to an LLM 
    using instructor or OpenAI structured outputs.
    
    Example:
    client.chat.completions.create(
        model="gpt-4o",
        response_format=Receipt,
        messages=[{"role": "user", "content": ocr_text}]
    )
    """
    pass
