// Word-synced captions from words.json (Kokoro timing)
import React from "react";
export type Word={word:string;start:number;end:number};
export const Captions=({words,time}:{words:Word[];time:number})=>{
  const cur=words.filter(w=>time>=w.start-0.4&&time<=w.end+0.4);
  return <div style={{position:"absolute",bottom:420,width:"100%",textAlign:"center",
    fontFamily:"Arial Black",fontSize:64,color:"#fff",textShadow:"0 4px 0 #000"}}>
    {cur.map((w,i)=><span key={i} style={{color:time>=w.start&&time<=w.end?"#ffd93b":"#fff"}}>{w.word} </span>)}
  </div>;
};
