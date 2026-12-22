"""Interface de pesquisa complementar à bancada editorial V0.1."""
import json
from pathlib import Path
import tkinter as tk
from tkinter import ttk,filedialog,messagebox
from hashlib import sha256
from desktop import construir
from persuas import ROOT,abrir_json
from persuas_v02 import consistencia,FERRAMENTAS

MESAS=("Pré-registro","Consistência","Cenário sintético","Qualidade comparada",
       "Variância e deriva","Histórico e versões","Integrações e provas","Neural")


def pesquisa(root,store):
    win=tk.Toplevel(root)
    win.title("PERSUAS V0.2 • Pesquisa e auditoria técnica")
    win.geometry("1160x750")
    win.minsize(1020,580)
    icon=ROOT/"web"/"persuas.ico"
    if icon.is_file():
        try:win.iconbitmap(default=str(icon))
        except tk.TclError:pass
    head=tk.Frame(win,bg="#101a2c",padx=19,pady=13)
    head.pack(fill="x")
    tk.Label(head,text="P E R S U A S   /   L A B  V 0 . 2",fg="#fff",bg="#101a2c",
             font=("Segoe UI",18,"bold")).pack(anchor="w")
    tk.Label(head,text="Pré-registro, verificações técnicas e revisão humana   •   local e agregada",
             fg="#d3c5ef",bg="#101a2c",font=("Segoe UI",11)).pack(anchor="w")
    book=ttk.Notebook(win)
    book.pack(fill="both",expand=True,padx=12,pady=10)
    tabs={nome:ttk.Frame(book,padding=16) for nome in MESAS}
    for nome,fr in tabs.items():book.add(fr,text=nome)
    footer=tk.StringVar(value="Pronto; nenhuma rotina publica resultados.")
    tk.Label(win,textvariable=footer,anchor="w",fg="#fff",bg="#192641",padx=10,pady=9).pack(fill="x",side="bottom")

    def seguro(fn):
        def f():
            try:
                msg=fn()
                if msg:footer.set(str(msg))
            except Exception as e:
                footer.set("Revisar: "+str(e))
                messagebox.showerror("PERSUAS V0.2",str(e),parent=win)
        return f

    def montar(nome,nota):
        fr=tabs[nome]
        ttk.Label(fr,text=nome,style="Title.TLabel").pack(anchor="w")
        ttk.Label(fr,text=nota,wraplength=1010).pack(anchor="w",pady=(3,10))
        bar=ttk.Frame(fr);bar.pack(anchor="w")
        return fr,bar

    def painel(fr):
        t=tk.Text(fr,bg="#fff",fg="#273653",relief="flat",font=("Consolas",10),padx=11,pady=9,wrap="word")
        t.pack(fill="both",expand=True,pady=(10,0))
        t.configure(state="disabled");return t

    def show(t,val):
        t.configure(state="normal");t.delete("1.0","end")
        t.insert("1.0",val if isinstance(val,str) else json.dumps(val,ensure_ascii=False,indent=2))
        t.configure(state="disabled")

    def escolher(filtros,title="Selecione arquivo local"):
        p=filedialog.askopenfilename(parent=win,filetypes=filtros,title=title)
        return Path(p) if p else None

    def json_escolhido():
        p=escolher([("JSON agregado","*.json")])
        return abrir_json(p) if p else None

    def botao(fr,txt,fn):
        ttk.Button(fr,text=txt,command=seguro(fn)).pack(side="left",padx=(0,6))

    fr,b=montar("Pré-registro","Versione o plano, declare unidade e efeito mínimo e sele a versão antes de ver os resultados. Selo local, não comprova pre-registro externo.")
    idp=tk.StringVar();ttk.Entry(b,textvariable=idp,width=21).pack(side="left",padx=(0,8))
    def plano(exemplo=False):
        d=abrir_json(ROOT/"fixtures-v02"/"plano.json") if exemplo else json_escolhido()
        if d is not None:
            ver=store.registrar_plano(d);idp.set(d["plano"])
            show(planop,{"plano":d,"versao":ver})
            historico();return "Plano registrado."
    def selo():
        n=store.selar(idp.get().strip());historico()
        return f"Versão {n} selada."
    botao(b,"Importar plano",plano);botao(b,"Carregar plano sintético",lambda:plano(True));botao(b,"Selar versão",selo)
    planop=painel(fr)

    fr,b=montar("Consistência","Unidades, dados faltantes, contagens incoerentes e deduplicação. A auditoria não modifica nem imputa os dados.")
    def comparar_tabela(exemplo=False):
        d=abrir_json(ROOT/"fixtures-v02"/"consistencia.json") if exemplo else json_escolhido()
        if d is not None:show(consp,consistencia(d));return "Auditoria de consistência concluída."
    botao(b,"Auditar tabela local",comparar_tabela);botao(b,"Auditar fixture sintética",lambda:comparar_tabela(True))
    consp=painel(fr)

    fr,b=montar("Cenário sintético","Análise estratificada com incerteza e placebo em cenário declarado sintético, sem extrapolar a dados reais.")
    def analisar(exp=True,exemplo=False):
        from estatistica_v02 import avaliar_experimento,avaliar_deriva
        nome="estratos.json" if exp else "deriva.json"
        d=abrir_json(ROOT/"fixtures-v02"/nome) if exemplo else json_escolhido()
        if d is not None:
            resultado=(avaliar_experimento if exp else avaliar_deriva)(d)
            if not exp:
                resultado["variancia_binaria_por_periodo"]=[
                    {"periodo":t["periodo"],"variancia_amostral":(t["ok"]/t["n"])*(1-t["ok"]/t["n"])*t["n"]/(t["n"]-1)}
                    for t in d["periodos"] if t["n"]>1]
            show(expp if exp else drip,resultado)
            return "Análise experimental concluída; consulte as ressalvas."
    botao(b,"Analisar cenário agregado",analisar);botao(b,"Simular fixture",lambda:analisar(True,True))
    expp=painel(fr)

    fr,b=montar("Qualidade comparada","Compare documentos locais por regras estáticas de acessibilidade/estrutura e fidelidade objetiva; sem abrir, carregar rede ou executar a página.")
    def qualidade(exemplo=False):
        from qualidade_v02 import comparar_documentos
        if exemplo:
            a=ROOT/"fixtures-v02"/"documento-a.html";b=ROOT/"fixtures-v02"/"documento-b.html"
        else:
            fmt=[("Documento local","*.html *.htm *.txt *.md")]
            a=escolher(fmt,"Referência técnica"); b=escolher(fmt,"Versão comparada") if a else None
        if a and b:
            resultado=comparar_documentos(a,b)
            qualidade_estado.set(f"Referência: {len(resultado['a'].get('achados',[]))} achados   |   Versão comparada: {len(resultado['b'].get('achados',[]))} achados")
            show(qualp,resultado);return "Comparação local para revisão humana."
    botao(b,"Comparar dois documentos",qualidade);botao(b,"Comparar fixture",lambda:qualidade(True))
    qualidade_estado=tk.StringVar(value="Nenhum par comparado.")
    ttk.Label(fr,textvariable=qualidade_estado,font=("Segoe UI",11,"bold")).pack(anchor="w",pady=(7,0))
    qualp=painel(fr)

    fr,b=montar("Variância e deriva","Taxas por período, incerteza e confronto com referência declarada. Alerta não comprova causa ou drift real.")
    botao(b,"Auditar períodos",lambda:analisar(False))
    botao(b,"Testar deriva sintética",lambda:analisar(False,True))
    drip=painel(fr)

    fr,b=montar("Histórico e versões","Versões do plano local, data UTC, SHA-256 e estado selado. O histórico anterior permanece na base copiada.")
    def historico():
        show(histp,{"planos":store.historico(),"eventos":store.eventos()})
        return "Histórico atualizado."
    botao(b,"Atualizar histórico",historico)
    histp=painel(fr)

    fr,b=montar("Integrações e provas","Registro local de evidências e limites. Para testes externos use os runners verificados; esta mesa não executa scripts importados.")
    nome=tk.StringVar(value="CIS");idv=tk.StringVar()
    ttk.Combobox(b,textvariable=nome,values=sorted(FERRAMENTAS),width=11,state="readonly").pack(side="left",padx=(0,5))
    ttk.Entry(b,textvariable=idv,width=22).pack(side="left",padx=(0,5))
    def atualizar_evid():
        show(evip,{"marcadores_locais":store.evidencias(),
                   "limite":"Status declarado; hash do arquivo não valida a execução. Não guarda caminho nem conteúdo."})
        return "Evidências atualizadas."
    def vincular():
        p=escolher([("Evidência técnica","*.log *.json")])
        if p:
            if p.suffix.lower() not in (".log",".json") or p.stat().st_size>300_000:raise ValueError("Log deve ter até 300 kB.")
            r=store.registrar_prova(idv.get().strip(),nome.get(),"nao_verificada",sha256(p.read_bytes()).hexdigest())
            atualizar_evid();return r
    botao(b,"Vincular hash do log",vincular);botao(b,"Atualizar evidências",atualizar_evid)
    evip=painel(fr)

    fr,b=montar("Neural","Classificação técnica em sombra. Sem decisão automática, dados de pessoas ou inferência de conversão. Fallback de verificações técnicas.")
    def recurso_neural():
        from neural_v02 import NeuralStore
        dep=store.p.parent/(store.p.stem+"-ml")
        dep.mkdir(parents=True,exist_ok=True)
        return NeuralStore(dep/"neural-v02.sqlite")
    def neu_status():
        show(neup,recurso_neural().status());return "Estado neural atualizado."
    def neu_feedback():
        d=json_escolhido()
        if d is not None:
            r=recurso_neural();r.adicionar(d);show(neup,r.status());return "Feedback técnico confirmado registrado."
    def neu_ajustar():
        r=recurso_neural();show(neup,r.ajustar());return "Treino experimental; não ativa classificação."
    def neu_prever():
        d=json_escolhido()
        if d is not None:
            show(neup,recurso_neural().prever(d));return "Triagem em sombra atualizada."
    def neu_reverter():
        if messagebox.askyesno("PERSUAS","Reverter a versão experimental? As evidências permanecem.",parent=win):
            r=recurso_neural();r.rollback();show(neup,r.status());return "Checkpoint revertido."
    botao(b,"Estado neural",neu_status);botao(b,"Adicionar revisão técnica",neu_feedback)
    botao(b,"Treinar em sombra",neu_ajustar);botao(b,"Triar JSON",neu_prever);botao(b,"Reverter pesos",neu_reverter)
    neup=painel(fr)
    historico();atualizar_evid()
    return win,book


def inicializar(store):
    root,book,refresh=construir(store)
    root.title("PERSUAS V0.2 • Qualidade editorial")
    child=None
    def abrir():
        nonlocal child
        if child is not None and child.winfo_exists():
            child.lift();return
        child,_=pesquisa(root,store)
    # Acrescenta launcher, sem alterar as sete mesas V0.1.
    frame=tk.Frame(root,bg="#101a2c",padx=14,pady=2)
    frame.pack(fill="x",before=book)
    ttk.Button(frame,text="Abrir bancadas técnicas V0.2",command=abrir).pack(side="left")
    return root,book,refresh


def run(store):
    root,_,_=inicializar(store)
    root.mainloop()

