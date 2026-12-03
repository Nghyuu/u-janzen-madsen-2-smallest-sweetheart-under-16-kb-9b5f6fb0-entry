import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
Y=lambda w:w!='I'and w[0].isupper()
e=os.environ.get
i=e('MAKEFUN_INPUT_DIR','/input')
o=e('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(i)if x.endswith('.in')][0]
c=json.load(open(i+'/'+f,encoding='utf-8'))
m={w.lower()for w in W(c['message'])if len(w)>2}
R=[]
for h in c['history']:
 if h[:6]=='user: 'and any(len(w)>2 and w.lower()in m for w in W(h[6:])):R+=[w for w in W(h[6:])if Y(w)]
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'together','bored':'game'}[c['mood']]
r=f"{c['name']}, {M}! I am here with you"+(' and '+', '.join(dict.fromkeys(R))if R else'')+'.'
open(o+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':list(dict.fromkeys(w for w in W(c['message'])if Y(w)))})+'\n')
