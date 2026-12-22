import {createRequire} from 'module';import fs from 'fs';const rq=createRequire('/home/claude/fanspor-insta/video/remotion/');
const {bundle}=rq('@remotion/bundler');const {selectComposition,renderMedia}=rq('@remotion/renderer');
const exe='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell',R='/home/claude/fanspor-insta/video/remotion/',O='/tmp/claude-0/duello/bolum/';fs.mkdirSync(O,{recursive:true});
const url=await bundle({entryPoint:R+'src/index.ts',publicDir:R+'public'});
for(const n of process.argv.slice(2)){const s=Date.now();const c=await selectComposition({serveUrl:url,id:n==='0'?'Duello0':'Film'+n,browserExecutable:exe});
await renderMedia({composition:c,serveUrl:url,codec:'h264',outputLocation:O+n+'.gecici.mp4',imageFormat:'jpeg',jpegQuality:94,crf:15,x264Preset:'veryfast',concurrency:2,muted:true,browserExecutable:exe,chromiumOptions:{gl:'swangle'}});fs.renameSync(O+n+'.gecici.mp4',O+n+'.mp4');console.log('BITTI',n,c.durationInFrames,Math.round((Date.now()-s)/1000)+'s')}
console.log('HEPSI');
