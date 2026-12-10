"""Ponto de entrada da Beatrice AI.

Nesta primeira etapa, o bot apenas valida a conexão com o Discord e
responde a comandos locais. IA e banco de dados serão adicionados depois.
"""
from __future__ import annotations

import logging
import os
import sys

from dotenv import load_dotenv

from beatrice.bot import BeatriceBot


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[logging.StreamHandler(sys.stdout)],
    )


def main() -> None:
    load_dotenv()
    configure_logging()
    logger = logging.getLogger("beatrice.startup")

    token = os.getenv("DISCORD_TOKEN", "").strip()
    if not token:
        logger.error(
            "DISCORD_TOKEN não encontrado. Crie o arquivo .env a partir de .env.example."
        )
        raise SystemExit(1)

    prefix = os.getenv("COMMAND_PREFIX", "!").strip() or "!"
    bot = BeatriceBot(command_prefix=prefix)

    try:
        bot.run(token, log_handler=None)
    except KeyboardInterrupt:
        logger.info("Encerramento solicitado pelo usuário.")
    except Exception:
        logger.exception("Falha ao iniciar ou manter a conexão do bot.")
        raise


if __name__ == "__main__":
    main()
