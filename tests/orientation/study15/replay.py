"""Drive one exported independent-stops level with Chromium and report observed results."""
import functools
import http.server
import json
import os
from pathlib import Path
import sys
import threading

from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve()
level = next((root/'levels').glob('*.html'))
manifest = json.loads(next(f for f in (root/'recipe').glob('*.json') if f.name != 'game.json').read_text())
rules = manifest['game']['mechanics']
stops = [m['at'][:2] for m in rules if m['kind']=='deliver']
sources = [p['at'][:2] for m in rules if m['kind']=='collect' for p in m['pickups']]
assert stops and sources, 'Expected pickups and deliveries'
clock = next((m for m in rules if m['kind']=='clock'), {})
# Match the core clock's hour/rate fallbacks even for invalid authored values.
start, rate = clock.get('start'), clock.get('rate')
def number(value):
    return type(value) in (int, float)
start = start if number(start) and 0 <= start < 24 else 8
rate = rate if number(rate) and 0 < rate <= 60 else 2
seconds = (18-start)*60/rate
assert 0 < seconds <= 600


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


server = http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(root)))
threading.Thread(target=server.serve_forever,daemon=True).start()


def capture(route):
    res = route.fetch()
    assert 'const _capture = false;' in res.text()
    route.fulfill(response=res,body=res.text().replace('const _capture = false;','const _capture = true;'))


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'),args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
    page = browser.new_page(viewport=dict(width=840,height=500))
    page.on('pageerror', lambda e: print(str(e)[:200],file=sys.stderr))
    page.route('**/levels/*.html', capture)
    for name, route in [('forward',[stops[0],*sources,stops[0],sources[0],*stops]),
                        ('reverse',[*sources,*reversed(stops)]), ('idle',[])]:
        page.goto(f'http://127.0.0.1:{server.server_port}/levels/{level.name}')
        page.wait_for_function('window.__mojCapture?.ready',timeout=30000)
        data = page.evaluate("""([route,seconds])=>{
          const c=window.__mojCapture, steps=[];
          function record(at,arrived) {
            const p=c.probe();
            steps.push({at,arrived,t:p.t,hud:p.hud,result:p.game?.result});
            return p.game?.ended;
          }
          if(!route.length){
            for(let i=0;i<(seconds+3)*30;i++) {
              c.step({dt:1/30,draw:false});
              if(i%30===29 && record('idle',true)) break;
            }
          }
          for(const target of route){
            const w=c.compileWalkTo({target,dt:1/30});
            if(record(target,w.arrived))break;
          }
          return steps;
        }""",[route,seconds])
        print(json.dumps(dict(run=name,steps=data if route else data[-4:])),flush=True)
    browser.close()
server.shutdown()
