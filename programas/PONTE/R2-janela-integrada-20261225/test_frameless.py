import tkinter as tk
from tkinter import ttk
from janela_integrada import *
from pathlib import Path
import json,time
from ctypes import *
root=tk.Tk();root.title("PONTE — teste genérico");root.geometry("980x720+50+50");root.minsize(920,680);root.configure(bg="#112233")
style=ttk.Style(root);style.theme_use("clam");style.configure("TFrame",background="#112233");style.configure("TLabel",background="#112233",foreground="#e6edf4")
bar=ttk.Frame(root);bar.pack(fill="x",padx=16,pady=8);label=ttk.Label(bar,text="PONTE   ARQUIVOS • teste genérico",font=("Segoe UI",18));label.pack(side="left")
ttk.Label(root,text="Só janela sintética. Sem receptor, rede, arquivos ou QR de usuário.").pack(anchor="w",padx=18,pady=10)
closed=[]
def on_close():closed.append(True);root.destroy()
root.protocol("WM_DELETE_WINDOW",on_close)
r=integrar_janela(root,bar,label,tk,ttk);assert r
root.update();time.sleep(.3)
u=windll.user32;g=windll.gdi32
u.GetWindowRgn.argtypes=(w.HWND,w.HRGN);u.GetWindowRgn.restype=c_int
g.CreateRectRgn.argtypes=(c_int,c_int,c_int,c_int);g.CreateRectRgn.restype=w.HRGN
g.PtInRegion.argtypes=(w.HRGN,c_int,c_int);g.DeleteObject.argtypes=(w.HGDIOBJ,)
def rounded():
 reg=g.CreateRectRgn(0,0,0,0);n=u.GetWindowRgn(r["hwnd"],reg);ok=n>0 and not g.PtInRegion(reg,0,0) and g.PtInRegion(reg,20,20);g.DeleteObject(reg);return bool(ok)
def shot():
 hwnd=r["hwnd"];rr=w.RECT();assert u.GetWindowRect(hwnd,byref(rr));ww,hh=rr.right-rr.left,rr.bottom-rr.top
 u.GetWindowDC.argtypes=(w.HWND,);u.GetWindowDC.restype=w.HDC;u.ReleaseDC.argtypes=(w.HWND,w.HDC);u.PrintWindow.argtypes=(w.HWND,w.HDC,w.UINT)
 g.CreateCompatibleDC.argtypes=(w.HDC,);g.CreateCompatibleDC.restype=w.HDC;g.CreateCompatibleBitmap.argtypes=(w.HDC,c_int,c_int);g.CreateCompatibleBitmap.restype=w.HBITMAP;g.SelectObject.argtypes=(w.HDC,w.HGDIOBJ);g.SelectObject.restype=w.HGDIOBJ;g.DeleteDC.argtypes=(w.HDC,);g.GetDIBits.argtypes=(w.HDC,w.HBITMAP,w.UINT,w.UINT,c_void_p,c_void_p,w.UINT)
 dc=u.GetWindowDC(hwnd);mem=g.CreateCompatibleDC(dc);bmp=g.CreateCompatibleBitmap(dc,ww,hh);old=g.SelectObject(mem,bmp);ok=u.PrintWindow(hwnd,mem,2);g.SelectObject(mem,old)
 import struct
 b=struct.pack('<IiiHHIIiiII',40,ww,-hh,1,32,0,ww*hh*4,0,0,0,0);hdr=create_string_buffer(b);buf=create_string_buffer(ww*hh*4);n=g.GetDIBits(mem,bmp,0,hh,buf,hdr,0);g.DeleteObject(bmp);g.DeleteDC(mem);u.ReleaseDC(hwnd,dc);assert n==hh and ok
 raw=buf.raw;(Path(__file__).parent/'shell.bmp').write_bytes(struct.pack('<2sIHHI',b'BM',54+len(raw),0,0,54)+b+raw);return True
proof={"caption_removed":(r["native_style_after"]&0xC00000)==0,"only_caption_style_changed":r["native_style_before"]^r["native_style_after"]==0xC40000,"rounded":rounded(),"three_controls":len(r["buttons"])==3,"takefocus":all(str(b.cget("takefocus"))=="1" for b in r["buttons"].values()),"same_title_row":label.master==bar,"screenshot":shot()}
xy=(root.winfo_x(),root.winfo_y());label.event_generate("<ButtonPress-1>",x=5,y=5,rootx=xy[0]+10,rooty=xy[1]+10);label.event_generate("<B1-Motion>",x=25,y=25,rootx=xy[0]+40,rooty=xy[1]+35);root.update();proof["drag_real"]=root.winfo_x()!=xy[0] or root.winfo_y()!=xy[1]
def native_size():
 rr=w.RECT();u.GetWindowRect(r["hwnd"],byref(rr));return rr.right-rr.left,rr.bottom-rr.top
wh=native_size();r["resize"](40,20);root.update();new=native_size();proof["resize_real"]=new==(wh[0]+40,wh[1]+20);proof["resize_sizes"]=[wh,new];proof["resize_rounded"]=rounded()
r["buttons"]["max"].invoke();root.update();proof["max"]=root.state()=="zoomed";proof["max_unclipped"]=not rounded()
r["buttons"]["max"].invoke();root.update();proof["restore"]=root.state()=="normal";proof["restore_rounded"]=rounded()
r["buttons"]["min"].invoke();root.update();proof["min"]=root.state()=="iconic";root.deiconify();root.update();proof["restore_min"]=root.state()=="normal"
r["buttons"]["close"].invoke();proof["existing_close_handler"]=closed==[True]
(Path(__file__).parent/'proof.json').write_text(json.dumps(proof,indent=2),encoding='utf8');print(json.dumps(proof),flush=True)
