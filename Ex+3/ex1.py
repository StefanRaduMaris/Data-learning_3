

import requests

word ='beutiful'
t='sl'
url =f'https://api.datamuse.com/words?{t}={word}'

raspuns =  requests.get(url)
# print(raspuns.status_code)
# print(raspuns.text)

with open("Sound like Beutifull.json",'w') as file_writer:
    file_writer.write(raspuns.text) 

t2 = 'ml'
word2 = 'women'
url2 =f'https://api.datamuse.com/words?{t2}={word2}'


raspuns2 = requests.get(url2)
with open("Mean like Beutifull.json",'w') as file_writer:
    file_writer.write(raspuns2.text) 