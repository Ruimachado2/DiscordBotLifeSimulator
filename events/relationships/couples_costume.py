# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_rel_couples_costume [relationships/after_rel_couples_costume.py]: swap_costumes_in_the_taxi on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Couples Costume

EVENT = {
    "id": "rel_couples_costume",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Couples Costume",
    "description": (
        "You and {partner} agreed on a couples costume for the fancy dress "
        "party. You were sure you said 'salt and pepper'.\n\n"
        "You're dressed as a salt shaker. {partner} is dressed as a "
        "Victorian chimney sweep. Neither of you will admit to being wrong. "
        "The taxi is outside."
    ),
    "options": [
        {
            "label": "Invent a story that links them",
            "description": "'We're... a salty chimney? It's historical.'",
            "critical_success": "Your story is so wild and so committed that you win best costume. {partner} has never found you funnier.",
            "success": "Everyone loves the backstory. By midnight, three other couples are copying you.",
            "mild_success": "Nobody understands it, but you both commit so hard that it's charming.",
            "mild_failure": "You tell the story so many times that you start disagreeing about the details. In public.",
            "failure": "The host asks you to stop explaining it. Then asks you to leave the kitchen. Then the party.",
            "critical_failure": "You tell the story to a real historian, who is dressed as a lamp. She corrects you all night.",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_nans_costume"]},
                    "success": "You throw on Nan's knitted costume over the top and announce you're the superhero who rescues sweeps from salt. Nobody can argue with knitwear.",
                    "mild_success": "Nan's knitted costume ties it all together, more or less.",
                    "failure": "The knitted costume raises more questions than the salt did. You're asked to leave the kitchen.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
        },
        {
            "label": "Swap costumes in the taxi",
            "description": "Compromise. In a very small space.",
            "critical_success": "You swap costumes in the taxi and both look amazing. The taxi driver gives you a lift home for free, out of respect.",
            "success": "The swap works. You arrive laughing, slightly crumpled, very much in love.",
            "mild_success": "You swap, but you're both wearing half of each costume. You're now salt-sweeps.",
            "mild_failure": "You get stuck in the salt shaker together. You arrive at the party as one, very cross, condiment.",
            "failure": "The taxi driver films the whole thing. It's on the local news by morning.",
            "critical_failure": "You both fall out of the taxi at a red light, half-dressed, in front of your boss's house.",
            "performance_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "You both fall out of the taxi at a red light, half-dressed, in front of the vicar's house.",
                }
            ],
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Go as a solo act each",
            "description": "Separate costumes, separate lives. For tonight.",
            "critical_success": "You both have a brilliant night separately and meet in the middle of the dance floor at midnight, like a film.",
            "success": "You each have a great time and swap stories on the way home.",
            "mild_success": "A fun night, though {partner} spends a lot of it talking to someone charming dressed as a wheelie bin.",
            "mild_failure": "Everyone asks where your other half is. All night. You lose count after sixty.",
            "failure": "{partner} wins best costume with someone else dressed as a broom. They look perfect together.",
            "critical_failure": "{partner} and the broom start a band. You're asked to be the roadie.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M"},
        },
        {
            "label": "Stay home in costume",
            "description": "Pizza. Telly. A salt shaker and a chimney sweep.",
            "critical_success": "The best night in you've ever had. You order pizza in costume and the delivery man stays for a film.",
            "success": "A cosy night in. You never take the costumes off. It becomes a tradition.",
            "mild_success": "A nice night in, though the salt shaker costume doesn't fit on the sofa.",
            "mild_failure": "The pizza place hangs up on you when you say 'it's a salt shaker and a sweep'.",
            "failure": "{partner} sulks all night about missing the party, in soot.",
            "critical_failure": "Your neighbours see you through the window and call the police about the 'giant shaker'.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "hair_big_day_updo", "option": "go_taller", "outcome": "win"}
                        ]
                    },
                    "success": "You still remember how the big hairdo went, and do it again for the sofa. {partner} is dazzled.",
                },
            ],
        },
    ],
}
