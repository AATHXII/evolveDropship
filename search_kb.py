#!/usr/bin/env python3
"""
Fast CLI search & reader for the archived Evolve Library (9 courses, 493 lessons).
Usage:
  python3 search_kb.py --toc [course]
  python3 search_kb.py --query "SCAMPER" [--course origins] [--limit 15] [--context 250]
  python3 search_kb.py --lesson origins 4 6
  python3 search_kb.py --module origins 4
"""
import argparse, json, os, re, sys
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DIR = os.path.join(BASE_DIR, "raw")
COURSES = ["origins", "evolve", "copywriting", "q4", "finance", "supply", "dubai", "yap", "archive"]

def load_course(course):
    p = os.path.join(RAW_DIR, f"{course}.json")
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def segs_to_text(segs):
    if not segs:
        return ""
    parts = []
    for s in segs:
        if isinstance(s, list) and len(s) > 1:
            parts.append(str(s[1]).strip())
        elif isinstance(s, dict):
            parts.append(str(s.get("text", "")).strip())
        else:
            parts.append(str(s).strip())
    return " ".join(p for p in parts if p)

def cmd_toc(course_filter=None):
    targets = [course_filter] if course_filter else COURSES
    for c in targets:
        data = load_course(c)
        lessons = data.get("lessons", [])
        print(f"## {c.upper()}: {data.get('name')} ({len(lessons)} lessons)")
        mods = defaultdict(list)
        order = []
        for l in lessons:
            k = (str(l.get("mo", "")), l.get("module", ""))
            if k not in mods:
                order.append(k)
            mods[k].append(l)
        for mo, mname in order:
            ml = mods[(mo, mname)]
            print(f"  - [M{mo}] {mname} ({len(ml)} lessons)")
            for l in ml:
                tr = segs_to_text(l.get("segs"))
                notes = l.get("text") or ""
                print(f"      {l.get('lo')}. {l.get('title')} (notes:{len(notes)}, tr:{len(tr)})")
        print()

def cmd_query(query, course_filter=None, limit=15, context=220):
    targets = [course_filter] if course_filter else COURSES
    pat = re.compile(query, re.IGNORECASE)
    hits = []
    for c in targets:
        data = load_course(c)
        for l in data.get("lessons", []):
            title = l.get("title") or ""
            notes = l.get("text") or ""
            tr = segs_to_text(l.get("segs"))
            full = f"{title}\n{notes}\n{tr}"
            matches = list(pat.finditer(full))
            if matches:
                snips = []
                for m in matches[:3]:
                    s = max(0, m.start() - context // 2)
                    e = min(len(full), m.end() + context // 2)
                    snips.append(full[s:e].replace("\n", " "))
                hits.append((len(matches), c, l.get("mo"), l.get("lo"), l.get("module"), title, snips))
    hits.sort(key=lambda x: -x[0])
    print(f"Query: {query!r} | Matched {len(hits)} lessons (showing top {min(limit, len(hits))})\n")
    for count, c, mo, lo, mod, title, snips in hits[:limit]:
        print(f"[{c} M{mo}.{lo}] {mod} -> {title} ({count} hits)")
        for sn in snips:
            print(f"   ...{sn}...")
        print()

def cmd_lesson(course, mo, lo=None):
    data = load_course(course)
    for l in data.get("lessons", []):
        if str(l.get("mo")) == str(mo) and (lo is None or str(l.get("lo")) == str(lo)):
            print(f"=== [{course} M{l.get('mo')}.{l.get('lo')}] {l.get('module')} :: {l.get('title')} ===")
            notes = (l.get("text") or "").strip()
            if notes:
                print("--- NOTES ---")
                print(notes)
            tr = segs_to_text(l.get("segs"))
            if tr:
                print("--- TRANSCRIPT ---")
                print(tr)
            print()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--toc", nargs="?", const="__ALL__", help="Print TOC (all or one course)")
    ap.add_argument("--query", "-q", help="Regex/substring search across all lessons")
    ap.add_argument("--course", "-c", help="Filter by course key")
    ap.add_argument("--limit", "-n", type=int, default=15)
    ap.add_argument("--context", type=int, default=220)
    ap.add_argument("--lesson", nargs=3, metavar=("COURSE", "MO", "LO"), help="Print one lesson")
    ap.add_argument("--module", nargs=2, metavar=("COURSE", "MO"), help="Print all lessons in a module")
    args = ap.parse_args()

    if args.toc:
        cmd_toc(None if args.toc == "__ALL__" else args.toc)
    elif args.query:
        cmd_query(args.query, args.course, args.limit, args.context)
    elif args.lesson:
        cmd_lesson(args.lesson[0], args.lesson[1], args.lesson[2])
    elif args.module:
        cmd_lesson(args.module[0], args.module[1], None)
    else:
        ap.print_help()

if __name__ == "__main__":
    main()
