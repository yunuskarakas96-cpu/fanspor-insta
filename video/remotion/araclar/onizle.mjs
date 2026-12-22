// node onizle.mjs cikti "3:1,5,9" "4:2,3"
import {createRequire} from 'module';const rq=createRequire('/home/claude/fanspor-insta/video/remotion/');
const {bundle}=rq('@remotion/bundler');const {openBrowser,selectComposition,renderStill}=rq('@remotion/renderer');
import {execSync} from 'child_process';
const exe='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell';const [out,...g]=process.argv.slice(2);
const url=await bundle({entryPoint:'/home/claude/fanspor-insta/video/remotion/src/index.ts',publicDir:'/home/claude/fanspor-insta/video/remotion/public'});
const b=await openBrowser('chrome',{browserExecutable:exe,chromiumOptions:{gl:'swangle'}});
for(const x of g){const [n,ts]=x.split(':');const c=await selectComposition({serveUrl:url,id:n==='0'?'Duello0':'Film'+n,puppeteerInstance:b,browserExecutable:exe});const o=[];
for(const t of ts.split(',').map(Number)){const p=`/tmp/claude-0/duello/o_${n}_${t}.jpg`;try{await renderStill({composition:c,serveUrl:url,output:p,frame:Math.min(c.durationInFrames-1,Math.round(t*24)),imageFormat:'jpeg',scale:.36,puppeteerInstance:b,browserExecutable:exe});o.push('-label',String(t),p)}catch(e){console.log(n,t,String(e).slice(0,200))}}
execSync(`montage ${o.join(' ')} -tile 4x -geometry +3+3 -background '#333' -fill white /tmp/claude-0/duello/${out}_${n}.jpg`,{stdio:'inherit'});console.log(n,'ok')}
await b.close({silent:true});
