# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_implant [alien_abduction/something_under_the_skin.py]: leave_it_alone on a win (in 2 to 8 days)
# --- End of story links ---

# Follows alien_implant, when "leave_it_alone" went well.

EVENT = {
    "id": "after_alien_implant",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "alien_implant",
        "option": "leave_it_alone",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["abducted"]},
    "title": "The Human Calculator",
    "description": "You left the beeping lump behind your ear alone, and it has made you surprisingly good at maths. The captain of the pub quiz has heard. She really wants to win a **big cash prize** and nobody in her team can do sums.",
    "options": [
        {
            "label": "Join the quiz team",
            "description": "Sums for glory.",
            "critical_success": "You answer the maths round before it's read out. The team carries you home with your share of the prize.",
            "success": "You win the maths round all by yourself and your share covers a very nice week.",
            "mild_success": "You get every sum right and every other question wrong. Second place.",
            "mild_failure": "The lump beeps during the answers and the team is accused of cheating.",
            "failure": "The quiz has no maths round this week. It's all soap operas.",
            "critical_failure": "You answer in a series of beeps and are barred until you can stop.",
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Sort out your own sums",
            "description": "Every bill, at last.",
            "critical_success": "You find you've been overcharged for years, and every penny comes back with an apology.",
            "success": "You go through the lot in ten minutes and find a little refund.",
            "mild_success": "It all adds up, which is disappointing but restful.",
            "mild_failure": "You work it out to forty decimal places and miss lunch.",
            "failure": "You correct the bank, and the bank takes it personally.",
            "critical_failure": "The numbers start to look back at you.",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Ask the lump what it wants",
            "description": "Politely, into a mirror.",
            "critical_success": "It beeps out a recipe for the finest trifle on this planet, and you sleep very deeply.",
            "success": "Two beeps. You decide that means 'you're welcome', and feel oddly cheered.",
            "mild_success": "One beep, which you choose to take well.",
            "mild_failure": "It beeps all night, apparently delighted to be asked.",
            "failure": "It wants a tax return. It has a lot of receipts.",
            "critical_failure": "It phones an office somewhere far past Neptune for you, and leaves you waiting.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "health": -15},
        },
    ],
}
