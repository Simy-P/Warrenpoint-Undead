"""Split the one-file game into its components, losslessly. Usage: python3 tools/split.py index.html .   (re-splits a one-file build into src/ and assets/)"""
import re,sys,os,json,base64
src,out=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
man=[];used=set()
def ext_for(raw,mime=None):
    if mime:return {'font/woff2':'woff2','image/jpeg':'jpg','image/png':'png','audio/mpeg':'mp3'}.get(mime,'bin')
    b=raw[:8]
    if b.startswith(b'ID3') or b[:2]==b'\xff\xfb':return 'mp3'
    if b.startswith(b'\xff\xd8'):return 'jpg'
    if b.startswith(b'\x89PNG'):return 'png'
    if b.startswith(b'wOF2'):return 'woff2'
    return 'bin'
def folder(e):return {'mp3':'assets/audio','jpg':'assets/images','png':'assets/images','woff2':'assets/fonts'}.get(e,'assets/data')
def safe(n):n=re.sub(r'[^A-Za-z0-9_-]+','-',n).strip('-').lower();return n or 'asset'
def add(name,b64,kind,mime=None):
    raw=base64.b64decode(b64);e=ext_for(raw,mime)
    if e=='bin':# keep map data and other binary blobs as their base64 text, exactly as in the game
        e='b64';raw=b64.encode()
    base=safe(name);fn=f"{folder(e)}/{base}.{e}";k=2
    while fn in used:fn=f"{folder(e)}/{base}-{k}.{e}";k+=1
    used.add(fn);os.makedirs(os.path.join(out,os.path.dirname(fn)),exist_ok=True);open(os.path.join(out,fn),'wb').write(raw)
    tok=f"@@ASSET[{len(man)}]@@";man.append({'file':fn,'enc':'text' if e=='b64' else 'base64'});return tok
# 1) data: URIs (fonts, pictures)
def duri(m):
    mime=m.group(1);b=m.group(2);pre=s[max(0,m.start()-60):m.start()]
    nm=(re.findall(r'font-family:"([^"]+)"',s[max(0,m.start()-200):m.start()]) or re.findall(r'([A-Za-z_]\w*)\s*[:=]\s*["\']?$',pre) or ['inline'])[-1]
    return f"data:{mime};base64,"+add(nm,b,'duri',mime)
s=re.sub(r'data:([a-z]+/[a-z0-9.+-]+);base64,([A-Za-z0-9+/=]{2000,})',duri,s)
# 2) long base64 string literals (music, art, map data)
def lit(m):
    q,b=m.group(1),m.group(2);pre=s2[max(0,m.start()-80):m.start()]
    nm=(re.findall(r'(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*$',pre) or re.findall(r'"([\w-]+)"\s*:\s*$',pre) or re.findall(r'([A-Za-z_$][\w$]*)\($',pre) or ['blob'])[-1]
    return q+add(nm,b,'lit')+q
s2=s;s=re.sub(r'([\'"])([A-Za-z0-9+/=]{20000,})\1',lit,s2)
# 3) split the page into components
parts={}
m=re.search(r'<script type="module">(.*?)</script>',s,re.S);mod=m.group(1)
k=mod.find('const THREE=(()=>{');e=mod.find('\n})();',k)+len('\n})();')
parts['src/vendor/three-r160.js']=mod[k:e];mod=mod[:k]+'@@PART[src/vendor/three-r160.js]@@'+mod[e:]
parts['src/game.js']=mod;s=s[:m.start(1)]+'@@PART[src/game.js]@@'+s[m.end(1):]
m=re.search(r'<script>(.*?)</script>',s,re.S);parts['src/boot.js']=m.group(1);s=s[:m.start(1)]+'@@PART[src/boot.js]@@'+s[m.end(1):]
m=re.search(r'<style>(.*?)</style>',s,re.S);parts['src/style.css']=m.group(1);s=s[:m.start(1)]+'@@PART[src/style.css]@@'+s[m.end(1):]
parts['src/page.html']=s
for p,t in parts.items():os.makedirs(os.path.join(out,os.path.dirname(p)),exist_ok=True);open(os.path.join(out,p),'w',encoding='utf-8',newline='').write(t)
json.dump({'parts_root':'src/page.html','assets':man},open(os.path.join(out,'src/assets.json'),'w'),indent=1)
print(len(man),'assets;',{p:len(t) for p,t in parts.items()})
