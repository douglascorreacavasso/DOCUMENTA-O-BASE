# PERSUAS V0.2 | candidato neural de qualidade documental
O candidato supervisionado aprende somente para revisão técnica de documentos e
estrutura, jamais mensagens de persuasão, anúncios, conversões, perfis ou
decisões sobre pessoas. Não recebe texto, mídia, metadados ou dados pessoais.
Seis indicadores numéricos agregados [0,1]; os sinais de acessibilidade são
proxies técnicos sintéticos, não conformidade automática com norma.

API isolada: NeuralStore(path, backend_path=None), adicionar(payload), ajustar(),
status(), prever(payload), grafo(), rollback(); benchmark(backend_path=None).
O banco deve ter nome neural-v02.sqlite e ficar no espaço separado dessa bancada.
A gravação aceita só {id, familia, features, rotulo, confirmado:true}. Um ID já
revisado é idempotente se os dados não mudaram, ou rejeitado se conflitante.
Prever aceita somente {familia, features}. O grafo expõe famílias, contagens e
versão sombra, sem IDs de revisão ou valores brutos. Treinos exigem rótulos 0/1
de revisão explícita e mínimo de 10 famílias, 160 eventos e ambos os rótulos em
cada divisão desjunta. Nenhum peso fica ativo em produção e nenhuma decisão muda.

MNEMOS dinâmico e fixo foram realmente executados no Windows com a referência
pública mnemos/mlp_reference.py do commit d647f3024962686d57d00c4e1a635a774af4e355,
Git blob 4129a041542d25306bed1f1905f0b5781dfb7869 e SHA-256
03bbd0a08b8e81b6d0b76f6ae0c940bde8537275ed74a97e4aab5badf32d4a72.
Sem licença definida no README daquele snapshot: não redistribuir a referência
no repositório PERSUAS. Use cópia local autorizada via PERSUAS_MNEMOS_MLP ou
backend_path. O adaptador não executa arquivo diferente do hash fixado; sem
cópia verificada, mantém referência técnica e abstenção neural. O treino
cresce no máximo a 32 neurônios e a escolha é pela validação, não pela reserva.
Foi escolhida a rede fixa de 12 neurônios. A estimativa é sombra e se abstém
quando desconhece família, excede suporte, tem confiança limítrofe, falha
integridade ou perde a comparação. A validação sintética não habilita promoção.

## Evidências
Windows, Python 3.14.3: 768 treino, 256 validação, 320 reserva em famílias
disjuntas. Brier reserva: rede 0,10596188, regra 0,13427250 e referência
estatística 0,12658588; contraprova com rótulos embaralhados 0,22929095.
Rede fixa venceu a dinâmica na validação (0,09212 vs 0,10436). Famílias
de fixture são isoladas, mas compartilham o verificador sintético; não se
afirma generalização documental real, nem que o neural seja superior a um
verificador exato. Repetir no diretório isolado: py -3 prova_neural_v02.py
CAMINHO_DA_REFERENCIA. A saída registra hash de pesos, testes e métricas.

