
import json
from pathlib import Path
from datetime import datetime, timezone


DATA_DIR = Path(__file__).resolve().parents[2] / "data"
STORAGE_FILE = DATA_DIR / "conversations.json"


def initialize_storage():

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not STORAGE_FILE.exists():
        STORAGE_FILE.write_text(
            "{}",
            encoding="utf-8"
        )


def load_conversations():

    initialize_storage()

    with open(STORAGE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_conversation(conversation):

    conversations = load_conversations()

    conversation["updated_at"] = datetime.now(
        timezone.utc
    ).isoformat()

    conversations[conversation["conversation_id"]] = conversation

    with open(STORAGE_FILE, "w", encoding="utf-8") as file:
        json.dump(
            conversations,
            file,
            indent=4,
            ensure_ascii=False
        )


def get_conversation(conversation_id):

    conversations = load_conversations()

    return conversations.get(conversation_id)


def get_all_conversations():
    conversations = load_conversations()
    return list(conversations.values())