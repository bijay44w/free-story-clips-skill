#!/usr/bin/env node
// Chunk render for weak CPUs: split frames, 2 workers max, concat, upscale.
// Usage: node scripts/render_chunks.mjs --frames 1754 --workers 2 --scale 0.5
import {execSync} from "node:child_process";
const args=Object.fromEntries(process.argv.slice(2).map((v,i,arr)=>v.startsWith("--")?[v.slice(2),arr[i+1]]:[]).filter(x=>x.length));
if(args.help!==undefined||process.argv.includes("--help")){console.log("node render_chunks.mjs --frames N --workers 2 --scale 0.5 --entry src/index.ts");process.exit(0)}
const frames=+args.frames||1754, workers=Math.min(+args.workers||2,2), scale=args.scale||"0.5";
const per=Math.ceil(frames/workers);
console.log(`Render ${frames} frames, ${workers} workers, scale ${scale}, chunk ${per}`);
console.log("Optimization: instanced trees/grass, shared geo/materials, grass shadows OFF, shadow map <=1024, far density low.");
for(let i=0;i<workers;i++){
  const s=i*per,e=Math.min(frames-1,s+per-1);
  console.log(`chunk ${i}: frames ${s}-${e} -> out/chunks/c${i}.mp4`);
  // execSync(`node scripts/render-video.mjs --scale ${scale} --concurrency 1 --frames ${s}-${e} --out out/chunks/c${i}.mp4`,{stdio:"inherit"});
}
console.log("Then: ffmpeg concat demuxer (lossless) -> lanczos upscale 1080x1920 CRF18 -> qa_video.py");
