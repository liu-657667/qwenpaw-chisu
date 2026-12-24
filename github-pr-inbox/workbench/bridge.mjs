// Fixed JSON-lines bridge for QwenPaw. Vendored v1.0.0 core; HTTP goes through Python's scoped host adapter.
import readline from 'node:readline';
import {scanReport,github,githubCooldown} from './report.js';
import {inspectCI, validTarget} from './ci.js';
import {localRepositories,listForks,compareFork} from './repositories.js';
import {weeklyReport,validEnd} from './weekly.js';
const rl=readline.createInterface({input:process.stdin,crlfDelay:Infinity});
const send=value=>process.stdout.write(JSON.stringify(value)+'\n');
const waiting=new Map();let n=0,started=false;
const login=/^[a-z\d](?:[a-z\d-]{0,37}[a-z\d])?$/i;
const slug=/^[a-z\d_.-]{1,100}$/i;
const positive=x=>Number.isSafeInteger(x)&&x>0;
function fetcher(url){return new Promise((resolve,reject)=>{const id=++n;waiting.set(id,{resolve,reject});send({kind:'get',id,url:String(url)});});}
async function work(msg){
  const {op,body={},cooldownUntil=0,roots=[]}=msg;
  if(Number(process.versions.node.split('.')[0])<22)return send({kind:'result',status:503,data:{error:'Silkletter workbench requires Node.js 22+ on the QwenPaw host.'},cooldown:cooldownUntil});
  githubCooldown.until=Number.isFinite(cooldownUntil)?cooldownUntil:0;
  const clock=Date.now,options={fetcher,cooldown:githubCooldown,clock};
  try{
    if(op==='repositories' && body.action==='local'){
      // Only Python can submit configured roots; UI requests cannot supply paths.
      return send({kind:'result',status:200,data:await localRepositories({roots:Array.isArray(roots)?roots:[],clock}),cooldown:githubCooldown.until});
    }
    if(githubCooldown.until>clock())return send({kind:'result',status:429,data:{error:'GitHub API cooldown',retryAt:githubCooldown.until},cooldown:githubCooldown.until});
    let data;
    if(op==='scan'&&typeof body.login==='string'&&login.test(body.login)) data=await scanReport(body.login,options);
    else if(op==='repositories'&&typeof body.login==='string'&&login.test(body.login)){
      const get=github(options);
      if(body.action==='list') data=await listForks(body.login,{get,clock});
      else if(body.action==='compare'&&typeof body.repo==='string'&&slug.test(body.repo)&&!['.','..'].includes(body.repo))data=await compareFork(body.login,body.repo,{get,clock});
    }else if(op==='ci'&&validTarget(body)&&['summary','jobs'].includes(body.action)&&(body.action!=='jobs'||positive(body.runId)&&/^[a-f\d]{40}$/i.test(body.head??''))) data=await inspectCI(body,options);
    else if(op==='weekly'&&typeof body.login==='string'&&login.test(body.login)&&validEnd(body.end,clock()))data=await weeklyReport(body,options);
    if(!data)return send({kind:'result',status:400,data:{error:'Invalid request'},cooldown:githubCooldown.until});
    send({kind:'result',status:200,data,cooldown:githubCooldown.until});
  }catch(e){send({kind:'result',status:githubCooldown.until>clock()?429:502,data:{error:String(e?.message||'GitHub request failed').slice(0,240),...(githubCooldown.until>clock()?{retryAt:githubCooldown.until}:{})},cooldown:githubCooldown.until});}
}
rl.on('line',line=>{
  let msg;try{msg=JSON.parse(line)}catch{return;}
  if(!started){started=true;void work(msg).finally(()=>rl.close());return;}
  const w=waiting.get(msg.id);if(!w)return;waiting.delete(msg.id);
  if(msg.error){w.reject(Error('Public GitHub request unavailable'));return;}
  try{w.resolve(new Response(msg.text,{status:msg.status,headers:msg.headers}));}catch(e){w.reject(e);}
});
