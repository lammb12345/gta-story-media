import json,base64,urllib.request,sys,subprocess
key=sys.stdin.read().strip()
P="Remove ONLY the yellow Hebrew subtitle word on the shirt. Do not change anything else: keep the face EXACTLY as is, eyes squeezed shut, the same squinting frustrated expression, same mouth, same hands and fingers on the temples, same lighting. Only fill the shirt where the text was. No text."
b=base64.b64encode(open('/tmp/hl/e/DWRwX5tggB5_55.jpg','rb').read()).decode()
body={"contents":[{"parts":[{"inline_data":{"mime_type":"image/jpeg","data":b}},{"text":P}]}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"9:16"}}}
url="https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent?key="+key
for t in range(3):
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(url,data=json.dumps(body).encode(),headers={'Content-Type':'application/json'}),timeout=300))
        for p in r['candidates'][0]['content']['parts']:
            d=p.get('inlineData') or p.get('inline_data')
            if d:
                open('/tmp/hl/e/out2_g.png','wb').write(base64.b64decode(d['data']))
                subprocess.run(['ffmpeg','-threads','1','-filter_threads','1','-y','-loglevel','error','-i','/tmp/hl/e/out2_g.png','-vf','scale=1080:1920','-q:v','4','/tmp/hl/e/ok2_g.jpg']); print('ok'); sys.exit()
    except Exception as e: print(e)
