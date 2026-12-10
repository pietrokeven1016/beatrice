# Beatrice AI — versão inicial 0.1.0

Projeto independente para Discord, baseado no GDD em `docs/GDD_Beatrice_AI.docx`.

## O que esta versão faz

- Conecta uma aplicação Discord exclusiva da Beatrice.
- Usa prefixo `!` e `Message Content Intent`.
- Responde a `!ping`, `!betty_status`, `!biblioteca` e `!ajuda_betty`.
- Define uma presença simples: "na Biblioteca Proibida".
- Mantém token fora do código, no arquivo local `.env`.

**Ainda não inclui IA, Supabase, memória persistente, relacionamento, enigmas avançados ou mensagens espontâneas.** Esses módulos entram depois de confirmarmos a conexão básica.

## Requisitos

- Windows 10/11 64-bit.
- Python 3.12 (recomendado para manter compatibilidade com ambientes de hospedagem comuns).
- Aplicação criada no Discord Developer Portal.
- `Message Content Intent` ativado na página Bot.

## Instalação no Windows

1. Extraia o ZIP para uma pasta simples, por exemplo `C:\Bots\Beatrice_AI`.
2. Instale Python 3.12 x64, caso ainda não tenha.
3. Dê dois cliques em `setup.bat` e espere terminar.
4. Abra o arquivo `.env` com o Bloco de Notas.
5. Substitua `COLE_SEU_TOKEN_AQUI` pelo token do bot. Não coloque aspas e não compartilhe esse arquivo.
6. Salve o `.env`.
7. Convide a aplicação para seu servidor Discord com os escopos/permissões descritos no passo a passo da conversa.
8. Dê dois cliques em `run.bat`.
9. No Discord, teste `!ping`, `!biblioteca` e `!ajuda_betty`.

## Instalação manual (PowerShell)

Na pasta do projeto:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
python main.py
```

## Segurança

- Nunca envie o token em mensagens, prints, arquivos públicos ou repositórios.
- Não envie o arquivo `.env` para mim. Para suporte, compartilhe somente mensagens de erro com tokens e dados sensíveis ocultos.
- Se o token vazar, redefina-o no Discord Developer Portal.

## Estrutura

```text
Beatrice_AI/
├── beatrice/
│   ├── cogs/
│   │   └── basic.py
│   ├── personality/
│   │   └── beatrice_core.md
│   └── bot.py
├── docs/
│   └── GDD_Beatrice_AI.docx
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
├── run.bat
└── setup.bat
```

## Próximas etapas (não incluídas nesta versão)

1. Conexão com provedor de IA e prompt operacional.
2. Testes de personalidade e proteção contra respostas fora do personagem.
3. Banco Supabase exclusivo e memória individual.
4. Relacionamento, biblioteca interativa, enigmas e promessas.
5. Cooldowns, opt-out e interações espontâneas.
6. Revisão de logs, falhas e consumo antes da primeira hospedagem.
