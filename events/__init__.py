"""
All life events, loaded from the subfolders of this package.

Each subfolder is a category (school, work, ...) and each .py file inside
it holds one event as a dictionary named EVENT. To add an event, drop a new
file in the right folder; it is picked up automatically. To add a category,
create a new folder with an empty __init__.py.

Writers who don't code write stories as YAML files in stories/ instead
(story_files.py reads them into the same cards; docs/story_writing_guide.md
explains them). Everything below applies to both.

engine/types.py lists the same fields as type hints. A new field goes in
both places: the card checker refuses fields types.py doesn't know.

Event fields
------------
id           Unique name, used to save the game state. Don't rename it once
             the event has been played.
title, description
options      The choices players vote on (see below). Most cards have 4,
             but any card can have from 2 up to MAX_OPTIONS (7, in
             engine/data/constants.py): a big choice can offer more.

Any text (title, description, labels, outcomes) can use these names,
which the engine fills in (engine/data/names.py has the name lists):
  {name}     the life's name (or a first name it was given)
  {partner}  the partner's name     {child}  the eldest child's name
  {lover}    the longest-standing lover (the one who leaves first)
  {pet}      the first pet's name   {friend} the best friend's name
  {rival}, {neighbour}, {mentor}, {ex}, {bunny}, {witch}  the recurring cast
             (engine/data/cast.py); a card that names one needs a
             "cast" condition on them (see conditions)
If nobody fits, they read "your partner", "your pet"... so a card that
says {partner} should check the character has one (conditions).

stages       (optional, default: every stage) Life stages the event can
             happen in: "teen" (16-17), "young_adult" (18-24), "adult"
             (25-64), "senior" (65+). The ages and how fast each stage
             passes are set in STAGES (engine/data/constants.py).
min_age, max_age (optional) Extra age limits, for the odd event that needs
             them on top of stages.
conditions   (optional) Character state needed for the event to appear:
             a range  {"happiness": {"max": 20}}, {"money": {"min": 60}}
             a value  {"living": "parents"}
             a choice {"living": ["shared", "own_place"]}
             flags    {"flags": ["abducted", "-famous"]} (has abducted,
                      doesn't have famous)
             personality {"personality": {"daring": {"min": 1}}} (scores
                      go from -2 to 2; engine/data/personality.py)
             cast     {"cast": {"rival": "unmet"}} (an introduction),
                      {"cast": {"rival": "met"}}, or how they feel about
                      the character, {"cast": {"rival": {"max": -4}}}
                      (-5 to 5; engine/data/cast.py)
             place    {"place": "flumpania"} where the character is, and
                      {"days_away": {"min": 5}} days since they got there
                      (engine/data/places.py)
             mutations {"mutations": {"min": 2}} how many mutations
             injuries {"injuries": {"min": 1}} how many injuries
                      (engine/injuries.py)
             experiences {"experiences": ["driving", "-x"]} has / hasn't
                      these life experiences (engine/data/experiences.py).
                      Use it on an option that needs a skill ("Drive to a
                      hotel") or on a card that teaches it (["-driving"])
             happened {"happened": [{"event": "heist_the_crew",
                      "option": "recruit_dennis", "outcome": "win"}]}
                      this earlier event happened in this life, with this
                      option picked and this outcome. Only "event" is
                      needed. "outcome" is win (any success), big_win,
                      loss, big_loss, any, or one of the six texts
                      ("success", "critical_failure"...), or a list.
                      "within_days": 3 limits it to the last 3 days.
                      {"not_happened": [...]} is the same, reversed
                      (engine/past.py)
             Fields: happiness, health, fitness, intelligence, social,
             money, stress, income, living, partner, lovers, children,
             pets, form, place, days_away, mutations, injuries, age, flags,
             experiences.
weight       (optional, default 1) How likely the event is to be picked
             among the eligible ones. Crisis events use a higher weight,
             rare events (aliens!) a lower one.
no_tokens    (optional, default False) Community tokens can't be used:
             no veto option and no lucky reroll. The vampire hunts use
             it, so hunters still end a vampire's life.
weight_grows (optional) Extra weight for every 10 days the character has
             been in their current form. Vampire hunters use it, so the
             longer a vampire lives, the more often they're hunted.
once         (optional, default False) The event can only happen once.
forms        (optional) The forms the event happens in, e.g. ["vampire"].
             Without it, the event happens for humans and every creature
             except those with only their own events: the frog, miniature,
             gnome and portrait (own_events_only in engine/data/forms.py).
no_vote      (optional, default False) Nobody votes: the option is picked
             at random (a werewolf's full moon). The poll has no buttons.
sets         (optional) Changes made whenever the event happens, whatever
             the community picks. Usually flags, for story chains:
             {"flags": ["abducted"]} here and {"flags": ["abducted"]} in
             a later event's conditions.
followup     (optional) An event that happens a number of days after this
             one, whatever is picked: {"event": "pet_raccoon_returns",
             "in_days": 10}.
after        (optional) What this card follows on from, so it can be
             added without touching the card before it:
             {"event": "heist_the_crew", "option": "recruit_dennis",
              "outcome": "win", "in_days": 1}
             "option" (a key) and "outcome" (win, big_win, loss,
             big_loss, any or one of the six texts) are optional: left
             out, it follows any option or outcome. "in_days" is a number
             or [least, most] (default 1). A list of these follows on
             from any of them. The card is booked when that happens and
             is never drawn at random; its own conditions still apply on
             the day (engine/chains.py). Several cards can follow the same
             event with different outcomes: that's how a story branches.
echo         (optional) "triumph" or "disaster": the card brings up a
             real day of this life by name, one the channel picked that
             went very well or badly. {past_event} is that day's title,
             {past_choice} the option picked and {past_age} how old they
             were. It's only drawn when such a day exists, and each day
             is brought up once (engine/echoes.py). The text can't know
             what the day was about, so it must fit any of them.
followup_only (optional, default False) The event is never drawn at
             random; it only happens as someone's follow-up.
can_wait     (optional, default False) For an optional booked card (the
             everyday sequels): if another booked card is due the same
             day, that one happens first. It still expires after
             FOLLOWUP_GRACE_DAYS like any follow-up.
meltdown     (optional, default False) The event is never drawn at
             random; it only happens when high stress makes the
             character snap (engine/meltdowns.py). Meltdown cards live
             in events/meltdowns/ and usually make things worse on a
             failure (more stress, a lost job, a broken item), so one
             meltdown can lead to the next.
reaction     (optional) Someone reacting to a big change the day before:
             "mutation", "form", "gone_mad", "depressed", "meltdown",
             "lost_job", "lover" or "home" (REACTION_TRIGGERS in
             engine/data/crossovers.py). The card must be followup_only:
             after the change, engine/crossovers.py may book one whose
             conditions fit (they say who reacts: a partner, the rival...).
             Reaction cards live in events/reactions/.
ambush       (optional) A hunter's id (engine/data/wanted.py): the card is
             never drawn at random; it only happens as that hunter's
             ambush while the character is wanted by them (has the
             "wanted_<hunter>" flag; engine/wanted.py). An option must
             clear the flag ("-wanted_<hunter>" in its sets or
             failure_sets). Ambush cards live in events/wanted/, and a
             card makes the character wanted with {"flags":
             ["wanted_shopkeeper"]} in its sets.
shop, activity (optional, default False) The card is part of a menu
             players open themselves instead of an event: "shop": True
             for /shop (items to buy), "activity": True for /activity
             (the gym, a job hunt...). It's never drawn as the day's
             event; each option is a choice in that menu's vote, which
             adds "Buy nothing" or "Do nothing" itself (so the "two free
             options" rule doesn't apply). Choices can't be deadly or
             cost health: put risks in events they lead to (a flag the
             event's conditions need, or a followup). Shop items also
             need a money cost and should set an "item_" flag in both
             sets and failure_sets (you get it whatever the roll), with
             a "-item_..." flag condition so it can't be bought twice.
             Give the flag a trait in engine/data/traits.py.
place        (optional, default "home") Where the event happens: it's
             only drawn while the character is there, and home events
             wait while they're away. Cards for a place live in its
             folder (events/flumpania/, events/lintwold/). Places are
             listed in engine/data/places.py; menu and meltdown cards
             are always at home.
season       (optional) Only drawn during this season of the real-world
             date: winter, valentines, spring, summer, back_to_school,
             spooky or festive (SEASONS in engine/data/seasons.py).

Option fields
-------------
label, description  (both needed: the poll shows the description under the label)
key          (optional) A short name for the option (lower case letters,
             digits, underscores) that "happened" conditions use to ask
             "did they pick this?". Left out, it's the label in lower
             case with underscores ("Sign up!" is "sign_up"). Give one
             when you may reword the label later, or two labels would
             make the same key.
Outcome texts, one for each result of the roll (total = D20 + modifier):
  critical_failure  extreme failure, a natural 1
  failure           high failure, total 5 or less
  mild_failure      mild failure, total 6-9
  mild_success      mild success, total 10-14
  success           high success, total 15 or more
  critical_success  extreme success, a natural 20
             Every option needs all six. Mild results only half happen
             (see effects), so their text should be half a win or half a
             disaster. But "sets" and "followup" happen on any success,
             and "failure_sets" and "failure_followup" on any failure, so
             the text has to agree with them: if a failure ends the
             relationship, the mild failure does too.
text_variants (optional) Other outcome texts for some characters:
             [{"conditions": {"partner": ["dating", "married"]},
               "failure": "{partner} reads the eulogy."}]
             The first entry whose conditions fit and has a text for
             the result replaces the usual one. Only the words change.
effects      Stat changes, written as sizes: "+M" happiness, "-S" money.
             Sizes are XS, S, M, L, XL, XXL; EFFECT_SIZES and MONEY_SIZES
             in engine/data/constants.py say what they are worth (money also grows
             with the life stage). A plain number is used exactly as
             written, for special cases. "=N" sets the stat to exactly
             N ("stress": "=100", "money": "=0"). "=80:100" is 80 if the
             stat is below 80, otherwise 100.
             Most cards should stay within the sizes so the game stays
             balanced; going wild on a few cards keeps it chaotic.
             Values that are BAD for the character (money spent, stress
             added, health lost) are costs: they always happen, whatever
             the roll. Values that are GOOD are the reward: a success
             gives them (x1.5 on an extreme, x0.5 on a mild success), a
             failure takes some away instead.
             A money cost locks the option if the character can't pay.
difficulty   (optional, default "normal") "easy", "normal" or "hard".
             Changes the roll (easy +3, hard -3) and the size of the
             rewards (easy x0.75, hard x1.5). See DIFFICULTY in engine/data/constants.py.
failure_effects (optional) What a failure does instead of losing the
             rewards, e.g. {"health": "-XL"} for a dangerous stunt
             (x0.5 mild failure, x1 high failure, x1.5 extreme failure).
critical_success_effects (optional) Extra effects on a natural 20 only,
             on top of the rest and never scaled: the lottery jackpot,
             {"money": 5000}.
critical_failure_effects (optional) The same on a natural 1:
             {"stress": "=100"}.
money_lost   (optional) Money taken on particular results, for a bill,
             a fine or something broken: {"critical_failure": "-S",
             "mild_failure": "-XS"}, keyed by the outcome text names.
             Only those results pay it, never scaled, and it doesn't
             lock the option when money is short. Any outcome text that
             says the character pays or loses something should have one.
money_gained (optional) The same for money coming in: a tip, a prize, a
             refund or a sale: {"success": "+S"}. Only those results get
             it, never scaled. Any outcome text that says the character
             is paid or finds money should have this or a money reward.
performance_lost (optional) Job performance lost on particular results,
             like "money_lost": {"critical_failure": "-M"}. Nothing happens
             without a job. Any outcome text where the character gets into
             trouble at work should have one, and a text that talks about
             their job or boss needs the card (or option) to require a job
             ({"flags": ["has_job"]}) or a "text_variants" entry for
             {"flags": ["-has_job"]}. An income alone isn't a job: a card
             that gives one sets the "has_job" flag along with the wage,
             and a wage set to 0 takes the flag away.
critical_success_sets (optional) Extra "sets" (same format as below) on a
             natural 20 only, on top of "sets": a keepsake item, say,
             {"flags": ["item_something"]}.
mild_success_sets (optional) Extra "sets" (same format as below) on a
             "mild_success" only, on top of "sets": someone who won't quite
             go away.
high_failure_sets (optional) Extra "sets" (same format as below) on a
             plain "failure" only (not a mild one or a natural 1), on top
             of "failure_sets".
critical_failure_sets (optional) Extra "sets" (same format as below) on a
             natural 1 only, on top of "failure_sets": a lasting
             consequence, like {"rep": {"appliances": "-3"}}.
standing     (optional) Faction standing changed on particular results,
             like "money_lost": {"failure": {"neighbours": "-1"}}. Added
             to any "rep" in the sets and to what the card's own faction
             does. Any outcome text that leaves the neighbours (or another
             faction) clearly pleased or annoyed should have one: 1 for
             most, 2 when it's the whole street or real damage. A text
             that only mentions them (a neighbour's cat, a council form)
             needs none. The council counts the mayor, a fine and a plaque;
             the geese need to like or resent the character, not just steal
             a hat.
answer       (optional) Only in the town's longer stories: what the option
             claims (a suspect, a place to dig...), one of the ids for its
             folder in ANSWERS (engine/data/town_stories.py). The truth
             decides whether it works: always a success if it's this
             life's answer, always a failure if not.
conduct      (optional) "honest", "shifty", "kind" or "selfish": what
             picking the option says about the character. Three more of
             one than of its opposite earn a known_ trait
             (engine/conduct.py). Only mark a choice that's plainly one
             of them; never one made because of depression.
choice_sets  (optional) Fields changed whatever the roll (same format as
             "sets", and on top of it): what picking the option does by
             itself. Siding with the council costs standing with the
             neighbours even if the speech goes badly: {"rep": {"council":
             "+3", "neighbours": "-2"}}. All six texts must agree with it.
             Use it so a choice counts when the dice go wrong.
sets         (optional) Fields changed on a success:
             {"income": 10}       a new daily wage (0 = unemployed)
             {"age": 30}          jump to an exact age (years skipped)
             {"income": "+5"}     a raise (or "-3" for a pay cut)
             {"living": "shared"} parents (free), shared or own_place
             {"partner": "dating"} single, dating or married
             {"lovers": "+1"}     another partner beside the main one
                                  ("-1" when the {lover} leaves, 0 for
                                  all of them). Lovers kept from a
                                  partner are an affair, unless the
                                  "open_relationship" flag is set.
                                  Juggling partners makes romance rolls
                                  harder (JUGGLING_PENALTY_PER_LOVER in
                                  engine/data/constants.py).
             {"children": "+1"}   a new baby ("+2" for twins)
             {"pets": "+1"}       a new pet ("-1" when one leaves)
             {"place": "flumpania"} send the character somewhere else
                                  ("home" brings them back). Put it on the
                                  options, not the event's own sets: those
                                  are applied after the option's, so they
                                  would undo a trip home
             {"form": "werewolf"} human, werewolf, vampire, frog, zombie,
                                  miniature, ghost, robot, gnome, portrait
                                  (engine/data/forms.py; the old form is
                                  remembered as a flag, e.g. was_werewolf)
             {"flags": ["famous", "-has_cat"]} gain famous, lose has_cat
             {"gloom": "-3"}      ease low days building up into
                                  depression ("+2" to add to it). A
                                  depressed character has the
                                  "depressed" flag, and it lifts when
                                  gloom reaches 0 (engine/depression.py)
             {"personality": {"daring": "+1"}} nudge a personality score
                                  (or set it: {"daring": 2})
             {"cast": {"rival": "-1"}} how someone in the cast feels
                                  (meets them if needed); "gone" makes
                                  them leave, "frog" turns them into a
                                  frog, also for good, "friend" makes them the
                                  best friend (with the best_friend flag)
             Flags listed in engine/data/traits.py are traits that help
             some rolls. Flags starting with "mood_" are moodlets
             (engine/data/moodlets.py): moods like "mood_soggy" that
             wear off after a few days, and two of them can fuse.
             Flags starting with "mut_" are mutations
             (engine/data/mutations.py), and "mut_random" gives one the
             character doesn't have yet.
             Flags starting with "inj_" are injuries (engine/injuries.py):
             bad failures that hurt can give one by themselves, and
             "-inj_any" heals one the character has.
             "-item_any" takes away the least valuable item the character
             owns (ranking in engine/data/items.py); nothing if none.
             "-wanted_any" calls off every hunter (engine/data/wanted.py).
    "experiences" life experiences gained: {"experiences": ["driving"]}
                 ("-driving" takes one away). A plain record of what
                 happened, kept for the life: it never changes rolls or
                 stats, only which options and cards conditions allow.
                 New ones go in engine/data/experiences.py
    "friend_name" the new best friend's name, beside the "best_friend"
                 flag: {"flags": ["best_friend"], "friend_name": "Glorp"}.
                 Ignored if they already have one (the first one stays),
                 so give such a card a "text_variants" line for that
    "rep"        faction standing changes: {"frogs": "+2", "cult": "-1"}
                 (engine/data/factions.py). Also a condition:
                 "conditions": {"rep": {"frogs": {"min": 4}}}
failure_sets (optional) The same, on a failure. To make something happen
             either way (e.g. quitting a job), put it in both.
followup     (optional) An event that happens some days after a success:
             {"event": "lionel_returns", "in_days": 10}
failure_followup (optional) The same, after a failure.
deadly       (optional) Epitaph text. On a natural 1 the character dies
             with this as the cause of death. Players see a warning.
conditions   (optional) Same format as above; the option is only offered
             when the character meets it. Every event (except shop and
             activity cards) keeps at least two options without conditions or
             money costs.
checks       (optional) Stats that help or hurt the dice roll. 1 means a
             higher stat helps, -1 means a lower stat helps.
             e.g. {"intelligence": 1, "stress": -1}
"""

import importlib
import os
import re
from pathlib import Path
from typing import TYPE_CHECKING
from typing import cast as typing_cast  # not "cast": events/cast/ is a category folder

from .story_files import StoryCard, load_story_cards, read_story_cards

if TYPE_CHECKING:
    # Only for type checks: the engine imports this package, so a real
    # import would be circular.
    from engine.types import Event

REQUIRED_KEYS = {"id", "title", "description", "options"}


def _free_key(label: str, used_keys: set[str]) -> str:
    """A key made from an option's label ("Sign up!" -> "sign_up"), not yet used on its card."""

    base = re.sub(r"[^a-z0-9]+", "_", label.lower()).strip("_") or "option"
    key, number = base, 2

    while key in used_keys:
        key, number = f"{base}_{number}", number + 1

    used_keys.add(key)
    return key


def _prepare(event: "Event", category: str) -> None:
    """What every card gets when it loads, whether it's a Python file or a story file."""

    event["category"] = category

    # A card that follows on from something only happens when booked.
    if "after" in event:
        event["followup_only"] = True

    # Options know their event and category too (some roll
    # bonuses and personality changes use them).
    used_keys = {option["key"] for option in event["options"] if "key" in option}

    for option in event["options"]:
        option["category"] = category
        option["event_id"] = event["id"]

        if "key" not in option:
            option["key"] = _free_key(option.get("label", ""), used_keys)


# The story file each YAML card came from, by card id (for error messages).
SOURCES: dict[str, str] = {}

# Only the writers' tools (writer_tools/) set this: carry on past mistakes
# in story files and report them, instead of stopping the game from loading.
LENIENT = os.environ.get("LIFE_SIMULATOR_LENIENT") == "1"

# The mistakes in story files found while loading, when LENIENT.
STORY_PROBLEMS: list[str] = []


def _load_events() -> list["Event"]:
    events: list[Event] = []
    seen: dict[str, Path] = {}
    package_dir = Path(__file__).parent

    folders = sorted(
        path
        for path in package_dir.iterdir()
        if path.is_dir() and not path.name.startswith(("_", "."))
    )

    for folder in folders:
        for file in sorted(folder.glob("*.py")):
            if file.name.startswith("_"):
                continue

            module = importlib.import_module(f"{__name__}.{folder.name}.{file.stem}")

            event = getattr(module, "EVENT", None)

            if event is None:
                raise ValueError(f"{file} does not define EVENT")

            missing = REQUIRED_KEYS - event.keys()

            if missing:
                raise ValueError(f"{file} is missing: {', '.join(sorted(missing))}")

            if event["id"] in seen:
                raise ValueError(
                    f"Event id '{event['id']}' is used by both {seen[event['id']]} and {file}"
                )

            seen[event["id"]] = file
            _prepare(event, folder.name)
            events.append(event)

    # Cards writers wrote as YAML story files (stories/, events/story_files.py).
    # The writers' tools ask to carry on past mistakes so they can report them.
    story_cards: list[StoryCard]

    if LENIENT:
        story_cards, STORY_PROBLEMS[:] = read_story_cards()
    else:
        story_cards = load_story_cards()

    for card, category, source in story_cards:
        # Written by hand, so only the card checker (engine/cards.py) knows if it's valid.
        event = typing_cast("Event", card)

        if event["id"] in seen:
            message = f"Event id '{event['id']}' is used by both {seen[event['id']]} and {source}"

            if not LENIENT:
                raise ValueError(message)

            STORY_PROBLEMS.append(message)
            continue

        seen[event["id"]] = Path(source)
        SOURCES[event["id"]] = source
        _prepare(event, category)
        events.append(event)

    return events


EVENTS = _load_events()

# Every card by its id, for get_event(). EVENTS never changes after
# loading, so this stays in step with it.
_BY_ID: "dict[str, Event]" = {event["id"]: event for event in EVENTS}


def get_event(event_id: str) -> "Event | None":
    """The card with this id, or None (looked up, not searched for: it's called a lot)."""

    return _BY_ID.get(event_id)
