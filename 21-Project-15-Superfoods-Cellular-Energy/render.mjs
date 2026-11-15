import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
import {spawn,execFileSync} from 'node:child_process';
import {once} from 'node:events';
const root=path.dirname(fileURLToPath(import.meta.url));let require=createRequire(import.meta.url),puppeteer,chromium;
try{puppeteer=require('puppeteer-core');chromium=require('@sparticuz/chromium')}catch{require=createRequire(path.resolve(root,'../../production-runtime/package.json'));puppeteer=require('puppeteer-core');chromium=require('@sparticuz/chromium')}
chromium=chromium.default||chromium;
const output=path.resolve(root,process.argv[2]||'renders/Superfoods-Cellular-Energy.mp4');fs.mkdirSync(path.dirname(output),{recursive:true});const tmp=output+'.silent.mp4';
const executablePath=process.env.CHROME_PATH||await chromium.executablePath();const browser=await puppeteer.launch({executablePath,args:chromium.args,headless:true,defaultViewport:{width:1080,height:1920,deviceScaleFactor:1}});const page=await browser.newPage();const errors=[];page.on('pageerror',e=>errors.push(String(e)));await page.goto('file://'+path.join(root,'index.html'),{waitUntil:'domcontentloaded'});await page.evaluate(()=>document.fonts.ready.then(()=>true));
const frames=1590;const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-vcodec','png','-framerate','30','-i','pipe:0','-an','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-threads','2',tmp],{stdio:['pipe','inherit','inherit']});let failed=false;ff.on('exit',code=>{if(code)failed=true});
for(let f=0;f<frames;f++){
 if(failed)throw Error('encoder failed');await page.evaluate(t=>{window.__timelines.main.seek(t,false);return true},f/30);const data=await page.screenshot({type:'png',captureBeyondViewport:false});if(!ff.stdin.write(data))await once(ff.stdin,'drain');if(f%150===0)console.log(`captured ${f}/${frames}`);
}
ff.stdin.end();const[code]=await once(ff,'close');await browser.close();if(code!==0||errors.length)throw Error(JSON.stringify({code,errors}));execFileSync('ffmpeg',['-v','error','-y','-i',tmp,'-i',path.join(root,'audio/mix.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',output],{stdio:'inherit'});fs.unlinkSync(tmp);execFileSync('ffmpeg',['-v','error','-i',output,'-f','null','-'],{stdio:'inherit'});console.log(output);
