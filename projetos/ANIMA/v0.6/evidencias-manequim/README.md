# ÂNIMA V0.6 × Manequim CPU — importação candidata de clipe planar

Fonte ÂNIMA: commit ab36bece2f92ef89ca045ec6db4dc9532b015d77, blob original 44b4e5e747670be895c0f7fa2f952b9db9d39351. Motor L2-08 0.1.1 ([prova MOTRIZ](https://github.com/douglascorreacavasso/MOTRIZ-Fabrica-de-Motores/commit/4a812c8f926bccd33bba046e76da775485e14ab3)); três módulos CPU byte-idênticos, hashes em source-manifest.json.

O contrato do Manequim aceita precisamente dois marcadores virtuais, separados por 20 px, e produz rotações em Z. Não oferece reconstrução tridimensional, pose humana, captura, múltiplos eixos ou duas articulações simultâneas. O importador opt-in aceita apenas o resultado declarado desse motor, seleciona explicitamente uma articulação com descendente no rig e valida pelo AnimaRig original. Rejeita clipe ambíguo, eixo X/Y, descontinuidade +/-180°, erro de duração e falta de dados. A abstenção preserva o clipe atual. O importador comum, a timeline, exportação e os demais modos continuam como antes.

## Uso (sem instalação)
1. Execute `python -B manequim_cpu/run_manequim.py` com um JSON sintético de entrada por stdin, schema anima.virtual-markers.v1, quadros [{t,caixas:[[x,y,w,h],[x,y,w,h]]}]. Python/NumPy existentes; variável ANIMA_MANEQUIM_NUMPY_DIR opcional para dependência disponível.
2. Preserve a resposta JSON em novo arquivo local. Abrir ANIMA-previa.html junto de anima-manequim.js. Bancada Rig 3D & Keyframes, escolha uma articulação compatível, clique **Importar Manequim Z (candidato)** e selecione o resultado. Exemplo real sintético em evidencias-manequim/example-result.json.
3. Revise a timeline antes de exportar como anima.clip/1 ou GLB com os botões existentes. Não combine clipes como prova de movimento multieixo; cada faixa foi observada isoladamente.

## A/B congelado
6 clipes virtuais independentes em duas articulações de uma cadeia e 102 quadros, incluindo 4 clipes/68 quadros holdout. Trajetórias não lineares, caixas com ordem alternada e centro em movimento; referência FK analítica independente. Baseline favorável é o mesmo AnimaRig com dois keyframes dos endpoints verdadeiros; candidato usa 17 keyframes retornados pelo motor CPU. Não é uma comparação do desempenho de um algoritmo de captura existente.

Holdout: RMSE normalizado baseline 0,244377848; candidato 1,584e-16; máximo FK 3,14e-16. Resultado praticamente exato porque coordenadas sintéticas sem ruído, com famílias analíticas repetidas e mudanças de seed; não generalizar para imagens reais. Gate previsto >=70% redução e erro máximo <0,002. Seis exports GLB com real AnimaGLB.encode e real AnimaImport.parse/pose; máximo no holdout 3,031e-8; trilha por clipe contém somente rotação da articulação selecionada. Serialização JSON roundtrip. Oito guardas (inclui ausência, comprimento, tempo, articulação inválida/terminal, eixo múltiplo, descontinuidade e importador comum estrito) aprovados.

Edge headless, perfil temporário: 5/5 ações reais na UI (abrir Rig, preservar clipe em abstenção, importar 17 chaves, Z no slider, exportadores anteriores). Primeiro teste falhou ao escolher 0,64 s em slider com passo anterior 0,05; corrigido para 0,4 s sem alterar motor/UI/critério A/B. Recibos de ambas tentativas e screenshot real na pasta evidências. Não é homologação de instalador, rig humano, movimento físico ou todas as telas.

## Reprodução
No diretório v0.6, com Node e Python/NumPy existentes, configure ANIMA_MANEQUIM_PYTHON (caminho absoluto) e, se necessário, ANIMA_MANEQUIM_NUMPY_DIR. Execute `node prova_manequim_anima.cjs PASTA_ABSOLUTA_VAZIA`. A prova extrai os módulos de rig, skin, GLB e importador diretamente deste HTML para a pasta de teste e executa o motor local. Sem hardware, rede, dados de usuário ou instalações. Os limites/abstenções acompanham o laudo.

Branch candidata independente. Main e instalação existente preservadas.
