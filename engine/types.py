"""
The shapes of the dictionaries the engine passes around: event cards
and their options, the character, what a roll or a day produces, and
the tables in data/.

They stay plain dictionaries (cards are written as dict literals and the
character comes straight from the database), so these types change
nothing when the game runs. They are there so your editor and mypy know
which keys exist: hover over `event` to see it is an Event, or jump from
`event.get("no_tokens")` to the field below.

The full card format, with examples and the rules for writing cards, is
in events/__init__.py. A new card field goes in both places: the card
checker (cards.py) refuses fields that aren't listed here.
"""

from collections.abc import Callable
from datetime import date
from typing import Any, Literal, NamedTuple, NotRequired, TypedDict

__all__ = [
    "CastRole",
    "Changes",
    "Character",
    "Conditions",
    "CrazyDay",
    "Crossover",
    "DateRule",
    "DayReport",
    "EarnedOmen",
    "Effects",
    "Event",
    "Experience",
    "Faction",
    "Followup",
    "Form",
    "Legacy",
    "LifeRecord",
    "MenuInfo",
    "MenuReport",
    "Modifier",
    "Moodlet",
    "Mutation",
    "MysteryCase",
    "Omen",
    "Option",
    "PersonalityScale",
    "Possession",
    "Recap",
    "RollResult",
    "Row",
    "Scores",
    "Season",
    "Sets",
    "Spell",
    "Stage",
    "StatChecks",
    "Suspect",
    "TokenAction",
    "Trait",
    "Trigger",
    "Upkeep",
    "UserVotes",
    "VoteCounts",
    "Wager",
    "Wish",
    "WishChange",
    "WishEnding",
    "WishKind",
    "WishKindRules",
    "WishOutcome",
]


# -----------------------------------
# SMALL SHAPES
# -----------------------------------

Trigger = dict[str, Any]
"""What a card follows on from: {"event": "id", "option": "key", "outcome": "win", "in_days": 1}."""

Conditions = dict[str, Any]
"""What the character needs: {"money": {"min": 10}}, {"flags": ["-famous"]}..."""

Effects = dict[str, str | int]
"""Stat changes as written on cards: sizes ("+M"), exact numbers (5) or set values ("=0")."""

Sets = dict[str, Any]
"""Fields changed by an outcome: {"income": 10}, {"flags": ["famous"]}..."""

Changes = dict[str, int]
"""Stat changes as plain numbers, once the sizes are worked out: {"money": -15}."""

Modifier = tuple[str, int]
"""Something added to the D20, as (reason, amount): ("Poor health", -2)."""

VoteCounts = dict[int, int]
"""How many votes each option got: {option_index: vote_count}."""

Leanings = dict[str, float]
"""How far a choice or a day leans each personality scale: {scale: points}."""

UserVotes = dict[int, int]
"""Who voted for what: {user_id: option_index}."""

StatChecks = dict[str, Literal[1, -1]]
"""The stats an option's roll depends on, and which way: 1 if a high
stat helps, -1 if a low one does: {"intelligence": 1, "stress": -1}."""

CheckBonuses = dict[str, int]
"""Roll bonuses on options that check these stats: {"health": 2} is +2
on any option whose StatChecks include health (forms, traits)."""

Upkeep = tuple[str, Changes]
"""One line of the daily upkeep, as (reason, changes): ("Wages", {"money": 10})."""

Scores = dict[str, int]
"""Personality scores, {scale: score}, from -2 to 2."""

Row = dict[str, Any]
"""A database row (history, lives, voter stats...), as a dict."""

DateRule = tuple[int | None, int | None, int | None]
"""(month, day, weekday) a special date matches; None matches any (Monday is 0)."""


# -----------------------------------
# EVENT CARDS
# -----------------------------------


class Followup(TypedDict):
    """An event that happens some days later."""

    event: str
    """The follow-up event's id."""
    in_days: int


class TextVariant(TypedDict):
    """Other outcome texts for a character who meets the conditions."""

    conditions: Conditions
    critical_failure: NotRequired[str]
    failure: NotRequired[str]
    mild_failure: NotRequired[str]
    mild_success: NotRequired[str]
    success: NotRequired[str]
    critical_success: NotRequired[str]


class ConductRule(TypedDict):
    """One kind of conduct (data/conduct.py)."""

    scale: str
    step: int
    """1 or -1: which way along the scale."""
    word: str
    opposite: str


class Option(TypedDict):
    """One choice on an event card, or a special poll option (fate, veto, leave)."""

    save_for: NotRequired[int]  # a "save for it" menu button: the price
    label: str
    description: str
    effects: Effects
    """Stat changes: costs always happen, rewards depend on the roll."""
    key: NotRequired[str]
    """A short name for this option that later cards use to ask what was
    picked (letters, digits and underscores). Left out, it's made from the
    label when the card loads (events/__init__.py)."""

    # The six outcome texts. Every card option has all six (cards.py checks);
    # the special options below only have success and failure.
    critical_failure: NotRequired[str]
    failure: NotRequired[str]
    mild_failure: NotRequired[str]
    mild_success: NotRequired[str]
    success: NotRequired[str]
    critical_success: NotRequired[str]
    text_variants: NotRequired[list[TextVariant]]
    """Outcome texts that replace those above when their conditions fit."""

    checks: NotRequired[StatChecks]
    """Stats that help (1) or hurt (-1) the roll: {"intelligence": 1}."""
    difficulty: NotRequired[str]
    """"easy", "normal" (the default) or "hard"."""
    failure_effects: NotRequired[Effects]
    """What a failure does instead of losing the rewards."""
    critical_success_effects: NotRequired[Effects]
    """Extra effects on a natural 20 only."""
    critical_failure_effects: NotRequired[Effects]
    """Extra effects on a natural 1 only."""
    money_lost: NotRequired[dict[str, str | int]]
    """A bill or breakage: money taken on the results named ("failure": "-S")."""
    money_gained: NotRequired[dict[str, str | int]]
    """A tip, prize or sale: money paid on the results named ("success": "+S")."""
    performance_lost: NotRequired[dict[str, str]]
    """Trouble at work: job performance lost on the results named, if they have a job."""
    standing: NotRequired[dict[str, dict[str, str]]]
    """Faction standing changed on the results named: {"failure": {"neighbours": "-1"}}."""
    conduct: NotRequired[Literal["honest", "shifty", "kind", "selfish"]]
    """What picking this says about the character (conduct.py), whatever the roll."""
    choice_sets: NotRequired[Sets]
    """Fields changed whatever the roll: what picking this says or does by itself."""
    sets: NotRequired[Sets]
    """Fields changed on a success."""
    failure_sets: NotRequired[Sets]
    """Fields changed on a failure."""
    critical_success_sets: NotRequired[Sets]
    """Extra fields changed on a natural 20 only (on top of "sets")."""
    mild_success_sets: NotRequired[Sets]
    """Extra fields changed on a mild success only (on top of "sets")."""
    high_failure_sets: NotRequired[Sets]
    """Extra fields changed on a plain failure only (on top of "failure_sets")."""
    critical_failure_sets: NotRequired[Sets]
    """Extra fields changed on a natural 1 only (on top of "failure_sets")."""
    followup: NotRequired[Followup]
    """An event some days after a success."""
    failure_followup: NotRequired[Followup]
    """An event some days after a failure."""
    deadly: NotRequired[str]
    """Epitaph text: on a natural 1 the character dies of this."""
    conditions: NotRequired[Conditions]
    """The option is only offered when the character meets these."""
    answer: NotRequired[str]
    """What this option claims about its story (data/town_stories.py). It works if it's true."""

    # Added when the card loads (events/__init__.py).
    category: NotRequired[str]
    """The card's folder, e.g. "work"."""
    event_id: NotRequired[str]
    """The id of the card this option is on."""

    # Special options the engine adds; never written on cards.
    fate: NotRequired[bool]
    """"Let fate decide" (FATE_OPTION): a random option with a bonus."""
    veto: NotRequired[bool]
    """"Veto this event" (VETO_OPTION): spends a community token."""
    leave: NotRequired[bool]
    """A menu's "Buy nothing" or "Do nothing" (MENUS)."""
    choice_key: NotRequired[str]
    """A menu choice's "<card id>:<option number>" (menus.py)."""
    mutation: NotRequired[str]
    """A mutation's own option (data/mutations.py): the mutation's flag."""
    demon: NotRequired[bool]
    """The mischievous demon's option (data/demon.py)."""


class Event(TypedDict):
    """An event card: one file in events/<category>/."""

    id: str
    """Saved in the game state: never rename it once played."""
    title: str
    description: str
    options: list[Option]
    category: str
    """The card's folder, e.g. "work" (added when the card loads)."""

    stages: NotRequired[list[str]]
    """Life stages it can happen in (default: all)."""
    min_age: NotRequired[int]
    max_age: NotRequired[int]
    conditions: NotRequired[Conditions]
    """Character state needed for the event to appear."""
    weight: NotRequired[int | float]
    """How likely it is to be drawn (default 1)."""
    weight_grows: NotRequired[int | float]
    """Extra weight for every 10 days in the current form."""
    once: NotRequired[bool]
    """It can only happen once a life."""
    forms: NotRequired[list[str]]
    """The forms it happens in (default: humans and most creatures)."""
    season: NotRequired[str]
    """Only drawn in this season (SEASONS in data/seasons.py)."""
    faction: NotRequired[str | None]
    """The faction its outcome counts for (default: from its folder; data/factions.py)."""
    sets: NotRequired[Sets]
    """Changes made whatever is picked, usually story flags."""
    followup: NotRequired[Followup]
    """An event some days later, whatever is picked."""
    after: NotRequired[Trigger | list[Trigger]]
    """What this card follows on from: it's booked when that happens
    (engine/chains.py). Such a card is only drawn when booked."""
    echo: NotRequired[Literal["triumph", "disaster"]]
    """It brings up a real day of this life by name (echoes.py)."""
    followup_only: NotRequired[bool]
    can_wait: NotRequired[bool]  # steps aside for other booked events
    meltdown: NotRequired[bool]
    """Only happens as a stress meltdown (meltdowns.py), never drawn as usual."""
    reaction: NotRequired[str]
    """Someone reacting to a big change (crossovers.py): the trigger, e.g.
    "mutation". Reaction cards are followup_only: they're booked for the
    day after the change."""
    ambush: NotRequired[str]
    """A hunter's ambush (wanted.py): only happens while the character is
    wanted by them (data/wanted.py), never drawn as usual."""
    """Never drawn at random, only as a follow-up."""
    no_vote: NotRequired[bool]
    """Nobody votes: the option is picked by chance and the poll has no buttons."""
    no_tokens: NotRequired[bool]
    """Community tokens can't be used: no veto option and no lucky reroll."""
    shop: NotRequired[bool]
    """A /shop card: its options are items to buy, never a day's event."""
    home: NotRequired[bool]
    """A /home card: its options are places to move to."""
    activity: NotRequired[bool]
    """An /activity card: its options are things to do, never a day's event."""
    place: NotRequired[str]
    """Where it happens (default "home"): only drawn while the character is there (data/places.py)."""


# -----------------------------------
# THE CHARACTER
# -----------------------------------


class Character(TypedDict):
    """The current life, as database.get_character() returns it."""

    # Stats, 0-100 (money has no top).
    happiness: int
    health: int
    fitness: int
    intelligence: int
    academics: int
    job_performance: int
    social: int
    stress: int
    money: int
    income: int
    """Money earned each day (0 = unemployed)."""

    age: int
    day: int
    """Days played in this life, from 1."""
    year_day: int
    """Days since the last birthday."""
    alive: int
    """1 while alive, 0 once dead."""
    cause_of_death: str | None
    life: int
    """Which life of the game this is, from 1."""
    life_name: str | None
    life_image: str | None

    living: str
    """"parents", "shared" or "own_place"."""
    partner: str
    """"single", "dating" or "married"."""
    lovers: int
    """Partners beside the main one (affairs, an open relationship...)."""
    children: int
    pets: int
    form: str
    """"human", "werewolf", "vampire"... (data/forms.py)."""
    form_day: int
    """The day the current form began."""
    place: str
    """Where the character is: "home", "flumpania", "lintwold"... (data/places.py)."""
    place_day: int
    """The day they got there."""
    flags: list[str]
    """Story flags and traits, sorted."""

    tokens: int
    """Community tokens: each can veto an event or reroll a failure."""
    vote_streak: int
    fate_seed: int
    """Makes "Let fate decide" repeatable for this life."""
    momentum: int
    """High successes in a row (positive) or failures in a row (negative)."""
    gloom: int
    """Low days building up towards depression (depression.py)."""

    # Stored as JSON text; personality.py, growth.py and names.py read them.
    cast_names: str
    """The names of the partner, lovers, children, pets and friend."""
    personality: str
    """Scores, {scale: score}."""
    leanings: str
    """How far each scale leans towards changing, {scale: points}."""
    partner_personality: str
    """The partner's scores ("{}" when single)."""


# -----------------------------------
# WHAT A ROLL, A DAY OR A LIFE PRODUCES
# -----------------------------------


class RollResult(TypedDict):
    """What an option does once the dice are rolled (rolls.resolve_option)."""

    roll: int
    """The D20, 1-20."""
    modifiers: list[Modifier]
    modifier: int
    """Everything added to the roll, after the cap and the difficulty."""
    modifier_capped: bool
    """True if MAX_MODIFIER cut the modifiers down."""
    difficulty: str
    total: int
    """roll + modifier."""
    outcome: str
    """The outcome level's name (OUTCOME_NAMES in constants.py)."""
    level: int
    """0 (critical failure) to 5 (critical success): CRITICAL_FAILURE... in constants.py."""
    multiplier: float
    """How much of the rewards (or failure effects) the roll gave."""
    uses_failure_effects: bool
    costs: Changes
    """The bad effects, which happen whatever the roll."""
    roll_changes: Changes
    """What the roll added on top of the costs."""
    effects: Changes
    """costs and roll_changes together: what happens to the stats."""
    sets: Sets
    """Fields to change, without the flags."""
    flag_changes: list[str]
    rep_changes: dict[str, str]
    """The option's own standing changes ("rep" in sets), e.g. {"frogs": "+2"}."""
    cast_changes: dict[str, Any]
    """Changes to how the cast feels ({"rival": "+1"}), from the option's sets."""
    friend_name: str | None
    partner_name: str | None
    """The name for a best friend made just now, if the card gives them one."""
    experience_changes: list[str]
    """Life experiences gained or lost ("driving", "-driving"), from the option's sets."""
    followup: Followup | None
    deadly: str | None
    """The cause of death, if the option killed the character."""
    narrative: str
    """The card's text for this outcome (after second_thought's line, if any)."""
    second_thought: str
    """What the Sad Moon's Second Thought did to a natural 1, or ""."""


class LifeRecord(TypedDict):
    """A finished life, as saved in the hall of past lives (lives.record_life)."""

    life: int
    age: int
    days: int
    cause: str | None
    score: int
    achievements: list[str]
    heirloom: str
    """The trait flag the next life inherits."""
    inheritance: int
    """The money the next life inherits."""
    ended: str
    """The date, "YYYY-MM-DD"."""
    name: str | None
    image: str | None
    personality: str


class Legacy(TypedDict):
    """What a new life received from the one before (lives.new_life)."""

    from_life: int
    heirloom: str
    inheritance: int


class Cause(TypedDict):
    """The choice that brought something about, or that an event follows from (consequences.py)."""

    day: int
    event_title: str
    option_label: str
    picked_by: str
    """Who picked it: "channel", "fate" or "chance"."""


class TurningPoint(TypedDict):
    """A choice that shaped the life, and what came of it."""

    day: int
    event_title: str
    option_label: str
    came_of_it: list[str]


class DayReport(TypedDict):
    """Everything that happened in one day (day.play_day), for display."""

    event: Event
    """The event, with names filled in."""
    character_before: Character
    """The character as it was when the poll opened."""
    character_after_event: Character
    """The character after the event, before the daily upkeep."""
    character_after: Character
    """The character at the end of the day."""

    chosen: Option | None
    """The option the community picked (maybe "Let fate decide")."""
    option: Option | None
    """The option that was played (fate's pick, if fate decided)."""
    result: RollResult | None
    fate: bool
    no_vote: bool
    vetoed: bool
    """The event was vetoed: nothing else happened and the day didn't move on."""
    lucky: tuple[int, int] | None
    """A lucky token's (first roll, second roll)."""
    omen: "Omen | None"

    voter_count: int | None
    streak: int
    token_earned: bool

    upkeep: list[Upkeep]
    flag_changes: list[str]
    spells_ended: list[str]
    """Blessings and curses that wore off (or broke) at the end of the day."""
    backfires: list[str]
    """Players a broken curse went back to (a natural 20)."""
    sponsors: list[str]
    """How the players who sponsored the winning option did."""
    rep_changes: list[tuple[str, int, int]]
    """Faction standing changes today: (faction, before, after)."""
    cast_changes: list[tuple[str, int | None, int | None]]
    """The cast met, changed or gone today, as (role, opinion before,
    opinion after); None is not met yet (before) or gone (after)."""
    experience_changes: list[str]
    """Life experiences gained or lost today ("driving", "-driving")."""
    wish_changes: list["WishChange"]
    """Wants and fears that came true, were beaten, let go or new today."""
    combos: list[tuple[str, str, str]]
    """Moods that fused today, as (mood, mood, the new mood)."""
    moods_ended: list[str]
    """Mood flags that wore off overnight."""
    scheduled: list[tuple[str, int]]
    """Follow-ups booked today, as (event id, day)."""
    because: Cause | None
    """The earlier choice today's event followed from (consequences.py)."""
    form_change: tuple[str, str] | None
    """(old form, new form)."""
    momentum: tuple[int, int] | None
    """(old momentum, new momentum)."""
    depression: Literal["started", "lifted"] | None
    """Depression set in or lifted today."""
    place_news: list[str]
    """Arriving somewhere, coming home, a job lost while away (places.py)."""
    ambition_news: list[str]
    close_shave: list[str]
    conduct_news: list[str]
    mark_news: list[str]
    """Stats whose resting point moved (marks.py)."""
    """Steps of the life ambition ticked off, or the ambition fulfilled (ambitions.py)."""
    demon_news: list[str]
    """The demon moving in or out, and money he doubled (demon.py)."""
    phoenix: str | None
    """How the Phoenix Amulet brought the character back from the dead today (phoenix_amulet.py)."""
    hench: str | None
    """The henchperson taking the fall today (henchperson.py)."""
    story_news: list[str]
    life_story: list[str]
    """The written life story, filled in when the character dies (biography.py)."""
    """What happened in the town's longer stories: clues, slips, the wager (town_stories.py)."""
    disaster_news: list[str]
    """Disasters spreading, ending or putting each other out (disasters.py)."""
    personality_changes: list[tuple[str, int, int]]
    """(scale, old score, new score)."""
    new_partner: str | None
    """The new partner's description, on the day they arrive."""
    stakes: float
    """How much the option's stat changes counted (2 on a high-stakes poll)."""

    birthday: bool
    died: bool
    cause: str | None
    achievements: list[dict[str, Any]]
    """Achievements unlocked today (data/achievements.py)."""
    life: LifeRecord | None
    """The finished life, when the character died."""
    epitaphs: list[str] | None
    """The epitaphs to vote on, when the character died."""


class MenuReport(TypedDict):
    """What a menu choice did (menus.take_choice)."""

    kind: str
    """"shop", "activity" or "home"."""

    goal_reached: NotRequired[bool]
    place_news: NotRequired[list[str]]
    choice: Option
    character_before: Character
    """The character before the choice."""
    character_after: Character
    """The character after the choice (the same as before if it was blocked)."""
    blocked: list[str]
    """Why it couldn't happen any more; nothing changed then."""
    result: RollResult | None
    flag_changes: list[str]
    combos: list[tuple[str, str, str]]
    """Moods that fused, as (mood, mood, the new mood)."""
    rep_changes: list[tuple[str, int, int]]
    """Standing changes with the factions, as (faction, before, after)."""
    experience_changes: list[str]
    """Life experiences gained or lost ("driving", "-driving")."""
    money_news: list[str]
    mark_news: list[str]
    """Stats whose resting point moved (marks.py)."""
    scheduled: list[tuple[str, int]]
    votes: VoteCounts | None
    voter_count: int | None


class Recap(TypedDict):
    """The weekly recap (recap.recap)."""

    first_day: int
    last_day: int
    stats: dict[str, tuple[int, int, str]]
    """{stat: (first value, last value, sparkline)}."""
    best: Row | None
    """The best history row, if it was a success."""
    worst: Row | None
    """The worst history row, if it was a failure."""
    decisions: int
    successes: int
    achievements: list[str]
    voters: list[Any]
    """The three most active voters, as (name, days)."""


# -----------------------------------
# THE TABLES IN data/
# -----------------------------------


class Stage(NamedTuple):
    """A life stage (STAGES in data/constants.py)."""

    id: str
    name: str
    from_age: int
    days_per_year: int
    """How many days a year of age takes."""
    money_scale: float
    """What money sizes on cards are multiplied by."""


class Form(TypedDict):
    """What the character is: human, werewolf... (data/forms.py)."""

    name: str
    emoji: str
    description: str
    daily: NotRequired[Changes]
    checks: NotRequired[CheckBonuses]
    ageless: NotRequired[bool]
    no_healing: NotRequired[bool]
    healing: NotRequired[int]
    no_money: NotRequired[bool]
    own_events_only: NotRequired[bool]
    worn_out: NotRequired[str]
    no_mutations: NotRequired[bool]


class AmbitionStep(TypedDict):
    """One step of a life ambition (data/ambitions.py)."""

    name: str
    any_of: list[Conditions]
    """It's done when any of these conditions holds."""


class Ambition(TypedDict):
    """A goal for the whole life (data/ambitions.py)."""

    emoji: str
    name: str
    crossroads: str
    """The id of the card booked halfway."""
    steps: list[AmbitionStep]


class Trait(TypedDict):
    """A flag that gives a lasting bonus (data/traits.py)."""

    name: str
    description: str
    checks: NotRequired[CheckBonuses]
    daily: NotRequired[Changes]
    categories: NotRequired[dict[str, float]]


class Place(Trait):
    """Somewhere the character can be (data/places.py). While there, it works like a trait."""

    emoji: str
    abroad: NotRequired[bool]
    """Life at home goes on without them: no wages from the home job (lost after
    DAYS_AWAY_TO_LOSE_JOB), and missing the family."""
    time_stands_still: NotRequired[bool]
    """No time passes at home: no ageing, no wages, rent or family costs, and
    follow-ups at home wait."""
    in_their_head: NotRequired[bool]
    """A dream or a vision: they never really left, so nobody welcomes them home."""
    wilts: NotRequired[dict[str, dict[str, int]]]
    """Flags that can't cope here: the trait's own daily changes stop, these
    happen instead, and health doesn't recover overnight."""


class Mutation(Trait):
    """A mutation: a trait with its own poll option (data/mutations.py)."""

    emoji: str
    option: Option


class Crossover(TypedDict):
    """Two of the game's systems meeting (data/crossovers.py)."""

    name: str
    """The reason shown next to the bonus; may use {partner}, {rival}..."""
    when: Conditions
    """Card-style conditions that make it active."""
    categories: NotRequired[list[str]]
    """The bonus is for options in these categories..."""
    featuring: NotRequired[str]
    """...or on cards featuring this cast member..."""
    checks: NotRequired[list[str]]
    """...or options that check one of these stats (none: every option)."""
    bonus: NotRequired[int]
    weights: NotRequired[dict[str, float]]
    """Draw weight multipliers by category while it's active."""


class Spell(Trait):
    """A blessing or a curse a player can cast with /token (data/tokens.py)."""

    emoji: str
    days: int


class TokenAction(TypedDict):
    """Something a player spent a personal token on (database/players.py)."""

    id: int
    day: int
    user_id: int
    action: str
    """"bless", "curse"..."""
    target: str | None
    """What it was aimed at: a spell's flag..."""
    until_day: int | None
    """A spell's last day (-1 once it ended)."""
    player_name: str | None
    """The player's name."""


class Possession(TypedDict):
    """A possessed voter (possession.py): whose vote moved, and from where to where."""

    voter: int
    was: int
    now: int


class Hunter(TypedDict):
    """Someone who hunts the character while they're wanted (data/wanted.py)."""

    name: str
    emoji: str
    closes: NotRequired[str]
    """A menu ("shop") the character is kept out of while wanted."""
    closed_text: NotRequired[str]
    """What players are told when they try that menu."""
    easier_to_find: NotRequired[dict[str, float]]
    """Flags that add to this hunter's ambush chance (a famous face)."""


class Henchperson(TypedDict):
    """The character's henchperson (henchperson.py, database/henchperson.py)."""

    name: str
    loyalty: int


class Disaster(TypedDict):
    """A disaster that spreads every night until it's dealt with (data/disasters.py)."""

    name: str
    emoji: str
    spreads_to: list[str]
    """Where it reaches at each level, from level 1."""
    daily: Changes
    """Every night, times its level."""
    finale: str
    finale_changes: Changes
    finale_sets: NotRequired[dict[str, Any]]
    finale_flags: NotRequired[list[str]]
    needs: NotRequired[str]
    """A flag it can't happen without: losing it ends the trouble."""


class Pot(TypedDict):
    """Somewhere to put money (data/investments.py)."""

    name: str
    emoji: str
    stake: int
    """What it costs to put money in, and what it starts out worth."""
    low: float
    high: float
    """The least and most its value changes by in a night (0.01 is 1%)."""
    crash_chance: float
    """The chance a night that it loses CRASH_LOSS of its value."""


class Suspect(TypedDict):
    """A suspect in the town mystery (data/mystery.py), and the facts clues point to."""

    shoes: Literal["big", "small"]
    hand: Literal["left", "right"]
    hours: Literal["early", "late"]


class MysteryCase(TypedDict):
    """A town mystery that has the police puzzled (data/mystery.py)."""

    name: str
    story: str
    scene: str
    confessions: dict[str, str]
    """What really happened, for each suspect who could have done it."""


class Wager(TypedDict):
    """Something the character bets they won't do (data/town_stories.py)."""

    promise: str
    caught: str
    """Said when the promise is broken."""


class Experience(TypedDict):
    """Something that happened and stays true for the life (data/experiences.py)."""

    name: str
    emoji: str
    gained: str
    lost: str


class Faction(TypedDict):
    """A faction the character can stand well or badly with (data/factions.py)."""

    name: str
    emoji: str
    categories: list[str]
    draw_share: NotRequired[float]
    """Core factions: the least share of the daily draw their cards get."""
    involved_share: NotRequired[float]
    involved_when: NotRequired[list[dict[str, Any]]]


class Membership(TypedDict):
    """A faction story that can end with belonging to it (data/memberships.py)."""

    flag: str
    folder: str
    first_card: str
    conditions: dict[str, Any]
    chance_per_day: float
    needs_flag: NotRequired[str]
    """A flag members must keep: losing it ends the membership."""


class CastRole(TypedDict):
    """Someone in the recurring cast (data/cast.py)."""

    title: str
    emoji: str
    name: NotRequired[str]


class Portrait(TypedDict):
    """A character the admin can give a picture (data/portraits.py)."""

    title: str
    """Who they are, after their name ("your rival")."""
    emoji: str
    name: NotRequired[str]
    """A fixed name ("Pib"); without one, placeholder names them."""
    placeholder: NotRequired[str]
    """The card placeholder ({rival}) that names them and features them."""
    words: NotRequired[list[str]]
    """Whole words in a card's text that feature them ("Pib")."""
    categories: NotRequired[list[str]]
    """Card folders that always feature them."""
    ambush: NotRequired[str]
    """Ambush cards of this hunter feature them."""


class Appearance(TypedDict):
    """Someone who appeared in this life, for the gallery."""

    portrait: str
    name: str
    title: str
    emoji: str
    first_day: int
    times: int


class Wish(TypedDict):
    """Something the character wants, or is afraid of (data/wishes.py)."""

    text: str
    emoji: str
    categories: list[str]
    """Events that may make it happen (they're drawn more often)."""
    came_true: Callable[["DayReport"], bool]
    """True on the day it comes true."""
    conquered: NotRequired[Callable[["DayReport"], bool]]
    """Fears only: True on the day the fear is faced and beaten."""
    lives_with: NotRequired[dict[str, dict[str, int]]]
    """Flags that put the thing feared under the same roof, with what that
    costs each night."""
    conditions: NotRequired[Conditions]


WishKind = Literal["want", "fear"]

WishOutcome = Literal["granted", "missed", "came_true", "conquered", "faded", "new"]
"""What happened to a want or fear: a want is granted or missed (let go),
a fear came_true, was conquered or faded, and either kind can be new."""


class WishKindRules(NamedTuple):
    """How one kind of wish works (wishes.py): every wish of that kind, by
    id, and how many days one lasts before it's let go or fades."""

    wishes: dict[str, Wish]
    days_to_last: int


class WishEnding(NamedTuple):
    """How a want or fear ending is shown, and what it does to the character."""

    title: str
    changes: Changes


class WishChange(NamedTuple):
    """Something that happened to a want or a fear today (wishes.py)."""

    kind: WishKind
    wish_id: str
    outcome: WishOutcome


class Moodlet(Trait):
    """A mood that wears off after a few days (data/moodlets.py)."""

    emoji: str
    days: int


class PersonalityScale(TypedDict):
    """One personality scale, such as outgoing or daring (data/personality.py)."""

    low: str
    high: str
    low_description: str
    high_description: str
    emoji: str
    checks: NotRequired[CheckBonuses]
    """Roll bonuses per point of score, on options checking these stats."""
    normals: NotRequired[dict[str, int]]
    categories: NotRequired[dict[str, float]]
    # Special effects, per point of score (personality_amount).
    lonely_below: NotRequired[int]
    wages: NotRequired[float]
    hard_options: NotRequired[int]
    lifestyle: NotRequired[float]
    treat_joy: NotRequired[int]


class Season(TypedDict):
    """A time of year that makes some categories likelier (data/seasons.py)."""

    id: str
    emoji: str
    name: str
    when: Callable[[date], bool]
    categories: dict[str, float]


class Omen(TypedDict):
    """A sign that changes the day's roll (data/omens.py)."""

    id: str
    emoji: str
    name: str
    text: str
    modifier: int
    weight: NotRequired[float]
    wild: NotRequired[bool]
    """True: added after MAX_MODIFIER caps the rest."""


class EarnedOmen(TypedDict):
    """An omen the next poll always has after something happened (data/omens.py)."""

    after: dict[str, Any]
    """A "happened" entry (engine/past.py): event, option and outcome."""
    omen: str
    """The id of the omen it gives."""


class MenuInfo(TypedDict):
    """A kind of menu: shop or activity (MENUS in data/constants.py)."""

    title: str
    leave: Option
    """The last choice, which does nothing ("Buy nothing", "Do nothing")."""


class CrazyDay(TypedDict):
    """A day with extra polls (data/crazy_days.py)."""

    id: str
    emoji: str
    name: str
    text: str
