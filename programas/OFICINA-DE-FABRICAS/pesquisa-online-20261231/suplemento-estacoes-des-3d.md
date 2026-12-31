# OFICINA DE FÁBRICAS: estações, esteiras e visualização DES

Pesquisa de fontes primárias; candidato documental, somente simulação/dados sintéticos, sem treino ou importação.

P06 é OFICINA DE FÁBRICAS (FCONSTRUTOR histórico), distinta de P05 OFICINA e ROBOFICINA. Modelo virtual: entidades com ID imutável, fila/buffer, estação com estado declarado, rota lógica e eventos de entrada, serviço, bloqueio e saída. Estado da esteira é apenas representação de trânsito no cenário; não especifica mecanismo físico. Prioridade, time stamp, semente e nível de evidência ficam no traço de simulação. Renderizador 3D é consumidor: objetos interpolados entre estados, sem inventar conclusão, avançar fila, ou acionar equipamento. Repetir log independente do FPS e da pausa/retomada visual; validar conservação de unidades, contagem, rejeições, WIP, tempo de permanência e utilização. Simular gargalo, fila cheia, falha fictícia, reordenação, evento duplicado e interrupção; nunca apresentar métricas como previsão industrial comprovada. Não controlar PLC, rede, motor, máquina, sensores reais, nem publicar layout físico. Segurança e revisão profissional antecedem qualquer uso real; NR12 e OSHA já citadas no suplemento reciclagem, referências cruzadas não contadas.

## Fontes e hipóteses

### SimPy Eventos
Fonte primária: https://simpy.readthedocs.io/en/latest/topical_guides/events.html

- Conceito: Estado de evento
- Observação dos autores: Eventos têm ciclo de vida definido; condições podem compor eventos.
- Limite/direitos: Documentação software; sem copiar código.
- Teste virtual NÃO executado: Teste sintético de evento duplicado, fora de ordem, cancelado.
- Hipótese NÃO comprovada: Processamento deve ser idempotente no domínio.

### SimPy Time and Scheduling
Fonte primária: https://simpy.readthedocs.io/en/stable/topical_guides/time_and_scheduling.html

- Conceito: Tempo lógico
- Observação dos autores: Fila prioriza tempo simulado; simultaneidade conceitual não é paralelismo físico.
- Limite/direitos: Sem conexão de equipamento; não inferir cronograma industrial.
- Teste virtual NÃO executado: Replay idêntico com mesma semente e calendário.
- Hipótese NÃO comprovada: Relógio de renderização não deve alterar fila.

### SimPy Monitoring
Fonte primária: https://simpy.readthedocs.io/en/stable/topical_guides/monitoring.html

- Conceito: Observabilidade
- Observação dos autores: Monitoramento de eventos e de estados permite medição de recursos.
- Limite/direitos: Notas oficiais sem código copiado.
- Teste virtual NÃO executado: Comparar contagens por evento, perdas e amostragem visual.
- Hipótese NÃO comprovada: Métricas precisam fonte explícita no motor DES.

### salabim Animation
Fonte primária: https://www.salabim.org/manual/Animation.html

- Conceito: Projeção temporal
- Observação dos autores: Animação pode representar filas e alterar velocidade de visualização em relação ao tempo simulado.
- Limite/direitos: Referência documental; nenhum programa importado.
- Teste virtual NÃO executado: Reproduzir mesma tabela de eventos em velocidades diversas.
- Hipótese NÃO comprovada: Acelerar visual não deve acelerar produção contabilizada.

### salabim Monitor
Fonte primária: https://www.salabim.org/manual/Monitor.html

- Conceito: Filas e séries de estado
- Observação dos autores: Monitores registram comprimento, permanência e capacidade; séries de níveis representam estado duradouro.
- Limite/direitos: Não interpretar dados sintéticos como produtividade real.
- Teste virtual NÃO executado: Testar conservação de WIP e integral temporal de fila.
- Hipótese NÃO comprovada: Amostragem ingênua pode enviesar utilização.

### Eclipse BaSyx arquitetura
Fonte primária: https://eclipse.dev/basyx/architecture/

- Conceito: Identidade e estado de ativos
- Observação dos autores: AAS reúne informações específicas, submodelos e representação de ativo, permitindo hierarquia.
- Limite/direitos: Somente conceito digital, sem conexão ou controle de ativo.
- Teste virtual NÃO executado: Comparar identificador lógico de estação com instância visual e rejeitar conflito.
- Hipótese NÃO comprovada: IDs estáveis podem ligar 3D e DES sem acoplamento a FPS.

### Eclipse BaSyx conceitos
Fonte primária: https://eclipse.dev/basyx/concepts/

- Conceito: Gêmeo digital documental
- Observação dos autores: Diferencia identidade e submodelos de propriedades, estado e modelos simulados.
- Limite/direitos: Não equivaler a gêmeo físico validado; nenhuma rede usada.
- Teste virtual NÃO executado: Estado simulado declarado versus estado observado ausente.
- Hipótese NÃO comprovada: Separar proveniência evita falsear telemetria.

### Godot interpolação
Fonte primária: https://docs.godotengine.org/en/stable/tutorials/physics/interpolation/physics_interpolation_introduction.html

- Conceito: Interp visual
- Observação dos autores: Renderização intermediária pode interpolar entre instantes discretos.
- Limite/direitos: Não usar interpolação como evento de produção ou medição; licença do motor não implica assets.
- Teste virtual NÃO executado: Teste de projeção em FPS diferentes para mesma sequência DES.
- Hipótese NÃO comprovada: Interpolar posição para vista sem mudar estado lógico.
