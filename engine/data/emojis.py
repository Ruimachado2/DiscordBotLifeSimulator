"""
Every emoji the code prints, in one place. Change one here and it
changes everywhere it is used.

Names say what an emoji *means*, not what it looks like, so two meanings
that share an emoji today (high stakes and being on a roll are both 🔥)
have their own names and can be told apart by changing one line.

Use them as `EMOJI.ROLL` (engine code imports `from .data.emojis import
EMOJI`, the rest `from engine import EMOJI`). Never type an emoji straight
into the code: a test (tests/test_emojis.py) fails if one appears outside
engine/data/.

Emojis that belong to one thing in a data table (a mood, a form, a
faction, a cast member, an omen...) stay in that thing's entry in its own
table: that entry is already the one place to change it. Wants and fears
are the exception: their emojis are named here (WANT_..., FEAR_...) and
data/wishes.py uses those names.
"""

from typing import Final


class EMOJI:
    """The emoji for each meaning, read as `EMOJI.NAME`."""

    # --- The poll: the event and its options ---
    EVENT: Final = "📖"  # the event card's title
    VOTING_CLOSES: Final = "⏰"
    ROLL: Final = "🎲"  # an option decided by a dice roll, and its chance
    VETO: Final = "🎟️"  # the option that spends a token to skip the event
    COST: Final = "💸"
    DEADLY: Final = "☠️"
    MELTDOWN: Final = "🌋"
    STRESS_WARNING: Final = "⚠️"
    AMBUSH: Final = "🚨"
    WISHES: Final = "💭"  # wants and fears
    FULL_MOON: Final = "🌕"  # no vote: fate decides
    POSSESSION: Final = "👻"
    HIGH_STAKES: Final = "🔥"

    # --- The results ---
    RESULTS: Final = "🎲"
    FATE: Final = "🎲"  # "Let fate decide"
    LUCKY: Final = "🍀"  # the lucky-token button and reroll
    MODIFIERS: Final = "🎯"
    EFFECTS: Final = "📊"
    STANDING: Final = "🤝"
    STANDING_AFTER_MENU: Final = "🏛️"  # the same idea as STANDING, shown after a shop or activity
    STANDING_UP: Final = "📈"
    STANDING_DOWN: Final = "📉"
    TRAIT: Final = "✨"
    LIFE_CHANGES: Final = "🌱"
    MOOD_COMBO: Final = "💥"  # two moods fused into a third
    VOTING_RESULTS: Final = "🗳️"
    BLAMED: Final = "☠️"  # who voted for a deadly death
    CURSE_BACKFIRE: Final = "🔁"
    ACHIEVEMENT: Final = "🏆"
    PREDICTION: Final = "🔮"

    # --- End of the day ---
    END_OF_DAY: Final = "🌙"
    DAILY_LIFE: Final = "🧾"
    SPELLS: Final = "🔮"
    BIRTHDAY: Final = "🎂"
    STATUS_UPDATE: Final = "📈"  # "Character status" after a day or a menu

    # --- The character sheet ---
    CHARACTER_STATUS: Final = "📊"  # the /status title
    HAPPINESS: Final = "😊"
    HEALTH: Final = "❤️"
    FITNESS: Final = "💪"
    INTELLIGENCE: Final = "🧠"
    SOCIAL: Final = "👥"
    MONEY: Final = "💰"
    STRESS: Final = "😰"
    PERSONALITY: Final = "🧬"
    MUTATION: Final = "🧬"
    HOME: Final = "🏠"
    JOB: Final = "💼"
    RENT: Final = "🧾"
    FAMILY: Final = "👪"
    PARTNER: Final = "💞"
    EXPERIENCE: Final = "📖"  # life experiences (learned to drive...)
    WANTED: Final = "🚨"

    # --- Community tokens ---
    COMMUNITY_TOKEN: Final = "🎟️"

    # --- Personal tokens (/token) ---
    PERSONAL_TOKEN: Final = "🪙"
    FAVOUR: Final = "💗"
    LOUD_VOICE: Final = "📣"
    SPONSOR: Final = "💰"
    NAME_PICKED: Final = "🍼"
    EXORCISE: Final = "🕯️"
    DONATE: Final = "🎁"
    REVENGE: Final = "😈"

    # --- Systems ---
    ON_A_ROLL: Final = "🔥"
    SLUMP: Final = "🌧️"
    GLOOM: Final = "🌧️"
    DEPRESSED: Final = "🌫️"
    DEPRESSION_LIFTS: Final = "🌤️"
    HENCHPERSON: Final = "🫡"
    ANKH: Final = "☥"

    # --- Shop and activities (/shop, /activity) ---
    SHOP: Final = "🛒"
    BOUGHT: Final = "🛍️"
    ACTIVITY: Final = "🏃"
    MENU_LEAVE: Final = "🚪"  # the "do nothing" choice
    ALWAYS_COSTS: Final = "⚠️"

    # --- Lives and deaths ---
    GRAVE: Final = "🪦"
    DEATH_NEW: Final = "🆕"  # a cause of death not seen before
    DEATH_SEEN: Final = "💀"  # a cause of death already in the collection
    LIFE_SCORE: Final = "🏆"
    INHERITANCE: Final = "🎁"
    VOTER_AWARDS: Final = "🏅"
    NEW_LIFE: Final = "👶"
    HALL_OF_LIVES: Final = "🏛️"
    LIFE_STORY: Final = "📖"

    # --- Voters (/voters) ---
    VOTERS: Final = "🗳️"
    VOTER_LUCKY: Final = "🍀"  # their lucky days
    VOTER_JINXED: Final = "💀"  # their jinxed days

    # --- The weekly recap ---
    RECAP: Final = "📅"
    RECAP_STATS: Final = "📈"
    BEST_MOMENT: Final = "🌟"
    WORST_MOMENT: Final = "💥"
    MEDALS: Final = ("🥇", "🥈", "🥉")

    # --- Admin commands and the gallery ---
    ERROR: Final = "⚠️"
    PACE: Final = "⏱️"
    PORTRAIT: Final = "🖼️"
    MEET: Final = "✨"  # an admin's look at a character and their picture

    # --- The playtester only ---
    TESTER_COMMAND: Final = "🛠️"
    BALANCE_WARNING: Final = "⚠"  # no colour variant: old Windows consoles show it

    # --- Wants and fears ---
    WANT_PET: Final = "🐶"
    WANT_LOVE: Final = "💘"
    WANT_MARRIAGE: Final = "💍"
    WANT_BABY: Final = "👶"
    WANT_FAME: Final = "📱"
    WANT_TROPHY: Final = "🏆"
    WANT_FORTUNE: Final = "💰"
    WANT_ADVENTURE: Final = "🗺️"
    WANT_JOB: Final = "💼"
    WANT_OWN_PLACE: Final = "🏠"
    WANT_GENIUS: Final = "💡"
    WANT_CELEBRITY: Final = "🌟"
    WANT_GOOD_NIGHT_OUT: Final = "🍷"
    WANT_WEIRD: Final = "🛸"

    FEAR_ANIMALS: Final = "🪿"
    FEAR_GHOSTS: Final = "👻"
    FEAR_EMBARRASSMENT: Final = "😳"
    FEAR_FLYING: Final = "🛫"
    FEAR_ALIENS: Final = "👽"
    FEAR_BOSS: Final = "👔"
    FEAR_NEIGHBOURS: Final = "🏘️"
    FEAR_FOOD: Final = "🌶️"
    FEAR_POVERTY: Final = "💸"
    FEAR_HEARTBREAK: Final = "💔"
    FEAR_HOSPITALS: Final = "🏥"
    FEAR_FAMILY: Final = "👪"
