"""Run with Playwright Chromium plus REACT_UMD_DIR (React 18 & ReactDOM 18 UMD).
The test mounts the shipped menu/route and uses a fixed GitHub response, not a live host.
"""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]
assets=Path(os.environ["REACT_UMD_DIR"])
bundle=root/'github-pr-inbox/web/legacy.js'
url='http://127.0.0.1:28195'
with sync_playwright() as p:
 args=["--no-sandbox","--disable-gpu","--disable-dev-shm-usage"]
 exe=os.environ.get("CHROMIUM")
 b=p.chromium.launch(args=args,**({"executable_path":exe} if exe else {}))
 for width in (1440,390):
  page=b.new_page(viewport={"width":width,"height":940},reduced_motion="reduce")
  errors=[]
  page.on("pageerror",lambda err:errors.append(str(err)))
  page.route(url+'/**',lambda r:r.fulfill(content_type='text/html',body='<meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>body{margin:0}</style><div id="root"></div>'))
  def mount():
   page.goto(url)
   page.add_script_tag(path=str(assets/'react/umd/react.development.js'))
   page.add_script_tag(path=str(assets/'react-dom/umd/react-dom.development.js'))
   page.evaluate("""()=> {
    const app=ReactDOM.createRoot(document.getElementById('root')), routes=new Map();
    window.calls=[];window.unavailable=false;
    const key='owner/repo#4', rows = {
     [key]:{title:'Keep the original PR title',head:'a'.repeat(40),ci:'approval_required',conflict:'unknown',review:'stale',reviewed_head:'c'.repeat(40),workflow:12,comment:17,checked_at:{ci:'2026-12-18T05:30:00Z',review:'2026-12-18T05:31:00Z'}},
     'owner/repo#5':{title:'Second letter',head:'b'.repeat(40),ci:'failed',conflict:'clear',review:'unknown',workflow:18},
     'owner/repo#6':{title:'Unverified letter',head:null,ci:'unknown',conflict:'unknown',review:'unknown',listed_only:true}};
    window.QwenPaw={host:{React,useSelectedAgent:()=>({id:'default'}),
     fetch:(_url,opts)=>{const req=JSON.parse(opts.body);calls.push(req.action);
      return new Promise(resolve=>setTimeout(()=>resolve({json:async()=>({
       username:req.username,rows,unread:{[key]:['ci: unknown → CI waiting for action'],'owner/repo#6':['ci: passed → CI failed']},
       warnings:['partial'],total:3,last_scan:'2026-12-18T05:36:53Z',error:window.unavailable?'rate_limited':null,retry_at:window.unavailable?Math.ceil(Date.now()/1000)+90:null})}),350));}},
     route:{add:(_id,r)=>routes.set(r.id,r)},menu:{add:(_id,m)=>{const Menu=routes.get(m.route).component;app.render(React.createElement(Menu));}}};
    // SDK declares the menu first. Simulate the host selecting its registered route after both declare.
    QwenPaw.menu.add=(_id,m)=>{setTimeout(()=>app.render(React.createElement(routes.get(m.route).component)),0)};
   }""")
   page.add_script_tag(path=str(bundle))
   page.locator('#lang').wait_for()
  mount()
  assert page.locator('.shell').get_attribute('lang')=='zh-CN'
  page.get_by_role('textbox',name='GitHub 用户名').fill('Example')
  page.get_by_role('button',name='刷新',exact=True).click()
  page.locator('.row').first.wait_for()
  page.locator('nav button[data-k=wait]').click()
  page.locator('.row').click()
  assert page.locator('#title').inner_text()=='Keep the original PR title'
  assert page.locator('#changes li').inner_text()=='CI：未知 → 等待放行'
  assert "评审 ccccccc → 当前 aaaaaaa" in page.locator('.row').inner_text()
  assert "已核实" in page.locator('#evidence').inner_text()
  canvas=page.locator('#ink')
  canvas.focus();page.keyboard.press('Enter')
  assert page.get_by_role('button',name='撤一笔').is_enabled()
  page.get_by_role('button',name='Switch to English').click()
  assert page.locator('.shell').get_attribute('lang')=='en'
  assert page.locator('#title').inner_text()=='Keep the original PR title'
  assert page.locator('#status').inner_text()=='Bot review is stale'
  assert page.locator('#intro').inner_text().endswith('This is not a test failure.')
  assert page.locator('#changes li').inner_text()=='ci: unknown → CI waiting for action'
  assert page.get_by_role('button',name='Undo ink').is_enabled()
  assert page.get_by_role('textbox',name='GitHub username').input_value()=='Example'
  assert page.locator('nav button[data-k=wait]').get_attribute('aria-pressed')=='true'
  assert page.evaluate('calls')==['refresh']
  assert '2/3 PR details returned · 2 unread' in page.locator('#report').inner_text()
  if width==390: page.locator('#back').click()
  page.locator('nav button[data-k=unread]').click()
  letter=page.locator('.row').filter(has_text='Unverified letter')
  expect_letter=letter.inner_text()
  assert 'Unverified' in expect_letter and 'Unread' in expect_letter
  page.locator('nav button[data-k=wait]').click()
  page.locator('.row').click()
  assert page.locator('.shell').evaluate('x=>x.scrollWidth<=x.clientWidth+1')
  if width==1440: page.screenshot(path='chisu-english-preview.png')
  page.evaluate('window.unavailable=true')
  page.get_by_role('button',name='Refresh',exact=True).click()
  page.get_by_role('button',name='切换到中文').click()
  assert page.locator('#report').inner_text().startswith(('正在','GitHub 匿名'))
  page.wait_for_function("""()=>document.querySelector('#root [aria-label]').firstElementChild.shadowRoot.querySelector('#report').textContent.includes('GitHub 匿名接口限流')""")
  assert "后可重试" in page.locator('#report').inner_text()
  assert "上次核实" in page.locator('#evidence').inner_text()
  assert page.evaluate('calls')==['refresh','refresh']
  assert page.locator('#title').inner_text()=='Keep the original PR title'
  page.get_by_role('button',name='Switch to English').click()
  assert page.locator('#report').inner_text().startswith('GitHub anonymous rate limit reached')
  assert "Retry after" in page.locator('#report').inner_text()
  mount()
  assert page.locator('.shell').get_attribute('lang')=='en'  and page.evaluate('calls')==[]
  assert not errors, errors
  print(width,'PASS: switch both ways, preserve selection, filter, username and ink; localized pending and failure; remember preference; no fetch on switch/reload')
