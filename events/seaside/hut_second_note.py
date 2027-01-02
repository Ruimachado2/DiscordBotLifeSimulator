# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_beach_hut [seaside/beach_hut.py]: give_it_a_coat_of_paint, just_have_a_cup_of_tea on a win (in 5 to 14 days)
# May book:
#   sea_shingle_dispute [seaside/shingle_dispute.py]: go_and_have_the_word on a loss (in 3 to 10 days)
# --- End of story links ---

# A Second Note From Hut Thirteen

EVENT = {
    "id": "sea_hut_second_note",
    "title": "A Second Note",
    "after": [
        {
            "event": "sea_beach_hut",
            "option": "give_it_a_coat_of_paint",
            "outcome": "win",
            "in_days": [5, 14],
        },
        {
            "event": "sea_beach_hut",
            "option": "just_have_a_cup_of_tea",
            "outcome": "win",
            "in_days": [5, 14],
        },
    ],
    "once": True,
    "description": "A postcard of Little Bracing arrives, in the same handwriting as the note in Beach Hut 13. 'You kept it nice,' it says. 'Now the neighbours at Hut 12 want to talk to you.'",
    "options": [
        {
            "label": "Go and talk to them",
            "key": "go_and_have_the_word",
            "description": "Take biscuits.",
            "critical_success": "The neighbours at Hut 12 turn out to be delightful and give you their deckchair money to say thank you.",
            "success": "A kettle, a chat and a new custom of waving.",
            "mild_success": "A short word about where your chairs go.",
            "mild_failure": "It was several words.",
            "failure": "There is an argument over a small strip of pebbles.",
            "critical_failure": "There is a vote about you, by show of flip-flops. You lose it unanimously.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Paint Hut 12 as a peace offering",
            "key": "paint_twelve_as_a_peace_offering",
            "description": "Nobody minds a bit of paint.",
            "critical_success": "The row looks so fine that the parish pays you for the whole job.",
            "success": "The Hut 12 neighbours are thrilled with their new stripes.",
            "mild_success": "They like one stripe.",
            "mild_failure": "You run out of paint at the door.",
            "failure": "They had only just painted it. You buy them more paint.",
            "critical_failure": "It was the wrong hut again, and this one was a protected, historic hut.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Send a postcard back",
            "description": "Wish they were here.",
            "critical_success": "Your postcard is so charming that it is framed in the hut window.",
            "success": "A nice reply comes: all is well.",
            "mild_success": "They reply with a drawing of a kettle.",
            "mild_failure": "You post it without a stamp.",
            "failure": "Your handwriting is read as a threat.",
            "critical_failure": "Your card is pinned up on the front as an example of rudeness.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
