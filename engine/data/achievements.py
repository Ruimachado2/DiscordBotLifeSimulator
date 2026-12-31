"""
Achievements: milestones a life can unlock, each worth points in the
life's final score.

Each one has an id (don't rename it once used), a name and description
for players, and a check: a function given the day's "life" summary
(see life_summary in engine/lives.py) that returns True once it's
earned. Checks run at the end of every day, including the day the
character dies.

The summary has:
    character       the character after the day (stats, age, flags...)
    died            True if the character died today
    days            days lived so far
    natural_20s, natural_1s   how often the dice landed on 20 or 1
    hot_streak      most natural 20s in any 5 decisions in a row
    cold_streak     most natural 1s in any 5 decisions in a row
    unanimous       decisions where every voter agreed (3+ voters)
    unanimous_run   most unanimous decisions in a row
    fate            times the community let fate decide
    categories      how many events of each category happened
    young_categories  the same, counting only events before age 25
    reputation      {faction: standing} (data/factions.py)
    all_categories  how many event categories exist (creature folders
                    included, so "every category" is near impossible)
    new_death       died today in a way no earlier life in this game has
                    (never true for a game's first life)
    same_death      died today the same way as the life before
    meltdowns       stress meltdowns so far (engine/meltdowns.py)
    meltdown_spiral most meltdowns within SPIRAL_WINDOW_DAYS
    wishes          how this life's wants and fears ended, counted by
                    outcome: granted, missed, came_true, conquered, faded
"""

from collections.abc import Callable
from typing import Any

from .ambitions import FULFILLED_PREFIX
from .constants import BUCKET_DREAMS_TO_GET_ACHIEVEMENT, INJURY_PREFIX
from .wanted import HUNTERS_TO_GET_MOST_WANTED

ACHIEVEMENTS: list[dict[str, Any]] = [
    {
        "id": "born_lucky",
        "name": "Born Lucky",
        "description": "Roll three natural 20s in five days",
        "check": lambda life: life["hot_streak"] >= 3,
    },
    {
        "id": "walking_disaster",
        "name": "Walking Disaster",
        "description": "Roll three natural 1s in five days",
        "check": lambda life: life["cold_streak"] >= 3,
    },
    {
        "id": "money_bags",
        "name": "Money Bags",
        "description": "Have 2000 money",
        "check": lambda life: life["character"]["money"] >= 2000,
    },
    {
        "id": "rock_bottom",
        "name": "Rock Bottom",
        "description": "Sink to 50 money in debt",
        "check": lambda life: life["character"]["money"] <= -50,
    },
    {
        "id": "zen_master",
        "name": "Zen Master",
        "description": "Get stress down to 4 or less",
        "check": lambda life: life["character"]["stress"] <= 4,
    },
    {
        "id": "social_butterfly",
        "name": "Social Butterfly",
        "description": "Reach 90 social",
        "check": lambda life: life["character"]["social"] >= 90,
    },
    {
        "id": "peak_fitness",
        "name": "Peak Fitness",
        "description": "Reach 80 fitness",
        "check": lambda life: life["character"]["fitness"] >= 80,
    },
    {
        "id": "big_brain",
        "name": "Big Brain",
        "description": "Reach 90 intelligence",
        "check": lambda life: life["character"]["intelligence"] >= 90,
    },
    {
        "id": "living_the_dream",
        "name": "Living the Dream",
        "description": "Reach 90 happiness",
        "check": lambda life: life["character"]["happiness"] >= 90,
    },
    {
        "id": "nine_lives",
        "name": "Nine Lives",
        "description": "End a day alive with 5 health or less",
        "check": lambda life: not life["died"] and life["character"]["health"] <= 5,
    },
    {
        "id": "held_together_with_tape",
        "name": "Held Together with Tape",
        "description": "Have three injuries at once",
        "check": lambda life: (
            sum(flag.startswith(INJURY_PREFIX) for flag in life["character"]["flags"]) >= 3
        ),
    },
    {
        "id": "own_front_door",
        "name": "Own Front Door",
        "description": "Get a place of your own",
        "check": lambda life: life["character"]["living"] == "own_place",
    },
    {
        "id": "homeowner",
        "name": "Mortgage Material",
        "description": "Buy a house of your own",
        "check": lambda life: "home_owner" in life["character"]["flags"],
    },
    {
        "id": "corner_office",
        "name": "Corner Office",
        "description": "Earn 25 a day",
        "check": lambda life: life["character"]["income"] >= 25,
    },
    {
        "id": "with_great_power",
        "name": "With Great Power",
        "description": "Gain spider powers before turning 25",
        "check": lambda life: (
            "spider_powers" in life["character"]["flags"] and life["character"]["age"] < 25
        ),
    },
    {
        "id": "frequent_flyer",
        "name": "Frequent Flyer",
        "description": "Meet the aliens three times before turning 25",
        "check": lambda life: life["young_categories"]["alien_abduction"] >= 3,
    },
    {
        "id": "hopeless_romantic",
        "name": "Hopeless Romantic",
        "description": "Go on three disastrous dates",
        "check": lambda life: life["categories"]["dating_disasters"] >= 3,
    },
    {
        "id": "seen_it_all",
        "name": "Seen It All",
        "description": "Live through events from 26 different categories",
        "check": lambda life: len(life["categories"]) >= 26,
    },
    {
        "id": "through_the_fog",
        "name": "Through the Fog",
        "description": "Come out the other side of a depression",
        "check": lambda life: (
            "was_depressed" in life["character"]["flags"]
            and "depressed" not in life["character"]["flags"]
        ),
    },
    {
        "id": "hive_mind",
        "name": "Hive Mind",
        "description": "Three unanimous decisions in a row (3+ voters)",
        "check": lambda life: life["unanimous_run"] >= 3,
    },
    {
        "id": "fates_plaything",
        "name": "Fate's Plaything",
        "description": "Let fate decide ten times",
        "check": lambda life: life["fate"] >= 10,
    },
    {
        "id": "happily_ever_after",
        "name": "Happily Ever After",
        "description": "Still married at 80",
        "check": lambda life: (
            life["character"]["partner"] == "married" and life["character"]["age"] >= 80
        ),
    },
    # Partners at once: the main partner plus lovers (engine/partner.py).
    {
        "id": "spinning_plates",
        "name": "Spinning Plates",
        "description": "Have three partners at once",
        "check": lambda life: (
            (life["character"]["partner"] != "single") + life["character"]["lovers"] >= 3
        ),
    },
    {
        "id": "the_harem",
        "name": "The Harem",
        "description": "Have five partners at once",
        "check": lambda life: (
            (life["character"]["partner"] != "single") + life["character"]["lovers"] >= 5
        ),
    },
    {
        "id": "took_it_to_the_grave",
        "name": "Took It to the Grave",
        "description": "Die with a secret lover nobody found out about",
        "check": lambda life: (
            life["died"]
            and life["character"]["partner"] != "single"
            and life["character"]["lovers"] >= 1
            and "open_relationship" not in life["character"]["flags"]
        ),
    },
    {
        "id": "full_house",
        "name": "Full House",
        "description": "Have four children",
        "check": lambda life: life["character"]["children"] >= 4,
    },
    {
        "id": "zookeeper",
        "name": "Zookeeper",
        "description": "Have three pets at once",
        "check": lambda life: life["character"]["pets"] >= 3,
    },
    {
        "id": "friends_forever",
        "name": "Friends Forever",
        "description": "Still have your best friend at 75",
        "check": lambda life: (
            "best_friend" in life["character"]["flags"] and life["character"]["age"] >= 75
        ),
    },
    {
        "id": "creature_of_the_night",
        "name": "Creature of the Night",
        "description": "Reach 100 as a vampire",
        "check": lambda life: (
            life["character"]["form"] == "vampire" and life["character"]["age"] >= 100
        ),
    },
    {
        "id": "frog_prince",
        "name": "Kiss and Make Up",
        "description": "Turn back into a human after being a frog",
        "check": lambda life: (
            life["character"]["form"] == "human" and "was_frog" in life["character"]["flags"]
        ),
    },
    {
        "id": "rest_in_paperwork",
        "name": "Rest in Paperwork",
        "description": "Turn back into a human after being a ghost",
        "check": lambda life: (
            life["character"]["form"] == "human" and "was_ghost" in life["character"]["flags"]
        ),
    },
    {
        "id": "warranty_void",
        "name": "Warranty Void",
        "description": "Turn back into a human after being a robot",
        "check": lambda life: (
            life["character"]["form"] == "human" and "was_robot" in life["character"]["flags"]
        ),
    },
    {
        "id": "off_the_lawn",
        "name": "Off the Lawn",
        "description": "Turn back into a human after being a garden gnome",
        "check": lambda life: (
            life["character"]["form"] == "human" and "was_gnome" in life["character"]["flags"]
        ),
    },
    {
        "id": "out_of_the_frame",
        "name": "Out of the Frame",
        "description": "Turn back into a human after being a portrait",
        "check": lambda life: (
            life["character"]["form"] == "human" and "was_portrait" in life["character"]["flags"]
        ),
    },
    {
        "id": "shapeshifter",
        "name": "Shapeshifter",
        "description": "Be two different creatures in one life",
        "check": lambda life: (
            sum(flag.startswith("was_") for flag in life["character"]["flags"]) >= 2
        ),
    },
    {
        "id": "living_legend",
        "name": "Living Legend",
        "description": "Reach the age of 80",
        "check": lambda life: life["character"]["age"] >= 80,
    },
    {
        "id": "bucket_list",
        "name": "Bucket List",
        "description": f"Tick off {BUCKET_DREAMS_TO_GET_ACHIEVEMENT} bucket-list dreams in old age",
        "check": lambda life: (
            sum(flag.startswith("bucket_") for flag in life["character"]["flags"])
            >= BUCKET_DREAMS_TO_GET_ACHIEVEMENT
        ),
    },
    {
        "id": "gone_too_soon",
        "name": "Gone Too Soon",
        "description": "Die before turning 25",
        "check": lambda life: life["died"] and life["character"]["age"] < 25,
    },
    {
        "id": "mutant",
        "name": "Mutant",
        "description": "Gain a mutation",
        "check": lambda life: any(f.startswith("mut_") for f in life["character"]["flags"]),
    },
    {
        "id": "abomination",
        "name": "Abomination",
        "description": "Have four mutations at once",
        "check": lambda life: sum(f.startswith("mut_") for f in life["character"]["flags"]) >= 4,
    },
    {
        "id": "pillar_of_the_community",
        "name": "Pillar of the Community",
        "description": "Be Honoured by a faction (standing 10)",
        "check": lambda life: max(life["reputation"].values()) >= 10,
    },
    {
        "id": "public_enemy",
        "name": "Public Enemy",
        "description": "Be hated by two factions at once",
        "check": lambda life: sum(v <= -4 for v in life["reputation"].values()) >= 2,
    },
    {
        "id": "fresh_ways_to_go",
        "name": "A Fresh Way to Go",
        "description": "Die in a way no earlier life in this game has",
        "check": lambda life: life["new_death"],
    },
    {
        "id": "history_repeats",
        "name": "History Repeats Itself",
        "description": "Die exactly the same way as the life before",
        "check": lambda life: life["same_death"],
    },
    {
        "id": "tantrum_spiral",
        "name": "Tantrum Spiral",
        "description": "Have three stress meltdowns in one week",
        "check": lambda life: life["meltdown_spiral"] >= 3,
    },
    {
        "id": "pressure_cooker",
        "name": "Pressure Cooker",
        "description": "Have ten stress meltdowns in one life",
        "check": lambda life: life["meltdowns"] >= 10,
    },
    {
        "id": "dreams_come_true",
        "name": "Dreams Come True",
        "description": "Get thirty things you wanted in one life",
        "check": lambda life: life["wishes"]["granted"] >= 30,
    },
    {
        "id": "fearless",
        "name": "Fearless",
        "description": "Conquer thirty fears in one life",
        "check": lambda life: life["wishes"]["conquered"] >= 30,
    },
    {
        "id": "living_nightmare",
        "name": "Living Nightmare",
        "description": "Have five worst fears come true in one life",
        "check": lambda life: life["wishes"]["came_true"] >= 5,
    },
    {
        "id": "legendary_artisan",
        "name": "Legendary Artisan",
        "description": "Make an artefact in a strange mood",
        "check": lambda life: any(
            f.startswith("item_artefact_") for f in life["character"]["flags"]
        ),
    },
    {
        "id": "the_mood_took_them",
        "name": "The Mood Took Them",
        "description": "Go mad when a strange mood fails",
        "check": lambda life: "gone_mad" in life["character"]["flags"],
    },
    {
        "id": "naturalised",
        "name": "Naturalised",
        "description": "Become a citizen of Flumpania",
        "check": lambda life: "flumpanian_citizen" in life["character"]["flags"],
    },
    {
        "id": "back_through_the_coats",
        "name": "Back Through the Coats",
        "description": "Find the way out of Lintwold",
        "check": lambda life: "escaped_lintwold" in life["character"]["flags"],
    },
    {
        "id": "got_away_with_it",
        "name": "Got Away With It",
        "description": "Survive the last day of a chase without giving the loot back",
        "check": lambda life: "escaped_a_chase" in life["character"]["flags"],
    },
    {
        "id": "goddess_favourite",
        "name": "Teacher's Pet",
        "description": "Become Grizelda's favourite",
        "check": lambda life: "goddess_favourite" in life["character"]["flags"],
    },
    {
        "id": "thrice_smashed",
        "name": "Thrice Smashed",
        "description": "Smash Grizelda's altar three times",
        "check": lambda life: "goddess_darkness" in life["character"]["flags"],
    },
    {
        "id": "where_is_the_pet",
        "name": "Where Did the Pet Go?",
        "description": "Offer a pet at Grizelda's altar",
        "check": lambda life: "offered_a_pet" in life["character"]["flags"],
    },
    {
        "id": "most_wanted",
        "name": "Most Wanted",
        "description": f"Be wanted by {HUNTERS_TO_GET_MOST_WANTED} hunters at once",
        "check": lambda life: (
            sum(f.startswith("wanted_") for f in life["character"]["flags"])
            >= HUNTERS_TO_GET_MOST_WANTED
        ),
    },
    {
        "id": "took_the_stick",
        "name": "Took the Stick",
        "description": "Beat the shopkeeper and take his stick",
        "check": lambda life: "item_shopkeepers_stick" in life["character"]["flags"],
    },
    {
        "id": "goose_king",
        "name": "Goose King",
        "description": "Win single combat with the geese",
        "check": lambda life: "item_goose_crown" in life["character"]["flags"],
    },
    {
        "id": "a_demon_moved_in",
        "name": "A Demon Moved In",
        "description": "Get stuck in a rut long enough for Pib to move in",
        "check": lambda life: "met_pib" in life["character"]["flags"],
    },
    {
        "id": "exorcist",
        "name": "Exorcist",
        "description": "Get rid of Pib yourself",
        "check": lambda life: "banished_pib" in life["character"]["flags"],
    },
    {
        "id": "not_today",
        "name": "Not Today",
        "description": "Cheat death with the Phoenix Amulet",
        "check": lambda life: "cheated_death" in life["character"]["flags"],
    },
    {
        "id": "took_a_bullet",
        "name": "Took a Bullet for You",
        "description": "Have your henchperson die in your place",
        "check": lambda life: "hench_died_for_you" in life["character"]["flags"],
    },
    {
        "id": "everything_is_fine",
        "name": "Everything Is Fine",
        "description": "Have two spreading disasters at once",
        "check": lambda life: "had_two_disasters" in life["character"]["flags"],
    },
    {
        "id": "sold_at_the_top",
        "name": "Sold at the Top",
        "description": "Take out a risky investment worth twice what you put in",
        "check": lambda life: "sold_at_the_top" in life["character"]["flags"],
    },
    {
        "id": "snail_kingdom",
        "name": "Snail Kingdom",
        "description": "Let the snails take over",
        "check": lambda life: "ruled_by_snails" in life["character"]["flags"],
    },
    {
        "id": "path_committee_top",
        "name": "Chain of Office",
        "description": "Reach the top of the committee path",
        "check": lambda life: "path_committee_top" in life["character"]["flags"],
    },
    {
        "id": "path_crime_top",
        "name": "The Guv'nor",
        "description": "Reach the top of the van path",
        "check": lambda life: "path_crime_top" in life["character"]["flags"],
    },
    {
        "id": "path_llama_top",
        "name": "Keeper of the Bell",
        "description": "Reach the top of the llama path",
        "check": lambda life: "path_llama_top" in life["character"]["flags"],
    },
    {
        "id": "path_stage_top",
        "name": "Top of the Bill",
        "description": "Reach the top of the stage path",
        "check": lambda life: "path_stage_top" in life["character"]["flags"],
    },
    {
        "id": "master_thief",
        "name": "Master Thief",
        "description": "Pull off the heist",
        "check": lambda life: "heist_pulled_off" in life["character"]["flags"],
    },
    {
        "id": "councillor",
        "name": "Councillor",
        "description": "Win a seat on the council",
        "check": lambda life: "elected_councillor" in life["character"]["flags"],
    },
    {
        "id": "a_lifes_work",
        "name": "A Life's Work",
        "description": "Fulfil the ambition the channel picked",
        "check": lambda life: any(
            flag.startswith(FULFILLED_PREFIX) for flag in life["character"]["flags"]
        ),
    },
    {
        "id": "case_closed",
        "name": "Case Closed",
        "description": "Solve the mystery that puzzled the police",
        "check": lambda life: "mystery_solved" in life["character"]["flags"],
    },
    {
        "id": "they_walk_among_us",
        "name": "They Walk Among Us",
        "description": "Spot who has been swapped for an alien",
        "check": lambda life: "impostor_unmasked" in life["character"]["flags"],
    },
    {
        "id": "x_marks_the_spot",
        "name": "X Marks the Spot",
        "description": "Dig up the buried treasure",
        "check": lambda life: "treasure_found" in life["character"]["flags"],
    },
    {
        "id": "good_manners",
        "name": "Good Manners",
        "description": "Join the Order of the Left Spoon",
        "check": lambda life: "society_member" in life["character"]["flags"],
    },
    {
        "id": "lanyard_of_power",
        "name": "The Lanyard",
        "description": "Get taken on by the council you went in to spy on",
        "check": lambda life: "member_council" in life["character"]["flags"],
    },
    {
        "id": "chief_of_the_street",
        "name": "Chief of the Street",
        "description": "Win the war with the neighbours",
        "check": lambda life: "member_neighbours" in life["character"]["flags"],
    },
    {
        "id": "of_the_household",
        "name": "Of the Household",
        "description": "Be welcomed into a vampire household",
        "check": lambda life: "member_vampires" in life["character"]["flags"],
    },
    {
        "id": "his_excellency",
        "name": "Ambassador to the Pond",
        "description": "Speak for the frogs",
        "check": lambda life: "member_frogs" in life["character"]["flags"],
    },
    {
        "id": "of_the_flock",
        "name": "Of the Flock",
        "description": "Belong to the Lesser Llama",
        "check": lambda life: "member_cult" in life["character"]["flags"],
    },
    {
        "id": "good_judge",
        "name": "A Good Judge of Hats",
        "description": "Be right about the charming stranger",
        "check": lambda life: "read_mr_sterling" in life["character"]["flags"],
    },
    {
        "id": "man_of_your_word",
        "name": "As Good as Your Word",
        "description": "Win the wager over the hedge",
        "check": lambda life: "wager_won" in life["character"]["flags"],
    },
    {
        "id": "the_quiet",
        "name": "Nobody's Been Anywhere",
        "description": "Be there when the town goes quiet",
        "check": lambda life: "quiet_town_over" in life["character"]["flags"],
    },
    {
        "id": "lord_of_the_manor",
        "name": "Lord of the Manor",
        "description": "Settle the inherited manor and its ghost",
        "check": lambda life: "manor_settled" in life["character"]["flags"],
    },
    {
        "id": "galactic_diplomat",
        "name": "Galactic Diplomat",
        "description": "End the war between the street and the aliens in peace",
        "check": lambda life: "war_peace" in life["character"]["flags"],
    },
    {
        "id": "maximum_points",
        "name": "Maximum Points",
        "description": "Win the Little Bracing Song Contest",
        "check": lambda life: "won_song_contest" in life["character"]["flags"],
    },
    {
        "id": "nil_points",
        "name": "Nil Points",
        "description": "Get nothing at all from the public at the Song Contest",
        "check": lambda life: "song_nil_points" in life["character"]["flags"],
    },
    {
        "id": "middle_of_nowhere",
        "name": "The Middle of Nowhere",
        "description": "Reach the middle of the old ring road roundabout",
        "check": lambda life: "reached_the_middle" in life["character"]["flags"],
    },
    {
        "id": "first_class_post",
        "name": "First-Class Post",
        "description": "Bring Doreen and Mr Pemberton together, one letter at a time",
        "check": lambda life: "street_romance" in life["character"]["flags"],
    },
    {
        "id": "white_goods",
        "name": "White Goods, White Horses",
        "description": "See the sea with your kitchen",
        "check": lambda life: "saw_the_sea" in life["character"]["flags"],
    },
    {
        "id": "last_exit",
        "name": "Last Exit",
        "description": "Find your way home from Galactic Services",
        "check": lambda life: "escaped_galactic_services" in life["character"]["flags"],
    },
    {
        "id": "back_from_the_eighties",
        "name": "Back from the Eighties",
        "description": "Find your way home from 1987",
        "check": lambda life: "escaped_1987" in life["character"]["flags"],
    },
    {
        "id": "time_served",
        "name": "Time Served",
        "description": "Leave Little Bracing Open Prison the honest way",
        "check": lambda life: "served_time" in life["character"]["flags"],
    },
    {
        "id": "handrail_and_all",
        "name": "Handrail and All",
        "description": "Tunnel out of Little Bracing Open Prison",
        "check": lambda life: "tunnelled_out" in life["character"]["flags"],
    },
    {
        "id": "keeper_of_the_bread",
        "name": "Keeper of the Bread",
        "description": "Be knighted by the Goose King",
        "check": lambda life: "goose_bread_keeper" in life["character"]["flags"],
    },
    {
        "id": "seat_of_power",
        "name": "Seat of Power",
        "description": "Become a minister at Muddle Junction",
        "check": lambda life: "junction_minister" in life["character"]["flags"],
    },
    {
        "id": "dry_land",
        "name": "Dry Land",
        "description": "Get off the SS Second Helping",
        "check": lambda life: "left_the_cruise" in life["character"]["flags"],
    },
    {
        "id": "in_triplicate",
        "name": "In Triplicate",
        "description": "Get out of Sub-Basement 9",
        "check": lambda life: "left_sub_basement" in life["character"]["flags"],
    },
    {
        "id": "small_hero",
        "name": "Small Hero",
        "description": "Stand up for Thimbledown against the wasps",
        "check": lambda life: "thimbledown_hero" in life["character"]["flags"],
    },
    {
        "id": "light_fantastic",
        "name": "Tripped the Light Fantastic",
        "description": "Meet the Grand Cap and find the way back",
        "check": lambda life: "met_the_grand_cap" in life["character"]["flags"],
    },
]

ACHIEVEMENTS_BY_ID = {a["id"]: a for a in ACHIEVEMENTS}


def _partners(life: dict[str, Any]) -> int:
    character = life["character"]
    return (character["partner"] != "single") + character.get("lovers", 0)


def _stat(name: str, goal: int) -> Callable[[dict[str, Any]], tuple[int, int]]:
    return lambda life: (life["character"][name], goal)


# How close the life is to an achievement it hasn't earned yet, shown in
# /achievements: {id: life summary -> (now, goal)}. Only for the ones
# with a number to count towards.
PROGRESS: dict[str, Callable[[dict[str, Any]], tuple[int, int]]] = {
    "born_lucky": lambda life: (life["hot_streak"], 3),
    "money_bags": _stat("money", 2000),
    "social_butterfly": _stat("social", 90),
    "peak_fitness": _stat("fitness", 80),
    "big_brain": _stat("intelligence", 90),
    "living_the_dream": _stat("happiness", 90),
    "corner_office": _stat("income", 25),
    "hopeless_romantic": lambda life: (life["categories"]["dating_disasters"], 3),
    "seen_it_all": lambda life: (len(life["categories"]), 26),
    "hive_mind": lambda life: (life["unanimous_run"], 3),
    "fates_plaything": lambda life: (life["fate"], 10),
    "full_house": _stat("children", 4),
    "zookeeper": _stat("pets", 3),
    "spinning_plates": lambda life: (_partners(life), 3),
    "the_harem": lambda life: (_partners(life), 5),
    "living_legend": _stat("age", 80),
    "bucket_list": lambda life: (
        sum(f.startswith("bucket_") for f in life["character"]["flags"]),
        BUCKET_DREAMS_TO_GET_ACHIEVEMENT,
    ),
    "held_together_with_tape": lambda life: (
        sum(f.startswith(INJURY_PREFIX) for f in life["character"]["flags"]),
        3,
    ),
    "abomination": lambda life: (
        sum(f.startswith("mut_") for f in life["character"]["flags"]),
        4,
    ),
    "pillar_of_the_community": lambda life: (max(life["reputation"].values(), default=0), 10),
    "pressure_cooker": lambda life: (life["meltdowns"], 10),
    "dreams_come_true": lambda life: (life["wishes"]["granted"], 30),
    "fearless": lambda life: (life["wishes"]["conquered"], 30),
    "living_nightmare": lambda life: (life["wishes"]["came_true"], 5),
}


# Hints for the achievements that need finding, shown in /achievements
# until they're earned. Nudges for players, not spoilers.
HINTS: dict[str, str] = {
    "back_from_the_eighties": "Not every door by the loos at the Dog and Duck is a loo",
    "sold_at_the_top": "Put money somewhere lively, and know when to leave",
    "time_served": "Return your deckchairs. Or don't, and be a model prisoner",
    "handrail_and_all": "The gate's open, but where's the dignity in it?",
    "keeper_of_the_bread": "Be very, very good to the geese, and wait for a boat",
    "seat_of_power": "When they say 'all change', believe them. Then stand for something",
    "dry_land": "Win the raffle. Then try to stop winning it",
    "in_triplicate": "Some council lifts have more buttons than floors",
    "small_hero": "Get to know the scientist down the road, and mind the ray",
    "light_fantastic": "Four mushrooms in a ring. One of them hums",
    "master_thief": "Somebody's always got a ridiculous plan. Say yes to the next one",
    "councillor": "The council seat has been held by the same candidate for a very long time",
    "case_closed": "The clues never lie. Check them against every suspect before you point a finger",
    "they_walk_among_us": "Read every day's results. Somebody is odd once too often",
    "x_marks_the_spot": "Look down the back of the sofa. Then read what you find, properly",
    "good_manners": "Count the tuts",
    "lanyard_of_power": "Somebody has to go undercover",
    "chief_of_the_street": "Fall out with everybody first",
    "of_the_household": "Never turn down an invitation",
    "his_excellency": "Pond politics is very damp",
    "of_the_flock": "Follow the llama, be liked for it, and wait for an empty envelope",
    "good_judge": "He'll buy you a tea. Listen to what he does, not what he says",
    "man_of_your_word": "Get to know the man with the telescope, then prove him wrong",
    "the_quiet": "One morning it'll be very quiet. The geese will know",
    "lord_of_the_manor": "Watch the post for a letter from a solicitor",
    "a_lifes_work": "Pick what the life is for at 18, then vote as if you meant it",
    "galactic_diplomat": "Be too enthusiastic about Earth to an alien with a clipboard, then keep the peace",
    "maximum_points": "Say yes to the gold envelope, and be on good terms with everyone who has a phone",
    "nil_points": "Somebody has to get it",
    "middle_of_nowhere": "The library door has a notice about a roundabout",
    "first_class_post": "Get to know both sides of the street, and own a pen",
    "white_goods": "If the kitchen walks out, find your slippers",
    "last_exit": "Never ask an alien where it's really from. Or accept a lift home. Then wait for the shuttle",
    "own_front_door": "Leave your parents' house, then keep an eye out for a flat of your own",
    "peak_fitness": "Train with /activity and keep at it: fitness fades without the gym",
    "with_great_power": "Some spiders are worth getting bitten by",
    "frog_prince": "A kiss can undo what a kiss did",
    "rest_in_paperwork": "Unfinished business needn't be big business",
    "warranty_void": "Big Sue never throws a part away",
    "off_the_lawn": "Win best in show, or meet somebody with butterfingers",
    "out_of_the_frame": "Someone else may fancy a hang",
    "naturalised": "Take the wrong flight and stay long enough to fill in the forms",
    "back_through_the_coats": "There's more at the back of the wardrobe than coats",
    "goddess_favourite": "Somebody keeps leaving flowers on the path in the woods (/activity)",
    "hive_mind": "Agree on everything: three polls in a row with every vote the same",
    "fates_plaything": "Let fate decide, again and again",
}
