# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_aftermath [street_war/war_aftermath.py]: declare_victory_for_the_aliens on a win (next day)
# Always books:
#   neighbour_embassy_barbecue [neighbours/embassy_barbecue.py]: any option (in 6 to 15 days), if its conditions hold
# --- End of story links ---

# The Street War, an ending (after war_aftermath, "Declare victory for the
# aliens"): the saucer stays and Cherry Close becomes an embassy. Sets
# war_aliens_won however the options go.

CLEAR = ["-war_side_street", "-war_side_aliens", "-war_diplomat", "-war_culprit", "-war_hero"]

EVENT = {
    "id": "war_aliens_win",
    "title": "Number Nine Is Now an Embassy",
    "description": (
        "A letter drops through every door on Cherry Close, on thick, faintly glowing "
        "paper. 'THE EMBASSY OF THE PLANET GRZLX IS NOW OPEN AT NUMBER 9. PLEASE KEEP "
        "YOUR GNOMES ON A LEAD.'\n\n"
        "Bins are now collected on a Thursday, which is also now a Tuesday. The street "
        "sign has been replaced with one in three languages. Znarf is on your doorstep, "
        "with a lanyard and a diplomatic passport. 'Congratulations,' he says. 'You're "
        "our first citizen.'"
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Take the diplomatic passport",
            "description": "It's a very nice passport. It has a hologram of a swan.",
            "critical_success": "The passport comes with immunity, a tax rebate and a free seat on the next flight. You, the first citizen, are very happy.",
            "success": "You get the passport. It glows, and so does the queue at the airport. You're waved through.",
            "mild_success": "The passport is good, but only on weekends. It's still better than none.",
            "mild_failure": "The passport is for the wrong planet. It works at the post office, which is useful.",
            "failure": "The passport is rejected by the border, and so is the swan. You spend an hour in a small, beige room.",
            "critical_failure": "The passport is real, but it's registered to a different you. That you is wanted in three solar systems.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["war_aliens_won", *CLEAR], "rep": {"neighbours": "-1"}},
            "failure_sets": {"flags": ["war_aliens_won", *CLEAR]},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Organise the resistance (of one)",
            "description": "It starts with a leaflet. It ends with a leaflet, probably.",
            "critical_success": "The leaflet is so exciting that the whole street joins in. Within a week, there are twenty of you and a shared kettle. The street, once more, is its own.",
            "success": "The leaflet is read by half the street, and a quarter of them like it. It's a movement. A very small movement.",
            "mild_success": "The leaflet is read by one man, who corrects the grammar. He's in.",
            "mild_failure": "The leaflet is returned by the aliens with a 'thanks' sticker. Nobody joins.",
            "failure": "The leaflet is recycled, with a note: 'Please sort your waste'. You're not sure which side it's from.",
            "critical_failure": "The leaflet is read out at the embassy, in a very kind voice. The whole saucer applauds. They put you on the mailing list.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": 20},
            "sets": {"flags": ["war_aliens_won", *CLEAR]},
            "failure_sets": {"flags": ["war_aliens_won", *CLEAR]},
        },
        {
            "label": "Hand over the keys, with a bow",
            "description": "You're their Earth Relations Officer. You've got the desk, and the lanyard.",
            "conditions": {"flags": ["war_side_aliens"]},
            "critical_success": "Znarf is very emotional and gives you a plant and a sash. You're now the Ambassador for the Whole of Earth. Nobody asked for it, and it's glorious.",
            "success": "Znarf shakes your hand with all three of his. You're promoted to Deputy Ambassador, which comes with a very small envelope of cash.",
            "mild_success": "Znarf gives you a certificate. It's pretty. It's in the wrong language, but it has a gold border.",
            "mild_failure": "Znarf thanks you, then moves you to 'Parking'. It's a promotion, in their language.",
            "failure": "Znarf thanks you, then gives your desk to a plant. The plant is better at it.",
            "critical_failure": "Znarf thanks you, then sends you the bill. It's for the use of the desk, for the whole war.",
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["war_aliens_won", *CLEAR], "rep": {"neighbours": "-1"}},
            "failure_sets": {"flags": ["war_aliens_won", *CLEAR]},
        },
    ],
}
