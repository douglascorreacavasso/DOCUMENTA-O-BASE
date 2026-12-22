# R05 — Priorização experimental para correspondência de produtos

Esta adição de pesquisa complementa a fonte incremental 0.5.0-r1; a interface
completa, instalador e testes históricos não estão nesta pasta.

A regressão logística usa dez atributos estruturais de GTIN, marca, modelo,
variante, unidade, condição, texto e medidas explícitas. Não usa preço,
pessoa, histórico financeiro ou rede. Preserva bloqueios do motor existente
e marca como conflito medidas numéricas incompatíveis na mesma unidade,
mesmo quando título e GTIN parecem próximos. Não confirma identidade nem
funde nada. Pacote, variante e condição devem ser conhecidos para indicar
revisão positiva. Empates próximos, lacunas e baixa confiança se abstêm.
Pesos exclusivamente para demonstração; a CLI abre o catálogo em modo
somente leitura e recusa dados reais.

    python -m mercurio --db DEMO.sqlite --demo rank-identity --source labA --id 30000 --model evidencias/identidade-r05/final/modelo.json
    PYTHONPATH=. python evidencias/identidade-r05/avaliar.py --out /tmp/mercurio-r05
    python -m unittest discover -s testes -v

## Evidência e limites

Treino, validação e reserva com famílias e marcas sintéticas disjuntas
(160, 80 e 160 consultas; 4, 2 e 4 famílias, respectivamente). A reserva
incluiu 136 consultas com par conhecido e 24 sem par; 1.256 pares.
A comparação executa `core.match` e `advanced.link(...,backend='fallback')`
originais contra o mesmo catálogo. A validação determinou se havia limiar
com precisão mínima de 92% e pelo menos 15 verdadeiros positivos: nenhum
limiar cumpriu o critério. O modelo congelado usa 1,0 e se abstém **em todos
os pares**; não se afirma precisão para decisões, porque não houve decisões.

Para priorizar verificação humana (ordem ainda visível), o verdadeiro par
ficou em primeiro em 100/136 consultas, contra 32/136 do núcleo nativo e
55/136 do fallback avançado. Brier descritivo: 0,056 no modelo sobre o
simulador versus 0,136/0,410 tratando os escores heurísticos como referência
numérica; não eram probabilidades calibradas. O procedimento não calibra
confiança para catálogos reais. Nenhuma coleta, compra, fusão, publicação
de produto ou mudança na previsão comercial.

Quatro testes passam no Linux: CLI com banco somente leitura (hash intacto),
bloqueios e abstenções, escopo, e checagem dos fluxos existentes de ingestão,
busca, benchmark e backup. Não substitui a suíte local completa, não testada.
Modelo SHA-256: 65eefae52e6ffd1f9c89b66183f02f3e111dec5d1edf40e5fcb13e372817d480.
