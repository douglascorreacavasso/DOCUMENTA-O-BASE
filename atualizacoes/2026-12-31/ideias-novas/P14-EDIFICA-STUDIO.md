# EDIFICA STUDIO

**Projeto independente — candidato de desenvolvimento (P14). Não instalado, não homologado como produto final.**

## Escopo funcional e arquitetura

Natureza: Programa de projetos arquitetônicos; não reutilizar Arquiteto Infinity.

Design e fluxo: Planta 2D com cota/escala, biblioteca paredes/portas/janelas, níveis, móveis, cortes/elevações, visualização 3D/render e exportação.

Arquitetura de código e contratos: edifica/project; cad/{geometry,units,dimensions}; building/{element,level,opening}; view/{plan,section,elevation,model3d}; exchange; validation. Notar dados medidos vs estimados.

Motores, reuso e integrações: CAD/BIM autorizado, Mesa 3D, SCAN3D/MIMESIS/PRISMA/Minirender. Nome/repositório a confirmar no início.

Etapas/dependências de execução futura: Geometria/unidades > planta simples > elevações e níveis > materiais/render > round-trip.

Testes e critério de aceite: Cotas, escala, abertura na parede, níveis e coerência 2D/3D, export. Simulação visual não projeto executivo nem certificação estrutural; revisão por habilitado quando necessário.

Vistas propostas: P14-T01 Planta 2D  |  P14-T02 Níveis & mobiliário  |  P14-T03 Cortes & elevações  |  P14-T04 Visualização 3D & export  |  Índice

## Evidência anterior e limites

Inventário R3 v6, 31/12/2026: R1 visual; manifest native_mesa3d_verified=44; 8628 triangulos; unidade mm; OBJ Y-up

Sem IFC/SCAN3D/MIMESIS, calculo estrutural, certificacao ou construcao.

Arquivo ZIP candidato original verificado por SHA256; seleção não destrutiva de texto..

## Publicação e dependências

Esta seleção preserva apenas fontes textuais próprias revisadas, testes e fixtures sintéticas identificadas. Exclui executáveis, imagens, dados privados, capturas, provas locais, backups e fornecedores com aprovação pública pendente. Não equivale ao pacote executável completo; executar apenas em ambiente de desenvolvimento auditado. Nenhuma nova suíte foi executada nesta triagem.


## Estado da publicação pública

Repositório previsto: EDIFICA-STUDIO. Ainda não houve confirmação de criação remota. Fontes candidatas locais preservadas; nenhuma instalação afirmada.
