from google import genai
from google.genai import types
from pydantic import BaseModel

DEFAULT_MODEL = "gemini-2.5-flash"

def generate_structured_response(
    api_key: str,
    prompt: str,
    response_schema: type[BaseModel],
    model_name: str = DEFAULT_MODEL,
) -> str:
    if not api_key or not api_key.strip():
        raise ValueError("Gemini API Key belum diisi. Silakan masukkan API Key pada sidebar.")

    client = genai.Client(api_key=api_key.strip())
    response = client.models.generate_content(
        model=model_name,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=response_schema,
            temperature=0.3,
        ),
    )
    if not response.text:
        raise RuntimeError("Model AI tidak mengembalikan respons teks.")
    return response.text