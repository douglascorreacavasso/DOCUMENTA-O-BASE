# OFICINA P05 — suplemento de engenharia reversa civil

Treze fontes primárias consultadas em 31/12/2026. Não constituem nova rodada das 20 originais. Escopo: objetos inanimados próprios ou sintéticos, documentação/visualização, formas não funcionais e mecanismos virtuais benignos. Não copiar imagens, malhas, figuras, código, texto integral nem ativos protegidos; nenhum treinamento, importação, fabricação, captura real, uso de dispositivo, arma ou componente de risco. OFICINA P05 é distinta da OFICINA DE FÁBRICAS P06, ROBOFICINA e FOTRIZ.

## Evidências, aplicação e testes propostos
### OpenCV 4.13, Camera Calibration
Fonte primária: https://docs.opencv.org/4.13.0/dc/dbb/tutorial_py_calibration.html

- Conceito: Calibração e erro
- Observação de referência: Calibração descreve parâmetros internos, distorção e pose; o erro de reprojeção é um diagnóstico da correspondência, não prova de dimensão física.
- Limite/direitos: Não calibrar câmera real, nem copiar imagens, código ou sequência de captura. Consulta e paráfrase autoral; licença de reprodução não presumida.
- Mapeamento/teste sintético NÃO executado: Registro sintético de calibração com unidade ausente e reprojeção alta; apresentar condição de retenção.
- Hipótese NÃO comprovada: Atributos separados podem impedir que ajuste geométrico vire medição presumida.

### COLMAP, Tutorial
Fonte primária: https://colmap.github.io/tutorial.html

- Conceito: Reconstrução por vistas
- Observação de referência: A documentação descreve fases de reconstrução esparsa, poses, representação densa e superfície; cada saída é um artefato diferente.
- Limite/direitos: Somente objetos geométricos virtuais; nenhum imóvel, pessoa, dispositivo real ou reconstrução de componente sensível. Consulta e paráfrase autoral; licença de reprodução não presumida.
- Mapeamento/teste sintético NÃO executado: Manifesto sintético com poses válidas e superfície ausente: não declarar malha concluída.
- Hipótese NÃO comprovada: Separar etapas pode melhorar auditoria de reconstrução incompleta.

### Makabe et al., ECCV 2024, Scale Ambiguity
Fonte primária: https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/06658.pdf

- Conceito: Escala não observável
- Observação de referência: O artigo explicita que reconstrução multivista em geral não determina escala absoluta sem informação adicional; investiga uma condição de sensor específica.
- Limite/direitos: Não assumir disponibilidade desse sensor, nem replicar método, corpus ou figuras; usar somente condição de escala desconhecida. Consulta e paráfrase autoral; licença de reprodução não presumida.
- Mapeamento/teste sintético NÃO executado: Duas figuras virtuais com proporções iguais e medidas desconhecidas devem conservar estado sem unidade física confirmada.
- Hipótese NÃO comprovada: Uma regra de abstenção pode evitar medidas inventadas.

### Agisoft Metashape Professional 2.1, manual
Fonte primária: https://www.agisoft.com/pdf/metashape-pro_2_1_en.pdf

- Conceito: Referência métrica e referencial
- Observação de referência: A documentação diferencia referência de distância e definição de referencial; medida conhecida não garante orientação global completa.
- Limite/direitos: Software e texto proprietários: somente síntese; nenhuma captura, modelo ou execução. Consulta e paráfrase autoral; licença de reprodução não presumida.
- Mapeamento/teste sintético NÃO executado: Ficha de escala sintética coerente mas eixo desconhecido; não liberar exportação dimensional.
- Hipótese NÃO comprovada: Escala, orientação e incerteza independentes reduzem confusões.

### AliceVision, documentação institucional
Fonte primária: https://alicevision.org/

- Conceito: Pipeline de artefatos
- Observação de referência: A ferramenta apresenta fluxo de etapas e ramificações de processamento; imagem, nuvem e malha são resultados distintos.
- Limite/direitos: Não importar dados/modelos reais, nem reproduzir pipeline de terceiros. Consulta e paráfrase autoral; licença de reprodução não presumida.
- Mapeamento/teste sintético NÃO executado: Grafo fictício com etapa de textura falha, superfície preservada e estado parcial exibido.
- Hipótese NÃO comprovada: Recibos por etapa podem permitir retomada sem perder o original.

### Open3D, Mesh tutorial
Fonte primária: https://www.open3d.org/docs/latest/tutorial/geometry/mesh.html

- Conceito: Qualidade topológica
- Observação de referência: O tutorial diferencia bordas abertas, não-manifold, orientação e auto-interseções; qualidade não é um único indicador.
- Limite/direitos: Não utilizar malha real de aparelho, peça de carga ou modelo protegido; topologia em figuras matemáticas. Consulta e paráfrase autoral; licença de reprodução não presumida.
- Mapeamento/teste sintético NÃO executado: Malha artificial aberta e malha auto-intersectante: relatar motivos separados, sem reparar automaticamente.
- Hipótese NÃO comprovada: Classificação explícita pode melhorar retenção de malhas inválidas.

### CGAL, Polygon Mesh Repair
Fonte primária: https://doc.cgal.org/latest/PMP_Mesh_repair/

- Conceito: Reparação como derivação
- Observação de referência: A documentação identifica defeitos geométricos e topológicos distintos e observa que transformações podem introduzir erros numéricos.
- Limite/direitos: Não reparar para fabricação, inferir interiores, copiar código ou reconstruir peças de risco. Consulta e paráfrase autoral; licença de reprodução não presumida.
- Mapeamento/teste sintético NÃO executado: Duas versões de figura fictícia; validar original, derivada e diferença registrada.
- Hipótese NÃO comprovada: Preservar versões pode tornar reparos auditáveis e reversíveis.

### W3C Web Annotation Data Model
Fonte primária: https://www.w3.org/TR/annotation-model/

- Conceito: Âncora de anotação
- Observação de referência: Modelo de anotação separa conteúdo, alvo e seletor para indicar parte de um recurso.
- Limite/direitos: Aplicação 3D é proposta nossa, não recurso 3D certificado pelo padrão; sem dados pessoais. Consulta e paráfrase autoral; licença de reprodução não presumida.
- Mapeamento/teste sintético NÃO executado: Anotação sintética sobre ID de figura e versão de malha; versão alterada invalida seletor antigo.
- Hipótese NÃO comprovada: Vincular versão de alvo pode reduzir anotação órfã.

### OpenUSD, UsdGeom overview
Fonte primária: https://openusd.org/release/user_guides/schemas/usdGeom/overview.html

- Conceito: Referencial e subconjuntos
- Observação de referência: A documentação distingue escala/unidades e eixo do estágio de subconjuntos de geometria indexados.
- Limite/direitos: Não copiar cenas ou usar dados protegidos; metadado não prova calibração física. Consulta e paráfrase autoral; licença de reprodução não presumida.
- Mapeamento/teste sintético NÃO executado: Ficha de cena com unidade conhecida, eixo ausente e face removida: reter anotação dimensional.
- Hipótese NÃO comprovada: Contrato de referencial e índices pode impedir mistura de coordenadas.

### FreeCAD, Getting Started with TechDraw
Fonte primária: https://freecad.github.io/Website/news/tutorial-getting-started-with-techdraw/

- Conceito: Vista, cota e anotação
- Observação de referência: O tutorial apresenta vistas e cotas ligadas ao modelo e anotações descritivas; atualização de modelo pode alterar valores derivados.
- Limite/direitos: Sem reproduzir projeto ou tutorial; desenhos de formas simples sem função de carga/segurança. Consulta e paráfrase autoral; licença de reprodução não presumida.
- Mapeamento/teste sintético NÃO executado: Vista fictícia com dimensão alterada: marcar cota antiga como desatualizada e preservar origem.
- Hipótese NÃO comprovada: Relação explícita pode facilitar revisão de documentação.

### FreeCAD, WIP Wednesday 4 Dec 2024
Fonte primária: https://blog.freecad.org/2024/12/04/wip-wednesday-4-december-2024/

- Conceito: Montagem e estados virtuais
- Observação de referência: O relatório de desenvolvimento menciona juntas e animação no ambiente de montagem, com limitações à época.
- Limite/direitos: Notícia histórica, sem afirmar comportamento atual nem dimensionar mecanismo; somente modelo virtual de dobradiça didática. Consulta e paráfrase autoral; licença de reprodução não presumida.
- Mapeamento/teste sintético NÃO executado: Duas formas inertes em montagem virtual; restringir estado desconhecido e emitir ficha conceitual sem tolerância física.
- Hipótese NÃO comprovada: Distinguir relação de movimento de geometria pode melhorar documentação virtual.

### 3MF Consortium, Core Specification
Fonte primária: https://github.com/3MFConsortium/spec_core/blob/master/3MF%20Core%20Specification.md

- Conceito: Unidades e inventário de exportação
- Observação de referência: O formato prevê unidades, recursos, metadados e objetos; contrato de exportação deve preservar a representação declarada.
- Limite/direitos: Sem gerar arquivos imprimíveis de objetos reais ou ajustar impressora; direitos de reuso do padrão verificados apenas antes de implementação. Consulta e paráfrase autoral; licença de reprodução não presumida.
- Mapeamento/teste sintético NÃO executado: Manifesto fictício com unidades incompatíveis e duas peças virtuais; reter exportação dimensional até revisão.
- Hipótese NÃO comprovada: Manifesto por objeto e unidade pode evitar troca de escala.

### Blender 4.2 LTS, STL
Fonte primária: https://docs.blender.org/manual/en/4.2/files/import_export/stl.html

- Conceito: Conversão e orientação
- Observação de referência: A documentação de importação/exportação descreve opções de unidade de cena e conversão de eixos.
- Limite/direitos: Não gerar G-code, modelos funcionais, acionar impressão ou copiar código. Consulta e paráfrase autoral; licença de reprodução não presumida.
- Mapeamento/teste sintético NÃO executado: Objeto geométrico fictício com unidade/eixo ambíguos, rejeitar ou solicitar informação.
- Hipótese NÃO comprovada: Metadados de conversão podem reduzir erros de interoperabilidade.

## Critério de planejamento

Distinguir foto de referência, escala verificada, malha derivada, lacuna, anotação, vista/cota e manifesto de exportação. Espaços ocultos, dimensões funcionais, tolerâncias, cargas e segurança física permanecem desconhecidos. Uma figura bem reconstruída não autoriza fabricação; qualquer caso funcional exige revisão específica de profissional. Não emitir G-code ou arquivo de peça funcional. O backlog anterior segue sem implementação comprovada.
