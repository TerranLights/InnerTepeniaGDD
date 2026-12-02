#!/usr/bin/env python3
"""File a merged file's questions written as TABLE ROWS ('| Q-n | ... |') into the decisions file, cells verbatim.
usage: file_qs_table.py <merged file> <unit label> <backup path>

Written 2026-12-01 for the Step 2 amendment (`02.2_Step2_Amendment.md`), whose questions are two tables, not '- **Q-n' bullets,
so `file_qs.py` (v2) finds none. Same contract as `file_qs.py`: numbers from the next DEC after the highest in the file, inserts
above '## Answered', one line per entry, then re-reads the file and checks every filed entry against the source cells (restores the
file from the copy taken before the write on any mismatch). Each cell is copied verbatim; only the column names are added as labels.

Two table shapes are handled, by their header row:
  | Q | Question | Merges | Src | Recommended answer (PROVISIONAL) |
  | Q | Question | From | Recommended answer (PROVISIONAL) |      (Round 3 disposition differences, marked (c))"""
import re, shutil, sys

D = '/home/kuroskalacs/Documents/Doll-Fi/media/games/Inner Tepenia/InnerTepeniaGDD/Worldspace/Locations-and-Levels/Outside-World/Tepenian-Federation/Locations/Cities/Research_Logs/DECISIONS_NEEDED_FROM_DEVELOPER.md'


def cells(line):
    assert line.startswith('|') and line.rstrip().endswith('|'), line
    return [c.strip() for c in line.rstrip()[1:-1].split('|')]


def rows(lines):
    """Return [(line index, number, header cells, row cells)] for every '| Q-n |' row, under the nearest header row."""
    out, header, inq = [], None, False
    for i, l in enumerate(lines):
        if l.startswith('## '):
            header = None  # v2 (2026-12-01): a new section ends the question table; Q rows in later tables are not questions
            inq = l.startswith('## Questions')
        if l.startswith('| Q |') or (inq and l.startswith('| # |')):  # v3 (2026-12-01, Phase 4): a '| # |' header inside '## Questions'
            header = cells(l)
        m = re.match(r'\| Q-(\d+)(?: \*\*\(c\)\*\*)? \|', l)  # v4 (2026-12-01, Phase 6): a '(c)' mark after the number
        if m and header:
            c = cells(l)
            assert header and len(c) == len(header), (i + 1, len(c), header)
            out.append((i, int(m.group(1)), header, c))
    return out


def entry_text(header, c):
    parts = [c[1]]
    for h, v in zip(header[2:], c[2:]):
        parts.append(f'**{h}:** {v}')
    text = ' · '.join(parts)
    if len(header) > 2 and header[2] == 'From':
        text = '*(Round 3 disposition difference, marked (c).)* ' + text
    return text


def main():
    f, label, backup = sys.argv[1], sys.argv[2], sys.argv[3]
    L = open(f).read().split('\n')
    qs = rows(L)
    nums = [n for _, n, _, _ in qs]
    assert nums == list(range(1, len(qs) + 1)), nums
    s = open(D).read()
    shutil.copyfile(D, backup)
    top = max(int(x) for x in re.findall(r'DEC-(\d+)', s))
    start = top + 1
    rel = f.split('/Cities/')[-1]
    heads = [f"**DEC-{start+k} · Kunlun {label}, Q-{n}** (`{rel}` L{i+1}, table row, cells verbatim): " for k, (i, n, _, _) in enumerate(qs)]
    texts = [entry_text(h, c) for _, _, h, c in qs]
    out = [hd + t + "\n" for hd, t in zip(heads, texts)]
    a = "\n## Answered"
    assert s.count(a) == 1
    new = s.replace(a, "\n" + "\n".join(out) + a)
    open(D, 'w').write(new)
    back = open(D).read().split('\n')
    bad = []
    for k, (hd, t) in enumerate(zip(heads, texts)):
        hits = [b for b in back if b.startswith(hd)]
        if len(hits) != 1 or hits[0] != hd + t:
            bad.append(start + k)
        # every source cell appears whole in the filed line
        elif not all(cell in hits[0] for cell in qs[k][3][1:]):
            bad.append(start + k)
    if bad or len(back) != len(s.split('\n')) + 2 * len(qs):
        open(D, 'w').write(s)
        sys.exit(f'VERIFY FAILED for DEC {bad} (or line count); decisions file restored, nothing filed')
    print(f'filed DEC-{start}..DEC-{start+len(qs)-1} ({len(qs)} questions); verified {len(qs)} of {len(qs)} against source cells; '
          f'lines {len(s.split(chr(10)))} -> {len(back)}')


if __name__ == '__main__':
    main()
