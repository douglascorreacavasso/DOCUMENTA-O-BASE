# 57 — RIP Studio | arquitetura unificada

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="imagens-dos-programas/43%20-%20RIP%20-%20R%C3%A9plica%20de%20Imagem%20de%20Programas/D43-I00%20-%20ICONE%20oficial%20-%20RIP%20-%20R%C3%A9plica%20de%20Imagem%20de%20Programas.png" width="56" align="left"> Ícone oficial: documento 2026 — recorte do logo image86.png.  
> Tela principal: [D43-I01 - TELA prototipo - tela_01_inicio - Início - Programas observa](imagens-dos-programas/43%20-%20RIP%20-%20R%C3%A9plica%20de%20Imagem%20de%20Programas/D43-I01%20-%20TELA%20prototipo%20-%20tela_01_inicio%20-%20In%C3%ADcio%20-%20Programas%20observados%20-%20Lista%20os%204%20programas.jpg)  
> Pasta de imagens: [43 - RIP - Réplica de Imagem de Programas](imagens-dos-programas/43%20-%20RIP%20-%20R%C3%A9plica%20de%20Imagem%20de%20Programas/LEIA-ME.md) · 17 imagens.


**Autor:** Douglas Corrêa Cavasso · **Versão observada:** 0.1.0-alpha.1 · **Revisão documental:** 15/12/2026.

[Repositório independente](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada) · [Commit de fundação](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/commit/f70ed188431c83fc6ad5a8ffb2f6198accc20260) · [RIP original nº 43](https://github.com/douglascorreacavasso/RIP---replica-imagem-programas).

## 1. Objetivo e identidade
Ambiente local desktop para criação de programas, automação, lógica visual, reconstrução autorizada de interfaces e ensino. A nova arquitetura não substitui automaticamente o RIP original e não implica fusão com HIP. O ícone, a marca SVG e o PNG estão na árvore do novo projeto; não são capturas de execução.

## 2. Quatro pilares
| Pilar | Base observada | Próxima validação |
|---|---|---|
| Foto e vídeo | Referência local e marcação manual, células de layout e HTML estático | OCR, segmentação, rastreamento temporal e fidelidade com referências autorizadas |
| Pasta, programa e navegador | Inventário de metadados; extensão MV3 com seletor explícito e retângulo | Análise de fontes autorizadas, múltiplos elementos, estados e teste real da extensão |
| Construção do zero | IR rip-project/1, DAG determinístico, células e exportação HTML | Editor gráfico tipado, persistência, AST, depuração e execução isolada |
| Academia e VS Code | Catálogo histórico de 56 entradas e roteiro comum | Sincronizar com índice de 57; tutoriais específicos por commit, exercícios e verificação |

## 3. Arquitetura
Electron, interface, núcleo JavaScript, catálogo e adaptadores. A arquitetura lista 25 estúdios (automação, lógica, código, interfaces, mimetismo, inspeção, engenharia, componentes, aplicações, IA, redes neurais, grafos, dados, integrações, matemática, simulações, testes, depuração, arquitetura, segurança, otimização, documentação, ensino e distribuição), com 24 motores alvo. Entradas de catálogo não comprovam implementação. O DAG valida portas, ciclos e valores finitos; permite rascunho incompleto sem autorizar execução. Não há conversão automática bidirecional código/blocos nem persistência robusta comprovada.

## 4. Evidência disponível
O [registro de homologação](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/blob/f70ed188431c83fc6ad5a8ffb2f6198accc20260/documentos/HOMOLOGACAO.md) e o [JSON de evidências](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/blob/f70ed188431c83fc6ad5a8ffb2f6198accc20260/documentos/evidencias-core.json) registram 24 casos de núcleo aprovados em V8 isolado: operações, tipagem, ordem topológica, entradas inválidas, geometria, HTML escapado, captura web e roundtrip. Esta revisão central leu os registros; não reexecutou os casos. Node CLI, Electron, navegador real, GPU, treinamento, instalação e captura real não foram confirmados por esse registro.

## 5. Instalação e segurança
Em ambiente de desenvolvimento autorizado: npm install, npm test, npm start. A receita npm run dist é candidata; não há instalador homologado no commit. Restringir execução de código importado, preservar originais e dados, respeitar autorização e licenças. Não coletar sessões, senhas ou dados ocultos de terceiros. Validar isolamento do renderer, dependências, permissões e persistência antes de produção.

## 6. Prioridades PTSA
1. Reproduzir testes do núcleo em Node e registrar CI e versões.
2. Validar roundtrip e recuperação de projetos; editor e extensão em ambiente controlado.
3. Medir reconstrução de layout e fluxo de automação em fixtures autorizadas; separar hipóteses de resultados.
4. Validar contratos HIP, MRC, CIS, OTA, OCROTA e VOTRA independentemente; não declarar integração sem execução.
5. Gerar instalador único por plataforma e testar instalação limpa, atualização, preservação e rollback; capturas reais.
6. Sincronizar a academia com o catálogo central versionado. Não declarar superioridade sem benchmarks equivalentes.

## 7. Fontes técnicas individuais
- [Arquitetura](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/blob/f70ed188431c83fc6ad5a8ffb2f6198accc20260/documentos/ARQUITETURA.md)
- [Manual](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/blob/f70ed188431c83fc6ad5a8ffb2f6198accc20260/documentos/MANUAL.md)
- [Catálogo de células](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/blob/f70ed188431c83fc6ad5a8ffb2f6198accc20260/documentos/CELULAS.md)
- [Roadmap](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/blob/f70ed188431c83fc6ad5a8ffb2f6198accc20260/documentos/ROADMAP.md)
- [README](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/blob/f70ed188431c83fc6ad5a8ffb2f6198accc20260/README.md)
- [Norma universal](PROTOCOLO.md) · [PTSA](PTSA_PROTOCOLO_V1.0.md)

**Estado:** alpha documentada, não homologada. Word individual e capturas atuais pendentes. A numeração nº 57 é uma decisão editorial desta revisão, sem renumerar o acervo.

## 8. Atualização alpha.2 — 15/12/2026
[HEAD c7c0e97](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/commit/c7c0e97e6cdd513d27facd08fcceb7af975bda63) e [README fixado](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/blob/c7c0e97e6cdd513d27facd08fcceb7af975bda63/README.md): versão corrente declarada **0.1.1-alpha.2**, editor gráfico experimental com ligações, arraste e layout salvo, 21 tipos escalares, exportação JS de DAG, simulação de cenários e memória opcional de totais. Não executa código arbitrário; Electron, extensão, paridade n8n e instalador continuam sem homologação. Academia ainda indica 56 entradas. [Histórico recente](atualizacoes/2026-12-15/revisao-integral/57%20-%20RIP-STUDIO-Planejamento-da-arquitetura-unificada.md). Os dados da seção inicial são históricos da alpha.1; esta coleta não reexecutou testes.

## Melhorias novas (22/12/2026)

Estas listas somam às anteriores desta ficha; nada foi apagado.

### Do inventário v2, item 48

1. Fundir RIP---replica-imagem-programas neste repositório e apagar o duplicado. Por quê: pedido direto
2. Manual do código: como cada módulo funciona e onde editar. Por quê: pedido direto: o Doug quer editar ele mesmo
3. Homologar a alpha
4. Unificar com o CIS. Por quê: propósito parecido
5. Tema claro/escuro
6. Grafo de aprendizado ligado ao MNEMOS/Nerael (registrar acertos, erros e decisões do usuário). Por quê: sem memória o programa não melhora com o uso e não alimenta o Nerael
7. Capturas de tela atualizadas no README. Por quê: quem chega ao repositório não vê o programa
8. Acessibilidade: navegação por teclado, contraste e tamanho de fonte ajustável. Por quê: amplia quem consegue usar e evita retrabalho depois

### Da análise da estrutura do código

1. **Média.** Exportar o grafo próprio no formato do MNEMOS. Por quê: É a única parte do pedido do grafo que falta aqui.
2. **Média.** Quebrar as linhas muito longas de src/core. Por quê: Você quer editar o código; 29 linhas passam de 400 letras.
3. **Baixa.** Apagar o repositório antigo RIP---replica-imagem-programas, se você aprovar. Por quê: Tem só um README e um script; o programa está no RIP Studio.


## 24/12/2026 — análise exploratória R1


**Origem:** Limites 500/100 e truncamentos de história/índice já constam em HEAD local 1185a99d038a7769a0416647387acaa491a52fa8; fonte posterior pinada contém mesmas linhas, outras diferenças não atribuídas.

**Alteração:** Paginação todas as conclusões de análise de projeto e lint (UI), preservando plano integral na sessão. Motor real 705 achados, sem aplicar. Operação apply mantém confirmação e backup.

**Limites e pendências:** Analisador nativo + helper e sintaxe JS homologados; Electron UI ainda não reexecutada. Cap 4000 no índice de biblioteca e 200 eventos histórico mantidos: são também utilizados para acesso de pasta; mudança exige migração privada específica. Limites 10 mil itens/15 MB e caminhos protegidos permanecem.

**Documento correspondente:** 57 - RIP-Studio.md; 43 - RIP---replica-imagem-programas.docx

**Provas:** 5/5; arquivos originais conferidos pelo SHA256 e intactos. Diagnóstico não é homologação operacional, nem autorização para aplicar alterações reais.

Ver código e provas em https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/tree/333da4344d3672c5b92681f8d24308ab778e54d9/documentos/candidatos/ANALISE-EXPLORATORIA-R1. A candidata não substitui instalação, banco ou branch principal. Observações, hipóteses, testes e confirmação ficam distintos; nenhuma promoção ou pesos operacionais alterados.

