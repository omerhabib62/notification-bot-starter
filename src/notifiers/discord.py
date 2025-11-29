import requests
import json
from datetime import datetime

class DiscordNotifier:
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url

    def send_alert(self, title: str, message: str, color: int = 16711680):
        """
        Sends a rich embed alert to Discord.
        Color 16711680 = Red (Error)
        Color 65280 = Green (Success)
        """
        if not self.webhook_url:
            print("Error: No Webhook URL provided.")
            return

        payload = {
            "embeds": [
                {
                    "title": title,
                    "description": message,
                    "color": color,
                    "timestamp": datetime.utcnow().isoformat(),
                    "footer": {
                        "text": "Mercenary Notification System"
                    }
                }
            ]
        }

        try:
            response = requests.post(
                self.webhook_url, 
                data=json.dumps(payload), 
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()
            print(f"✅ Alert sent to Discord: {title}")
        except Exception as e:
            print(f"❌ Failed to send alert: {e}")