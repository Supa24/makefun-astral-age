#!/usr/bin/env python3
"""Astral Age Sprint - procedural 64s vertical video generator.
Original 80s New Age space magic fantasy pilot, PIL/numpy + ffmpeg.
"""
import os, math, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 720, 1280
FPS = 15
DURATION = 64
TOTAL = FPS * DURATION
HERE = os.path.dirname(os.path.abspath(__file__))
random.seed(42)
np.random.seed(42)

# star layers
stars = [(random.uniform(0,W), random.uniform(0,H), random.uniform(1,2.8), random.random()) for _ in range(220)]

def gradient(top, bottom):
    arr = np.zeros((H,W,3), dtype=np.uint8)
    for y in range(H):
        t = y/(H-1)
        for c in range(3):
            arr[y,:,c] = int(top[c]*(1-t)+bottom[c]*t)
    return Image.fromarray(arr, 'RGB')

def lerp(a,b,t): return a+(b-a)*t

BG = {
 0: gradient((12,8,48),(90,20,110)),
 1: gradient((20,10,60),(40,20,90)),
 2: gradient((30,12,80),(120,30,130)),
 3: gradient((60,10,90),(200,40,120)),
 4: gradient((25,15,70),(50,30,100)),
 5: gradient((10,40,60),(30,90,80)),
 6: gradient((15,8,55),(80,20,120)),
 7: gradient((80,30,90),(255,140,160)),
}

def draw_stars(d, t, alpha_scale=1.0):
    for x,y,r,p in stars:
        tw = 0.6+0.4*math.sin(t*2+p*6.28)
        c = int(200*tw*alpha_scale)
        d.ellipse([x-r,y-r,x+r,y+r], fill=(c,c,255))

def glow_circle(d, cx, cy, r, color):
    for i, a in enumerate([18,35,60]):
        rr = r*(1.8-i*0.25)
        d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr], outline=color)

def draw_lyra(d, cx, cy, s=1.0, hood_down=False, smile=False):
    # cloak teal/violet
    d.polygon([(cx-70*s,cy+180*s),(cx+70*s,cy+180*s),(cx+38*s,cy-40*s),(cx-38*s,cy-40*s)], fill=(20,140,150))
    d.polygon([(cx-38*s,cy-40*s),(cx+38*s,cy-40*s),(cx+70*s,cy+180*s),(cx+20*s,cy+180*s)], fill=(110,60,180))
    # face
    d.ellipse([cx-28*s,cy-95*s,cx+28*s,cy-35*s], fill=(255,220,180))
    # eyes / smile
    d.ellipse([cx-14*s,cy-72*s,cx-6*s,cy-64*s], fill=(20,20,40))
    d.ellipse([cx+6*s,cy-72*s,cx+14*s,cy-64*s], fill=(20,20,40))
    if smile:
        d.arc([cx-12*s,cy-62*s,cx+12*s,cy-44*s], start=10, end=170, fill=(120,50,50), width=max(2,int(3*s)))
    if not hood_down:
        d.pieslice([cx-42*s,cy-125*s,cx+42*s,cy-30*s], start=180, end=360, fill=(30,160,170))
        d.polygon([(cx-42*s,cy-80*s),(cx+42*s,cy-80*s),(cx+30*s,cy-30*s),(cx-30*s,cy-30*s)], fill=(30,160,170))
    else:
        # hair
        d.pieslice([cx-30*s,cy-115*s,cx+30*s,cy-45*s], start=180, end=360, fill=(255,180,80))
    # staff
    sx = cx+85*s
    d.line([(sx,cy-110*s),(sx,cy+170*s)], fill=(220,180,60), width=max(3,int(6*s)))
    # star on staff
    cx2, cy2, r = sx, cy-125*s, 18*s
    pts=[]
    for i in range(10):
        ang = -math.pi/2 + i*math.pi/5
        rad = r if i%2==0 else r*0.45
        pts.append((cx2+rad*math.cos(ang), cy2+rad*math.sin(ang)))
    d.polygon(pts, fill=(255,230,80))
    # orb companion
    ox, oy = cx-95*s, cy-60*s
    d.ellipse([ox-16*s,oy-16*s,ox+16*s,oy+16*s], fill=(120,240,255), outline=(255,255,255))

def scene_frame(idx, local_t, global_t):
    img = BG[idx].copy()
    d = ImageDraw.Draw(img, 'RGBA')
    draw_stars(d, global_t)
    cx, cy = W//2, H//2
    if idx==0:
        # huge ringed planet
        d.ellipse([180,120,620,520], fill=(180,120,220))
        d.ellipse([200,140,500,400], fill=(220,160,255))
        d.arc([120,280,680,420], start=0, end=180, fill=(255,200,80), width=10)
        d.arc([120,280,680,420], start=180, end=360, fill=(255,200,80), width=6)
        # twin moons
        d.ellipse([60,180,130,250], fill=(220,220,255))
        d.ellipse([590,90,640,140], fill=(200,240,255))
        # cliff
        d.polygon([(0,1050),(720,1050),(720,1280),(0,1280)], fill=(25,20,50))
        d.polygon([(0,1050),(250,980),(480,1020),(720,1050),(720,1280),(0,1280)], fill=(35,25,70))
        draw_lyra(d, 360, 820, 1.0)
        # glowing scroll
        d.rectangle([260,880,460,960], fill=(255,240,180), outline=(255,200,60))
        for i in range(5):
            d.point((280+i*35, 920), fill=(200,80,200))
    elif idx==1:
        # star map closeup
        d.rectangle([60,300,660,980], fill=(30,20,70), outline=(255,200,80), width=6)
        d.rectangle([80,320,640,960], fill=(45,30,90))
        pts=[(150,450),(250,400),(350,480),(430,380),(540,460),(500,600),(380,650),(260,600),(150,450)]
        for i in range(len(pts)-1):
            d.line([pts[i],pts[i+1]], fill=(255,210,80), width=4)
        for x,y in pts:
            d.ellipse([x-10,y-10,x+10,y+10], fill=(255,255,180))
        # dragon eye wink at centre
        d.ellipse([420,360,460,400], fill=(255,80,180))
        d.text((180,850), "DRAGON AWAKENS", fill=(255,220,120))
    elif idx==2:
        # crystal temple + light ribbons dragon
        d.polygon([(360,300),(520,700),(200,700)], fill=(140,220,255))
        d.polygon([(360,300),(430,700),(290,700)], fill=(200,240,255))
        d.rectangle([180,700,540,760], fill=(255,200,80))
        # ribbons
        for k in range(3):
            pts=[]
            for i in range(60):
                x=80+i*9
                y=500+120*math.sin(i*0.25+k*2+local_t*2)+k*60
                pts.append((x,y))
            d.line(pts, fill=(255,100,200) if k%2==0 else (80,220,255), width=8)
        draw_lyra(d, 360, 900, 0.7)
    elif idx==3:
        # nebula sea + comet ride
        for i in range(6):
            y=700+i*70
            d.arc([-100,y-100,820,y+200], start=0, end=180, fill=(255,80,160))
        # comet / skyship
        ship_x = 200+int(80*math.sin(local_t*3))
        d.polygon([(ship_x,750),(ship_x+320,720),(ship_x+260,790),(ship_x+40,800)], fill=(255,210,90))
        d.line([(ship_x,760),(ship_x-120,700)], fill=(120,240,255), width=12)
        d.line([(ship_x,770),(ship_x-100,800)], fill=(255,120,220), width=8)
        draw_lyra(d, 360, 520, 0.85)
    elif idx==4:
        # orrery temple interior
        d.ellipse([110,280,610,780], outline=(255,200,80), width=5)
        d.ellipse([180,350,540,710], outline=(120,220,255), width=4)
        d.ellipse([240,410,480,650], outline=(255,120,220), width=3)
        d.ellipse([330,500,390,560], fill=(255,220,80)) # sun
        for ang,dist,col,r in [(0.5,140,(80,200,255),22),(2.2,190,(255,120,180),18),(4.0,110,(180,255,180),14)]:
            x=360+dist*math.cos(ang+local_t); y=530+dist*0.6*math.sin(ang+local_t)
            d.ellipse([x-r,y-r,x+r,y+r], fill=col)
        # expanding rings from staff
        rr=int(60+local_t*120)%160+40
        d.ellipse([360-rr,780-rr,360+rr,780+rr], outline=(255,240,150))
        draw_lyra(d, 360, 820, 0.9)
    elif idx==5:
        # star whale aurora
        for i in range(5):
            pts=[(x, 250+i*40+30*math.sin(x*0.01+i)) for x in range(0,721,20)]
            d.line(pts, fill=(80,255,180) if i%2==0 else (120,180,255), width=10)
        # whale body
        d.ellipse([80,550,640,820], fill=(70,100,200))
        d.polygon([(600,620),(700,560),(700,760),(600,730)], fill=(70,100,200))
        d.ellipse([150,620,190,660], fill=(255,255,255))
        d.ellipse([160,630,180,650], fill=(10,10,30))
        # lantern stars
        for i in range(7):
            x=140+i*70; y=520+20*math.sin(i+local_t*2)
            d.ellipse([x-8,y-8,x+8,y+8], fill=(255,230,120))
            d.line([(x,y),(x,600)], fill=(255,230,120))
    elif idx==6:
        # portal sacred geometry
        for r in [260,200,140,80]:
            d.ellipse([360-r,540-r,360+r,540+r], outline=(255,200,80), width=4)
        for i in range(6):
            ang=i*math.pi/3+local_t*0.5
            x=360+200*math.cos(ang); y=540+200*math.sin(ang)
            d.line([(360,540),(x,y)], fill=(120,240,255), width=3)
        # spiral galaxy pouring out
        for i in range(120):
            ang=i*0.25; dist=i*2.2
            x=360+dist*math.cos(ang); y=900+dist*0.6*math.sin(ang)
            if 0<x<W and 0<y<H:
                d.ellipse([x-3,y-3,x+3,y+3], fill=(255,200,255))
        draw_lyra(d, 360, 950, 0.65)
    elif idx==7:
        # dawn return cliff
        d.ellipse([480,140,640,300], fill=(255,220,120)) # sun
        d.polygon([(0,1050),(720,1050),(720,1280),(0,1280)], fill=(40,25,55))
        d.polygon([(0,1050),(250,980),(480,1020),(720,1050),(720,1280),(0,1280)], fill=(55,35,75))
        draw_lyra(d, 360, 800, 1.05, hood_down=True, smile=True)
        # glowing star from folded map
        cx2,cy2,r=360,620,34
        pts=[]
        for i in range(10):
            ang=-math.pi/2+i*math.pi/5; rad=r if i%2==0 else r*0.45
            pts.append((cx2+rad*math.cos(ang), cy2+rad*math.sin(ang)))
        d.polygon(pts, fill=(255,240,120))
    # vignette soft
    return img.filter(ImageFilter.GaussianBlur(0.4))

def make_audio(path):
    sr=44100; dur=DURATION; t=np.arange(sr*dur)/sr
    audio=np.zeros((dur, sr, 2) if False else (len(t),), dtype=np.float64)
    # chord progression D Bm G A (freq roots)
    chords=[[293.66,369.99,440,587.33],[246.94,293.66,369.99,493.88],[196,293.66,392,587.33],[220,329.63,440,554.37]]
    out=np.zeros_like(audio)
    for sec in range(dur):
        ch=chords[(sec//8)%4]
        start=sec*sr; end=min(len(t),(sec+1)*sr)
        tt=t[start:end]-sec
        seg=np.zeros(end-start)
        for f in ch:
            seg+=0.12*np.sin(2*np.pi*f*tt)*np.exp(-0.3*tt)
            seg+=0.05*np.sin(2*np.pi*f*2*tt)*np.exp(-0.8*tt)
        # bell arpeggio
        for n, f in enumerate(ch):
            bt=n*0.5
            mask=tt>=bt
            if np.any(mask):
                seg[mask]+=0.15*np.sin(2*np.pi*f*2*(tt[mask]-bt))*np.exp(-3*(tt[mask]-bt))
        out[start:end]=seg
    # shimmer
    out+=0.03*np.sin(2*np.pi*880*t)*np.sin(2*np.pi*0.1*t)
    out=np.clip(out*0.8,-1,1)
    stereo=np.column_stack([out,out*0.95])
    pcm=(stereo*32767).astype(np.int16)
    import wave
    with wave.open(path,'w') as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr); wf.writeframes(pcm.tobytes())

def main():
    wav=os.path.join(HERE,'_score.wav')
    make_audio(wav)
    # pipe frames to ffmpeg
    cmd=['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-c:v','libx264','-pix_fmt','yuv420p','-crf','23','-preset','veryfast','-c:a','aac','-b:a','128k','-shortest',os.path.join(HERE,'video.mp4')]
    proc=subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    for f in range(TOTAL):
        global_t=f/FPS; scene=min(7,int(global_t//8)); local_t=(global_t-scene*8)/8
        # slow zoom/pan effect via slight crop simulation: just use frame as is, motion inside scenes
        frame=scene_frame(scene, local_t, global_t)
        proc.stdin.write(np.asarray(frame).tobytes())
        if f%60==0: print(f'frame {f}/{TOTAL}', flush=True)
    proc.stdin.close(); err=proc.stderr.read(); proc.wait()
    if proc.returncode!=0:
        print(err.decode()[-3000:]); sys.exit(1)
    os.remove(wav)
    print('done')

if __name__=='__main__':
    main()
