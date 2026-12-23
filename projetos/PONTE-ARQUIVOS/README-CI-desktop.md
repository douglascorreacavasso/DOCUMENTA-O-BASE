# PONTE Arquivos desktop R1 — encerramento CI
Código verificado byte a byte: commit `59da46a7a1f505e19929ca5f8ae75cf99248e0e9` na branch candidata (8 arquivos). Main intacta.
- Workflow Windows: [51269931965](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/51269931965), conclusão **success**.
- Etapas verificadas: dependências no CI, TLS loopback e GUI fonte, PyInstaller onedir sem UPX, GUI congelada smoke, SHA256 EXE no artefato, upload.
- Artefato [PONTE-Arquivos-Windows-candidate](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/51269931965/artifacts/17635443336), 16.137.865 bytes, SHA256 do arquivo compactado do Actions `e7b8e2471a20ae2696b31ceb9e5432d2f57aad66ac903e3ed4148b503b0b894a`. O SHA do executável individual está no arquivo exe-sha256.json dentro do artefato; não confundir com SHA do pacote.
- Testes locais E: 22 aprovados, 1 skip symlink devido a privilégio; junction NTFS real recusada separadamente; GUI retirada criada sem listener. TLS real somente loopback, Android não homologado em aparelho físico. Nenhuma instalação, nenhuma alteração do firewall/AV, nenhuma cópia de arquivos reais.
