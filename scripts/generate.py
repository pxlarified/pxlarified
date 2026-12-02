import base64, math, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
FONT = base64.b64encode(open('fonts/minecraft.woff','rb').read()).decode()
STYLE = f'<style>@font-face{{font-family:Minecraft;src:url(data:font/woff;base64,{FONT}) format("woff")}}text{{font-family:Minecraft,monospace;font-size:16px}}</style>'
C = dict(HT1="FFC53F",MT1="DDAB37",LT1="BF942F",HT2="92A5CC",MT2="7C8DAD",LT2="64728C",HT3="DD7E46",MT3="BF6C3D",LT3="9E5A32",HT4="A2A9AD",MT4="83888C",LT4="64686B",HT5="936D42",MT5="705332",LT5="4C3822")
def lum(h):
    f=lambda v:v/12.92 if v<=.03928 else ((v+.055)/1.055)**2.4
    r,g,b=(f(int(h[i:i+2],16)/255) for i in (0,2,4)); return .2126*r+.7152*g+.0722*b
def mix(a,b="7A7A7A",k=.5):
    return "".join(f"{round(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k):02X}" for i in (0,2,4))
for t in list(C): C["R"+t]=mix(C[t])
def bw(t): return 12*len(t)+16
def badge(t, x=0, y=0):
    c=C[t]; L=lum(c); fg="1A1A1A" if (L+.05)/.05>1.05/(L+.05) else "FFFFFF"
    w=bw(t); i=w-4
    return (f'<g transform="translate({x} {y})" shape-rendering="crispEdges">'
            f'<rect width="{w}" height="24" fill="#000"/><rect x="2" y="2" width="{i}" height="20" fill="#{c}"/>'
            f'<path d="M2 20h{i}v2H2zM{w-4} 2h2v20h-2z" fill="#000" fill-opacity=".32"/>'
            f'<path d="M2 2h{i}v2H2zM2 2h2v20H2z" fill="#fff" fill-opacity=".28"/>'
            f'<text x="{w/2:g}" y="20" text-anchor="middle" fill="#{fg}">{t}</text></g>')

O="1B1B1B"
ICONS = {
"java": ({"o":O,"w":"E8E8E8","s":"A8A8A8","c":"6B3E1E","r":"E76F00","b":"5382A1"},
["................",".....r...r......","....r...r.......",".....r...r......","....r...r.......","................",
 "..oooooooooo....","..owcccccccwooo.","..owwwwwwwwwo.o.","..owwwwwwwwwo.o.","..oswwwwwwwsooo.","...oswwwwwso....",
 "....oooooooo....",".bbbbbbbbbbbbb..","..bbbbbbbbbbb...","................"]),
"kotlin": ({"o":O,"p":None},
["................",".ooooooooooooo..",".opppppppppppo..",".oppppppppppo...",".opppppppppo....",".oppppppppo.....",
 ".opppppppo......",".oppppppo.......",".oppppppo.......",".opppppppo......",".oppppppppo.....",".opppppppppo....",
 ".oppppppppppo...",".opppppppppppo..",".ooooooooooooo..","................"]),
"typescript": ({"o":O,"b":"3178C6","w":"FFFFFF"},
["................",".oooooooooooooo."]+[".obbbbbbbbbbbbo."]*6+
[".obbbwwwbwwwbbo.",".obbbbwbbwbbbbo.",".obbbbwbbwwwbbo.",".obbbbwbbbbwbbo.",".obbbbwbbwwwbbo.",".obbbbbbbbbbbbo.",".oooooooooooooo.","................"]),
"javascript": ({"o":O,"y":"F7DF1E","k":"1A1A1A"},
["................",".oooooooooooooo."]+[".oyyyyyyyyyyyyo."]*6+
[".oyyyyykykkkyyo.",".oyyyyykykyyyyo.",".oyyyyykykkkyyo.",".oyyykykyyykyyo.",".oyyykkkykkkyyo.",".oyyyyyyyyyyyyo.",".oooooooooooooo.","................"]),
"c": ({"o":O,"b":"659AD2","d":"3D6FA8","w":"FFFFFF"},
["................","......oooo......","....oobbbboo....","...obbbbbbbbo...","..obbbwwwwbbbo..","..obbwwbbwwbbo..",
 ".obbwwbbbbbbbbo.",".obbwwbbbbbbbbo.",".odbwwbbbbbbbdo.",".oddwwbbbbbbddo.","..oddwwbbwwddo..","..odddwwwwdddo..",
 "...oddddddddo...","....ooddddoo....","......oooo......","................"]),
"python": ({"o":O,"b":"3776AB","y":"FFD43B","w":"FFFFFF"},
["................",".....oooooo.....","....obbbbbbo....","....obwbbbbo....","....obbbbbbo....","..oooooobbbooo..",
 ".obbbbbbbbboyyo.",".obbbbbbbbboyyo.",".obbbooooooyyyo.",".obbboyyyyyyyyo.","..oooyyyyyyooo..","....oyyyyyyo....",
 "....oyyyywyo....","....oyyyyyyo....",".....oooooo.....","................"]),
"mongodb": ({"o":O,"g":"4FAA41","d":"3F8A33","s":"B8C4C2"},
["................",".......o........","......ogo.......",".....oggdo......",".....oggdo......","....ogggddo.....",
 "....ogggddo.....","....ogggddo.....","....ogggddo.....","....ogggddo.....",".....oggdo......",".....oggdo......",
 "......ogo.......",".......s........",".......s........","................"]),
}
ICONS["react"]=({"c":"61DAFB","o":"61DAFB"},["................","....cc....cc....","...c..c..c..c...","...c...cc...c...","....c..cc..c....","..cccccccccccc..",".c...c....c...c.","c....c.oo.c....c","c....c.oo.c....c",".c...c....c...c.","..cccccccccccc..","....c..cc..c....","...c...cc...c...","...c..c..c..c...","....cc....cc....","................"])

ICONS["rust"]=({"r":"CE422B","w":"F5E6DC"},
["................",".....r.rr.r.....","...rrrrrrrrrr...","..rrrrrrrrrrrr..",".rrrwwwwwwrrrrr.","rrrrwwwwwwwrrrrr",
 ".rrrwwrrrrwwrrr.","rrrrwwwwwwwrrrrr",".rrrwwwwwwrrrrr.","rrrrwwrrwwrrrrrr",".rrrwwrrrwwrrrr.","rrwwwwwrrwwwwrrr",
 "..rrrrrrrrrrrr..","...rrrrrrrrrr...",".....r.rr.r.....","................"])
ICONS["paper"]=({"o":"8B8B8B","w":"F0F0F0","s":"B5B5B5"},
["................","................","...oooooooooo...","...owwwwwwwwo...","...owsssssswo...","...owwwwwwwwo...",
 "...owssssswwo...","...owwwwwwwwo...","...owsssssswo...","...owwwwwwwwo...","...owssssswwo...","...owwwwwwwwo...",
 "...owwwwwwwwo...","...oooooooooo...","................","................"])
# Remake of the official Fabric logo (fabricmc.net), same palette.
ICONS["fabric"]=({"a":"38342A","b":"DBD0B4","c":"C6BCA5","d":"BCB29C","e":"807A6D","f":"AEA694","g":"9A927E"},
["................","........a.......",".......aba......",".......acba.....","......abadba....",".....acbbadba...","....abbcbbadaa..","...abbbbccdaea..","..abbcbbbddaa...",".afbbbccbda.....",".agfbbbdda......","..agfbbda.......","...agfda........","....agaa........",".....aa.........","................"])

def icon(name, x=0, y=0, s=2):
    pal,grid=ICONS[name]; assert len(grid)==16 and all(len(r)==16 for r in grid),name
    out=[]
    for j,row in enumerate(grid):
        for i,ch in enumerate(row):
            if ch==".": continue
            col=pal[ch] or ("7F52FF" if i+j<12 else "C711E1" if i+j<19 else "E44857")
            out.append(f'<rect x="{i*s}" y="{j*s}" width="{s}" height="{s}" fill="#{col}"/>')
    return f'<g transform="translate({x} {y})" shape-rendering="crispEdges">{"".join(out)}</g>'

for t in C:
    open(f"tiers/{t}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{bw(t)}" height="24" viewBox="0 0 {bw(t)} 24">{STYLE}{badge(t)}</svg>\n')
for n in ICONS:
    open(f"icons/{n}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32">{icon(n)}</svg>\n')
# (icon, label, tier). Order here doesn't matter; kits are sorted best to worst below.
KITS=[("paper","Paper","LT1"),("kotlin","Kotlin","HT2"),("java","Java","HT2"),("fabric","Fabric","LT2"),
      ("javascript","JavaScript","LT2"),("react","React","MT3"),("rust","Rust","RMT3"),("python","Python","LT3"),
      ("typescript","TypeScript","LT3"),("mongodb","MongoDB","LT4"),("c","C","RLT4")]
ORDER=[f"{h}T{n}" for n in range(1,6) for h in "HML"]
def rank(t): return (ORDER.index(t.lstrip("R")) if t.startswith("R") else ORDER.index(t), t.startswith("R"))
KITS.sort(key=lambda k: rank(k[2]))
for n,label,t in KITS:
    open(f"kits/{n}.svg","w").write(
      f'<svg xmlns="http://www.w3.org/2000/svg" width="332" height="56" viewBox="0 0 332 56">{STYLE}{icon(n,12,12)}'
      f'<text x="58" y="38" fill="#404040">{label}</text><text x="56" y="36" fill="#FFFFFF">{label}</text>{badge(t,320-bw(t),16)}</svg>\n')

rows="".join(f'    <img src="kits/{a[0]}.svg" alt="{a[1]} {a[2]}">'+(f'<img src="kits/{b[0]}.svg" alt="{b[1]} {b[2]}">' if b else '')+'<br>\n'
             for a,b in zip(KITS[::2], KITS[1::2]+[None]))
r=open("README.md").read(); A,B="<!-- kits:start -->\n","<!-- kits:end -->"
open("README.md","w").write(r[:r.index(A)+len(A)]+rows+"    "+r[r.index(B):])
