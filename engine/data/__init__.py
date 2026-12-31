"""
The engine's data: numbers and lists you edit to change the game,
with no rules in them.

    constants.py     every tuning number (stats, rewards, costs, stages,
                     voting, tokens, scores)
    achievements.py  achievements and how they are earned
    forms.py         human, werewolf, vampire, frog, zombie, miniature,
                    ghost, robot, gnome, portrait
    traits.py        flags that give a lasting bonus to some rolls
    tokens.py        personal tokens, favour, and the blessings and curses
    factions.py      the factions, and what their standings are called
    memberships.py   faction stories, and the memberships they can end in
    moodlets.py      moods (mood_ flags) that wear off after a few days
    experiences.py   life experiences: things that happened (learning to
                     drive...), a record cards can check
    past.py          the words cards use to ask how an earlier event went
                     (win, big_win, loss...)
    mutations.py     mut_ flags: traits that stack and add their own option
    personality.py   the personality scales each life rolls
    cast.py          the recurring cast: a rival, a neighbour, a mentor, an ex
    witch.py         the witch's stolen powers: the frog option and strangers
    portraits.py     characters an admin can give a picture, and how a card
                     features them
    places.py        home, and the places cards send the character to
    ambitions.py     life ambitions: their steps and rewards
    consequences.py  words and scores for showing which choices mattered
    crossovers.py    systems meeting: two states that change rolls and
                     draws together, and what people react to
    hedge_war.py     the bin war: what battles and weapons are worth
    song_contest.py  the song contest's juries, and what standing is worth
    wishes.py        the wants and fears a character can have
    town_stories.py  the impostor, the treasure map, the Order, the charming
                     stranger and the wager: answers, clues and numbers
    mystery.py       the town mystery: the cases, the suspects and the clues
    twilight.py      health scares in old age
    mishaps.py       freak mishaps: sudden silly deaths on any night
    disasters.py     spreading disasters: fire, flood, snails and rumours
    wanted.py        who can be hunting the character
    demon.py         Pib the mischievous demon: his pranks and odds
    henchperson.py   the hired help: names, loyalty and costs
    items.py         shop items ranked, for when one is lost
    phoenix_amulet.py
                     the Phoenix Amulet, and how its owner comes back
    omens.py         omens: random ones and the dates that always have one
    crazy_days.py    dates with extra polls, and the chance of a random one
    seasons.py       times of year that make some categories likelier
    names.py         names for people and pets, and placeholder fallbacks
    epitaphs.py      epitaphs the community chooses from when a life ends
    emojis.py        every emoji the code prints, by what it means
    emoji_alternatives.py  emojis considered and not picked, shown in
                     docs/emoji_list.md (the game never reads it)

The event cards themselves are in the events/ folder.
"""
