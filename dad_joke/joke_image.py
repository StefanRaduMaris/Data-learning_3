#salvam ca imagine

import requests
import os

URL = 'https://icanhazdadjoke.com/'
header = {
    'Accept':'application/json'
}
raspuns = requests.get(URL,headers=header)
print(raspuns.text)

json_dict = raspuns.json()
joke_id = json_dict['id']

image_url = f'https://icanhazdadjoke.com/{joke_id}.png'

raspuns2 = requests.get(image_url)
print(raspuns2.content)

joke_folder ='joke'

if not os.path.isdir(joke_folder):
    os.mkdir(joke_folder)    

with open(f'{joke_folder}/{joke_id}.png','wb') as file_writer:
    file_writer.write(raspuns2.content)
