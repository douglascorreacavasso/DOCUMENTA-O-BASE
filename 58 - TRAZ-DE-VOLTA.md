# 58 — TRAZ DE VOLTA (TOM / TRAZ O MORTO)

**Autor e idealizador: Douglas Corrêa Cavasso.**

Registro documental de 17/12/2026. Nome de apresentação provisório adotado conforme última orientação. Repositório existente preservado: https://github.com/douglascorreacavasso/TRAZ-O-MORTO-Recupera-o-Inteligente-de-Dados

Código candidato: commit `9a2f18631dca58eed415f076583acc69c08ca78a`, branch `dev/fundacao-01`, [PR #1](https://github.com/douglascorreacavasso/TRAZ-O-MORTO-Recupera-o-Inteligente-de-Dados/pull/1). Não mesclado. CI disparada, resultado pendente no momento da ficha. Sem release/EXE homologado, sem capturas reais nem testes de mídia física. O registro não substitui futura documentação Word cumulativa.

# TOM — arquitetura viva, revisão 1 (17/12/2026)

## Direção de produto
TRAZ DE VOLTA (nome provisório de apresentação), repositório TRAZ O MORTO. Aplicativo desktop Windows x64. Referência funcional Recuva: unidade → varredura → lista → seleção → recuperar. Nenhuma bancada técnica na abertura. Ferramentas aparecem apenas quando há contexto: sem achados, oferecer escavação; achados parciais, oferecer reparação; achados válidos, oferecer recuperação. Sem copiar marcas, assets ou código proprietário.
Abyss Blue: vidro real por superfície translúcida, azul-marinho #091a30, ciano #47d8ff, destaque #166add, ícone de disco e seta original. Efeitos discretos; modo opaco e contraste/teclado/navegação a homologar. Não mostrar simulações como leitura real.

## Núcleo e limites atuais
UI PySide6 → worker cancelável → fonte somente leitura → carving PNG/JPEG → validação → lista → exportação exclusiva com rechecagem SHA-256. Imagem regular ou unidade Windows experimental. Bloqueio do disco físico do sistema e do destino físico coincidente. Falhas de leitura interrompem; nenhum retry agressivo. Não há reparação, preview nem integração externa nesta rodada. Acesso direto precisa validação independente em Windows real, com mídia descartável. Sem garantia de recuperação de SSD/TRIM, dados sobrescritos ou mídia física danificada.
A recuperação de PNG/JPEG nesta versão é contígua, limitada a 32 MiB e 2.000 resultados. Não recupera nome/caminho original. Decodificação não prova igualdade com original. UI mostra somente dados observados. Nenhuma escrita na origem pelo motor; sistema operacional pode escrever em discos montados, portanto priorizar imagens offline e mídia protegida.

## Arquitetura evolutiva
Guardian (proteção, identificação física, permissões), Disk/Clone (imagens, mapas de leitura), Partition/FileSystem (metadados), Undelete/DeepScan (recuperação rápida e carving), Fragment (hipóteses), Fusion (proveniência, offsets, hashes e deduplicação), Verify (validadores), Restore (reparo em cópia), Pattern/MicroPattern/Mimic (investigação), Learning (experimentos versionados), Report (evidências). Adaptadores versionados: capacidades, plataforma, licença, hash, timeout, cancelamento, limites, proveniência, métricas e testes. Worker isolado e sem rede por padrão para cada motor externo. SQLite local para sessões; arquivos fora do banco. Operações de reparo só em cópias. Recuperado, reparado, reconstruído e regenerado são estados distintos.

## Catálogo externo: 69 candidatos do planejamento (não auditados nem integrados)
Núcleo: TestDisk, PhotoRec, QPhotoRec, The Sleuth Kit, Autopsy, Ghost Recover, Halim Recovery, SectorForge, NTFSTool, Digler, OpenSuperClone, GNU ddrescue.
Alternativas: OpenRecover, FileHound, FileRecoveryTool, RecovMe, BitBroom Rescue, Recovery Qt, SectorRec, FreePartition, Reclaim, WinFR Pro, Open Recovr, LostFiles, Salvage, Bulkhead, NullVeil, BreadCrumb, Kokino Forensic Toolkit, Recovery Rust.
Sistemas: NTFS-3G/ntfsundelete, NTFSRecover, MFT Rescue, ExtUndelete, ExtUndelete NG, Ext4Magic, FatCat, XFS Undelete, APFS Excavate, Synology BTRFS Undelete, Invweb DiskRecovery, Modern Linux Recovery Tool, HDDLive OSC.
Carving: Foremost, Scalpel, Magic Rescue, RecoverJPEG, SDRescue, Forsmost.
Complementos: FFmpeg, Untrunc, MediaCarve, FQLite, SQLRecover, SQLite Salvager, LibEWF, LibFSNTFS, LibFSAPFS, LibVShadow, LibBDE, Smartmontools, NVMe-CLI, QPDF, LibArchive, ExifTool, libmagic, Kaitai Struct, OpenCV, Tesseract. Validar identidade dos projetos, manutenção, licença e plataformas antes de incorporar; eliminar redundâncias e falsos candidatos. Primeiro motor externo alvo: PhotoRec em imagem; depois Sleuth Kit e TestDisk em modo análise sem escrita.

## Projetos próprios (30 referências)
MRC/MCRF: padrões binários e microestruturas; Fábricas de Regras/Receitas/Fórmulas/Metacognição: hipóteses, receitas e avaliação; RIP Studio/RIP: fluxos e UX; Pesquisador: pesquisa de formatos; CIS/FOTON/OTA/OCROTA/VOTRA: análise visual e restauração marcada; ORFEU/VID&A/BAIXAR VÍDEOS: audiovisual; ESCRIBA: OCR; NexSQL: interpretação; Infinity/BIM/HIP/NERAEL: assistência e hipóteses (HIP planejado); CAIN Lab/Autotelic: experimentos; CMP: integrações autorizadas; PLAYER/Studio Games/S3D: recursos 3D; GRAVA TELA: evidências. Nenhuma integração operacional ainda. Experiências aprovadas e anonimizadas/sintéticas retornam a seus repositórios mediante revisão; conteúdo pessoal nunca é publicado.

## Plano por etapas
1. Fundação segura e minimalista (candidata atual). 2. Metadados NTFS/FAT/exFAT, nomes e caminhos. 3. PhotoRec, TSK, TestDisk, fusão e checkpoints. 4. Clonagem e diagnóstico, partições, RAID, imagens forenses. 5. Outros sistemas de arquivos/motores auditados. 6. MRC/MCRF e fragmentação. 7. Laboratórios contextuais de mídia e documentos. 8. Regras, receitas e aprendizagem. 9. Otimização, acessibilidade, transparência profissional e preview isolado. 10. Homologação, distribuição EXE única com atualização/reparo/rollback e modo portátil.
Critérios: zero escrita não autorizada, hash original quando disponível, falsos positivos, ganho exclusivo, velocidade, consumo, cancelamento, retomada, instalação limpa. Testes sintéticos, CI Windows/Linux, teste físico independente e comparação Recuva/PhotoRec. Nenhuma conclusão presumida.
Protocolo universal e PTSA no DOCUMENTA-O-BASE. Página index é vitrine desktop, não app web. Licença própria pendente; não distribuir componentes de terceiros sem revisão.


## Rodada 02 — 0.1.0-alpha.2
Commit candidato `f2eebb7e08dcda94d675debfaaf7ea12306f6c08` no PR #1. CI anterior: Windows aprovado, Linux núcleo aprovado (3 testes), interface falhou por falta de libEGL.so.1. Nova CI em execução no momento do registro. Incluídos FAT16/FAT32 na raiz do volume, recuperação candidata de clusters livres contíguos (todas as cópias FAT), nome curto parcial, deduplicação e varredura profunda contextual PNG/JPEG. Novos testes sintéticos FAT16, FAT32, clusters ocupados, divergência entre FATs e formato desconhecido. Sem suporte NTFS/exFAT, subpastas, nomes longos ou partições nesta rodada; sem integração externa ou instalador. Ajuste de translucidez Qt, blur nativo pendente. Não homologado para discos físicos.

## Rodada 03 — 0.1.0-alpha.3 · Necromante
A alpha.2 foi aprovada na CI Windows/Linux (run 50053083347). Nova candidata `fd1f19bd39a148d04f8fdd9807d3282e07bad1bb` em PR #1: NTFS residente na primeira extensão MFT, verificação USA, nome Unicode e exportação por hash. Sem suporte aos dados não residentes ou MFT completa. Tema Necromante com vidro azul abissal, verde espectral, ametista, prata e ícone vetorial disco/caveira/seta; mantém a operação minimalista. Novo código e três testes NTFS publicados na branch de desenvolvimento; CI desta versão ainda não confirmada. Sem instalador ou homologação física, sem integrações externas. O nome do repositório original foi preservado.

## Rodada 04 — 0.1.0-alpha.4
Alpha.3 CI aprovada Windows/Linux (run 50090106298; 11 testes e smoke). Candidata `d98625a22f78f77d6b4b34423fcbeed28a7e9304` no PR #1: exFAT raiz, bitmap, checksum de boot e de conjunto, stream contíguo, nome Unicode; rejeição de inconsistências, sem reconstrução fragmentada. Quatro novos testes exFAT e fluxo Qt sintético de abrir/varrer/aprofundar/recuperar/conferir bytes, com três capturas previstas por ambiente. Falhas bloqueiam ações até nova análise. CI nova pendente; sem instalador, sem integração de motores externos e sem homologação física. Tema Necromante preservado.

## Rodada 05 — incremento experimental TSK
Alpha.4 aprovada Windows/Linux, fluxo gráfico e capturas (50114019003). Adaptador CLI fls/icat publicado (3cfa0b1), testes simulados (f3f29f6). Somente imagens regulares, destino separado confirmado pelo operador, exportação .bin sem sobrescrita e SHA-256. Sem homologação do motor real, integração gráfica ou instalador. Versão alpha.4 mantida.


## Rodada 05 — 0.1.0-alpha.5 candidata (19/12/2026)
Commit candidato `4119ee93b7dc5b31064cdec5a889bd56d4e97f8c`, branch `dev/fundacao-01`, PR #1 preservado; main não alterada. Integração Qt do TSK após varredura nativa, resultados de inode e hash, extração em .bin exclusiva com revalidação de hash e identidade da imagem, cancelamento e orçamento de análise. Somente imagem de volume regular. Não é sandbox nem atesta identidade original. Regresso local anterior 17/17, ampliado 23/23; Qt nativo e Qt TSK com comandos simulados aprovados. [Captura real Qt com TSK simulado](evidencias/TRAZ-DE-VOLTA/alpha5-tsk-interface-mock.png). CI [push 50563493050](https://github.com/douglascorreacavasso/TRAZ-O-MORTO-Recupera-o-Inteligente-de-Dados/actions/runs/50563493050) disparada, teste Linux com mkfs.vfat/mcopy/mdel/fls/icat e verificação de SHA-256; teste Windows de orquestração simulada. Sem resultado final remoto no registro inicial, sem instalador, sem mídia física, sem PhotoRec/TestDisk ou motores próprios adicionais. Base para rollback: 80b3973ed45636b257d6db490e323ebc88a3f9a1.

### Homologação CI da Alpha.5 — 19/12/2026
A primeira execução (50563493050) falhou em Windows na comparação lexical de diretórios equivalentes (nome 8.3 vs nome longo) e cancelou Linux. Corrigido com samefile e fail-fast desabilitado em `undefined`.
Nova [CI 50563625225](https://github.com/douglascorreacavasso/TRAZ-O-MORTO-Recupera-o-Inteligente-de-Dados/actions/runs/50563625225): **Windows e Linux aprovados**, 23/23 testes em cada, fluxo Qt nativo e fluxo Qt TSK simulado em ambos; Linux também concluiu o fluxo Qt com binários TSK reais e imagem FAT16 formatada, escrita e apagada por mtools. Recuperados 660 bytes com SHA-256 `ad0b0ba8266e8f97be95379e45ea64a68f9d826508e25cd589fd5254b7289ffb`; SHA-256 da imagem inalterado `f0070fde46e88455f28e320196fb97a824480ae135e36be58fcb46e9b1146434`. Capturas reais da CI estão nos artefatos 17340730262 (Linux, incluindo TSK real) e 17340008321 (Windows). Resultados comprovados em imagens de teste, não discos físicos; Windows TSK real ainda não executado. Alpha.5 aprovada nesse escopo, PR aberto e sem instalador aprovado. Próxima rodada: PhotoRec/TestDisk, com uso de cópia isolada quando necessário e teste de preservação da fonte.
