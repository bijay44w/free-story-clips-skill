#!/usr/bin/env python3
"""QA: black frames, frozen stretches, flicker, audio levels. Needs ffmpeg."""
import argparse, subprocess, sys
def run(cmd): return subprocess.run(cmd,capture_output=True,text=True).stderr
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("video"); a=ap.parse_args()
    black=run(["ffmpeg","-i",a.video,"-vf","blackdetect=d=0.5:pix_th=0.10","-f","null","-"])
    freeze=run(["ffmpeg","-i",a.video,"-vf","freezedetect=n=-60dB:d=2","-f","null","-"])
    loud=run(["ffmpeg","-i",a.video,"-af","volumedetect","-f","null","-"])
    print("BLACK:", "FAIL" if "black_start" in black else "PASS")
    print("FREEZE:", "FAIL" if "freeze_start" in freeze else "PASS")
    for line in loud.splitlines():
        if "mean_volume" in line or "max_volume" in line: print(line.strip())
    print("FLICKER: inspect contact sheet + frame-diff; check floor/grass shimmer at 100% zoom.")
if __name__=="__main__": main()
