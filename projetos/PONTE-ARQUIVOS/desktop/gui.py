"""PONTE Arquivos — interface Windows (Tk). No service or autorun."""
import json
import os
import queue
import socket
import sys
import threading
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import segno
from receiver import serve,valid_bind

BG="#101923";PANEL="#192936";FG="#eaf3f7";CYAN="#41d3d1";MUTED="#a6b9c5"
GREEN="#5fe08a";RED="#ff9a8a"
PORTA=8443;LIMITE_GIB=64;QR_LADO=270
APK_URL="https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/raw/entrega/ponte-arquivos/projetos/PONTE-ARQUIVOS/instaladores/PONTE-Arquivos.apk"
PASTA_PADRAO="E:\\PONTE Recebidos" if os.name=="nt" else ""

def local_addresses():
    """IPv4 privados deste PC; o primeiro é o da rede em uso."""
    found=[]
    def add(ip):
        try:ip=valid_bind(ip)
        except ValueError:return
        if ip not in found and not ip.startswith("127."):found.append(ip)
    try:
        with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as s:
            s.connect(("192.0.2.1",9));add(s.getsockname()[0]) # UDP connect só consulta a rota; nada é enviado.
    except OSError:pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(),None,socket.AF_INET):add(info[4][0])
    except OSError:pass
    return found+["127.0.0.1"]

def link(ip,port,fingerprint,code):return f"ponte://parear?v=1&ip={ip}&porta={port}&pin={fingerprint}&codigo={code}"

def qr_image(root,text,side=QR_LADO):
    rows=[list(r) for r in segno.make(text,error="l",micro=False).matrix_iter(border=4)]
    z=max(1,side//len(rows));im=tk.PhotoImage(master=root,width=len(rows)*z,height=len(rows)*z)
    im.put(" ".join("{"+" ".join("#000000" if c else "#ffffff" for c in r for _ in range(z))+"}" for r in rows for _ in range(z)))
    return im

def size_text(n):return (f"{n/1024:.0f} KB" if n<1048576 else f"{n/1048576:.1f} MB").replace(".",",")

def has_internet():
    try:
        with socket.create_connection(("github.com",443),timeout=4):return True
    except OSError:return False

def config_path():
    base=os.environ.get("APPDATA");return Path(base)/"PonteArquivos"/"config.json" if base else None

def load_folder():
    try:folder=json.loads(config_path().read_text(encoding="utf-8"))["pasta"]
    except (OSError,ValueError,KeyError,TypeError,AttributeError):return ""
    return folder if isinstance(folder,str) and Path(folder).is_dir() else ""

def save_folder(folder):
    p=config_path()
    if not p:return
    try:p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps({"pasta":folder},ensure_ascii=False),encoding="utf-8")
    except OSError:pass

def icon(root):
    im=tk.PhotoImage(master=root,width=32,height=32)
    im.put(BG,to=(0,0,32,32));im.put(CYAN,to=(3,8,13,24));im.put("#79a8ff",to=(19,8,29,24))
    im.put(BG,to=(5,10,11,20));im.put(BG,to=(21,10,27,20));im.put(FG,to=(10,14,22,18));im.put(FG,to=(16,11,20,21))
    return im

def integrar_janela(root,barra,titulo,tk,ttk):
    import ctypes
    from ctypes import wintypes as w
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


class App:
    def __init__(self,root,folder=""):
        self.root=root;self.server=None;self.receiver=None;self.listener=None;self.running=False
        self.events=queue.Queue(maxsize=256);self.closing=False;self.qr=None;self.shown=None;self.active={};self.received=0;self.internet=None;self.quit=threading.Event()
        root.title("PONTE Arquivos | Receptor Windows");root.geometry("940x740");root.minsize(920,680);root.configure(bg=BG)
        self.ico=icon(root)
        if getattr(sys,"frozen",False) and os.name=="nt":root.iconbitmap(default=sys.executable)
        else:root.iconphoto(True,self.ico)
        style=ttk.Style(root);style.theme_use("clam")
        style.configure("TFrame",background=BG);style.configure("TLabel",background=BG,foreground=FG,font=("Segoe UI",10))
        style.configure("Title.TLabel",font=("Segoe UI",22,"bold"),foreground=CYAN)
        style.configure("Big.TLabel",font=("Segoe UI",15,"bold"));style.configure("Step.TLabel",font=("Segoe UI",12))
        style.configure("Muted.TLabel",foreground=MUTED);style.configure("TButton",padding=8,background="#26404f",foreground=FG,bordercolor="#345263",lightcolor="#26404f",darkcolor="#26404f",font=("Segoe UI",10))
        style.map("TButton",background=[("disabled",PANEL),("active","#315366")],foreground=[("disabled","#6d818d")])
        for w in ("TEntry","TCombobox"):
            style.configure(w,fieldbackground=PANEL,foreground=FG,background="#26404f",arrowcolor=FG,bordercolor="#345263",lightcolor=PANEL,darkcolor=PANEL,padding=5)
            style.map(w,fieldbackground=[("readonly",PANEL),("disabled",PANEL)],foreground=[("disabled",MUTED),("readonly",FG)],selectbackground=[("readonly",PANEL)],selectforeground=[("readonly",FG)])
        style.configure("Go.TButton",font=("Segoe UI",12,"bold"),padding=12,background=CYAN,foreground=BG)
        style.map("Go.TButton",background=[("disabled",PANEL),("active","#6be3e1")],foreground=[("disabled",MUTED)])
        style.configure("Treeview",rowheight=28,background=PANEL,foreground=FG,fieldbackground=PANEL,bordercolor=PANEL,lightcolor=PANEL,darkcolor=PANEL)
        style.configure("Treeview.Heading",background="#26404f",foreground=FG,relief="flat",font=("Segoe UI",10,"bold"));style.map("Treeview.Heading",background=[("active","#26404f")])
        style.configure("Vertical.TScrollbar",background="#26404f",troughcolor=PANEL,bordercolor=PANEL,arrowcolor=FG)
        addresses=local_addresses()
        self.ip=tk.StringVar(value=addresses[0]);self.folder=tk.StringVar(value=folder)
        self.status=tk.StringVar(value="Parado");self.code=tk.StringVar(value="—")
        self.fingerprint=tk.StringVar(value="—");self.address=tk.StringVar(value="—")
        frame=ttk.Frame(root,padding=18);frame.pack(fill="both",expand=True)
        barra_janela=ttk.Frame(frame);barra_janela.pack(fill="x",pady=(0,12))
        titulo_janela=ttk.Label(barra_janela,text="PONTE  ARQUIVOS",style="Title.TLabel");titulo_janela.pack(side="left")
        root.after_idle(lambda: setattr(self,"_janela_integrada",integrar_janela(root,barra_janela,titulo_janela,tk,ttk)))
        top=ttk.Frame(frame);top.pack(fill="x");top.columnconfigure(2,weight=1)
        for col,text in ((0,"1. Baixar no celular"),(1,"2. Conectar o celular")):ttk.Label(top,text=text,style="Big.TLabel").grid(row=0,column=col,sticky="w",pady=(0,8))
        self.apk_qr=qr_image(root,APK_URL)
        apk=tk.Canvas(top,width=QR_LADO,height=QR_LADO,bg="#ffffff",highlightthickness=0);apk.grid(row=1,column=0,sticky="n",padx=(0,18));apk.create_image(QR_LADO//2,QR_LADO//2,image=self.apk_qr)
        self.canvas=tk.Canvas(top,width=QR_LADO,height=QR_LADO,bg=PANEL,highlightthickness=0);self.canvas.grid(row=1,column=1,sticky="n",padx=(0,22))
        for col,text in ((0,"Leia com a câmera do celular. Ele baixa e pergunta se quer instalar."),(1,"Leia com a câmera ou com o botão Ler QR Code do aplicativo. Use o mesmo Wi-Fi.")):ttk.Label(top,text=text,style="Muted.TLabel",wraplength=QR_LADO).grid(row=2,column=col,sticky="nw",pady=(6,0))
        side=ttk.Frame(top);side.grid(row=0,column=2,rowspan=3,sticky="nsew")
        ttk.Label(side,textvariable=self.status,style="Big.TLabel",wraplength=290).pack(anchor="w",pady=(0,10))
        self.signals={}
        for key in ("phone","pc_net","phone_net"):
            w=tk.Label(side,bg=BG,fg=MUTED,font=("Segoe UI",12),anchor="w",justify="left",wraplength=290);w.pack(anchor="w",pady=3);self.signals[key]=w
        self.start_button=ttk.Button(side,text="Iniciar",style="Go.TButton",command=self.toggle);self.start_button.pack(anchor="w",fill="x",pady=(14,8))
        self.new_button=ttk.Button(side,text="Vincular outro celular",command=self.relink,state="disabled");self.new_button.pack(anchor="w",fill="x",pady=(0,8))
        self.manual_button=ttk.Button(side,text="Digitar em vez de ler",command=self.toggle_manual);self.manual_button.pack(anchor="w",fill="x")
        dest=ttk.Frame(frame);dest.pack(fill="x",pady=(14,0));dest.columnconfigure(1,weight=1);self.dest_row=dest
        ttk.Label(dest,text="Salvar em").grid(row=0,column=0,padx=(0,10))
        ttk.Entry(dest,textvariable=self.folder,state="readonly").grid(row=0,column=1,sticky="ew")
        self.browse=ttk.Button(dest,text="Escolher pasta…",command=self.choose);self.browse.grid(row=0,column=2,padx=(8,0))
        self.open_button=ttk.Button(dest,text="Abrir pasta",command=self.open_folder);self.open_button.grid(row=0,column=3,padx=(8,0))
        ttk.Label(dest,text="Rede").grid(row=0,column=4,padx=(14,8))
        self.ip_select=ttk.Combobox(dest,textvariable=self.ip,values=addresses,width=14,state="readonly");self.ip_select.grid(row=0,column=5)
        self.manual=ttk.Frame(frame);self.manual.columnconfigure(1,weight=1)
        for row,label,var in ((0,"Endereço e porta",self.address),(1,"Fingerprint",self.fingerprint),(2,"Código de 8 dígitos",self.code)):
            ttk.Label(self.manual,text=label).grid(row=row,column=0,sticky="w",pady=3,padx=(0,10))
            ttk.Entry(self.manual,textvariable=var,state="readonly").grid(row=row,column=1,sticky="ew")
            ttk.Button(self.manual,text="Copiar",command=lambda v=var:self.copy(v.get())).grid(row=row,column=2,padx=(6,0))
        self.receiving=tk.StringVar(value="Arquivos recebidos");ttk.Label(frame,textvariable=self.receiving,font=("Segoe UI",12,"bold")).pack(anchor="w",pady=(16,4))
        style.configure("Horizontal.TProgressbar",background=CYAN,troughcolor=PANEL,bordercolor=PANEL)
        self.bar=ttk.Progressbar(frame,maximum=1000);self.bar.pack(fill="x",pady=(0,6))
        ttk.Label(frame,text="Nada é sobrescrito. Se algo falhar, o original continua no celular.",style="Muted.TLabel").pack(side="bottom",anchor="w",pady=(8,0))
        area=ttk.Frame(frame);area.pack(fill="both",expand=True)
        self.table=ttk.Treeview(area,columns=("name","status","bytes"),show="headings",height=5)
        self.table.heading("name",text="Arquivo");self.table.heading("status",text="Estado");self.table.heading("bytes",text="Progresso")
        self.table.column("name",width=360);self.table.column("status",width=130);self.table.column("bytes",width=220)
        roll=ttk.Scrollbar(area,command=self.table.yview);self.table.configure(yscrollcommand=roll.set);roll.pack(side="right",fill="y");self.table.pack(side="left",fill="both",expand=True)
        self.draw(None);self.show_signals()
        root.protocol("WM_DELETE_WINDOW",self.close);root.after(150,self.tick)
    def draw(self,kind,text=None):
        if self.shown==(kind,text):return
        self.shown=(kind,text);c=self.canvas;c.delete("all");m=QR_LADO//2
        if kind=="qr":self.qr=qr_image(self.root,text);c.create_rectangle(0,0,QR_LADO,QR_LADO,fill="#ffffff",width=0);c.create_image(m,m,image=self.qr)
        elif kind in ("ok","away"):
            tone=GREEN if kind=="ok" else MUTED
            c.create_oval(m-60,m-90,m+60,m+30,outline=tone,width=8);c.create_line(m-28,m-28,m-6,m-6,m+32,m-54,fill=tone,width=10,capstyle="round",joinstyle="round")
            c.create_text(m,m+75,text="Conectado" if kind=="ok" else "Aguardando o celular",fill=FG,font=("Segoe UI",16,"bold"))
        else:c.create_text(m,m,text=text or "O QR Code\naparece aqui",fill=MUTED,font=("Segoe UI",14),justify="center")
    def signal(self,key,ok,text):
        mark,color={True:("✔",GREEN),False:("✕",RED),None:("○",MUTED)}[ok];value=(f"{mark}  {text}",color)
        if (self.signals[key]["text"],self.signals[key]["fg"])!=value:self.signals[key].configure(text=value[0],fg=value[1])
    def show_signals(self,linked=False,alive=False,peer=None):
        self.signal("phone",alive if linked else None,"Celular conectado" if alive else "Celular desligado, fora da rede ou com o aplicativo fechado" if linked else "Nenhum celular vinculado")
        self.signal("pc_net",self.internet,{True:"PC com internet",False:"PC sem internet",None:"Verificando a internet do PC…"}[self.internet])
        self.signal("phone_net",peer if alive else None,{True:"Celular com internet",False:"Celular sem internet",None:"Internet do celular: aparece ao conectar"}[peer if alive else None])
    def watch_internet(self):
        while not self.quit.is_set():self.internet=has_internet();self.quit.wait(20)
    def transfer(self,state,i,name,n,total):
        if state in ("done","failed"):self.active.pop(i,None);self.received+=state=="done"
        else:self.active[i]=(name,n,total)
        if self.active:
            name,n,total=next(reversed(self.active.values()));self.receiving.set(f"Recebendo: {name}   •   {self.received} recebido(s)");self.bar.configure(value=1000*n/total if total else 1000)
        else:self.receiving.set(f"✔ {self.received} arquivo(s) recebido(s)");self.bar.configure(value=1000 if self.received else 0)
    def toggle_manual(self):
        if self.manual.winfo_manager():self.manual.pack_forget();self.manual_button.configure(text="Digitar em vez de ler")
        else:self.manual.pack(fill="x",pady=(12,0),after=self.dest_row);self.manual_button.configure(text="Esconder os dados")
    def choose(self):
        initial=self.folder.get() or ("E:\\" if Path("E:\\").is_dir() else None)
        path=filedialog.askdirectory(initialdir=initial,mustexist=True,title="Pasta de destino no E:")
        if path:
            if os.name=="nt" and Path(path).drive.upper()!="E:":messagebox.showerror("Destino","Escolha uma pasta do disco E:.");return
            self.folder.set(os.path.normpath(path))
    def open_folder(self):
        p=Path(self.folder.get())
        if self.folder.get() and p.is_dir() and os.name=="nt":os.startfile(p)
    def copy(self,text):
        if text!="—":self.root.clipboard_clear();self.root.clipboard_append(text)
    def progress(self,*args):
        try:self.events.put_nowait(("transfer",args))
        except queue.Full:
            if args[0] in ("done","failed"):
                try:self.events.get_nowait();self.events.put_nowait(("transfer",args))
                except (queue.Empty,queue.Full):pass
    def toggle(self):
        if self.running:self.stop();return
        try:
            if not self.folder.get():
                if not PASTA_PADRAO:raise ValueError("Escolha a pasta de destino.")
                Path(PASTA_PADRAO).mkdir(exist_ok=True);self.folder.set(PASTA_PADRAO)
            path=Path(self.folder.get())
            if not path.is_dir() or (os.name=="nt" and path.drive.upper()!="E:"):raise ValueError("Escolha uma pasta que exista no disco E:.")
            ip=valid_bind(self.ip.get())
            if ip.startswith("127."):raise ValueError("Este PC não está em uma rede local. Conecte ao Wi-Fi ou ao cabo e abra o programa de novo.")
        except (ValueError,OSError) as e:messagebox.showerror("PONTE Arquivos",str(e));return
        self.start_button.configure(state="disabled");self.status.set("Preparando o QR Code…")
        def start():
            try:self.events.put(("started",serve(ip,PORTA,path,LIMITE_GIB*1024**3,self.progress)))
            except Exception as e:self.events.put(("error",str(e)))
        threading.Thread(target=start,daemon=True).start()
    def relink(self):
        if self.receiver:self.receiver.disconnect();self.receiver.new_code()
    def stop(self):
        if not self.server:return
        self.server.close_receiver();self.server=None;self.receiver=None;self.running=False
        self.status.set("Parado");self.address.set("—");self.fingerprint.set("—");self.code.set("—");self.draw(None)
        self.start_button.configure(text="Iniciar",state="normal",style="Go.TButton");self.browse.configure(state="normal");self.ip_select.configure(state="readonly")
        self.new_button.configure(state="disabled")
    def tick(self):
        while True:
            try:kind,value=self.events.get_nowait()
            except queue.Empty:break
            if kind=="started":
                self.server,self.receiver,fp,self.listener=value
                if self.closing:self.server.close_receiver();return
                self.running=True;ip,port=self.server.server_address;self.address.set(f"{ip}:{port}");self.fingerprint.set(fp)
                save_folder(self.folder.get());self.receiver.new_code()
                self.start_button.configure(text="Parar",state="normal",style="TButton")
                self.browse.configure(state="disabled");self.ip_select.configure(state="disabled");self.new_button.configure(state="normal")
            elif kind=="error":
                self.status.set("Não foi possível iniciar");self.start_button.configure(state="normal");messagebox.showerror("PONTE Arquivos",value)
            elif kind=="transfer":
                state,i,name,n,total=value;self.transfer(*value);status={"start":"Recebendo","progress":"Recebendo","done":"Recebido","failed":"Falhou"}[state]
                text=f"{size_text(n)} de {size_text(total)}" if state in ("start","progress") else size_text(total) if state=="done" else "Original preservado"
                if self.table.exists(i):self.table.item(i,values=(name,status,text))
                else:self.table.insert("",0,iid=i,values=(name,status,text))
        if self.receiver:self.refresh()
        else:self.show_signals()
        if not self.closing:self.root.after(150,self.tick)
    def refresh(self):
        r=self.receiver
        with r.lock:
            now=r.clock();linked=r.token_hash is not None and now<r.expires
            # Renova só o que venceu por tempo; código travado por 5 erros espera o clique do usuário.
            if not linked and (r.token_hash is not None or (r.code and now>=r.code_expires)):r.token_hash=None;r.new_code()
            code=r.code;r.internet=self.internet;alive=linked and (bool(r.pending) or (r.last_seen is not None and now-r.last_seen<16));peer=r.peer_internet
        self.show_signals(linked,alive,peer)
        self.code.set(code or "—")
        if linked:self.status.set("Vinculado. Escolha os arquivos no celular." if alive else "Vinculado, mas o celular não está respondendo.");self.draw("ok" if alive else "away")
        elif code:
            ip,port=self.server.server_address;self.status.set("Leia o QR Code com o celular");self.draw("qr",link(ip,port,self.fingerprint.get(),code))
        else:self.status.set("Código bloqueado após 5 erros");self.draw("none","Clique em\nVincular outro celular")
    def close(self):
        self.closing=True;self.quit.set()
        if self.server:self.stop()
        self.root.destroy()

def _ponte_ui_shell_test(root, output):
    """Explicit synthetic QA mode; no receiver or network calls."""
    global local_addresses
    def deny(*args,**kwargs):raise AssertionError("Network forbidden in UI shell QA")
    local_addresses=lambda:["127.0.0.1"]
    # Mock only this QA process: fail if a network call is attempted.
    socket.socket=deny;socket.getaddrinfo=deny;socket.create_connection=deny
    root.geometry("940x740+40+40")
    app=App(root);root.update_idletasks();root.update()
    assert app.server is None and app.listener is None and app.receiver is None and not app.running and app.folder.get()==""
    app.draw("qr",link("192.0.2.1",PORTA,"a"*64,"12345678"));root.update_idletasks()
    shell=app._janela_integrada
    from ctypes import wintypes as w
    import ctypes
    u=ctypes.windll.user32;g=ctypes.windll.gdi32
    u.GetWindowRgn.argtypes=(w.HWND,w.HRGN);u.GetWindowRgn.restype=ctypes.c_int
    g.CreateRectRgn.argtypes=(ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_int);g.CreateRectRgn.restype=w.HRGN
    g.PtInRegion.argtypes=(w.HRGN,ctypes.c_int,ctypes.c_int);g.DeleteObject.argtypes=(w.HGDIOBJ,)
    def rounded():
        rr=g.CreateRectRgn(0,0,0,0);n=u.GetWindowRgn(shell["hwnd"],rr);valid=n>0 and not g.PtInRegion(rr,0,0) and g.PtInRegion(rr,20,20);g.DeleteObject(rr);return bool(valid)
    def native_size():
        rect=w.RECT();assert u.GetWindowRect(shell["hwnd"],ctypes.byref(rect));return rect.right-rect.left,rect.bottom-rect.top
    qr=app.qr.width();proof={"schema":"ponte.gui.smoke.v2","tk":str(tk.TkVersion),"title":root.title(),"default_no_listener":True,"qr_px":qr,"test_only":True,"no_network":True,"folder_empty":app.folder.get()=="","caption_removed":(shell["native_style_after"]&0xc00000)==0,"rounded":rounded(),"hwnd":int(shell["hwnd"]),"pid":os.getpid()}
    orig=native_size();shell["resize"](40,20);root.update();proof["resize"]=native_size()==(orig[0]+40,orig[1]+20);proof["resize_round"]=rounded()
    shell["buttons"]["max"].invoke();root.update();proof["max"]=root.state()=="zoomed";proof["max_no_round"]=not rounded()
    shell["buttons"]["max"].invoke();root.update();proof["restore"]=root.state()=="normal";proof["restore_round"]=rounded()
    shell["buttons"]["min"].invoke();root.update();proof["min"]=root.state()=="iconic";root.deiconify();root.update();proof["restore_min"]=root.state()=="normal"
    # An external test harness may capture this precise synthetic HWND. No other window is captured.
    assert app.server is None and app.listener is None and app.receiver is None and not app.running and app.folder.get()==""
    proof["no_listener_after_controls"]=True
    output.write_text(json.dumps(proof,ensure_ascii=False,indent=2),encoding="utf-8")
    def finish():
        shell["buttons"]["close"].invoke()
        proof["close_handler"]=app.closing and app.quit.is_set()
        proof["no_listener_after_close"]=app.server is None and not app.running and app.listener is None
        output.write_text(json.dumps(proof,ensure_ascii=False,indent=2),encoding="utf-8")
    root.after(10000,finish);root.mainloop()

def main():
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument("--smoke-test",type=Path);parser.add_argument("--ui-shell-test",type=Path);args=parser.parse_args()
    root=tk.Tk()
    if args.ui_shell_test:return _ponte_ui_shell_test(root,args.ui_shell_test)
    if args.smoke_test:
        root.withdraw();app=App(root);root.update_idletasks()
        assert app.server is None and not app.running and app.folder.get()==""
        app.draw("qr",link("192.168.0.10",PORTA,"a"*64,"12345678"));assert app.qr.width()>200
        result={"schema":"ponte.gui.smoke.v2","tk":str(tk.TkVersion),"title":root.title(),"default_no_listener":True,"qr_px":app.qr.width()}
        args.smoke_test.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8");app.close();return
    folder=load_folder();app=App(root,folder)
    threading.Thread(target=app.watch_internet,daemon=True).start()
    if not app.ip.get().startswith("127."):root.after(300,app.toggle) # O QR Code de conexão aparece sozinho.
    root.mainloop()
if __name__=="__main__":main()
