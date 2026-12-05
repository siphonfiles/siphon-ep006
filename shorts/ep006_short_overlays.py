import re, subprocess
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; XB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
M='/home/claude/siphon-ep006/fonts/NotoSansMono-Bold.ttf'
BLUE=(76,155,255); INK=(240,242,245)
END=38.6; TOTAL=43.0
def f(p,s): return ImageFont.truetype(p,s)
def ctext(d,y,t,font,fill):
    w=d.textlength(t,font=font); d.text(((W-w)/2,y),t,font=font,fill=fill)
# top band
top=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(top)
ctext(d,300,'FRIDAY 4 DECEMBER 2026',f(M,30),(150,160,175))
ctext(d,350,'BITCOIN UNDER $42K',f(XB,92),BLUE)
ctext(d,470,'Is this time different?',f(B,58),INK)
top.save('top.png')
# captions
srt=open('/home/claude/siphon-ep006/episodes/publish/006-captions-en.srt').read()
caps=[]
for blk in srt.strip().split('\n\n'):
    l=blk.split('\n'); a,b=l[1].split(' --> ')
    ts=lambda s:(lambda h,m,x:int(h)*3600+int(m)*60+float(x.replace(',','.')))(*s.split(':'))
    s,e=ts(a),ts(b)
    if s<END: caps.append((s,min(e+0.5,END),' '.join(l[2:])))
# extend each caption to next start for continuity
for i in range(len(caps)-1):
    caps[i]=(caps[i][0],max(caps[i][1],min(caps[i+1][0],caps[i][1]+1.0)),caps[i][2])
fc=f(B,60)
for i,(s,e,t) in enumerate(caps):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    words=t.split(); lines=[]; cur=''
    for w in words:
        if d.textlength(cur+' '+w,font=fc)>940 and cur: lines.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    lines.append(cur)
    y=1330
    for ln in lines:
        w=d.textlength(ln,font=fc); x=(W-w)/2
        d.text((x+3,y+3),ln,font=fc,fill=(0,0,0,200)); d.text((x,y),ln,font=fc,fill=INK); y+=78
    im.save(f'cap{i:02d}.png')
# end card
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
ctext(d,1330,'The full investigation:',f(B,56),INK)
ctext(d,1410,'Siphon Files',f(XB,84),BLUE)
ctext(d,1520,'@siphonfiles',f(M,40),(170,180,195))
im.save('end.png')
open('caps.txt','w').write('\n'.join(f'{s:.2f} {e:.2f}' for s,e,_ in caps))
print(len(caps),caps[-1])
