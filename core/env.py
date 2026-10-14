from dotenv import load_dotenv
import os

load_dotenv()

token = os.environ.get('TOKEN')
siteBaseURL = "https://items.blossomcraft.org/"
serverName = "BlossomCraft"
databaseFile = "core/database.db"
