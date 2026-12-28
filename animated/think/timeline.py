import json,os
S=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/stories.json'))
def make(v,name):
    s=S[name]; e=v.start(0,.15); v.start(1,e+.45); AND=v.st[1]+[t for w,t in v.L[1]['w'] if w=='and'][-1]; e=v.st[1]+v.L[1]['d']
    bad=dict(text=s['bad'],t0=v.st[1]+.15,t1=min(AND-.7,v.st[1]+.15+len(s['bad'])*.055),d0=e+.35,d1=e+1.0)
    s1=e+1.25; e=v.start(2,s1+.3); u1=v.st[2]+[t for w,t in v.L[2]['w'] if w=='so'][-1]
    e=v.start(3,max(e,u1+len(s['u1'])/22)+.5); q=e+.4
    t0=q+max(2.6,len(s['q'])/17+.6); t1=t0+len(s['u2'])*.042; send=t1+.35; e=v.start(4,send+.4)
    w=v.L[4]['w']; k=max(range(1,len(w)),key=lambda i:w[i][1]-w[i-1][1] if i>1 or name=='t04_midnight' else 0); TURN=v.st[4]+w[k][1]
    body=s.get('tac2') or "“"+s['good']+"”"; a=e+.4; e=v.start(5,a+.45)
    s2=max(e+.5,a+(len(s['lead'])+len(body))/19+1.3); g0=s2+.7; g1=g0+len(s['good'])*.036; gs=g1+.5; r=gs+1.6
    e=v.start(6,r+max(.9,len(s['reply'])/30)); end0=e+.6; e=v.start(7,end0+.35)
    T=dict(s1a=s1,s1b=s1+.5,s2a=s2,s2b=s2+.5,end0=end0,end1=end0+.5,total=e+1.3)
    first=([dict(who='stamp',t=0,text=s['stamp'])] if 'stamp' in s else [])+[dict(who='in',t=0,text=s['in'])]
    after=[dict(who='out',t=gs,text=s['good']),dict(who='in',dots=gs+.55,t=r,text=s['reply'])]; gd=dict(text=s['good'],t0=g0,t1=g1,send=gs)
    n,sub,i=s['who']; c=dict(contact=n,contactSub=sub,initial=i,T=T)
    if 'who2' in s: c.update(them=dict(msgs=first,drafts=[bad]),them2=dict(msgs=[dict(who='in',t=0,text=s['in2'])]+after,drafts=[gd]),who2=s['who2'])
    else: c['them']=dict(msgs=first+after,drafts=[bad,gd])
    c['tac']=dict(msgs=[dict(who='out',t=u1,text=s['u1']),dict(who='tac',dots=v.st[3]+.3,t=q,text=s['q']),dict(who='out',t=send,text=s['u2']),dict(who='tac',dots=TURN,t=a,lead=s['lead'],text=body)],drafts=[dict(text=s['u2'],t0=t0,t1=t1,send=send)])
    K=['Before you hit send','Before you hit send','Pause','Pause','Think it through','Think it through','Then','Then']; at=[0,v.st[1],s1,v.st[3],TURN,v.st[5],s2,v.st[6]]
    c['heads']=[dict(t=t,k=k,text=x) for t,k,x in zip(at,K,s['h'])]
    return c,[.0,bad['t1']+.1,u1+1,q+1,TURN+.3,s2-.1,g1,r+1.4]
