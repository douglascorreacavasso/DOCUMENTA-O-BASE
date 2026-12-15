# Consolidação Word — candidatos para revisão

O gerador ferramentas/consolidar_word.py lê o índice e as revisões individuais fixadas, cria até 49 cópias atualizadas de Word públicos e quatro candidatos novos (54–57). Os quatro projetos privados são omitidos. Inclui os títulos dos commits retornados e as fichas correntes 38, 39, 54–57; a fonte Markdown fixada mantém URLs completas. Não altera arquivos originais, não gera novas capturas, não homologa produtos, não publica documentos automaticamente.

## Executar
Instalar Python 3.11 e python-docx==1.2.0. Na raiz: python -m unittest discover -s testes_word -v e python ferramentas/consolidar_word.py --out candidatos-word --revision SHA_COMPLETO_DA_REVISAO. Usar pasta nova. O workflow [Candidatos Word](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/workflows/candidatos-word.yml) gera artefato e manifesto com SHA-256, bloqueios e preservação.

## Portões
1. Pacotes originais protegidos/assinados ou inconsistentes são bloqueados. Conferência XML dos elementos originais e igualdade de bytes das demais partes do ZIP, inclusive mídias.
2. Renderizar cada candidato em PDF/PNG e verificar visualmente todas as páginas, estilos, cabeçalhos, imagens, sumário e legibilidade.
3. Revisar tecnicamente diferenças, fontes, capturas, versões e dados divulgáveis. O artefato é candidato, não documento oficial.
4. Após aprovação, incorporar apenas os arquivos aprovados em commit separado e registrar hash/rollback; não criar novas cópias oficiais concorrentes.
