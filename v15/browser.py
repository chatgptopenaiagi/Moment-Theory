"""Offline smoke tests. Requires Firefox and geckodriver on PATH."""
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import subprocess
from threading import Thread
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
LOCAL = '127.0.0.1'


@contextmanager
def session(dark):
    with subprocess.Popen(['geckodriver', '--host', LOCAL, '--port', '0'],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) as proc:
        reader = None
        try:
            line = proc.stdout.readline()
            if 'Listening on 127.0.0.1:' not in line:
                raise RuntimeError(line)
            base = 'http://' + line.split()[-1] + '/'
            def drain():
                for _ in proc.stdout:
                    pass
            reader = Thread(target=drain, daemon=True)
            reader.start()

            def api(method, path, payload=None):
                body = None if payload is None else json.dumps(payload).encode()
                req = urllib.request.Request(base + path, body, {'Content-Type':'application/json'}, method=method)
                with urllib.request.urlopen(req, timeout=100) as response:
                    return json.load(response)['value']

            options = {'args':['-headless'], 'prefs':{'ui.systemUsesDarkTheme':dark}}
            session_id = api('POST', 'session', {'capabilities':{'alwaysMatch':{
                'browserName':'firefox', 'moz:firefoxOptions':options}}})['sessionId']
            base += 'session/' + session_id
            try:
                yield lambda path, data: api('POST', '/' + path, data)
            finally:
                api('DELETE', '')
        finally:
            proc.terminate()
            proc.wait(timeout=10)
            if reader is not None:
                reader.join()


def check(post, url, dark):
    post('window/rect', {'width':1300, 'height':960})
    post('url', {'url':url})
    for lang in ('en','ro','de'):
        for width in (360,768,1240):
            post('execute/async', {'args':[width,lang], 'script':"""
              const [width,lang,done]=arguments, f=document.createElement('iframe')
              f.style='display:block;border:none;width:'+width+'px;height:840px'
              f.onload=()=>done(true)
              f.src='index.html?lang='+lang
              document.body.replaceChildren(f)
            """})
            result = post('execute/sync', {'args':[], 'script':"""
              const d=document.querySelector('iframe').contentDocument,k=id=>d.getElementById(id)
              const hit=()=>k('capital').querySelector('b')?.textContent
              const edit=(id,val,event='input')=>{
                k(id).value=val
                k(id).dispatchEvent(new Event(event))
              }
              const meter=()=>Array.from(k('coverage').querySelectorAll('meter'),m=>m.value)
              k('routes').click()
              edit('month',9)
              const output=[d.documentElement.lang,d.documentElement.scrollWidth,
                d.defaultView.matchMedia('(prefers-color-scheme: dark)').matches,
                hit(),k('paths').querySelectorAll('tr').length,
                k('evidence').textContent.includes('STALE'),k('error').textContent,meter()]
              edit('slice','1/1','change')
              output.push(meter())
              edit('cash',1000000)
              k('routes').click()
              output.push(!k('paths').textContent && !k('capital').textContent)
              k('run').click()
              output.push(hit())
              return output
            """})
            assert result == [lang,width,bool(dark),'317',20,True,'',
                              [68,112,120,116,120],[160]*5,True,'0'], result
            print(json.dumps(result), flush=True)


if __name__ == '__main__':
    handler = partial(SimpleHTTPRequestHandler, directory=ROOT/'docs')
    with ThreadingHTTPServer((LOCAL, 0), handler) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            for dark in (0,1):
                with session(dark) as post:
                    check(post, f'http://{LOCAL}:{server.server_port}/lab/index.html', dark)
        finally:
            server.shutdown()
