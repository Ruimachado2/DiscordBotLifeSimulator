"""
Traits: flags that give the character a lasting bonus.

Events and options give flags with "sets": {"flags": ["spider_powers"]}.
Most flags are just story memory (used by other events' conditions), but a
flag listed here is also a trait: it is shown in the character's status,
and when an option checks one of the stats in "checks", the bonus is added
to the roll.

    "flag_name": {
        "name": "Shown to players",
        "description": "What it does, in a few words",
        "checks": {"health": 2},   # +2 on rolls that check health
        "daily": {"money": -2},    # (optional) every day, e.g. running costs
        "categories": {"travel_mishaps": 0.5},  # (optional) these events
                                               # are 50% likelier
    }

Items bought in the shop (/shop; the "shop": True cards in
events/shopping/) are traits whose flag starts with "item_". Activities
(/activity) give some too, like "gym_regular".
"""

from ..types import Trait
from .storytellers import TROUBLE_CATEGORIES
from .thoughts import THOUGHTS

TRAITS: dict[str, Trait] = {
    # Thoughts being dwelt on and the quirks they leave (engine/thoughts.py).
    **{
        f"think_{key}": {"name": t["thinking"], "description": "On their mind", "checks": t["cost"]}
        for key, t in THOUGHTS.items()
    },
    **{
        f"quirk_{key}": {"name": t["quirk"], "description": "A quirk", "checks": t["gain"]}
        for key, t in THOUGHTS.items()
    },
    # Who is telling this life (engine/storyteller.py), voted on its first day.
    "teller_gentle": {
        "name": "Told by Aunt Marjorie",
        "description": "A gentle life: trouble is rarer",
        "categories": dict.fromkeys(TROUBLE_CATEGORIES, -0.5),
    },
    "teller_usual": {
        "name": "Told by the Town Clerk",
        "description": "An ordinary life: the usual amount of trouble",
    },
    "teller_chaos": {
        "name": "Told by a Man With a Kazoo",
        "description": "Utter chaos: trouble and strangeness all round",
        "categories": {
            **dict.fromkeys(TROUBLE_CATEGORIES, 0.8),
            "supernatural": 0.5,
            "alien_abduction": 0.5,
        },
    },
    "teller_slow_burn": {
        "name": "Told by the Lighthouse Keeper",
        "description": "Quiet when young, wild when old",
    },
    # Life ambitions (engine/ambitions.py): what the channel wants this life to be.
    "ambition_fortune": {
        "name": "Dreams of a fortune",
        "description": "Money and work find them more often",
        "categories": {"work": 1, "money_madness": 1, "weird_jobs": 1, "inventions": 1},
    },
    "ambition_family": {
        "name": "Dreams of a family",
        "description": "Love, home and family find them more often",
        "categories": {"relationships": 1.5, "family_chaos": 1, "home_life": 1, "weddings": 1},
    },
    "ambition_town": {
        "name": "Dreams of being the town's pride",
        "description": "The town and its business find them more often",
        "categories": {
            "neighbours": 1.5,
            "bureaucracy": 1.5,
            "factions": 1,
            "village_fete": 1,
            "friends": 0.5,
        },
    },
    "ambition_weird": {
        "name": "Dreams of finding out",
        "description": "The strange finds them more often",
        "categories": {
            "supernatural": 1.5,
            "alien_abduction": 1,
            "time_travel": 1,
            "mutations": 1,
            "cast": 1,
        },
    },
    "ambition_adventure": {
        "name": "Dreams of adventure",
        "description": "The world outside finds them more often",
        "categories": {
            "travel_mishaps": 1.5,
            "daredevils": 1,
            "camping": 1,
            "seaside": 1,
            "sports_and_competitions": 0.5,
        },
    },
    # Injuries (engine/injuries.py): left by bad failures that hurt.
    # Each also lowers the most health the character can have. The
    # physio (/activity) or a lucky card heals them.
    "inj_bad_knee": {
        "name": "Bad knee",
        "description": "Clicks on the stairs. Hates running",
        "checks": {"fitness": -1},
    },
    "inj_bad_back": {
        "name": "Bad back",
        "description": "Lifts with the knees now. Complains with the mouth",
        "checks": {"fitness": -1, "health": -1},
    },
    "inj_dodgy_shoulder": {
        "name": "Dodgy shoulder",
        "description": "Can't reach the top shelf without a noise",
        "checks": {"fitness": -1},
    },
    "inj_weak_chest": {
        "name": "Weak chest",
        "description": "Wheezes up hills. Catches every cold going",
        "checks": {"health": -1},
    },
    "inj_wonky_wrist": {
        "name": "Wonky wrist",
        "description": "Writes like a doctor now",
        "checks": {"intelligence": -1},
    },
    "inj_impressive_scar": {
        "name": "Impressive scar",
        "description": "Hurts when it rains. Great at parties",
        "checks": {"health": -1, "social": 1},
    },
    # The toadstool dream's reward (events/mushrooms/grand_cap.py).
    "third_eye": {
        "name": "Slightly open third eye",
        "description": "Sees a bit more than is strictly there",
        "checks": {"intelligence": 1},
        "categories": {"supernatural": 0.5},
    },
    # Officially Deceased (events/bureaucracy/legally_dead.py): haunting
    # the clerk can get you a job, or a ghost.
    "office_ghost": {
        "name": "Office ghost",
        "description": "Paid to rattle chains at the Department of Records",
        "daily": {"money": 3},
    },
    "haunted": {
        "name": "Haunted",
        "description": "A real ghost wants their patch back, and followed you home",
        "checks": {"happiness": -1, "intelligence": -1},
        "daily": {"stress": 1},
        "categories": {"supernatural": 1.0},
    },
    # Strange moods (events/strange_moods/): the mood itself, how the
    # materials went, the madness when it fails, and the artefacts.
    "in_strange_mood": {
        "name": "In a strange mood",
        "description": "Muttering, sketching, staring at doorknobs",
        "checks": {"social": -1},
        "daily": {"stress": 1},
    },
    "fey_inspired": {
        "name": "The right materials",
        "description": "The mood is pleased. Their hands are steady",
        "checks": {"intelligence": 2, "happiness": 2, "health": 2, "fitness": 2},
    },
    "fey_wrong_material": {
        "name": "The wrong materials",
        "description": "Not quite what the mood demanded. It noticed",
        "checks": {"intelligence": -2, "happiness": -2},
    },
    "gone_mad": {
        "name": "Gone mad",
        "description": "The mood broke something. Talks to the furniture",
        "checks": {"intelligence": -2, "social": -2},
        "daily": {"stress": 2},
        "categories": {"strange_moods": 2},
    },
    "item_artefact_cake": {
        "name": "The Cake That Never Goes Stale",
        "description": "Nine tiers. Nobody dares cut it",
        "checks": {"happiness": 2, "social": 2},
    },
    "item_artefact_orrery": {
        "name": "The Orrery of Small Tuesdays",
        "description": "A brass clockwork model of a week that never ends",
        "checks": {"intelligence": 3},
    },
    "item_artefact_lute": {
        "name": "The Silver Lute of Polite Applause",
        "description": "Made of the good cutlery. Everyone claps",
        "checks": {"social": 3},
    },
    "item_artefact_crown": {
        "name": "The Stained-Glass Crown",
        "description": "Light pours through it in colours that cheer",
        "checks": {"happiness": 3},
    },
    "item_artefact_armour": {
        "name": "Bottle-Top Armour of the Last Orders",
        "description": "Ten thousand bottle tops. Clinks. Protects",
        "checks": {"health": 2, "fitness": 1},
    },
    "item_artefact_baffling": {
        "name": "A Baffling Artefact",
        "description": "Nobody knows what it is, but it hums nicely",
        "checks": {"intelligence": 1, "happiness": 1},
    },
    "item_artefact_bone_flute": {
        "name": "The Sunday Roast Bone Flute",
        "description": "Plays one haunting note. People listen",
        "checks": {"social": 3},
        "daily": {"stress": 1},
    },
    "item_artefact_hair_tapestry": {
        "name": "The Drain Hair Tapestry",
        "description": "Shows the future, mostly. Smells of shampoo",
        "checks": {"intelligence": 3, "social": -1},
    },
    "item_artefact_tooth_throne": {
        "name": "The Throne of Lost Teeth",
        "description": "Sit on it and nothing can hurt you. Nobody visits",
        "checks": {"health": 3},
        "daily": {"happiness": -1},
    },
    # Flumpania (events/flumpania/, data/places.py): what a stay there
    # can leave the character with.
    "speaks_flumpanian": {
        "name": "Speaks Flumpanian",
        "description": "All three words, and the eyebrows that go with them",
        "checks": {"social": 1, "intelligence": 1},
    },
    "flumpanian_citizen": {
        "name": "Flumpanian citizen",
        "description": "A passport with a turnip on it. No visa ever runs out",
        "checks": {"social": 1},
    },
    "flumpania_grand_duke": {
        "name": "Grand Duke of Flumpania (disputed)",
        "description": "Won an election against a swan. The swan disagrees",
        "checks": {"social": 1, "happiness": 1},
    },
    # The Goose King's Court and Muddle Junction: a title each.
    "goose_bread_keeper": {
        "name": "Keeper of the Royal Bread",
        "description": "Knighted by the Goose King with a very old baguette",
        "checks": {"social": 1, "happiness": 1},
    },
    "junction_minister": {
        "name": "Minister for Seating",
        "description": "Holds office at Muddle Junction, and the cushion that goes with it",
        "checks": {"social": 1},
    },
    # Thimbledown (events/thimbledown/): the tiny village in the long grass.
    "pocket_buttons": {
        "name": "A pocketful of buttons",
        "description": "Money, in Thimbledown",
    },
    "thimbledown_hero": {
        "name": "Hero of Thimbledown",
        "description": "Stood up to wasps. Not much frightens them now",
        "checks": {"health": 1},
    },
    "job_abroad": {
        "name": "A job abroad",
        "description": "Pays while abroad; stays behind when they go home",
    },
    "spider_powers": {
        "name": "Spider powers",
        "description": "Sticks to walls, lifts cars",
        "checks": {"health": 2},
    },
    "alien_implant": {
        "name": "Alien implant",
        "description": "Picks up radio and occasionally answers",
        "checks": {"intelligence": 2},
    },
    "cult_following": {
        "name": "Online cult following",
        "description": "Thousands hang on your every post",
        "checks": {"social": 1},
    },
    "best_friend": {
        "name": "Best friend",
        "description": "Someone who always has your back",
        "checks": {"social": 1, "stress": 1},
    },
    # Crumbles, the sentient toaster (events/sentient_toaster/). Adopting it
    # gives a helpful pet; offending it starts a grudge. Either way its
    # events turn up twice as often while the flag lasts.
    "pet_toaster": {
        "name": "Crumbles the pet toaster",
        "description": "A sentient toaster with your back",
        "checks": {"intelligence": 1},
        "categories": {"sentient_toaster": 1},
    },
    "toaster_grudge": {
        "name": "Crumbles' grudge",
        "description": "A toaster is plotting against you",
        "checks": {"stress": -1},
        "categories": {"sentient_toaster": 1},
    },
    # The census goose, once it has moved in (events/goose_lodger/). Not a
    # pet: a lodger who pays for nothing, until a card gets rid of it.
    "goose_lodger": {
        "name": "A goose lodger",
        "description": "Eats your food, pays no bills and isn't leaving",
        "daily": {"money": -2},
        "categories": {"goose_lodger": 1},
    },
    # What the character is known for (engine/conduct.py), earned by what
    # the channel picks. Cards in events/conduct/.
    "known_honest": {
        "name": "Known to be honest",
        "description": "People take their word for it: +1 on social rolls, +1 on honest options, −1 on shifty ones",
        "checks": {"social": 1},
        "categories": {"conduct": 1},
    },
    "known_shifty": {
        "name": "Known to be shifty",
        "description": "Quick on their feet: +1 on intelligence rolls, +1 on shifty options, −1 on honest ones",
        "checks": {"intelligence": 1},
        "categories": {"conduct": 1},
    },
    "known_kind": {
        "name": "Known to be kind",
        "description": "It comes back to them: +1 social a day, +1 on kind options, −1 on selfish ones",
        "daily": {"social": 1},
        "categories": {"conduct": 1},
    },
    "known_selfish": {
        "name": "Known to be selfish",
        "description": "Comes out ahead: +1 money a day, +1 on selfish options, −1 on kind ones",
        "daily": {"money": 1},
        "categories": {"conduct": 1},
    },
    # A close shave (engine/mishaps.py): the thing that nearly got them may
    # come back any night, until a card in events/close_shaves/ clears it.
    "on_borrowed_time": {
        "name": "On borrowed time",
        "description": "Something nearly got them, and it isn't finished. 1% a night until it's put right",
        "categories": {"close_shaves": 2},
    },
    # Depression (engine/depression.py): set and lifted by the engine as
    # gloom builds up and wears off. Its roll penalty and daily toll are
    # in constants.py; here it just brings on its own events.
    "depressed": {
        "name": "Depression",
        "description": "Everything feels heavy; good days help it lift",
        "categories": {"depression": 2, "strange_moods": 2},
    },
    # Heirlooms: when a life ends, the next character inherits one, picked
    # by the stat the last character was best at (see HEIRLOOMS in constants.py).
    "heirloom_encyclopaedia": {
        "name": "Dusty encyclopaedia",
        "description": "Inherited from a clever ancestor",
        "checks": {"intelligence": 1},
    },
    "heirloom_address_book": {
        "name": "Grandparent's address book",
        "description": "Inherited, full of useful friends",
        "checks": {"social": 1},
    },
    "heirloom_running_shoes": {
        "name": "Lucky running shoes",
        "description": "Inherited from a sporty ancestor",
        "checks": {"health": 1},
    },
    "heirloom_photo_album": {
        "name": "Family photo album",
        "description": "Inherited memories of a happy life",
        "checks": {"happiness": 1},
    },
    # From activities (/activity).
    "gym_regular": {
        "name": "Gym regular",
        "description": "Knows every machine by name, and every injury by heart",
        "categories": {"fitness": 1.0, "sports_and_competitions": 0.25},
    },
    "student": {
        "name": "Student",
        "description": "Halls, deadlines and one working radiator",
        "categories": {"college": 14.0},
    },
    "course_certificate": {
        "name": "Course certificate",
        "description": "A gold sticker, framed, on the wall",
        "checks": {"intelligence": 1},
    },
    # Items from the shop.
    "item_car": {
        "name": "Second-hand car",
        "description": "Always has a lift to offer; petrol isn't free",
        "checks": {"social": 1},
        "daily": {"money": -2},
        "categories": {"travel_mishaps": 0.5, "dating_disasters": 0.25, "car": 3.0},
    },
    "item_hot_tub": {
        "name": "Garden hot tub",
        "description": "Melts the stress away; the neighbours have opinions",
        "daily": {"money": -1, "stress": -1},
        "categories": {"neighbours": 0.5},
    },
    "item_gaming_pc": {
        "name": "Gaming PC",
        "description": "Sharpens the mind, swallows the evenings",
        "checks": {"intelligence": 1},
        "daily": {"social": -1},
        "categories": {"internet_fame": 0.5},
    },
    "item_gym": {
        "name": "Gym membership",
        "description": "Stronger every week (when you actually go)",
        "checks": {"health": 1},
        "daily": {"money": -1},
        "categories": {"sports_and_competitions": 0.25},
    },
    "item_season_ticket": {
        "name": "Season ticket",
        "description": "Every match day is a good day, mostly",
        "daily": {"money": -1, "happiness": 1},
        "categories": {"sports_and_competitions": 0.5},
    },
    "item_kitchen": {
        "name": "Fancy kitchen",
        "description": "Cooks like a pro, sets off the smoke alarm",
        "checks": {"happiness": 1},
        "categories": {"food_disasters": 0.5, "family_chaos": 0.25},
    },
    "item_bicycle": {
        "name": "Bicycle",
        "description": "Pedals everywhere, mostly uphill",
        "checks": {"health": 1},
        "daily": {"fitness": 1},
        "categories": {"the_park": 0.5},
    },
    "item_metal_detector": {
        "name": "Metal detector",
        "description": "Beeps at treasure, ring pulls and trouble",
        "categories": {"the_park": 0.5, "money_madness": 0.25},
    },
    "item_fish_tank": {
        "name": "Fish tank",
        "description": "Calming, apart from the one that stares",
        "daily": {"money": -1, "stress": -1},
        "categories": {"home_life": 0.25},
    },
    "item_telescope": {
        "name": "Telescope",
        "description": "Sees very far. Some things look back",
        "checks": {"intelligence": 1},
        "categories": {"alien_abduction": 0.5},
    },
    "item_piano": {
        "name": "Piano",
        "description": "Fills the room, and the neighbours' evenings",
        "checks": {"social": 1},
        "categories": {"neighbours": 0.5},
    },
    "item_greenhouse": {
        "name": "Greenhouse",
        "description": "Tomatoes beyond all reason",
        "daily": {"happiness": 1},
        "categories": {"allotments": 0.5},
    },
    "item_camper_van": {
        "name": "Camper van",
        "description": "A home that goes places",
        "daily": {"money": -2, "happiness": 1},
        "categories": {"travel_mishaps": 0.5, "camping": 0.5},
    },
    "club_allotment": {
        "name": "Allotment plot",
        "description": "A patch of mud to call your own",
        "daily": {"money": -1},
        "categories": {"allotments": 0.5},
    },
    "club_swimming": {
        "name": "Swimming pass",
        "description": "The baths, any time they're open",
        "checks": {"health": 1},
        "daily": {"money": -1},
        "categories": {"swimming_baths": 0.5},
    },
    "club_drama": {
        "name": "Drama society",
        "description": "Rehearsals, costumes and grudges",
        "checks": {"social": 1},
        "daily": {"money": -1},
        "categories": {"amateur_dramatics": 0.5},
    },
    "club_dance": {
        "name": "Dance class",
        "description": "Two left feet, weekly",
        "daily": {"money": -1, "happiness": 1},
    },
    "club_choir": {
        "name": "Village choir",
        "description": "Sing loud, blame the altos",
        "daily": {"money": -1, "social": 1},
    },
    "home_owner": {
        "name": "Homeowner",
        "description": "No rent, only a small mortgage and things that go wrong",
        "categories": {"house": 4.0},
    },
    "paying_board": {
        "name": "Paying board",
        "description": "Your parents smile at you again",
        "daily": {"money": -3},
    },
    "item_saucer": {
        "name": "Second-hand saucer",
        "description": "One careful owner, four careless ones. Gets you to Galactic Services and back",
        "daily": {"money": -2},
        "categories": {"alien_abduction": 0.5},
    },
    "child_alien": {
        "name": "Half-alien child",
        "description": "Homework in three dimensions",
        "checks": {"intelligence": 1},
    },
    "child_frog": {
        "name": "Half-frog child",
        "description": "Bathtime lasts all day",
        "checks": {"health": 1},
    },
    "child_vampire": {
        "name": "Half-vampire child",
        "description": "Sleeps all day, debates all night",
        "checks": {"social": 1},
    },
    "child_thimbledown": {
        "name": "Half-Thimbledown child",
        "description": "Very small, very brave, easy to lose in the sofa",
        "checks": {"happiness": 1},
    },
    "child_lintwold": {
        "name": "Half-Lintwold child",
        "description": "Born with a button for luck and a little fluff",
        "checks": {"happiness": 1},
    },
    "child_flumpania": {
        "name": "Half-Flumpanian child",
        "description": "Three words and soup, from the first day",
        "checks": {"social": 1},
    },
    # Grizelda's altar (events/altar/): her favourite, and her wrath.
    "goddess_favourite": {
        "name": "Grizelda's favourite",
        "description": "A petty goddess has decided you're one of the good ones",
        "checks": {"happiness": 1, "health": 1, "social": 1, "intelligence": 1},
    },
    "ball_and_chain": {
        "name": "Ball and chain",
        "description": "Grizelda's second warning, clamped round your ankle",
        "checks": {"fitness": -2, "health": -1},
        "daily": {"stress": 1},
        "categories": {"altar": 1.0},
    },
    "goddess_darkness": {
        "name": "Grizelda's darkness",
        "description": "Smashed her altar three times. The lights flicker wherever you go",
        "checks": {"happiness": -1, "health": -1, "social": -1, "intelligence": -1, "fitness": -1},
        "daily": {"stress": 1},
    },
    # Wanted (data/wanted.py): hunted by someone the character wronged,
    # until an ambush card clears it.
    "wanted_shopkeeper": {
        "name": "Wanted by the shopkeeper",
        "description": "Banned from the shop, and the shopkeeper knows where you live",
        "daily": {"stress": 1},
    },
    "wanted_bailiffs": {
        "name": "Wanted by the bailiffs",
        "description": "Clipboards at dawn. Every knock at the door could be them",
        "checks": {"social": -1},
        "daily": {"stress": 1},
    },
    "wanted_cult": {
        "name": "Wanted by the llama cult",
        "description": "Hooded figures hum outside the window at night",
        "checks": {"happiness": -1},
        "daily": {"stress": 1},
    },
    "wanted_librarians": {
        "name": "Wanted by the librarians",
        "description": "Soft shoes behind every bookshelf. They want the moss book back, and a very large sum for the fine",
        "checks": {"intelligence": -1},
        "daily": {"stress": 1},
    },
    "wanted_geese": {
        "name": "Wanted by the geese",
        "description": "Every pond, every park, every honk. They remember",
        "checks": {"health": -1},
        "daily": {"stress": 1},
    },
    "wanted_governor": {
        "name": "Wanted by Governor Thrupp",
        "description": "Tunnelled out of Little Bracing. She isn't angry, just Disappointed",
        "checks": {"happiness": -1},
        "daily": {"stress": 1},
    },
    # Won from a hunter (events/wanted/).
    "item_shopkeepers_stick": {
        "name": "The shopkeeper's big stick",
        "description": "Taken from the shopkeeper himself. Nobody argues with you in a queue now",
        "checks": {"social": 1, "health": 1},
    },
    "item_goose_crown": {
        "name": "Crown of the Goose King",
        "description": "The geese bow when you pass. Mostly",
        "checks": {"happiness": 1},
        "categories": {"pets_and_animals": 0.5},
    },
    # Won by finishing Uncle Desmond's board game (events/family_chaos/board_game.py).
    "item_nans_costume": {
        "name": "Nan's knitted costume",
        "description": "Warm, stretchy and fabulous, with your initial on the front. Children knit their own",
        "checks": {"social": 1},
        "categories": {"mutant_spider": 0.5},
    },
    "item_show_rosette": {
        "name": "Best in Show rosette",
        "description": "Pinned to the wall where everyone can see it. Duchess has never forgiven you",
        "checks": {"happiness": 1},
        "categories": {"pets_and_animals": 0.5},
    },
    "item_turbo_scooter": {
        "name": "Turbo mobility scooter",
        "description": "It still has opinions about where you should be going. You get there fast",
        "checks": {"fitness": 1},
        "categories": {"sports_and_competitions": 0.5, "travel_mishaps": 0.5},
    },
    "item_deaths_silver_token": {
        "name": "Death's silver token",
        "description": "A little silver token from a grateful Reaper. You do seem to be a bit luckier",
        "checks": {"health": 1},
    },
    "item_napping_trophy": {
        "name": "County Napping Open trophy",
        "description": "Awarded while you were still snoring. You sleep better with it on the shelf",
        "checks": {"happiness": 1},
    },
    "item_crown_of_uncle_desmond": {
        "name": "Crown of Uncle Desmond",
        "description": "A foil-and-cardboard crown from a game nobody else has finished. Relatives listen when you speak, and you know all 400 rules",
        "checks": {"intelligence": 1, "social": 1},
        "categories": {"family_chaos": 0.5},
    },
    # Keepsakes from a natural 20 or a great result in the daredevil, family, fitness and food cards.
    "item_leaf_blower_jetpack": {
        "name": "Leaf blower jetpack",
        "description": "Still warm, still illegal, and it still smells of cut grass. It makes you fitter and dares you to try things",
        "checks": {"fitness": 1},
        "categories": {"daredevils": 0.5},
    },
    # Kept on collection day (events/top_hats/collection.py).
    "item_top_hat": {
        "name": "A very tall top hat",
        "description": "Hums now and then. People make way for it",
        "checks": {"social": 1},
    },
    "item_frog_ring": {
        "name": "The pond's ring",
        "description": "A ring from the frogs, cold and slightly damp. People trust you a bit more with it on",
        "checks": {"social": 1},
    },
    "item_fridge_lifters_belt": {
        "name": "The fridge-lifter's belt",
        "description": "Strongest in Little Grumbling, and the belt says so. Sturdier all round",
        "checks": {"fitness": 1, "health": 1},
    },
    "item_golden_turnip": {
        "name": "The golden turnip",
        "description": "A carved turnip from Flumpania that never goes off. It sits on the mantelpiece and makes you smile",
        "checks": {"happiness": 1},
    },
    "item_uncle_rons_caravan": {
        "name": "Uncle Ron's caravan",
        "description": "Washed up by the sea and now yours. It costs a little to keep and makes every journey a holiday",
        "daily": {"money": -1, "happiness": 1},
        "categories": {"travel_mishaps": 0.5},
    },
    # Keepsakes from a natural 20 or a great result (one trait per card).
    "item_golden_idol": {
        "name": "The golden idol",
        "description": "Kept after a very polite chat with a boulder. It makes you feel lucky, and it keeps tempting you towards bad ideas",
        "checks": {"happiness": 1},
        "categories": {"chases": 0.5},
    },
    "item_signed_helmet": {
        "name": "Penelope's signed helmet",
        "description": "A space helmet signed 'thanks for the maths'. Sums come easier with it on",
        "checks": {"intelligence": 1},
    },
    "item_florian_apron": {
        "name": "Chef Florian's apron",
        "description": "Scorched, signed and slightly lobster-scented. Kitchen events come knocking, and you feel brave at the hob",
        "checks": {"happiness": 1},
        "categories": {"food_disasters": 0.5},
    },
    "item_alien_loyalty_card": {
        "name": "Abduction loyalty card",
        "description": "Nine more abductions and the tenth is free. The aliens now know exactly where to find you",
        "checks": {"social": 1},
        "categories": {"alien_abduction": 0.5},
    },
    "item_ever_glowing_teapot": {
        "name": "The Ever-Glowing Teapot",
        "description": "Always warm, always a cup in it. Visitors from far away can smell it",
        "checks": {"social": 1},
        "daily": {"stress": -1},
        "categories": {"alien_abduction": 0.5},
    },
    # Glorp's farewell gift (a natural 20 on "Keep out of Glorp's way" in
    # alien_exchange_student). Cold-weather cards have an extra option for it.
    "forever_warm_pebble": {
        "name": "The forever-warm pebble",
        "description": "A gift from Glorp. It stays warm whatever the weather, and cold-weather events have an extra option for it",
        "checks": {"health": 1},
    },
    # The mischievous demon (data/demon.py): Pib, while he's living there.
    "demon_haunting": {
        "name": "Haunted by Pib",
        "description": "A minor demon of mild inconvenience lives here now. A prank a night, winnings doubled, losses up by a quarter, chaos offered",
        "categories": {"demon": 2.0},
    },
    # Stolen from the witch (data/witch.py).
    "witch_powers": {
        "name": "Witch's powers",
        "description": "Stolen fair and square. Any problem can be turned into a frog, if the spell doesn't bounce",
    },
    # The Phoenix Amulet (data/phoenix_amulet.py), and how it can leave you after it's used.
    "item_phoenix_amulet": {
        "name": "The Phoenix Amulet",
        "description": "Cheats death once. Bursts into flame when it does. Nobody rises from the ashes quite the same",
    },
    "phoenix_glow": {
        "name": "Faint glow",
        "description": "Rose from the ashes still glowing like embers. Handy in a power cut, awkward on a date",
        "checks": {"intelligence": 1, "social": -1},
    },
    "phoenix_whispers": {
        "name": "A voice from the other side",
        "description": "Someone on the other side keeps giving advice. Some of it is good",
        "checks": {"intelligence": 2, "happiness": -1},
        "daily": {"stress": 1},
    },
    # The Sad Moon's Second Thought (SECOND_THOUGHT_FLAG in constants.py): a
    # natural 20 on "Wait for the owner" in alien_lost_property_glove.
    "item_sad_moons_second_thought": {
        "name": "Sad Moon's Second Thought",
        "description": "A shimmering gift. Rerolls a natural 1, three times, then fades",
    },
    # The Flask of Hindsight and the Never-Quite-Dark Star (FLASK_FLAG and STAR_FLAG in
    # constants.py): a natural 20 on "Send them home" (time_older_self_visit)
    # and on "Unmatch politely" (alien_dating_match).
    "item_flask_of_hindsight": {
        "name": "The Flask of Hindsight",
        "description": "They know what nearly got you. No freak mishaps and no new injuries",
    },
    "item_never_quite_dark_star": {
        "name": "The Never-Quite-Dark Star",
        "description": "A real one, outside the window. Happiness never sinks too low and gloom builds half as fast",
    },
    # Cupid's Charm (CUPIDS_CHARM_FLAG in constants.py): rare, never in the shop.
    "item_cupids_charm": {
        "name": "Cupid's Charm",
        "description": "A tiny, slightly chewed golden arrow. Every romance, affair and date goes your way: you always roll a natural 20",
    },
    "signed_rockstar": {
        "name": "Signed rock star",
        "description": "A record label pays you a wage. Flirting goes your way: +1 on romance, dating and affair events",
    },
    # The henchperson (data/henchperson.py): hired help who takes the fall.
    "has_henchperson": {
        "name": "Henchperson",
        "description": "Takes the fall when things go wrong, until their loyalty runs out. Needs paying",
        "daily": {"money": -2},
        "categories": {"henchperson": 1.0},
    },
    # The town mystery (data/mystery.py), solved.
    "mystery_solved": {
        "name": "Cracked the case",
        "description": "Solved what puzzled the police. Better at thinking things through",
        "checks": {"intelligence": 1},
    },
    # The town's longer stories (data/town_stories.py).
    "treasure_hunter": {
        "name": "Treasure hunter",
        "description": "Has part of a map. The other parts turn up more often",
        "categories": {"treasure_map": 25.0},
    },
    # Faction memberships (data/memberships.py): one a life at most.
    "member_council": {
        "name": "On the Council staff",
        "description": "Knows where the forms go: +1 on intelligence rolls, +1 money and +1 stress a day",
        "checks": {"intelligence": 1},
        "daily": {"money": 1, "stress": 1},
        "categories": {"bureaucracy": 1.5, "council_mole": 6.0},
    },
    "member_neighbours": {
        "name": "Chief of the Street",
        "description": "The street does as it's told: +1 on social rolls, +1 social and +1 stress a day",
        "checks": {"social": 1},
        "daily": {"social": 1, "stress": 1},
        "categories": {"neighbours": 1.5, "hedge_war": 6.0},
    },
    "member_vampires": {
        "name": "Of the Household",
        "description": "Under vampire protection: -1 stress and -1 social a day",
        "daily": {"stress": -1, "social": -1},
        "categories": {"vampire": 2.0, "vampire_household": 6.0},
    },
    "member_frogs": {
        "name": "Ambassador to the Pond",
        "description": "Speaks fluent croak: +1 happiness and -1 money a day",
        "daily": {"happiness": 1, "money": -1},
        "categories": {"frog": 2.0, "pond_party": 6.0},
    },
    "member_cult": {
        "name": "Of the Flock",
        "description": "Humbler by the day: -1 stress and -1 money a day",
        "daily": {"stress": -1, "money": -1},
        "categories": {"llama_cult": 2.0, "humble_ascent": 6.0},
    },
    "society_member": {
        "name": "Of the Left Spoon",
        "description": "Has excellent manners, and won't say where they learned them",
        "checks": {"social": 1},
    },
    # Spreading disasters (data/disasters.py): while one is happening its
    # own cards (events/disasters/) are much likelier; and how they end.
    "disaster_fire": {
        "name": "House on fire",
        "description": "It's spreading. Somebody should do something",
        "categories": {"disasters": 3.0},
    },
    "disaster_flood": {
        "name": "Flooded",
        "description": "The water's rising. Somebody should do something",
        "categories": {"disasters": 3.0},
    },
    "disaster_snails": {
        "name": "Snail infestation",
        "description": "More every morning. Somebody should do something",
        "categories": {"disasters": 3.0},
    },
    "disaster_rumour": {
        "name": "A rumour going round",
        "description": "Everyone's whispering. Somebody should do something",
        "categories": {"disasters": 3.0},
    },
    "disaster_car": {
        "name": "Car trouble",
        "description": "It's getting worse. The garage is in /activity",
        "categories": {"car": 3.0},
    },
    "disaster_damp": {
        "name": "A damp patch",
        "description": "It's growing. A builder is in /activity",
        "categories": {"house": 3.0},
    },
    "disaster_roof": {
        "name": "A leaking roof",
        "description": "It's getting worse. A builder is in /activity",
        "categories": {"house": 3.0},
    },
    "ruled_by_snails": {
        "name": "Ruled by snails",
        "description": "The snails won. They let you stay",
        "checks": {"social": -1},
        "daily": {"happiness": -1},
    },
    "infamous": {
        "name": "Infamous",
        "description": "Everyone has heard something about you. Nobody knows what",
        "checks": {"social": -1},
        "categories": {"internet_fame": 0.5},
    },
    # The four doors (events/paths/): one path a life at most.
    "path_committee": {
        "name": "On the committee",
        "description": "Knows how things are done: +1 on intelligence rolls",
        "checks": {"intelligence": 1},
        "categories": {"bureaucracy": 1.5},
    },
    "path_crime": {
        "name": "In with the van crowd",
        "description": "Things fall their way: +2 money a day",
        "daily": {"money": 2},
        "categories": {"chases": 2},
    },
    "path_llama": {
        "name": "A llama path",
        "description": "Never short of company: +1 social a day",
        "daily": {"social": 1},
        "categories": {"llama_cult": 1.5},
    },
    "path_stage": {
        "name": "On the stage",
        "description": "Used to being looked at: +1 on social rolls",
        "checks": {"social": 1},
        "categories": {"amateur_dramatics": 2},
    },
}
