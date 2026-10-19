import re

def tokenize(text:str)->list[str]:
    normalized=text.lower()
    tokens=re.findall(r"\b\w+\b", normalized)
    return tokens

