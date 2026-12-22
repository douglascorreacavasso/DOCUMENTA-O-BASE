"""Interface Windows local do PERSUAS, sem rede ou serviço externo."""
import json
from pathlib import Path
import tkinter as tk
import webbrowser
from tkinter import ttk,filedialog,messagebox
from persuas import abrir_json, verificar_html, verificar_texto, REGRAS, ROOT

MARINHO="#101a2c"; VIOLETA="#783fa1"; PESSOA="#192641"; NEVE="#edf1f8"; TEXTO="#273653"
NOMES=("Painel","Cadastro agregado","Comparação A/B","Revisão HTML",
       "Grafo de evidências","Calibração","Exportar e desfazer")


def construir(store):
    win=tk.Tk();win.title("PERSUAS • Qualidade Editorial V0.1");win.geometry("1040x730")
    win.minsize(820,560);win.configure(bg=MARINHO)
    icone=ROOT/"web"/"persuas.ico"
    if icone.is_file():
        try: win.iconbitmap(default=str(icone))
        except tk.TclError: pass
    s=ttk.Style(win);s.theme_use("clam")
    s.configure("TFrame",background=NEVE)
    s.configure("TNotebook",background=MARINHO,borderwidth=0)
    s.configure("TNotebook.Tab",padding=(11,10),foreground=TEXTO,background="#d7e0ee")
    s.map("TNotebook.Tab",background=[("selected","#f5e8ff")],foreground=[("selected",VIOLETA)])
    s.configure("TLabel",background=NEVE,foreground=TEXTO,font=("Segoe UI",10))
    s.configure("Title.TLabel",font=("Segoe UI",19,"bold"))
    s.configure("TButton",padding=8,font=("Segoe UI",10,"bold"))
    s.configure("TCombobox",padding=6)
    s.configure("Treeview",font=("Segoe UI",10),rowheight=28)
    s.configure("Treeview.Heading",font=("Segoe UI",10,"bold"))
    br=tk.Frame(win,bg=MARINHO,padx=24,pady=15);br.pack(fill="x")
    tk.Label(br,text="P E R S U A S",fg="#fff",bg=MARINHO,font=("Segoe UI",22,"bold")).pack(anchor="w")
    tk.Label(br,text="Bancada de Qualidade Editorial   /   V0.1 laboratório local",
             fg="#cbb4f0",bg=MARINHO,font=("Segoe UI",11)).pack(anchor="w")
    book=ttk.Notebook(win);book.pack(fill="both",expand=True,padx=16,pady=(0,16))
    tabs={name:ttk.Frame(book,padding=18) for name in NOMES}
    for k,v in tabs.items():book.add(v,text=k)

    footer=tk.StringVar(value="PRONTO   •   Dados permanecem neste computador.")
    tk.Label(win,textvariable=footer,bg=PESSOA,fg="#e9e2fb",anchor="w",padx=14,pady=7).pack(fill="x",side="bottom")

    def title(where,note):
        x=tabs[where];ttk.Label(x,text=where,style="Title.TLabel").pack(anchor="w")
        ttk.Label(x,text=note,wraplength=880).pack(anchor="w",pady=(3,10))
        return x

    def field(x):
        t=tk.Text(x,bg="white",fg=TEXTO,relief="flat",borderwidth=0,font=("Consolas",10),padx=12,pady=9)
        t.pack(fill="both",expand=True,pady=(10,1));t.configure(state="disabled");return t

    def show(t,v):
        t.configure(state="normal");t.delete("1.0","end")
        t.insert("end",v if isinstance(v,str) else json.dumps(v,ensure_ascii=False,indent=2));t.configure(state="disabled")

    def seguro(fn):
        def action():
            try:
                r=fn()
                if r is not None: footer.set("OK   •   " + str(r))
            except Exception as e:
                footer.set("REVISAR   •   "+str(e));messagebox.showerror("PERSUAS",str(e),parent=win)
        return action

    x=title("Painel","Laboratório de qualidade editorial. Compara verificações técnicas agregadas; revisão humana sempre necessária.")
    resumo=tk.StringVar()
    ttk.Label(x,textvariable=resumo,font=("Segoe UI",13,"bold")).pack(anchor="w",pady=5)
    grid=ttk.Treeview(x,columns=("ativa","fonte","particao","medidas"),show="tree headings",height=10)
    grid.heading("#0",text="Lote");grid.column("#0",width=210)
    for col, val in zip(("ativa","fonte","particao","medidas"),("Estado","Origem","Partição","Medidas")):
        grid.heading(col,text=val);grid.column(col,width=150)
    grid.pack(fill="both",expand=True,pady=7)
    ttk.Label(x,text="Sem rede, segmentação, análise de pessoas, publicação ou otimização de conversão.").pack(anchor="w")
    ttk.Button(x,text="Abrir ajuda local",command=seguro(lambda: webbrowser.open((ROOT/"web"/"index.html").as_uri()))).pack(anchor="w",pady=4)

    y=title("Cadastro agregado","Importa só o schema qualidade_editorial/1 com contagens técnicas e identificador opaco; sem registros individuais.")
    def importar():
        p=filedialog.askopenfilename(parent=win,filetypes=[("JSON técnico","*.json")])
        if p:
            r=store.importar(abrir_json(p)); atualizar(); return r
    ttk.Button(y,text="Importar JSON agregado",command=seguro(importar)).pack(anchor="w")
    def demo():
        xs=abrir_json(ROOT/"fixtures"/"lotes-sinteticos.json")
        for lot in xs:store.importar(lot)
        atualizar();return "Experiências sintéticas carregadas."
    ttk.Button(y,text="Carregar 8 lotes sintéticos",command=seguro(demo)).pack(anchor="w",pady=9)
    spec=field(y);show(spec,{"schema":"qualidade_editorial/1","lote":"exemplo-01","fonte":"sintetico","particao":"reserva",
                  "medidas":[{"metrica":"referencias_validas","variante":"A","verificados":12,"conformes":9}]})

    a=title("Comparação A/B","Compare conformidade editorial. Somente lotes com A e B na mesma métrica; não é teste de resposta de pessoas.")
    met=tk.StringVar(value="referencias_validas")
    ttk.Combobox(a,values=sorted(REGRAS),textvariable=met,state="readonly",width=32).pack(anchor="w")
    def comparar():
        show(arem,store.resumo_ab(met.get()));return "Comparação técnica atualizada."
    ttk.Button(a,text="Comparar A e B",command=seguro(comparar)).pack(anchor="w",pady=6)
    arem=field(a)

    h=title("Revisão HTML","Verifica arquivo local sem abrir página, executar scripts ou carregar recursos da rede.")
    def check():
        p=filedialog.askopenfilename(parent=win,filetypes=[("HTML","*.html *.htm")])
        if p: show(hrem,verificar_html(p));return "Verificações estáticas prontas para revisão."
    def check_text():
        p=filedialog.askopenfilename(parent=win,filetypes=[("Texto local","*.txt *.md")])
        if p: show(hrem,verificar_texto(p));return "Contagens estruturais prontas para revisão."
    bar=ttk.Frame(h);bar.pack(anchor="w")
    ttk.Button(bar,text="Inspecionar HTML local",command=seguro(check)).pack(side="left",padx=(0,8))
    ttk.Button(bar,text="Inspecionar texto local",command=seguro(check_text)).pack(side="left")
    hrem=field(h)

    g=title("Grafo de evidências","Arestas auditáveis entre lote e verificação; o grafo é prova de registro, não de qualidade.")
    grem=field(g)
    c=title("Calibração","Taxas aprendidas por métrica técnica; lotes de treino e reserva separados, com abstenção se faltar suporte.")
    linha_revisao=ttk.Frame(c);linha_revisao.pack(anchor="w")
    ref_revisao=tk.StringVar()
    ttk.Label(linha_revisao,text="Lote: ").pack(side="left")
    ttk.Entry(linha_revisao,textvariable=ref_revisao,width=21).pack(side="left",padx=(0,8))
    def revisar(on):
        r=store.revisar(ref_revisao.get().strip(),on);atualizar();return r
    ttk.Button(linha_revisao,text="Confirmar medição",command=seguro(lambda:revisar(True))).pack(side="left",padx=(0,8))
    ttk.Button(linha_revisao,text="Marcar para revisão",command=seguro(lambda:revisar(False))).pack(side="left")
    crem=field(c)
    e=title("Exportar e desfazer","Arquivar é reversível. A exportação só contém contagens técnicas, IDs opacos e log desta bancada.")
    lote=tk.StringVar()
    ttk.Entry(e,textvariable=lote,width=28).pack(anchor="w")
    def toggle(on):
        store.alternar(lote.get().strip(),on);atualizar();return "Lote restaurado." if on else "Lote arquivado."
    row=ttk.Frame(e);row.pack(anchor="w",pady=8)
    for label,on in (("Arquivar lote",False),("Restaurar lote",True)):
        ttk.Button(row,text=label,command=seguro(lambda on=on:toggle(on))).pack(side="left",padx=(0,6))
    def export():
        p=filedialog.asksaveasfilename(parent=win,defaultextension=".json",filetypes=[("JSON","*.json")])
        if p: store.exportar(p);return "Relatório exportado para arquivo novo."
    def backup():
        p=filedialog.asksaveasfilename(parent=win,defaultextension=".sqlite",filetypes=[("SQLite","*.sqlite")])
        if p: store.backup(p);return "Backup SQLite concluído."
    ttk.Button(row,text="Exportar JSON",command=seguro(export)).pack(side="left",padx=(0,6))
    ttk.Button(row,text="Backup SQLite",command=seguro(backup)).pack(side="left")
    erem=field(e)

    def atualizar():
        at=store.rows(); todos=store.rows(ativo=False); ativos={l["lote"] for l in at}
        resumo.set(f"{len(at)} lotes ativos   |   {len(todos)-len(at)} arquivados   |   {len(store.graph()['arestas'])} evidências")
        grid.delete(*grid.get_children())
        for l in todos:
            grid.insert("", "end",text=l["lote"],
                        values=("Ativo" if l["lote"] in ativos else "Arquivado",l["fonte"],l["particao"],len(l["medidas"])))
        show(arem,store.resumo_ab(met.get()));show(grem,store.graph());show(crem,store.calibrar());show(erem,store.eventos())
    atualizar()
    return win,book,atualizar


def run(store):
    win,_,_=construir(store)
    win.mainloop()

