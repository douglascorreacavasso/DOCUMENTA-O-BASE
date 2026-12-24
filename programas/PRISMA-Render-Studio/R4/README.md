# PRISMA R4 — Cache de render minimizado (candidato)
 
 Base nativa R3 pinada em 933d2582bf65b512dda3209da01d5206c0b7471c (local_render.py SHA256 18622067fc3b5f30c410c1854adad5ca2003485c1e320f4a4b7012d80f191a03). R4 usa o worker, progresso, subprocesso, cancelamento e download verificado de R3, substituindo exclusivamente o gerador/encoder para animação visual sintética **silenciosa**. Nenhuma mídia externa, áudio, GPU, CSS, modelo 3D ou arquivo pessoal é lido ou gerado. Candidate em pasta separada; não substitui a R3.
 
 ## Contrato de uso local
 
 Python 3.12, FFmpeg e ffprobe locais, Linux. O operador escolhe um diretório exclusivo com permissões 0700 e mantém a mesma quota configurada para todos os clientes desse cache. Exemplo de API Python para futuros adaptadores ORIGAMI/CIS:
 
     from render_cache import Gateway, digest
     source = {"shape":"tile","seed":7,"palette":"ocean"}
     ticket = {
       "schema":"prisma.silent-render-ticket/1",
       "program":"origami-demo",
       "source":source,
       "source_sha256":digest(source),
       "params":{"width":320,"height":180,"fps":12,"seconds":1,"crf":23}
     }
     with Gateway("./cache-privado") as cache:
         r = cache.render_or_reuse(ticket)
         preview = cache.candidate_bytes(r["key"])  # revisão explícita, não reutilização aprovada
         # Só após aprovação humana real da prévia:
         # cache.approve(r["key"], r["receipt"]["sha256"], confirmed=True)
         # video = cache.approved_bytes(r["key"])
 
 Os programas origami-demo, cis-demo e prisma-demo são IDs de demonstração permitidos, não autenticação. Os descritores são estritamente sintéticos, sem caminho, URL, comandos, dados privados ou arquivos arbitrários; não é integração real com os programas. A chave inclui a origem do programa, SHA do descritor canônico, parâmetros, versão do gateway, hash das fontes R3/R4, versões/binaries FFmpeg/ffprobe. Mudança exige nova chave e nova aprovação. Uma saída candidata é verificada por ffprobe e decodificação completa, recebe SHA e é gravada atomicamente. Apenas a aprovação explícita de SHA da saída e do manifesto habilita a reutilização. O cache aprova o conteúdo, não a qualidade estética de qualquer resultado sem revisão humana.
 
 A entrada aprovada é lida e comparada com SHA e tamanho, sem novo encode/probe/decode. Se houver corrupção, recusa-se ler, aprovar ou regenerar automaticamente. Os locks são diretórios atômicos por chave no filesystem local Linux; prova threads/processos separadas, sem alegar coordenação distribuída/NFS. Lock abandonado, estágio estranho ou entrada incompleta exigem revisão manual, não sobrescrita. Diretório e operador confiáveis: não é proteção contra um atacante local que possa reescrever todos os arquivos; não há autenticação remota. Não há HTTP/UI neste complemento.
 
 ## Quota
 
 Default 256 MiB de bytes lógicos, configurável de 1 byte até 1 GiB pelo operador. Contabiliza MP4, manifesto e recibo de aprovação em todos os candidatos/aprovados. Não contabiliza blocos do filesystem, diretórios ou scratch temporário do worker R3. Lock de quota global serializa gravações de chaves distintas no mesmo cache local. A cota não elimina nem sobrescreve entradas. Quando o tamanho final ainda é desconhecido, pode haver render temporário antes da recusa de commit. Um cache cheio continua permitindo leitura de entradas aprovadas já existentes. Aprovação também pode exigir espaço para o recibo. Manter uma configuração de quota comum por cache para múltiplos processos; mudar a quota é decisão do operador confiável.
 
 ## Evidências (execuções distintas, CPU1)
 
 24/24 gates iniciais, 3.400191 s. Primeira renderização 320×180, 12 fps, 1 s, H.264 sem áudio, 7.947 bytes SHA256 05c3232fa081a6293084bbc6bb4f77bfd3ba5befadd7580e3cf1a825f7328a45. Gateway 0.643700 s, render 0.622388 s. Hit aprovado 0.002528 s; reinício 0.002373 s; zero novos encode/probe/decode em ambos. O construtor após reinício faz consultas de versão separadas. Fonte, CRF e identidade de programa invalidam; versão nova simulada por alteração de tag, não mudança real de FFmpeg. Cache corrompido recusado, sem regeneração. Sem generalizar estas latências para CSS/Origami.
 
 6/6 gates de dois processos separados, 1.814721 s; animação ribbon distinta, 1 encode/probe/decode total versus zero na outra solicitação, e mesmo SHA. Lock abandonado recusado. Os dois recibos pertencem à fonte pré-quota SHA256 6cfe3b88d1c414447a0898349bcc5f95c1c1e229096099135069db985e8debde. O patch prequota-to-quota.patch reverte a versão final para esta fonte, testado byte a byte. Para reproduzir os dois testes históricos, em **cópia isolada**, reverta o patch e execute python -B test_cache.py e python -B test_process_cache.py.
 
 13/13 gates novos na fonte final com quota, 4.175492 s; SHA final ebf5d4fcf653df5cf4aeef1c017a3a7f3502b8d0e95747995bf349cf25f70bad. Execute python -B test_quota.py. Candidato 12.693 bytes, aprovado 12.992 bytes; recusa do ticket quando cheio antes de render e da aprovação quando não cabe recibo, sem evicção. Duas chaves/processos concorrentes com teto 12.000 bytes resultaram em um candidato 9.365 bytes, outro recusado após conhecer o tamanho renderizado. Sem entrada parcial, não removeu estágio abandonado. Repete apenas os aspectos de concorrência/cache hit com fixture nova, não os arquivos anteriores.
 
 Os três arquivos proof-r4*.json são agregados, sem vídeos/frames ou dados privados. São 43 checks separados por rodadas, não uma homologação geral. Todos os testes foram feitos no cloud com um núcleo CPU. Próxima etapa possível: API local autenticada e adaptadores que montem descritor a partir de ativos previamente autorizados e comparem efeitos CSS antes/depois. Ainda não foram implementados, assim como render 3D de ORIGAMI, métricas CSS reais, UI e instalação Windows.
