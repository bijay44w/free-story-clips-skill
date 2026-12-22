#!/usr/bin/env python3
"""Kokoro local English TTS -> voice.wav + words.json (word timing).
Install: pip install kokoro soundfile  (free, local, no API key)"""
import argparse, json, os
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan"); ap.add_argument("--voice",default="bm_george")
    ap.add_argument("--out-dir",default="public/audio")
    a=ap.parse_args()
    plan=json.load(open(a.plan)); os.makedirs(a.out_dir,exist_ok=True)
    try:
        from kokoro import KPipeline
        import soundfile as sf, numpy as np
    except ImportError:
        raise SystemExit("Install free local TTS: pip install kokoro soundfile")
    pipe=KPipeline(lang_code="a")  # American English; use 'b' for British
    chunks=[]; words=[]; t=0.0; sr=24000
    for sc in plan["scenes"]:
        for _,_,audio in pipe(sc["text"],voice=a.voice):
            chunks.append(audio); dur=len(audio)/sr
            ws=sc["text"].split(); step=dur/max(len(ws),1)
            for i,w in enumerate(ws):
                words.append({"word":w,"start":round(t+i*step,3),"end":round(t+(i+1)*step,3)})
            t+=dur+0.25; chunks.append(np.zeros(int(sr*0.25),dtype="float32"))
    import numpy as np
    sf.write(f"{a.out_dir}/voice.wav",np.concatenate(chunks),sr)
    json.dump(words,open(f"{a.out_dir}/words.json","w"),indent=2)
    print(f"voice.wav {t:.1f}s, {len(words)} words timed")
if __name__=="__main__": main()
