import requests
import os
from datetime import datetime, timezone
from time import sleep
from config import token, status

headers = {
    'authorization': token,
    'content-type': 'application/json',
}

def notify(title, description, color, fields=None):
    url = os.getenv('WEBHOOK_URL', '').strip()
    if not url:
        return
    embed = {
        'title': title,
        'description': description,
        'color': color,
        'fields': fields or [],
        'footer': {'text': 'BDV ON TOP • Status Monitoring'},
        'timestamp': datetime.now(timezone.utc).isoformat(),
    }
    try:
        response = requests.post(url, json={
            'username': 'BDV Status Animation',
            'embeds': [embed],
            'allowed_mentions': {'parse': []},
        }, timeout=10)
        if not response.ok:
            print('Webhook HTTP', response.status_code, flush=True)
    except requests.RequestException:
        print('Webhook indisponible', flush=True)

notify('🟢・DÉMARRAGE', 'Status Animation démarré.', 0x57F287)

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
            success = 200 <= r.status_code < 300
            notify(
                '🔄・STATUS ANIMATION' if success else '🔴・ERREUR STATUS',
                'Statut mis à jour.' if success else 'La mise à jour a échoué.',
                0x57F287 if success else 0xED4245,
                [
                    {'name': 'Statut demandé', 'value': texte[:1024], 'inline': False},
                    {'name': 'Résultat', 'value': 'Succès' if success else 'Échec', 'inline': True},
                    {'name': 'Code HTTP', 'value': str(r.status_code), 'inline': True},
                    {'name': 'Hébergement', 'value': 'Railway' if os.getenv('RAILWAY_ENVIRONMENT') else 'Local', 'inline': True},
                    {'name': 'Prochaine rotation', 'value': 'Dans 5 minutes', 'inline': True},
                ],
            )
            sleep(300)
except KeyboardInterrupt:
    print('Script arrêté.')
