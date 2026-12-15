# Consolidação Word — candidatos para revisão

O gerador ferramentas/consolidar_word.py lê o índice e as revisões individuais fixadas, cria até 49 cópias atualizadas de Word públicos e quatro candidatos novos (54–57). Os quatro projetos privados são omitidos. Inclui os títulos dos commits retornados e as fichas correntes 38, 39, 54–57; a fonte Markdown fixada mantém URLs completas. Não altera arquivos originais, não gera novas capturas, não homologa produtos, não publica documentos automaticamente.

## Executar
Instalar Python 3.11 e python-docx==1.2.0. Na raiz: python -m unittest discover -s testes_word -v e python ferramentas/consolidar_word.py --out candidatos-word --revision SHA_COMPLETO_DA_REVISAO. Usar pasta nova. O workflow [Candidatos Word](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/workflows/candidatos-word.yml) gera artefato e manifesto com SHA-256, bloqueios e preservação.

## Portões
1. Pacotes originais protegidos/assinados ou inconsistentes são bloqueados. Conferência XML dos elementos originais e igualdade de bytes das demais partes do ZIP, inclusive mídias.
2. Renderizar cada candidato em PDF/PNG e verificar visualmente todas as páginas, estilos, cabeçalhos, imagens, sumário e legibilidade.
3. Revisar tecnicamente diferenças, fontes, capturas, versões e dados divulgáveis. O artefato é candidato, não documento oficial.
4. Após aprovação, incorporar apenas os arquivos aprovados em commit separado e registrar hash/rollback; não criar novas cópias oficiais concorrentes.

## Correção da primeira CI
A [execução 49606405549](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/49606405549) falhou no teste de preservação com BadZipFile: a escrita reutilizava ZipInfo e mutava o offset do pacote de origem. [Correção 1cc0fe7](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/commit/1cc0fe7ac6b8472ad46b945bb88b58f5891e0c95) copia o metadado antes de escrever, mantendo as verificações. A nova execução [49617735940](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/49617735940) já passou os quatro testes unitários na consulta, com geração do acervo ainda em andamento naquele momento.

## Resultado confirmado da segunda CI

[Execução 49617735940](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/49617735940) — concluída com sucesso, job 152804232005. Log verificado: quatro testes unitários aprovados; 53 candidatos gerados, zero bloqueados, quatro privados omitidos; verificação Git dos Word originais aprovada. São 49 cópias existentes e quatro documentos novos, não publicações oficiais. A verificação do consolidado compara XML dos elementos originais e conteúdo das demais partes ZIP; isso não comprova equivalência visual.

[Artefato de candidatos](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/49617735940/artifacts/16915493834): 133531318 bytes, SHA-256 do ZIP informado pela CI feb7b3eaa67cd1cee827ab7c3d108439e697e59ed429e7e5a26bfdb12512a06f, expiração 29/12/2026 às 18:40 UTC. Contém manifesto e candidatos. O snapshot de geração é 1cc0fe7ac6b8472ad46b945bb88b58f5891e0c95; mudanças posteriores não estão automaticamente nos Word. A revisão visual de todas as páginas e a incorporação ao acervo oficial continuam pendentes. Nenhum Word oficial foi substituído.
