import discord
from discord.ext import commands, tasks

from core.utils import updateFromSite

class RepeatingTasksCog(commands.Cog):
    def __init__(self, bot):
        self.bot: discord.Bot = bot
        
    @commands.Cog.listener()
    async def on_ready(self):
        if not self.pullData.is_running():
            self.pullData.start()


    @tasks.loop(minutes=30)
    async def pullData(self):
        print("Refreshing Data.")
        await updateFromSite()
        
def setup(bot: discord.Bot):
    bot.add_cog(RepeatingTasksCog(bot))