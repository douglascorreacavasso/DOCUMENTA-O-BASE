# SCAN3D — R5 diagnóstico nativo de sementes

Etapa posterior aos R3/R4 experimentais reprovados, sem recalculá-los. [Prova original, fonte do ensaio, critérios, recibos e três imagens autorais](https://github.com/douglascorreacavasso/SCAN3D/tree/ab6ce2bd5fc243b2cc22b6e95747e6f2b5fa033a/documentos/homologacao/fotogrametria-r5-diagnostico). Dez arquivos conferidos após publicação.

OpenCV 5.1.0 em Linux; quatro fontes nativas pinadas. A inspeção de linhas observa, sem substituir, SIFT/RootSIFT, FLANN, F, H, essencial, recoverPose e triangulação. Máscaras e câmeras analíticas dos renders dadas ao estágio de diagnóstico; não é scanner fim a fim. A reprojeção analítica de raycast compara correspondências em vistas visíveis (<=3 px, apenas critério diagnóstico, não um novo limiar do motor).

| Cena inédita | Pares aceitos | Trilhas | Resultado de inicialização |
|---|---:|---:|---|
| Caixa de fachada parcial (73501, 7 vistas) | 21/21 | 1159 | 12/12 tentativas recusadas por H>0,92 (0,9826–1); 7070/7122 consistentes entre visíveis, 7172 pares F totais |
| Elipsoide (73502, 7 vistas) | 18/21 | 395 | H=0,7347; recoverPose 142/147; 151/151 trilhas |
| Caixa atravessando canto (73503, 12 vistas, anexo distinto) | 37/66 | 2480 | duas H recusadas, terceira H=0,7970; recoverPose 270/271; 301/304 trilhas, três recusadas por reprojeção |

A rejeição planar na primeira cena é matematicamente deliberada, não escassez de pares. A cobertura de canto e o elipsoide deixam a inicialização funcionar sem mudar critérios. Nenhuma causa única de defeito demonstrada, nenhum patch/promoção. Não inferir a causa de R4 antigo, não instrumentado novamente. Próxima ação útil é orientar captura a evidência de superfícies/cantos distintos e testar reconstrução completa adicional, não simplesmente relaxar H. Não foram executados bundle adjustment, PnP posterior, malha, medição física, GUI, PC do Douglas nem EDIFICA.
