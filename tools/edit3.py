import json,base64,urllib.request,sys,subprocess,time
key=sys.stdin.read().strip()
CLEAN="Remove ALL overlay graphics from this video frame: the Hebrew subtitle words with purple/white boxes near the bottom, the small logo box at the top-left, and the purple podcast badge at the top. Reconstruct the hidden areas naturally. Keep the person EXACTLY identical: same face, same expression, same eyes and mouth, same hands and pose, same clothes, lighting and background. No text, no logos."
jobs=[('036_62',CLEAN,None),('009_26',CLEAN,None),('006_26',CLEAN,None),('010_3',CLEAN,None),
 ('stairs',"Soft 3D clay render, a staircase of five large rounded steps rising from left to right; on each step sits a different kid's object in order: a toy scooter, a bicycle, a simple flip phone, a tablet, and at the very top a modern smartphone glowing softly. Warm studio light, navy blue, cyan and white palette with one warm yellow accent, flat light cream background, lots of empty space at the top third, centered composition, no people, no text, no logos.",'9:16')]
def call(parts,ar):
    body={"contents":[{"parts":parts}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":ar}}}
    url="https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent?key="+key
    r=json.load(urllib.request.urlopen(urllib.request.Request(url,data=json.dumps(body).encode(),headers={'Content-Type':'application/json'}),timeout=300))
    for p in r['candidates'][0]['content']['parts']:
        d=p.get('inlineData') or p.get('inline_data')
        if d: return base64.b64decode(d['data'])
for name,prompt,ar in jobs:
    parts=[{"text":prompt}]
    if ar is None:
        src=f'/tmp/hl/s/{name}.jpg'
        parts=[{"inline_data":{"mime_type":"image/jpeg","data":base64.b64encode(open(src,'rb').read()).decode()}},{"text":prompt}]
    for t in range(3):
        try:
            img=call(parts,ar or '9:16')
            if img:
                open(f'/tmp/hl/s/o_{name}.png','wb').write(img)
                subprocess.run(['ffmpeg','-threads','1','-filter_threads','1','-y','-loglevel','error','-i',f'/tmp/hl/s/o_{name}.png','-vf','scale=1080:1920','-q:v','4',f'/tmp/hl/s/ok_{name}.jpg'])
                print(name,'ok',flush=True); break
        except Exception as e: print(name,'err',e,flush=True); time.sleep(3)
