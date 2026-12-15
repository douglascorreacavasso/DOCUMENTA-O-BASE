# 28 — MRC: adequação física de raiz

**15/12/2026 — correção da primeira etapa de adequação.**

A inclusão anterior de `scripts/auditar_protocolos.py` não reorganizou o repositório. A inspeção da raiz e a captura fornecida pelo autor confirmaram essa lacuna. Nesta rodada o escopo é exclusivamente MRC, não os outros 55 programas.

## Alteração física comprovada
- Base: `85fc5d8feaf6e63b9b60c3c8254a7933a67b1f5b`.
- [Commit de reorganização](https://github.com/douglascorreacavasso/MRC/commit/73085788432340c88fe9c92907f4022a63fec57b): 14 diretórios anteriores movidos para `programa/`, preservando relações internas. 533 arquivos rastreados antes/depois; 527 realocados; zero arquivos originais ausentes ou com SHA de blob alterado nesse commit.
- [Integração na main](https://github.com/douglascorreacavasso/MRC/commit/ba9981099144c7a5a64ed990609c3cb80c846153): caminhos de README e documentação corrigidos; raiz consultada após integração: .gitattributes, .gitignore, README.md, documentos/, index.html, programa/, scripts/.
- [Regressão PTSA](https://github.com/douglascorreacavasso/MRC/actions/runs/49475264505): job de comparação aprovado. Duas rotinas reais, `mega_cruzamentos_temporais.py` e `mcr_sexta_dezena.py`, produziram JSON idêntico byte a byte antes/depois; sintaxe JS do painel também verificada. Não implica aprovação de todos os scripts históricos.

## Instalador
[Branch isolada](https://github.com/douglascorreacavasso/MRC/tree/ptsa/organizacao-mrc-20261215): fonte de aplicativo Windows .NET/WinForms com WebView2 para abrir o APP_V3 existente em janela própria e manter perfil local separado; Inno Setup com AppId estável, atualização na mesma pasta, reparo e bloqueio de downgrade. O CI Windows compila, testa instalação/atualização e verifica a abertura do painel real. A publicação binária depende dos resultados. O painel usa os dados já empacotados; inventário de projetos privado continua excluído e não se deve afirmar que os motores legados foram integrados ao EXE.

## Pendências
Homologar instalador, confirmar existência física do EXE e hash na raiz, atualizar index com download real, comprovar dependências e caminhos de motores legados, validar instalação em computador físico e rollback. As cópias locais do autor precisam receber o pull; arquivos locais não rastreados não são removidos automaticamente e devem ser preservados. Não executar git clean/reset para organizar dados locais.

Não contabilizar esta alteração como adequação integral dos demais projetos.
