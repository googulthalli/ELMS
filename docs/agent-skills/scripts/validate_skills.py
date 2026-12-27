#!/usr/bin/env python3
"""Dependency-free structural validator for Agent Skills directories and trigger cases."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

def parse_frontmatter(text: str):
    if not text.startswith("---\n"): raise ValueError("missing YAML frontmatter opening ---")
    end=text.find("\n---\n",4)
    if end<0: raise ValueError("missing YAML frontmatter closing ---")
    fields={}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#") or line[:1].isspace(): continue
        if ":" not in line: raise ValueError(f"invalid frontmatter line: {line!r}")
        k,v=line.split(":",1); fields[k.strip()]=v.strip().strip('"').strip("'")
    return fields,text[end+5:],text[4:end]

def validate_skill(d:Path):
    errors=[]
    if d.is_symlink(): return ["skill directory must not be symlink"]
    p=d/"SKILL.md"
    if not p.is_file() or p.is_symlink(): return ["missing or unsafe SKILL.md"]
    try: text=p.read_text(encoding="utf-8")
    except UnicodeDecodeError as e: return [f"SKILL.md is not UTF-8: {e}"]
    try: fields,body,fm=parse_frontmatter(text)
    except ValueError as e: return [str(e)]
    name,desc=fields.get("name",""),fields.get("description","")
    if not name or len(name)>64 or not NAME_RE.fullmatch(name) or name!=d.name: errors.append(f"invalid/mismatched name: {name!r}")
    if not desc or len(desc)>1024: errors.append("missing/too-long description")
    if not re.search(r"(?m)^license:\s*\S+",fm): errors.append("missing license")
    for key,allowed in [("profile",{"core","specialist"}),("risk",{"safe","critical"})]:
        m=re.search(rf"(?m)^  {key}:\s*([a-z-]+)\s*$",fm)
        if not m or m.group(1) not in allowed: errors.append(f"metadata.{key} invalid")
    if not re.search(r"(?m)^  category:\s*[a-z-]+\s*$",fm): errors.append("metadata.category required")
    if not re.search(r"(?m)^  version:\s*[\"']?\d+\.\d+\.\d+[\"']?\s*$",fm): errors.append("metadata.version invalid")
    lo=body.lower()
    if "## when to use" not in lo: errors.append("missing When to Use")
    if not any(h in lo for h in ["## procedure","## process","## workflow"]): errors.append("missing procedure/process/workflow")
    if not any(h in lo for h in ["## outputs","## output"]): errors.append("missing outputs")
    if len(body.split())<120: errors.append(f"body too short: {len(body.split())} words")
    for x in d.rglob("*"):
        if x.is_symlink(): errors.append(f"symlink prohibited: {x.relative_to(d)}")
    return errors

def validate_evals(p:Path,names:set[str]):
    try: cases=json.loads(p.read_text(encoding="utf-8")).get("cases")
    except Exception as e: return [f"cannot read evals: {e}"]
    if not isinstance(cases,list) or not cases: return ["evals need non-empty cases list"]
    errors=[]; ids=set(); coverage={n:{True:0,False:0} for n in names}
    for i,c in enumerate(cases):
        if not isinstance(c,dict): errors.append(f"case {i} not object"); continue
        cid,skill,prompt,should=c.get("id"),c.get("skill"),c.get("prompt"),c.get("should_trigger")
        if not isinstance(cid,str) or not cid: errors.append(f"case {i} missing id")
        elif cid in ids: errors.append(f"duplicate id: {cid}")
        else: ids.add(cid)
        if skill not in names: errors.append(f"case {cid or i} unknown skill {skill}")
        elif isinstance(should,bool): coverage[skill][should]+=1
        else: errors.append(f"case {cid or i} invalid should_trigger")
        if not isinstance(prompt,str) or len(prompt.strip())<8: errors.append(f"case {cid or i} short prompt")
    for n,c in coverage.items():
        if not c[True]: errors.append(f"{n} missing positive trigger")
        if not c[False]: errors.append(f"{n} missing negative trigger")
    return errors

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",type=Path,default=Path(".agents/skills"))
    ap.add_argument("--evals",type=Path)
    args=ap.parse_args()
    if not args.root.is_dir(): print(f"ERROR: no skill root: {args.root}"); return 1
    dirs=sorted(d for d in args.root.iterdir() if d.is_dir() and not d.name.startswith("."))
    if not dirs: print("ERROR: no skills found"); return 1
    names={d.name for d in dirs}; count=0
    for d in dirs:
        es=validate_skill(d)
        if es:
            count+=len(es)
            for e in es: print(f"FAIL {d.name}: {e}")
        else: print(f"PASS {d.name}")
    if args.evals:
        es=validate_evals(args.evals,names)
        if es:
            count+=len(es)
            for e in es: print(f"FAIL evals: {e}")
        else: print("PASS trigger eval structure and positive/negative coverage")
    print(f"\nSkills checked: {len(dirs)}; issues: {count}")
    return 1 if count else 0

if __name__=="__main__": sys.exit(main())
