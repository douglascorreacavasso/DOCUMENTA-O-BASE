"""Interface Tk Windows, somente moldura/cabeçalho."""
import os,ctypes
from ctypes import wintypes as w
def integrar_janela(root,barra,titulo,tk,ttk):
    if os.name!="nt":return None
    u=ctypes.WinDLL("user32",use_last_error=True);g=ctypes.WinDLL("gdi32",use_last_error=True)
    u.GetAncestor.argtypes=[w.HWND,w.UINT];u.GetAncestor.restype=w.HWND
    u.GetWindowThreadProcessId.argtypes=[w.HWND,ctypes.POINTER(w.DWORD)]
    u.GetWindowLongW.argtypes=[w.HWND,ctypes.c_int];u.GetWindowLongW.restype=ctypes.c_long
    u.SetWindowLongW.argtypes=[w.HWND,ctypes.c_int,ctypes.c_long];u.SetWindowLongW.restype=ctypes.c_long
    u.SetWindowPos.argtypes=[w.HWND,w.HWND,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_int,w.UINT]
    u.GetWindowRect.argtypes=[w.HWND,ctypes.POINTER(w.RECT)]
    u.SetWindowRgn.argtypes=[w.HWND,w.HANDLE,w.BOOL]
    g.CreateRoundRectRgn.argtypes=[ctypes.c_int]*6;g.CreateRoundRectRgn.restype=w.HANDLE
    g.DeleteObject.argtypes=[w.HANDLE]
    root.update_idletasks();hwnd=u.GetAncestor(w.HWND(root.winfo_id()),2);pid=w.DWORD()
    if not hwnd or not u.GetWindowThreadProcessId(hwnd,ctypes.byref(pid)) or pid.value!=os.getpid():return None
    style=u.GetWindowLongW(hwnd,-16)
    u.SetWindowLongW(hwnd,-16,style&~0x00c40000);u.SetWindowPos(hwnd,None,0,0,0,0,0x0027)
    if u.GetWindowLongW(hwnd,-16)&0x00c00000:return None
    last=[None];drag=[]
    def shape(event=None):
        if event is not None and event.widget is not root:return
        if root.state()=="iconic":return
        r=w.RECT()
        if not u.GetWindowRect(hwnd,ctypes.byref(r)):return
        key=(r.right-r.left,r.bottom-r.top,root.state())
        if key==last[0]:return
        last[0]=key
        if key[2]=="zoomed":u.SetWindowRgn(hwnd,None,True);return
        if min(key[:2])<32:return
        try:dpi=u.GetDpiForWindow(hwnd)
        except Exception:dpi=96
        rad=max(12,round(22*dpi/96));reg=g.CreateRoundRectRgn(0,0,key[0]+1,key[1]+1,rad,rad)
        if reg and not u.SetWindowRgn(hwnd,reg,True):g.DeleteObject(reg)
    def toggle():
        root.state("normal" if root.state()=="zoomed" else "zoomed");root.after_idle(shape)
    def close():
        handler=root.protocol("WM_DELETE_WINDOW")
        if handler:root.tk.call(handler)
        else:root.destroy()
    def start(e):
        if root.state()=="normal":drag[:]=[e.x_root,e.y_root,root.winfo_x(),root.winfo_y()]
    def move(e):
        if drag and root.state()=="normal":root.geometry(f"+{drag[2]+e.x_root-drag[0]}+{drag[3]+e.y_root-drag[1]}")
    def resize(dx,dy):
        if root.state()!="normal":return
        mw,mh=root.minsize();r=w.RECT();u.GetWindowRect(hwnd,ctypes.byref(r));u.SetWindowPos(hwnd,None,0,0,max(mw,r.right-r.left+dx),max(mh,r.bottom-r.top+dy),0x0016);root.after_idle(shape)
    titulo.configure(cursor="fleur");titulo.bind("<ButtonPress-1>",start,add="+");titulo.bind("<B1-Motion>",move,add="+");titulo.bind("<Double-Button-1>",lambda e:toggle(),add="+")
    buttons={}; style_ui=ttk.Style(root); bg=style_ui.lookup('TFrame','background') or '#112233'; fg=style_ui.lookup('TLabel','foreground') or '#e6edf4';style_ui.configure('Window.TButton',background=bg,foreground=fg,padding=3);style_ui.map('Window.TButton',background=[('active','#294255')]);
    for key,text,cmd in (("close","×",close),("max","□",toggle),("min","−",root.iconify)):
        b=ttk.Button(barra,text=text,width=3,command=cmd,takefocus=True,style='Window.TButton');b.pack(side="right",padx=2);buttons[key]=b
    for key,xy in (("Left",(-32,0)),("Right",(32,0)),("Up",(0,-32)),("Down",(0,32))):
        root.bind("<Control-Alt-"+key+">",lambda e,a=xy:resize(*a),add="+")
    grip=ttk.Label(root,text='◢',cursor='size_nw_se');grip.place(relx=1,rely=1,anchor='se');grip.lift();rs=[]
    def rstart(e):rs[:]=[e.x_root,e.y_root]
    def rend(e):
        if rs:resize(e.x_root-rs[0],e.y_root-rs[1]);rs.clear()
    grip.bind('<ButtonPress-1>',rstart);grip.bind('<ButtonRelease-1>',rend)
    root.bind("<Configure>",shape,add="+");root.bind("<Map>",shape,add="+");shape()
    return {"hwnd":hwnd,"buttons":buttons,"shape":shape,"resize":resize,"native_style_before":style,"native_style_after":u.GetWindowLongW(hwnd,-16)}
