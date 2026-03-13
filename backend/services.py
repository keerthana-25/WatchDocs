import hashlib
import asyncio
from datetime import datetime
from sqlalchemy.orm import Session
import models

async def check_site(db: Session, site: models.Site):
    # Mocking Browser Use: generating a random hash simulating new content
    new_hash = hashlib.md5(f"{site.url}-{datetime.now().isoformat()}".encode()).hexdigest()
    
    if site.latest_content_hash and site.latest_content_hash != new_hash:
        # Mocking AI Analysis (Gemini)
        summary = f"Simulated AI Summary: Important changes detected on {site.name}. The layout has been updated and a new article was posted."
        
        change_log = models.ChangeLog(
            site_id=site.id,
            summary=summary,
            change_type="MODIFICATION"
        )
        db.add(change_log)
        
        # Mocking Voice Call Integration (Vapi)
        trigger_voice_call(f"Hey, there's an update on {site.name}.")
        
    site.latest_content_hash = new_hash
    site.last_checked = datetime.utcnow()
    db.commit()

def trigger_voice_call(message: str):
    # This would make a POST request to Vapi API
    print(f"📞 [VAPI MOCK] Initiating call to user: {message}")

async def ai_chat_response(message: str) -> str:
    # Mocking Gemini Chat Assistant
    if "github" in message.lower():
        return "Ah, I see you are interested in coding! How about monitoring https://github.com/trending?"
    return f"I'm your Site Sentinel AI assistant. I can help you find interesting websites to monitor based on your interests. You mentioned: '{message}'."
