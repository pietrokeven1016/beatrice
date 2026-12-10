"""Cliente Discord da Beatrice."""
from __future__ import annotations

import logging

import discord
from discord.ext import commands


logger = logging.getLogger("beatrice.bot")


class BeatriceBot(commands.Bot):
    def __init__(self, command_prefix: str = "!") -> None:
        intents = discord.Intents.default()
        intents.message_content = True

        super().__init__(
            command_prefix=command_prefix,
            intents=intents,
            help_command=None,
            case_insensitive=True,
        )

    async def setup_hook(self) -> None:
        """Carrega os comandos antes de conectar aos servidores."""
        from beatrice.cogs.basic import BasicCommands

        await self.add_cog(BasicCommands(self))
        logger.info("Comandos básicos carregados.")

    async def on_ready(self) -> None:
        if self.user is None:
            logger.warning("Discord conectou, mas a identidade do bot não foi retornada.")
            return

        await self.change_presence(
            status=discord.Status.idle,
            activity=discord.Game(name="na Biblioteca Proibida"),
        )
        logger.info("Conectada como %s (ID: %s)", self.user, self.user.id)
        logger.info("Servidores conectados: %s", len(self.guilds))

    async def on_command_error(
        self, context: commands.Context, error: commands.CommandError
    ) -> None:
        if isinstance(error, commands.CommandNotFound):
            return
        if isinstance(error, commands.MissingRequiredArgument):
            await context.reply(
                "Está faltando alguma informação. Verifique como usar esse comando.",
                mention_author=False,
            )
            return
        logger.exception(
            "Erro no comando %s:",
            getattr(context.command, "qualified_name", "desconhecido"),
            exc_info=error,
        )
        await context.reply(
            "Hmph... algo não funcionou como deveria. Tente novamente em instantes.",
            mention_author=False,
        )
