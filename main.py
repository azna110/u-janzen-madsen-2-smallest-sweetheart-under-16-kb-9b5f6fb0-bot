import json,os,re
W=re.compile(r'[^\W_]+')
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
def w(s):return W.findall(s)
def n(x):return x!='I' and x[0].isupper()
def run(d):
 m=d['message'];u=[x[6:] for x in d['history'] if x.startswith('user: ')]
 mw={x.lower() for x in w(m) if len(x)>2}
 b=[x for x in u if any(len(y)>2 and y.lower() in mw for y in w(x))]
 r=[]
 for x in b:
  for y in w(x):
   if n(y) and y not in r:r.append(y)
 s=', '.join(r)
 p=f"{d['name']}, {M[d['mood']]}! thinking of {s} - i am always here for you" if r else f"{d['name']}, {M[d['mood']]}! i am always here for you"
 if len(p)>400:p=f"{d['name']}, {M[d['mood']]} {' '.join(r)}"
 mn=[]
 for y in w(m):
  if n(y) and y not in mn:mn.append(y)
 rem=[];c=''
 for y in mn:
  t=c+' '+y if c else 'noted '+y
  if len(t)>96:rem.append(c);c='noted '+y
  else:c=t
 if c:rem.append(c)
 return {'reply':p,'remember':rem}
def main():
 i=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
 os.makedirs(o,exist_ok=True)
 for f in sorted(os.listdir(i)):
  if f.endswith('.in'):
   d=json.load(open(os.path.join(i,f),encoding='utf-8'))
   open(os.path.join(o,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps(run(d),ensure_ascii=False)+'\n')
main()
