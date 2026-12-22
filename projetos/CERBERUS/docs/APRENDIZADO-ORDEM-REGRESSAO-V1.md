# CERBERUS — Ordem experimental de regressões funcionais

No Studio local, abra a primeira bancada e selecione **Ordem de regressão
funcional (experimental)**. O manifesto informa o ID do projeto, a família
(geometria, persistência ou monitoramento) e os controles obrigatórios.
A seleção afeta **somente a ordem**. Todos os controles selecionados são
tentados mesmo após falha. O CERBERUS mantém os validadores e o portão
originais; uma checagem não executada continua não executada.

Exemplo de manifesto (substitua pelos seus arquivos):

    {"project":"oficina","family":"geometria","controls":[
      {"type":"metrics","values":["/local/metricas.json",100,5]},
      {"type":"mesh","values":["/local/modelo.obj",1,"não"]},
      {"type":"persistence","values":["/local/backup.sqlite"]}
    ]}

São permitidos somente os três validadores funcionais acima. Não há
execução de código externo, comunicação de rede, pentest, autoaprovação ou
liberação. O Studio continua exigindo sua sessão local. Os relatórios
continuam no histórico nativo do CERBERUS.

As ordens disponíveis são original do manifesto, frequência geral de
falha e frequência por família. O modelo usa uma contagem suavizada da
última observação elegível por outro projeto em até 96 registros, requer
três projetos para mover um controle, conserva os lugares de controles
sem suporte e não trata pendência como aprovação. A frequência descreve
somente falhas observadas nos testes executados; não é probabilidade
de segurança, conformidade integral ou generalização a outra família.

## Benchmark do piloto

Arquivos sintéticos OBJ, SQLite e métricas alimentam os validadores reais.
Oito projetos anteriores ajustam a ordem; seis projetos novos são
avaliados sem registrar os resultados reservados. Métrica: número de
controles até a primeira **falha efetivamente observada**, sem economizar
controles ao final. Ordens original e histórica geral: 9 controles
acumulados para chegar às seis primeiras falhas (mediana 1,5).
Ordem contextual: 6 controles (mediana 1). Todos os seis casos ficaram
reprovados e todas as pendências finais foram preservadas em cada
comparação. É teste projetado para duas famílias, não evidência de
ganho em projetos de uso nem medição de tempo de execução.
