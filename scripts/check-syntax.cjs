const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const site=path.resolve(__dirname,'../site');let count=0;
for(const file of fs.readdirSync(site).filter(f=>f.endsWith('.html'))){
 const source=fs.readFileSync(path.join(site,file),'utf8');
 for(const match of source.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)){
  if(/\bsrc\s*=/i.test(match[1])||!match[2].trim())continue;
  new vm.Script(match[2],{filename:file});count++;
 }
}
new vm.Script(fs.readFileSync(path.join(site,'dependencies/bundled-resources.js'),'utf8'),{filename:'bundled-resources.js'});
console.log(`JavaScript syntax passed (${count} inline scripts plus embedded resources).`);
