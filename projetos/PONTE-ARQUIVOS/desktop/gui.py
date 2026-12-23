"""PONTE Arquivos — interface Windows (Tk). No service or autorun."""
import os
import queue
import socket
import sys
import threading
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from receiver import serve,valid_bind

BG="#101923";PANEL="#192936";FG="#eaf3f7";CYAN="#41d3d1"

def local_addresses():
    values={"127.0.0.1"}
    try:
        for info in socket.getaddrinfo(socket.gethostname(),None,socket.AF_INET):
            try:values.add(valid_bind(info[4][0]))
            except ValueError:pass
    except OSError:pass
    return sorted(values,key=lambda s:(s=="127.0.0.1",s))

def icon(root):
    im=tk.PhotoImage(master=root,width=32,height=32)
    im.put(BG,to=(0,0,32,32));im.put(CYAN,to=(3,8,13,24));im.put("#79a8ff",to=(19,8,29,24))
    im.put(BG,to=(5,10,11,20));im.put(BG,to=(21,10,27,20));im.put(FG,to=(10,14,22,18));im.put(FG,to=(16,11,20,21))
    return im

class App:
    def __init__(self,root):
        self.root=root;self.server=None;self.receiver=None;self.listener=None;self.running=False
        self.events=queue.Queue(maxsize=256);self.transfers={};self.closing=False
        root.title("PONTE Arquivos | Receptor Windows");root.geometry("810x680");root.minsize(730,620);root.configure(bg=BG)
        self.ico=icon(root)
        if getattr(sys,"frozen",False) and os.name=="nt":root.iconbitmap(default=sys.executable)
        else:root.iconphoto(True,self.ico)
        style=ttk.Style(root);style.theme_use("clam")
        style.configure("TFrame",background=BG);style.configure("TLabel",background=BG,foreground=FG,font=("Segoe UI",10))
        style.configure("Title.TLabel",font=("Segoe UI",22,"bold"),foreground=CYAN)
        style.configure("Muted.TLabel",foreground="#a6b9c5");style.configure("TButton",padding=8)
        style.configure("Treeview",rowheight=28,background=PANEL,foreground=FG,fieldbackground=PANEL)
        self.ip=tk.StringVar(value="127.0.0.1");self.port=tk.StringVar(value="8443");self.limit=tk.StringVar(value="4")
        self.folder=tk.StringVar(value="");self.status=tk.StringVar(value="Parado • nenhuma porta aberta");self.code=tk.StringVar(value="—")
        self.fingerprint=tk.StringVar(value="—");self.address=tk.StringVar(value="—");self.pair_status=tk.StringVar(value="Aguardando início")
        frame=ttk.Frame(root,padding=18);frame.pack(fill="both",expand=True)
        ttk.Label(frame,text="PONTE  ARQUIVOS",style="Title.TLabel").pack(anchor="w")
        ttk.Label(frame,text="Copie ou mova arquivos selecionados no Android para este PC. Somente rede local HTTPS.",style="Muted.TLabel",wraplength=720).pack(anchor="w",pady=(0,14))
        form=ttk.Frame(frame);form.pack(fill="x")
        ttk.Label(form,text="Pasta destino (E:, existente)").grid(row=0,column=0,sticky="w")
        self.path_entry=ttk.Entry(form,textvariable=self.folder,width=50,state="readonly");self.path_entry.grid(row=1,column=0,columnspan=3,sticky="ew",padx=(0,8))
        self.browse=ttk.Button(form,text="Escolher pasta…",command=self.choose);self.browse.grid(row=1,column=3,sticky="ew")
        ttk.Label(form,text="IPv4 deste PC").grid(row=2,column=0,sticky="w",pady=(12,0));ttk.Label(form,text="Porta").grid(row=2,column=1,sticky="w",pady=(12,0));ttk.Label(form,text="Limite por arquivo (GiB)").grid(row=2,column=2,sticky="w",pady=(12,0))
        self.ip_select=ttk.Combobox(form,textvariable=self.ip,values=local_addresses(),width=18);self.ip_select.grid(row=3,column=0,sticky="ew",padx=(0,8))
        self.port_entry=ttk.Entry(form,textvariable=self.port,width=9);self.port_entry.grid(row=3,column=1,sticky="ew",padx=(0,8))
        self.limit_entry=ttk.Entry(form,textvariable=self.limit,width=12);self.limit_entry.grid(row=3,column=2,sticky="ew",padx=(0,8))
        self.start_button=ttk.Button(form,text="Iniciar receptor",command=self.toggle);self.start_button.grid(row=3,column=3,sticky="ew")
        form.columnconfigure(0,weight=2);form.columnconfigure(1,weight=1);form.columnconfigure(2,weight=1)
        ttk.Label(frame,textvariable=self.status,style="Muted.TLabel").pack(anchor="w",pady=(12,3))
        pair=ttk.Frame(frame);pair.pack(fill="x",pady=(3,10));pair.columnconfigure(1,weight=1)
        for row,label,var in ((0,"Endereço HTTPS",self.address),(1,"Fingerprint SHA-256",self.fingerprint),(2,"Código único (5 min)",self.code)):
            ttk.Label(pair,text=label).grid(row=row,column=0,sticky="w",pady=3,padx=(0,10))
            ttk.Entry(pair,textvariable=var,state="readonly").grid(row=row,column=1,sticky="ew")
            ttk.Button(pair,text="Copiar",command=lambda v=var:self.copy(v.get())).grid(row=row,column=2,padx=(6,0))
        tools=ttk.Frame(frame);tools.pack(fill="x")
        self.new_button=ttk.Button(tools,text="Gerar novo código",command=self.regenerate,state="disabled");self.new_button.pack(side="left")
        self.disconnect_button=ttk.Button(tools,text="Desvincular celular",command=self.disconnect,state="disabled");self.disconnect_button.pack(side="left",padx=8)
        ttk.Label(tools,textvariable=self.pair_status,style="Muted.TLabel").pack(side="right")
        ttk.Label(frame,text="Transferências desta sessão",font=("Segoe UI",12,"bold")).pack(anchor="w",pady=(16,4))
        self.table=ttk.Treeview(frame,columns=("name","status","bytes"),show="headings",height=5)
        self.table.heading("name",text="Arquivo");self.table.heading("status",text="Estado");self.table.heading("bytes",text="Progresso")
        self.table.column("name",width=310);self.table.column("status",width=130);self.table.column("bytes",width=200);self.table.pack(fill="both",expand=True)
        ttk.Label(frame,text="Recibos locais em .ponte-receipts permitem retomar após reinício. O celular só remove o original após validar o recibo criptográfico. Se ocorrer falha, o original permanece no celular. Nenhum arquivo é sobrescrito.",style="Muted.TLabel",wraplength=730).pack(anchor="w",pady=(8,0))
        ttk.Label(frame,text="Confirme a impressão digital no celular. Não use encaminhamento de portas nem exponha este receptor à internet.",style="Muted.TLabel",wraplength=730).pack(anchor="w",pady=(4,0))
        root.protocol("WM_DELETE_WINDOW",self.close);root.after(150,self.tick)
    def choose(self):
        initial="E:\\" if Path("E:\\").is_dir() else None
        path=filedialog.askdirectory(initialdir=initial,mustexist=True,title="Pasta de destino no E:")
        if path:
            if os.name=="nt" and Path(path).drive.upper()!="E:":messagebox.showerror("Destino","Escolha uma pasta existente no E:.");return
            self.folder.set(path)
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
            path=Path(self.folder.get())
            if not self.folder.get() or not path.is_dir() or (os.name=="nt" and path.drive.upper()!="E:"):raise ValueError("Escolha a pasta existente no E:.")
            ip=valid_bind(self.ip.get());port=int(self.port.get());limit=int(self.limit.get())
            if not 1024<=port<=65535 or not 1<=limit<=64:raise ValueError("Porta 1024–65535, limite 1–64 GiB.")
        except ValueError as e:messagebox.showerror("Configuração",str(e));return
        if ip=="127.0.0.1":messagebox.showinfo("Loopback","Este IP só funciona neste PC; para o celular, selecione o IPv4 privado do PC.")
        self.start_button.configure(state="disabled");self.status.set("Iniciando TLS local…")
        def start():
            try:self.events.put(("started",serve(ip,port,path,limit*1024**3,self.progress)))
            except Exception as e:self.events.put(("error",str(e)))
        threading.Thread(target=start,daemon=True).start()
    def regenerate(self):
        if self.receiver:self.code.set(self.receiver.new_code())
    def disconnect(self):
        if self.receiver:self.receiver.disconnect();self.code.set("—")
    def stop(self):
        if not self.server:return
        self.server.close_receiver();self.server=None;self.receiver=None;self.running=False
        self.status.set("Parado • nenhuma porta aberta");self.address.set("—");self.fingerprint.set("—");self.code.set("—");self.pair_status.set("Aguardando início")
        self.start_button.configure(text="Iniciar receptor",state="normal")
        for w in (self.browse,self.ip_select,self.port_entry,self.limit_entry):w.configure(state="normal")
        self.new_button.configure(state="disabled");self.disconnect_button.configure(state="disabled")
    def tick(self):
        while True:
            try:kind,value=self.events.get_nowait()
            except queue.Empty:break
            if kind=="started":
                self.server,self.receiver,fp,self.listener=value
                if self.closing:self.server.close_receiver();return
                self.running=True;ip,port=self.server.server_address;self.address.set(f"https://{ip}:{port}");self.fingerprint.set(fp)
                self.status.set("Receptor ativo • HTTPS local • pasta selecionada");self.regenerate()
                self.start_button.configure(text="Parar receptor",state="normal")
                for w in (self.browse,self.ip_select,self.port_entry,self.limit_entry):w.configure(state="disabled")
                self.new_button.configure(state="normal");self.disconnect_button.configure(state="normal")
            elif kind=="error":
                self.status.set("Falha ao iniciar • nenhuma porta aberta");self.start_button.configure(state="normal");messagebox.showerror("PONTE",value)
            elif kind=="transfer":
                state,i,name,n,total=value;status={"start":"Recebendo","progress":"Recebendo","done":"Confirmado","failed":"Falhou"}[state]
                text=f"{n:,} / {total:,} bytes" if state!="failed" else "Original preservado"
                if self.table.exists(i):self.table.item(i,values=(name,status,text))
                else:self.table.insert("","end",iid=i,values=(name,status,text))
        if self.receiver:
            with self.receiver.lock:
                ttl=max(0,int(self.receiver.code_expires-self.receiver.clock()))
                if self.receiver.code and ttl:self.pair_status.set(f"Código válido: {ttl}s")
                elif self.receiver.token_hash and self.receiver.clock()<self.receiver.expires:self.code.set("—");self.pair_status.set("Celular pareado")
                else:self.code.set("—");self.pair_status.set("Gere um código")
        if not self.closing:self.root.after(150,self.tick)
    def close(self):
        self.closing=True
        if self.server:self.stop()
        self.root.destroy()

def main():
    import argparse,json
    parser=argparse.ArgumentParser();parser.add_argument("--smoke-test",type=Path);args=parser.parse_args()
    root=tk.Tk()
    if args.smoke_test:
        root.withdraw();app=App(root);root.update_idletasks()
        assert app.server is None and not app.running and app.status.get().startswith("Parado") and app.folder.get()==""
        result={"schema":"ponte.gui.smoke.v1","tk":str(tk.TkVersion),"title":root.title(),"default_no_listener":True,"explicit_destination":True,"controls":["IP","port","fingerprint","pairing code","destination","progress"],"rows":len(app.table.get_children())}
        args.smoke_test.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8");app.close();return
    App(root);root.mainloop()
if __name__=="__main__":main()
