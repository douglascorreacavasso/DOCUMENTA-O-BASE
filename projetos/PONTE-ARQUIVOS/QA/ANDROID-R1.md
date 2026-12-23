# PONTE Arquivos Android R1 — prova CI aprovada
- Commit fonte compilada: `6fb46dfbb2665f7e5229399cf7d98c46dfe11dd7` em `candidate/ponte-arquivos-android-r1`.
- [GitHub Actions run 51270127379](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/51270127379) — verde: JDK17, Gradle8.9, Android Gradle plugin8.7.3, API35; `testDebugUnitTest assembleDebug lintDebug` concluídos em 47s.
- [Artefato APK debug GitHub ID 17636051714](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/51270127379/artifacts/17636051714), contém APK assinado debug, SHA256SUMS.txt e XML unitário. Artefato ZIP digest: `cf8f87af3af725a0dcea256d46dc25c44a7b3a2cbb290cda12daeaf4ed2e522c` (não é hash do APK).
- **APK SHA256:** `992791589647ecc6716e0a3c77071598c640545798a87b748c2f901aa3dc98a7`.
- Certificado debug APK SHA256: `aadcf4c46b145cdefa88431bb4f7786faaad138cc2da5c9082ea27e8fd369524` (não confundir com certificado HTTPS do PC).
- assinatura verificada via apksigner. Oito métodos @Test da suíte de protocolo: HMAC cross-vetor receptor, pin/endpoint LAN/WAN, nomes Windows, tamanho/hash e recibo, guardas de exclusão, re-pair token novo e reassociação explícita mesmo endereço. Gradle test task verde, XML incluído no artefato.
- Receptor desktop candidato separado: https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/tree/candidate/ponte-arquivos-desktop-r1/projetos/PONTE-ARQUIVOS/desktop, journal durável e contraprovas pós-restart pelo agente desktop. 
## Limites
APK debug, compilação real e testes JVM, sem emulador/dispositivo físico ou fluxo SAF/remoção físico homologado. Não foram instaladas dependências no PC do usuário. A reassociação precisa ser manual com fingerprint novo confirmado no mesmo endereço e pasta, sem gerar UUID novo ou executar transferência automaticamente. A autenticação HTTPS e o recibo assinado são condições de exclusão, não uma promessa de atomicidade do provedor SAF. O artefato é candidato de teste, não entrega final de produção.
