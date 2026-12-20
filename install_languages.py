
import argostranslate.package
import argostranslate.translate

def install_language(source_code, target_code):
    installed = argostranslate.translate.get_installed_languages()

    source = next((x for x in installed if x.code == source_code), None)
    target = next((x for x in installed if x.code == target_code), None)

    if source and target and source.get_translation(target):
        return

    packages = argostranslate.package.get_available_packages()

    package = next(
        (p for p in packages
         if p.from_code == source_code and p.to_code == target_code),
        None
    )

    if package:
        path = package.download()
        argostranslate.package.install_from_path(path)


def setup_languages():
    install_language("en", "hi")
    install_language("en", "bn")
