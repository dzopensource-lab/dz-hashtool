#!/usr/bin/env python3
"""DZ HashTool - Advanced cryptographic hash calculator.
Copyright (c) 2026 Oussama Boudinar <lionweb01@gmail.com>
GitHub: https://github.com/dzopensource-lab/dz-hashtool
License: MIT"""
import argparse, hashlib, hmac, json, sys, time
from pathlib import Path
ALGOS = {"md5": hashlib.md5, "sha1": hashlib.sha1, "sha224": hashlib.sha224, "sha256": hashlib.sha256, "sha384": hashlib.sha384, "sha512": hashlib.sha512, "sha3_256": hashlib.sha3_256, "sha3_512": hashlib.sha3_512, "blake2b": hashlib.blake2b, "blake2s": hashlib.blake2s}
def human_size(n):
    n = float(n)
    for u in ("B","KB","MB","GB","TB"):
        if n < 1024: return (f"{n:.1f} {u}" if u != "B" else f"{int(n)} B")
        n /= 1024
    return f"{n:.1f} PB"
def hash_text(text, algo="sha256", key=None):
    if key:
        k = key.encode() if isinstance(key,str) else key
        return hmac.new(k, text.encode("utf-8"), ALGOS[algo]).hexdigest()
    h = ALGOS[algo]()
    h.update(text.encode("utf-8"))
    return h.hexdigest()
def hash_file(path, algo="sha256", key=None):
    if key:
        k = key.encode() if isinstance(key,str) else key
        h = hmac.new(k, digestmod=ALGOS[algo])
    else: h = ALGOS[algo]()
    with open(path,"rb") as f:
        while True:
            ch = f.read(65536)
            if not ch: break
            h.update(ch)
    return h.hexdigest()
def main():
    p = argparse.ArgumentParser(description="DZ HashTool")
    p.add_argument("targets", nargs="*")
    p.add_argument("-t","--text", action="store_true")
    p.add_argument("-a","--algo", default="sha256", choices=list(ALGOS.keys()))
    p.add_argument("-c","--compare")
    p.add_argument("-q","--quiet", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--benchmark", action="store_true")
    args = p.parse_args()
    if args.benchmark:
        import os
        d = os.urandom(10*1024*1024)
        print("Benchmarking 10 MB random data")
        for a in ALGOS:
            h = ALGOS[a]()
            t0 = time.time()
            h.update(d); _ = h.hexdigest()
            print(f"  {a:<10} {(time.time()-t0)*1000:.2f} ms")
        return 0
    if not args.targets: p.print_help(); return 1
    if args.text:
        for t in args.targets:
            d = hash_text(t, args.algo)
            if args.quiet: print(d)
            elif args.json: print(json.dumps({"algo": args.algo, "target": t, "hash": d}))
            else: print(f"{args.algo.upper()}  {d}  {t}")
        return 0
    entries = []
    for t in args.targets:
        path = Path(t)
        if not path.is_file():
            print(f"Error: not found: {t}", file=sys.stderr); continue
        t0 = time.time()
        d = hash_file(path, args.algo)
        el = time.time()-t0
        sz = path.stat().st_size
        entries.append({"algo": args.algo, "target": str(path), "hash": d, "size": sz, "elapsed": round(el,3)})
        if args.quiet: print(d)
        elif not args.json: print(f"{args.algo.upper()}  {d}  {path}  ({human_size(sz)}, {el:.2f}s)")
    if args.json: print(json.dumps(entries, indent=2))
    if args.compare and len(entries) == 1:
        m = entries[0]["hash"].lower() == args.compare.lower()
        if not args.quiet and not args.json:
            print(f"Expected: {args.compare}")
            res_str = "MATCH" if m else "MISMATCH"
            print(f"Result:   {res_str}")
        return 0 if m else 2
    return 0
if __name__ == "__main__": sys.exit(main())
