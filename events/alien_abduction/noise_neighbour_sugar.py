# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_noise_complaint [alien_abduction/alien_noise_complaint.py]: knock_and_ask_politely, hum_back on a win (in 6 to 18 days)
# --- End of story links ---

# Follows a friendly end to alien_noise_complaint: the saucer crew, now neighbours, call round.

EVENT = {
    "id": "alien_noise_sugar",
    "title": "A Cup of Sugar",
    "description": "There's a knock. It's the tired creature from the saucer on the empty land, still in its slippers and holding a mug. 'You were very kind about the humming,' it says. 'So I thought of you. Have you any sugar? About four hundred kilograms.'",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [
        {
            "event": "alien_noise_complaint",
            "outcome": "win",
            "in_days": [6, 18],
            "option": "knock_and_ask_politely",
        },
        {
            "event": "alien_noise_complaint",
            "outcome": "win",
            "in_days": [6, 18],
            "option": "hum_back",
        },
    ],
    "options": [
        {
            "label": "Lend it what you've got",
            "description": "One bag. It's a start.",
            "critical_success": "It takes one grain, thanks you for your generosity and leaves a jar of something that tastes of holidays. You will never need to buy honey again.",
            "success": "It accepts the bag with enormous gratitude and returns the mug full of space sweets.",
            "mild_success": "It takes the sugar and says it'll bring the mug back. You watch your mug walk into the saucer.",
            "mild_failure": "It takes the sugar, then the salt, 'to be safe'. You drink bitter tea for a week.",
            "failure": "It tips the whole bag into its slipper and looks at you as if to ask where the rest is.",
            "critical_failure": "The sugar goes into the engine. The saucer hiccups all night, at the same note that made your teeth itch.",
            "effects": {"social": "+M", "happiness": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Invite it in for tea",
            "key": "invite_it_in_for_a_brew",
            "description": "You can sort the sugar out over tea.",
            "critical_success": "It stays three hours, explains why the saucer was parked there and cries a little about home. You've made a friend with a very quiet engine.",
            "success": "You have a lovely chat about neighbours, hums and the price of slippers. It leaves happy and sugarless.",
            "mild_success": "It comes in, sits in your favourite chair and says very little, but seems to like it.",
            "mild_failure": "It drinks the tea, the milk and the spoon. It is very sorry about the spoon.",
            "failure": "It hums while it drinks, at exactly the old note. Your teeth remember.",
            "critical_failure": "It invites the rest of the crew. Twelve of them. In slippers. Your sofa gives up.",
            "effects": {"happiness": "+M", "social": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say you have none left",
            "key": "say_you_re_all_out",
            "description": "You have a full cupboard. It doesn't need to know.",
            "critical_success": "It quite understands, and apologises for troubling you. Next door gives it sugar and gets the space sweets. You don't mind. Much.",
            "success": "It nods, walks back across the empty land and leaves you in peace.",
            "mild_success": "It looks past you at the sugar bag on the counter, then politely pretends it didn't.",
            "mild_failure": "It asks to check. You stand in front of the cupboard for ten awkward minutes.",
            "failure": "Its mug has a sensor. The mug goes off. Everyone is embarrassed.",
            "critical_failure": "The saucer parks in your front garden until you remember to be polite.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"social": "-S", "stress": "+XS"},
        },
    ],
}
