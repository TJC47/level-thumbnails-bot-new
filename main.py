import os
import disnake
import requests
import random
from disnake.ext import commands, tasks
from disnake import Option, OptionType
from enum import Enum
TOKEN = "token here"
VERIFIED_ROLE_ID = 1388882220198133942
REQUESTER_ROLE_ID = 1322781201853059111
AUTO_ACCEPT_ROLE_ID = 1322781201853059113
SUBMISSION_CHANNEL_ID = 1322794119222919243
LT_SUBMISSION_CHANNEL_ID = 1366197694208671744
REQUEST_CHANNEL_ID = 1343752655004110990

ADDED_TAG = 1283044731093254165
INVAILD_TAG = 1283044805655527435
DUPE_TAG = 1284762738069078028


from PIL import Image 

intents = disnake.Intents.default()
intents.members = True
intents.message_content = True


CUSTOM_STATUSES = [
    "Submit Level Thumbnails"
]

activity = disnake.Activity(type=disnake.ActivityType.custom, name="custom", state=random.choice(CUSTOM_STATUSES))
bot = commands.Bot(command_prefix="lt!", intents=intents,activity=activity)
def isNumberOnly(string: str):
    numbers = "0123456789"
    if string == "": return False
    for char in string: 
        if char not in numbers: return False
    else: return True
async def runChecks(message: disnake.Message,headless=False):
    if message.author == bot.user:
        return
    if not headless:
        await message.channel.send("> ### 🔃 Running Checks...")
    ids = message.content.split("\n")
    id_index = 0
    canContinue = True
    errorCount = 0
    alreadyHave = []
    stopAutoAdd = False
    for id in ids:
        if not isNumberOnly(id):
            if not headless:
                await message.channel.send(f"> ## ⚠️ **Issue**: `{id} is not a valid ID.`",allowed_mentions=disnake.AllowedMentions.none())
                if id == "":
                    await message.channel.send(f"""<@{message.author.id}>
# [Your Post's Elements are in the Wrong Place](https://cdn.discordapp.com/attachments/1269303135050924153/1275092265366454374/FyrqiRM.png?ex=67106ff6&is=670f1e76&hm=81557cc604d572c5fd6d56b7b14b4a4c2edddedca6d653ea11cfbf208e075141&)""")
            errorCount += 1
            canContinue = False
    
    if len(ids) != len(message.attachments):
        if not headless:
            await message.channel.send("> ## ⚠️ **Issue**: `ID and Attachment counts don't match.`")
        errorCount += 1

        canContinue = False


    for attachment in message.attachments:
        if not attachment.filename.endswith(".png"):
            if not headless:
                await message.channel.send(f"## **Issue**: `{attachment.filename} is not a png file.`",allowed_mentions=disnake.AllowedMentions.none())
            canContinue = False
            errorCount += 1

        if attachment.width != None and attachment.height != None:
            if attachment.width < 1920 or attachment.height < 1080 :
                if not headless:
                    await message.channel.send(f"## **Issue**: `{attachment.filename} isn't 1920x1080 or higher.`",allowed_mentions=disnake.AllowedMentions.none())
                canContinue = False
                errorCount += 1
            if (attachment.width/attachment.height) != 1.7777777777777777:
                if not headless:
                    await message.channel.send(f"## **Issue**: `{attachment.filename} is not 16:9.`",allowed_mentions=disnake.AllowedMentions.none())
                canContinue = False
                errorCount += 1


    for id in alreadyHave:
        if not headless:
            await message.channel.send(f"## **Warn**: `{id} already has a thumbnail, are you sure you want to replace it?`",allowed_mentions=disnake.AllowedMentions.none())
            await message.channel.send(content=f"https://tjcsucht.net/t/{id}.png",allowed_mentions=disnake.AllowedMentions.none())
        stopAutoAdd = True


    return [canContinue,errorCount,stopAutoAdd]


async def runGit(message: disnake.Message,replace = False):
    if message.author == bot.user:
        return
    ids = message.content.split("\n")
    id_index = 0
    
    await message.channel.send('> ### ➕ **Commiting...**')
    try:
        for attachment in message.attachments:
            attachment_url = await attachment.save(f"/home/tjc/server/anarchythumbs/temp/{ids[id_index]}.png")
            attachment_c_pil = Image.open(f"/home/tjc/server/anarchythumbs/temp/{ids[id_index]}.png")
            attachment_c_resized = attachment_c_pil.resize((1920,1080),resample=Image.BILINEAR)
            attachment_c_resized.save(f"/media/tjc/nas/web/thumbs/{ids[id_index]}.png",format="PNG")
            os.remove(f"/home/tjc/server/anarchythumbs/temp/{ids[id_index]}.png")
            try:
                os.remove(f"/media/tjc/nas/web/anarchycache/{ids[id_index]}.webp")
            except:
                pass
            try:
                os.remove(f"/media/tjc/nas/web/anarchycache/{ids[id_index]}-small.webp")
            except:
                pass
            try:
                os.remove(f"/media/tjc/nas/web/anarchycache/{ids[id_index]}-medium.webp")
            except:
                pass
            await message.channel.send(f"> ### ➕ ID {ids[id_index]} Commited!",allowed_mentions=disnake.AllowedMentions.none())
            id_index += 1
            
        await message.reply("> # ✅ Thumbnails Successfully Added.\nThumbnail/s may take up to a minute to appear in game.")
    except Exception as err:
        await message.reply(content=f"> # ❌ Error adding thumbnail/s:\n```text\n{err}, {type(err)}```")
class cardInfo(str, Enum):
    WrongPlace = 'wrong_place'
    LayerOfDots = 'layer_of_dots'
    NoClip = 'no_clip'
    LowQuality = 'low_quality'
    Jpeggy = 'jpeggy'
    Stretched = 'stretched'
    TitleCard = 'title_card'

@bot.slash_command()
async def thumbnail(ctx,id: int):
    """[public] Displays a thumbnail :shock:"""
    if id == 69:
        await ctx.send(content="gidagdegdagda o",ephemeral=False)
        return
    
    await ctx.send(content="Getting Thumbnail...",ephemeral=False)
    if requests.get(f"https://www.tjcsucht.net/anarchy/{id}").status_code != 404:
        await ctx.edit_original_message(content=f"[{id}](https://www.tjcsucht.net/anarchy/{id})",allowed_mentions=disnake.AllowedMentions.none())        
        return
    await ctx.edit_original_message(content=f"{id} doesn't have a thumbnail",allowed_mentions=disnake.AllowedMentions.none())

@bot.slash_command()
async def reject(ctx):
    """[thumbnail mod] Reject a thumbnail."""
    userIsVerified = False
    
    for role in ctx.author.roles:
        if role.id == VERIFIED_ROLE_ID:
            userIsVerified = True
            break
    if not userIsVerified:
        await ctx.send(content="You do not have permission to use this command.",ephemeral=True)
        return
    if type(ctx.channel) != disnake.Thread or type(ctx.channel.parent) != disnake.channel.ForumChannel or not (ctx.channel.parent.id == SUBMISSION_CHANNEL_ID or ctx.channel.parent.id == LT_SUBMISSION_CHANNEL_ID):
        await ctx.send(content="You used the wrong bot lmfao",ephemeral=True)
        return
    await ctx.send(content="Rejected.",ephemeral=True)
    await ctx.channel.send("> # ❌ Rejected.\nPlease make a new post with the issues resolved. Please <#1391463944320843897> for more information.")
    m = None
    async for message in ctx.channel.history(limit=1000,oldest_first=True):
        m = message
        break
    await m.thread.edit(locked=True,archived=True)

@bot.slash_command()
async def accept(ctx,replace: bool):
    """[thumbnail mod] Accept a thumbnail."""
    userIsVerified = True
    for role in ctx.author.roles:
        if role.id == VERIFIED_ROLE_ID:
            userIsVerified = True
            break
    if not userIsVerified:
        await ctx.send(content="You do not have permission to use this command.",ephemeral=True)
        return
    if type(ctx.channel) != disnake.Thread or type(ctx.channel.parent) != disnake.channel.ForumChannel or not (ctx.channel.parent.id == SUBMISSION_CHANNEL_ID or ctx.channel.parent.id == LT_SUBMISSION_CHANNEL_ID):
        await ctx.send(content="🟡 Running Checks again...",ephemeral=True)
        await ctx.edit_original_message(content="Not in Thumbnail channel!")
        return
    await ctx.send(content="🟡 Running Checks again...",ephemeral=True)
    m = None
    async for message in ctx.channel.history(limit=1000,oldest_first=True):
        m = message
        break
    checks = await runChecks(m,True)
    if checks[0]:
        await ctx.edit_original_message(content="🟢 Check passed. Thumbnail Accepted.")
        await m.channel.send(f"> # ✅ Accepted by {ctx.author.mention}")
        await runGit(m,replace)
        await m.thread.edit(locked=True,archived=True)
    else:
        await ctx.edit_original_message(content=f"🔴 Checks failed, can't accept that. Issues: {checks[1]}")

@bot.slash_command()
async def randomize(ctx):
    """[public] Request a Random Thumbnail"""
    print("fetching random thumbnail")
    await ctx.send("Getting Random Thumbnail...",ephemeral=False)

    url = f"https://tjcsucht.net/api/thumbindex"
    try:
        response = requests.get(url)
        thumbindex = response.json()
        selectedthumbnail = random.choice(thumbindex["level_ids"])
        await ctx.edit_original_message(content=f"Random Thumbnail: [**{selectedthumbnail['id']}**]({selectedthumbnail['url']})\nLast updated: <t:{int(thumbindex['last_updated'])}:R>")
    except Exception as err:
        await ctx.edit_original_message(content=f"Could not fetch thumbnail. Error:\n```text\nUnexpected {err}, {type(err)}```")
@bot.slash_command()
# gives user requester role if the user has a verified role, else if the user has a request role and wants to remove it, it will remove the role
async def request(ctx):
    """[verified] Give User a Requester Role. (run again to remove role)"""
    userIsRequester = False
    userIsVerified = False
    
    for role in ctx.author.roles:
        if role.id == REQUESTER_ROLE_ID:
            userIsRequester = True
        if role.id == AUTO_ACCEPT_ROLE_ID:
            userIsVerified = True
            
    if userIsRequester and userIsVerified:
        await ctx.author.remove_roles(ctx.guild.get_role(REQUESTER_ROLE_ID))
        await ctx.send(content="You no longer have the requester role.",ephemeral=True)
    elif userIsVerified and not userIsRequester:
        await ctx.author.add_roles(ctx.guild.get_role(REQUESTER_ROLE_ID))
        await ctx.send(content="You now have the requester role.",ephemeral=True)
    else:
        await ctx.send(content="You do not have permission to use this command.",ephemeral=True)

@bot.slash_command()
# allows users to pick a choice and a specific choice will output a message
async def card(ctx, card: cardInfo, user: disnake.Member):
    """[thumbnail mod] Output an info card to targetted user."""
    userIsVerified = False
    if not user:
        await ctx.send("User isn't mentioned.", ephemeral=True)
        return
    
    for role in ctx.author.roles:
        if role.id == VERIFIED_ROLE_ID:
            userIsVerified = True
            break

    if card == cardInfo.WrongPlace and userIsVerified:
        await ctx.send(f"<@{user.id}>\n# [Your Post's Elements are in the Wrong Place](https://cdn.discordapp.com/attachments/1269303135050924153/1275092265366454374/FyrqiRM.png?ex=67106ff6&is=670f1e76&hm=81557cc604d572c5fd6d56b7b14b4a4c2edddedca6d653ea11cfbf208e075141&)")
    elif card == cardInfo.LayerOfDots and userIsVerified:
        await ctx.send(f"<@{user.id}>\n# [Your Post has a Layer of Dots](https://cdn.discordapp.com/attachments/1269303135050924153/1275092265743683625/etMWq8y.png?ex=66c4a1b6&is=66c35036&hm=57df9d871db96a3261a07f21c4ed1402c60b9ed5ab6137cb45954ee4adbc63bf&)")
    elif card == cardInfo.NoClip and userIsVerified:
        await ctx.send(f"<@{user.id}>\n# [Your Thumbnail contains Noclip](https://cdn.discordapp.com/attachments/1269303135050924153/1275092266108850249/AP9Vuc1.png?ex=66c4a1b6&is=66c35036&hm=b7b63d93b88606d22bbae8ca815c899399384dd0260c793680ad486762072c2b&)")
    elif card == cardInfo.LowQuality and userIsVerified:
        await ctx.send(f"<@{user.id}>\n# [Your Thumbnail contains Low Quality](https://cdn.discordapp.com/attachments/1269303135050924153/1275092266494464000/umNZmKm.png?ex=66c4a1b6&is=66c35036&hm=eacd0e914b576d53aff27bba549d9091c519f86162f0656f62f582d009116439&)")
    elif card == cardInfo.Jpeggy and userIsVerified:
        await ctx.send(f"<@{user.id}>\n# [Your Thumbnail is JPEGGY](https://cdn.discordapp.com/attachments/1269303135050924153/1275092267010490516/aelhCsK.png?ex=66c4a1b6&is=66c35036&hm=45c08657abfb8ef13a0c40f7e229e8135d64435f0528a0234e58b73119d6b7c1&)")
    elif card == cardInfo.Stretched and userIsVerified:
        await ctx.send(f"<@{user.id}>\n# [Your Thumbnail is Stretched / Squashed](https://cdn.discordapp.com/attachments/1269303135050924153/1275092267870457937/CfL6xZw.png?ex=66c4a1b6&is=66c35036&hm=8a581ad21832af4fb68c53b94d2d010949e756492f865881dae1bb65cd67a2da&)")
    elif card == cardInfo.TitleCard and userIsVerified:
        await ctx.send(f"<@{user.id}>\n# [Your Thumbnail contains Title Card](https://cdn.discordapp.com/attachments/1275297944421138495/1275298741540360212/how_to_not_title_card.png?ex=66c56201&is=66c41081&hm=3f2c3fdc03f1df30df638c337cdc2159106e7e649ca5c4656bdfa026223a9a42&)")
    else:
        await ctx.send("You do not have permission to use this command or Invaild choice.", ephemeral=True)
        
@bot.command()
async def test(ctx: commands.Context,number: int):
    await ctx.reply("Test Completed.")

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})\n------")
    status_change.start()
@bot.event
async def on_message(m: disnake.Message):
    if m.position == 0 and m.thread != None and type(m.thread.parent) == disnake.channel.ForumChannel and m.thread.parent.id == REQUEST_CHANNEL_ID:
        # check if both id and attachment exist in the post, then ping the user with the requester role
        print("requester message created")
        ids = m.content.split("\n")
        if len(ids):
            await m.channel.send(f"Please wait for a user with the <@&{REQUESTER_ROLE_ID}> or **Verified Thumbnailer** to submit this request for you.")
        else:
            await m.channel.send("ID doesn't exist in the post. Please resubmit with a vaild ID.")
            await m.thread.add_tags(INVAILD_TAG)
            await m.thread.edit(locked=True,archived=True)
        return

    if m.position == 0 and m.thread != None and type(m.thread.parent) == disnake.channel.ForumChannel and (m.thread.parent.id == SUBMISSION_CHANNEL_ID or m.thread.parent.id == LT_SUBMISSION_CHANNEL_ID):
        print("submission message created")
        checks = await runChecks(m)
        if checks[0] == True:
            userIsVerified = False
            userCanAccept = True
            for role in m.author.roles:
                if role.id == VERIFIED_ROLE_ID:
                    userIsVerified = True
                    userCanAccept = True
                    break
                if role.id == AUTO_ACCEPT_ROLE_ID:
                    userIsVerified = True
                    break
            userCanAccept = True
            userIsVerified = True
            if userIsVerified:
                if checks[2] == False:
                    await runGit(m)
                    await m.thread.edit(locked=True,archived=True)
                else:
                    if not userCanAccept:
                        await m.channel.send(f"> # ❗ Conflict Detected!\nYour submission has some conflicts. Ask a user with the <@&{VERIFIED_ROLE_ID}> role to accept it.")
                    else:
                        await m.channel.send(f"> # ❗ Conflict Detected!\nYour submission has some conflicts. Run the `/accept` command manually. (everyone has permission just do it)")
            else:
                await m.channel.send(f"> ## 🟡 Waiting for a user with the <@&{VERIFIED_ROLE_ID}> role to accept.")
        else:
            if checks[1] == 1:
                await m.channel.send(f"> # ❗ Issues Detected!\nYou have **1** unresolved issue, please resolve it and make a new post.")
            if checks[1] > 1:
                await m.channel.send(f"> # ❗ Issues Detected!\nYou have **{checks[1]}** unresolved issues, please resolve them and make a new post.")
            await m.thread.edit(locked=True,archived=True)

    if m.author.bot:
        return


@bot.event
async def on_thread_create(thread: disnake.Thread):
    print("thread created")

@tasks.loop(minutes=1)
async def status_change():
    activity = disnake.Activity(type=disnake.ActivityType.custom,name="custom",state=random.choice(CUSTOM_STATUSES))
    await bot.change_presence(status=disnake.Status.online,activity=activity)


print("""
###############- Thumbnails Bot -###############
# Originally created by CDC modified by TJC47  #
#                                              #
# -> Starting up!                              #
################################################
""")

if __name__ == "__main__":
    bot.run(TOKEN)
