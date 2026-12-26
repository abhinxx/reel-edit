"""Captions (STYLE.md > Captions): stacked hook block (white + pale-yellow), then one word at a time.
Helvetica Neue Bold (Instagram 'Classic'), tight tracking, soft black shadow, no box."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HN='/System/Library/Fonts/HelveticaNeue.ttc'
WHITE=(255,255,255,255); YEL=(248,251,150,255)
OUT=os.environ.get('CAP_OUT', os.path.join(os.getcwd(), 'assets', 'cap', ''))  # where caption PNGs go
PAD=36
def F(s): return ImageFont.truetype(HN,s,index=1)
def tw(t,f,track): return sum(f.getlength(c) for c in t)+track*f.size*(len(t)-1)
def draw_text(d,x,y,t,f,fill,track):
    for c in t: d.text((x,y),c,font=f,fill=fill,anchor='ls'); x+=f.getlength(c)+track*f.size
def shadowed(layer):
    a=layer.getchannel('A')
    sh=Image.new('RGBA',layer.size,(0,0,0,0)); sh.putalpha(a.point(lambda v:int(v*.55)).filter(ImageFilter.GaussianBlur(9)))
    sh2=Image.new('RGBA',layer.size,(0,0,0,0)); sh2.putalpha(a.point(lambda v:int(v*.45)).filter(ImageFilter.GaussianBlur(2.5)))
    out=Image.new('RGBA',layer.size,(0,0,0,0)); out.alpha_composite(sh,(0,4)); out.alpha_composite(sh2,(0,2)); out.alpha_composite(layer); return out
def word(t,size=84,track=-0.02,fill=WHITE):
    f=F(size); w=int(tw(t,f,track)); asc,desc=f.getmetrics()
    L=Image.new('RGBA',(w+2*PAD,asc+desc+2*PAD),(0,0,0,0)); draw_text(ImageDraw.Draw(L),PAD,PAD+asc,t,f,fill,track); return shadowed(L)
def block(lines,shown,width=None,track=-0.03):
    """lines=[(words,size,fill,'justify'|'center'|'left')]; shown=number of words visible (builds up as spoken)."""
    fs=[F(s) for _,s,_,_ in lines]
    W=width or int(max(tw(' '.join(ws),f,track) for (ws,_,_,_),f in zip(lines,fs)))
    hs=[int(f.size*0.86) for f in fs]; gap=14; H=sum(hs)+gap*(len(lines)-1)
    L=Image.new('RGBA',(W+2*PAD,H+2*PAD),(0,0,0,0)); d=ImageDraw.Draw(L); y=PAD; n=0
    for (ws,s,fill,al),f,h in zip(lines,fs,hs):
        y+=h; widths=[tw(w,f,track) for w in ws]; sp=f.getlength(' ')
        if al=='justify' and len(ws)>1: g=(W-sum(widths))/(len(ws)-1)
        else: g=sp
        tot=sum(widths)+g*(len(ws)-1); x=PAD+(0 if al in('justify','left') else (W-tot)/2)
        for w_,ww in zip(ws,widths):
            if n<shown: draw_text(d,x,y,w_,f,fill,track)
            n+=1; x+=ww+g
        y+=gap
    return shadowed(L)
