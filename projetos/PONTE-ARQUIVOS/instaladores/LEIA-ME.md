# PONTE Arquivos 0.2.0: instaladores

- `PONTE-Arquivos-Setup.exe`: Windows 64 bits, instala sem administrador. Sem atualizador, serviço ou tarefa agendada.
- `PONTE-Arquivos.apk`: Android 8 ou mais novo. O QR Code "1. Baixar no celular" do programa aponta para este arquivo neste ramo (`entrega/ponte-arquivos`): não renomeie nem apague o ramo sem mudar `APK_URL` em `desktop/gui.py`.
- `SHA256.txt`: soma de conferência dos dois.

## Usar
1. Abra o programa no PC. Os dois QR Codes aparecem sozinhos.
2. Leia "1. Baixar no celular" com a câmera e instale.
3. Leia "2. Conectar o celular" com a câmera ou com o botão Ler QR Code do PC, no aplicativo. O sinal verde aparece nos dois lados.
4. No celular, escolha os arquivos ou a pasta e toque em Copiar ou Mover.

O QR Code de conexão se renova sozinho a cada 5 minutos e muda quando o programa é aberto de novo. O vínculo vale 12 horas ou até o programa fechar. O envio é do celular para o PC, só do que for escolhido.

## Gerar de novo
- Windows: `windows/GERAR_INSTALADOR.bat`.
- APK: `gradle assembleRelease` em `android/`, com `PONTE_KEYSTORE` e `PONTE_KEYSTORE_SENHA` apontando para a chave de assinatura, que não fica neste repositório. Sem a mesma chave o Android recusa atualizar por cima.
