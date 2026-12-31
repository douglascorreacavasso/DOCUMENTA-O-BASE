# VISAMOVI

**Projeto independente — candidato de desenvolvimento (P03). Não instalado, não homologado como produto final.**

## Escopo funcional e arquitetura

Natureza: Programa de visão corporal; motor de comandos compartilhável.

Design e fluxo: Captura de câmera consentida, demonstração de gesto, edição de rótulo e mapeamento. Modo treino e modo teste separados; indicador de reconhecimento e comando, botão pausa/retoma.

Arquitetura de código e contratos: visamovi/capture; pose/landmarks; features/normalizacao; recognition/{template,classificador}; commands/{binding,gate}; ui/perfis. Armazenar pontos corporais, confidência e metadados; separar imagem original e comando.

Motores, reuso e integrações: VOTRA, OTA/CROTA conforme inventário, OLHO DE DEUS como consumidor. API evento gesture_detected v1 com confiança, timestamp e consentimento.

Etapas/dependências de execução futura: Prova corpo/mãos > gesto demonstrado > validação temporal e diferentes usuários > integração sandbox de comandos.

Testes e critério de aceite: Positivos e negativos por gesto, oclusão, luz, câmera desligada, latência e falso disparo; gesto de autorização e comandos reversíveis. Nenhuma identificação facial requerida.

Vistas propostas: P03-T01 Captura corporal  |  P03-T02 Treino & perfis  |  P03-T03 Mapeamento & teste  |  Índice

## Evidência anterior e limites

Inventário R3 v6, 31/12/2026: R2: 11 video+12 UI checks; 48 frames sinteticos (30 visiveis,18 ausentes), FPS e reprojecao; 16 base preservados

Video sintetico offline; sem corpo humano, sensor, captura/atuacao real ou integracao.

Arquivo ZIP candidato original verificado por SHA256; seleção não destrutiva de texto..

## Publicação e dependências

Esta seleção preserva apenas fontes textuais próprias revisadas, testes e fixtures sintéticas identificadas. Exclui executáveis, imagens, dados privados, capturas, provas locais, backups e fornecedores com aprovação pública pendente. Não equivale ao pacote executável completo; executar apenas em ambiente de desenvolvimento auditado. Nenhuma nova suíte foi executada nesta triagem.

- Procedimento de QA de vídeo separado e não incluído; corpo/gesto sintético offline, nenhuma câmera ou comando real.


## Estado da publicação pública

Repositório previsto: VISAMOVI. Ainda não houve confirmação de criação remota. Fontes candidatas locais preservadas; nenhuma instalação afirmada.
