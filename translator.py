
import argostranslate.translate

from config import LANGUAGES


def translate_text(text, source_language, target_language):

    if not text or not text.strip():
        return "Please enter text to translate."

    # Accept both language names and language codes
    source_code = LANGUAGES.get(source_language, source_language)
    target_code = LANGUAGES.get(target_language, target_language)

    if source_code == target_code:
        return "Please select different source and target languages."

    installed_languages = argostranslate.translate.get_installed_languages()

    source = next(
        (lang for lang in installed_languages if lang.code == source_code),
        None
    )

    target = next(
        (lang for lang in installed_languages if lang.code == target_code),
        None
    )

    if source is None or target is None:
        return "Required offline language model is not installed."

    translation = source.get_translation(target)

    if translation is None:
        return f"Offline model unavailable for {source_code} to {target_code}."

    try:
        return translation.translate(text)
    except Exception as error:
        return f"Translation failed: {error}"
