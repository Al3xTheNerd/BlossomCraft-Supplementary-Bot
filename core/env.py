from dotenv import load_dotenv
import os

load_dotenv()

token = os.environ.get('TOKEN')
suitePartnerKey = os.environ.get('SUITE_PARTNER_KEY')
siteBaseURL = "https://items.blossomcraft.org/"
serverName = "BlossomCraft"
databaseFile = "core/database.db"
