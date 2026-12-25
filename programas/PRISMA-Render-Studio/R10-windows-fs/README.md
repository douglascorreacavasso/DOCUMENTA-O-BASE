# PRISMA R10 — backend de cache local Windows (candidata isolada)

R9 `e296722f1da0e10b41af69fe31fa48045170919e`, gateway SHA-256 `626fa515df6de3a85f6ad792e1dd9554c52feaed971ebf46dd3035f9bb8c67de` preservados. A R10 mantém o backend Linux flock/renameat2, o renderer silencioso R3 byte-exato, o protocolo e validações de recibo R5. A chave de novos tickets muda com o pin do gateway e do backend; entradas comprometidas R9 ainda são legíveis. Não misturar processos R9/R10 usando o mesmo cache durante uma tarefa nem migrar stages antigos automaticamente.

## Caminho Windows
- Windows NTFS local em volume fixo, pasta-pai local privada e confiável, perfil de usuário normal. Recusa UNC, reparse em ancestrais/root/stages, raiz de volume não privada, DACL aberta, ACL indefinida, objetos inesperados e links rígidos em artefatos/locks. Cria raiz com DACL protegida, usuário atual + SYSTEM + Administradores (contas privilegiadas permanecem confiáveis). Raízes existentes não são reconfiguradas. ACEs não compreendidas são rejeitadas conservadoramente.
- Lock persistente de zero bytes, CreateFileW aberto sem compartilhamento de exclusão e LockFile exclusivo de um byte além do fim, sem truncar. Valida atributos e identidade do arquivo por volume/ID; caminho inseguro não é migrado; lock liberado pelo kernel ao terminar processo. MoveFileW sem substituição, sem cópia, mesma pasta. O backend POSIX não usa o módulo Win32.
- Dados de arquivos continuam com flush/fsync. No Windows, o checkpoint de diretório só valida tipo e ACL: não se afirma equivalência de fsync de diretório nem durabilidade após falta de energia. O objetivo é tolerar encerramento do processo cooperativo, depois verificar conteúdo e recibo, preservar resíduos incompletos em quarentena e distinguir aprovação.
- ORIGAMI mantém integração R9 intacta; integração Windows R10 de ORIGAMI ainda não foi migrada.

## Provas
Nuvem Linux/Python 3.12.16: **13/13** grupos novos/dirigidos em `test_windows.py --require-render`, usando FFmpeg/ffprobe locais e R5 real. Inclui lock multiprocesso, recuperação após SIGKILL, recibo+bytes, aprovação explícita, colisão até contra destino vazio, hardlinks e compatibilidade da entrada R9. `proof-linux.json` contém resultado observado. R10 não substitui R9 antes da homologação. O ensaio Windows usa APIs nativas e testes de encerramento do processo; se FFmpeg ausente, usa bytes de fixture não-media e mock de recibo **somente** para o protocolo do Gateway, sem provar render, decode ou vídeo no Windows. Resultado Windows separado; não confundir CI com homologação do PC do Douglas. Não há afirmação de prova em Windows até obter resultado nativo.

## Referências primárias
- https://learn.microsoft.com/windows/win32/api/fileapi/nf-fileapi-lockfile
- https://learn.microsoft.com/windows/win32/api/fileapi/nf-fileapi-createfilew
- https://learn.microsoft.com/windows/win32/api/winbase/nf-winbase-movefilew
- https://learn.microsoft.com/windows/win32/api/aclapi/nf-aclapi-getnamedsecurityinfow
- https://learn.microsoft.com/windows/win32/api/sddl/nf-sddl-convertstringsecuritydescriptortosecuritydescriptorw

Acesso concorrente não cooperativo, cache em rede, ReFS/FAT, conta com ACL complexa, recuperação após falha do sistema/energia e integração de UI não homologados. Nenhum cache do usuário, media privada, instalação, modelo, áudio ou peso alterado. Teste isolado com fixture silenciosa autoral ou bytes não-media.
