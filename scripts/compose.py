#!/usr/bin/env python3
"""Local, deterministic poster assembly. Does not generate artwork."""
import argparse
import re
import warnings
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageColor

W,H=1536,1024

def load(path):
    with Image.open(path) as im:
        return ImageOps.exif_transpose(im).convert('RGB')

def contain(im, size=(W,H)):
    small=im.resize((1,1), Image.Resampling.BOX).getpixel((0,0))
    bg=tuple(round(v*.28+245*.72) for v in small)
    fit=ImageOps.contain(im,size,Image.Resampling.LANCZOS)
    out=Image.new('RGB',size,bg)
    out.paste(fit,((size[0]-fit.width)//2,(size[1]-fit.height)//2))
    return out

def font(path, kind, size):
    defaults={'bold':['DejaVuSansCondensed-Bold.ttf','Arial Bold.ttf'], 'note':['DejaVuSans-Oblique.ttf','Arial Italic.ttf'], 'body':['DejaVuSans.ttf','Arial.ttf']}
    if path: return ImageFont.truetype(path,size)
    for name in defaults[kind]:
        try: return ImageFont.truetype(name,size)
        except OSError: pass
    return ImageFont.load_default(size=size)

def fit_font(draw, lines, path, kind, start, max_w):
    for size in range(start,15,-1):
        f=font(path,kind,size)
        if all(draw.textlength(s,font=f)<=max_w for s in lines): return f
    raise ValueError('Text does not fit left panel')

def validate_copy(title,note,description,edition):
    words=title.split()
    if len(words)!=2 or any(not re.fullmatch(r'[A-Za-z]+',s) for s in words): raise ValueError('Title must contain two English words')
    if not 1<=len(note.split())<=3: raise ValueError('Note must contain 1–3 words')
    if not 8<=len(description.split())<=16: raise ValueError('Description must contain 8–16 words')
    if not 1<=edition<=99: raise ValueError('Edition must be 1–99')
    if any(not s.isascii() or not s.isprintable() for s in [title,note,description]): raise ValueError('Copy must use printable ASCII English')
    return [s.upper() for s in words]

def tracked(draw, xy, s, f, fill, tracking=3):
    x,y=xy
    for c in s:
        draw.text((x,y),c,font=f,fill=fill,anchor='lt'); x+=draw.textlength(c,font=f)+tracking

def compose(portrait,toy, title,note,description,edition=1,bold_font=None,note_font=None,body_font=None,ink='#202321',leader=None):
    lines=validate_copy(title,note,description,edition)
    if abs(toy.width/toy.height-1.5)>.025: raise ValueError('Text-free toy panel must be approximately 3:2; regenerate rather than crop')
    if not note_font: warnings.warn('Italic fallback used for handwritten note; supply a licensed handwritten font for production.',stacklevel=2)
    color=ImageColor.getrgb(ink)
    lower=contain(toy); d=ImageDraw.Draw(lower)
    x=76; right=660; width=right-x
    d.line((x,90,right,90),fill=color,width=3)
    f=fit_font(d,lines,bold_font,'bold',190,width)
    # Keep fixed baseline slots regardless of title width.
    for y,line in zip((135,340),lines): d.text((x,y),line,font=f,fill=color,anchor='lt')
    nf=fit_font(d,[note],note_font,'note',70,width-56)
    nw=d.textlength(note,font=nf)
    d.ellipse((x,565,x+nw+56,675),outline=color,width=3)
    d.text((x+28,590),note,font=nf,fill=color,anchor='lt')
    if leader:
        tx,ty=leader
        if not (0<=tx<W and 0<=ty<H): raise ValueError('Leader endpoint outside lower panel')
        d.line([(x+nw+56,620),(min(right+20,tx),640),(tx,ty)],fill=color,width=3)
    d.line((x,735,right,735),fill=color,width=2)
    label=f'ART TOY EDITION {edition:02d}'
    bf=fit_font(d,[label],body_font,'body',30,width-3*len(label))
    tracked(d,(x,770),label,bf,color)
    d.line((x,823,right,823),fill=color,width=2)
    descfont=font(body_font,'body',34)
    wrapped=[]; current=''
    for word in description.split():
        trial=(current+' '+word).strip()
        if d.textlength(trial,font=descfont)>width and current: wrapped.append(current); current=word
        else: current=trial
    if current: wrapped.append(current)
    if len(wrapped)>3 or any(d.textlength(s,font=descfont)>width for s in wrapped): raise ValueError('Description cannot fit; shorten copy')
    for i,line in enumerate(wrapped): d.text((x,850+i*43),line,font=descfont,fill=color,anchor='lt')
    out=Image.new('RGB',(W,H*2)); out.paste(contain(portrait),(0,0)); out.paste(lower,(0,H)); return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('portrait','toy','output','title','note','description'): p.add_argument('--'+name,required=True)
    p.add_argument('--edition',type=int,default=1)
    for name in ('bold-font','note-font','body-font'): p.add_argument('--'+name)
    p.add_argument('--ink',default='#202321'); p.add_argument('--leader',nargs=2,type=int)
    a=p.parse_args(); out=Path(a.output)
    if out.suffix.lower()!='.png': p.error('Output must be .png')
    if out.resolve() in [Path(a.portrait).resolve(),Path(a.toy).resolve()]: p.error('Never overwrite an input')
    try: im=compose(load(a.portrait),load(a.toy),a.title,a.note,a.description,a.edition,a.bold_font,a.note_font,a.body_font,a.ink,a.leader)
    except (ValueError,OSError) as e: p.error(str(e))
    out.parent.mkdir(parents=True,exist_ok=True); im.save(out,format='PNG'); print(f'{out}: {im.width}×{im.height} PNG; visual review still required')

if __name__=='__main__': main()
