// Toon nature: instanced CC0 grass + outlined toon trees (Three.js)
// Rules: real CC0 grass GLB (assets/cc0-grass), never spike/blobs.
// Instance repeated geo, share materials, grass castShadow=false.
import * as THREE from "three";
export const toonMat=(color:string)=>new THREE.MeshToonMaterial({color});
export function makeToonTree(h=3){
  const g=new THREE.Group();
  const trunk=new THREE.Mesh(new THREE.CylinderGeometry(0.12,0.18,h*0.5,7),toonMat("#7a4a2b"));
  trunk.position.y=h*0.25; g.add(trunk);
  [[0,h*0.75,0,1],[0.5,h*0.6,0.2,0.7],[-0.5,h*0.62,-0.1,0.75]].forEach(([x,y,z,s])=>{
    const c=new THREE.Mesh(new THREE.IcosahedronGeometry(s,1),toonMat("#3f9e4d"));
    c.position.set(x,y,z); c.castShadow=true; g.add(c);
    const o=new THREE.Mesh(c.geometry,new THREE.MeshBasicMaterial({color:"#1d3b22",side:THREE.BackSide}));
    o.position.copy(c.position); o.scale.setScalar(1.06); g.add(o);
  });
  return g;
}
export function scatterGrass(geo:THREE.BufferGeometry,count=800,area=40){
  const m=new THREE.InstancedMesh(geo,toonMat("#57b84a"),count);
  const d=new THREE.Object3D();
  for(let i=0;i<count;i++){d.position.set((Math.random()-0.5)*area,0,(Math.random()-0.5)*area);
    d.rotation.y=Math.random()*Math.PI; const s=0.7+Math.random()*0.7; d.scale.set(s,s,s);
    d.updateMatrix(); m.setMatrixAt(i,d.matrix);}
  m.castShadow=false; m.receiveShadow=true; return m;
}
