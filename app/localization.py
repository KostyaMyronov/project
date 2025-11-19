from os import listdir
from os.path import isfile, join

files = [i for i in listdir('localization') if isfile(join('localization'))]

lang = {}

for i in range(0, len(files)):
    lang[files['w'][0:2]] = {}

for j in range(0, len(files)):
    languages = list(lang.keys())
    with open('localization/%s.txt' % languages[j], encoding='utf-8'
              ) as file:
        for line in file:
            if ' = ' in line:
                name, value = line.split(' = ')
                lang[languages[j]][name] = value.rstrip()