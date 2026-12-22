# MOTRIZ: Cinema 4D 2023.1

Catálogo de 52 operações da API pública documentada para arte e modelagem virtuais. A instalação Windows examinada contém Cinema 4D, c4dpy e Commandline 2023.1.1. Os três executáveis têm Authenticode válido de Maxon Computer GmbH. As referências foram verificadas na documentação oficial do [SDK 2023.1.0](https://developers.maxon.net/docs/py/2023_1/index.html), por edição e símbolo. Isso não indica que o código interno do produto foi estudado, nem garante equivalência de todas as funções com a revisão instalada.

| Componente Windows | SHA-256 (observado; não redistribuído) |
| --- | --- |
| Cinema 4D.exe | 18c787e90f1b48ae152f0e47a574f2d28611ca9f7223b5e4dd11bc1a91a3663b |
| c4dpy.exe | e3691a5a1330ce159d9fa20328abf925be2b08bc7db6123587c5c4760a231015 |
| Commandline.exe | 97f291e1c03c84a1c8861fda2286846e6e44b6c192010ebde0e9d37f19d964a84 |

## Resultado e observações
- 52 envelopes em `eventos-cinema4d.jsonl`: cada um preserva edição, símbolo, URL oficial, dependências, guardas, entradas/saídas e receita de QA proposta. A classe de evidência de todos é **documentada; não executada**. Não há recibos Maxon nem amostras para treinamento.
- Escopo: documentos de cena e seleção, atributos geométricos, árvore e pose, cálculo de limites e matrizes, cubo paramétrico, edição de faces/pontos, material clássico e shaders, cantos UVW, câmera/luz virtual, animação por trilha/curva, render e passagem save/load/export.
- Seis expressões aritméticas explicitadas, restritas aos contratos de matriz afim, limites locais e conversão racional quadros/segundo. Doze vetores independentes foram comparados com resultados escritos manualmente em Python padrão Windows. São **oráculos matemáticos, não medições do Cinema 4D**. Não inferimos equações do motor de render, projeção, interpolação ou irradiação não documentadas.
- A árvore usada por receita exige distinguir transformação local, mundial e parâmetros relativos congelados. UVW trabalha por canto de polígono; alterar UV não implica recalcular a malha. Camera ativa de viewport depende de BaseDraw preexistente. Os formatos de exportação dependem de saver instalado e de licença; a presença do binário não valida GLTF/FBX, renderizadores ou plugins.
- A [Maxon documenta](https://developers.maxon.net/docs/py/2023_1/manuals/introduction/python_c4dpy.html) que c4dpy requer instalação válida e ativação inicial específica. Não confirmamos ativação CLI prévia sem tocar conta. Não executamos c4dpy, Commandline, GUI ou ferramentas de licenciamento e não lemos credenciais/configurações de conta. Próximo passo, se a CLI já estiver ativada em ambiente autorizado: documento isolado em memória, cubo próprio, hierarquia, UVW, material e curva, depois render pequeno e exportação de formato comprovadamente disponível. Não contar essa receita como concluída.

## Reprodução do catálogo
`py -3.14 -B validar_catalogo.py (validador local, não incluído neste pacote documental)` verifica endereços, referências entre operações e classe de evidência, e reexecuta os oráculos de matemática. Nenhum acesso ao binário Maxon, projeto real, rede, conta ou software terceirizado.

Publicação contém apenas metadados de procedência, contratos e receitas originais e prova matemática própria. Cinema 4D é proprietário; não são redistribuídos código, recursos, documentação copiada, binários, plugins, assets ou projetos Maxon. Não houve engenharia reversa.


## Consumo operacional isolado

52 contratos documentais aceitos por MRC/MNEMOS no primeiro passe; segundo passe 52 repetidos e 0 novos. Ledger 52, recibos nativos Maxon 0, rótulos treináveis 0 e nenhuma promoção. Os logs agregados acompanham este catálogo.
