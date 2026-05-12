# OCR Receipt to JSON Parser

## Objective
When extracting unstructured data (like OCR text from a messy receipt) using an LLM, the raw output is often unreliable. AI systems return dirty JSON, strings instead of floats, or incorrectly formatted dates.

To solve this, we use **Structured Outputs** combined with **Pydantic** models to enforce strict schema validation.

Your task is to build the Pydantic data structures for a Receipt parsing application.

## Instructions
1. Open `parser.py`.
2. Define an `Item` model with `name` (str) and `price` (float).
3. Define a `Receipt` model with `merchant_name` (str), `date` (datetime), `total_amount` (float), and `items` (List[Item]).
4. **The Twist:** Your `total_amount` field might receive strings with dollar signs (e.g., `"$25.00"`). Write a Pydantic `@field_validator` to strip out the dollar sign so Pydantic can safely convert it to a float.
5. Run tests using `pytest` to verify your implementation.

*(Note: In a real app, you would pass this Pydantic class directly into the OpenAI SDK or the `instructor` library, but for this GitHub challenge we are solely testing your schema validation).*

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_parser.py
```
