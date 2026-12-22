# CHARNEIRA

Contas de dobra para material com espessura: raio mínimo sem romper, material gasto na curva, número de cortes para dobrar chapa rígida e folga entre camadas.

- Versão: 0.1.0, dentro do MOTRIZ em `motores/charneira/0.1.0/`
- Linguagem: Python. Depende de: python>=3.10 (só biblioteca padrão)
- Serve para: Mesa 3D, ROBOFICINA, Artezão, ORIGAMI
- De onde vem: V5 (espessura para fabricação), contas reescritas em Python

## Como funciona

Na dobra, a face de fora estica e a de dentro aperta. A conta parte da linha que não muda de tamanho e acha o menor raio em que a face de fora fica dentro do alongamento do material, já dividido pela segurança. Para chapa rígida, cada corte fecha um ângulo que depende da largura e da profundidade; a conta diz quantos cortes somam o ângulo pedido.

## Como ligar num programa

Preencher espessura, ângulo e alongamento na tela da peça e usar 'material_na_curva_mm' no molde.

## Entradas

| Nome | Tipo | Obrigatória | O que é |
|---|---|---|---|
| `espessura_mm` | numero | sim | espessura do material |
| `angulo_graus` | numero | sim | quanto dobrar |
| `alongamento_max` | numero | sim | quanto o material estica sem romper (0,02 = 2%) |
| `raio_mm` | numero | não | raio desejado; vazio usa o mínimo |
| `camadas_dentro` | inteiro | não | camadas que ficam presas dentro da dobra |
| `corte_mm` | numero | não | largura do corte da serra ou do laser |
| `fundo_mm` | numero | não | profundidade do corte |
| `raio_corte_mm` | numero | não | raio da curva com cortes |

## Saídas

| Nome | Tipo | O que é |
|---|---|---|
| `raio_minimo_mm` | numero | menor raio sem romper |
| `raio_usado_mm` | numero | raio da conta |
| `alongamento` | numero | quanto a face de fora estica |
| `aguenta` | booleano | se fica dentro do limite |
| `material_na_curva_mm` | numero | comprimento gasto na curva |
| `folga_dobra_plana_mm` | numero | espaço para as camadas de dentro |
| `cortes` | objeto | quantidade, ângulo por corte e distância |

## Ajustes

| Nome | Padrão | Faixa | O que muda |
|---|---|---|---|
| `linha_neutra` | 0.5 | 0.3 a 0.5 | posição da linha que não estica nem encolhe (0,5 = no meio) |
| `seguranca` | 1.5 | 1 a 5 | divide o alongamento da ficha do material |

## Exemplo real

Entrada:

```json
{
 "espessura_mm": 2,
 "angulo_graus": 90,
 "alongamento_max": 0.15
}
```

Saída, executada para esta ficha:

```json
{
 "raio_minimo_mm": 9.0,
 "raio_usado_mm": 9.0,
 "alongamento": 0.1,
 "aguenta": true,
 "material_na_curva_mm": 15.708,
 "folga_dobra_plana_mm": 2.0
}
```

## Provas

| Prova | Resultado | Detalhe |
|---|---|---|
| Contrato válido | passou | motor.json completo |
| Exemplos do contrato | passou | acerto médio 100.0% (mínimo 100%) |
| Saída reprodutível (mesma entrada) | passou | idêntica nas duas rodadas |
| Dados inválidos e vazios | passou | respondeu com erro explicado |
| Desempenho (tempo e memória) | passou | 0.03 ms por chamada · pico 0.5 MB |
| Estresse (300 chamadas seguidas) | passou | sem falha |

## Limites

- O alongamento máximo vem da ficha do material. O motor não traz valores prontos.
- Não considera fibra, direção das camadas de impressão, temperatura nem cansaço por dobrar muitas vezes.
- Faça uma peça de teste antes de produzir.
