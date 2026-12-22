# Grafo de aprendizado padrão

Módulo único para dar "grafo de aprendizado = Sim" aos programas do portfólio. Sem dependências.

- **Nós:** estados (telas, situações) e ações (o que o usuário ou o programa fez).
- **Arestas:** `estado --ação--> estado`, com peso de **acerto** e de **erro** acumulados.
- **Persistência local:** SQLite (`grafo_aprendizado.py`) ou JSON em `localStorage`/objeto próprio (`grafo_aprendizado.js`). Os dois formatos de exportação são iguais e um importa o do outro.
- **Sugestões:** `sugerir(estado)` ordena as ações pelo limite inferior de Wilson. Prefere o que deu certo muitas vezes ao que deu certo uma vez só.
- **MNEMOS:** `exportar_mnemos()` / `exportarMnemos()` geram eventos `{project, task, schema_id: "grafo-transicao-v1", x, y, event_id, source}`, que o MNEMOS lê com `python -m mnemos importar-grafo arquivo.json`. O `Engine.add/observe` direto recusa esses eventos, porque só aceita números.
- **Teto no navegador:** a versão JS guarda os últimos 5.000 eventos (`maxEventos`); os pesos das arestas continuam completos.
- **Idempotente:** o mesmo `evento_id` nunca conta duas vezes, então importar de novo não duplica nada.

## Python
```python
from grafo_aprendizado import GrafoAprendizado
g = GrafoAprendizado(Path(dados) / "grafo.sqlite", projeto="CIS")
g.registrar("tela_inicial", "abrir_imagem", "editor", sucesso=True, contexto={"tamanho": "A4"})
g.sugerir("tela_inicial")      # [{'acao': 'abrir_imagem', 'destino': 'editor', 'nota': ..., ...}]
g.exportar_mnemos()
```

`uso_do_grafo.py` (opcional, copie junto) liga um ponto de decisão com uma linha e nunca derruba o programa: `UsoDoGrafo(caminho, 'CIS').passo('abrir_imagem', True)`.

## JavaScript (navegador ou Node)
```js
const g = new GrafoAprendizado('Neurobica');          // usa localStorage
g.registrar('menu', 'jogar_memoria', 'fase1', true);
g.sugerir('menu');
```

## Como aplicar num repositório
1. Copie o arquivo da linguagem do programa para dentro dele, sem editar (atualizações vêm daqui).
2. Grave o banco/JSON na pasta de **dados do usuário** (ex.: `%LOCALAPPDATA%\<Programa>`), nunca dentro da pasta do programa instalado.
3. Chame `registrar` nos pontos de decisão (ação concluída = acerto, desfeita/erro/cancelada = erro).
4. Mostre `sugerir` onde fizer sentido (atalhos, "próximo passo").
5. Teste automatizado do repositório: registrar → reabrir → sugerir → exportar MNEMOS.

## Testes
`python -m unittest test_grafo_aprendizado` (10 testes) e `node test_grafo_aprendizado.js` (10 testes).
