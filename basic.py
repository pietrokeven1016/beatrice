"""Comandos de verificação da primeira etapa."""
from __future__ import annotations

import discord
from discord.ext import commands


class BasicCommands(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.command(name="ping")
    @commands.guild_only()
    async def ping(self, ctx: commands.Context) -> None:
        """Verifica se a Beatrice está respondendo."""
        latency_ms = round(self.bot.latency * 1000)
        await ctx.reply(
            f"Pong! Betty está online. Latência: **{latency_ms} ms**.",
            mention_author=False,
        )

    @commands.command(name="betty_status", aliases=["beatrice_status"])
    async def betty_status(self, ctx: commands.Context) -> None:
        """Mostra o estado técnico/narrativo simples da Betty."""
        await ctx.reply(
            "Betty está na Biblioteca Proibida, ocupada com seus livros. "
            "Por enquanto, a biblioteca está funcionando em sua versão inicial.",
            mention_author=False,
        )

    @commands.command(name="biblioteca")
    async def biblioteca(self, ctx: commands.Context) -> None:
        """Abre a primeira interação temática da Biblioteca Proibida."""
        embed = discord.Embed(
            title="Biblioteca Proibida",
            description=(
                "Hmph. Então você encontrou a biblioteca.\n\n"
                "Não toque nos livros sem permissão e, principalmente, não faça barulho. "
                "Betty estava ocupada lendo. O que deseja, visitante?"
            ),
            color=discord.Color.from_rgb(177, 151, 220),
        )
        embed.set_footer(text="Beatrice AI • versão inicial")
        await ctx.reply(embed=embed, mention_author=False)

    @commands.command(name="ajuda_betty", aliases=["betty_ajuda"])
    async def ajuda_betty(self, ctx: commands.Context) -> None:
        """Lista os comandos disponíveis nesta versão."""
        prefix = self.bot.command_prefix
        if not isinstance(prefix, str):
            prefix = "!"

        embed = discord.Embed(
            title="Comandos da Biblioteca",
            description=(
                f"`{prefix}ping` — verifica se Betty está respondendo.\n"
                f"`{prefix}betty_status` — mostra o estado atual.\n"
                f"`{prefix}biblioteca` — inicia uma pequena cena na biblioteca.\n"
                f"`{prefix}ajuda_betty` — mostra esta lista."
            ),
            color=discord.Color.from_rgb(177, 151, 220),
        )
        await ctx.reply(embed=embed, mention_author=False)
