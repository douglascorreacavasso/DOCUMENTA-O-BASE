# CROMAVÉU 0.51.7 — correção mínima de abstenção e retomada explícita

Overlay sobre R6 sanitizada, sem substituir histórico. Apenas miner.py, entry_final.py, versão e metadados launcher. Segmentação OTA insuficiente é hipótese abstida, nunca observação inventada. A retomada explícita da falha previamente registrada exige SHA da fonte, erro exato e SHA do checkpoint, não relança GrabCut aleatório, guarda o erro e o checkpoint anterior em auditoria e retoma no passo 2. Nenhum worker iniciado pelo retry. Não confundir análise OCR/OCROTA com aprovação humana ou treino.

## Reprodução
`python apply_0517.py --base CAMINHO_R6 --output PASTA_NOVA` valida hashes LF, copia apenas para diretório novo. Configure dependências autorizadas conforme R6 (`CV_OTA_ROOT`, `CV_OCROTA_MOTORS_ROOT`, `CV_FACTORY_REPOS_ROOT`, `CV_REFERENCE_ROOT`, `CV_TESSERACT`, `CV_PYTHON`) e execute `python -B -m unittest test_retry_contract -v` no checkout reconstruído. Teste sintético de contrato, não imagem real do usuário.

QA nativa local real: duas falhas históricas em cópia isolada, rejeições HTTP 403/422, retry explícito de ambas, reexecução do detector proibida, OCR/contorno/layout/fábricas independentes e audit preservado. Instalador local 397 arquivos, 392 intactos, ícone original exato, 5/5 clean/upgrade/repair/rollback/clean com AppId e perfil QA isolados. Setup de produção executado posteriormente após fechamento normal, conforme atualização abaixo. Prova sanitizada; nenhuma referência, imagem, banco, checkpoint privado, DLL ou EXE publicado.

A revisão pública corrige também a configuração sanitizada de ambiente OCROTA (alias CV_OCROTA_MOTORS_ROOT). O aplicativo local já usava o caminho correto; não é mudança de motor de produção.

### Implantação local confirmada
Versão 0.51.7 instalada com 397/397 arquivos verificados, workspace integral preservado, duas falhas e checkpoints mantidos. Após nova abertura, duas retomadas auditadas nativas preservaram a negativa de OTA e moveram somente os dois itens para pendente no passo 2. Estado observado antes de reiniciar a mineração: 787 itens, 665 pendentes, 113 concluídos, 0 erro e 9 quarentenas. Nenhum worker foi iniciado pelo retry. Prova sanitizada atualizada, sem SHA de imagens pessoais ou conteúdos de checkpoint privado.
