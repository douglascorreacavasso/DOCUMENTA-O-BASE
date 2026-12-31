# OFICINA P05 — suplemento de reciclagem civil de impressão 3D

25 fontes primárias consultadas em 31/12/2026 (páginas oficiais dos autores, registros de licença, artigos experimentais e fontes de segurança). Suplemento separado, não nova rodada da base 184. Trata somente catálogo e modelos virtuais/documentais de máquinas civis, sem hardware, desenho fabricável, CAD/BOM de terceiros, instruções de corte, lâminas, aquecimento, pressão, ligação elétrica ou exposição a fumos. Não baixamos ou copiamos arquivos de projeto; informação de disponibilidade não equivale à verificação integral de seu conteúdo ou autorização de reuso.

## Três arquiteturas, interfaces e variantes reais

| Rota virtual | Referências | Blocos funcionais observados/agrupados | Evidência e limites |
|---|---|---|---|
| R1 — redução de tamanho | Precious Plastic 3.3, Pro 2.0 e WEIMA Pro 1.0 | Recepção/lote, corpo e proteção, transformação mecânica abstrata, acionamento e proteção independentes, coleta/classificação | Base geral CC BY-SA 4.0; Academy anuncia CAD, BOM e esquemas. Versões e direitos específicos precisam revisão; Pro 2.0 surgiu com preocupação de segurança, não certificado. |
| R2 — material fragmentado a filamento | RepRapable Recyclebot (HardwareX 2018), Felfil Evo/Spooler, Precious Plastic extrusion; Filabot como benchmark comercial | Recepção/material declarado, módulo fechado de transformação/extrusão, resfriamento, metrologia dimensional, puxamento e bobinamento, retenção da saída | Artigo Recyclebot lista arquivos CAD GPL v3 e OSF; Felfil Evo tem diretórios CAD/BOM/eletrônica/guia/licença, Spooler tem diretórios CAD/eletrônica/licença; não confirmado texto específico. Modelos comerciais atuais não herdam licenças históricas presumidamente. Filabot é referência comercial, não open. |
| R3 — garrafa PET por tira | Polyformer 1.5, Recreator MK5/MK6, PETamentor2 MK2 | Identificação e preparação de lote, tira como entrada distinta, módulo fechado de formação, tração/bobina, inspeção e retenção | Polyformer: CAD/BOM/Electronics/STL declarados; registro OSHWA GPL-3.0-only para hardware/software/docs v1.5, suporte encerrado fim de 2025; incompatibilidade documentada de variante eletrônica/firmware. Recreator MK5 ficha específica CC BY-NC-SA 4.0; não estender a MK6/remixes. PETamentor2 STL grátis, licença não confirmada. |

R1 gera matéria-prima intermediária e não precisa produzir filamento; R2 utiliza lote fragmentado/pellet documentado e deve ter metrologia ou retenção; R3 usa tira de garrafa PET identificada, não é ponte automática para flakes. Interfaces são de **estado virtual**, sem dimensão, velocidade, potência, torque, força, fiação, pressão, temperatura, lâmina, caminho de material real ou parâmetros de operação. Não combinar arquivos de versões diferentes. Não comprar, baixar CAD ou montar máquinas.

## Ficha de referência estruturada por peça e material (proxy, não BOM de fabricação)

| Campo | Registro necessário |
|---|---|
| Identidade | ID de variante, URL original, data/versão, grupo funcional, autoria institucional e licença por artefato; fonte não verificada = hold. |
| Mecânica documental | Estrutura/carenagem, módulo de processamento, interface abstrata de entrada/saída, acionamento, coleta; manter **proxies visuais não fabricáveis**, sem dimensões/rotor/lâminas/rosca. |
| Eletrônica documental | Energia, controle, sensor, proteção/intertravamento e indicação como blocos, com estado declarado/ausente; especificações, ligações e implementação física desconhecidas. |
| Lote/material | Polímero/grade declarados, origem, número de ciclos (quando conhecido), composição/contaminação/umidade não comprovadas, ficha de segurança/fornecedor e elegibilidade da rota. Código de resina não certifica reciclabilidade. Não combinar materiais, usar prova laboratorial e avaliação profissional. |
| Qualidade | Registro independente de diâmetro/ovalidade, vazios/superfície, lote e ensaio de propriedades quando existente; sem tolerância inventada, promessa de impressão ou aplicação de carga/contato alimentar. |
| Segurança | Proteção de partes móveis, térmica/elétrica, pressão/acúmulo, poeira, fumos/VOCs, isolamento de energia, ventilação avaliada por especialista, emissão de prova profissional. Implementação física sempre fora do suplemento. |
| Gate | Se licença, material, compatibilidade, proteção, sensor ou avaliação independente faltam: estado documental RETIDO. Simulação não gera comandos, nem arquivo funcional/impressão. |

Matéria-prima de impressão 3D pode incluir PLA, PETG, ABS e outras grades; não igualar polímero de garrafa a PETG, não inferir composição por cor. Estudos de PLA mostram que origem e histórico de ciclos influenciam propriedades; não se estabelece um número de reutilizações seguro. Não sugerir teste por chama, lavagem/condições operacionais, aditivos ou misturas. Encaminhar saída fora de critérios à revisão de especialista.

## Fontes e observações autorais
### Precious Plastic Basic Machines
Fonte primária: https://www.preciousplastic.com/machines/basic

- Conceito: Triturador 3.3/base
- Observação: A base do projeto identifica triturador, outras máquinas e conhecimentos disponibilizados sob CC BY-SA 4.0.
- Limite/direitos: Licença declarada na página geral; revisar cada arquivo/variante antes de reutilizar. Não copiar CAD/BOM/esquema.
- Teste virtual proposto NÃO executado: Ficha de lote virtual e referência de triturador, com direitos declarados e ausência de validação funcional.
- Hipótese NÃO comprovada: Registro de direitos por versão pode evitar reutilização indevida.

### Precious Plastic Academy — Shredder
Fonte primária: https://onearmy.github.io/academy/build/shredder

- Conceito: Triturador 3.3
- Observação: Academy informa CAD, lista de materiais e esquemas para 3.3; a saída documentada é material fragmentado, não filamento pronto.
- Limite/direitos: Somente inventário documental; não reproduzir instruções, potência, geometria de corte, fiação ou operação.
- Teste virtual proposto NÃO executado: Simular entrada de lote identificado e saída flakes abstrata; lotes desconhecidos permanecem retidos.
- Hipótese NÃO comprovada: Separar saída intermediária e final pode evitar tratar flakes como filamento.

### Precious Plastic Shredder small 3.3
Fonte primária: https://community.preciousplastic.com/library/shr---33-

- Conceito: Variante pequena
- Observação: Ficha específica da comunidade identifica versão 3.3 e necessidade de competências mecânicas/elétricas.
- Limite/direitos: Não presumir segurança, adequação residencial ou reuso de todos os arquivos.
- Teste virtual proposto NÃO executado: Registrar versão em ficha de referência e bloquear combinação automática de partes de outra variante.
- Hipótese NÃO comprovada: Versionar a referência pode impedir misturar componentes incompatíveis.

### Precious Plastic Shredder Pro 2.0
Fonte primária: https://community.preciousplastic.com/library/shredder-pro-shrpro---20

- Conceito: Variante Pro 2.0
- Observação: Autores distinguem revisão Pro 2.0 de 1.0, com segurança como motivação de mudança.
- Limite/direitos: Não apresentar mudança como certificação, nem fornecer detalhes de intertravamento ou montagem.
- Teste virtual proposto NÃO executado: Registro virtual 1.0→2.0 mantém pendência de revisão independente e evidência de origem.
- Hipótese NÃO comprovada: Uma revisão explícita pode evitar presumir que desenho atualizado está homologado.

### Precious Plastic Shredder Pro by WEIMA 1.0
Fonte primária: https://community.preciousplastic.com/library/shredder-pro-by-weima-shrprowei---10

- Conceito: Variante WEIMA
- Observação: A referência documenta outra arquitetura industrial e enfatiza manutenção/proteções e maior complexidade.
- Limite/direitos: Sem copiar rotor, peças, parâmetros ou reivindicar conformidade; licença específica do pacote não conferida.
- Teste virtual proposto NÃO executado: Comparar fichas de arquitetura sem misturar componentes, com campos de segurança pendentes.
- Hipótese NÃO comprovada: Separação de variantes pode melhorar escolha documental sem prescrever equipamento.

### Precious Plastic Academy — Extrusion
Fonte primária: https://onearmy.github.io/academy/build/extrusion

- Conceito: Extrusão de plásticos
- Observação: Projeto documenta linha contínua de transformação de material fragmentado; filamento é aplicação mais exigente, não resultado garantido.
- Limite/direitos: Sem instruções térmicas, de pressão, controle ou operação; sem afirmar compatibilidade de filamento.
- Teste virtual proposto NÃO executado: Registrar material processado versus filamento qualificado como estados distintos em fixture.
- Hipótese NÃO comprovada: Distinguir material extrudado de filamento evita aprovação prematura.

### Woern et al., RepRapable Recyclebot, HardwareX 2018
Fonte primária: https://www.sciencedirect.com/science/article/pii/S2468067218300208

- Conceito: Extrusão modular investigada
- Observação: Artigo primário descreve extrusor de reciclagem com blocos de resfriamento, puxador, medição e bobina; tabela de arquivos CAD indica GPL v3 e repositório OSF.
- Limite/direitos: Consulta do artigo/índice de arquivos; não baixar CAD, firmware, BOM ou replicar projeto. Resultados experimentais não se generalizam.
- Teste virtual proposto NÃO executado: Fixture documental com módulos separados e recibos de qualidade ausentes; estado candidato, nunca print-ready automático.
- Hipótese NÃO comprovada: Separar cadeia e prova de qualidade pode apoiar comparação de arquiteturas.

### Felfil Evo, repositório do fabricante
Fonte primária: https://github.com/CollettivoCocomeri/Felfil-Evo

- Conceito: Extrusor de bancada
- Observação: Repo lista 3D-Model, BOM, Electronics, Guide e License; documentação histórica identifica versão de 2016.
- Limite/direitos: Licença específica da pasta License não confirmada via consulta; referência-only, sem baixar ou copiar.
- Teste virtual proposto NÃO executado: Manifesto fictício com campos CAD/BOM/elétrica presentes mas direitos não verificados; bloquear aquisição.
- Hipótese NÃO comprovada: Metadados separados de direitos podem evitar admissão automática de projeto.

### Felfil Spooler, repositório do fabricante
Fonte primária: https://github.com/CollettivoCocomeri/Spooler

- Conceito: Bobinamento e controle
- Observação: Repo lista modelo 3D, eletrônica e diretório de licença, separado do extrusor.
- Limite/direitos: Texto concreto da licença não acessível na pesquisa; não copiar mecanismos ou eletrônica.
- Teste virtual proposto NÃO executado: Ficha de interface virtual da etapa bobina, com licença pendente e nenhuma atuação.
- Hipótese NÃO comprovada: Módulo separado pode permitir revisão independente de direitos e prova.

### Felfil Filament Recycler, página do fabricante
Fonte primária: https://felfil.com/filament-recycler/

- Conceito: Linha modular desktop
- Observação: Fabricante apresenta triturador, extrusor e etapa de resfriamento/medição/puxamento/bobinamento; afirma controle de diâmetro no conjunto.
- Limite/direitos: Alegação comercial; não presumir que Shredder+ ou versões atuais tenham licença dos repositórios antigos, nem afirmar tolerância física.
- Teste virtual proposto NÃO executado: Simular diâmetro declarado fora de critério laboratorial não especificado; manter hold sem comando.
- Hipótese NÃO comprovada: Recibo de metrologia separado pode evitar aceitar filamento apenas por aparência.

### Filabot Full Recycling Setup
Fonte primária: https://www.filabot.com/products/full-recycling-setup

- Conceito: Comparador industrial comercial
- Observação: Fabricante apresenta módulos para preparação, extrusão, resfriamento e bobinamento e variantes de extrusor.
- Limite/direitos: Referência comercial, licença aberta de CAD/BOM não confirmada; não clonar, comprar ou copiar desenho.
- Teste virtual proposto NÃO executado: Comparar apenas nomes de estágios e estado de documentação; flag proprietário/reference-only.
- Hipótese NÃO comprovada: Distinguir benchmark comercial de projeto aberto pode evitar clonagem indevida.

### Polyformer, repositório Reiten Cheng
Fonte primária: https://github.com/Reiten966/Polyformer

- Conceito: PET tira→filamento
- Observação: Repo mostra BOM, Build Guide, CAD, Electronics, STL e licença GPL-3.0; autor registra fim de suporte no fim de 2025 e incompatibilidade em variante de hardware/firmware.
- Limite/direitos: Sem copiar arquivo, ficha operacional, corte, fiação ou temperatura. Suporte cessado é risco documental, não convite a reparar hardware.
- Teste virtual proposto NÃO executado: Fixture com versão de eletrônica sem correspondência de firmware; registrar bloqueio documental e não ativar.
- Hipótese NÃO comprovada: Verificação de compatibilidade por revisão pode evitar pressupor que arquivos antigos suportam hardware recente.

### OSHWA Polyformer US002136 v1.5
Fonte primária: https://certification.oshwa.org/us002136.html

- Conceito: Direitos Polyformer 1.5
- Observação: Registro independente do projeto identifica v1.5 e GPL-3.0-only nas categorias hardware, software e documentação.
- Limite/direitos: Certificação de abertura não equivale a segurança elétrica/mecânica ou ambiental; não reproduzir marca.
- Teste virtual proposto NÃO executado: Recibo de direitos v1.5 com segurança física pendente separadamente.
- Hipótese NÃO comprovada: Diferenciar certificação de abertura de certificação funcional pode reduzir interpretação incorreta.

### Polyformer, página do autor
Fonte primária: https://www.reiten.design/polyformer

- Conceito: Princípio da tira PET
- Observação: Autor descreve reaproveitamento de garrafas PET por tira contínua e formação/puxamento, distinto de extrusão de flakes.
- Limite/direitos: Somente arquitetura conceitual; não reproduzir ferramenta de corte, cabeça aquecida ou bobinador real.
- Teste virtual proposto NÃO executado: Separar feedstock tira PET confirmado de flakes em modelo de estados abstrato.
- Hipótese NÃO comprovada: Classificar rota de matéria-prima pode impedir alimentar um fluxo com tipo incompatível.

### Recreator3D Mark Series Archive
Fonte primária: https://www.recreator3d.com/s-projects-side-by-side-2

- Conceito: PET variantes MK5/MK6
- Observação: Arquivo do autor distingue gerações incluindo reaproveitamento de componentes de impressora e variantes compactas.
- Limite/direitos: Não desmontar impressora do usuário; não presumir compatibilidade de eletrônica, arquivos ou licenças.
- Teste virtual proposto NÃO executado: Catálogo virtual de variantes separadas, sem partes intercambiáveis por inferência.
- Hipótese NÃO comprovada: Preservar história de versões pode evitar confundir kits.

### Recreator3D MK5Parts, página oficial
Fonte primária: https://www.recreator3d.com/mk5kitender3parts

- Conceito: Documentação MK5
- Observação: Página aponta arquivos principais e STLs da variante MK5; guia e partes são artefatos distintos.
- Limite/direitos: Sem baixar, replicar CAD/partes ou usar no hardware; verificar licença de cada artefato.
- Teste virtual proposto NÃO executado: Ficha que distingue existência de STL de modelo editável e BOM conferido.
- Hipótese NÃO comprovada: Não tratar malha STL como documentação mecânica completa.

### JRT3D Printables MK5Kit, ficha de modelo
Fonte primária: https://media.printables.com/media/prints/179820/pdfs/179820-the-recreator-3d-mk5kit-ender3-diy-3d-printer-filament-from-soda-bottles-71d08048-979c-4862-aed7-d7446299fa06.pdf

- Conceito: Licença e inventário MK5
- Observação: Ficha de 2022 do autor no Printables lista grupos de peças, notas e lista de partes, com CC BY-NC-SA 4.0.
- Limite/direitos: Restrição não comercial específica desta ficha; não confundir com software/hardware open irrestrito, nem aplicar a MK6 ou remix automaticamente. Sem baixar peças.
- Teste virtual proposto NÃO executado: Fixture de licença NC e rota comercial desconhecida: reter e pedir revisão.
- Hipótese NÃO comprovada: Direitos por artefato podem impedir redistribuição indevida.

### PETamentor2, site do autor
Fonte primária: https://petamentor2.com/

- Conceito: PETamentor MK2
- Observação: Autor oferece STL gratuito, arquitetura de fita PET→formação→filamento e separa eletrônica sem programação específica.
- Limite/direitos: Gratuito não é licença de redistribuição; termos concretos não confirmados. Não copiar cutter, circuito ou instruções.
- Teste virtual proposto NÃO executado: Registro referência-only quando arquivo é gratuito mas licença ausente.
- Hipótese NÃO comprovada: Separar preço e direitos evita admitir ativos sem licença.

### PETamentor2, revisão do cortador
Fonte primária: https://petamentor2.com/new-pet-bottle-cutter/

- Conceito: Revisão Samson–Šraitr
- Observação: Autor documenta mudança de projeto com contribuição comunitária e permissão específica do colaborador.
- Limite/direitos: Permissão de inclusão ao autor não é licença geral para terceiros. Sem detalhes geométricos, lâmina ou fabricação.
- Teste virtual proposto NÃO executado: Versionar contribuição e autorizações, sem inferir permissão para redistribuição.
- Hipótese NÃO comprovada: Rastrear direito por contribuição pode evitar confluir revisões.

### ASTM D7611/D7611M-21, escopo
Fonte primária: https://store.astm.org/d7611_d7611m-21.html

- Conceito: Identificação de resina
- Observação: O escopo distingue código de identificação de resina de garantia de reciclagem ou infraestrutura disponível.
- Limite/direitos: Resumo de padrão licenciado, não certificar lote por símbolo nem reproduzir norma.
- Teste virtual proposto NÃO executado: Lote sintético marcado PET mas composição/contaminação desconhecidas: hold.
- Hipótese NÃO comprovada: Identificação alegada distinta de material comprovado reduz aceitação indevida.

### Precious Plastic Academy, Basics of Plastic
Fonte primária: https://onearmy.github.io/academy/plastic/basics

- Conceito: Composição e separação
- Observação: Documentação diferencia famílias e aditivos; misturas podem produzir resultado heterogêneo e frágil.
- Limite/direitos: Nada de teste por chama, processamento de misturas ou parâmetros; apenas lote e classificação documental.
- Teste virtual proposto NÃO executado: Fixture de PLA/PETG/ABS desconhecidos e lotes mistos; rejeitar junção sem evidência.
- Hipótese NÃO comprovada: Manifesto de material pode reduzir mistura por aparência.

### Recycled PLA for 3D Printing, Polymers 2023
Fonte primária: https://www.mdpi.com/2073-4360/15/17/3651

- Conceito: Rastreabilidade e degradação
- Observação: Estudo experimental distingue PLA de origem conhecida e mistura de origens, com evolução de propriedades em ciclos repetidos.
- Limite/direitos: Resultados específicos do estudo; não definir ciclos seguros, mistura ou condições operacionais. Sem copiar corpus.
- Teste virtual proposto NÃO executado: Ficha sintética com número de ciclos e origem desconhecidos; não inferir resistência.
- Hipótese NÃO comprovada: Histórico de lote pode melhorar decisão de revisão sem prometer desempenho.

### NIOSH, Approaches to Safe 3D Printing
Fonte primária: https://www.cdc.gov/niosh/docs/2024-103/

- Conceito: Risco de emissões e controles
- Observação: Guia oficial aborda partículas/compostos e controles em impressão 3D, útil como alerta documental a processos térmicos.
- Limite/direitos: Não é norma específica de extrusor/triturador; nenhuma garantia de ventilação doméstica ou segurança. Avaliação profissional necessária.
- Teste virtual proposto NÃO executado: Ficha virtual de risco de emissão sem avaliação profissional: bloqueio de operação.
- Hipótese NÃO comprovada: Gate de risco independente pode impedir confundir simulação digital com segurança.

### MTE Brasil, NR-12
Fonte primária: https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/norma-regulamentadora-no-12-nr-12/

- Conceito: Segurança de máquinas
- Observação: Página oficial contextualiza proteção na concepção e utilização de máquinas; aplicação concreta exige análise técnica/jurídica vigente.
- Limite/direitos: Não prestar parecer regulatório, dimensionar proteções ou simular sua certificação. Sem atuação real.
- Teste virtual proposto NÃO executado: Estado virtual com proteção/intertravamento documental não comprovados: hold.
- Hipótese NÃO comprovada: Separar checklist de certificação pode preservar limites.

### OSHA eTool Machine Guarding
Fonte primária: https://www.osha.gov/etools/machine-guarding/introduction/general-requirements

- Conceito: Risco de zonas móveis
- Observação: Referência oficial dos EUA descreve perigos de partes móveis e importância de proteção e isolamento para serviço.
- Limite/direitos: Não é norma brasileira nem instrução de manutenção; nenhuma alteração ou desmontagem física.
- Teste virtual proposto NÃO executado: Registro sintético marca risco de movimento e isolamento não verificado; bloquear qualquer ação física.
- Hipótese NÃO comprovada: Revisão de risco explícita pode impedir que um modelo visual acione equipamentos.

## Estado
Artefatos externos não copiados, licença incerta = somente referência. Este suplemento não é desenho detalhado, manual operacional, engenharia certificada, ajuste de equipamento ou treinamento.
