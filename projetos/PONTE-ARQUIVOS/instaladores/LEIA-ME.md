# PONTE Arquivos 0.1.0: instaladores

- `PONTE-Arquivos-0.1.0.apk`: Android 8 ou mais novo.
- `PONTE-Arquivos-Setup-0.1.0.exe`: Windows 64 bits, instala sem administrador. Sem atualizador, serviço ou tarefa agendada.
- `SHA256.txt`: soma de conferência dos dois.

## Usar
1. No PC, escolha a pasta de destino no E:, troque o IPv4 de 127.0.0.1 para o endereço da rede de casa (192.168...) e clique em Iniciar receptor.
2. No celular, no mesmo Wi-Fi, preencha endereço, porta, fingerprint e o código de 8 dígitos (vale 5 minutos) e toque em Parear.
3. Escolha os arquivos e toque em Copiar ou Mover. O envio é do celular para o PC e só do que você escolher; não é sincronização automática.

O fingerprint muda cada vez que o receptor é iniciado, então o pareamento é refeito.

## Gerar de novo
- Windows: `windows/GERAR_INSTALADOR.bat`.
- APK: `gradle assembleRelease` em `android/`, com `PONTE_KEYSTORE` e `PONTE_KEYSTORE_SENHA` apontando para a chave de assinatura. A chave não fica neste repositório; sem a mesma chave o Android recusa atualizar por cima.
