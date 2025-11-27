import configparser
from localization import lang

config = configparser.ConfigParser()
config.read('config/bot.ini')

user_lang = config['bot']['user_lang']

if user_lang not in list(lang.keys()):
    user_lang = 'en'