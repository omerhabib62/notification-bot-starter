import os
from dotenv import load_dotenv
from src.notifiers.discord import DiscordNotifier

# Load Environment Variables
load_dotenv()

def simulate_business_event():
    webhook_url = os.getenv("DISCORD_WEBHOOK_URL")
    
    if not webhook_url:
        print("⚠️  Please set DISCORD_WEBHOOK_URL in .env")
        return

    notifier = DiscordNotifier(webhook_url)

    # Scenario 1: Payment Success
    print("--- Simulating Payment Event ---")
    notifier.send_alert(
        title="💰 New Stripe Payment Received",
        message="Customer **Omer Habib** just paid **$50.00** for 'Mercenary API Starter'.",
        color=65280 # Green
    )

    # Scenario 2: Server Crash
    print("\n--- Simulating Server Error ---")
    notifier.send_alert(
        title="🔥 CRITICAL: Database Connection Failed",
        message="The PostgreSQL container is unreachable on port 5435. Please investigate immediately.",
        color=16711680 # Red
    )

if __name__ == "__main__":
    simulate_business_event()