# Rodada 14 — Comparação de mídia sem descarte

Pesquisa de referência, não execução de projeto. Dados de ensaio exclusivamente sintéticos; não importados em grafo vivo, nenhum treinamento, nenhum acesso a pessoas, biometria, câmera, contas, sistemas reais ou operação externa. Nenhum código, figura ou corpus de terceiros reproduzido. Hipóteses e testes não comprovados.

8 fontes primárias únicas nesta rodada.

### OpenCV Image Hashing
Fonte: https://docs.opencv.org/5.0/extra_modules/img_hash.html

- **Observação:** Métodos de hash de imagem respondem de modo diferente a mudanças de aparência; não são equivalência de bytes.
- **Limites:** Sem identificação, imagens reais ou descarte automático; não copiar biblioteca.
- **Mapeamento e teste proposto:** Figuras sintéticas comprimidas, redimensionadas e alteradas: comparar rankings, preservar arquivo.
- **Hipótese não comprovada:** Candidatos similares podem reduzir revisão sem supor duplicata.
- **Programas:** VIZI, MOTRIZ
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### Wang et al. SSIM (2004)
Fonte: https://ece.uwaterloo.ca/~z70wang/publications/ssim.html

- **Observação:** Avaliação estrutural de qualidade é comparação de referência, não prova de conteúdo idêntico.
- **Limites:** Sem copiar imagens, código ou tabelas.
- **Mapeamento e teste proposto:** Degradar contraste de uma figura abstrata e trocar seu conteúdo; registrar métricas distintas.
- **Hipótese não comprovada:** A medida estrutural complementa diferenças exatas sem substituir revisão.
- **Programas:** VIZI
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### Multi-scale SSIM
Fonte: https://www.ece.uwaterloo.ca/~z70wang/publications/msssim.html

- **Observação:** Resultados de qualidade dependem da escala; usar escala como parte do contrato.
- **Limites:** Sem inferir qualidade estética universal.
- **Mapeamento e teste proposto:** Comparar figuras em escalas distintas, separar mudanças de detalhe e conteúdo.
- **Hipótese não comprovada:** A escala explícita pode tornar avaliações mais comparáveis.
- **Programas:** VIZI, MOTRIZ
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### FFmpeg formats
Fonte: https://ffmpeg.org/ffmpeg-formats.html

- **Observação:** Hashes de quadros são produzidos segundo formato e conversão; não equivalem ao arquivo original.
- **Limites:** Não obter mídias protegidas ou executar conversões reais no PC.
- **Mapeamento e teste proposto:** Vídeos geométricos sintéticos com mesmos quadros e duração diferente, áudio distinto.
- **Hipótese não comprovada:** Separar quadros, sequência e áudio evita falsos grupos.
- **Programas:** VIZI
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### FFprobe
Fonte: https://ffmpeg.org/ffprobe.html

- **Observação:** Os dados de streams e do formato ajudam a detectar diferenças de duração, áudio e vídeo.
- **Limites:** Sem examinar documentos privados; dados de exemplo somente.
- **Mapeamento e teste proposto:** Criar fichas inventadas de streams múltiplos e duração indeterminada; reter para revisão.
- **Hipótese não comprovada:** O manifesto de streams reduz equivalências falsas.
- **Programas:** VIZI
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### Tesseract Improve Quality
Fonte: https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html

- **Observação:** Segmentação e preparação de imagem influenciam reconhecimento; preservar original e parâmetros de cada derivação.
- **Limites:** OCR apenas texto inventado, sem documentos privados.
- **Mapeamento e teste proposto:** Páginas de texto fictício com rotação e ruído; registrar CER por transformação.
- **Hipótese não comprovada:** Separar original e derivado torna erros rastreáveis.
- **Programas:** VIZI
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### OCR-D evaluation
Fonte: https://ocr-d.de/en/spec/ocrd_eval.html

- **Observação:** A comparação OCR depende da referência textual e da ordem de leitura; estrutura e texto merecem métricas separadas.
- **Limites:** Não reproduzir corpus; verdade de referência sintética.
- **Mapeamento e teste proposto:** Duas colunas inventadas, ordem trocada e caractere errado, contabilizar separadamente.
- **Hipótese não comprovada:** Métrica de texto sozinha pode esconder layout incorreto.
- **Programas:** VIZI
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### NIST FIPS 180-4
Fonte: https://csrc.nist.gov/pubs/fips/180-4/upd1/final

- **Observação:** Digest criptográfico ajuda a identificar alterações de bytes; não classifica semelhança visual.
- **Limites:** Sem declarar certificação, não apagar, confirmar igualdade de bytes quando autorizado.
- **Mapeamento e teste proposto:** Pares de dados inventados idênticos e alterados; digest e comparação byte a byte separados.
- **Hipótese não comprovada:** Separar exato e perceptual evita misturar critérios de seleção.
- **Programas:** VIZI, MOTRIZ
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.
