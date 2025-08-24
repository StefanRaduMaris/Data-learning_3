

import requests

Path1 = '/api/text'

contor = 0
URL = f'https://techy-api.vercel.app/{Path1}'

raspuns = requests.get(URL)
print(raspuns.status_code)
print(raspuns.content)
sir =str(raspuns.content)

try:
    with open('Fisier1.txt','r') as file_handler:
        contor = len(file_handler.readlines()) + 1
        
except:
    contor = 1

#daca vrem sa scriem in continuare folosim 'a' nu 'w'
with open ('Fisier1.txt','a') as file_handler:
    file_handler.write(f'{contor} {sir}')
    file_handler.write('\n')
    contor += 1 
    