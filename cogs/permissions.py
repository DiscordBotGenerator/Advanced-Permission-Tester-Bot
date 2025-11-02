import discord
from discord.ext import commands

class Permissions(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name='check_permissions', help='Checks permissions of a role in a channel.')
    async def check_permissions(self, ctx, role: discord.Role, channel: discord.TextChannel = None):
        """Checks permissions of a role in a channel."""
        if channel is None:
            channel = ctx.channel

        # Get permissions object for the role in the channel
        permissions = channel.permissions_for(role)

        # Build a detailed report
        report = f"**Permissions for {role.mention} in {channel.mention}:**\n"
        report += "```\n"
        allowed = []
        denied = []
        for perm, value in permissions:
            if value:
                allowed.append(perm)
            else:
                denied.append(perm)

        if allowed:
            report += "Allowed:\n  " + "\n  ".join(allowed) + "\n\n"
        else:
            report += "No permissions allowed.\n\n"

        if denied:
            report += "Denied:\n  " + "\n  ".join(denied) + "\n"
        else:
            report += "No permissions denied.\n"

        report += "```"

        await ctx.send(report)

    @commands.command(name='check_server_permissions', help='Checks server-wide permissions of a role.')
    async def check_server_permissions(self, ctx, role: discord.Role):
        """Checks server-wide permissions of a role."""

        permissions = role.permissions

        report = f"**Server-Wide Permissions for {role.mention}:**\n"
        report += "```\n"
        allowed = []
        denied = []
        for perm, value in permissions:
            if value:
                allowed.append(perm)
            else:
                denied.append(perm)

        if allowed:
            report += "Allowed:\n  " + "\n  ".join(allowed) + "\n\n"
        else:
            report += "No permissions allowed.\n\n"

        if denied:
            report += "Denied:\n  " + "\n  ".join(denied) + "\n"
        else:
            report += "No permissions denied.\n"

        report += "```"

        await ctx.send(report)

async def setup(bot):
    await bot.add_cog(Permissions(bot))
