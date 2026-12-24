# PRISMA minirender local — R5 CLI experimental

Uma interface de processo local para integrar programas ao cache verdadeiro R4: um pedido JSON no stdin, uma resposta JSON no stdout, processo termina. Não instala serviço, não abre porta, não recebe caminho, URL, CSS, código ou mídia do pedido. Não contorna o requisito de validação visual do CIS.

## Uso seguro

Requer cópia de trabalho com as pastas irmãs R3, R4 e R5, Python 3 e FFmpeg/ffprobe já disponíveis. O R5 verifica SHA-256 do `R4/render_cache.py` (commit `abd72018f2af46fcfb5aec3f242987b26129d410`), e R4 verifica R3. O cache é configurado pelo aplicativo chamador em caminho absoluto local privado (Linux 0700), nunca pelo JSON. Quota padrão 256 MiB, não há remoção automática ou overwrite. A CLI não autentica usuários locais: somente aplicações do proprietário confiável devem invocá-la; não é um serviço web.

```
python -B R5/mini_render.py --cache-root /pasta/local/privada/cache < pedido.json
```

Todos os pedidos têm `schema: "prisma.mini.request/1"` e `op`. Campos extras, JSON duplicado, chaves inválidas e pedidos maiores de 32 KiB são recusados.

| op | Campos adicionais | Resultado |
|---|---|---|
| render | ticket | Ticket R4 sintético autorizado, candidato novo/reutilizado/aprovado hit. |
| status | key | candidato, aprovado ou não encontrado; valida integridade. |
| read-candidate | key | MP4 base64 explicitamente review_only, não autorizado para aplicação. |
| approve | key, output_sha256, confirmed:true | Aprova bytes exatos após revisão humana. |
| read-approved | key | Entrega base64, MIME, SHA256 e tamanho, somente aprovado. |
| review-cis | review | Envelope real prisma.render.review.v1: retorna blocked_browser_validation, sem render nem cache. |

A saída tem `schema: "prisma.mini.response/1"`, `ok`, `op`, estado ou erro e contadores das operações mediais nativas. `ok:true` significa processamento do contrato, não aprovação de conteúdo. A operação `review-cis` é **abstenção**, não aprovação. O aplicativo precisa verificar `state` explicitamente e jamais substituir CSS por esta resposta. Erros não incluem caminhos, stdout interno ou tokens; código de processo 2 indica falha, 0 contrato processado. Respostas de mídia limitadas ao limite R4 (4 MB antes de base64). O chamador deve impor timeout e validar SHA.

## Evidência

`test_mini.py` usa uma nova fixture sintética silenciosa, 1 segundo, 12 FPS. O medidor real do CIS vem de `3b36b23903d2bb508b913e31dd776dd9f6982035:medidor_css.py`, blob Git `80572be7405e96f16db47cfe67ff0a1fbfe4366b`. Coloque a cópia exata em `cis_medidor_pin.py` na pasta mãe de R5 exclusivamente para QA; ela não é importada pela CLI. Em uma cópia nova execute `python -B R5/test_mini.py` e nunca aponte este teste a cache real: ele cria e corrompe deliberadamente apenas sua pasta nova QA. Recibo `proof-mini.json` contém contagens e tempos medidos, sem mídia nem caminhos privados.

23/23 checks, 21 processos. Primeiro render 1,280053s; hit em processo novo 0,364728s com zero encode/probe/decode; ambos incluem setup, validação e fingerprint dos executáveis. Apenas um encode/probe/decode de mídia em todo o teste. Cada operação native_setup=true pode consultar versões e verificar binários; não é tempo puro do cache nem desempenho garantido. O artefato original passou verificação de hash/Duração/12 frames; corrompido não foi regenerado, nem aprovado. A primeira tentativa do CLI recusou inadvertidamente o envelope CIS por erro de chamada antes de iniciar qualquer render; corrigida. Nenhum CSS foi renderizado, nenhuma substituição DOM, navegador, comparação visual de CSS ou instalação foi homologada. Não há promoção automática.

Verificações negativas adicionais separadas: `python -B R5/test_refusal.py` (cópia nova). Cinco pedidos novos (URL no source, cache_root no JSON, operação desconhecida, programa desconhecido, source textual) foram recusados por cinco processos em 0,675739s, **sem criar cache, setup nativo ou render**. Recibo `proof-refusal.json`.
