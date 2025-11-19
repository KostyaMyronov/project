import configparser

def load_config(way):
    config = configparser.ConfigParser()
    config.read(way, encoding='utf-8')
    return config