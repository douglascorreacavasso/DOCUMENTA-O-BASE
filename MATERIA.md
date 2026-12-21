# MATERIA — Laboratório de Física dos Materiais

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/INV78%20-%20MATERIA/INV78-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20MATERIA.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV78 - MATERIA](imagens-dos-programas/INV78%20-%20MATERIA/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (cubo em cobre com camadas de deposição e estrutura molecular ciano) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.


**Autor e idealizador: Douglas Corrêa Cavasso.**  
**Revisão:** 17/12/2026 — v0.4, desenvolvimento local; registro documental no DOCUMENTA-O-BASE.  
**Repositório de destino:** `MATERIA-Laboratorio-de-Materiais` (na conta douglascorreacavasso). Consulta direta retornou 404; a conexão atual não oferece operação de criação de repositório. Não há publicação do código, tag, release ou instalador confirmado. Este documento não afirma que o repositório de destino existe.

## 1. Objetivo, escopo e independência
Laboratório científico independente para investigar resistência, elasticidade, plasticidade, flexibilidade, fratura, impacto, fadiga, atrito, temperatura, deposição, preenchimento, porosidade e outras propriedades físicas. Serve fabricação, robótica, origami e ambientes virtuais. Não substitui ensaios físicos, certificação de engenharia nem avaliação profissional de segurança. A identidade de um material combina composição, estrutura, condições de fabricação e propriedades; sua aparência não prova seu comportamento. O software deve funcionar localmente, sem API de IA obrigatória, e preservar dados e versões.

## 2. Identidade, interface e distribuição
Mimetismo funcional inspirado no FreeCAD FEM (árvore, propriedades, condições e resultados), PrePoMax (preparação e análise) e ParaView (campos e pós-processamento), sem incorporar seus códigos ou marcas nesta fase. Ícone original: cubo em cobre, camadas de deposição e estrutura molecular em ciano. Arquivos SVG, PNG e ICO no pacote local. Paleta: #ECAA78 cobre, #70DBD3 ciano, #0C141B grafite, #111E28 azul mineral, #E8C487 âmbar, #E6EFF2 branco mineral. Área central de experimentação, navegação à esquerda, parâmetros e resultados, memória experimental, importação/exportação. Preservar 24 bancadas. Destino: desktop Windows x64, instalador único com atualização/reparo/rollback; portal raiz apenas apresentação e download. Atualmente é uma interface web local + servidor Python opcional, não há MSI/EXE homologado. Modo aula, acessibilidade, navegação, ícone da barra de tarefas e tutorial de primeira execução precisam homologação.

## 3. Bancadas e estado efetivo
| Nº | Bancada | Estado |
|---|---|---|
| 01 | Biblioteca | Gestão inicial |
| 02 | Criação de materiais | Gestão inicial |
| 03 | Resistência | Analítico + FEM axial e placa 2D |
| 04 | Elasticidade | Analítico |
| 05 | Plasticidade | Analítico simplificado |
| 06 | Flexibilidade | Analítico simplificado |
| 07 | Fratura | Analítico simplificado |
| 08 | Impacto | Analítico simplificado |
| 09 | Fadiga | Analítico simplificado |
| 10 | Temperatura | Analítico + FEM 2D estacionário; importação MSH via CLI v0.4 |
| 11 | Termodinâmica | Analítico inicial |
| 12 | Atrito | Analítico |
| 13 | Fluidos | Analítico |
| 14 | Granulados | Configuração, sem solver |
| 15 | Impressão 3D | Balanço volumétrico inicial, sem VOLCO |
| 16 | Preenchimento | Analítico |
| 17 | Compostos | Analítico |
| 18 | Microestruturas | Configuração, sem solver |
| 19 | Envelhecimento | Configuração, sem solver |
| 20 | Mimetismo | Configuração, sem solver |
| 21 | Evolução de materiais | Configuração, sem solver |
| 22 | Laboratório comparativo | Gestão inicial |
| 23 | Monitoramento | Configuração, sem solver |
| 24 | Massa e gravidade | Analítico |

Total: 15 modelos analíticos executáveis, 3 bancadas de gestão, 6 configurações sem solver; FEM adicional em resistência e temperatura. Não considerar modelos simplificados como implementação integral. Capturas da interface e evidências v0.3 foram preservadas no pacote local; não houve publicação desses binários nesta rodada.

## 4. Arquitetura e contratos
Interface HTML/CSS/JavaScript → entrada com unidades e proveniência → validação de limites → roteador de experimentos → adaptadores científicos Python → malhas e campos VTK/VTU → comparação analítica/numerérica/experimental → memória versionada → exportação JSON/CSV/VTU → integração por contratos com outros programas. A v0.4 inclui um adaptador CLI de malha importada; ainda não exposto na interface. Separar propriedades de entrada de resultados derivados; armazenar versão de motor, parâmetros, unidade, fonte, temperatura, taxa de deformação, método, orientação, incerteza, malha, tolerância, hash e histórico. Classificar resultados como demonstrativos, hipótese, calculados, verificados numericamente ou validados experimentalmente. Materiais demonstrativos não são fichas técnicas. Persistência durável, comparação cruzada e aprendizado incremental permanecem metas. Não atualizar constantes físicas automaticamente sem evidências e revisão.

## 5. Catálogo de tecnologias e fusão proposta
Integração real atual: NumPy, SciPy e VTK. Demais tecnologias são candidatos, não motores implementados. O catálogo prévio inclui as seguintes 30 referências de código e 17 fontes externas (há sobreposição entre canais). Revisar identidade, versão, licença, manutenção, Windows, dependências e redistribuição de cada componente antes de incorporação. VOLCO GPL-3.0: avaliar obrigações de distribuição e combinação; isolamento técnico não dispensa análise de licença. Não copiar ativos proprietários. Registrar SBOM, avisos e versões fixadas.

| Candidato | Função / fonte |
|---|---|
| FreeCAD | Organização paramétrica FEM — https://github.com/FreeCAD/FreeCAD |
| PrePoMax | Preparação de análise estrutural — https://github.com/PrePoMax/PrePoMax |
| SciPy | Solver numérico — https://github.com/scipy/scipy |
| NumPy | Matrizes — https://github.com/numpy/numpy |
| VTK | Malhas e campos — https://github.com/Kitware/VTK |
| PyVista | Visualização 3D — https://github.com/pyvista/pyvista |
| PyVistaQt | Integração desktop — https://github.com/pyvista/pyvistaqt |
| ParaView | Pós-processamento — https://github.com/Kitware/ParaView |
| Kitware Glance | Visualização volumétrica — https://github.com/Kitware/glance |
| SfePy | FEM — https://github.com/sfepy/sfepy |
| Gmsh | Geração de malhas — https://gmsh.info/ |
| Meshio | Conversão — https://github.com/nschloe/meshio |
| SOFA | Deformáveis — https://github.com/sofa-framework/sofa |
| FEniCSx | PDE — https://github.com/FEniCS/dolfinx |
| FullControl | Trajetórias — https://github.com/FullControlXYZ/fullcontrol |
| VOLCO | Deposição — https://github.com/FullControlXYZ/volco |
| PrusaSlicer | Fatiamento — https://github.com/prusa3d/PrusaSlicer |
| PoreSpy | Porosidade — https://github.com/PMEAL/porespy |
| OpenPNM | Redes porosas — https://github.com/PMEAL/OpenPNM |
| Project Chrono | Granulados e contato — https://github.com/projectchrono/chrono |
| PyCalphad | Equilíbrio — https://github.com/pycalphad/pycalphad |
| Pymatgen | Cristais — https://github.com/materialsproject/pymatgen |
| FiPy | Microestruturas — https://github.com/usnistgov/fipy |
| DAMASK | Plasticidade cristalina — https://damask-multiphysics.org/ |
| LAMMPS | Dinâmica molecular — https://github.com/lammps/lammps |
| DICe | Medição óptica — https://dicengine.github.io/dice/ |
| OpenCV | Monitoramento — https://github.com/opencv/opencv |
| OctoPrint | Monitoramento fabricação — https://github.com/OctoPrint/OctoPrint |
| FEBio | Materiais não lineares — https://github.com/febiosoftware/FEBio |
| FEBio Studio | Pré/pós-processamento — https://github.com/febiosoftware/FEBioStudio |

Fontes externas: CalculiX (https://www.dhondt.de/), Code_Aster (https://code-aster.org/), SALOME (https://www.salome-platform.org/), Elmer FEM (https://docs.csc.fi/apps/elmer/), Gmsh (https://gmsh.info/), OpenFOAM (https://openfoam.org/), MOOSE (https://mooseframework.inl.gov/), DAMASK (https://damask-multiphysics.org/), NIST AM Bench (https://www.nist.gov/ambench), NIST Materials Data (https://materialsdata.nist.gov/), NIST JARVIS (https://jarvis.nist.gov/), NOMAD (https://nomad-lab.eu/), OPTIMADE (https://www.optimade.org/), Materials Project (https://materialsproject.org/), ParaView (https://www.paraview.org/), FEBio (https://febio.org/), MatWeb (https://www.matweb.com/; consulta restrita, sem redistribuição presumida). Outras referências históricas: USDA Wood Handbook, NIST Alloy Data, NIST metrologia AM. NIST AM Bench é referência para validação física, não prova de que os modelos já estejam validados.

Fluxos-alvo:
- Estrutural: geometria → Gmsh → SfePy/CalculiX → VTK/PyVista → comparação.
- Fabricação: FullControl/PrusaSlicer → VOLCO → PoreSpy/OpenPNM → malha → resistência → NIST AM Bench.
- Deformação: SOFA/FEBio → calibração óptica DICe/VOTRA.
- Térmico/fluidos: Elmer/OpenFOAM/FiPy → campos → balanço e comparação.
- Microestrutura: DAMASK/MOOSE/FiPy, LAMMPS/Pymatgen, PyCalphad; modelos e escalas distintos, sem equivalência automática.
- Monitoramento: OctoPrint/OpenCV/DICe → sincronização com simulação → registro de anomalias.

## 6. Integração com o ecossistema
Mesa3D: deposição, vazios e resistência; ROBOFICINA: seleção de materiais e estruturas; ORIGAMI: espessura, gramatura, anisotropia, flexão e contato do papel (não resolve automaticamente interpenetração de dobras); Studio Games/PLAYER: massa, atrito, materiais deformáveis/destrutíveis em níveis de aproximação; XODÓ e MORFOGÊNESE: estruturas corporais; CINÉTICA e PRÁXIS: parâmetros de movimento e contato; HEFESTO: projeto e otimização; CAIN/GÊNESIS: experimentação; HEUREKA: hipóteses; MNEMOS/MRC: conhecimento e padrões; OTA/OCROTA/VOTRA/MIMESIS: medições e reconstrução; CERBERUS: verificação; RIP Studio: automação. Todos são contratos planejados, não conexões em execução. Níveis N1–N7 vão de aproximações para jogos a calibração experimental; nível maior não implica precisão garantida.

## 7. Desenvolvimento e evidências
v0.1: núcleo analítico, identidade e 24 bancadas. v0.2: mimetismo e FEM axial com NumPy/SciPy/VTK. v0.3: FEM triangular 2D, tensão plana linear e condução estacionária em placas retangulares, mapas, exportação e teste de refinamento. v0.4: importador local restrito de Gmsh MSH 2.2 ASCII de triângulos lineares no plano XY, coordenadas em mm, grupos físicos de contorno quente/frio, demais fronteiras isoladas. Sem runtime Gmsh instalado. Rejeita formatos não suportados, nós/elementos duplicados, elementos degenerados, malhas desconectadas, grupos ausentes ou compartilhados e fronteiras internas marcadas; não certifica ausência de todas as sobreposições. Núcleo mantém material homogêneo isotrópico, espessura constante e regime estacionário. CLI independente da interface. Saídas JSON e VTU. Limites: 4 MB, 20 mil nós, 40 mil triângulos.
Teste de referência local: retângulo 100 × 30 mm, espessura 5 mm, condutividade 0,2 W/(m·K), 80 e 20 °C, cinco nós e quatro triângulos com centro deslocado. Fluxo quente 0,018 W, frio −0,018 W, balanço aproximadamente −2,78e−17 W; concordância com solução analítica. 12/12 testes novos (campo, balanço, orientação, temperatura uniforme, leitura VTK, sete verificações de rejeição). Regressão nesta rodada: 26/26 JS, 2/2 grupos de teste axial, 5/5 grupos FEM 2D, 1/1 teste HTTP. Interface e Windows não retestados nesta rodada; não confundir testes numéricos com validação física.

## 8. Execução local e entrega
Pacote local: MATERIA-v0.4, preservando v0.3. Extrair, abrir ABRIR_MATERIA.html para modo analítico; criar ambiente virtual Python, instalar engine/requirements.txt e executar python engine/server.py para FEM 1D/2D. Servidor limitado a 127.0.0.1. Novo exemplo: python engine/mesh_thermal.py examples/placa-irregular.msh --hot-tag 1 --cold-tag 2 --out evidencias/placa-importada. Testes: node tests/core.test.js; python tests/test_axial.py; python tests/test_plate.py; python tests/test_server.py; python tests/test_mesh_thermal.py. Acesso aos arquivos do programa depende do pacote local até publicação. Nenhum download GitHub Releases confirmado.

## 9. Próximas rodadas e critérios de aceite
1. Criar ou localizar repositório correto e publicar base completa com histórico, documentação, licença auditada, evidências e índice de apresentação.
2. Integrar importação e seleção de grupos à UI, Gmsh/Meshio reais e malhas volumétricas; rejeitar geometrias inválidas, testar malhas com furos e refinamento.
3. PyVista/VTK interativo 3D e comparação independente CalculiX/SfePy; validar unidade, reação, energia, convergência e condições de contorno.
4. SOFA e modelos não lineares; depois FullControl/VOLCO/PoreSpy e calibração experimental. Expandir térmico transiente, fluidos, granulados, microestruturas, monitoramento.
5. Biblioteca com proveniência e incerteza, memória comparativa persistente, experimentos reproduzíveis e contratos com ecossistema.
6. Empacotamento Windows x64 único, atualização, migração, rollback, modo aula, ícone da janela/barra, testes limpos de instalação, documentação e releases.
7. Aplicar PROTOCOLO.md e PTSA_PROTOCOLO_V1.0.md: baseline, regressão, logs, revisão independente, branch/PR quando possível, sem promover resultados não homologados. Hardware de referência 32 GB RAM e GPU 12 GB, com limites medidos em máquina real. Auditoria integral pendente.

## 10. Situação de publicação
Documento de projeto registrado no OBase por solicitação expressa do autor. Código do MATERIA ainda local: API de consulta ao repositório pretendido devolveu 404 e o conector atual não disponibiliza criação de repositórios. Nenhuma tentativa de criação foi aceita nem rejeitada pelo GitHub nesta rodada; portanto não é possível concluir se a limitação de criação anterior permanece ativa. Não declarar entrega final.


## 11. Revisão incremental v0.5 — 17/12/2026

Código local preservado sobre v0.4; as 24 bancadas e a identidade visual permanecem. Novas funcionalidades implementadas na bancada Temperatura:
- Importação gráfica MSH 2.2 ASCII (XY, mm): seleção de arquivo, inspeção de nós, triângulos e grupos físicos; escolha de fronteiras quente/fria; execução real do solver térmico, campo de temperatura e fluxo X/Y, exportação JSON/VTU. Limite de 4 MB; sem Gmsh/Meshio instalados.
- FEM volumétrico 3D: sólido retangular subdividido em tetraedros lineares, montagem esparsa NumPy/SciPy, temperaturas prescritas nas faces X, outras adiabáticas, exportação VTK de todo volume. Projeção interativa da superfície com rotação e inclinação. Limite de 1800 blocos e 24 divisões por eixo. Sem mecânica 3D, importação 3D arbitrária ou validação física.
- API localhost com lista fechada de campos, Host/Origin e tamanho limitados, no máximo dois cálculos concorrentes. Arquivo MSH enviado como conteúdo, não como caminho de arquivo.
- Referência 3D: 100 × 30 × 20 mm, 220 nós, 720 tetraedros, 328 faces externas, k=0,2 W/(m·K), 80/20 °C; fluxo 0,072 W igual ao analítico dentro de erro numérico; balanço cerca de −3,84e−15 W. Referência importada 2D: 5 nós, 4 triângulos, 0,018 W.
- Testes nesta revisão: 26/26 JavaScript, 29/29 grupos/casos unittest Python (9 novos grupos/casos), três rotinas UI aprovadas incluindo 24 bancadas e novos painéis, zero erros JS observados. A navegação direta Chromium continua bloqueada; ponte de teste leva as requisições ao servidor HTTP real. Conteúdo das exportações verificado, não download em disco pelo navegador. Persistência FEM e instalador Windows não homologados.

Entrega local: MATERIA-v0.5-codigo-local.zip; docs/09-malhas-interface-volume.md; evidencias/regressao-v05.txt; capturas malha-importada-ui.png, fem3d-ui.png e malhas/JSON correspondentes. Arquivo ZIP local verificado. A nova consulta do repositório MATERIA-Laboratorio-de-Materiais retornou 404; código não publicado. Esta revisão no OBase não equivale à publicação do programa. Próximas prioridades: geometria complexa, Gmsh/Meshio e importação volumétrica; mecânica 3D; comparação CalculiX/SfePy; SOFA, VOLCO/FullControl/PoreSpy; persistência, seis bancadas sem solver, contratos de integração, instalador Windows e homologação PTSA. Não declarar produto finalizado.


## 12. Rodada 1/5 — MATERIA v0.6 (17/12/2026)

Base ZIP v0.5 verificada por SHA-256 e preservada. Pacote candidato local v0.6. Implementado solver mecânico volumétrico TET4 isotrópico linear com matriz constitutiva de Lamé, cargas distribuídas por área, condições de tração/compressão com rolete/pinos e flexão com engaste. Interface de resistência apresenta campos calculados, projeção rotacionável e ampliação visual, além de exportação. Sem plasticidade, contato ou certificação.

| Caso | Tetraedros | Referência (mm) | MATERIA (mm) | Erro relativo |
|---|---:|---:|---:|---:|
| Cubo comprimido 20 mm, E=3 GPa, ν=0,3, F=-100 N | 384 | -0,001666666667 | -0,001666666667 | 1,30e-14% |
| Viga 100×10×10 mm, E=3 GPa, ν=0,3, F=0,5 N | 30720 | 0,066666666667 | 0,062455636420 | 6,316545% |

A referência da viga é Euler–Bernoulli, aproximada para o contínuo 3D. Erro decresceu de 49,237% para 20,673%, 10,610% e 6,317% com 480/3840/12960/30720 TET4. Meta proposta ≤2% ainda não atingida. Cubo: tensão axial -0,25 MPa, reação +100 N. Nenhuma validação física.

Adaptador opcional Gmsh API Python para STEP/STL com TET4 criado; instalação falhou nesta execução, logo não testado com Gmsh. Fallback real para VTU tetraédrico e STL convexo, não para STEP ou STL côncavo. Geometria em degrau não convexa reimportada por VTU: 135 nós, 360 tetraedros, 60.000 mm³, qualidade média/mínima 0,755953 (escala razão média 0–1), fluxo 0,06094713 W e balanço −2,42e−15 W. Faces extremas X planas obrigatórias para os modelos desta rodada, um volume conectado. Não há importação arbitrária irrestrita, detecção global de interseções ou importação gráfica 3D. A CLI de geometria e o relatório de qualidade estão prontos.

CalculiX: decks C3D4 do cubo e viga, mesmas malhas, restrições, material e cargas; script de execução/leitura preparado, ccx indisponível, SfePy indisponível. Tabela externa sem valores. Instalação Windows sugerida via conda install -c conda-forge calculix; python engine/compare_ccx.py --out comparacao. Não considerar comparação externa realizada.

Arquivo FEM: todos os resultados da API salvos em diretórios UUID no disco local, JSON + VTU + metadados + manifesto SHA-256; gravação temporária e renomeação, verificação antes de reabrir. Interface bancada 22 e CLI de listagem/verificação. Sete tipos de resultado reabertos sem perda, alterações nos três arquivos rejeitadas, reabertura em novo processo e via UI. Não é assinatura digital; não há migração de resultados legados. CLIs anteriores mantêm exportação individual.

Regressões: 26/26 JavaScript, 29/29 grupos Python antigos; UI FEM 2D e térmica/importação 3D passaram. Rotina geral original sofreu timeout de recaptura; mesmas verificações funcionais sem recapturar telas passaram (24 bancadas, 15 modelos, 6 configurações, zero erros JS). Nova bateria 9/9, UI mecânica e reabertura aprovada via ponte HTTP real. Capturas reais da UI e visualizações calculadas disponíveis no pacote local MATERIA-v0.6-codigo-local.zip, documentação docs/10-rodada-01-v06.md e evidências v06. ZIP íntegro e SHA-256 verificado. Instalador Windows, navegação HTTP direta, validação experimental e homologação integral pendentes.

Próxima rodada: prioridade para materiais deformáveis/SOFA, fabricação VOLCO/FullControl e porosidade, mantendo pendências críticas de Gmsh/CalculiX e erro de flexão. Repositório próprio consultado e retornou 404; código não publicado. OBase registra evidências, não é repositório do código.
