# IMAGINE — Criador de Imagens | 0.2.0-alpha
17/12/2026. Autor e direção: Douglas Corrêa Cavasso. Incremento sobre o código local 0.1.0; preservar o pacote anterior. Documento complementa [Arquitetura inicial](ARQUITETURA-IMAGINE-V0.1-20261217.md), Protocolo Universal e PTSA. Não é homologação.

## Desenvolvimento executado
| Módulo | Entrega | Estado |
|---|---|---|
| app/core.py | Renderer local Pillow; posição, rotação, espelhamento, transparência, texto e formas, opacidade; PNG/JPEG/WebP | Testado em Linux |
| app/studio.py | Canvas com seleção por caixa, arraste, duplicação, ordem, edição de propriedades, undo/redo, painel de motores, isolamento de histórico de modo aula | Ensaio Tk/Xvfb aprovado; acabamento profissional pendente |
| app/portable.py | Projeto .imagine ZIP com PNGs normalizados por SHA-256, deduplicação, verificação de integridade e limites; JSON legado mantido | Testado, inclusive reabertura sem original |
| app/procedural.py | Três estilos (Orbital/Mosaico/Ondas), três paletas, seed e objetos editáveis | Testado |
| app/requests.py | ImagineRequest/1 → ImagineResult/1: contrato offline explícito, sem IA/custo externo, pacote de imagem, projeto e manifesto | Ensaio local aprovado; consumidores ainda não conectados |
| app/comfy.py | Adaptador opcional ComfyUI local, grafo fixo de checkpoint compatível, envio e consulta por ID separados; sem modelo embutido | HTTP em servidor simulado aprovado, GPU e servidor real pendentes |
| instaladores/ | Receita de build Windows via PyInstaller e Inno Setup; um EXE planejado | Não executada; atualização/rollback e instalação limpa não homologados |

ComfyUI: documentação de rotas em https://github.com/Comfy-Org/docs/blob/main/development/comfyui-server/comms_routes.mdx e esquema https://github.com/Comfy-Org/ComfyUI/blob/master/openapi.yaml . Adaptador usa apenas loopback, bloqueia redirecionamento e proxy, não recebe workflow arbitrário, não baixa pesos. Requer checkpoint .safetensors compatível e licenciado instalado pelo usuário. Timeout não cancela execução; consultar mesmo ID, sem reenvio automático. Diffusers segue candidato alternativo. Não declarar geração neural real.

## Evidências
- Python 3.13/Pillow 12.3.0 em Linux: 20/20 testes unitários, incluindo seis regressões e 14 novos; compileall passou.
- Ensaio GUI: seleção/arraste, duplicação, remoção, undo/redo e histórico isolado da aula; duas capturas reais Linux, preservadas no ZIP. Captura inicial via ImageMagick falhou por ausência do delegate X11; Pillow ImageGrab resolveu. Após redo, reseleção da camada necessária no ensaio; rodada final passou.
- Benchmark pontual: 100 elipses sintéticas em 1080×1080, 0,0351 s; não é desempenho geral ou Windows.
- Execução local do pedido exemplo: imagem 1080×1080, SHA-256 2c78621642ca2e505f0ad3d4ba36f358106be7b736e4c695dfc254ffeadaa87a, manifesto draft e projeto portátil.
- Pacote fonte IMAGINE-0.2.0-alpha-fonte.zip preparado para entrega, SHA-256 f4994847953e1a0c113d5e48708c14711c24f3871fdf578e286e869ba0cecee0. Não está hospedado no GitHub. Repositório próprio IMAGINE consultado novamente: 404 (não confirma existência/acesso); ação de criação de repositório indisponível na conexão. Não inventar link de release.
- Nenhum teste Windows, servidor ComfyUI real, integração com redes sociais, instalação ou publicação de mídia. CI presente no pacote, não executada.

## Critérios pendentes
Canvas profissional com seleção por pixels, máscaras, zoom/pan, handles, pincéis e biblioteca; recuperação de sessão e autosave, metadados e ICC, arquivos adversariais e projetos grandes; geração local real e modelos auditados, integração visual e gestão de fila/cancelamento; contratos consumidores FOTON/Criador/VID&A/Marketron; aprendizado validado, modo aula expandido, internacionalização; repositório próprio, CI e instalador único Windows, instalação limpa, ícones e atualização/reparo/rollback, capturas Windows e release. Nenhuma funcionalidade de marketing ou do gerente alterada.
