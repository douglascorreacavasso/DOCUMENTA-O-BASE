# Instalador universal (Windows x64)

Um workflow central gera, homologa e publica instaladores para os repositórios do portfólio.
Cada repositório só precisa de **dois arquivos**: `instalador.json` (identidade + versão) e
`.github/workflows/instalador.yml` (8 linhas que chamam o central).

## O que o usuário final recebe
- Instalador `Nome-Setup-Windows-x64.exe` (Inno Setup), **sem administrador**, em `%LOCALAPPDATA%\Programs\<Nome>`.
- Já instalado? Atualiza **na mesma pasta, sem perguntas**, preservando arquivos criados pelo usuário. Mesma versão = reparo. **Downgrade bloqueado.**
- **Atualização automática**: tarefa agendada do usuário (diária às 12:30 + 3 min após entrar no Windows) que baixa a Release mais nova, **confere o SHA-256** e instala em silêncio — **só se o programa estiver fechado**.
- Atalho **"<Nome> - Verificar atualizações"** no menu Iniciar (pergunta antes; se o programa estiver aberto, avisa que vai fechar).
- Desinstalação remove programa, registro e tarefa; **não apaga dados do usuário**.

## Como publicar uma versão nova
1. Aumente `"versao"` no `instalador.json` (ex.: `1.0.0` → `1.0.1`) e faça push na `main`.
2. O CI constrói, homologa no Windows e cria a Release `v1.0.1`.
3. Os PCs com o programa instalado atualizam sozinhos na próxima verificação.

Release existente **nunca é sobrescrita**: para publicar de novo, aumente a versão.
Pull requests só constroem e homologam (não publicam).

## instalador.json
Campos comuns: `app_id` (fixo para sempre — muda = vira outro programa), `nome`, `versao` (X.Y.Z, nunca `0.0.0`),
`modo`, `executavel`, opcional `icone` (.ico) e `teste_fumaca` (`argumentos`, `espera_segundos`).

### modo `python` (PyInstaller, pasta única)
```json
{
  "app_id": "DouglasCorreaCavasso.GRAVATELA", "nome": "GRAVA-TELA", "versao": "1.0.0",
  "modo": "python", "executavel": "GRAVA-TELA.exe",
  "python": {
    "entrada": "main.py", "requirements": "requirements.txt", "janela": true,
    "dados": ["web;web"], "coletar": [], "coletar_dados": ["soundcard"], "ocultos": [], "caminhos": []
  }
}
```
O conteúdo fica na mesma pasta do `.exe` (`--contents-directory .`), então código que usa
`os.path.dirname(__file__)` continua achando seus arquivos como quando roda pelo `.bat`.
**Não serve sem ajuste** para programas que relançam a si mesmos com `sys.executable script.py`
(com PyInstaller, `sys.executable` é o próprio `.exe`) — use o modo `pronto` nesses casos.

### modo `web` (HTML/JS)
```json
{ "app_id": "DouglasCorreaCavasso.NewAPI", "nome": "New-API", "versao": "1.0.0",
  "modo": "web", "executavel": "New-API.exe",
  "web": { "raiz": ".", "indice": "index.html", "excluir": ["scripts"] } }
```
Gera um lançador que serve a pasta só em `127.0.0.1` (porta fixa por programa) e abre janela
própria no Edge/Chrome (`--app`), com perfil separado em `%LOCALAPPDATA%\<Nome>\perfil-janela`.

### modo `pronto` (o repositório já tem build próprio)
```json
{ "app_id": "...", "nome": "...", "versao": "...", "modo": "pronto", "executavel": "App.exe",
  "pronto": { "comando": "./build.ps1", "pasta_saida": "dist/App" } }
```

## .github/workflows/instalador.yml (copiar igual em cada repositório)
```yaml
name: Instalador Windows
on:
  push:
    branches: [main]
    paths: ['instalador.json']
  pull_request:
    paths: ['instalador.json', '.github/workflows/instalador.yml']
  workflow_dispatch:
permissions:
  contents: write
jobs:
  instalador:
    uses: douglascorreacavasso/DOCUMENTA-O-BASE/.github/workflows/instalador-windows.yml@main
    with:
      publicar: ${{ github.event_name != 'pull_request' }}
```

## Homologação no CI (cada build)
Instala uma versão anterior sintética `0.0.0` → atualiza para a atual sem `/DIR` (mesma pasta,
arquivo do usuário preservado) → confere tarefa agendada e resposta do atualizador → abre o
programa (modo web: autoteste HTTP; demais: precisa abrir sem erro) → downgrade recusado →
reparo restaura arquivo apagado → desinstala (programa, registro e tarefa removidos; dados ficam).

## Limitações conhecidas (honestas)
- **Sem assinatura digital**: o SmartScreen pode pedir "Mais informações → Executar assim mesmo".
- O teste de fumaça prova que o programa **abre** sem erro; não testa as funções internas.
- Dependências externas não-Python (ffmpeg, Tesseract, modelos grandes) não são embutidas automaticamente.
- A tarefa diária consulta a API pública do GitHub (limite de 60 consultas/hora por IP — sobra para uso normal).
- Arquivos que uma versão antiga instalou e a nova não tem mais continuam na pasta (o Inno não remove sozinho).

## Arquivos
| Arquivo | Função |
|---|---|
| `configuracao.py` | lê e valida `instalador.json` (fonte única da versão) |
| `construir.py` | gera a pasta do programa (python/web/pronto) |
| `lancador_web.py` | executável dos programas web |
| `gerar_iss.py` | gera o script Inno Setup |
| `atualizador.ps1` | atualização automática e manual, tarefa agendada |
| `testar_instalacao.ps1` | homologação no runner Windows |
| `exemplo-web/`, `exemplo-python/`, `exemplo-pronto/` | projetos de teste do autoteste |

## Segurança e concorrência (R4)

- A versão da Release deve ser estável, com três componentes numéricos; admite-se o sufixo histórico `-windows`. Versões alpha/beta/RC não são tratadas como versões finais.
- O download exige asset único, URL oficial exata, tamanho anunciado e uma única linha de SHA-256 correspondente ao nome do instalador. O registro Windows e a existência do executável são conferidos após a atualização.
- Registro e remoção da tarefa não dependem da trava do atualizador, para permitir a chamada pelo instalador filho. Consultas concorrentes respondem `estado: ocupado` com código 4.
- A bancada Windows testa as funções reais de versão, origem e hash e a concorrência entre processos. Isso não substitui a prova entre Releases oficiais nem assinatura digital.

## Modo pronto e consistência de versões (R5)

O terceiro exemplo central usa um executável .NET Framework compilado pelo próprio projeto, sem PyInstaller, com arquivo auxiliar e teste de abertura. O instalador universal empacota somente a saída do build. Ele não substitui um instalador próprio já distribuído sem auditoria de identidade e migração. A versão 0.0.0 de homologação continua sintética, mas agora tem marcador `versao.txt` e configuração próprios. Os testes comparam também o SHA-256 do executável antes/depois da tentativa de downgrade e do reparo. A prova entre duas Releases oficiais continua independente.

## Dados mutáveis no diretório do programa (R6)

Para programas legados que escrevem ao lado do executável, declare `"dados_preservados": ["dados", "SAIDA"]` no `instalador.json`. São nomes simples de diretórios na raiz do programa instalado. Seus arquivos iniciais só são copiados quando não existem; arquivos modificados e criados pelo usuário não devem ser sobrescritos em upgrade/reparo nem removidos na desinstalação. A bancada testa isso com hashes e colisão de nome de um seed declarado em `teste_fumaca.arquivos_mutaveis`. A migração de instalações antigas que registraram dados como arquivos comuns ainda exige teste específico. Não usar para bibliotecas/código que precisam ser atualizados. Nenhuma alteração automática nos aplicativos.

## Prova complementar com HTTP simulado

No exemplo nativo central, o CI instala o pacote anterior real e executa seu atualizador original. Apenas a API e o download são simulados com arquivos locais. Verifica adiamento com programa aberto, recusa do checksum adulterado, atualização com execução real do setup filho, preservação de dados, tarefa, versão, abertura e desinstalação. O relatório `prova-local/resultado-local.txt` é independente. Não equivale à prova de duas Releases oficiais do New-API; não publica nada nem habilita a fase 3.
