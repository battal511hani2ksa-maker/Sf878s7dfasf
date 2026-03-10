import discord

class ControlMenu(discord.ui.Select):

    def __init__(self):

        options = [
            discord.SelectOption(label="الحماية", description="اعدادات الحماية"),
            discord.SelectOption(label="الادارة", description="اوامر الادارة"),
            discord.SelectOption(label="المعلومات", description="معلومات السيرفر")
        ]

        super().__init__(
            placeholder="اختر قسم",
            min_values=1,
            max_values=1,
            options=options
        )

    async def callback(self, interaction: discord.Interaction):

        if self.values[0] == "الحماية":
            await interaction.response.send_message("🛡️ قسم الحماية", ephemeral=True)

        elif self.values[0] == "الادارة":
            await interaction.response.send_message("⚙️ قسم الادارة", ephemeral=True)

        elif self.values[0] == "المعلومات":
            await interaction.response.send_message("📊 معلومات السيرفر", ephemeral=True)


class ControlView(discord.ui.View):

    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(ControlMenu())