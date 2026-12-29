import {createRequire} from 'module';const rq=createRequire('/home/claude/fanspor-insta/video/remotion/');
const {bundle}=rq('@remotion/bundler');const {selectComposition,renderMedia}=rq('@remotion/renderer');
const exe='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell',R='/home/claude/fanspor-insta/video/remotion/';
const url=await bundle({entryPoint:R+'src/rashford_index.ts',publicDir:R+'public'});const c=await selectComposition({serveUrl:url,id:'Rashford',browserExecutable:exe});
let l=0;const s=Date.now();
await renderMedia({composition:c,serveUrl:url,codec:'h264',outputLocation:'/home/claude/w/rashford_goruntu.mp4',imageFormat:'jpeg',jpegQuality:95,crf:14,x264Preset:'veryfast',concurrency:2,muted:true,browserExecutable:exe,chromiumOptions:{gl:'swangle'},onProgress:({progress})=>{if(progress-l>.1){l=progress;console.log(Math.round(progress*100)+'%',Math.round((Date.now()-s)/1000)+'s')}}});
console.log('bitti',(Date.now()-s)/1000);
