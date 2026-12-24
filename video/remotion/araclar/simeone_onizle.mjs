// node araclar/simeone_onizle.mjs ad 0.5,1.2,...
import {createRequire} from 'module';const rq=createRequire('/home/claude/fanspor-insta/video/remotion/');
const {bundle}=rq('@remotion/bundler');const {openBrowser,selectComposition,renderStill}=rq('@remotion/renderer');
import {execSync} from 'child_process';import fs from 'fs';
const exe='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell';const [ad,ts]=process.argv.slice(2);
const D='/tmp/claude-0/sim/on/';fs.mkdirSync(D,{recursive:true});
const url=await bundle({entryPoint:'/home/claude/fanspor-insta/video/remotion/src/simeone_index.ts',publicDir:'/home/claude/fanspor-insta/video/remotion/public'});
const b=await openBrowser('chrome',{browserExecutable:exe,chromiumOptions:{gl:'swangle'}});
const c=await selectComposition({serveUrl:url,id:'Simeone',puppeteerInstance:b,browserExecutable:exe});const o=[];
for(const t of ts.split(',').map(Number)){const p=`${D}${t}.jpg`;await renderStill({composition:c,serveUrl:url,output:p,frame:Math.round(t*60),imageFormat:'jpeg',scale:.3,puppeteerInstance:b,browserExecutable:exe});o.push('-label',String(t),p)}
execSync(`montage ${o.join(' ')} -tile 6x -geometry +3+3 -background '#333' -fill white -pointsize 20 /tmp/claude-0/sim/${ad}.jpg`,{stdio:'inherit'});
await b.close({silent:true});console.log('ok');
