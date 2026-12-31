import {chromium} from '/home/claude/cut/web/node_modules/playwright-core/index.mjs';import path from 'path';
const B=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--disable-gpu','--allow-file-access-from-files']});const p=await B.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+path.resolve(process.argv[2]));await p.screenshot({path:process.argv[3],type:'jpeg',quality:90});await B.close();console.log('ok');
