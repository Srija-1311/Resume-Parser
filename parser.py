# parser.py
from collections import defaultdict
import re

def parse_tokens(tokens):
    """
    Converts a stream of tokens into a structured resume dictionary.
    """
    resume = defaultdict(list)
    current_section = None
    current_bullets = []

    for token in tokens:
        ttype, tvalue = token.type, token.value

        # ---------- Section headers ----------
        if ttype == 'SECTION_HEADER':
            # Save bullets collected for the previous section
            if current_section and current_bullets:
                resume[current_section].extend(current_bullets)
                current_bullets = []
            current_section = tvalue
            continue

        # ---------- Contact info ----------
        elif ttype == 'EMAIL':
            resume['Email'].append(tvalue)
        elif ttype == 'PHONE':
            resume['Phone'].append(tvalue)

        # ---------- Bullet points ----------
        elif ttype == 'BULLET_LINE':
            if current_section:
                current_bullets.append(tvalue)
            else:
                resume['Misc'].append(tvalue)

        # ---------- All-caps line (probable name / heading) ----------
        elif ttype == 'ALLCAPS_LINE':
            if not current_section:
                resume['Name'].append(tvalue)

        # ---------- Regular text ----------
        elif ttype == 'TEXT':
            if current_section:
                # Heuristic: detect probable project titles (start with capital and <5 words)
                if current_section.lower() == 'projects':
                    if re.match(r'^[A-Z][A-Za-z\s\-\&]{2,40}$', tvalue.strip()) and len(tvalue.split()) <= 5:
                        resume['Project Titles'].append(tvalue.strip())
                current_bullets.append(tvalue.strip())
            else:
                resume['Misc'].append(tvalue.strip())

        # ---------- Ignore blank lines ----------
        elif ttype == 'NEWLINE':
            continue

    # ---------- Save remaining section content ----------
    if current_section and current_bullets:
        resume[current_section].extend(current_bullets)

    return dict(resume)
