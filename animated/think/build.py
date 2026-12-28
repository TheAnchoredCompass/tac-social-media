"""Story videos that show how TAC thinks: you tell it what's going on, it asks the one question that matters, then you write the reply.
python3 build_think.py <name> [preview]   (script and timing live in think_<name>.py)"""
import json, os, re, subprocess, sys
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__)); SRC=H+'/_src'; FPS=30; sys.path.insert(0,H)
import timeline
class Voice:
    def __init__(s,name):
        s.A=f'{H}/audio/{name}'; s.L=[]
        for i,ws in enumerate(json.load(open(s.A+'/words.json'))):
            keep=[]; tag=False
            for w in ws:
                if w['text'].startswith('['): tag=True
                if not tag: keep.append(w)
                if w['text'].endswith(']'): tag=False
            a=max(0,keep[0]['start']-.06); e=keep[-1]['end']+.15
            s.L.append(dict(a=a,d=e-a,w=[(re.sub(r"[^a-z']",'',w['text'].lower().replace('’',"'")),w['start']-a) for w in keep]))
        s.st=[None]*len(s.L)
    def start(s,i,t): s.st[i]=t; return t+s.L[i]['d']      # returns when the line ends
    def at(s,i,word,n=0): return s.st[i]+[t for w,t in s.L[i]['w'] if w==word][n]
def build(name,preview):
    v=Voice(name); c,shots=timeline.make(v,name); T=c['T']; print(name,round(T['total'],1),[round(x,1) for x in v.st])
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.add_init_script('window.CFG='+json.dumps(c))
        pg.goto('file://'+SRC+'/think.html'); pg.evaluate('document.fonts.ready.then(()=>1)'); pg.wait_for_timeout(300)
        if preview:
            for i,t in enumerate(shots): pg.evaluate(f'render({t})'); pg.screenshot(path=f'/tmp/{name}_{i}.jpg',type='jpeg',quality=88)
            return
        sil=f'/tmp/{name}.mp4'; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',sil],stdin=subprocess.PIPE)
        for i in range(int(T['total']*FPS)): pg.evaluate(f'render({i/FPS})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=93))
        ff.stdin.close(); ff.wait(); b.close()
    tot=T['total']; n=len(v.L); inp=[]; fl=[]
    for i,l in enumerate(v.L):
        inp+=['-i',f'{v.A}/all.mp3']; fl.append(f"[{i+1}:a]atrim={l['a']}:{l['a']+l['d']},asetpts=PTS-STARTPTS,afade=t=out:st={l['d']-.06}:d=0.06,aformat=sample_rates=44100:channel_layouts=stereo,adelay={int(v.st[i]*1000)}:all=1[v{i}]")
    k=n+1; fl.append(f"[{k}:a][{k+1}:a]acrossfade=d=2[m1];[m1][{k+2}:a]acrossfade=d=2,atrim=0:{tot},afade=t=in:d=0.6,afade=t=out:st={tot-2.2}:d=2.2,volume=0.24,aformat=sample_rates=44100:channel_layouts=stereo[m]")
    fl.append(''.join(f'[v{i}]' for i in range(n))+f'[m]amix=inputs={n+1}:normalize=0:duration=longest,atrim=0:{tot},loudnorm=I=-16:TP=-1.5:LRA=11[a]')
    os.makedirs(f'{H}/{name}',exist_ok=True)
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',sil]+inp+['-i',f'{H}/audio/track_week7.mp3']*3+['-filter_complex',';'.join(fl),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest',f'{H}/{name}/TAC_{name}.mp4'])
if __name__=='__main__': build(sys.argv[1],len(sys.argv)>2)
