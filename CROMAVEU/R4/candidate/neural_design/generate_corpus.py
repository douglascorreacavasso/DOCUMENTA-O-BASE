"""CROMAVEU design intent corpus - deterministic synthetic generation, no external material."""
from __future__ import annotations
import csv, json, hashlib, random, itertools, unicodedata, collections, sys, re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
VERSION='cromaveu-design-intent-v1'
SEED=24122026
COUNTS={'train':80000,'validation':10000,'test':10000}
INTENTS=['redesign','adjust','compare','annotate','diagnose','learn','abstain']
LABELS=['preserve_palette','preserve_identity','preserve_layout','contrast','hierarchy','objective_ux','dark','glass','illustrated','anime','cyberpunk','futuristic','professional','minimal','contradiction','abstain']
DOMAINS={
 'train':['painel de vendas','editor de contratos','agendador de consultas','painel financeiro','portal acadêmico','central de chamados','loja de livros','painel de inventário','gerenciador de conteúdo','sistema de estoque','aplicativo de receitas','editor de jogos','construtor de páginas','agenda corporativa','player de mídia','galeria de portfólio','simulador de mercado','painel de indicadores','tela de aulas','mesa de automação','menu de configurações','painel de campanhas','cadastro de fornecedores','gerenciador de projetos'],
 'validation':['biblioteca de álbuns','editor de diagramas','mesa de renderização','portal de condomínio','aplicativo de trilhas','dashboard de energia','acervo de documentos','sistema de reservas'],
 'test':['painel de logística hospitalar','estúdio de origami','central de rastreio','laboratório de materiais','catálogo de exposições','editor de mapas','painel de cultivo','central de bilhetes']}
SURFACES=['cabeçalho','menu lateral','bancada central','cartão de resumo','painel de propriedades','barra inferior','canvas','galeria','seletor de projetos','tela inicial','área de comparação','painel de resultados','página de detalhes','área de comandos','biblioteca','modal de edição','navegação','tabela','fluxograma','artboard']
DEVICES=['desktop','tablet','mobile','janela de 1024 px','janela de 1280 px','tela de 900 px','monitor grande','janela compacta']
PROBLEMS=['a composição está apertada','os controles ficam difíceis de achar','há informação demais de uma vez','os elementos parecem desconexos','o foco da mesa não está claro','o menu toma espaço demais','alguns rótulos ficam truncados','o espelho da tela está pequeno','a navegação não transmite a função','há espaço ocioso no centro','as ferramentas ficam disputando atenção','os cartões têm pouca separação','os botões parecem decorativos','o texto não tem uma ordem clara','a área útil fica escondida']
TONE={
 'train':['Por favor,','Olha só:','Preciso que você','Pode','Quero que o Cromavéu','Vamos','Nessa rodada,','Me ajuda a','Faça assim:','Ajusta aí,'],
 'validation':['Minha solicitação agora é','Na revisão,','Pode seguir com','Dá para','Para a próxima versão,','Gostaria de','Trabalhe para','A ideia é'],
 'test':['Ó, seguinte:','Não inventa outra tela;','O ponto aqui é','Eu faria assim:','A demanda é','Nesta intervenção,','Consegue','O pedido específico é','Repara:']}
ACTION={
 'redesign':{'train':['redesenhar a composição','gerar variações de design','refazer o visual sem inventar funções','propor alternativas estéticas'],'validation':['reformular a aparência','criar novas versões da interface','buscar outra direção visual'],'test':['reimaginar o visual','produzir propostas diferentes de interface','dar outra composição à tela','experimentar novos arranjos estéticos']},
 'adjust':{'train':['ajustar a tela existente','corrigir apenas o visual','retocar a interface atual','melhorar o desenho que já existe'],'validation':['aperfeiçoar a tela em uso','fazer um ajuste localizado','refinar o que já está feito'],'test':['dar um trato na interface atual','corrigir o acabamento sem refazer tudo','polir a tela original','fazer uma intervenção pontual']},
 'compare':{'train':['comparar o original com a proposta','mostrar as telas lado a lado','colocar duas versões para comparar','avaliar antes e depois'],'validation':['exibir as duas versões simultaneamente','fazer uma comparação visual','examinar referência e candidata juntas'],'test':['pôr as duas telas em paralelo','confrontar a versão atual com a alternativa','dar visão conjunta de base e sugestão','julgar a diferença entre duas versões']},
 'annotate':{'train':['marcar pontos da proposta para corrigir','registrar minhas anotações na tela','salvar meu feedback visual','anotar os defeitos que indiquei'],'validation':['guardar as marcas que fiz','registrar observações na interface','associar as notas à proposta'],'test':['anotar onde não gostei','prender os comentários aos pontos da tela','guardar as indicações de correção','assinalar regiões problemáticas']},
 'diagnose':{'train':['diagnosticar os defeitos de usabilidade','verificar a acessibilidade','auditar o design','apontar os problemas antes de gerar'],'validation':['investigar o que não funciona na interface','levantar falhas visuais','checar a ergonomia antes da próxima versão'],'test':['descobrir o que atrapalha o uso','localizar falhas de interação','fazer uma revisão crítica','examinar se a tela atende ao propósito']},
 'learn':{'train':['registrar a regra de design para futuras telas','aprender com minhas escolhas','guardar esta evidência no grafo','associar o feedback à regra'],'validation':['incorporar a preferência ao histórico','registrar a regra para reutilização','conservar essa experiência para próximas revisões'],'test':['guardar a restrição como conhecimento','memorizar a preferência com a evidência','acrescentar o aprendizado da revisão','registrar a lição para outros projetos']},
 'abstain':{'train':['não gerar ainda; peça esclarecimento','pausar e perguntar antes de alterar','não decidir sem confirmar'],'validation':['aguardar uma definição antes de executar','pedir confirmação antes de criar a proposta'],'test':['pare até que a instrução fique clara','não execute a mudança enquanto eu não resolver a dúvida','confirme a intenção em vez de adivinhar']}}
PH={
 'preserve_palette':[['mantenha a paleta de cores','preserve as cores originais','não mude as cores','conserve os tons atuais'],['manter paleta de cores','paleta original deve permanecer','não troque o esquema cromático'],['continua com a combinação cromática','mantém a palheta que já está aí','usa exatamente os mesmos tons','não escolha cores novas']],
 'preserve_identity':[['preserve o nome e o ícone','mantenha a identidade da marca','não altere o logotipo','mantenha nome e logo'],['ícone e nome ficam intactos','conserve a identidade visual da marca','o logo não pode ser trocado'],['o nome do programa e seu símbolo não mudam','deixa a marca do jeito que está','nada de renomear nem substituir o emblema','fixa o logotipo e a assinatura visual']],
 'preserve_layout':[['mantenha a estrutura atual','preserve o layout e os controles','não desmonte a estrutura','mantenha a posição dos componentes'],['conserve a organização da tela','sem deslocar os componentes essenciais','preserve a estrutura funcional'],['não recomponha os painéis do zero','deixa o arranjo e o fluxo existentes','o enquadramento funcional deve permanecer','não mexa no esqueleto da interface']],
 'contrast':[['melhore o contraste do texto','garanta contraste acessível','aumente a legibilidade','evite texto apagado'],['texto e fundo devem ser legíveis','verifique contraste e leitura','contraste adequado para leitura'],['preciso distinguir letras e fundo com facilidade','os elementos não podem sumir por falta de contraste','reforça a leitura de textos sobre superfícies','evita conteúdo visualmente indistinguível']],
 'hierarchy':[['organize a hierarquia das informações','destaque a ação principal','deixe claro o que é primário e secundário','priorize a informação importante'],['reordene a relevância visual','separe as ações por prioridade','dê destaque ao controle principal'],['faz o olhar ir primeiro ao que importa','organiza os níveis visuais','o comando central precisa chamar mais atenção','diferencie título, conteúdo e ação']],
 'objective_ux':[['a tela deve seguir seu objetivo','organize as ferramentas pelo fluxo de uso','priorize a área de trabalho','torne os controles frequentes acessíveis'],['a bancada central deve dominar','alinhamento do fluxo à tarefa principal','deixe as ferramentas de uso frequente próximas'],['o que eu venho fazer aqui precisa ser fácil','organiza tudo a partir da finalidade da mesa','o canvas tem prioridade sobre os acessórios','aproxima os comandos usados no trabalho real']],
 'dark':[['use tema escuro','quero dark mode','fundo escuro'],['estética noturna','interface escura'],['trabalhe com superfícies de baixa luminosidade','um modo visual noturno','aparência escura']],
 'glass':[['efeito de vidro','glassmorphism','vidro translúcido'],['superfícies de vidro fosco','transparência tipo vidro'],['painéis translúcidos com fundo desfocado','vidro com efeito de desfoque','camadas como vidro fosco']],
 'illustrated':[['estilo desenho ilustrado','estética ilustrada','estilo cartoon'],['interface com ilustrações','aparência desenhada'],['visual de ilustração manual','linguagem de desenho estilizado','estética de desenho']],
 'anime':[['estilo anime','visual de anime','estética mangá'],['inspiração em animação japonesa','estética de mangá'],['uma linguagem inspirada em anime','traços de mangá','visual de animação japonesa']],
 'cyberpunk':[['estilo cyberpunk','interface neon cyberpunk','visual cyberpunk'],['estética cyberpunk neon','tecnologia urbana neon'],['linguagem visual cyberpunk','atmosfera cyberpunk e luzes neon','estética urbana distópica']],
 'futuristic':[['estilo futurista','interface tecnológica futurista','visual sci-fi'],['estética de ficção científica','aparência futurista'],['visual avançado de ficção científica','estética de futuro tecnológico','aparência sci-fi']],
 'professional':[['estilo profissional','visual corporativo','design SaaS profissional'],['aparência empresarial','estética de software corporativo'],['linguagem visual de negócios','estética corporativa sóbria','visual de produto profissional']],
 'minimal':[['estilo minimalista','visual limpo','reduza o excesso visual'],['estética de poucos elementos','interface minimalista'],['uma composição enxuta','menos ruído visual','visual de minimalismo']]}
NEG={
 'preserve_palette':[['pode alterar as cores','não precisa manter a paleta'],['fica livre para mudar os tons'],['não preserve a paleta anterior']],
 'preserve_identity':[['pode trocar o ícone','o nome pode mudar'],['identidade pode ser refeita'],['não precisa conservar o logotipo']],
 'preserve_layout':[['pode reorganizar o layout','o arranjo pode mudar'],['a disposição está livre'],['não é necessário manter o layout']],
 'dark':[['não use tema escuro','não quero dark mode'],['evite aparência noturna'],['não quero superfícies escuras']],
 'glass':[['sem efeito de vidro','não use glassmorphism'],['evite vidro fosco'],['não use transparência de vidro']],
 'anime':[['não quero estilo anime'],['evite anime'],['sem visual de mangá']],
 'cyberpunk':[['sem cyberpunk'],['não use neon cyberpunk'],['evite linguagem cyberpunk']],
 'professional':[['não precisa ser corporativo'],['sem aparência empresarial'],['não exijo estética profissional']],
 'minimal':[['não precisa minimalista'],['evite minimalismo exagerado'],['não quero minimalismo obrigatório']]}
ABSTAIN={
 'train':['quero manter todas as cores e mudar todas as cores ao mesmo tempo','não sei se quero preservar o nome ou trocar a marca; não escolha por mim','mantenha o layout, mas substitua toda a estrutura sem manter nada','quero tema escuro e também quero exclusivamente tema claro','não enviei a referência que você precisaria e não quero inventar'],
 'validation':['a mesma regra manda conservar e eliminar a paleta simultaneamente','não decidi se ícone e nome devem ficar ou ser trocados','sem referência suficiente; não suponha a estrutura','preserve o arranjo e modifique todos os seus componentes sem preservar nenhum'],
 'test':['exijo ao mesmo tempo paleta idêntica e paleta inteiramente nova','a solicitação anterior exige o símbolo antigo e agora quer apagar esse símbolo sem decidir qual vale','não sei qual versão é a original e não quero que você adivinhe','a regra diz deixar todos os painéis onde estão e reorganizar todos os painéis']}
ABSTAIN_LABELS={'train':[('preserve_palette','contradiction'),('preserve_identity',),('preserve_layout','contradiction'),('dark','contradiction'),()], 'validation':[('preserve_palette','contradiction'),('preserve_identity',),(),('preserve_layout','contradiction')], 'test':[('preserve_palette','contradiction'),('preserve_identity','contradiction'),(),('preserve_layout','contradiction')]}
TEMPLATES={
'train':[
'{tone} {act} no {dom}, especialmente {surface} em {dev}. {problem}. {rules}.',
'{tone} {act} no {dom}. Em {dev}, {problem}. {rules}. Quero olhar primeiro {surface}.',
'No {dom} em {dev}, {problem}. Usuário: {act}. Regras: {rules}. Minha prioridade é {surface}.',
'Meu pedido: {act} no {dom}. Já notei que {problem}. Use {surface} como foco no {dev}. {rules}.',
'Estou revisando {dom}; {tone} {act}. Ajuste para {dev}, olhando {surface}. {problem}. {rules}.'],
'validation':[
'{tone} {act}. Projeto: {dom}; estação: {surface}; dispositivo: {dev}. {problem}. Considere: {rules}.',
'Primeiro observe {surface} de {dom} ({dev}), porque {problem}. Depois: {act}. {rules}.',
'Quero avaliar esta revisão de {dom} em {dev}. {rules}. A tarefa é {act}; o foco fica em {surface}. {problem}.'],
'test':[
'{tone} {act} — {dom}, {surface}, em {dev}. O que me incomoda é que {problem}. {rules}.',
'Eu: {problem} no {dom} em {dev}. Retorno: {rules}. Em {surface}, a tarefa é {act}.',
'Para {dom} ({dev}), {tone} {act}. Requisitos que eu deixo por escrito: {rules}. Atenção a {surface}; {problem}.',
'{tone} {act} especificamente em {surface} do {dom}. {rules}. A janela é {dev} e {problem}.']}
IDX={'train':0,'validation':1,'test':2}
def norm(s):
    return ' '.join(unicodedata.normalize('NFKC',s).casefold().split())
def id_for(text):return hashlib.sha256(norm(text).encode()).hexdigest()
def action_for(intent,labels):
    if intent=='abstain':return 'ask_clarification_no_change'
    if intent=='learn':return 'record_rule_with_provenance'
    if intent=='compare':return 'compare_original_and_candidate'
    if intent=='annotate':return 'persist_region_annotation'
    if intent=='diagnose':return 'run_usability_checks'
    return 'create_candidate_with_constraints'
def make_row(rng,split,dom,intent):
    ix=IDX[split]; labels=set(); phrases=[]
    if intent=='abstain':
        i=rng.randrange(len(ABSTAIN[split]));phrases=[ABSTAIN[split][i]];labels.update(ABSTAIN_LABELS[split][i]);labels.add('abstain')
    else:
        base=list(PH); # mutually exclusive aesthetic choices
        functional=base[:6];styles=base[6:]
        for k in rng.sample(functional,rng.choices([0,1,2,3,4],weights=[12,35,31,17,5])[0]):
            phrases.append(rng.choice(PH[k][ix]));labels.add(k)
        if rng.random()<0.62:
            k=rng.choice(styles);phrases.append(rng.choice(PH[k][ix]));labels.add(k)
            if k!='glass' and rng.random()<.16:
                k2='glass';phrases.append(rng.choice(PH[k2][ix]));labels.add(k2)
        if rng.random()<.27:
            options=[k for k in NEG if k not in labels]
            if options:
                k=rng.choice(options);phrases.append(rng.choice(NEG[k][ix]))
        if not phrases:phrases=['siga o objetivo que descrevi' if split=='train' else 'sem restrições adicionais de aparência']
    rng.shuffle(phrases)
    sep=rng.choice(['; ',' e também ',', logo '])
    rules=sep.join(phrases)
    t=rng.choice(TEMPLATES[split]).format(tone=rng.choice(TONE[split]),act=rng.choice(ACTION[intent][split]),dom=dom,surface=rng.choice(SURFACES),dev=rng.choice(DEVICES),problem=rng.choice(PROBLEMS),rules=rules)
    # Conversational form; no synthetic serial IDs inserted into text.
    if rng.random()<.22:
        t=rng.choice({'train':['Usuário: ', 'Solicitação: '],'validation':['Pedido do cliente: ','Mensagem: '],'test':['Douglas: ','Pedido: ']}[split])+t
    return {'id':id_for(t),'family':split+':'+dom.replace(' ','-'),'split':split,'prompt':t,'intent':intent,'constraints':[x for x in LABELS if x in labels],'source':'synthetic','expected_action':action_for(intent,labels)}
def generate():
    seen=set(); counts={}; results={}
    for split,total in COUNTS.items():
        rng=random.Random(SEED+IDX[split]*1009); f=ROOT/f'{split}.jsonl';n=0; stats=collections.Counter(); labelstats=collections.Counter();families=set();intents=INTENTS
        with f.open('w',encoding='utf8',newline='\n') as out:
            while n<total:
                # balanced intents and domain families, stable by accepted index
                intent=intents[n%len(intents)];dom=DOMAINS[split][(n//len(intents))%len(DOMAINS[split])]
                row=make_row(rng,split,dom,intent)
                if row['id'] in seen:continue
                seen.add(row['id']);stats[intent]+=1;labelstats.update(row['constraints']);families.add(row['family']);n+=1
                out.write(json.dumps(row,ensure_ascii=False,separators=(',',':'))+'\n')
        results[split]={'count':n,'intents':dict(stats),'constraints':dict(labelstats),'families':sorted(families),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'bytes':f.stat().st_size}
    manifest={'version':VERSION,'source':'synthetic','seed':SEED,'total':len(seen),'exact_normalized_duplicates':0,'split_family_disjoint':True,'split_strategy':'different domain families AND distinct linguistic templates/paraphrases; no random row split','labels':LABELS,'intents':INTENTS,'splits':results,'limits':'not real user interactions, not screenshots, not visual QA; template-generated and finite semantic coverage'}
    assert len(seen)==100000 and not set(DOMAINS['train'])&set(DOMAINS['validation']) and not set(DOMAINS['train'])&set(DOMAINS['test']) and not set(DOMAINS['validation'])&set(DOMAINS['test'])
    (ROOT/'corpus_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps({'total':len(seen),'split':COUNTS,'manifest':str(ROOT/'corpus_manifest.json')},ensure_ascii=False))
if __name__=='__main__':generate()