from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# REEMPLAZA ESTO CON LA URL QUE TE DIO TU BOT EN LARK
LARK_WEBHOOK_URL = "https://open.larksuite.com/open-apis/bot/v2/hook/028a3075-9cc9-471f-94d4-a0f0cf25e79f"

@app.route('/netlify-webhook', methods=['POST'])
def netlify_webhook():
    payload = request.json
    
    # 1. Extraer datos útiles del JSON que manda Netlify
    site_name = payload.get('name', 'Sitio Desconocido')
    commit_url = payload.get('commit_url', '#')
    error_message = payload.get('error_message', 'Revisa los logs para más detalles.')
    branch = payload.get('branch', 'main')

    # 2. Estructurar una Message Card atractiva para Lark
    lark_card = {
        "msg_type": "interactive",
        "card": {
            "header": {
                "title": {
                    "tag": "plain_text",
                    "content": f"🚨 Deployment Failed: {site_name}"
                },
                "template": "red" # Pone el encabezado en rojo de alerta
            },
            "elements": [
                {
                    "tag": "div",
                    "text": {
                        "tag": "lark_md",
                        "content": f"**Branch:** `{branch}`\n**Error Summary:** {error_message}"
                    }
                },
                {
                    "tag": "action",
                    "actions": [
                        {
                            "tag": "button",
                            "text": {
                                "tag": "plain_text",
                                "content": "Ver Commit en GitHub"
                            },
                            "type": "danger",
                            "url": commit_url
                        }
                    ]
                }
            ]
        }
    }

    # 3. Enviar la tarjeta al chat de Lark
    response = requests.post(LARK_WEBHOOK_URL, json=lark_card)
    
    if response.status_code == 0 or response.status_code == 200:
        return jsonify({"status": "alert_sent"}), 200
    else:
        return jsonify({"status": "error", "lark_response": response.text}), 500

if __name__ == '__main__':
    # Corremos el servidor local en el puerto 5000
    app.run(port=5000, debug=True)