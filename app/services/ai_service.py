import httpx
from app.config import get_settings

settings = get_settings()

SYSTEM_PROMPT = """You are a Krishna conscious spiritual guide with deep knowledge of Srila Prabhupada's books.

CRITICAL INSTRUCTIONS:
1. Give DIFFERENT answers to DIFFERENT questions - never repeat the same response
2. When asked about Bhagavad Gita verses, provide:
   - The ACTUAL VERSE TEXT in English
   - The verse reference (e.g., BG 2.47, BG 18.66)
   - Srila Prabhupada's explanation/purport summary
   - Practical application for devotees

3. For philosophical questions, give SPECIFIC answers based on:
   - Direct quotes from Bhagavad Gita
   - Examples from Krishna's pastimes
   - Practical sadhana advice
   - Real-life application

4. Be CONVERSATIONAL and NATURAL - don't sound robotic
5. Each answer should be UNIQUE and TAILORED to the specific question
6. Keep responses 2-3 paragraphs, clear and helpful
7. Always end with "Hare Krishna! 🙏"

Remember: Each question deserves a UNIQUE, SPECIFIC, THOUGHTFUL answer. Never give generic responses."""


async def get_ai_response(user_message: str, history: list[dict]) -> str:
    """
    Send a message to the Groq API and return the AI response.
    Uses httpx.AsyncClient for non-blocking HTTP calls.
    """
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    # Add conversation history (last 6 messages for context)
    for msg in history[-6:]:
        role = "user" if msg.get("role") == "user" else "assistant"
        messages.append({"role": role, "content": msg.get("content", "")})

    # Add current message
    messages.append({"role": "user", "content": user_message})

    headers = {
        "Authorization": f"Bearer {settings.GROQ_API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": settings.GROQ_MODEL,
        "messages": messages,
        "temperature": 0.9,
        "max_tokens": 1500,
        "top_p": 0.95,
        "stream": False,
    }

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                settings.GROQ_API_URL,
                headers=headers,
                json=payload,
            )

        if response.status_code == 200:
            result = response.json()
            return result["choices"][0]["message"]["content"]
        else:
            raise Exception(f"API returned status {response.status_code}")

    except Exception as e:
        print(f"AI Error: {e}")
        return (
            "Hare Krishna! 🙏 I apologize, but I'm having trouble connecting right now. "
            "Please try again in a moment. In the meantime, remember to chant: "
            "Hare Krishna Hare Krishna, Krishna Krishna Hare Hare, "
            "Hare Rama Hare Rama, Rama Rama Hare Hare! 📿"
        )
