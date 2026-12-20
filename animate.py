import requests
from time import sleep
from config import token, status

headers = {
    'authorization': token,
    'content-type': 'application/json',
}

try:
    while True:
        for texte in status:
            data = {
                'custom_status': {
                    'text': texte,
                    'emoji_name': '🖕🏾'
                }
            }
            r = requests.patch('https://discord.com/api/v9/users/@me/settings', headers=headers, json=data)
            print(r.status_code, texte)
            sleep(300)
except KeyboardInterrupt:
    print('Script arrêté.')