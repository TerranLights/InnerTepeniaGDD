#!/usr/bin/env python3
"""File a merged unit's questions (bullets starting '- **Q-n') into the decisions file, verbatim. usage: file_qs.py <merged file> <unit label>
Numbers from the next DEC after the highest in the file; inserts above '## Answered'.

v2 (2026-11-29): a question bullet may be hard-wrapped over several indented lines. Every indented continuation line is now
joined to its bullet (one space, as Markdown renders it). v1 (`file_qs_v1.py`) filed only the bullet's first line and cut 59
entries mid-sentence (DEC-1137 to DEC-1196). After writing, the file is re-read and every filed entry is checked against the
joined source text; any mismatch stops with an error (the file is restored from the copy taken before the write)."""
import re, sys

D = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md'


def questions(lines):
    """Return [(line index of the bullet, full joined text without the leading '- ')] for every '- **Q-n' bullet."""
    out = []
    for i, l in enumerate(lines):
        if re.match(r'- \*\*Q-\d+\b', l):
            text = l[2:].rstrip()
            j = i + 1
            while j < len(lines) and lines[j].startswith('  ') and lines[j].strip() and not re.match(r'\s*- ', lines[j]):
                text += ' ' + lines[j].strip()
                j += 1
            out.append((i, text))
    return out


def main():
    f, label = sys.argv[1], sys.argv[2]
    L = open(f).read().split('\n')
    qs = questions(L)
    nums = [int(re.match(r'\*\*Q-(\d+)', t).group(1)) for _, t in qs]
    assert nums == list(range(1, len(qs) + 1)), nums
    s = open(D).read()
    top = max(int(x) for x in re.findall(r'DEC-(\d+)', s))
    start = top + 1
    rel = f.split('/Cities/')[-1]
    out = [f"**DEC-{start+k} · Kunlun {label}, Q-{k+1}** (`{rel}` L{i+1}, verbatim): " + t + "\n" for k, (i, t) in enumerate(qs)]
    a = "\n## Answered"
    assert s.count(a) == 1
    new = s.replace(a, "\n" + "\n".join(out) + a)
    open(D, 'w').write(new)
    # verify: every filed entry is exactly one line and equals the joined source text
    back = open(D).read().split('\n')
    bad = []
    for k, (i, t) in enumerate(qs):
        head = f"**DEC-{start+k} · Kunlun {label}, Q-{k+1}** (`{rel}` L{i+1}, verbatim): "
        hits = [b for b in back if b.startswith(head)]
        if len(hits) != 1 or hits[0] != head + t:
            bad.append(start + k)
    if bad:
        open(D, 'w').write(s)
        sys.exit(f'VERIFY FAILED for DEC {bad}; decisions file restored, nothing filed')
    print(f'filed DEC-{start}..DEC-{start+len(qs)-1} ({len(qs)} questions); verified {len(qs)} of {len(qs)} against source')


if __name__ == '__main__':
    main()
