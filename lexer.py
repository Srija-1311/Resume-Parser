# lexer.py
import re
from collections import namedtuple
from rapidfuzz import fuzz, process

Token = namedtuple('Token', ['type', 'value', 'line', 'col'])

# ---------- Possible section headers ----------
POSSIBLE_HEADERS = [
    "education", "experience", "projects", "skills",
    "contact", "certifications", "achievements", "summary"
]

def is_probable_section_header(line):
    """Detect if a line looks like a section header using fuzzy matching."""
    text = line.strip().lower().rstrip(':')
    if not text or len(text.split()) > 4:
        return None
    match, score, _ = process.extractOne(text, POSSIBLE_HEADERS, scorer=fuzz.partial_ratio)
    if score >= 80:  # similarity threshold
        return match.title()
    return None

# ---------- Regexes for inline tokens ----------
EMAIL_RE = re.compile(r'[\w\.-]+@[\w\.-]+')
PHONE_RE = re.compile(r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}')

def simple_tokenize(text):
    """
    Reads resume text line by line and yields Token(type, value, line_no, col).
    """
    lines = text.splitlines()
    for lineno, line in enumerate(lines, start=1):
        # --- Detect fuzzy section header ---
        header_guess = is_probable_section_header(line)
        if header_guess:
            yield Token('SECTION_HEADER', header_guess, lineno, 1)
            continue

        # --- Extract EMAIL / PHONE inline ---
        for em in EMAIL_RE.finditer(line):
            yield Token('EMAIL', em.group(0), lineno, em.start()+1)
        for ph in PHONE_RE.finditer(line):
            yield Token('PHONE', ph.group(0), lineno, ph.start()+1)

        # --- Bullet lines ---
        if re.match(r'^\s*[\-\*\•\u2022]\s+', line):
            yield Token('BULLET_LINE', line.strip(), lineno, 1)
            continue

        # --- All-caps line (probable name / heading) ---
        if re.match(r'^[A-Z][A-Z0-9\s\-\&]{3,}$', line.strip()):
            yield Token('ALLCAPS_LINE', line.strip().title(), lineno, 1)
            continue

        # --- Normal text or blank line ---
        if line.strip():
            yield Token('TEXT', line.strip(), lineno, 1)
        else:
            yield Token('NEWLINE', '', lineno, 1)
