# Rodada V0.3 — serviços especializados e circuito local
16/12/2026. Desenvolvimento publicado nos seis repositórios, preservando os ícones, as telas existentes e as redes internas.
| Programa | Commit funcional | Entrega | GitHub Actions |
|---|---|---|---|
| Pesquisador | 28975c9b48f59b156d64a401f5bd32c87420bd75 | ResearchPack com cinco técnicas anotadas, deduplicação de URL e fatos próprios | 49939234590: success |
| Criador | 69ae13bb7e61b4665aa50ad5acc0cae6dd7438b0 | CreativePack com três variantes textuais e revisão vinculada ao ResearchPack | 49939333623: success |
| Publicador | 895e44bb0383618a2a9ef3bc9b115d0e3f222cd0 | Fila SQLite, intenção idempotente, fuso, cancelamento local e exportação assistida | 49939498104: success |
| Analista | c508ab8680bcacd5fd6f5c6dc3648cf2a6e77c0d | AnalysisReport por campanha/variante, cobertura, deduplicação e taxas ponderadas | 49939772345: success |
| FOTON | 53d0406c1277f7d13e4e3cb30e8eaf8f6a15a3e0 | Validação de receita congelada em originais separados por hash, evidência negativa e exportação | 49939651108: success |
| Marketron | 0508af2b42be6d1c9ac8a932c95dceadd6a2e1f0 | Ponte de arquivos e revisão/solicitação de distribuição, sem envio externo | 49939919799: success |
## Integração
Marketron commit 4ce79052ca3c09c14b73a2b8eaecb0741437cd00 adiciona workflow Linux/Windows que obtém versões fixas dos cinco outros repositórios, executa seus CLIs com dados fictícios, verifica pesquisa→criativo→aprovação→fila→exportação sem publicação→análise→gerente, calibra e valida FOTON e confere os seis SkillExperiencePacks contra JSON Schema. Run 49940124402 em execução na consulta inicial; não contar como aprovado sem resultado. Os testes individuais acima foram confirmados.
## Fronteiras
A pesquisa usa referências anotadas, não consulta automática; o Criador gera texto, não artes ou vídeo por este contrato; publicação assistida não confirma postagem; análise é descritiva e não valida causalidade. FOTON distingue calibração e validação por hash, mas não garante amostra representativa ou independência semântica. Não há promoção automática de aprendizado; as redes registram experiências nas rotas existentes, com avaliações e limites documentados. Integração Nerael, motor Arch-Neural original, interface gráfica de todos os fluxos, pesquisa real, integração CMP, editor por camadas, testes de instalação limpa/atualização e demais bancadas são requisitos pendentes. Sem declaração de 100%.
