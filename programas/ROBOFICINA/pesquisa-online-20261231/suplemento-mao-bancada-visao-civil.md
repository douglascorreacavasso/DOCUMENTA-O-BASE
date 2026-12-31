# Mão mecânica e bancada bimanual com visões distintas

Pesquisa de fontes primárias; candidato documental, somente simulação/dados sintéticos, sem treino ou importação.

A mão deve ser uma ficha de arquitetura, não fabricação: identidade de peça, função da palma, dedos, oposição do polegar, punho como interface distinta, tipo de junta, restrições, tendões abstratos, grau passivo/independente e evidência. As variantes Yale e OpenBionics não são um projeto pronto de cinco dedos nem uma prova de movimento físico. Documentar lacunas de cada conjunto, sem misturar licença de código e CAD.

Bancada civil virtual: dois braços como ocupações abstratas e estados de tarefa, objetos inertes próprios (blocos, peças fictícias), vista geral e vista de detalhe. Comparação 3/6: mesmo conjunto sintético e partição por objeto, mesmo orçamento explícito, controlar vistas duplicadas e oclusões, perda de quadro, timestamps e erro de calibração. Métricas declaradas separadamente: cobertura da superfície, erro de reprojeção, erro geométrico contra referência sintética, taxa de abstenção, tempo e memória. Não usar distância focal como sinônimo de distância de foco; campo visual, profundidade de campo e faixa de trabalho são variáveis distintas. Mais vistas não garante melhor medidas; decidir após comparação, não presumir ganho. Sem identificação de pessoas, captura real, controle de motores, design físico ou acionamento. Revisão profissional é indispensável para qualquer futuro teste de equipamento.

## Fontes e hipóteses

### Yale Model T
Fonte primária: https://www.eng.yale.edu/grablab/openhand/model_t.html

- Conceito: Subatuação adaptativa
- Observação dos autores: Quatro dedos com transmissão acoplada, descritos como solução adaptativa.
- Limite/direitos: CC BY-NC 3.0; referência não comercial, sem CAD copiado.
- Teste virtual NÃO executado: Comparar estados de contato abstratos com diferentes restrições.
- Hipótese NÃO comprovada: Acoplamento pode reduzir graus independentes mas não implica precisão.

### Yale Model T42
Fonte primária: https://www.eng.yale.edu/grablab/openhand/model_t42.html

- Conceito: Destreza
- Observação dos autores: Variante de dois dedos para explorar manipulação intra-mão.
- Limite/direitos: CC BY-NC 3.0; só consulta.
- Teste virtual NÃO executado: Comparar cobertura de configurações abstratas.
- Hipótese NÃO comprovada: Estrutura mais simples pode favorecer certas tarefas.

### Yale Model O
Fonte primária: https://www.eng.yale.edu/grablab/openhand/model_o.html

- Conceito: Abdução e adução
- Observação dos autores: Três dedos subatuados independentes e uma função de mudança de disposição dos dedos.
- Limite/direitos: CC BY-NC 3.0; somente referência civil documental.
- Teste virtual NÃO executado: Comparar etiquetas de configuração e completude.
- Hipótese NÃO comprovada: Disposição variável pode ampliar cobertura no modelo virtual.

### Yale Model Q
Fonte primária: https://www.eng.yale.edu/grablab/openhand/model_q.html

- Conceito: Combinação de papéis
- Observação dos autores: Separa dedos de precisão e conjunto rotativo adaptativo.
- Limite/direitos: CC BY-NC 3.0; referência, sem desenho.
- Teste virtual NÃO executado: Classificar estados de papéis e divergências.
- Hipótese NÃO comprovada: Papéis distintos podem organizar catálogo.

### Yale Model F3
Fonte primária: https://www.eng.yale.edu/grablab/openhand/model_f3.html

- Conceito: Observação de deformação
- Observação dos autores: Pesquisa interpreta deformação por câmera no punho.
- Limite/direitos: CC BY-NC 3.0; sem transferência de modelo ou calibração de força.
- Teste virtual NÃO executado: Dados fictícios de deformação e oclusão, registrar abstenção.
- Hipótese NÃO comprovada: Imagem isolada não prova força física.

### OpenHand hardware licença
Fonte primária: https://github.com/grablab/openhand-hardware/blob/master/LICENSE.md

- Conceito: Direitos
- Observação dos autores: Licença declarada CC BY-NC 3.0 no hardware.
- Limite/direitos: Sem reutilização comercial e sem redistribuir CAD neste pacote.
- Teste virtual NÃO executado: Teste de catálogo rejeita permissão ausente ou incompatível.
- Hipótese NÃO comprovada: Separar licenças por arquivo evita inferência incorreta.

### e-NABLE Cyborg Beast
Fonte primária: https://enablingthefuture.org/upper-limb-prosthetics/cyborg-beast/

- Conceito: Topologia articulada
- Observação dos autores: Projeto descreve dedos com juntas e roteamento protegido de cabos.
- Limite/direitos: CC BY-NC; referência documental, não prótese ou uso humano.
- Teste virtual NÃO executado: Verificar relação peça→junta→tendão em grafo fictício.
- Hipótese NÃO comprovada: Topologia documentada pode reduzir lacunas do inventário.

### OpenBionics Anthropomorphic Robot Hands
Fonte primária: https://github.com/OpenBionics/Anthropomorphic-Robot-Hands

- Conceito: Dedos antropomórficos
- Observação dos autores: Repositório atribui flexão/extensão e abdução/adução a articulação proximal; CAD de mão completa ainda anunciado.
- Limite/direitos: CC BY-SA 4.0 conforme LICENSE.txt; disponibilidade parcial; nenhum arquivo copiado.
- Teste virtual NÃO executado: Manifesto fictício exige etiqueta ausente para mão completa.
- Hipótese NÃO comprovada: Inventário deve distinguir dedo documentado de conjunto completo.

### OpenBionics licença Anthropomorphic
Fonte primária: https://github.com/OpenBionics/Anthropomorphic-Robot-Hands/blob/master/LICENSE.txt

- Conceito: Proveniência permissiva
- Observação dos autores: Licença permite adaptação com atribuição e compartilhamento nas mesmas condições.
- Limite/direitos: CC BY-SA 4.0 não é domínio público; sem assets incorporados.
- Teste virtual NÃO executado: Validar termos no manifesto sintético.
- Hipótese NÃO comprovada: Rótulo verificável evita copiar material de outra licença.

### OpenBionics Robot Hands
Fonte primária: https://github.com/OpenBionics/Robot-Hands

- Conceito: Alternativas adaptativas
- Observação dos autores: Lista pastas CAD, guia, eletrônica, software e licença.
- Limite/direitos: Consulta, licença exata deste repo deve ser verificada por arquivo, não herdar de outro.
- Teste virtual NÃO executado: Testar dependências documentais ausentes.
- Hipótese NÃO comprovada: Separar documentação descritiva de validação física.

### ALOHA original
Fonte primária: https://tonyzhaozh.github.io/aloha/

- Conceito: Bancada bimanual
- Observação dos autores: Estudo demonstra manipulação fina e aprendizagem por demonstrações em tarefas delimitadas.
- Limite/direitos: Resultados do artigo não garantem generalização; direitos de hardware/dados não inferidos.
- Teste virtual NÃO executado: Comparar registros fictícios de episódio completo e incompleto.
- Hipótese NÃO comprovada: Coordenação declarada não é prova de execução segura.

### ALOHA 2
Fonte primária: https://aloha-2.github.io/

- Conceito: Referência bimanual
- Observação dos autores: Autores documentam revisão da bancada, câmeras menores nos terminais e modelo de simulação identificado.
- Limite/direitos: Direitos da página não substituem licença de cada asset; nenhuma cópia.
- Teste virtual NÃO executado: Cenário virtual de dois braços com volumes abstratos, sem comandos reais.
- Hipótese NÃO comprovada: Separar vista de terminal de vista global pode reduzir ambiguidades.

### ALOHA MuJoCo
Fonte primária: https://github.com/google-deepmind/mujoco_menagerie/blob/main/aloha/README.md

- Conceito: Modelo separado
- Observação dos autores: Descrição simplificada do ALOHA 2, cenário de bancada, identificação entre sim e real.
- Limite/direitos: Modelo BSD-3-Clause: licença distinta do hardware; não copiado.
- Teste virtual NÃO executado: Revisão de completude de manifesto, sem simular actuação.
- Hipótese NÃO comprovada: Modelo de simulação não certifica equivalência física.

### Kalibr multi-camera
Fonte primária: https://github.com/ethz-asl/kalibr/wiki/multiple-camera-calibration

- Conceito: Calibração multicâmera
- Observação dos autores: Método estima intrínsecos/extrínsecos e exige campos vizinhos com sobreposição.
- Limite/direitos: Documentação de pesquisa, sem executar calibração ou hardware.
- Teste virtual NÃO executado: Avaliar qualidade de grafo de cobertura fictício e sinalizar câmera isolada.
- Hipótese NÃO comprovada: Seis vistas redundantes podem acrescentar menos que três complementares.

### Kalibr formatos de dados
Fonte primária: https://github.com/ethz-asl/kalibr/wiki/yaml-formats

- Conceito: Metadado geométrico
- Observação dos autores: Especifica transformações referenciais, modelo de lente e deslocamentos temporais de sensores.
- Limite/direitos: Não copiar configurações reais ou presumir sincronização automática.
- Teste virtual NÃO executado: Validar domínio temporal/modelo ausente, inversão de coordenadas e id de câmera fictícios.
- Hipótese NÃO comprovada: Fotos sem metadados suficientes não sustentam reconstrução.

### Kalibr licença
Fonte primária: https://github.com/ethz-asl/kalibr/blob/master/LICENSE

- Conceito: Direitos software
- Observação dos autores: Licença permite redistribuição sob condições de preservação de avisos.
- Limite/direitos: Sem copiar código, não generalizar a datasets ou hardware.
- Teste virtual NÃO executado: Bloquear importação quando tipo de direito divergir do objeto.
- Hipótese NÃO comprovada: Um manifesto explícito facilita revisão.

### OpenCV calib3d
Fonte primária: https://docs.opencv.org/4.13.0/d9/d0c/group__calib3d.html

- Conceito: Representação projetiva
- Observação dos autores: Documenta relações entre pontos 3D, coordenadas da câmera e imagem, distorção e reconstrução.
- Limite/direitos: Referência API; não copiar exemplos ou assumir precisão física.
- Teste virtual NÃO executado: Usar objetos sintéticos de referência conhecida; avaliar apenas reprojeção e erro geométrico.
- Hipótese NÃO comprovada: Reprojeção baixa sozinha não prova escala ou cobertura.

### OpenCV omnidir
Fonte primária: https://docs.opencv.org/4.13.0/dd/d12/tutorial_omnidir_calib_main.html

- Conceito: Modelos de lente distintos
- Observação dos autores: Distingue parâmetros de projeção omnidirecional e relações de pares de câmeras.
- Limite/direitos: Não equivaler lente grande angular a lente de foco próximo; nenhum sensor real usado.
- Teste virtual NÃO executado: Dados simulados de modelos incompatíveis devem gerar abstenção.
- Hipótese NÃO comprovada: Distorção não modelada pode aparentar precisão incorreta.
