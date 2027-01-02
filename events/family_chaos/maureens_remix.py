# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_group_chat_voicenotes [family_chaos/group_chat_voicenotes.py]: send_a_voice_note_back (in 4 to 9 days)
# --- End of story links ---

# What became of an earlier choice.

EVENT = {
    "id": "family_maureens_remix",
    "after": {
        "event": "family_group_chat_voicenotes",
        "option": "send_a_voice_note_back",
        "outcome": "any",
        "in_days": [4, 9],
    },
    "title": "Auntie Maureen's Greatest Hits",
    "description": "There are eighteen new voice notes. Auntie Maureen has found out how to **save** things. She's kept yours, the one you sent back that time, and she's put a tune behind it. It's been played at a christening. She'd like you to do another, 'a longer one, love, for the album'.",
    "options": [
        {
            "label": "Record the album",
            "description": "One take. No kettle.",
            "conduct": "kind",
            "critical_success": "It's eleven minutes long and there isn't a wasted word. The family sit in silence at the end. Somebody's uncle asks for the vinyl. There's a vinyl.",
            "success": "Everyone loves it at the anniversary party. Your little brother knows all of it by heart, and wishes he didn't.",
            "mild_success": "It's fine. The dog does the chorus, and the dog's good.",
            "mild_failure": "You leave a long gap in the middle. It's the bit that everyone likes.",
            "failure": "You forget to stop recording. Side two's mostly you, looking for the stop button.",
            "critical_failure": "You think the recording has stopped and say something rude about her cooking. That bit is released as the single.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"happiness": "-M", "stress": "+S"},
        },
        {
            "label": "Ask her to delete it",
            "description": "Nicely. In writing.",
            "conduct": "honest",
            "critical_success": "She's very embarrassed, and she deletes it, and then she deletes the other seventeen, and the whole family has the first quiet Sunday since the phones came in.",
            "success": "'Oh, if you'd only said,' she says, in nine minutes. But it's gone.",
            "mild_success": "She deletes it from her phone. It's on the good one that it's still on.",
            "mild_failure": "She doesn't know how to delete things. She sends a voice note to ask.",
            "failure": "She sends it to everybody, with 'do NOT listen to this' on the front.",
            "critical_failure": "She tries to delete it, and it goes to everyone she's ever met, and a taxi firm. The taxi firm use it when you're on hold.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Say that your phone's broken",
            "description": "You can hear her not believing you.",
            "conduct": "shifty",
            "critical_success": "She posts you a card instead. It's short, it's kind, and it's got a ten-pound note in it, and you read it several times.",
            "success": "She says never mind, and rings a cousin. You hear the cousin's note. It's got maracas.",
            "mild_success": "She says she'll keep a space for you on side two.",
            "mild_failure": "She sends you a phone. It's her old one. It's got all of the voice notes on it.",
            "failure": "She comes round to look at it. It rings while it's in her hand.",
            "critical_failure": "She comes round to look at it, records you explaining, and there's your album.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
