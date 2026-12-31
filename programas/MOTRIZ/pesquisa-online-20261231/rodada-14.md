# MOTRIZ — rodada 14

Pesquisa de referência, não execução de projeto. Dados de ensaio exclusivamente sintéticos; não importados em grafo vivo, nenhum treinamento, nenhum acesso a pessoas, biometria, câmera, contas, sistemas reais ou operação externa. Nenhum código, figura ou corpus de terceiros reproduzido. Hipóteses e testes não comprovados.

### OpenCV Image Hashing
Fonte: https://docs.opencv.org/5.0/extra_modules/img_hash.html

- **Observação:** Métodos de hash de imagem respondem de modo diferente a mudanças de aparência; não são equivalência de bytes.
- **Limites:** Sem identificação, imagens reais ou descarte automático; não copiar biblioteca.
- **Mapeamento e teste proposto:** Figuras sintéticas comprimidas, redimensionadas e alteradas: comparar rankings, preservar arquivo.
- **Hipótese não comprovada:** Candidatos similares podem reduzir revisão sem supor duplicata.
- **Programas:** VIZI, MOTRIZ
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### Multi-scale SSIM
Fonte: https://www.ece.uwaterloo.ca/~z70wang/publications/msssim.html

- **Observação:** Resultados de qualidade dependem da escala; usar escala como parte do contrato.
- **Limites:** Sem inferir qualidade estética universal.
- **Mapeamento e teste proposto:** Comparar figuras em escalas distintas, separar mudanças de detalhe e conteúdo.
- **Hipótese não comprovada:** A escala explícita pode tornar avaliações mais comparáveis.
- **Programas:** VIZI, MOTRIZ
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.

### NIST FIPS 180-4
Fonte: https://csrc.nist.gov/pubs/fips/180-4/upd1/final

- **Observação:** Digest criptográfico ajuda a identificar alterações de bytes; não classifica semelhança visual.
- **Limites:** Sem declarar certificação, não apagar, confirmar igualdade de bytes quando autorizado.
- **Mapeamento e teste proposto:** Pares de dados inventados idênticos e alterados; digest e comparação byte a byte separados.
- **Hipótese não comprovada:** Separar exato e perceptual evita misturar critérios de seleção.
- **Programas:** VIZI, MOTRIZ
- **Direitos:** consulta pública e resumo autoral; não reutilizar código, modelos, imagens ou dados sem confirmação específica.
