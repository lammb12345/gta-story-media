import json,base64,urllib.request,sys,subprocess
from concurrent.futures import ThreadPoolExecutor
key=sys.stdin.read().strip()
P="Remove all burned-in subtitle and caption text overlays (Hebrew words with black outline) from this video frame. Reconstruct the hidden areas naturally (shirt, background, hands). Keep the person, face, expression, pose, lighting, colors and everything else exactly identical. Output a crisp high-resolution photo. No text."
def run(n):
    b=base64.b64encode(open(f'/tmp/hl/e/{n}.jpg','rb').read()).decode()
    body={"contents":[{"parts":[{"inline_data":{"mime_type":"image/jpeg","data":b}},{"text":P}]}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"9:16"}}}
    url="https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent?key="+key
    err=''
    for t in range(3):
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(url,data=json.dumps(body).encode(),headers={'Content-Type':'application/json'}),timeout=300))
            for p in r['candidates'][0]['content']['parts']:
                d=p.get('inlineData') or p.get('inline_data')
                if d:
                    open(f'/tmp/hl/e/out_{n}.png','wb').write(base64.b64decode(d['data']))
                    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'/tmp/hl/e/out_{n}.png','-vf','scale=1080:1920','-q:v','3',f'/tmp/hl/e/ok_{n}.jpg'])
                    return n+' ok'
            err='noimg'
        except Exception as e: err=str(e)
    return n+' fail '+err
names=sys.argv[1:]
with ThreadPoolExecutor(6) as ex:
    for x in ex.map(run,names): print(x)
