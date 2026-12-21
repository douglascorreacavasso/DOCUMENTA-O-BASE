# CERBERUS Studio — Motor Universal de Validação

> **Revisão de 21/12/2026 — identidade visual e telas reais**  
> <img src="../../imagens-dos-programas/INV85%20-%20CERBERUS/INV85-I00%20-%20ICONE%20oficial%20%28novo%2C%2021-12-2026%29%20-%20CERBERUS.png" width="56" align="left"> Ícone oficial: criado 21/12/2026 — não havia ícone no documento nem no repositório.  
> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  
> Pasta de imagens: [INV85 - CERBERUS](../../imagens-dos-programas/INV85%20-%20CERBERUS/LEIA-ME.md) · 0 imagens.
>
> Nota: Ícone provisório: a ficha do motor diz que existe ícone original (escudo com três cabeças geométricas (vermelho, dourado, ciano)) no pacote local, fora do repositório. O ícone desta pasta segue a paleta oficial do motor e deve ser trocado pelo original quando o pacote for copiado para cá.


**Autor e direção:** Douglas Corrêa Cavasso | **Data:** 17/12/2026 | **Prioridade:** altíssima | **Modalidade:** desktop local, Windows x64 alvo; desenvolvimento Linux. **Versão de referência:** 0.3.0, pacote local candidato, não homologado.
**Repositório pretendido:** `CERBERUS-Validacao-Universal`. Consulta à conta e ao nome exato em 17/12 não encontrou repositório acessível (404). A conexão atual não oferece operação de criação de repositório. Não afirmar publicação do código ou instalador até verificação.

## Objetivo e limites
Motor independente de qualidade para todo o portfólio: descobrir falhas, reproduzir, testar, comparar versões, preservar evidências e bloquear regressões. O [PTSA v1.0](../../PTSA_PROTOCOLO_V1.0.md) define o procedimento; CERBERUS executa e comprova partes dele, sem substituí-lo. Seguir também o [Protocolo Universal](../../PROTOCOLO.md). Nenhuma execução em produção, dados reais ou alvos sem autorização. Não confundir casos de teste com ciclos PTSA, nem ausência de falha observada com correção universal.

## Arquitetura
Três motores: Vigilância (investigação), Resistência (estresse), Integridade (regressão e governança). Núcleo Python, CLI, GUI Tk legada preservada, Studio HTML/CSS/JS servido localmente em loopback, SQLite e relatórios JSON/HTML. Separar dados de binários, manter versões, backups, logs e evidências com hash. Adaptadores com contrato de capacidades, entradas e saídas; ferramentas externas por processos isolados, limites de CPU/RAM/tempo, sem rede por padrão, dependências e licenças auditadas. Sem executar código importado automaticamente.
Fluxo: importar alvo autorizado → inventário e baseline → plano e critérios → execução isolada → reprodução e comparação → evidências → portões PTSA → revisão → candidato aprovado, reprovado ou inconclusivo → memória de defeitos e teste permanente → nova rodada. Portões G0 escopo, G1 reprodução/benefício, G2 correção, G3 regressão, G4 segurança/qualidade, G5 auditoria, G6 integração. Obrigatório não executado bloqueia aprovação; N/A exige justificativa. Independência real da revisão deve ser declarada.

## Bancadas (estado de referência 0.3.0, conforme relatório local anterior)
| Nº | Bancada | Estado |
|---:|---|---|
|01|Central de comando|Inicial operacional|
|02|Importação de projetos|Inicial operacional|
|03|Anatomia|Parcial|
|04|Testes funcionais|Importação JUnit|
|05|Regressão|Comparação de arquivos|
|06|Estresse|Autoteste JSON, não alvo|
|07|Interface|Importação de resultados|
|08|Instalação|Inspeção ZIP/CRC, não instalação|
|09|Integração|JSON Schema|
|10|APIs|Estrutura OpenAPI|
|11|Segurança|Planejado|
|12|Desempenho|Análise de latência/erros importados|
|13|Persistência|Integridade SQLite|
|14|Compatibilidade|Ambiente local|
|15|Falhas|Parcial|
|16|Comparador visual|Comparação PNG|
|17|3D|Trimesh/NumPy: faces, componentes, fechamento; colisão dinâmica pendente|
|18|IA|Planejado|
|19|Longa duração|Planejado|
|20|Memória de defeitos|Inicial operacional|
|21|PTSA|Parcial; mapear norma original|
|22|Evidências|Inicial operacional|
|23|Releases|Gate parcial, sem homologação|
|24|Rollback|Comparação de backup; restauração não testada|
|25|Modo aula|Parcial|
|26|Relatórios|JSON/HTML inicial|

## Pesquisa e composição tecnológica
Referências de interface: [ReportPortal UI](https://github.com/reportportal/service-ui), [Allure](https://github.com/allure-framework/allure3), [k6 Studio](https://github.com/grafana/k6-studio), Kiwi TCMS, Testkube. Mimetismo da organização, não alegar incorporação de código. Revisar licença e dependências por versão antes de mesclar.
- Funcional: Pytest, Hypothesis, Coverage.py, Mutmut, Robot Framework.
- APIs: RESTler, Schemathesis, Pact, Hurl; contratos, estados e respostas.
- Interface: Playwright, pywinauto, Appium, axe-core, Pixelmatch, reg-suit.
- Desempenho: k6, Locust, OpenTelemetry, psutil; métricas repetíveis.
- Segurança defensiva autorizada: OWASP ZAP, OSV-Scanner, Trivy, Syft; Atheris/AFL++ em sandbox.
- 3D e audiovisual: Trimesh, Open3D, Blender, FFmpeg; avaliar colisões e continuidade temporal.
- IA: Promptfoo, DeepEval, LM Evaluation Harness; métricas por tarefa.
- Instalação e ambientes: QEMU, Windows Sandbox, openQA, Testcontainers; snapshots e limpeza.
- Outras fontes: [Apache JMeter](https://jmeter.apache.org/), [Diffoscope](https://diffoscope.org/), [KDiff3](https://invent.kde.org/sdk/kdiff3), [Valgrind](https://valgrind.org/), [LLVM libFuzzer](https://llvm.org/docs/LibFuzzer.html), [TLA+](https://docs.tlapl.us/), [NIST SSDF](https://csrc.nist.gov/projects/ssdf), CycloneDX e SLSA. Integrações candidatas, não implementadas integralmente.

## Identidade
Escudo com três cabeças geométricas: vermelho #FB777E (Vigilância), dourado #F0C16E (Resistência), ciano #65D8E9 (Integridade). Fundo #0B1018, painéis #121C29, bordas #26374B, verde #68D6A3, texto #E8F0FA. Ícone SVG/PNG/ICO preservado no pacote local; 26 abas navegáveis com menu pesquisável e formulários especializados.

## Integrações prioritárias
ORIGAMI: passos 20/21 do barco, interpenetração, máscaras; XODÓ: membros desconectados e física; PLAYER/Studio Games: colisão, render, exportação; MYSITE: responsividade; ORFEU: pistas e áudio; CAIN/MNEMOS: persistência e aprendizagem; OTA/OCROTA/VOTRA: geometria e profundidade; Infinity/RIP: agentes, automações e contratos; OBase: evidências e documentação. Não foram testados esses programas nesta referência.

## Evidência e distribuição
Relatório anterior 0.3.0: 33 testes aprovados, 1 opcional ignorado, 10.000 casos de autoteste JSON, 26 abas navegadas, oito validadores acionados por interface, cobertura geral de linhas 61%. São resultados relatados do pacote local, não CI GitHub ou certificação. Windows, instalador único e execução isolada do alvo pendentes. Código, documentação detalhada, imagens e ícone no ZIP local; não disponíveis aqui até transferência verificada.
Entrada candidata: `python -m cerberus.studio`, Python 3.11 recomendado; dependências opcionais em requirements-engines.txt. Testes: `python -m pytest -q`. Receitas Windows em windows/. Raiz futura: index.html vitrine desktop, README, manifesto, fonte, docs, assets, testes, receitas; release apenas com instalador real e hash. Sem link fictício de download.

## Roadmap e aceitação
0.4: executor controlado com limites, isolamento comprovado e gates PTSA; 0.5: colisões e autointerseções; 0.6: automação desktop e instalação Windows; 0.7: APIs; 0.8: carga/monitoramento; 0.9: IA/segurança; 0.10: memória de defeitos; 0.11: PTSA integral; 1.0: homologação, instalador e rollback. Preservar 0.3.0, verificar baseline, testar alterações e regressões, registrar bloqueios e publicar código candidato em branch/PR quando houver repositório. Nenhum motor pendente pode ser descrito como completo. Não publicar release de produção sem instalação real e revisão.
