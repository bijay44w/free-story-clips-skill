#!/usr/bin/env python3
"""Any script -> scene plan.json. One sentence = one scene."""
import argparse, json, re, sys
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("script"); ap.add_argument("-o","--out",default="plan.json")
    ap.add_argument("--wps",type=float,default=2.6,help="words per second estimate")
    a=ap.parse_args()
    text=open(a.script).read().strip()
    lines=[s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+",text) if s.strip()]
    scenes=[]; t=0.0
    for i,line in enumerate(lines):
        dur=max(2.0,len(line.split())/a.wps)
        scenes.append({"id":i,"text":line,"start":round(t,2),"duration":round(dur,2),
          "visual":"describe scene: location, characters, action, camera move",
          "camera":"slow push-in","lighting":"day"})
        t+=dur+0.25
    json.dump({"fps":30,"width":1080,"height":1920,"voice":"kokoro:bm_george",
      "total_seconds":round(t,2),"scenes":scenes},open(a.out,"w"),indent=2)
    print(f"{len(scenes)} scenes, ~{t:.1f}s -> {a.out}")
if __name__=="__main__": main()
