# 57 — RIP Studio | arquitetura unificada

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


## Trilha paralela de percepção — R16–R18 (17/12/2026)
A branch candidata `ptsa/percepcao-r01-20261216` dos três motores é distinta da trilha `ptsa/visao-20261215` de 30 rodadas acima. Não somar percentuais ou presumir convergência. R16: treinamento incremental PyTorch de pequeno classificador revisado, pesos JSON e rollback; testes sintéticos nativos aprovados. R17: SDK `perception.rpc.v1`, nove operações no total e HTTP autenticado em loopback; testes nativos aprovados. R18: [New-API PR #2](https://github.com/douglascorreacavasso/New-API/pull/2) conecta três serviços fixados por SHA e quatro operações, [teste aprovado](https://github.com/douglascorreacavasso/New-API/actions/runs/50053740017). [CIS PR #2](https://github.com/douglascorreacavasso/CIS/pull/2): comparação opcional OTA, preservando métricas próprias e fallback; [teste nativo aprovado](https://github.com/douglascorreacavasso/CIS/actions/runs/50053777382). [RIP Studio PR #1](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/pull/1): cliente Node de detecção de regiões, ainda sem ligação UI/IPC; [teste](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/actions/runs/50053812642) em execução na consulta. Integrações candidatas, não releases. Compartilhamento automático de experiências, demais consumidores, convergência das branches, instalação Windows e homologação real continuam pendentes.


## R19–R20 — conciliação das trilhas e candidato de homologação
As 20 rodadas desta trilha receberam código. A convergência das duas histórias foi registrada em commits com dois pais, preservando as branches de origem, sem merge em main:
- [OTA](https://github.com/douglascorreacavasso/OTA/commit/99ee1e1a63238aa1937b9e65790381cdd9e1e8af): 85 caminhos importados da visão, sem conflitos. [SDK e stress de 100 chamadas](https://github.com/douglascorreacavasso/OTA/actions/runs/50060057974) aprovado; [instalador](https://github.com/douglascorreacavasso/OTA/actions/runs/50060058027) aguardando conclusão.
- [OCROTA](https://github.com/douglascorreacavasso/OCROTA/commit/a6156b3dee1a1511656d94ceee77ef635467f6f0): 85 caminhos importados e conflito de CI conciliado. [SDK e stress](https://github.com/douglascorreacavasso/OCROTA/actions/runs/50060203545) aprovado. [Regressão inicial](https://github.com/douglascorreacavasso/OCROTA/actions/runs/50060203421) falhou em dois testes Tk sem DISPLAY; [correção Xvfb](https://github.com/douglascorreacavasso/OCROTA/commit/fa588e036782e6b1220c4aa8c75fca7a76ecf3af) sem remover testes; [revalidação](https://github.com/douglascorreacavasso/OCROTA/actions/runs/50060565535) e [instalador](https://github.com/douglascorreacavasso/OCROTA/actions/runs/50060565460) pendentes na consulta.
- [VOTRA](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/commit/8de8064189e3db5d4ed72ce90cc4d367725fc008): 85 caminhos importados sem conflito. [SDK e stress](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/actions/runs/50060312816), [Open3D](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/actions/runs/50060303929) e MediaPipe aprovados no escopo testado; [instalador](https://github.com/douglascorreacavasso/VOTRA-Vis-o-ptica-Tridimensional-em-Rob-s-e-Ambientes/actions/runs/50060303811) aguardando conclusão.
- [New-API](https://github.com/douglascorreacavasso/New-API/commit/97ce5c9f3e6e03817839000cb5d0e02b83ca242c): [teste das nove operações](https://github.com/douglascorreacavasso/New-API/actions/runs/50060450323) aprovado contra os três serviços convergentes (OCROTA antes da correção exclusiva do CI).
- [CIS](https://github.com/douglascorreacavasso/CIS/actions/runs/50053777382) e [RIP Studio](https://github.com/douglascorreacavasso/RIP-STUDIO-Planejamento-da-arquitetura-unificada/actions/runs/50053812642): integrações R18 aprovadas; regressão geral do CIS e smoke Windows do RIP aprovados nos seus commits candidatos.
R19: métricas p50/p95 e throughput em CPU/HTTP local, não prova tempo real, consumo de VRAM ou hardware. R20: SDK incorporado ao manifesto de ferramentas nativas e teste do executável instalado; não é homologação concluída. Permanecem dados reais, calibração física, reconstrução densa CUDA, textura AliceVision, SLAM completo, SAM2, integração das interfaces e consumidores, exportação controlada de experiências, atualização/rollback de instalação e revisão de licenças/assinaturas. Não promover main sem gate completo. Não publicar dados privados.
