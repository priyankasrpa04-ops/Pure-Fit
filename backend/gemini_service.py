import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

_api_key = os.getenv("GOOGLE_API_KEY")
if _api_key:
    genai.configure(api_key=_api_key)
else:
    print("Error: API Key not found in .env file.")


def is_api_configured() -> bool:
    return bool(os.getenv("GOOGLE_API_KEY"))


def get_gemini_response(prompt: str, image_data=None) -> str:
    model = genai.GenerativeModel("gemini-2.5-flash")

    try:
        if image_data:
            response = model.generate_content([prompt, image_data[0]])
        else:
            response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"⚠️ API Error: {str(e)}. Please check your API key and internet connection."


def input_image_setup(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()
        return [{"mime_type": uploaded_file.type, "data": bytes_data}]
    return None
