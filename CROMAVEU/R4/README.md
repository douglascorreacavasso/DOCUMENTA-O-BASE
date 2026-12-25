# CROMAVÉU R4 — fonte candidata e validação

Pasta independente com código R4 e provas sanitizadas. **Não é release oficial, instalador completo, nem aprovação universal de design.** Assets de referência, bancos, capturas, pesos treinados e bibliotecas binárias não são redistribuídos. Alterações para publicação: caminhos pessoais substituídos por variáveis de ambiente, arte raster privada removida (fallback vetorial existente), projetos privados omitidos.

## Rodada R4
- Biblioteca com mineração local OTA + OCROTA (sem VOTRA nessa bancada), triagem visual obrigatória, quarentena e restauração sem apagar a imagem ou histórico.
- SQLite por fase, recuperação de interrupção abrupta simulada, revisão explícita por região. Progresso conta somente trabalho real.
- Overlay de caixas OCR, geometria e contornos OTA; percentuais de cobertura referem-se às marcações detectadas, não a todos os elementos existentes. Quatro fábricas nativas como hipóteses: regras, fórmulas, receitas e metacognição.
- Rede R2 consultiva, 100 mil cenários sintéticos (80/10/10 mil por famílias). F1 restrições 98,19% vs 82,05% lexical; intenção 78,34% vs 82,46%. Quatro de cinco gates, sem promoção automática.
- Benchmark antes/durante/depois: 3/3 referências web aprovadas, 1.194 pontos, 0 erros fatais; conhecimento armazenado cresceu, **habilidade medida não melhorou**. Dez consultas fixas em [benchmark](evidence/benchmark.md). Replay controlado, não aprendizado novo em produção.

## Dependências locais e reconstrução
Python 3.14 Windows; Pillow, numpy, OpenCV, scikit-learn (treino/inferência), Playwright/Edge para QA; Tesseract OCR por+eng. Use revisões dos contratos locais dos programas OTA, OCROTA e fábricas conforme [pins](evidence/dependency-pins.json). Configure:
- CV_REFERENCE_ROOT: pasta autorizada do Pesquisador com CATALOGO-IMAGENS.json e TRIAGEM-DESIGN.json. Somente SHA explícito e licença aceita.
- CV_OTA_ROOT: checkout OTA; CV_OCROTA_MOTORS_ROOT: pasta de motores OCROTA.
- CV_FACTORY_REPOS_ROOT: pasta contendo Fábrica de Regras, Fábrica de Receitas, FABRICA_DE_FORMULAS e Fabrica_Metacognicao.
- CV_TESSERACT: executável Tesseract; CV_PYTHON: Python do launcher; CV_OWN_IMAGE: referência própria autorizada opcional para testes.

Duas pastas lado a lado, candidate/ (núcleo e frontend) e Desktop-Biblioteca-Mineracao-R4/ (servidor R4 e launcher). Executar python -B Desktop-Biblioteca-Mineracao-R4/entry_final.py --health para servidor de saúde loopback; encerrar com Enter. Para launcher Windows compile launcher_final.cs com csc .NET Framework, referências System.Drawing/Windows.Forms, Microsoft.Web.WebView2.Core/WinForms de SDK instalado/licenciado, WebView2 Runtime e ícone próprio autorizado. Sem redistribuir DLLs ou EXE candidato.

Aparência pixel-a-pixel, biblioteca anterior, projeto inicial e algumas ferramentas antigas dependem de assets e dados locais não publicados. Use somente assets próprios/licenciados em candidate/assets/; launch-project*.json são locais/opcionais. Quality usa modelo Q2 local; Q3 legado usa fontes fixadas em candidate/native/pins.json; nenhum dos dois é a mineração R4. Neural usa weights.npz do treinamento sintético local (SHA no model_config); pesos não distribuídos. Nenhum áudio, voz ou dado pessoal incluído.

Testes de checkpoint/crash usam referência própria autorizada; QA UI necessita cópia histórica privada do banco. Os testes foram executados na cópia local original R4; variante sanitizada não é nova homologação de instalador.
