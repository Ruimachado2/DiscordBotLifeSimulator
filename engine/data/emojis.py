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
table: that entry is already the one place to change it.

To see every emoji in the game at once, here and in the tables, with the
repeats, read docs/emoji_list.md (written by python -m playtester.emoji_list).
"""

from typing import Final

# The characters counted as emojis, for a regex [...] class. Used by
# tests/test_emojis.py (no emojis typed into the code) and
# playtester/emoji_list.py (the list of every emoji in the game).
EMOJI_CHARACTERS: Final = "\U0001f000-\U0001faff☀-➿⬀-⯿⌀-⏿⤴⤵〰〽"
# What can follow an emoji and belongs to it: a skin tone, or the "show
# as emoji" mark (❄ becomes ❄️).
EMOJI_MARKS: Final = "\U0001f3fb-\U0001f3ff\ufe0f"


class EMOJI:
    """The emoji for each meaning, read as `EMOJI.NAME`."""

    # --- The poll: the event and its options ---
    EVENT: Final = "📖"  # the event card's title
    VOTING_CLOSES: Final = "⏰"
    ROLL: Final = "🎲"  # an option decided by a dice roll, and its chance
    VETO: Final = "🎟️"  # the option that spends a token to skip the event
    COST: Final = "💸"
    TOWN_NEWS: Final = "🏘️"  # the townsfolk getting on with it
    THOUGHT: Final = "🤔"  # something on their mind
    VOICE: Final = "💭"  # a voice in their head
    SHUT_DOOR: Final = "🔒"  # an option the character can't pick yet
    DEADLY: Final = "☠️"
    MELTDOWN: Final = "🌋"
    STRESS_WARNING: Final = "⚠️"
    AMBUSH: Final = "🚨"
    WISHES: Final = "💭"  # wants and fears
    BECAUSE: Final = "🧵"  # the earlier choice this event follows from
    CONDUCT: Final = "👀"  # what people think of them
    CLOSE_SHAVE: Final = "🕯️"  # a near miss that will come back
    REASONS: Final = "⚖️"  # what sways a roll
    OPENED: Final = "🔓"  # an option only there because of the past
    STICKS: Final = "📌"  # an option that counts whatever the roll
    MATTERS_LATER: Final = "🐘"  # an option (or a result) that may come back
    CASE_FILE: Final = "🔍"  # the town mystery: its clues and suspects
    ODD_MOMENT: Final = "👁️"  # somebody in town isn't quite themselves
    MAP: Final = "🗺️"
    TUT: Final = "🥄"  # the Order of the Left Spoon disapproves
    WAGER: Final = "🤞"
    AMBITION: Final = "🌠"  # the life's goal
    AMBITION_FULFILLED: Final = "🎆"
    STEP_DONE: Final = "✅"
    STEP_LEFT: Final = "▫️"
    FULL_MOON: Final = "🌕"  # no vote: fate decides
    POSSESSION: Final = "👻"
    HIGH_STAKES: Final = "🔥"

    # --- The results ---
    RESULTS: Final = "🎲"
    FATE: Final = "🎲"  # "Let fate decide"
    LUCKY: Final = "🍀"  # the lucky-token button and reroll
    MODIFIERS: Final = "🎯"
    DECIDED_BY: Final = "⚖️"  # the modifier that made the difference
    REMEMBERED: Final = "🐘"  # this result will matter later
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
    ACADEMICS: Final = "🎓"
    JOB_PERFORMANCE: Final = "💼"
    SOCIAL: Final = "👥"
    MONEY: Final = "💰"
    STRESS: Final = "😰"
    PERSONALITY: Final = "🧬"
    MARK: Final = "⚓"  # a lasting mark on where a stat settles
    MUTATION: Final = "🧬"
    HOME: Final = "🏠"
    JOB: Final = "💼"
    RENT: Final = "🧾"
    FAMILY: Final = "👪"
    PARTNER: Final = "💞"
    EXPERIENCE: Final = "📖"  # life experiences (learned to drive...)
    WANTED: Final = "🚨"
    POSTED_HOME: Final = "📦"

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
    PHOENIX_AMULET: Final = "🐦‍🔥"
    SECOND_THOUGHT: Final = "🌙"  # the Sad Moon's reroll of a natural 1

    # --- Shop and activities (/shop, /activity) ---
    SHOP: Final = "🛒"
    HOME_MENU: Final = "🏡"
    PLACE_NEWS: Final = "🧳"
    MONEY_NEWS: Final = "📈"
    BOUGHT: Final = "🛍️"
    ACTIVITY: Final = "🏃"
    MENU_LEAVE: Final = "🚪"  # the "do nothing" choice
    ALWAYS_COSTS: Final = "⚠️"

    # --- Lives and deaths ---
    GRAVE: Final = "🪦"
    DEATH_NEW: Final = "🆕"  # a cause of death not seen before
    DEATH_SEEN: Final = "💀"  # a cause of death already in the collection
    TURNING_POINTS: Final = "🧭"  # the choices that shaped a life
    LED_TO: Final = "➜"  # between a choice and what came of it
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
