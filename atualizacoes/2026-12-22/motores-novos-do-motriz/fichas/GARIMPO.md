# GARIMPO

Lê o HTML de uma página, separa os vídeos, tira os endereços perigosos e ordena pelo que tem a ver com o alvo.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/garimpo/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: Pesquisador, BAIXAR VIDEOS, Lente
- Peças reais usadas: `baixarvideos-detector:analisar_html`, `pesquisadorregras-rede:separar`, `pesquisadorregras-rede:ip_sensivel`, `marketronutil:tokens`

## Como funciona

Lê o HTML já baixado, junta os vídeos, descarta endereços de rede interna e dá nota pela presença das palavras do alvo no endereço e no texto em volta.

## Como ligar num programa

Baixar a página no programa e entregar o HTML ao motor.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `html` | texto | sim | HTML da página já baixada |
| `url` | texto | sim | endereço da página |
| `alvo` | texto | sim | palavras do que você procura |

## Exemplo real

Entrada:

```json
{
 "html": "<html><title>Origami barco</title><video src='/v/barco-dobra.mp4'></video><p>outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa outra coisa </p><video src='https://x.com/propaganda.mp4'></video><video src='http://127.0.0.1/a.mp4'></video></html>",
 "url": "https://site.com/p",
 "alvo": "barco dobra"
}
```

Saída, executada para esta ficha:

```json
{
 "titulo": "Origami barco",
 "do_alvo": true,
 "videos": [
  {
   "url": "https://site.com/v/barco-dobra.mp4",
   "liga_com_alvo": 1.0
  },
  {
   "url": "https://x.com/propaganda.mp4",
   "liga_com_alvo": 0.0
  }
 ],
 "barrados": [
  "http://127.0.0.1/a.mp4"
 ]
}
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 3.88 ms por chamada · pico 2.9 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- Não baixa a página nem o vídeo.
- Vídeo montado por JavaScript depois do carregamento não aparece no HTML.
- A nota compara palavras; não entende o conteúdo do vídeo.
