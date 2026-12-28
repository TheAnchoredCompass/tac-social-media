"""fetch.py <tool result id>: saves each video's single narration take and splits its words back into the 8 script lines"""
import json,glob,subprocess,os,re,sys
H=os.path.dirname(os.path.abspath(__file__)); d=json.load(open(glob.glob(f'/tmp/claude-tool-results/*/{sys.argv[1]}*')[0]))
for name,s in zip(json.load(open(H+'/stories.json')),d['session_ids']):
    l=next(g for g in d['generation_links'] if '/'+s+'/' in g['download_url']); m=next(m for m in d['media'] if m['generation_id']==l['generation_id'])
    A=f'{H}/audio/{name}'; os.makedirs(A,exist_ok=True); subprocess.check_call(['curl','-sSf','-o',A+'/all.mp3',m['url']])
    W=[];tag=False
    for w in m['words']:
        if w['type']!='word': continue
        if w['text'].startswith('['): tag=True
        if not tag: W.append(w)
        if w['text'].endswith(']'): tag=False
    L=[re.sub(r'\[[^\]]*\]','',x).split() for x in m['prompt'].split('\n\n')]; assert sum(map(len,L))==len(W),(name,sum(map(len,L)),len(W))
    out=[];i=0
    for x in L:
        seg=W[i:i+len(x)]; i+=len(x); assert [y['text'] for y in seg]==x,(name,x,[y['text'] for y in seg]); out.append(seg)
    json.dump(out,open(A+'/words.json','w')); print(name,m['duration_secs'],[round(o[-1]['end']-o[0]['start'],1) for o in out])
