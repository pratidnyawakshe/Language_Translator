
import requests
from deep_translator import GoogleTranslator
from deep_translator.exceptions import TooManyRequests


def translate_with_mymemory(text, source, target):
    """Fallback translation using MyMemory API."""

    if source == "auto":
        raise Exception("Automatic language detection is unavailable in fallback mode.")

    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source}|{target}"
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()

    if data.get("responseStatus") != 200:
        raise Exception("MyMemory service limit reached or translation unavailable.")

    translated = data.get("responseData", {}).get("translatedText", "")

    if not translated or translated.strip().lower() == text.strip().lower():
        raise Exception("No valid translation returned.")

    return translated


def translate_text(text, source_language, target_language):

    if not text or not text.strip():
        return "Please enter some text to translate."

    if source_language == target_language:
        return "Source and target languages must be different."

    # First attempt: Google Translator
    try:
        return GoogleTranslator(
            source=source_language,
            target=target_language
        ).translate(text.strip())

    except Exception:
        pass

    # Second attempt: MyMemory
    try:
        return translate_with_mymemory(
            text.strip(),
            source_language,
            target_language
        )

    except Exception:
        return (
            "Both translation services are temporarily unavailable. "
            "Please try again later."
        )
