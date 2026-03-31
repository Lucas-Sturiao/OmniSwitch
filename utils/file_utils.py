from pathlib import Path

def get_extension(path: str) -> str:
    return Path(path).suffix.lower()

def stem(path: str) -> str:
    return Path(path).stem

def ensure_extension(path: str, ext: str) -> str:
    p = Path(path)
    return str(p.with_suffix(ext))