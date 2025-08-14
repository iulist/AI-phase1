import re
from collections import Counter
from pathlib import Path

def word_freq(path: str, top:int=20):
    text=Path(path).read_text(encoding="utf-8",errors="igonre").lower()
    tokens=re.findall(r"[a-zA-Z0-9א-ת]+",text)
    count=Counter(tokens)
    for word, n in count.most_common(top):
        print(f"{word:20} {n}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv)<2:
        print("Usage: python word_freq.py <file.txt> [topN]")
        raise SystemExit(1)
    word_freq(sys.argv[1], int(sys.argv[2] if len(sys.argv)>2 else 20))