#!/usr/bin/env python3
"""CC0 source list + license checklist helper. No paid/unknown assets."""
import argparse, os, sys
SOURCES=[("Kenney","https://kenney.nl/assets","nature/props/characters, CC0"),
("ambientCG","https://ambientcg.com","textures/HDRI, CC0"),
("Poly Haven","https://polyhaven.com","HDRI/textures/models, CC0"),
("Quaternius","https://quaternius.com","animated models, CC0")]
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--list",action="store_true"); ap.add_argument("--check",metavar="DIR")
    a=ap.parse_args()
    if a.list:
        for n,u,d in SOURCES: print(f"{n}: {u} - {d}")
        print("Log every download in assets/LICENSES.md (name, author, URL, license, date).")
    if a.check:
        ok=os.path.exists(os.path.join(a.check,"LICENSES.md")) or os.path.exists(os.path.join(a.check,"cc0-grass","LICENSE.txt"))
        print("license file:", "OK" if ok else "MISSING - add LICENSES.md before use")
        sys.exit(0 if ok else 1)
    if not (a.list or a.check): ap.print_help()
if __name__=="__main__": main()
