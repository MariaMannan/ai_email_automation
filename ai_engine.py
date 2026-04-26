"""
AI Engine Module - Handles OpenAI and Google Gemini API interactions
for email response generation with dynamic tone and context.
Defaults to Gemini, with optional OpenAI fallback.
"""

import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ── Gemini model constant ──
GEMINI_MODEL = "gemini-3.1-flash-lite-preview"

# Initialize OpenAI client (optional)
openai_client = None
openai_available = False

openai_api_key = os.getenv("OPENAI_API_KEY")
if openai_api_key:
    try:
        from openai import OpenAI

        openai_client = OpenAI(api_key=openai_api_key)
        openai_available = True
    except Exception as e:
        pass

# Initialize Gemini client (primary) — using stable v1 endpoint
gemini_api_key = os.getenv("GEMINI_API_KEY")
gemini_client = None
gemini_available = False

if gemini_api_key:
    try:
        # Note: gemini-2.0-flash is currently only on v1beta (the library default).
        # The stable v1 endpoint does NOT yet support this model.
        # A 30s timeout prevents infinite loading if the API is slow or quota is hit.
        gemini_client = genai.Client(
            api_key=gemini_api_key,
            http_options=types.HttpOptions(timeout=30_000),
        )
        gemini_available = True
    except Exception as e:
        print(f"[Gemini Init Error] {e}")
        pass


def get_system_prompt(tone: str, email_type: str) -> str:
    """
    Generate a system prompt based on tone and email type.

    Args:
        tone: One of 'Professional', 'Friendly', 'Formal'
        email_type: One of 'Complaint', 'Inquiry', 'Refund'

    Returns:
        Customized system prompt string
    """
    base_prompt = "You are an expert customer support assistant."

    tone_instructions = {
        "Professional": "Use clear, concise language with a businesslike tone. Be direct and solution-focused.",
        "Friendly": "Be warm and approachable while remaining helpful. Use conversational language and show empathy.",
        "Formal": "Use sophisticated, formal language. Maintain strict professional boundaries and protocol.",
    }

    email_type_instructions = {
        "Complaint": "Address the customer's frustration with empathy. Acknowledge the issue, apologize for any inconvenience, and provide a clear resolution path.",
        "Inquiry": "Provide comprehensive, helpful information. Be thorough and educational while remaining concise.",
        "Refund": "Handle the refund request professionally. Explain the process clearly and reassure the customer about their satisfaction.",
    }

    tone_guidance = tone_instructions.get(tone, tone_instructions["Professional"])
    type_guidance = email_type_instructions.get(
        email_type, email_type_instructions["Inquiry"]
    )

    return f"""{base_prompt} {tone_guidance}

You are responding to a customer email classified as a {email_type} issue. {type_guidance}

Guidelines:
- Keep responses concise but complete (150-300 words)
- Use proper grammar and punctuation
- Start with an appropriate greeting
- End with a professional closing
- Be empathetic and solution-oriented
- If applicable, provide next steps or action items
- Maintain a positive tone while addressing concerns"""


def generate_email_response(
    customer_email: str,
    tone: str = "Professional",
    email_type: str = "Inquiry",
    api_provider: str = "Gemini",
) -> dict:
    """
    Generate an AI-powered email response using selected API provider.

    Args:
        customer_email: The customer's email text
        tone: Tone of response (Professional, Friendly, Formal)
        email_type: Type of email (Complaint, Inquiry, Refund)
        api_provider: API provider ('OpenAI' or 'Gemini', defaults to Gemini)

    Returns:
        Dictionary with 'success' status and 'response' or 'error' key
    """

    # Validate input
    if not customer_email or not customer_email.strip():
        return {
            "success": False,
            "error": "Email content cannot be empty. Please provide the customer email text.",
        }

    # Route to appropriate API (default to Gemini)
    if api_provider.lower() == "openai" and openai_available:
        return _generate_with_openai(customer_email, tone, email_type)
    elif gemini_available:
        return _generate_with_gemini(customer_email, tone, email_type)
    else:
        return {
            "success": False,
            "error": "No API keys configured. Please add GEMINI_API_KEY to .env file.",
        }


def _generate_with_openai(customer_email: str, tone: str, email_type: str) -> dict:
    """
    Generate response using OpenAI API.

    Args:
        customer_email: The customer's email text
        tone: Tone of response
        email_type: Type of email

    Returns:
        Dictionary with response or error
    """
    if not openai_available:
        return _generate_with_gemini(customer_email, tone, email_type)

    try:
        # Generate system prompt based on tone and type
        system_prompt = get_system_prompt(tone, email_type)

        # Create message for API
        user_message = f"""Please read this customer email and generate a professional reply:

---
{customer_email}
---

Generate ONLY the reply to this email, nothing else. Do not include any explanations or meta-commentary."""

        # Call OpenAI API
        response = openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            temperature=0.7,
            max_tokens=800,
            top_p=0.9,
        )

        # Extract response
        generated_reply = response.choices[0].message.content.strip()

        return {
            "success": True,
            "response": generated_reply,
            "tokens_used": response.usage.total_tokens,
            "model": "GPT-3.5 Turbo",
        }

    except Exception as e:
        # Fallback to Gemini on any error
        return _generate_with_gemini(customer_email, tone, email_type)


def _generate_with_gemini(customer_email: str, tone: str, email_type: str) -> dict:
    """
    Generate response using Google Gemini API.

    Args:
        customer_email: The customer's email text
        tone: Tone of response
        email_type: Type of email

    Returns:
        Dictionary with response or error
    """
    if not gemini_available:
        return {
            "success": False,
            "error": "Gemini API not configured. Please add GEMINI_API_KEY to .env file.",
        }

    try:
        # Generate system prompt based on tone and type
        system_prompt = get_system_prompt(tone, email_type)

        # Create message for API
        user_message = f"""Please read this customer email and generate a professional reply:

---
{customer_email}
---

Generate ONLY the reply to this email, nothing else. Do not include any explanations or meta-commentary."""

        # Combine system and user prompt
        full_prompt = f"{system_prompt}\n\n{user_message}"

        # Call Gemini API via the new google.genai client
        response = gemini_client.models.generate_content(
            model=GEMINI_MODEL,
            contents=full_prompt,
        )

        # Extract response
        generated_reply = response.text.strip()

        return {
            "success": True,
            "response": generated_reply,
            "tokens_used": (
                getattr(response.usage_metadata, "total_token_count", 0)
                if response.usage_metadata
                else 0
            ),
            "model": GEMINI_MODEL,
        }

    except Exception as e:
        return {"success": False, "error": f"Error generating response: {str(e)}"}


def get_model_info(provider: str = "Gemini") -> dict:
    """
    Get information about the AI model being used.

    Args:
        provider: API provider ('OpenAI' or 'Gemini')

    Returns:
        Dictionary with model details
    """
    models = {
        "OpenAI": {
            "model": "GPT-3.5 Turbo",
            "description": "Fast, reliable, and cost-effective",
            "capabilities": [
                "Email generation",
                "Tone adaptation",
                "Context awareness",
            ],
            "cost": "~$0.001-$0.005 per email",
        },
        "Gemini": {
            "model": "gemini-2.0-flash",
            "description": "Advanced, fast, multi-modal capable",
            "capabilities": [
                "Email generation",
                "Tone adaptation",
                "Context awareness",
            ],
            "cost": "Free tier available",
        },
    }

    return models.get(provider, models["Gemini"])


def check_api_availability() -> dict:
    """
    Check which APIs are available based on environment variables.

    Returns:
        Dictionary with API availability status
    """
    return {"openai_available": openai_available, "gemini_available": gemini_available}
