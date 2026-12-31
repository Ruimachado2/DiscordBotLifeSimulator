"""
The War of the Wheelie Bins: the faction story against the neighbours. It only
starts when the street can't stand the character (engine/memberships.py books
the first card), and winning it makes them Chief of the Street
(member_neighbours). One playthrough is twelve cards, in this order:

    battle_first_blood    the petty slight (you can walk away)
    battle_declaration    war is declared, laminated
    battle_allies         who's on your side (battle_ally_*)
    battle_arsenal        arming up
    battle_dawn_raid      your first raid (battle_trophy)
    battle_gnome_night    theirs
    battle_leak           somebody's been talking (battle_double_agent)
    battle_counter_attack the bins advance (battle_overrun on a failure)
    battle_siege          shut in your own house
    battle_great_battle   the big one (battle_won, battle_hero)
    battle_summit         the street meets
    battle_chief, battle_truce or battle_surrender: the endings

battle_member_duties is drawn now and then while the character is Chief.
Battles won and lost and the weapon sway the summit, and a weapon helps
the battles it suits (engine/hedge_war.py).

Every ending, and nothing else, clears the battle_ flags.
"""
