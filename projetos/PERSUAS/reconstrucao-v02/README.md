# PERSUAS V0.2 — Pesquisa e auditoria técnica

Implementação Windows isolada da V0.1 e do legado V0.6. O programa trabalha com documentos, acessibilidade estática e evidência agregada. Não coleta informações de pessoas, não otimiza conversão/engajamento e não publica conteúdo.

## Executar

Na pasta V0.2, com Python/Tk no Windows:

    py -3.14 -B persuas_v02.py

Acione **Abrir bancadas técnicas V0.2**. Os botões de fixture só carregam material sintético do repositório. O app não escreve no instalador do HIP, CIS, MRC, MNEMOS ou MOTRIZ. O backend neural externo exige arquivo verificado via variável `PERSUAS_MNEMOS_MLP`; sem ele, as regras técnicas permanecem disponíveis. Não inclua a fonte de terceiro sem licença declarada.

## Migração reversível

    py -3.14 -B persuas_v02.py --migrar-fonte C:\copia-da-v01\persuas.sqlite --db C:\perfil-de-teste\persuas-v02.sqlite
    py -3.14 -B persuas_v02.py --db C:\perfil-de-teste\persuas-v02.sqlite

O primeiro comando copia pela API de backup SQLite, cria schema 2 no arquivo temporário, valida integridade e publica com criação exclusiva. Recusa destino existente ou igual à origem. A versão anterior não é escrita: rollback significa voltar a abri-la, preservando a cópia V0.2 para auditoria. A prova com lote e revisão V0.1 sintéticos comparou o SHA do arquivo original antes/depois. Nesta estação não existia banco padrão V0.1; nenhum dado pessoal foi necessário para o teste.

## O que a V0.2 acrescenta

| Mesa | Saída real |
|---|---|
| Pré-registro | Objetivo do catálogo técnico, desenho, unidade, tamanho pretendido, efeito mínimo, versões e selo local. Depois do selo, outro desenho exige ID novo. Não comprova registro externo nem cronologia da coleta. |
| Consistência | Matriz de unidades, faltantes, duplicatas idênticas/conflitantes, limites e pares A/B. Não corrige a fonte nem imputa dados. |
| Cenário sintético | Cenário agregado declarado sintético, diferença estratificada, incerteza, verificação de desequilíbrio e placebo; abstenção se os requisitos não forem satisfeitos. Não interpreta causalidade de dados reais. |
| Qualidade comparada | Arquivos HTML/TXT locais, checks de rótulo/links/estrutura e fidelidade estrutural. Não executa JavaScript ou CSS e não certifica acessibilidade. |
| Variância e deriva | Taxas e variância binária descritiva; comparação por períodos e alertas com efeito mínimo e multiplicidade. Não estima as causas da mudança. |
| Histórico e versões | Data UTC, hash, versão e selo dos planos, com eventos no SQLite migrado. |
| Integrações e provas | Registra identidade, estado declarado e hash do log; a interface não executa scripts importados e um hash não atesta execução. |
| Neural | Feedback técnico confirmado, treino em sombra, checkpoint e rollback; nunca promove ou toma decisão editorial automaticamente. Sem backend verificado, a regra de referência continua disponível. |

A janela anterior conserva as sete mesas: painel, cadastro agregado, comparação A/B, revisão HTML/texto, grafo, calibração e exportação/rollback. Este é um novo conjunto técnico; não implica equivalência com as 27 telas antigas.

## Validação

    py -3.14 -B prova_persuas.py
    py -3.14 -B prova_persuas.py --gui
    py -3.14 -B prova_v02.py
    py -3.14 -B prova_v02.py --gui
    py -3.14 -B prova_estatistica_v02.py
    py -3.14 -B -m unittest -v prova_qualidade_v02

O benchmark neural usa registros sintéticos de qualidade técnica e reserva por família de documento. Os números desse controle não demonstram generalização a documentos reais. Produção da interface não muda com a saída neural. Logs de verificação são de execução local sem carregar arquivos de pessoas.

## Auxiliares reais no Windows

- **HIP Alpha10:** análise estática da ajuda HTML da versão V0.2, com trilha de botão para JS. Não vê a Tk nem prova que o clique produziu efeito.
- **CIS:** comparação de PNGs sintéticos, controle 0% e 5,8521% ao remover área; diário de aprendizagem real isolado, três eventos. Não equivale a auditoria visual via navegador nem corrige alinhamento.
- **MRC:** quatro regras em dados falsos, descoberta 290/reserva 190; taxa do subconjunto 85,71% ante 51,05% da referência na reserva. API interna e binária, não prova causalidade.
- **MOTRIZ:** exercício nativo do `ui.js` em micro-repo e banco descartável: uma análise e um reuso, nenhum motor importado executado. HTML não entra no índice. Nenhuma leitura do acervo real.
- **MNEMOS:** treino SGD nativo em 180 eventos sintéticos (60 treino) em banco temporário. O MLP de referência é prova separada; não significa treino sobre material editorial real.
- **Estatística e qualidade:** provas independentes e logs preservados no diretório de evidências. A fixture editorial de controle apresentou 0 achados e a versão adversa sintética 9; auditoria parcial e não certificação.

## Limites de distribuição

Candidato inicial para Windows 64 bits. O código de empacotamento é separado da instalação do usuário. V0.1, V0.6, bancos/perfis e configuradores antigos permanecem intactos. Atualizador, assinatura e validação em segundo computador não fazem parte desta rodada.

## Testes e resultado neural

Janela Windows: 7/7 mesas V0.1 mantidas, 8/8 novas mesas acionadas. Testes automatizados: 9/9 legado, 6/6 integração da V0.2, 14/14 estatística, 7/7 auditoria documental e 3/3 MLP. Há duas capturas próprias: Qualidade comparada e Neural em sombra. Os diálogos de seleção foram direcionados a fixtures, não homologados manualmente.

O MLP MNEMOS de referência está fixado no commit d647f3024962686d57d00c4e1a635a774af4e355, blob Git 4129a041542d25306bed1f1905f0b5781dfb7869. Use apenas uma cópia local autorizada com SHA-256 esperado 03bbd0a08b8e81b6d0b76f6ae0c940bde8537275ed74a97e4aab5badf32d4a72. O pacote não inclui o arquivo upstream (licença não declarada). Configure a variável antes de iniciar:

    $env:PERSUAS_MNEMOS_MLP = 'C:\arquivo-local-verificado\mnemos_reference_local.py'
    py -3.14 -B persuas_v02.py

No benchmark sintético por famílias, Brier do MLP 0,10596, regra 0,13427, estatístico 0,12659 (320 casos na reserva), menor é melhor. O MLP fixo de 12 neurônios venceu o expansível na validação; nenhum modelo foi promovido. Sob mudança sintética do critério (126/320 rótulos modificados sem ajuste no holdout), o MLP congelado perdeu para o estatístico anterior (0,31361 contra 0,29647). O controle de rótulos embaralhados também piorou (0,22929). Portanto, permanece em sombra, com abstenção/fallback e rollback de pesos. Na GUI real, foi executado um treino em base temporária de 432 revisões sintéticas e depois revertido, preservando as revisões. Nenhum dado de produção foi treinado ou publicado.

Na fixture estatística, a diferença estratificada foi de +15,19 pontos percentuais (IC95% aproximado +11,75 a +18,56), placebo dentro da margem declarada, SRM não detectado. O cenário é fabricado para validar a lógica, não sustenta alegação causal em operação.

São **15 mesas técnicas verificadas, sete anteriores e oito novas**. As demais 12 da referência de 27 não foram recriadas nem homologadas, e não se assume equivalência nominal com as telas legadas. Ainda faltam validação manual, DPI/acessibilidade de interface e teste em segundo PC.

### Pacote Windows candidato

PyInstaller 6.22.3 + Inno Setup: compilação concluída nesta estação. O EXE empacotado respondeu ao diagnóstico headless com schema 2 e perfil real não usado. Candidato local de 11.966.267 bytes, SHA-256 0F010F22B6BE33568F783A84648565E60291A62E991BD549B71A5FB14D5C09A8. A primeira compilação falhou porque recursos relativos foram resolvidos pela pasta do .spec; corrigidos com caminhos absolutos, sem apagar a tentativa anterior. O candidato usa identificador e perfil próprios, não inclui backend externo, não é assinado e não deve substituir instalações existentes. O diagnóstico headless não equivale a executar a instalação; a prova isolada deve ser registrada separadamente antes de considerar homologação ou redistribuição.

Em QA isolado, o Setup foi executado silenciosamente em destino novo, o EXE instalado respondeu ao diagnóstico schema 2 e a desinstalação removeu somente o candidato. O resultado está em `evidencias-v02/instalador-qa-headless.json`. A interface foi exercitada a partir do código no mesmo Windows; não confundir com a GUI do EXE instalado, não testada nesta prova headless. O EXE não foi enviado ao repositório; qualquer distribuição posterior deve preservar os avisos do runtime e passar assinatura, validação ampliada e atualização.

**QA adicional da GUI empacotada concluído:** depois da prova headless, foi repetida a instalação em destino e perfil de QA novos. O EXE instalado montou as 7 abas editoriais e 8 abas de pesquisa, rodou as fixtures estatística/deriva/qualidade e verificou a presença da mesa Neural. Rodou primeiro sem o backend (fallback), depois com a referência local externa (backend identificado, sem modelo treinado neste perfil novo). A prova encerrou normalmente e desinstalou somente o candidato de QA. A prova de treino neural completo pela GUI foi realizada separadamente a partir do código-fonte Windows, não confundida com este teste de instalação. Consulte `evidencias-v02/instalador-qa-gui.json`. O instalador continua candidato, sem assinatura, update ou homologação em segundo computador.

A reserva do benchmark publicado fica fixa e isolada por famílias. Na bancada, um novo treino com revisões adicionais gera um novo snapshot e recalcula a divisão por família, guardada com o modelo; isso não substitui uma reserva externa congelada para comparar versões em produção.
