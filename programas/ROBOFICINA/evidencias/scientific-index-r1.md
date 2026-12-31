# Índice científico documental ROBOFICINA R1

**Candidato de consulta, não integração.** Índice de oito dossiês publicados em três frentes de pesquisa. 35/35 arquivos recuperados via commits imutáveis, SHA256 de conteúdo UTF-8 recalculado, 5/5 vínculos de hash de dados e QA confirmados. Não contém cópia dos CSV, séries, diagramas, código de terceiros ou valores brutos; aponta para arquivos originais próprios em commits e blobs. 48 entradas de fonte, 47 chaves canônicas DOI/URI (46 externas e uma referência cruzada interna); não significa 46 estudos ou conjuntos independentes. Identificamos explicitamente Messimer et al. 10.3390/jmmp3010006 em FDM R1/R2 como uma só fonte. Mendeley pendente já citado em R1 e novamente discutido em R2, sem dados ingressados. Licenças, escopo e status conservados; não foi feita nova pesquisa externa.

## Separações obrigatórias

| Dossiê | Unidade correta de contagem | Estado |
|---|---|---|
| FDM R1 | 17 referências; zero bases brutas admitidas | referências, conflitos e licença restrita |
| FDM R2 | 231 condições, 693 médias e SE; artigo relata 2310 corpos, 6930 medidas originais | referência; MPE HOLD |
| FDM R3 | 27 amostras de folga em 9 condições, 18 células fatoriais não observadas; 30 corpos de geometria e 7 agregados | referência, não misturar réplicas |
| FDM R4 | 54 corpos com dois desfechos, 5 condições de tração/15 corpos e 8 XCT, 9 condições tração/27 corpos, 39 ensaios fluência/27 condições | referência e campos HOLD |
| Soft R1 | 62 células observadas (incluem 2 zeros), 22 ausentes, 12 adicionais; 15 pares força/deslocamento, 3 deslocamentos de objeto delicado | referência; comparador/sensor não calibrado HOLD |
| Calibração R1 | 15 fontes externas, 1 cruzamento interno, 13 valores de referência, 21 controles de software | referência e sintético |
| Calibração R2 | 300 ensaios agrupados de trajetória (225/75), 159675 pares numéricos; 12 séries líquidas (10/2), 3204 pontos | correções rejeitadas, documentação apenas |
| Calibração R3 | 13 grandezas de esquema, 43 checks, duas sessões fixture, zero medições físicas | protocolo sintético |

**Inconsistências decisivas preservadas:** FDM R2 53 contradições de sinal MPE e 241 diferenças aproximadas (campo HOLD); FDM R3 9 condições × 3 amostras, não 27 condições; FDM R4 não contar UTS/alongamento como dois corpos, XCT não parear automaticamente com tração, flexão quantizada, módulo aparente e precisão limitados, temperatura da fonte suspeita, a relação aritmética da taxa de fluência (25/39) não prova lei física e está em HOLD. Soft R1 zeros reais são subconjunto dos observados, não somar; SD publicada corresponde ao denominador populacional, diferenças em resumos de deslocamento/erro, comparador repetido não é 15 predições independentes; força de objeto delicado e conversão de unidade arbitrária inexistentes. Cal R2 coordenadas anéis não têm unidade conhecida nem referência externa comprovada, sem conversão; amostras ao longo de uma trajetória não são ensaios independentes; altura de líquido não é pose de robô. Cal R3 passou somente estrutura de fixture e controles negativos, não autenticação de instrumento ou evidência física.

## Consulta candidata

[Índice JSON](scientific-index-r1.json) lista commits/blobs/caminhos, SHA256, unidades de contagem, fontes/licenças, gates, separação de tipos e condições. Consulta deve devolver fonte e estado, não prover parâmetro. REFERENCE_ONLY, HOLD, SYNTHETIC_ONLY, INDETERMINATE são estados documentais; ausência de evidência resulta INDETERMINATE e bloqueia promoção. HOLD específico vence a licença permissiva. Não usar prova de outra geometria, material, unidade ou aparato como calibração local. Não agregar as contagens em "número de experimentos" nem somar os pontos correlacionados. Nenhum acesso a DADOS, grafo ativo, hardware ou software instalado.

## CI reprodutível, sem hardware

[Verificador de índice](verify-scientific-index-r1.mjs) é um módulo Node somente leitura dos objetos Git locais de uma **esteira de CI** que já tenha acesso autorizado aos commits pinados (não clonar no PC do usuário). Executar da raiz do repositório: `node programas/ROBOFICINA/evidencias/verify-scientific-index-r1.mjs`. O wrapper utiliza Git show/rev-parse com argumentos separados, caminhos validados e revisão de pin SHA1, SHA256 e bytes, regras de schema e contagens sem executar os arquivos lidos. Se o objeto não estiver disponível, deve falhar; não substituir por branch main nem seguir URL externa. Nenhuma configuração de CI ativa foi alterada.

[Recibo de QA](scientific-index-qa-r1.json): núcleo do mesmo verificador foi executado no V8 hospedado sobre conteúdo recuperado do conector Git, SHA256 calculado e testado; 88 checks positivos e 7 mutações rejeitadas. Wrapper Node/Git não executado por computador cloud offline. Não confundir com teste de instalação ou integração. Este índice permanece candidato.
