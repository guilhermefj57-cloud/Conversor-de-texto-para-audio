**Projeto**

- **Nome:** Conversor de Texto para Áudio
- **Arquivo principal:** `conversor.py`

**Descrição:**

- **Resumo:** Pequeno utilitário em Python que converte texto digitado pelo usuário em um arquivo MP3 usando a biblioteca `gTTS` (Google Text-to-Speech). O script lê texto da entrada padrão, converte para fala e salva o resultado em `saida_audio_digitado.mp3` por padrão.

**Pré-requisitos**

- **Python:** 3.8 ou superior
- **Pacotes Python:** `gTTS`
- **Internet:** necessário (o serviço do Google TTS é usado)

**Instalação (Windows / PowerShell)**

```
python -m venv .venv
# Ativar no PowerShell:
.\.venv\Scripts\Activate.ps1
# Se preferir (prompt cmd):
\.venv\Scripts\activate
pip install --upgrade pip
pip install gTTS
```

**Uso**

- Execute o script:

```
python conversor.py
```

- Quando solicitado, digite o texto que deseja converter e pressione `ENTER`. O arquivo gerado será `saida_audio_digitado.mp3` (ou o valor definido na constante `NOME_ARQUIVO_MP3`).

**Configurações importantes**

- **`NOME_ARQUIVO_MP3`**: nome do arquivo de saída (padrão: `saida_audio_digitado.mp3`). Altere diretamente em `conversor.py` para mudar o nome do arquivo gerado.
- **`IDIOMA_VOZ`**: código do idioma passado para `gTTS` (padrão: `pt` para português). Para outros idiomas, use o código correspondente (ex.: `en` para inglês).

**Observações / Solução de problemas**

- **Conexão:** `gTTS` requer acesso à internet para gerar o áudio; verifique a conexão se ocorrerem erros de rede.
- **Erros no console:** o script exibe mensagens de erro no terminal e encerrará em caso de falha.

**Como contribuir**

- Abra uma issue descrevendo o problema ou sugestão.
- Envie um pull request com testes e descrição clara das mudanças.

**Licença**

- Nenhuma licença explícita foi definida neste repositório. Adicione uma `LICENSE` conforme suas necessidades.

---

Arquivo fonte: `conversor.py` — script interativo que solicita texto e salva um arquivo MP3 com a fala.
