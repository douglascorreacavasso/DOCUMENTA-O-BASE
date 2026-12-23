"""Original PONTE icon, no external images or dependencies."""
import argparse,struct
from pathlib import Path
def icon(path):
    w=h=32;bg=(16,25,35);cyan=(65,211,209);blue=(121,168,255);fg=(234,243,247)
    pix=[]
    for y in range(h-1,-1,-1):
      for x in range(w):
        c=bg
        if 3<=x<13 and 8<=y<24:c=cyan
        if 19<=x<29 and 8<=y<24:c=blue
        if (5<=x<11 and 10<=y<20) or (21<=x<27 and 10<=y<20):c=bg
        if (10<=x<22 and 14<=y<18) or (16<=x<20 and 11<=y<21):c=fg
        pix.append(bytes([c[2],c[1],c[0],255]))
    bmp=struct.pack("<IiiHHIIiiII",40,w,h*2,1,32,0,w*h*4,0,0,0,0)+b"".join(pix)+b"\0"*(h*((w+31)//32)*4)
    header=struct.pack("<HHH",0,1,1)+struct.pack("<BBBBHHII",w,h,0,0,1,32,len(bmp),22)
    Path(path).write_bytes(header+bmp)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("path");icon(p.parse_args().path)
