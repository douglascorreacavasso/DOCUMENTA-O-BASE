# PRISMA R8 – recuperação de locks após queda abrupta (candidato Linux)

Base preservada: PRISMA R7 `8a7829f7db67ebfe8d000a94d8ddee34e009a33b`. O teste compara cópia nativa R7 e candidata R8, em diretórios temporários privados. Execute `python -B test_crash.py` em Linux com Python 3.12, ffmpeg e ffprobe. Não modifica instalações, caches ou mídias reais.

## Resultado
13/13 verificações: SIGKILL real em processo independente mantendo trava de chave e quota; R7 deixou ambas permanentemente pendentes, R8 desbloqueou automaticamente pela liberação do kernel. Concorrente vivo continua bloqueado. Duas novas renderizações CLI R5 (mesma chave e outra chave) realizaram 1 encode + 1 probe + 1 decode cada. Repetição e leitura de recibo R7 realizaram zero encode/probe/decode. A ponte ORIGAMI nativa em dobra nova também comprovou reuso. Symlink, hardlink, arquivo não vazio e diretório de trava legado são recusados sem apagar. Quota exclui metadados vazios de trava.

## Limites e próximos passos
POSIX flock em arquivos persistentes privados e inode estável. Não suponha suporte no Windows, NFS ou volumes compartilhados; não execute versões concorrentes R7/R8 no mesmo cache. Resíduo de stage parcial permanece bloqueado para revisão manual, não apagado. Nenhuma recuperação de render abortado após criação do stage, migração, produção, aprovação visual ou instalação. Vídeos sintéticos, silenciosos e ilustrativos, não renderização geométrica fiel. Não há teste de ganho de tempo/qualidade, treino ou alteração de pesos. Provas detalhadas em proof.json. As cópias baseline foram preservadas; candidato altera R4 e pins R5/ponte, não o motor R3 nem ORIGAMI.
