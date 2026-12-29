"""MkDocs hook: ``lang: en`` in a page's front matter sets that page's ``<html lang>``.

The Material theme only knows one language for the whole site.
"""


def on_post_page(output: str, *, page, config) -> str:
    lang = page.meta.get("lang")
    if not lang:
        return output
    default = config.theme["language"]
    return output.replace(f'<html lang="{default}"', f'<html lang="{lang}"', 1)
