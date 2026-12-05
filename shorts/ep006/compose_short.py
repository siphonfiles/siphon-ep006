"""Assemble the ep. 006 vertical Short: Thomas s1 (5 s) -> episode teaser 21.7-33.2 s -> Thomas s2 (5 s) + end card.
Usage: python3 shorts/ep006/compose_short.py <ep6_4k.mp4> <s1_clip.mp4> <s2_clip.mp4> <out.mp4>"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EP, C1, C2, OUT = sys.argv[1:5]
W, H = 1080, 1920
B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; XB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
M = os.path.join(ROOT, 'fonts', 'NotoSansMono-Bold.ttf')
BLUE = (76, 155, 255); INK = (240, 242, 245)
SEG = (21.7, 33.2); T1 = 5.0; T2 = 6.2
tmp = tempfile.mkdtemp()
f = lambda p, s: ImageFont.truetype(p, s)
def ctext(d, y, t, font, fill):
    d.text(((W - d.textlength(t, font=font)) / 2, y), t, font=font, fill=fill)
def card(name, lines_, y0=1500, size=58):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); fc = f(B, size); y = y0
    for ln in lines_:
        w = d.textlength(ln, font=fc); x = (W - w) / 2
        d.text((x + 3, y + 3), ln, font=fc, fill=(0, 0, 0, 210)); d.text((x, y), ln, font=fc, fill=INK); y += size + 18
    p = os.path.join(tmp, name); im.save(p); return p
def wrap(t, size=58, maxw=960):
    d = ImageDraw.Draw(Image.new('RGB', (1, 1))); fc = f(B, size); out, cur = [], ''
    for w in t.split():
        if cur and d.textlength(cur + ' ' + w, font=fc) > maxw: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return out + [cur]
top = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(top)
ctext(d, 150, 'FRIDAY 4 DECEMBER 2026', f(M, 30), (150, 160, 175))
ctext(d, 195, 'BITCOIN UNDER $42K', f(XB, 92), BLUE)
ctext(d, 310, 'Is this time different?', f(B, 56), INK)
topp = os.path.join(tmp, 'top.png'); top.save(topp)
# captions: (start, end, text) on the Short's timeline
lines = {x['id']: x['text'] for x in json.load(open(os.path.join(ROOT, 'shorts', 'ep006', 'short_lines.json')))}
caps = [(0.3, 2.9, 'Bitcoin just fell under $42,000.'), (2.9, T1, 'And nobody hacked it.')]
srt = open(os.path.join(ROOT, 'episodes', 'publish', '006-captions-en.srt')).read()
def ts(s):
    h, m, x = s.split(':'); return int(h) * 3600 + int(m) * 60 + float(x.replace(',', '.'))
for blk in srt.strip().split('\n\n'):
    l = blk.split('\n'); a, b = [ts(x) for x in l[1].split(' --> ')]
    if a >= SEG[0] - 0.5 and a < SEG[1]:
        caps.append((T1 + max(0, a - SEG[0]), T1 + min(SEG[1], b + 0.4) - SEG[0], ' '.join(l[2:])))
t2 = T1 + SEG[1] - SEG[0]
caps += [(t2 + 0.3, t2 + 2.3, 'So, is this time the same?')]
end = card('end.png', ['The full story:'], 1500, 56)
endb = Image.open(end); dd = ImageDraw.Draw(endb); ctext(dd, 1575, 'Siphon Files', f(XB, 84), BLUE); ctext(dd, 1680, '@siphonfiles', f(M, 40), (170, 180, 195)); endb.save(end)
capfiles = [(s, e, card(f'c{i}.png', wrap(t))) for i, (s, e, t) in enumerate(caps)]
total = t2 + T2
# video parts -> three 1080x1920 segments, then concat
def run(a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
enc = ['-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '30']
bg = "split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=40:3,eq=brightness=-0.3[bg];"
def thomas(clip, dur, out):   # square crop around the centred Thomas, in the upper middle
    run(['-i', clip, '-t', str(dur), '-filter_complex',
         "[0:v]" + bg + "[b]crop=ih:ih,scale=1080:1080:flags=lanczos[fg];[bg][fg]overlay=0:400,tpad=stop_mode=clone:stop_duration=3[v]",
         '-map', '[v]', '-t', str(dur), '-an', *enc, out])
thomas(C1, T1, os.path.join(tmp, 'p1.mp4'))
run(['-ss', str(SEG[0]), '-t', str(SEG[1] - SEG[0]), '-i', EP, '-filter_complex',
     "[0:v]" + bg + "[b]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:700[v]", '-map', '[v]', '-an', *enc, os.path.join(tmp, 'p2.mp4')])
thomas(C2, T2, os.path.join(tmp, 'p3.mp4'))
open(os.path.join(tmp, 'l.txt'), 'w').write(''.join(f"file '{tmp}/p{i}.mp4'\n" for i in (1, 2, 3)))
run(['-f', 'concat', '-safe', '0', '-i', os.path.join(tmp, 'l.txt'), '-c', 'copy', os.path.join(tmp, 'v.mp4')])
# audio: clip voice | episode mix segment | clip voice, then -14 LUFS
run(['-i', C1, '-ss', str(SEG[0]), '-t', str(SEG[1] - SEG[0]), '-i', EP, '-i', C2, '-filter_complex',
     f"[0:a]atrim=0:{T1},apad=whole_dur={T1}[a1];[1:a]afade=t=in:d=0.25,afade=t=out:st={SEG[1]-SEG[0]-0.4}:d=0.4[a2];"
     f"[2:a]atrim=0:{T2},apad=whole_dur={T2},afade=t=out:st={T2-1.0}:d=1.0[a3];[a1][a2][a3]concat=n=3:v=0:a=1,loudnorm=I=-14:TP=-1.5[a]",
     '-map', '[a]', '-ar', '48000', os.path.join(tmp, 'a.wav')])
inp = ['-i', os.path.join(tmp, 'v.mp4'), '-i', os.path.join(tmp, 'a.wav'), '-loop', '1', '-i', topp]
for _, _, p in capfiles: inp += ['-loop', '1', '-i', p]
inp += ['-loop', '1', '-i', end]
fc = "[0:v][2:v]overlay=0:0:shortest=1[v0]"; cur = 'v0'
for i, (s, e, _) in enumerate(capfiles):
    fc += f";[{cur}][{i + 3}:v]overlay=0:0:shortest=1:enable='between(t,{s:.2f},{e:.2f})'[c{i}]"; cur = f'c{i}'
fc += f";[{cur}][{len(capfiles) + 3}:v]overlay=0:0:shortest=1:enable='gte(t,{t2 + 2.4:.2f})'[vo]"
run([*inp, '-filter_complex', fc, '-map', '[vo]', '-map', '1:a', '-t', f'{total:.2f}', *enc, '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', OUT])
print('ok', OUT, round(total, 2))
