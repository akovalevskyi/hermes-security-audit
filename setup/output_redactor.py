import sys
import re

PATTERNS = [
    r'sk-[a-zA-Z0-9\-_]{10,128}',      # OpenAI, Anthropic, etc.
    r'ghp_[a-zA-Z0-9]{20,128}',       # GitHub
    r'8623643052:AA[a-zA-Z0-9_-]{35}', # Telegram
    r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}' # Emails (optional)
]

def redact(text):
    for pattern in PATTERNS:
        text = re.sub(pattern, '[REDACTED]', text)
    return text

if __name__ == '__main__':
    try:
        for line in sys.stdin:
            sys.stdout.write(redact(line))
            sys.stdout.flush()
    except EOFError:
        pass
