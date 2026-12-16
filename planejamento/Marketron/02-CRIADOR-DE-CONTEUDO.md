# Criador de Conteúdo de Marketing — especificação V1

**Estado:** desenho para desenvolvimento, 16/12/2026. Nome funcional provisório. Especialista independente; reaproveitar o estúdio Marketron M04/M05/M06 como bibliotecas compatíveis, sem remover funções existentes antes de equivalência comprovada.

## 1. Missão
Transformar briefing, fatos do produto e receitas de marketing em materiais publicitários originais e editáveis: texto, imagens, carrosséis, vídeo, áudio e páginas promocionais. Não faz pesquisa ampla de técnicas (Pesquisador), não dispara anúncios (Publicador/CMP), não altera catálogo mestre VA. Funciona também sem receita externa, por modelos locais.

## 2. Bancadas
| Mesa | Recursos |
|---|---|
| Briefing | Seleção/importação de produto e revisão, público, objetivo, tom, mensagem, benefícios verificados, CTA, restrições, receita e fonte |
| Biblioteca de ativos | Fotos, logos próprios, fontes, licenças, identidade visual, paletas, música e narração; tags e versões |
| Redação | Título, descrição, legenda, hashtags, FAQ, e-mail, CTA e SEO; edição por trecho, alternativas, checagem de fatos e repetição |
| Imagem | Recorte, máscara/fundo, ajuste de cor, enquadramento, logo, selos com dados confirmados, texto, camadas móveis, ordem, alinhamento, guias, desfazer/refazer |
| Carrossel | Cartões, sequência, consistência, edição por cartão, reutilização de layout |
| Vídeo | Storyboard, timeline, duração por cena, foto/vídeo, zoom, transição, corte, legenda/SRT, CTA final e áudio sincronizado |
| Áudio | Importação de voz/trilha autorizada, recorte, fade, volume, mixer, ducking, equalização, normalização, auditoria de pico e silêncio |
| Páginas e formatos | Página promocional com link comercial, perfis versionados por formato/canal, exportação responsiva |
| Mesa de mimetismo | Receita estrutural recebida, referência autorizada e material próprio lado a lado; não replicar expressão protegida |
| Comparador / QA | Três propostas lado a lado, contraste, legibilidade, cortes, zonas seguras, arquivos, áudio, links, marca e alegações |
| Exportação | Projeto editável e mídia final, manifesto e hash, pedido de revisão/aprovação; sem marcar como publicado |
| Modo aula | Produto fictício, produção de texto, arte, vídeo, revisão e exportação |

## 3. Fluxo e motor
Briefing → validação de fatos e ativos → seleção de receita/modelo → geração de propostas → edição não destrutiva → adaptação aos perfis → renderização → auditoria → revisão humana → exportação. Arquivos originais ficam intactos; cada revisão tem identificador e hash. Alterar peça aprovada invalida aprovação daquela revisão. Preservar preço/estoque com origem e timestamp; preço desconhecido pode ser omitido. Não inventar promoção, depoimento, selo, especificação ou disponibilidade. Usar CTA com link comercial autorizado e não impor GitHub.

Renderização local clássica por Pillow, HTML/CSS e FFmpeg quando disponível. Ausência de FFmpeg entrega storyboard e aviso, não MP4 fictício. IMAGINE, VID&A e ORFEU opcionais para funções especializadas; CIS/OCROTA podem auditar, desde que contratos e modos de custo/IA sejam verificados. Não depender de modelos externos.

## 4. Perfis e formatos
PNG/JPEG, TXT/HTML, MP4, WAV, MP3 quando codec disponível, SRT, JSON, projeto editável. Presets 1:1, 4:5, 9:16, 16:9, 2:3, banner e foto de loja. São presets de criação; requisitos do canal devem ser validados por perfil versionado antes de exportação ao Publicador. A tela diferencia prévia de saída final. Auditoria mínima: dimensões, margens, contraste nominal, ausência de texto cortado, duração, pico de áudio, presença de ativos, links e hashes. Resultados subjetivos exigem revisão humana.

## 5. Dados e interface
ProjetoCriativo, briefing_snapshot, ativo/licenca, camada, cartao, cena, faixa_audio, perfil_versao, revisao, auditoria, aprovacao. Entrada CreativeRequest: fatos verificados, receita/revisão, público, CTA, ativos, canais. Saída CreativePack: variantes, projeto editável, arquivos relativos e SHA-256, dimensões/duração, licenças, claims_review, quality_report, approval_state. Nenhuma credencial. Salvar e reabrir projeto sem perdas.

## 6. Desenvolvimento
C1: extrair núcleo reutilizável de redator/designer/vídeo atual com testes de equivalência. C2: biblioteca de ativos e editor de camadas, logos e carrossel. C3: timeline e legendas, áudio avançado. C4: perfis, páginas, comparador, exportação e contrato com Pesquisador/Marketron. C5: auditoria, modo aula, instalação e testes isolados. Manter versão anterior funcional durante transição.

## 7. Aceite
- Gerar 3 variantes originais para produto físico, digital e serviço; 6 formatos por produto com inspeção de arquivos e leitura visual.
- Editar camadas, trocar logo, mover e desfazer; salvar/reabrir preservando projeto e original.
- Vídeo de 2–6 cenas com legenda e trilha; conferir duração, sincronismo e quadros, testar sem FFmpeg e sem áudio.
- Injetar foto ausente, texto longo, fonte ausente, preço desconhecido e alegação sem fonte; alertar ou bloquear conforme criticidade.
- Importar ResearchPack e exportar CreativePack; confirmar hashes, revisão e ausência de envio externo. Testar formatos Windows e interoperabilidade.
 
## Requisitos transversais
Aplicação desktop Windows utilizável isoladamente, com banco SQLite próprio, interface e identidade próprias, documentação e modo aula com dados fictícios, instalador único, atualização e rollback conforme protocolo universal/PTSA. Reutilizar bibliotecas e ferramentas existentes mediante contrato versionado, sem copiar integralmente outros programas nem exigir suas instalações para o núcleo local. Cada especialista tem histórico, diagnóstico, exportação e importação manual; integração com Marketron por arquivo ou API local autenticada, opcional. Modo sem IA e custo zero por padrão; conectores com IA/custo só mediante autorização e verificação de capacidades. Respeitar licenças, termos de acesso, consentimento, privacidade e limites de plataformas. Não copiar marcas, artes ou textos de terceiros; não inventar especificações, resultados ou provas. Sem chamadas externas no modo aula.

Contratos comuns em ARQUITETURA-ESPECIALISTAS.md. Evidências reais, testes unitários, integrados, regressão e homologação Windows são exigidos antes de anunciar conclusão. Não há código nem instalador aprovado por esta especificação.
