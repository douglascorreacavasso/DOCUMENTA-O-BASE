# PONTE Arquivos Público – candidato 0.2.1 paralelo

Esta é a variante derivada **do código-fonte publicado** da entrega PONTE 0.2.0 do proprietário (commit `36363561c060f9e353207c5d0f244f20442e3f37`), não uma reconstrução do executável. Preserva a identidade e os dados da edição instalada do Claude.

## Novidades
- Android: serviço foreground sob ação explícita, notificação de andamento/cancelamento, fila persistente de envios, reconexão limitada ao PC TLS fixado, seleção cumulativa e deduplicação de pendências, miniaturas e caixas de seleção legíveis. Se não houver acesso persistente SAF, pede que a pessoa selecione novamente antes de enviar em fundo.
- PC: instalação, diretório de configuração e nome separados; porta padrão 8444; não inicia o receptor LAN sem ação explícita. O QR de versão abre esta documentação, não finge baixar APK de produção ainda indisponível. QR de conexão `ponte-publico://parear`; o aplicativo novo também aceita QR antigo no leitor interno.
- Receptor, journal, pin TLS, código temporário, verificação de recibo e regras de mover são preservados. Sem acesso global ao armazenamento, sem firewall automático, sem serviço Windows persistente.

## Instalar e validar em segurança
1. A edição original usa Android ID `br.com.ponte.arquivos`; a pública usa `br.com.ponte.arquivos.publico`. São aplicativos distintos. A fila, permissões e históricos **não são migrados automaticamente**. Não desinstale o original e não apague os arquivos recebidos.
2. No Windows, a nova instalação é `PonteArquivosPublico`, com configuração independente. Verifique e escolha uma pasta nova para receber os testes. Abra o receptor, inicie e leia o QR usando o PONTE Público. O teste inicial deve ser **Copiar**, com um pequeno arquivo criado especificamente para testar. Confira antes de usar Mover.
3. Compilação candidata e artefatos: [execuções do candidato](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions?query=branch%3Acandidate%2Fponte-publica-paralela-0.2.1-20261223). Consulte resultado e SHA-256 no artefato antes de abrir. Um APK debug é apenas teste; pode coexistir com edição original, mas não constitui canal de atualização pública.
4. A release original 0.2.0 tem certificado diferente do debug 0.2.1. Não pode receber atualização pelo APK debug. Esta variante exige uma **chave de assinatura independente e durável**, mantida fora do Git por uma autoridade autorizada; não criada nem rotacionada nesta rodada. Sem chave disponível, `assembleRelease` produz APK unsigned, que **não é instalável**. Para futura distribuição da variante, configure o mecanismo de build `PONTE_PUBLIC_KEYSTORE` e `PONTE_PUBLIC_KEYSTORE_SENHA` autorizados e confira a assinatura, sem reutilizar a chave original. Não armazene chave nem senha em GitHub público; não migre/desinstale ambos para contornar assinatura.

O candidato não substitui nenhuma instalação do usuário. Testes em runners remotos são separados de homologação em celular físico e de assinatura final. O receptor Windows permanece compatível com o protocolo TLS v1 existente; o aplicativo de teste pode emparelhar manualmente com a edição original se necessário. A interface não preserva caminho relativo no destino; escolhe pasta de origem via SAF e transmite nomes de arquivos, sem cópia cega de pastas privadas.

## R2 – download direto do APK de teste

[APK 0.2.2 Público TESTE](https://raw.githubusercontent.com/douglascorreacavasso/DOCUMENTA-O-BASE/refs/heads/candidate/ponte-publica-paralela-0.2.1-20261223/projetos/PONTE-ARQUIVOS/instaladores-publico/PONTE-Publico-0.2.2-R2-TESTE.apk) · [SHA-256](instaladores-publico/SHA256-R2-TESTE.txt). Validação [CI](https://github.com/douglascorreacavasso/DOCUMENTA-O-BASE/actions/runs/51414343554): scanner, 300 arquivos idênticos com tela apagada, fila reaberta e receptor Windows. R1 teste obsoleto. Não desinstale o original nem instale versão debug sobre uma versão assinada com certificado diferente. Sem assinatura pública estável.
