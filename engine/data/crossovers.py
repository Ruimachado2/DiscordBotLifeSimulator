"""
Crossovers: what happens when two of the game's systems meet. A
precognitive character sees their rival coming, a werewolf frightens
the pets, a depressed character's dog won't leave their side. Each one
is active while its "when" conditions hold (the same conditions cards
use, engine/options.py), and then:

    bonus       added to rolls on the options it is about: options in
                "categories", on cards "featuring" a cast member, or
                that "checks" one of these stats (none of the three:
                every option). Shown with its name, like a trait.
    weights     makes some categories likelier (or rarer) to be drawn

    "id": {
        "name": "🔮 Saw {rival} coming",  # the reason shown on the roll
        "when": {"flags": ["mut_precognition"], "cast": {"rival": "met"}},
        "featuring": "rival",
        "bonus": 2,
        "weights": {"neighbours": 2},
    }

Reactions: when something big changes (a new mutation, depression, a
new form...), someone around the character may react the next day: a
card with "reaction": "<trigger>" in events/reactions/, whose
conditions say who reacts. engine/crossovers.py books it.

Not every meeting needs a number: many are an option or a "text_variants"
entry on a card, with conditions for both halves (Gerald helping a
miniature character, a mutant swimming through a flood). This table is
only for rolls and draw weights.
"""

from ..types import Crossover

CROSSOVERS: dict[str, Crossover] = {
    # Mutations meet the cast, the partner and the forms.
    "precog_rival": {
        "name": "🔮 Saw {rival}'s next move coming",
        "when": {"flags": ["mut_precognition"], "cast": {"rival": "met"}},
        "featuring": "rival",
        "bonus": 2,
    },
    "precog_crisis": {
        "name": "🔮 Had a feeling this would happen",
        "when": {"flags": ["mut_precognition"]},
        "categories": ["crisis", "travel_mishaps"],
        "bonus": 1,
    },
    "telepathy_affair": {
        "name": "🧠 Hears {partner} coming up the stairs",
        "when": {"flags": ["mut_telepathy"], "lovers": {"min": 1}},
        "categories": ["affairs"],
        "bonus": 2,
    },
    "telepathy_partner": {
        "name": "🧠 Knows what {partner} is really thinking",
        "when": {"flags": ["mut_telepathy"], "partner": ["dating", "married"]},
        "categories": ["relationships", "dating_disasters"],
        "bonus": 1,
    },
    "back_eye_rival": {
        "name": "👁️ The eye in the back of your head is on {rival}",
        "when": {"flags": ["mut_back_eye"], "cast": {"rival": "met"}},
        "featuring": "rival",
        "bonus": 1,
    },
    "mutant_neighbour": {
        "name": "👀 {neighbour} keeps staring at your mutations",
        "when": {"mutations": {"min": 1}, "cast": {"neighbour": "met"}},
        "featuring": "neighbour",
        "bonus": -1,
        "weights": {"neighbours": 1.5},
    },
    "mutant_internet": {
        "name": "📸 Mutants go viral",
        "when": {"mutations": {"min": 2}},
        "categories": ["internet_fame"],
        "bonus": 2,
        "weights": {"internet_fame": 2},
    },
    "vampire_photosynthesis": {
        "name": "🧛🌿 A vampire who needs sunshine",
        "when": {"form": "vampire", "flags": ["mut_photosynthesis"]},
        "checks": ["health"],
        "bonus": -2,
    },
    "werewolf_quills": {
        "name": "🐺🦔 A werewolf covered in quills",
        "when": {"form": "werewolf", "flags": ["mut_quills"]},
        "categories": ["werewolf"],
        "bonus": 2,
    },
    "glowing_vampire": {
        "name": "🧛✨ Hard to hunt a vampire who glows",
        "when": {"form": "vampire", "flags": ["mut_glowing"]},
        "categories": ["vampire"],
        "bonus": -2,
    },
    "gills_abroad": {
        "name": "🐟 Can always swim home",
        "when": {"flags": ["mut_gills"], "place": "flumpania"},
        "categories": ["flumpania"],
        "bonus": 1,
    },
    # Forms meet the partner and the pets.
    "werewolf_pets": {
        "name": "🐺 Animals can smell the wolf",
        "when": {"form": "werewolf"},
        "categories": ["pets_and_animals"],
        "bonus": -2,
    },
    "zombie_romance": {
        "name": "🧟 Bits keep falling off on dates",
        "when": {"form": "zombie"},
        "categories": ["relationships", "dating_disasters", "affairs"],
        "bonus": -2,
    },
    "ghost_haunts": {
        "name": "👻 This is what you're for",
        "when": {"form": "ghost"},
        "categories": ["supernatural", "haunted_manor"],
        "bonus": 2,
        "weights": {"supernatural": 1.5, "ghost": 8},
    },
    "ghost_romance": {
        "name": "👻 Keeps falling through the sofa",
        "when": {"form": "ghost"},
        "categories": ["relationships", "dating_disasters", "affairs"],
        "bonus": -1,
    },
    "robot_appliances": {
        "name": "🤖 Talking to family",
        "when": {"form": "robot"},
        "categories": ["sentient_toaster", "gadgets", "robot", "appliance_march"],
        "bonus": 1,
        "weights": {"gadgets": 1.5, "robot": 8},
    },
    "robot_water": {
        "name": "🤖 Not waterproof",
        "when": {"form": "robot"},
        "categories": ["swimming_baths", "seaside", "weather"],
        "bonus": -2,
    },
    "gnome_neighbour": {
        "name": "🍄 {neighbour} approves of a tidy lawn",
        "when": {"form": "gnome", "cast": {"neighbour": "met"}},
        "featuring": "neighbour",
        "bonus": 2,
    },
    "vampire_romance": {
        "name": "🧛 Dark and mysterious, and up all night",
        "when": {"form": "vampire", "partner": ["dating", "married"]},
        "categories": ["relationships", "affairs"],
        "bonus": 1,
        "weights": {"affairs": 1.5},
    },
    # The stolen powers (data/witch.py) meet the rest of the cast.
    "feared_witch": {
        "name": "🐸 {rival} has heard about the frogs",
        "when": {"flags": ["witch_powers"], "cast": {"rival": "met"}},
        "featuring": "rival",
        "bonus": 2,
    },
    "frog_friends": {
        "name": "🐸 The pond has your back",
        "when": {"form": "frog", "rep": {"frogs": {"min": 4}}},
        "categories": ["frog"],
        "bonus": 2,
    },
    # Feeling low meets the people (and pets) around the character.
    "depressed_pet": {
        "name": "🐾 {pet} won't leave your side",
        "when": {"flags": ["depressed"], "pets": {"min": 1}},
        "categories": ["depression"],
        "bonus": 2,
    },
    "depressed_partner": {
        "name": "❤️ {partner} is in your corner",
        "when": {"flags": ["depressed"], "partner": ["dating", "married"]},
        "categories": ["depression"],
        "bonus": 1,
        "weights": {"relationships": 1.5},
    },
    "depressed_mentor": {
        "name": "🧙 {mentor} checks in on you",
        "when": {"flags": ["depressed"], "cast": {"mentor": {"min": 2}}},
        "categories": ["depression"],
        "bonus": 1,
    },
    "mad_mentor": {
        "name": "🧙 {mentor} talks you down",
        "when": {"flags": ["gone_mad"], "cast": {"mentor": {"min": 0}}},
        "categories": ["strange_moods"],
        "bonus": 2,
    },
    "mad_rival": {
        "name": "😈 {rival} smells weakness",
        "when": {"flags": ["gone_mad"], "cast": {"rival": "met"}},
        "featuring": "rival",
        "bonus": -2,
        "weights": {"cast": 1.5},
    },
    # Signed to a label (events/adolescence/garage_band.py): love comes easier.
    "rockstar_flirting": {
        "name": "🎸 Signed rock star",
        "when": {"flags": ["signed_rockstar"]},
        "categories": ["affairs", "relationships", "dating_disasters"],
        "bonus": 1,
    },
    # Away from home.
    "abroad_affair": {
        "name": "✈️ What happens in Flumpania...",
        "when": {"place": "flumpania", "partner": ["dating", "married"]},
        "categories": ["affairs"],
        "bonus": 1,
    },
    # At the Goose King's Court, how the geese feel is what counts.
    "goose_court_guest": {
        "name": "🪿 An honoured guest of the geese",
        "when": {"place": "goose_court", "rep": {"geese": {"min": 4}}},
        "categories": ["goose_court"],
        "bonus": 2,
    },
    "goose_court_defendant": {
        "name": "🪿 The geese haven't forgotten",
        "when": {"place": "goose_court", "rep": {"geese": {"max": -4}}},
        "categories": ["goose_court"],
        "bonus": -2,
    },
    # Paper runs in the family: the officially deceased know their way around.
    "deceased_downstairs": {
        "name": "💀 Has been filed before",
        "when": {"place": "sub_basement", "experiences": ["declared_dead"]},
        "categories": ["sub_basement"],
        "bonus": 1,
    },
}

# The chance that a big change today brings a reaction card tomorrow.
REACTION_CHANCE = 0.6

# The big changes people react to, in the order they're looked at (the
# first with a card that fits wins): see crossovers.reaction_triggers().
REACTION_TRIGGERS = (
    "mutation",  # a new mutation
    "form",  # turned into something else (or back)
    "gone_mad",  # a strange mood went wrong
    "depressed",  # depression set in
    "meltdown",  # today was a stress meltdown
    "lost_job",  # the wage stopped
    "lover",  # another partner on the side
    "home",  # back home from another place (data/places.py)
)
