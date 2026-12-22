# MORFOGÊNESE — Laboratório de Vida Artificial

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/INV67%20-%20MORFOG%C3%8ANESE/INV67-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20MORFOG%C3%8ANESE.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV67 - MORFOGÊNESE](imagens-dos-programas/INV67%20-%20MORFOG%C3%8ANESE/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (celular ramificado (BIO-LUMEN)) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.


**Idealização e direção:** Douglas Corrêa Cavasso.  
**Registro técnico:** 17/12/2026 | **Versão candidata local:** 0.5.0 | **Prioridade:** altíssima.  
**Repositório dedicado previsto:** `douglascorreacavasso/MORFOGENESE-Vida-Artificial`. A busca na conta não encontrou o projeto e a consulta exata retornou HTTP 404. A conexão disponível não oferece criação de repositório. O código ainda não está publicado em repositório dedicado. Este registro não é um anúncio de release.

## 1. Objetivo e escopo
Investigar a emergência estrutural, auto-organização, formação de tecidos, evolução conjunta de corpo e controle, locomoção, reprodução, adaptação e regeneração em organismos digitais. Desde autômatos matemáticos até candidatos de criaturas e corpos robóticos modulares. Não é simulador biológico clinicamente validado nem promessa de vida autônoma complexa. GÊNESIS evolui soluções; ONÍRIA explora possibilidades; MNEMOS guarda experiências; MORFOGÊNESE estuda corpos e formação estrutural.

## 2. Produto e identidade
Desktop local, alvo Windows x64, CPU atual, GPU planejada. HTML/JS experimental com receita Electron/NSIS; entrada local provisória abrir-laboratorio.html, vitrine index.html, manifesto projeto.json. Sem EXE compilado. Identidade BIO-LUMEN: verde #79F1BC, ciano #65D9E8, violeta #C69BF6, fundo #07111A, painel #112331, contorno #294553, texto #E9F4F5. Ícone original celular ramificado em PNG/ICO/SVG. Referência de organização da interface: ALIEN (viewport, ferramentas, inspector), PhysiCell Studio e Morpheus (parâmetros e experimentos). Mimetismo estrutural próprio, não cópia direta de código ou assets.

## 3. Pesquisa e estratégia de integração
Candidatos GitHub, não integrados nesta versão:
- [ALIEN](https://github.com/chrxh/alien): organismos celulares, energia, genomas, reprodução e ecossistemas.
- [Lenia](https://github.com/Chakazul/Lenia), [Flow-Lenia](https://github.com/erwanplantec/FlowLenia), [CAX](https://github.com/maxencefaldor/cax): emergência, transporte de matéria e aceleração de autômatos.
- [Evolution Gym](https://github.com/EvolutionGym/evogym), [ModularEvoGym](https://github.com/Yuxing-Wang-THU/ModularEvoGym), [pyribs](https://github.com/icaros-usc/pyribs): evolução de corpo e controle, modularidade e diversidade.
- [Artistoo](https://github.com/ingewortel/artistoo): Cellular Potts em JavaScript, prioridade para adaptador de tecidos.
- [PhysiCell Studio](https://github.com/PhysiCell-Tools/PhysiCell-Studio), [CompuCell3D](https://github.com/CompuCell3D/CompuCell3D): interface científica, tecidos e diferenciação.
- [SOFA](https://github.com/sofa-framework/sofa), [MuJoCo](https://github.com/google-deepmind/mujoco), [BioDynaMo](https://github.com/biodynamo/biodynamo), [GAMA](https://github.com/gama-platform/gama), [Particle Life](https://github.com/hunar4321/particle-life): deformação, articulações, agentes e auto-organização.

Fontes independentes e fora do GitHub (algumas possuem espelhos no GitHub):
- [Morpheus / GitLab](https://morpheus.gitlab.io/): modelos multicelulares, reação-difusão e tecidos 2D/3D.
- [PhysiCell](https://physicell.org/): agentes celulares e mecânica.
- [Golly / SourceForge](https://golly.sourceforge.io/): padrões celulares.
- [Avida / SourceForge](https://sourceforge.net/projects/avida/): evolução digital; [NetLogo](https://www.netlogo.org/): ecossistemas.
- [Growing Neural Cellular Automata / Distill](https://distill.pub/2020/growing-ca/): crescimento e regeneração aprendidos.
- [OpenAlea](https://openalea.readthedocs.io/): crescimento vegetal; [Webots](https://cyberbotics.com/): robótica; [Framsticks](https://www.framsticks.com/): referência de criaturas evolutivas; [OpenWorm](https://openworm.org/): referência anatômica.
- [Karl Sims](https://www.karlsims.com/evolved-virtual-creatures.html): referência científica de criaturas virtuais.

A lista é de pesquisa, não inventário de dependências instaladas. Fixar versão/commit, auditar licença e manutenção, preservar avisos e atribuição; não redistribuir componentes incompatíveis ou sem licença definida. Primeira incorporação proposta: Artistoo isolado e comparação com motor próprio. Depois Lenia/Flow-Lenia, NCA, Evolution Gym, Morpheus/ALIEN e física 3D. Motor científico original e adaptador devem permanecer distinguíveis. Referências proprietárias apenas para estudo funcional.

## 4. Arquitetura modular
```mermaid
flowchart TD
 A[Projeto / parâmetros / semente] --> B[Orquestrador de experimentos]
 B --> C[Células / matéria / tecidos]
 B --> D[Genética / ambiente / recursos]
 C --> E[Corpo / anatomia / sensores]
 D --> E
 E --> F[Controle / física / comportamento]
 F --> G[Seleção / reprodução / regeneração]
 G --> C
 G --> H[Métricas / diversidade / linhagens]
 H --> I[Biblioteca / exportação / adaptadores]
 I --> J[XODÓ / CAIN / ROBOFICINA / PLAYER / Studio Games]
```
Contratos versionados de estado, unidade, escala, semente, parâmetros, versão do motor e proveniência. Motores externos em adaptadores isolados, timeout, cancelamento, limites CPU/RAM/GPU, sem rede por padrão; conversões entre grade, voxels, agentes e malhas precisam de validação. Biblioteca local, snapshots e checkpoints; JSON/CSV/OBJ atuais, glTF/URDF/MJCF futuros. Não confundir snapshot de inspeção com retomada determinística.

## 5. Bancadas e interface
10 abas atuais: Visão geral, Células, Ecossistemas, Corpos, Regeneração, Visual 3D, Biblioteca, Bancadas, Matéria e Tecidos. 20 bancadas científicas previstas:
| Bancada | Estado candidato |
|---|---|
| Origem estrutural | Parcial, autômatos e reação-difusão |
| Laboratório celular | Parcial |
| Morfogênese 2D | Parcial |
| Morfogênese 3D | Visualização geométrica; física pendente |
| Genética artificial | Traços ecológicos e genoma corporal |
| Mutação | Parcial |
| Evolução corporal | Massas/molas e busca |
| Anatomia artificial | Tecidos 2D, sem órgãos |
| Sistema nervoso | Planejado |
| Locomoção | Osciladores e solo simplificado |
| Regeneração | Guiada por máscara, não neural |
| Reprodução | Ecologia simplificada |
| Ecossistemas | Parcial |
| Seleção natural/artificial | Seleção explícita, não evolução aberta |
| Simbiose | Planejada |
| Adaptação ambiental | Plano/inclinação |
| Mimetismo biológico | Planejado |
| Robótica evolutiva | Genoma e OBJ extrudido |
| Árvore evolutiva | Linhagens ecológicas |
| Biblioteca da Vida | Sessão verificada; persistência ainda não homologada |

## 6. Histórico real de desenvolvimento e validação
V0.1: laboratório celular e identidade. V0.2: evolução corporal. V0.3: oito abas, reparação guiada e visual 3D. V0.4: conservação de matéria por motor próprio e nona aba. V0.5: evolução incremental sobre o ZIP V0.4, sem alterar versões anteriores.
Nova bancada Tecidos: grade 48×48, 16 células inicialmente com 25 pixels cada e alvo de área 38. Energia de contato, penalidade quadrática de área, aceitação Metropolis e veto à perda do último pixel e desconexão. Gradiente e difusão local com diferenciação A/B por limiares e histerese. Não há divisão celular, treinamento neural, órgãos ou incorporação do Artistoo original. Snapshot exportado e validado na biblioteca; não contém estado do PRNG para retomada.
- Baseline V0.4: 31/31 testes Node executados nesta rodada.
- V0.5: 36/36 testes Node aprovados.
- 12 condições (4 sementes × 3 temperaturas), 60 ciclos cada: conectividade e contagem de áreas verificadas no final. Área ocupada inicial 400, finais 480–604 pixels. Resultados no pacote local em docs/benchmark-tecidos-v05.json.
- 10 abas testadas em Chromium com HTML incorporado, zero erros JavaScript; exportação de tecido e importação na biblioteca de sessão verificadas.
- Navegação HTTP loopback bloqueada por ERR_BLOCKED_BY_ADMINISTRATOR; persistência IndexedDB e instalação Windows não verificadas. Sem GPU, colisões corporais completas, auditor independente ou homologação integral.
- Evidências locais: docs/testes-node-v05.txt, docs/testes-interface-v05.txt, docs/limite-navegacao-v05.txt, docs/capturas/10-tecidos.png, docs/RELATORIO-V05.md. Pacote MORFOGENESE-V0.5-LOCAL.zip gerado e integridade ZIP testada; arquivos ainda não anexados ao GitHub.

## 7. Ecossistema próprio
XODÓ: anatomias, corpos, linhagens; CAIN e CAIN Autotelic: regras de auto-organização e mundos; ROBOFICINA: candidatos mecânicos, restrições; PLAYER e Studio Games: criaturas e recursos de geometria; GÊNESIS: busca/diversidade; ONÍRIA: previsão; MNEMOS: memória; CINÉTICA: física; ÂNIMA: controle/animação; HEUREKA: hipóteses; MRC/MRCF: padrões e relações; OTA/OCROTA/VOTRA: referências espaciais; CERBERUS: validação. Integrações propostas, nenhum desses repositórios alterado.

## 8. Plano e critérios de entrega
V0.6: divisão celular, sinais endógenos, adaptação Artistoo auditada e NCA de regeneração; V0.7: Evolution Gym e controle treinável; V0.8: 3D e colisões, paralelismo real e GPU; V0.9: ecossistemas, biblioteca persistente e interoperabilidade; V1.0: modo aula, acessibilidade, testes de regressão e distribuição Windows com instalador único, atualização, reparo e rollback.
Critérios: conectividade, estabilidade numérica, conservação quando aplicável, comparação com controles, reprodutibilidade, generalização entre ambientes, validação de importação, consumo e cancelamento. Não contar iterações de simulação como ciclos PTSA. Guardar resultados negativos. Testar instalação limpa e atualização, registrar capturas reais e hashes. Aplicar [PROTOCOLO UNIVERSAL](PROTOCOLO.md) e [PTSA](PTSA_PROTOCOLO_V1.0.md); cumprimento parcial, não homologado. Publicar código, documentação e evidências em repositório dedicado quando a criação for possível, preservar versões e usar releases somente com instaladores reais. Licença própria e auditoria externa pendentes.


## 9. Atualização incremental — V0.6 (17/12/2026)
**Estado atual: candidato experimental local, não homologado.** Substitui o estado de implementação descrito nas seções históricas V0.5, que permanecem preservadas. Base extraída do ZIP V0.5, 36/36 testes reexecutados. Identidade BIO-LUMEN e ícone preservados; 11 abas, 20 bancadas de escopo.

- Tecidos: divisão opcional a partir de área 48, limite 64 células, idade mínima 8 ciclos; partição conectada de árvore de abrangência, com conservação de pixels durante a divisão, não conservação física no crescimento. Hereditariedade do tipo e linhagem. Checkpoint tissue/2 com PRNG, retomada determinística e validação; tissue/1 continua importável para inspeção.
- Regra neural local: MLP 25→12→1, 325 parâmetros, aprendizagem SGD supervisionada em anel/cruz/ramo, vizinhança 5×5; losango não treinado. Inferência sem acesso à referência. Controle estático e IoU, exportação de pesos e resultados, validação por recomputação. Não é Growing NCA original nem morfogênese autônoma.
- Corpo: opção de feedback sensorial evolutivo com seis pesos (fase seno/cosseno, deformação, velocidade relativa, contato e viés); modo oscilatório preservado. Coevolução por mutação, não aprendizagem durante o replay. Corrigida estaticamente lista de navegação Electron para incluir Tecidos e Regra neural.
- 49/49 testes Node; 11/11 abas renderizadas com HTML incorporado em Chromium, zero erros JS. 12 cenários de tecidos ×100 ciclos: 57–64 células e saturação dos 2.304 pixels em todos; conectividade e retomada verificadas. Limitação: sem homeostase.
- Neural: 3 treinos ×40 mil atualizações SGD; 72 casos de avaliação. Perdas dispersas: 36/36 melhorias em um passo, média +18,26 p.p. IoU; 36/36 em quatro, média +13,82 p.p. Dano localizado: 9/36 melhorias, 27/36 pioras, média -0,85 p.p. em um passo e -2,41 p.p. em quatro. Resultado negativo explícito.
- Controle corporal: 8 buscas ×121 avaliações = 968 no treino; 8/8 melhorias frente ao fundador no terreno de treino e 8/8 no outro terreno sintético (16 avaliações adicionais de transferência). Generalização robusta não demonstrada. Sem colisões completas, GPU ou física 3D.
- Evidências locais: MORFOGENESE-V0.6-LOCAL.zip, docs/RELATORIO-V06.md, docs/benchmark-v06.json, docs/testes-node-v06.txt, docs/testes-interface-v06.txt, docs/testes-persistencia-v06.txt, docs/fluxograma-v06.svg, docs/capturas, docs/prancha-abas-v06.png. ZIP testado. Contagens SGD, simulação, casos e avaliações não são ciclos PTSA.
- Bloqueios: navegação HTTPS virtual de teste bloqueada por ERR_BLOCKED_BY_ADMINISTRATOR; IndexedDB, Electron/Windows não homologados. npm view artistoo falhou EAI_AGAIN (DNS); nenhum motor externo original integrado. Busca na conta novamente sem repositório MORFOGÊNESE; conector não oferece criação. Código continua no pacote local, não publicado no GitHub.

**Fila de finalização:** corrigir lesões localizadas com treino recorrente e controles comparativos; homeostase e nutrientes; integração auditada dos motores originais; física e colisões 3D, paralelismo/GPU; simbiose e mimetismo; persistência e interoperabilidade, modo aula; licença, testes independentes, instalação Windows única com atualização/reparo/rollback; auditoria PROTOCOLO UNIVERSAL/PTSA e publicação real. Decisão provisória: manter CPU e implementação própria até disponibilidade de dependências; não declarar conclusão ou homologação.


## 10. V0.7 — Rodada 1/5 (17/12/2026)
Candidato local incremental, base V0.6 conferida por SHA-256, preservada. 49/49 testes de baseline reexecutados, 61/61 testes Node atuais (12 novos), 13/13 abas em Chromium com HTML incorporado, zero erros JavaScript. Identidade BIO-LUMEN e 20 bancadas preservadas. Duas novas abas: Física 3D e Reparo híbrido.

### Física e colisões
Motor próprio CPU `app/physics3d.js`: esferas homogêneas de massa m e inércia 2/5 mr², estado XYZ, velocidades angulares, quaternions, gravidade constante, integração balística em Δt=1/120 s, piso com instante de impacto. Grid espacial com célula do maior diâmetro, busca de 27 células, impulso normal e correção de sobreposição. Checkpoint determinístico. Corpos esféricos são substitutos simplificados, ainda não vinculados à ecologia nem articulados. Sem CCD entre esferas, atrito tangencial, torque de contato ou física de malhas. Projeção ortográfica de estados simulados.
- 2.400 passos, 20 s, 210,6 J iniciais: desvio máximo 9,1825e-10 J em voo livre; 8,0433e-12 J com piso elástico; erro de norma quaternion 2,22e-16. Colisão isolada elástica conservou energia/momento a 1e-12. Não extrapolar para cenas coletivas inelásticas.
- CPU Linux AMD EPYC 9V74, Node 22.16.0; 60 passos de aquecimento +240 medidos por N (sem renderização).

| N | Média ms/passo | P95 ms | Pares candidatos médios / totais possíveis | Contatos em 240 passos |
|---:|---:|---:|---:|---:|
|100|0,723|1,448|247 / 4.950|514|
|500|2,842|6,410|2.523 / 124.750|7.593|
|1000|6,340|11,592|6.449 / 499.500|22.632|

Todos os estados finitos; sobreposição final máxima de 0,000951 m em N=1000. Testes compararam pares sobrepostos com brute force. Densidade alta e corpos muito rápidos ainda limitam resposta discreta.

### Regeneração neural
Preservado V0.6. Nova rede híbrida 7→10→1 (91 pesos) com prior ajustado somente à observação danificada, catálogo de 4 famílias. 72 casos, dano 0,4, um passo: localizado, IoU 77,47%→100%, conexão proxy 77,60%→100%, tempo 2,29→4,70 ms; disperso, IoU 87,06%→99,99%, conexão 86,16%→100%, tempo 2,61→5,37 ms. **O prior isolado obteve 100% IoU nos 72 casos e a rede híbrida não o superou; piorou um caso disperso.** O ganho vem sobretudo do catálogo conhecido, não de generalização neural.
Rede multiescala sem prior 106→20→1 (2.161 pesos), 80 mil SGD versus 40 mil na V0.6, reparo residual conservador por remoção (limiar exploratório fixado 0,97). 48 novos casos de lesão localizada: IoU danificado 75,46%, V0.6 73,83%, candidata 75,90%; 40/48 melhoras sobre V0.6, 15/48 sobre controle; conexão 69,21%→69,26%; inferência média 1,94→8,12 ms, treino 84→549 ms. Ganho modesto; não substitui a versão anterior. Conexão é fração do alvo em componente conectado 4-vizinhos, não função biológica/mecânica comprovada.

### Persistência
Implementada migração IndexedDB v1→v2, envelope library/2 preservando payload world/1 e PRNG, SHA-256 canônico, verificação de corrupção e CAS transacional. Lógica testada com adaptador simulado; ida e volta real JSON na interface em sessão, hash idêntico `831763b46de185d5d4a160abf8fe302ac73765fd914ba459b0fab373fbfe0ff3`, retomada tick 20→21. Hash do mundo de benchmark idêntico antes/depois `4781186646eacde0e7bfced8cfc0a7e7492ec0c97ec40901cbc1baaa4f5b5e67`. **IndexedDB real NÃO homologado**: script tests/persistence-v07.py parou em ERR_BLOCKED_BY_ADMINISTRATOR no acesso HTTP 127.0.0.1; file:// igualmente bloqueado. Falta executar migração, reload, reinício e corrupção em origem real com perfil persistente.

### Entrega, bloqueios e pendências
Pacote local `MORFOGENESE-V0.7-LOCAL.zip`, SHA-256 `f7f9e8ecbfc1eefe994fdde81f304d41d0644e331b195f59213b1e7e48746a4d`, integridade conferida e unzip -t aprovado. Relatório docs/RELATORIO-V07.md, benchmarks docs/benchmark-v07.json e docs/benchmark-neural-wide-v07.json, capturas docs/capturas/12-fisica-3d.png e 13-reparo-hibrido.png, prancha docs/prancha-abas-v07.png, fluxograma, CHANGELOG e instruções docs/PUBLICACAO-V07.md. Código ainda não publicado. Consulta ao repositório `douglascorreacavasso/MORFOGENESE-Vida-Artificial` retorna 404; autor criará repositório vazio. Raiz index/README/CHANGELOG/projeto.json/package.json, app/ motores e UI, assets/ ícones, desktop/ Electron, docs/ documentação/evidências, tests/ testes. Privado recomendado enquanto licença indefinida.
Rede: npm view artistoo falhou EAI_AGAIN no DNS registry.npmjs.org. Nenhum motor científico externo instalado ou integrado. Pendências: física de corpos compostos/articulados, CCD/atrito/torque, regeneração sem prior e fora de catálogo, homeostase, simbiose, GPU/paralelismo, adaptadores auditados, interoperabilidade. PROTOCOLO UNIVERSAL: licença, avisos, dependências fixadas, modo aula, acessibilidade, links/idiomas, CI, evidência Windows e distribuição. PTSA: baseline e testes registrados, faltam registro de ciclos individualizados, revisão independente, investigação adversarial ampla e branch/PR de publicação; não contabilizar passos ou SGD como ciclos. Instalador único: receita Electron/NSIS não compilada; dependências/lockfile, EXE, instalação limpa, persistência real, atualização/reparo/rollback, ícone/assinatura, release/hash e validação Windows pendentes. Não homologado.

## Melhorias novas (22/12/2026)

Estas listas somam às anteriores desta ficha; nada foi apagado.

### Do inventário v2, item 67

1. Empacotar como plugin do Ateliê de Motores (contrato de entrada/saída, parâmetros, testes). Por quê: pedido direto: um programa de motores, não uma tela por motor
2. Publicar no GitHub o código que hoje está só no PC/DOCUMENTA-O-BASE. Por quê: o repositório está vazio
3. Publicar o código local (V0.4/V0.5) no repositório. Por quê: README/ficha dizem que existe localmente
4. Definir interface e primeira tela. Por quê: sem tela
5. Integração com MNEMOS e o grafo do Nerael. Por quê: são motores do ecossistema

### Da análise da estrutura do código

1. **Alta.** Achar o código no seu PC e enviar. Por quê: Consta só como 'pacote local'.
