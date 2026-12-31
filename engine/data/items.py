"""
How much each keepsake or purchase is worth, for cards that take one away
("-item_any" in a card's sets, engine/items.py): the least valuable one
goes first. Listed from least to most valuable; a new item goes in at
the place it belongs (a test fails when an "item_" trait is missing).
"""

TAKE_ANY_ITEM_FLAG = "item_any"

ITEMS_LEAST_VALUABLE_FIRST: list[str] = [
    "item_napping_trophy",
    "item_top_hat",
    "item_show_rosette",
    "item_signed_helmet",
    "item_florian_apron",
    "item_nans_costume",
    "item_alien_loyalty_card",
    "item_shopkeepers_stick",
    "forever_warm_pebble",
    "item_frog_ring",
    "item_fridge_lifters_belt",
    "item_goose_crown",
    "item_season_ticket",
    "item_bicycle",
    "item_metal_detector",
    "item_fish_tank",
    "item_leaf_blower_jetpack",
    "item_artefact_baffling",
    "item_artefact_cake",
    "item_artefact_bone_flute",
    "item_artefact_lute",
    "item_artefact_orrery",
    "item_artefact_hair_tapestry",
    "item_artefact_armour",
    "item_artefact_tooth_throne",
    "item_artefact_crown",
    "item_crown_of_uncle_desmond",
    "item_golden_turnip",
    "item_deaths_silver_token",
    "item_cupids_charm",
    "item_gaming_pc",
    "item_gym",
    "item_kitchen",
    "item_telescope",
    "item_greenhouse",
    "item_piano",
    "item_camper_van",
    "item_saucer",
    "item_turbo_scooter",
    "item_hot_tub",
    "item_ever_glowing_teapot",
    "item_golden_idol",
    "item_uncle_rons_caravan",
    "item_car",
    "item_never_quite_dark_star",
    "item_flask_of_hindsight",
    "item_sad_moons_second_thought",
    "item_phoenix_amulet",
]

# "-artefact_any" in a card's sets gives away a strange mood artefact.
TAKE_ANY_ARTEFACT_FLAG = "artefact_any"
ARTEFACT_PREFIX = "item_artefact_"
