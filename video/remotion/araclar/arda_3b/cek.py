import sys,time,base64,os
from playwright.sync_api import sync_playwright
import http.server,threading,functools
a,b,st,out=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),sys.argv[4];port=int(sys.argv[5]) if len(sys.argv)>5 else 8811
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory='/home/claude/w/u3d'));threading.Thread(target=sv.serve_forever,daemon=True).start()
os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=br.new_page();g.on('console',lambda m:print('js',m.text[:200]));g.on('pageerror',lambda e:print('HATA',e));g.goto(f'http://127.0.0.1:{port}/i.html');g.wait_for_function('window.hazir',timeout=25000)
    n=0;t0=time.time();i0=round(a*60);i1=round(b*60);s=max(1,round(st*60))
    for f in range(i0,i1,s):
        o=f'{out}/{f:05d}.jpg'
        if os.path.exists(o):continue
        d=g.evaluate('t=>{ciz(t);return c.toDataURL("image/jpeg",.93)}',f/60);open(o+'.t','wb').write(base64.b64decode(d.split(',')[1]));os.rename(o+'.t',o);n+=1
    print(n,'kare',round((time.time()-t0)/max(n,1),2),'sn/kare')
