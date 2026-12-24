# ORFEU — revisão 24/12/2026

**Estado técnico:** Backup candidato homologado no escopo; R6 global não recuperado.

- Documento anterior: [37 - ORFEU.docx](../../../37%20-%20ORFEU.docx) (Word preservado integralmente)
- Documento anterior: [37 - ORFEU - RODADA 15A.md](../../../37%20-%20ORFEU%20-%20RODADA%2015A.md) (histórico preservado)
- Documento anterior: [37 - ORFEU - Rodadas 15B e 15C.md](../../../37%20-%20ORFEU%20-%20Rodadas%2015B%20e%2015C.md) (histórico preservado)
- Companheiro Markdown existente: [37 - ORFEU.md](../../2026-12-15/revisao-integral/37%20-%20ORFEU.md) (referência de continuidade).

## Resultados e evidências
Backup/portabilidade R1, source pin e7d0c603ed9f9431f060fba689c3f13317c96043; cloud 62/62, Windows 18/18 novos e 41/41 regressão, 1 skip alias por permissão do SO, 2 casos fonte colisão de caixa e 4 exclusões explicitadas no relatório. Sem música/áudio novo, teste sem mídia; sem alteração do instalado, temporários restantes zero. Hash backup_local.py e5ddd597777f56c2a22515bb3b82320357a2307212093a3cf3ff22acd80e9386. R6 exata ausente: não confirmar homologação das dez mesas, inteligência vocal ou separação ampla. Histórico [calibração R1](https://github.com/douglascorreacavasso/ORFEU/commit/b4b318ec52a18100f9b18bd5f0183e683a490ee9), separação ampla reprovada. Código e provas backup privados, commit atualizado ainda não confirmado. Limite MAX_BYTES/MAX_FILES de extração é proteção. Corte silencioso `prog[:12]` metadata na fonte pinada identificado; corrigido em [commit 127cd3e](https://github.com/douglascorreacavasso/ORFEU/commit/127cd3ea4e28d8f4780ab1790c245ec31f4cfca7): prévia padrão 12 preservada, paginação/total/omitidos explícitos, janelas configuráveis; 5/5 NumPy com matrizes sintéticas, sem áudio ou música. UI/pipeline de áudio real ainda não validados.

## Regra de promoção
Experimentos e candidatos não equivalem a versão estável, instalação, produto aprovado ou autorização externa. Preservar originais, grafo, aprendizado e negativos; avaliar com prova real e aval explícito antes de promoção. Códigos sem confirmação de commit específico nesta revisão permanecem pendentes de publicação verificada. Pacotes privados permanecem privados; não publicar mídias, chaves ou logs sensíveis.

[Índice da rodada](README.md) · [Princípio de exploração e governança](GOVERNANCA-APRENDIZADO.md).
