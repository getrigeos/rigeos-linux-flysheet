"""Gate for getrigeos/rigeos-win-client: every README and release note is the whole English text first, then the
whole Chinese text below it (user rule 2026-12-02).

    python packaging/windows/release_gates/bilingual_gate.py <file.md> ...   # README files and release notes

Any finding blocks publishing. Lines are English prose (Latin words, no Chinese), Chinese (any Han character) or
neutral (blank, code, links, hashes, separators, table rows without Chinese). Every English line must come before
the first Chinese line, and both parts must be present.
"""
from pathlib import Path
import re
import sys

HAN = re.compile(r'[㐀-䶿一-鿿豈-﫿]')
WORD = re.compile(r'[A-Za-z]{2,}')
CODE_SPAN = re.compile(r'`[^`]*`')
LINK_TARGET = re.compile(r'\]\([^)]*\)|<https?://[^>]*>|https?://\S+')


def classify(line, in_code):
    """'en', 'zh' or None (neutral) for one line of Markdown."""
    text = line.strip()
    if in_code or not text:
        return None
    if HAN.search(text):
        return 'zh'
    if text.startswith('|'):
        return None  # Table rows of names, numbers and links read the same in both parts.
    prose = LINK_TARGET.sub(' ', CODE_SPAN.sub(' ', text))
    return 'en' if len(WORD.findall(prose)) >= 3 else None


def findings(text, where):
    found, seen_zh, in_code = [], None, False
    en_words = han = 0
    en_prose = False  # English beyond headings: a title alone is not the English part.
    for number, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith('```'):
            in_code = not in_code
            continue
        kind = classify(line, in_code)
        if kind == 'zh':
            seen_zh = seen_zh or number
            han += len(HAN.findall(line))
        elif kind == 'en':
            if seen_zh is not None:
                found.append('%s:%d English after the Chinese part (line %d): %s'
                             % (where, number, seen_zh, line.strip()[:80]))
            elif not line.lstrip().startswith('#'):
                en_prose = True
                en_words += len(WORD.findall(LINK_TARGET.sub(' ', CODE_SPAN.sub(' ', line))))
    if not en_prose:
        found.append('%s has no English part (the whole English text goes first)' % where)
    elif en_words * 4 < han:
        found.append('%s: the English part (%d words) is far shorter than the Chinese part (%d characters); '
                     'translate all of it' % (where, en_words, han))
    if seen_zh is None:
        found.append('%s has no Chinese part (the whole Chinese text goes below the English)' % where)
    return found


def main(paths):
    found = []
    for path in map(Path, paths):
        found += findings(path.read_text(encoding='utf-8'), str(path))
    for line in found:
        print('BILINGUAL_GATE FAIL ' + line)
    if found:
        print('BILINGUAL_GATE BLOCKED: %d finding(s); publish nothing until English is on top and Chinese below'
              % len(found))
        raise SystemExit(1)
    print('BILINGUAL_GATE PASSED %d file(s)' % len(paths))


if __name__ == '__main__':
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv[1:])
