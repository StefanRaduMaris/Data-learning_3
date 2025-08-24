

import requests
import json
from pprint import pprint
word ='beutiful'
t='sl'
url =f'https://api.datamuse.com/words?{t}={word}'

raspuns =  requests.get(url)
# print(raspuns.status_code)
#pprint(raspuns.json())
lista_dictionare = raspuns.json()
cuvinte = []
for dict in lista_dictionare:
    cuvinte.append(dict['word'])
print(cuvinte)

# with open("Sound like Beutifull.json",'w') as file_writer:
#     file_writer.write(raspuns.text) 

t2 = 'ml'
word2 = 'women'
url2 =f'https://api.datamuse.com/words?{t2}={word2}'

#pprint(raspuns2.json())

# with open("Mean like Beutifull.json",'w') as file_writer:
#     file_writer.write(raspuns2.text) 