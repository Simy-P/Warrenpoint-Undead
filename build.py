"""Rebuild the one-file game (index.html) from src/ and assets/.  Usage: python3 build.py [OUT.html]"""
import re,os,sys,json,base64
root=os.path.dirname(os.path.abspath(__file__));out=sys.argv[1] if len(sys.argv)>1 else os.path.join(root,'index.html')
rd=lambda p:open(os.path.join(root,p),encoding='utf-8',newline='').read()
man=json.load(open(os.path.join(root,'src/assets.json')))
s=rd(man['parts_root'])
for _ in range(3):s=re.sub(r'@@PART\[([^\]]+)\]@@',lambda m:rd(m.group(1)),s)
def asset(m):
    a=man['assets'][int(m.group(1))];raw=open(os.path.join(root,a['file']),'rb').read()
    return raw.decode() if a['enc']=='text' else base64.b64encode(raw).decode()
s=re.sub(r'@@ASSET\[(\d+)\]@@',asset,s)
open(out,'w',encoding='utf-8',newline='').write(s);print('wrote',out,len(s),'chars')
