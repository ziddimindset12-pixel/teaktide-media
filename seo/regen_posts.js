// Regenerate the grouped #post-list in blog/index.html from assets/app.js POSTS (renderPostGroups).
const fs=require('fs'),vm=require('vm');const SITE=process.argv[2]||'/home/claude/site3';
const src=fs.readFileSync(SITE+'/assets/app.js','utf8');
const stub=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>'':stub,apply:()=>stub,construct:()=>stub});
const ctx={window:stub,document:stub,navigator:stub,location:stub,localStorage:stub,setTimeout:()=>0,console};
vm.createContext(ctx);
vm.runInContext(src+'\n;this.__html=renderPostGroups(POSTS);',ctx);
const h=ctx.__html.replace(/&(?![a-zA-Z]+;|#)/g,'&amp;'); if(!h||h.length<1000) throw new Error('empty');
const p=SITE+'/blog/index.html';let t=fs.readFileSync(p,'utf8');
const a=t.indexOf('<div id="post-list">');if(a<0)throw new Error('no post-list');
const start=a+'<div id="post-list">'.length;
// find matching closing div
let i=start,depth=1;const re=/<div\b|<\/div>/g;re.lastIndex=start;let m;
while((m=re.exec(t))){depth+=m[0]==='</div>'?-1:1;if(depth===0){i=m.index;break;}}
t=t.slice(0,start)+h+t.slice(i);fs.writeFileSync(p,t);console.log('post-list regenerated',h.length);
