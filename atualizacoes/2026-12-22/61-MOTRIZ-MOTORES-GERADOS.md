# MOTRIZ — Quatro módulos gerados automaticamente

Complemento do [registro 61](../../61%20-%20MOTRIZ-Fabrica-de-Motores.md), sem alterar a numeração. São **módulos do MOTRIZ**, não aplicativos independentes nem novas versões do MOTRIZ.

Este recorte cobre os **quatro** registros com origem `automatico` no histórico consultado. Contratos e implementações abaixo já existiam no repositório oficial do MOTRIZ. A inspeção comparou os identificadores Git das implementações locais com os arquivos publicados e verificou, em modo somente leitura, a contagem de provas históricas. Nenhuma prova foi reexecutada; não houve novo treino, avaliação independente ou homologação nesta revisão.

## ECO 0.1.0 — Padrões em séries

Recebe uma série numérica, filtra e suaviza valores, calcula estatísticas resumidas e compara o resultado com uma referência construída por permutação. O resultado é exploratório, não confirmação de que um padrão seja real ou generalizável.

[Contrato](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/blob/f2ac9790b64de4c32e5712169dcfe8aac0235d6f/motores/eco/0.1.0/motor.json) e [implementação](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/blob/f2ac9790b64de4c32e5712169dcfe8aac0235d6f/motores/eco/0.1.0/motor.py). Blob Git de `motor.py`: `f1b0f07e4ced9f7cc4611a1313f985955397bcca`. **Histórico:** uma prova registrada como aprovada nesta versão ativa.

## LIMIAR 0.1.1 — Classificação de séries

Classifica uma série numérica em duas classes pela média normalizada e um limiar configurável. A versão 0.1.0 está arquivada; a 0.1.1 muda o valor padrão do limiar de **0,5** para **0,394908**. O arquivo Python é idêntico nas duas versões; a alteração é no contrato/configuração, não no código do classificador.

[Contrato](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/blob/f2ac9790b64de4c32e5712169dcfe8aac0235d6f/motores/limiar/0.1.1/motor.json) e [implementação](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/blob/f2ac9790b64de4c32e5712169dcfe8aac0235d6f/motores/limiar/0.1.1/motor.py). Blob Git de `motor.py`: `a337f19209326eb5bc840e796e2d0b28b0140677`. **Histórico:** uma prova reprovada e um treino registrados na 0.1.0; uma prova aprovada na 0.1.1. O histórico não demonstra generalização fora dos exemplos usados.

## PRISMA 0.1.0 — Paleta de cores

Gera uma paleta harmônica a partir de um matiz para uso em ícones e interfaces. O contrato não equivale a avaliação de acessibilidade ou contraste.

[Contrato](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/blob/f2ac9790b64de4c32e5712169dcfe8aac0235d6f/motores/prisma/0.1.0/motor.json) e [implementação](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/blob/f2ac9790b64de4c32e5712169dcfe8aac0235d6f/motores/prisma/0.1.0/motor.py). Blob Git de `motor.py`: `2c0a7398e59dc6b1158ea229afa1f05a83f38458`. **Histórico:** uma prova registrada como aprovada nesta versão ativa.

## PULSO 0.1.0 — Resumo lexical de texto

Segmenta texto em palavras, conta frequências e devolve uma indicação lexical de polaridade. O indicador descreve a saída da regra para um texto, não uma medida do estado, da intenção ou do comportamento de uma pessoa.

[Contrato](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/blob/f2ac9790b64de4c32e5712169dcfe8aac0235d6f/motores/pulso/0.1.0/motor.json) e [implementação](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/blob/f2ac9790b64de4c32e5712169dcfe8aac0235d6f/motores/pulso/0.1.0/motor.py). Blob Git de `motor.py`: `4123433264584034b6e094f899995b6af00454f0`. **Histórico:** uma prova registrada como aprovada nesta versão ativa.

Nenhum banco, dado de treino, histórico bruto, documento agregado, conteúdo de usuário ou arquivo executável foi incluído neste complemento.
