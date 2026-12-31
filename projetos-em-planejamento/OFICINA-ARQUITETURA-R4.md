# OFICINA P05 — bancada unificada de equipamentos eletrônicos
Correção confirmada por Douglas em 31/12/2026: P05 ECONSTRUTOR = OFICINA; P06 FCONSTRUTOR = OFICINA DE FÁBRICAS. ROBOFICINA permanece especializada em robôs. OFICINA DE FÁBRICAS cuida de estações e processos de fabricação. FOTRIZ compõe fábricas tecnológicas de software com motores MOTRIZ. IDs de origem P05/P06 e fontes históricas preservados; não criar aplicativos duplicados.

## Objetivo
Desenvolver ideias para produtos civis, desde carcaça, peças, juntas, materiais, componentes elétricos, lógica de controle e firmware, com revisão, evidências e capacidade de reusar referências. Não substituir engenharia profissional, homologação elétrica/térmica ou instalação física.

## Bancadas da mesma aplicação
1. **Catálogo/projetos**: famílias de equipamento, tarefas, 3D, materiais, lista de componentes, direitos e fontes; ligação consultiva aos estudos civis do ROBOFICINA, sem replicar malhas ou inventar características. O inventário importado tinha 8 conjuntos e 187 malhas, a checar por ID e direitos.
2. **Desenho mecânico**: carcaça, dimensões, componentes paramétricos, interface de montagem e folgas conceituais, peças reutilizáveis e blueprint digital; use Mesa3D/ROBOFICINA comprovados quando adequados.
3. **Eletrônica**: blocos fonte, proteção, logic/controller, sensor e saída; esquema/BOM por versão; circuitos didáticos isolados de baixa tensão para simulação, análise documental de equipamentos de rede/alta temperatura, não guia de ligação elétrica. Tensões, correntes, isolamento, dissipação e materiais não confirmados ficam como lacuna. 
4. **Chips e firmware**: perfil de placa/microcontrolador (família, arquitetura, FQBN, core e versão, toolchain, bibliotecas, memória, ficha de fabricante, permissões), editor, esboços e testes offline, verificação de capacidade real, simulação do estado, compilação verificável com toolchain pinado e já autorizado. Compilação nunca equivale a upload nem homologação. Arduino base suporta famílias com core correspondente; para outras famílias criar adaptador mediante ficha e compilador suportados, não prometer qualquer chip. Nunca gravar ou acionar dispositivo sem autorização específica e validação.
5. **Simulação/QA e documentação**: oráculos sintéticos de funcionamento, compatibilidade de unidades/peças, lista de riscos em projeto real, visores e checklists de revisão profissional. Tabelas e fontes exportáveis; histórico de revisão separado de prova física.

## Famílias iniciais e exemplo de arquitetura funcional
| Produto | Mecânica/carcaça | Blocos eletrônicos | Controle/validação preliminar |
|---|---|---|---|
| Luminária | base/suporte, difusor, invólucro, espaço térmico | fonte adequada, módulo luminoso, controle opcional | intensidade/estado virtual, temperatura apenas declarada; validar categoria da luminária |
| Sanduicheira | duas superfícies de contato e articulação, alça, invólucro | elemento térmico, sensor/proteção/indicação conforme modelo | estados aquecer/pronto/desligado simulados, falhas e proteção independente; sem dimensionamento térmico ou ligação à rede |
| Waffleira | placas moldadas, dobradiça, alça e base | blocos térmicos e de indicação conforme documentação | ciclo virtual, tempo/temperatura declarados; sem receitas físicas nem desativação de segurança |
| Ventilador portátil | estrutura, rotor/pás, proteção e base | fonte/bateria apropriada, motor, controle | velocidades virtuais, falha/obstrução hipotéticas, bateria e guardas pendentes de verificação |
| Ventilador de mesa | base, invólucro, grade, pás e suporte | fonte, motor, controle conforme modelo, oscilação se presente | estado, velocidade e oscilação em simulação; sem ligação elétrica |
| Ventilador de teto | fixação, suporte, carcaça do motor, pás, balanceamento | controle de velocidade e proteção segundo modelo | somente projeto visual/documental, suporte/montagem/rotação real exigem profissional |
| Rádio portátil | invólucro, controles, alto-falante, antena recepção | bloco receptor/tuner, fonte, processamento/áudio | interface sintética de seleção e volume, não transmitir nem monitorar comunicações privadas |

Cada família terá uma ficha: fonte primária, versão, direitos, partes registradas, referências de projeto, limitações, elementos físicos a confirmar, validação e testes virtuais. A presença de um componente na ficha não prova dimensionamento, montagem segura ou compatibilidade de produto.

## Contratos de dados
`EquipmentProject, PartRef, MaterialRef, CircuitBlock, ChipProfile, FirmwareDraft, SimulationCase, EvidenceReceipt`. Todo item tem ID, tipo, unidade quando pertinente, estado de evidência, fonte e escopo; nenhuma referência ausente recebe campo inventado. Integração de motores por capacidades registradas com versão e hash. Exportação de candidato sempre acompanha manifesto.

## Critérios de entrega
R0: editor virtual, inventário civil, catálogo dessas sete famílias, referências robóticas autorizadas, gerador de esboço didático e validação de unidades; QA de rejeição de dados ausentes e fonte. R1: compilar apenas exemplos próprios de baixa tensão quando plataforma verificada existe, recibo e testes de troca de arquitetura, bloqueio explícito sem core/toolchain. R2: integração real de CAD/circuito/firmware por contratos, fluxo de simulação e relatório; nenhum upload automático. R3: ampliação de famílias e toolchains, revisão de escopo e segurança, prova independente para cada competência. Nada de hardware acionado, redes energizadas ou certificações implícitas. 
