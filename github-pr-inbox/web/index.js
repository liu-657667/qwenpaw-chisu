const english = {
  "GitHub PR 收件箱": "GitHub PR Inbox",
  "GitHub 用户名": "GitHub username",
  "刷新": "Refresh",
  "上次结果": "Cached scan",
  "标为已读": "Mark all read",
  "撤一笔": "Undo ink",
  "换纸": "New sheet",
  "信匣": "Inbox",
  "来信": "Letters",
  "全部": "All",
  "CI 失败": "CI failed",
  "等待放行": "Awaiting approval",
  "评审过期": "Stale review",
  "未读": "Unread",
  "← 返回信匣": "← Back to inbox",
  "下一步": "Next step",
  "当前提交": "Commit",
  "状态依据": "Status details",
  "在 GitHub 打开": "Open on GitHub",
  "一纸山水": "Ink on paper",
  "公开 PR · 只读": "Public PRs · Read only",
  "宣纸留白：点击落墨，或按回车添一笔": "Ink canvas: click or press Enter to add a mark",
  "输入 GitHub 用户名，打开公开 PR 收件箱。": "Enter a GitHub username to open the public PR inbox.",
  "轻点留白，让墨慢慢洇开": "Click the blank paper to add ink.",
  "上部点出山色，下部墨散成水纹": "Ink forms hills above and ripples below.",
  "新纸已铺开，点击留白落墨": "Fresh paper. Click the blank space to add ink.",
  "CI 运行中": "CI running",
  "观察到的 CI 已通过": "Observed CI passed",
  "机器人已审当前提交": "Bot reviewed current commit",
  "机器人评审已过期": "Bot review is stale",
  "有合并冲突": "Merge conflict",
  "未发现合并冲突": "No merge conflict observed",
  "未核实": "Unverified",
  "GitHub 匿名接口限流": "GitHub anonymous rate limit reached",
  "部分明细未能核实": "Some details are unverified",
  "GitHub 请求超时": "GitHub request timed out",
  "无法连接 GitHub": "Could not reach GitHub",
  "GitHub 用户名无效": "Invalid GitHub username",
  "工作流尚待批准或操作。不是测试失败。": "The workflow needs approval or another action. This is not a test failure.",
  "观察到当前提交的工作流通过，不代表所有必需检查均通过。": "An observed workflow passed for this commit. Other required checks may still be pending or unverified.",
  "当前提交的已观察工作流未通过。": "An observed workflow failed for this commit.",
  "阅读下方可核实的状态；未知不等于通过。": "See the details below. Unknown does not mean passed.",
  "检查基线分支": "Check the base branch",
  "查看失败作业": "Inspect failed jobs",
  "查看机器人评审": "Read the bot review",
  "等待维护者放行": "Wait for maintainer approval",
  "查看 GitHub 原始记录": "Check the original GitHub record",
  "未知": "Unknown",
  "查看评审原文": "Open the original review",
  "查看工作流": "Open workflow",
  "这个分类暂无来信。": "Nothing in this category.",
  "暂无可显示的公开 PR。": "No public PRs to display.",
  "请输入有效的 GitHub 用户名。": "Enter a valid GitHub username.",
  "正在查公开 PR…": "Checking public PRs…",
  "正在读取本地收件箱…": "Opening the saved inbox…",
  " · 明细可能不全，未核实不等于通过。": " · Results may be incomplete. Unverified does not mean passed.",
  "刷新失败": "Refresh failed",
  "QwenPaw 收件箱未响应。没有改动当前显示的缓存。": "The QwenPaw inbox did not respond. The displayed cache is unchanged."
};
const css="\n:host{display:block;container-type:inline-size;--ink:#22211f;--muted:#57554f;--rule:#d5d2c9;--song:\"Songti SC\",\"Noto Serif CJK SC\",serif}\n*{box-sizing:border-box}.shell{padding:1px 0 0;margin:0;background:#eae9e4;color:var(--ink);font:14px/1.65 system-ui,\"PingFang SC\",\"Noto Sans CJK SC\",sans-serif}\nbutton{font:inherit;color:inherit;background:none;border:0;cursor:pointer}button:focus-visible,canvas:focus-visible{outline:2px solid #58534a;outline-offset:4px}\n.paper{margin:36px auto 14px;width:min(1340px,calc(100% - 72px));min-height:740px;position:relative;background:#fcfbf6;box-shadow:0 11px 46px #24201412;isolation:isolate;overflow:hidden}\n.paper::before{content:\"\";position:absolute;inset:0;z-index:-2;opacity:.2;pointer-events:none;background:url(\"data:image/svg+xml,%3Csvg width='256' height='256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='p'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.43 .16' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' opacity='.28' filter='url(%23p)'/%3E%3C/svg%3E\")}\n#ink{position:absolute;inset:0;width:100%;height:100%;z-index:-1;cursor:crosshair;touch-action:pan-y}\nheader{height:106px;margin:0 42px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--rule);pointer-events:none}\n.identity{display:flex;align-items:baseline;gap:18px;pointer-events:auto}.brand{font:600 40px/1 var(--song);letter-spacing:.17em}.quiet{color:var(--muted)}\n.tools{display:flex;gap:5px;align-items:center;pointer-events:auto}.tools button{min-height:42px;padding:6px 11px}.tools button:hover{background:#e9e7df}.tools button:disabled{opacity:.42;cursor:default}\nmain{position:relative;display:grid;grid-template-columns:133px 211px minmax(330px,440px) 1fr;column-gap:25px;margin:31px 42px 0;pointer-events:none}\nnav,.letters,.text{pointer-events:auto}nav{border-right:1px solid var(--rule);padding-right:15px}.top{margin:0 0 15px;font:600 18px var(--song);letter-spacing:.13em}nav button{width:100%;display:flex;justify-content:space-between;min-height:39px;text-align:left;padding:7px 8px;border-left:2px solid transparent;gap:8px}nav button[aria-pressed=true]{border-color:var(--ink);background:#ebe9e1}\n.rows{min-height:290px}.row{position:relative;display:block;width:100%;text-align:left;padding:10px 9px 10px 12px;min-height:87px;border-top:1px solid var(--rule)}.row:last-child{border-bottom:1px solid var(--rule)}.row b{display:block;font:600 15px/1.55 var(--song);margin:3px 0}.row:hover,.row[aria-current=true]{background:#eeece5}.row[aria-current=true]{box-shadow:inset 2px 0 var(--ink);padding-right:17px}.row[aria-current=true]::after{content:\"\";position:absolute;top:0;right:0;width:13px;height:13px;background:linear-gradient(45deg,#dcd8cc 0 46%,#c9c4b7 46% 52%,#f8f6ef 53%);pointer-events:none}.mono{font:12px ui-monospace,monospace}\n.text{padding:1px 0 0 11px;max-width:440px}.text h1{font:600 clamp(28px,3vw,40px)/1.37 var(--song);text-wrap:balance;margin:13px 0 14px;letter-spacing:.012em}\n.status{border:1px solid #a19e96;padding:2px 9px;display:inline-block;font-size:12px}.intro{margin:10px 0 21px}.action{border-block:1px solid var(--rule);padding:14px 0 16px;max-width:380px}.action strong{display:block;font:600 21px var(--song);margin:4px 0}.action p{margin:5px 0 0}\ndl{font-size:13px;margin:10px 0 0}dl div{display:grid;grid-template-columns:75px 1fr;gap:8px;margin:4px 0}dd{margin:0}\n.hint{position:absolute;right:45px;bottom:24px;color:var(--muted);font-size:12px;pointer-events:none}.help{display:inline-block;margin-left:12px}.back{display:none}\nfooter{width:min(1340px,calc(100% - 72px));margin:0 auto 20px;text-align:right;font-size:12px;color:var(--muted)}\n@container (max-width:1040px){main{grid-template-columns:105px 173px minmax(240px,370px) 1fr;gap:14px;margin-inline:25px}header{margin-inline:25px}.paper,footer{width:calc(100% - 34px)}}\n@container (max-width:700px){.paper{width:100%;margin:0 0 10px;min-height:0}.paper #ink{height:100%}header{margin:0 17px;height:72px}.brand{font-size:29px}.identity{gap:7px}.identity .quiet{display:none}.tools button{font-size:12px;padding-inline:9px}main{display:block;margin:0 16px;padding-bottom:290px}nav{display:flex;overflow:auto;border-right:0;padding:6px 0 9px;gap:7px}nav .top{display:none}nav button{white-space:nowrap;flex-shrink:0;width:auto;min-height:43px}nav button[aria-pressed=true]{border-color:transparent;border-bottom:2px solid var(--ink)}.letters .top{margin-top:6px}.text{display:none;padding:9px 0 0;background:none}.reading .text{display:block}.reading nav,.reading .letters{display:none}.back{display:block;min-height:44px;padding:4px 0}.hint{right:17px;bottom:12px}.intro{margin-bottom:15px}footer{width:100%;text-align:left;padding-inline:16px}}\n\n[hidden]{display:none!important}\nheader{gap:12px}.tools{flex-wrap:wrap;justify-content:flex-end}.tools label{display:flex;align-items:center;gap:5px}\n.tools input{width:clamp(95px,15vw,180px);padding:7px;border:1px solid var(--rule);background:#fffdfa;color:#222;font:inherit}\n.tools .primary{border-bottom:1px solid #443f38}.panel-note{margin:12px 42px 0;color:var(--muted);min-height:24px;pointer-events:none}\n.paper{min-height:750px}main{margin-top:12px}.empty{border-top:1px solid var(--rule);padding-top:12px;color:var(--muted)}.row small{color:var(--muted)}.row .row-meta{display:block;margin-top:3px;overflow-wrap:anywhere}.row .badge{margin-left:8px;color:#444}\n.text h1{overflow-wrap:anywhere}.text dd,.text .mono,.row span{overflow-wrap:anywhere}\n#pr-link{color:#34312a;text-underline-offset:.2em}.unread-label{font-size:12px}.detail-extra{margin-top:13px}\n@container (max-width:800px){header{margin:0 17px;height:auto;min-height:92px;flex-wrap:wrap;padding:12px 0;align-items:start}.tools{justify-content:flex-start}.tools button{min-height:36px}.brand{font-size:30px}.panel-note{margin-inline:17px}.paper{margin-top:0}}\n@container (max-width:700px){.paper{min-height:0}.text{padding-bottom:25px}.tools{gap:3px}.tools button{padding-inline:5px}header .quiet{display:none}}\n";
const body="\n<div class=\"paper\">\n<canvas id=\"ink\" tabindex=\"0\" role=\"button\" aria-label=\"宣纸留白：点击落墨，或按回车添一笔\"></canvas>\n<header><div class=\"identity\"><span class=\"brand\">尺素</span><span class=\"quiet\"><span data-zh=\"GitHub PR 收件箱\">GitHub PR 收件箱</span></span></div><form id=\"form\" class=\"tools\"><label><span class=\"quiet\">GitHub</span><input id=\"user\" aria-label=\"GitHub 用户名\" placeholder=\"GitHub 用户名\" maxlength=\"39\" required autocomplete=\"off\"></label><button id=\"lang\" type=\"button\" aria-label=\"Switch to English\">EN</button><button class=\"primary\" id=\"refresh\" type=\"submit\">刷新</button><button id=\"cached\" type=\"button\">上次结果</button><button id=\"read\" type=\"button\">标为已读</button><button id=\"undo\" type=\"button\">撤一笔</button><button id=\"clear\" type=\"button\">换纸</button></form></header>\n<p id=\"report\" class=\"panel-note\" role=\"status\">输入 GitHub 用户名，打开公开 PR 收件箱。</p><main id=\"desk\">\n<nav aria-label=\"信匣\"><h2 class=\"top\"><span data-zh=\"信匣\">信匣</span></h2><button data-k=\"all\"><span>全部</span><span></span></button><button data-k=\"fail\"><span>CI 失败</span><span></span></button><button data-k=\"wait\"><span>等待放行</span><span></span></button><button data-k=\"review\"><span>评审过期</span><span></span></button><button data-k=\"unread\"><span>未读</span><span></span></button></nav>\n<section class=\"letters\" aria-label=\"来信\"><h2 class=\"top\"><span data-zh=\"来信\">来信</span></h2><div class=\"rows\" id=\"rows\"></div></section>\n<article class=\"text\" id=\"detail\" hidden><button class=\"back\" id=\"back\">← 返回信匣</button><div class=\"quiet mono\" id=\"repo\"></div><h1 id=\"title\"></h1><span class=\"status\" id=\"status\"></span><p class=\"quiet intro\" id=\"intro\"></p><section class=\"action\"><span class=\"quiet\"><span data-zh=\"下一步\">下一步</span></span><strong id=\"next\"></strong></section><dl><div><dt class=\"quiet\"><span data-zh=\"当前提交\">当前提交</span></dt><dd class=\"mono\" id=\"sha\"></dd></div><div><dt class=\"quiet\"><span data-zh=\"状态依据\">状态依据</span></dt><dd id=\"evidence\"></dd></div></dl><div class=\"detail-extra\"><a id=\"pr-link\" target=\"_blank\" rel=\"noopener noreferrer\">在 GitHub 打开</a></div><ul id=\"changes\"></ul></article>\n</main><div class=\"hint\" id=\"hint\">轻点留白，让墨慢慢洇开</div></div>\n<footer>尺素 · <span data-zh=\"一纸山水\">一纸山水</span>　／　<span data-zh=\"公开 PR · 只读\">公开 PR · 只读</span></footer>\n";
function mountDesk(host, inboxRequest) {
const root=host.attachShadow({mode:"open"});const style=document.createElement("style");style.textContent=css;const shell=document.createElement("div");shell.className="shell";shell.innerHTML=body;root.append(style,shell);
const $=id=>root.getElementById(id),cvs=$("ink"),ctx=cvs.getContext("2d");
const localeKey='qwenpaw.github-pr-inbox.language';
let lang='zh-CN';
try { if(localStorage.getItem(localeKey)==='en')lang='en'; } catch {}
const tr=zh=>lang==='en'?(english[zh]||zh):zh;
let hint='轻点留白，让墨慢慢洇开';
function setHint(message){hint=message;$('hint').textContent=tr(message)}
let W=0,H=0,dpr=1,raf=0,seedNo=11,starter=true,marks=[];
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
function rand(seed){let a=seed>>>0;return ()=>{a=(Math.imul(1664525,a)+1013904223)>>>0;return a/4294967296}}
function plume(x,y,rx,ry,a,seed){const g=ctx.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,'rgba(31,34,31,'+a+')');g.addColorStop(.37,'rgba(37,39,35,'+a*.72+')');g.addColorStop(.74,'rgba(54,56,50,'+a*.23+')');g.addColorStop(1,'rgba(60,61,55,0)');const rn=rand(seed);
ctx.save();ctx.translate(x,y);ctx.scale(rx,ry);ctx.fillStyle=g;ctx.beginPath();for(let i=0;i<48;i++){let t=i*Math.PI/24,r=.9+rn()*.13;const xx=Math.cos(t)*r,yy=Math.sin(t)*r;i?ctx.lineTo(xx,yy):ctx.moveTo(xx,yy)}ctx.closePath();ctx.fill();ctx.restore()}
function ridge(x,y,width,height,alpha,seed){const rn=rand(seed), n=78;const peaks=[[.24,.46],[.43,1],[.60,.71],[.72,.64],[.86,.27]].map(([u,v])=>[u+(rn()-.5)*.09,v*(.72+rn()*.37)]);
const top=Array.from({length:n+1},(_,i)=>{const u=i/n;const env=Math.pow(Math.sin(Math.PI*u),.52);const z=peaks.reduce((v,[p,k])=>Math.max(v,k*Math.exp(-Math.pow((u-p)/.13,2))),0);return [x+(u-.5)*width,y-height*(z*env+(rn()-.5)*.11*env)]});
const g=ctx.createLinearGradient(0,y-height,0,y+height*.32);g.addColorStop(0,'rgba(38,41,37,'+alpha+')');g.addColorStop(.58,'rgba(47,50,45,'+alpha*.78+')');g.addColorStop(.84,'rgba(72,74,68,'+alpha*.29+')');g.addColorStop(1,'rgba(80,82,77,0)');ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(top[0][0],top[0][1]);top.slice(1).forEach(([xx,yy])=>ctx.lineTo(xx,yy));ctx.lineTo(x+width/2,y+height*.3);ctx.lineTo(x-width/2,y+height*.3);ctx.closePath();ctx.save();ctx.filter="blur(1px)";ctx.fill();ctx.restore();ctx.save();ctx.clip();for(let j=0;j<19;j++){const [xx,yy]=top[9+Math.floor(rn()*(n-18))];plume(xx,yy+height*.13,width*(.025+rn()*.105),height*(.10+rn()*.34),alpha*(.09+rn()*.26),seed+23*j)}ctx.restore();
for(let i=13;i<n-12;i+=3){const [xx,yy]=top[i];const k=rn();ctx.strokeStyle='rgba(37,41,38,'+alpha*(.04+rn()*.24)+')';ctx.lineWidth=.55+rn()*.85;ctx.beginPath();ctx.moveTo(xx,yy+1);ctx.quadraticCurveTo(xx+(k-.42)*height*.42,yy+height*.23,xx+(k-.32)*height*.62,yy+height*(.32+rn()*.41));ctx.stroke()}
}
function water(x,y,a,seed){const rn=rand(seed);for(let i=0;i<6;i++){const yy=y+i*5+rn()*5, xx=x+(rn()-.5)*73,l=14+rn()*78;const g=ctx.createLinearGradient(xx-l/2,0,xx+l/2,0);g.addColorStop(0,'transparent');g.addColorStop(.52,'rgba(58,60,57,'+a*(.25+rn()*.75)+')');g.addColorStop(1,'transparent');ctx.strokeStyle=g;ctx.lineWidth=.54+rn()*.55;ctx.beginPath();ctx.moveTo(xx-l/2,yy);ctx.quadraticCurveTo(xx,yy+(rn()-.5)*3,xx+l/2,yy+.5);ctx.stroke()}}
function reeds(x,y,s){
 ctx.save();ctx.translate(x,y);ctx.scale(s,s);
 plume(-12,2,64,14,.22,117);plume(-30,-5,31,8,.23,48);
 const rn=rand(2123);
 for(let i=0;i<10;i++){const a=-58+i*7+rn()*7, tall=15+rn()*36, lean=(rn()-.48)*43;
 ctx.strokeStyle='rgba(42,44,39,'+(.26+rn()*.33)+')';ctx.lineWidth=.6+rn()*.8;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(a,-rn()*7);ctx.quadraticCurveTo(a+lean*.15,-tall*.7,a+lean,-tall);ctx.stroke();
 for(let k=0;k<2;k++){const b=(k?-1:1)*(6+rn()*12),d=9+rn()*12, px=a+lean*.24,py=-tall*(.39+.21*k);ctx.fillStyle='rgba(46,46,40,'+(.17+rn()*.23)+')';ctx.beginPath();ctx.moveTo(px,py);ctx.quadraticCurveTo(px+b*.56,py-d*.55,px+b,py-d);ctx.quadraticCurveTo(px+b*.21,py-d*.87,px,py);ctx.fill();}
 }
 ctx.restore();
}
function boat(x,y,s){
 ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.strokeStyle='rgba(40,42,38,.66)';ctx.fillStyle='rgba(40,42,38,.63)';ctx.lineWidth=.9;ctx.lineCap='round';
 ctx.beginPath();ctx.moveTo(-20,-4);ctx.bezierCurveTo(-9,1,8,1,22,-5);ctx.quadraticCurveTo(16,2,6,3);ctx.quadraticCurveTo(-12,5,-20,-4);ctx.fill();
 ctx.beginPath();ctx.moveTo(-8,-1);ctx.quadraticCurveTo(-1,-12,8,-8);ctx.quadraticCurveTo(13,-7,17,-2);ctx.stroke();
 ctx.beginPath();ctx.moveTo(-11,-1);ctx.quadraticCurveTo(-9,-9,-4,-11);ctx.stroke();ctx.restore();
}
function upperWash(small){
 const x=W*(small?.456:.645), y=small?21:31, scale=small?.57:Math.min(1,W/1040);
 ctx.save();ctx.translate(x,y);ctx.scale(scale,scale);ctx.rotate(-.065);
 // A damp, tapering sweep; the concentrated ink feathers into the paper grain.
 const dash=[[-71,2,40,7,.078],[-54,1,45,9,.124],[-31,-1,44,8,.155],[-6,-3,44,6.4,.124],[20,-4,43,5,.077],[43,-5,33,3.4,.052],[68,-5,22,2.5,.031]];
 for(const [i,[xx,yy,rx,ry,a]] of dash.entries())plume(xx,yy,rx,ry,a,180+i*19);
 const rn=rand(215),g=ctx.createLinearGradient(-103,0,92,0);
 g.addColorStop(0,'transparent');g.addColorStop(.24,'rgba(48,48,43,.115)');g.addColorStop(.5,'rgba(48,48,43,.076)');g.addColorStop(1,'transparent');
 ctx.fillStyle=g;
 for(let i=0;i<114;i++){const xx=rn()*194-103,yy=(rn()-.5)*14-xx*.034;ctx.fillRect(xx,yy,rn()*3.4+.3,rn()*.9+.24)}
 ctx.restore();
}
const base=(small)=>small?[[.64,.79,.51,.09,.28,4],[.36,.873,.78,.092,.48,22]]:[[.84,.53,.38,.19,.24,4],[.89,.65,.35,.20,.40,22],[.84,.72,.35,.105,.34,36],[.92,.77,.27,.085,.44,88]];
function frame(now){raf=0;ctx.clearRect(0,0,W,H);const small=root.host.clientWidth<=700;
if(starter){upperWash(small);for(const [x,y,w,h,a,s] of base(small)){plume(x*W,y*H,w*W*.53,h*H*.62,a*.29,s);ridge(x*W,y*H,w*W,h*H,a,s)}water((small?.53:.82)*W,(small?.925:.815)*H,.23,94);water((small?.38:.69)*W,(small?.955:.856)*H,.18,31);const bankX=(small?.20:.103)*W, bankY=(small?.91:.883)*H;const boatX=(small?.56:W<1200?.79:.68)*W, boatY=(small?.925:.85)*H;reeds(bankX,bankY,small?.76:1.17);boat(boatX,boatY,small?.68:.82);water(boatX+4,boatY+6,.17,170);water(bankX+80,bankY+9,.15,74);water((small?.66:.59)*W,(small?.952:.89)*H,.15,77)}
let live=false;
for(const m of marks){const clock=reduced.matches?1:Math.max(0,Math.min(1,(now-m.at)/1250)), t=1-Math.pow(1-clock,3), x=m.x*W,y=m.y*H, wet=m.y>(small?.90:.76);if(clock<1)live=true;
const spread=(small?46:61)*(.18+.82*t);
plume(x,y,spread,spread*(wet?.26:.51),(.43-.15*t),m.seed);plume(x-2,y,spread*.49,spread*(wet?.16:.27),.43*(1-.53*t),m.seed+7);
if(wet)water(x,y+3,.45*t,m.seed+11);else{const w=(small?127:203)*(.38+t*.62),h=(small?42:79)*(.31+t*.69);ridge(x+w*.12,y+h*.40,w,h,.43*t,m.seed+11);}
}
if(live)raf=requestAnimationFrame(frame);
}
function render(){if(raf)cancelAnimationFrame(raf);raf=requestAnimationFrame(frame)}
function resize(){const r=cvs.getBoundingClientRect();W=r.width;H=r.height;dpr=Math.min(devicePixelRatio||1,2);cvs.width=Math.round(W*dpr);cvs.height=Math.round(H*dpr);ctx.setTransform(dpr,0,0,dpr,0,0);render()}
function paint(x,y){marks.push({x,y,at:performance.now(),seed:++seedNo*137});if(marks.length>32)marks.shift();$('undo').disabled=false;setHint('上部点出山色，下部墨散成水纹');render()}
cvs.addEventListener('click',e=>{const r=cvs.getBoundingClientRect();paint((e.clientX-r.left)/W,(e.clientY-r.top)/H)});
cvs.addEventListener('keydown',e=>{if(e.key!=='Enter'&&e.key!==' ')return;e.preventDefault();const i=marks.length%6;paint(root.host.clientWidth<=700?.26+i*.10:.64+i*.056,root.host.clientWidth<=700?.78+(i%3)*.08:.48+(i%4)*.11)});
$('undo').disabled=true;$('undo').onclick=()=>{marks.pop();$('undo').disabled=!marks.length;if(!marks.length)setHint(starter?'轻点留白，让墨慢慢洇开':'新纸已铺开，点击留白落墨');render()};
$('clear').onclick=()=>{starter=false;marks=[];$('undo').disabled=true;setHint('新纸已铺开，点击留白落墨');render()};
const observer=new ResizeObserver(resize);observer.observe(cvs);

const labels={approval_required:'等待放行',failed:'CI 失败',running:'CI 运行中',passed_observed:'观察到的 CI 已通过',current:'机器人已审当前提交',stale:'机器人评审已过期',conflicting:'有合并冲突',clear:'未发现合并冲突',unknown:'未核实'};
const causes={rate_limited:'GitHub 匿名接口限流',partial:'部分明细未能核实',timeout:'GitHub 请求超时',network:'无法连接 GitHub',invalid_username:'GitHub 用户名无效'};
const status=row=>row.conflict==='conflicting'?'conflicting':row.ci==='failed'?'failed':row.review==='stale'?'stale':row.ci;
const nameOf=k=>tr(labels[k]||labels.unknown);
const node=(tag,t,cl)=>{const e=document.createElement(tag);e.textContent=t;if(cl)e.className=cl;return e};
const nav=[...root.querySelectorAll('nav button')];
const filters={all:()=>true,fail:([,r])=>r.ci==='failed'||r.conflict==='conflicting',wait:([,r])=>r.ci==='approval_required',review:([,r])=>r.review==='stale',unread:([key])=>Object.hasOwn(data.unread,key)};
const keyFormat=/^[\w.-]+\/[\w.-]+#[1-9][0-9]*$/;
let data={rows:{},unread:{}}, selected='',filter='all', pending=null, disposed=false;
const small=()=>root.host.clientWidth<=700;
function allRows(){return Object.entries(data.rows).filter(([k,r])=>keyFormat.test(k)&&r&&typeof r==='object').sort(([,a],[,b])=>priority(a)-priority(b))}
const shortSHA=value=>typeof value==='string'&&/^[a-f0-9]{40}$/.test(value)?value.slice(0,7):'';
let fromCache=false;
function clockLabel(value){
 const date=new Date(value);
 return Number.isFinite(date.getTime())?date.toLocaleString(lang==='en'?'en-GB':'zh-CN',{hour12:false}):'';
}
function evidenceLine(row,field){
 const label={ci:'CI',review:lang==='en'?'Review':'评审',conflict:lang==='en'?'Merge':'合并'}[field];
 const current=row[field]&&row[field]!=='unknown';
 const old=row.last_known?.[field];
 const at=clockLabel((current?row.checked_at?.[field]:old?.at)||'');
 const observed=current&&at&&!fromCache;
 const statusText=current?nameOf(row[field]):tr('未核实');
 const value=old&&!current?statusText+' / '+nameOf(old.value):statusText;
 const age=at?(observed?(lang==='en'?'Verified ':'已核实 '):(lang==='en'?'Last verified ':'上次核实 '))+at:(lang==='en'?'Verification time unavailable':'核实时间未知');
 return label+': '+value+' · '+age;
}
function priority(r){return ['conflicting','failed','stale','approval_required','running','unknown','passed_observed'].indexOf(status(r))}
function showDetail(){
 const row=data.rows[selected];$('detail').hidden=!row;
 if(!row)return;
 const [repo,num]=selected.split('#');
 const link='https://github.com/'+repo.split('/').map(encodeURIComponent).join('/')+'/pull/'+num;
 $('repo').textContent=selected;$('title').textContent=row.title||selected;$('status').textContent=nameOf(status(row));
 $('intro').textContent=tr(row.ci==='approval_required'?'工作流尚待批准或操作。不是测试失败。':row.ci==='passed_observed'?'观察到当前提交的工作流通过，不代表所有必需检查均通过。':row.ci==='failed'?'当前提交的已观察工作流未通过。':'阅读下方可核实的状态；未知不等于通过。');
 $('next').textContent=tr({conflicting:'检查基线分支',failed:'查看失败作业',stale:'查看机器人评审',approval_required:'等待维护者放行'}[status(row)]||'查看 GitHub 原始记录');
 $('sha').textContent=row.head||tr('未知');$('evidence').replaceChildren(...['ci','conflict','review'].map(field=>node('div',evidenceLine(row,field))));
 let url=link,label='在 GitHub 打开';
 if(row.review==='stale'&&Number.isSafeInteger(row.comment)&&!['failed','conflicting'].includes(status(row))){url=link+'#issuecomment-'+row.comment;label='查看评审原文'}
 else if(Number.isSafeInteger(row.workflow)&&row.conflict!=='conflicting'){url='https://github.com/'+repo.split('/').map(encodeURIComponent).join('/')+'/actions/runs/'+row.workflow;label='查看工作流'}
 $('pr-link').href=url;$('pr-link').textContent=tr(label);
 $('changes').replaceChildren(...(Array.isArray(data.unread[selected])?data.unread[selected].map(t=>node('li',translateChange(t))):[]));
}
function renderRows({restore=false}={}){
 const list=allRows(), visible=list.filter(filters[filter]);
 if(!visible.some(([key])=>key===selected)){
   selected=visible[0]?.[0]||'';$('desk').classList.remove('reading');
 }
 nav.forEach(b=>{b.setAttribute('aria-pressed',String(b.dataset.k===filter));b.lastElementChild.textContent=list.filter(filters[b.dataset.k]).length});
 $('rows').replaceChildren(...visible.map(([key,row])=>{
   const b=node('button','','row');b.type='button';b.setAttribute('aria-current',String(key===selected));
   const head=shortSHA(row.head), reviewed=shortSHA(row.reviewed_head);
   const pair=head&&reviewed&&row.review==='stale'?(lang==='en'?'Reviewed ':'评审 ')+reviewed+' → '+(lang==='en'?'Head ':'当前 ')+head:head;
   b.append(node('span',key,'mono quiet'),node('b',row.title||key),node('small',nameOf(status(row))));
     if(pair)b.append(node('small',pair,'row-meta mono quiet'));
   const times=Object.values(row.checked_at||{}).concat(Object.values(row.last_known||{}).map(x=>x.at));
   const last=clockLabel(times.filter(Boolean).sort().at(-1)||'');
   if(last)b.append(node('small',(lang==='en'?'Last verified ':'上次核实 ')+last,'row-meta quiet'));
   if(Object.hasOwn(data.unread,key))b.append(node('span',tr('未读'),'badge'));
   b.onclick=()=>{selected=key;$('desk').classList.add('reading');renderRows({restore:!small()});if(small())$('back').focus()};return b;
 }));
 if(!visible.length)$('rows').append(node('p',tr(list.length?'这个分类暂无来信。':'暂无可显示的公开 PR。'),'empty'));
 showDetail();
 if(restore)$('rows').querySelector('[aria-current=true]')?.focus();
}
async function request(action){
 if(pending||disposed)return;
 const username=$('user').value.trim().toLowerCase();
 if(!/^[a-z0-9](?:[a-z0-9-]{0,37}[a-z0-9])?$/.test(username)||username.includes('--')){message={kind:'text',text:'请输入有效的 GitHub 用户名。'};showReport();$('user').focus();return}
 const ctrl=new AbortController();pending=ctrl;
 const focus=root.activeElement;const buttons=[$('refresh'),$('cached'),$('read')];buttons.forEach(b=>b.disabled=true);$('user').readOnly=true;
 message={kind:'text',text:action==='refresh'?'正在查公开 PR…':'正在读取本地收件箱…'};showReport();
 try{
  const d=await inboxRequest(username,action,ctrl.signal);
  if(disposed)return;
  if(!d||d.username!==username||!d.rows||!d.unread)throw new Error('host');
  if(data.username!==username){selected='';filter='all';$('desk').classList.remove('reading')}
  data=d;fromCache=action!=='refresh'||Boolean(d.error);renderRows();
  message={kind:'snapshot',data:d,action}; showReport();
 }catch{
  if(!disposed){message={kind:'text',text:'QwenPaw 收件箱未响应。没有改动当前显示的缓存。'};showReport()}
 }finally{
  if(!disposed){buttons.forEach(b=>b.disabled=false);$('user').readOnly=false;if(focus&&(!root.activeElement||root.activeElement===focus))focus.focus()}
  pending=null;
 }
}
const staticControls={refresh:'刷新',cached:'上次结果',read:'标为已读',undo:'撤一笔',clear:'换纸',back:'← 返回信匣'};
const tabLabels={all:'全部',fail:'CI 失败',wait:'等待放行',review:'评审过期',unread:'未读'};
const evidenceTerms = {'CI failed':'CI 失败','CI waiting for action':'等待放行','CI running':'CI 运行中',
 'observed CI passed':'观察到的 CI 已通过','bot review is for current commit':'机器人已审当前提交',
 'bot reviewed an older commit':'机器人评审已过期','merge conflict':'有合并冲突',
 'no merge conflict':'未发现合并冲突','unknown':'未知'};
function translateChange(line){
 if(lang==='en'||typeof line!=='string')return line;
 const m=/^(ci|review|conflict): (.+) → (.+)$/.exec(line);
 if(!m)return line;
 return ({ci:'CI',review:'评审',conflict:'合并状态'}[m[1]])+'：'+(evidenceTerms[m[2]]||m[2])+' → '+(evidenceTerms[m[3]]||m[3]);
}
let message={kind:'text',text:'输入 GitHub 用户名，打开公开 PR 收件箱。'};
function showReport(){
 if(message.kind==='text'){$('report').textContent=tr(message.text);return}
 const {data:d,action}=message, username=d.username;
 const list=Object.values(d.rows), count=list.filter(row=>!row.listed_only).length;
 const unread=Object.keys(d.unread).length;
 const warning=d.warnings?.length?tr(' · 明细可能不全，未核实不等于通过。'):'';
 const at=clockLabel(d.last_scan||'');
 if(d.error){
  const reason=tr(causes[d.error]||'刷新失败');
  $('report').textContent=lang==='en'?reason+(at?'. Saved scan from '+at+' and unread changes were kept.':'. No saved scan yet.'):reason+'。'+(at?'保留 '+at+' 的上次结果，未读未变。':'还没有缓存。');
 }else if(!at){
  $('report').textContent='@'+username+(lang==='en'?' has no saved scan. Click Refresh to check.':' 还没有缓存，点「刷新」查询。');
 }else{
  $('report').textContent='@'+username+' · '+count+'/'+d.total+(lang==='en'?' PR details returned · '+unread+' unread · '+(action==='refresh'?'Checked ':'Last checked '):' 条 PR 明细 · '+unread+' 条未读 · '+(action==='refresh'?'查询于 ':'上次查询 '))+at+warning;
 }
 if(d.error==='rate_limited'||d.warnings?.includes('rate_limited')){
  const when=Number.isFinite(d.retry_at)&&d.retry_at*1000>Date.now()?clockLabel(d.retry_at*1000):'';
  if(!d.error)$('report').textContent+=' · '+tr(causes.rate_limited);
  if(when)$('report').textContent+=lang==='en'?' · Retry after '+when:' · 预计 '+when+' 后可重试';
 }
}
function renderLanguage(){
 shell.lang=lang;
 for(const [id,text] of Object.entries(staticControls))$(id).textContent=tr(text);
 root.querySelectorAll('[data-zh]').forEach(n=>n.textContent=tr(n.dataset.zh));
 nav.forEach(b=>b.firstElementChild.textContent=tr(tabLabels[b.dataset.k]));
 root.querySelector('nav').setAttribute('aria-label',tr('信匣'));
 root.querySelector('.letters').setAttribute('aria-label',tr('来信'));
 $('user').placeholder=tr('GitHub 用户名');
 $('user').setAttribute('aria-label',tr('GitHub 用户名'));
 cvs.setAttribute('aria-label',tr('宣纸留白：点击落墨，或按回车添一笔'));
 $('lang').textContent=lang==='en'?'中文':'EN';
 $('lang').setAttribute('aria-label',lang==='en'?'切换到中文':'Switch to English');
 setHint(hint);showReport();renderRows();
}
$('lang').onclick=()=>{
 lang=lang==='en'?'zh-CN':'en';
 try{localStorage.setItem(localeKey,lang)}catch{}
 renderLanguage();
};
nav.forEach(b=>b.onclick=()=>{filter=b.dataset.k;renderRows()});
$('form').onsubmit=e=>{e.preventDefault();request('refresh')};
$('cached').onclick=()=>request('cached');$('read').onclick=()=>request('mark_all_read');
$('back').onclick=()=>{$('desk').classList.remove('reading');$('rows').querySelector('[aria-current=true]')?.focus()};
renderLanguage();
return ()=>{disposed=true;pending?.abort();observer.disconnect();cancelAnimationFrame(raf)};

}

const sdk=window.QwenPaw;
const pluginId='github-pr-inbox';
const routeId='github-pr-inbox.desk';
const React=sdk.host.React;
async function inboxRequest(username,action,signal){
 const response=await sdk.host.fetch('/github-pr-inbox/inbox',{
   method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({username,action}),signal,
 });
 return response.json();
}
function DeskView(){
 const mount=React.useRef(null);
 React.useEffect(()=>{
   const host=document.createElement('div');mount.current.append(host);
   const unmount=mountDesk(host,inboxRequest);
   return ()=>{unmount();host.remove()};
 },[]);
 return React.createElement('div',{ref:mount,'aria-label':'尺素 GitHub PR 收件箱'});
}
function Page(){
 const agent=sdk.host.useSelectedAgent();
 return React.createElement(DeskView,{key:agent?.id||''});
}
sdk.menu.add(pluginId,{id:routeId,label:'尺素',location:'primary.agentScoped',icon:React.createElement('svg',{width:16,height:16,viewBox:'0 0 24 24',fill:'none',stroke:'currentColor',strokeWidth:1.5,'aria-hidden':true},React.createElement('rect',{x:3,y:5,width:18,height:14,rx:1}),React.createElement('path',{d:'m3 6 9 7 9-7'})),route:routeId});
sdk.route.add(pluginId,{id:routeId,path:'/github-pr-inbox/desk',component:Page});
