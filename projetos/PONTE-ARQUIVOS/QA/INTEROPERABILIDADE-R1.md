# PONTE Arquivos — interoperabilidade real Android/Windows (R1)
## Veredito delimitado
**APROVADO** no contrato de rede entre as fontes reais `PinnedClient.java` e `Protocol.java` da branch Android, compiladas sem mudanças para JVM17 com JSON-Java, e o receptor Python Windows real. Runner Windows hospedado, TLS loopback 127.0.0.1, arquivos temporários sintéticos. **Não é homologação física Android, SAF ou Wi-Fi de casa**; a remoção de fixture foi via Java Files.delete apenas após guardas da mesma lógica. Nenhum PC/SDK/AVD/firewall ou arquivo pessoal foi alterado.

## Identidade e prova
- Android fonte herdada do commit `26f90a2488d55a868c6353f82adedadbd053cfed`; sem alteração dos arquivos publicados.
- Desktop checkout exato `59da46a7a1f505e19929ca5f8ae75cf99248e0e9`.
- Fixture compilada/testada no commit `610e1ea79b6e1133d2df075dfdc93b96534664c2` na branch isolada `candidate/ponte-arquivos-integration-r1`.
- [CI Windows verde, run 51305417975](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/51305417975), build JVM 21s, receptor Python 3.12 + cryptography 46.0.5 no runner.
- [Recibo JSON em artefato 17651740301](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/51305417975/artifacts/17651740301), ZIP SHA256 `2bd546dce25cd39de96af6b2acaaeacb42613973101b7ae5a6e7a9a647ee5c49`.
- Não contém token, código, pin, caminho privado ou arquivo real.

## 13 checks explicitamente verdadeiros no log
1. Pin TLS falso rejeitado.
2. Recibo do copy autenticado, SHA/tamanho/ID/nome íntegros.
3. Origem do copy preservada.
4. Repetição do mesmo UUID idempotente (sem duplicação).
5. Move fixture remove origem somente após HMAC e guardas verificadas; destino SHA conferido.
6. SHA errado → 422, origem preservada e sem arquivo de destino.
7. Recibo inválido ou origem alterada bloqueia guarda de exclusão.
8. Código pareamento não reutilizável.
9. Reassociação exige confirmação explícita do mesmo endpoint.
10. Reinício REAL no mesmo endereço e porta, journal persistido e reaberto, novo certificado.
11. GET mesmo UUID após reinício retorna HMAC válido para token atual.
12. Receipt do token anterior rejeitado.
13. Corrupção destino mantendo o mesmo tamanho → 409 e arquivo original sintético íntegro.

O orquestrador também conferiu SHA dos dois arquivos de destino, ausência de duplicatas, origem do copy e da transferência falha preservadas. O APK real permanece a compilação CI Android anterior com assinatura debug. A próxima homologação exige celular físico e escolha de arquivo descartável pelo SAF, sem mudar proteções de rede.
