# Placeholder: you can wire this to your existing email_processor logic

def eml_to_text(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()
