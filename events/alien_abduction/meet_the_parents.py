# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_dating_match [alien_abduction/dating_match.py]: go_for_dinner on a win (in 4 to 10 days)
# --- End of story links ---

# Follows a lovely dinner with a date from Andromeda (alien_dating_match): now meet the family.

EVENT = {
    "id": "alien_meet_the_parents",
    "title": "Meet the Parents (All Nine)",
    "description": "{partner} has been quiet since that first dinner. Now it comes out: the family is in orbit and they want to meet you. All nine parents. There will be a meal. {partner} suggests you wear something you don't mind losing.",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": ["dating", "married"]},
    "once": True,
    "after": {
        "event": "alien_dating_match",
        "outcome": "win",
        "in_days": [4, 10],
        "option": "go_for_dinner",
    },
    "options": [
        {
            "label": "Bring a homemade trifle",
            "description": "Nobody in Andromeda has layers.",
            "critical_success": "The trifle causes a sensation. Nine parents weep into nine spoons and one of them calls you 'our soft one'. You're in.",
            "success": "They're delighted by the layers. {partner} squeezes your hand with most of their hands.",
            "mild_success": "They eat the dish and leave the trifle. It's still a compliment, apparently.",
            "mild_failure": "One parent thinks the jelly is a relative. It takes a while to explain.",
            "failure": "The custard starts a family argument about things from six thousand years ago.",
            "critical_failure": "The trifle is declared a weapon. You spend the evening trapped in a floating bubble with a spoon.",
            "effects": {"happiness": "+L", "social": "+M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Answer all their questions honestly",
            "conduct": "honest",
            "description": "They have scanners. There's little point fibbing.",
            "critical_success": "You admit you don't know what you're doing with your life. All nine say neither do they. It's the warmest evening you can remember.",
            "success": "Your honesty goes down well. The smallest parent gives you a stone that means 'approved'.",
            "mild_success": "It's going fine until they ask what you do on Tuesdays. You don't know either.",
            "mild_failure": "They ask how many eyes you're planning to have. There's a disappointed silence.",
            "failure": "The scanner finds the time you pretended to like their music. {partner} looks hurt.",
            "critical_failure": "You honestly admit you prefer Earth food. Nine parents stop chewing at once.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Say you've got a cold",
            "description": "It's only an orbit. They'll come round again.",
            "critical_success": "They send up a medicine that cures everything, including colds you haven't had yet. You feel marvellous and slightly guilty.",
            "success": "{partner} goes without you and brings back leftovers that only move a bit.",
            "mild_success": "They send their love and a very large scanner to check on the cold.",
            "mild_failure": "{partner} knows you're fibbing. {partner} has seven ways of knowing.",
            "failure": "All nine parents arrive at your bedside with soup. You have to keep sneezing for four hours.",
            "critical_failure": "They lock your whole house so nobody can leave, to be safe. {partner} is not speaking to you.",
            "effects": {"stress": "-M"},
            "checks": {"health": -1},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}
