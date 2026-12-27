"""
Freak mishaps: the silly, sudden ends that can come out of nowhere on
any night of a life (engine/mishaps.py). Each one is a new way to die
for the death collection. The chances are in constants.py (MISHAP_*).
"""

# {the death: how it nearly happened the first time}. The first strike is
# only a close shave; the same thing comes back for the second.
MISHAPS = {
    "Hit by a piano being winched into a flat. It was slightly out of tune": "a piano being winched into a flat came down half a step behind {who}. It landed on a chord",
    "Choked on a grape while laughing at their own joke": "a grape went down the wrong way, and a stranger on the bus thumped {who} on the back just in time",
    "Hit by a garden gnome dropped by a passing seagull": "a seagull dropped a garden gnome, and it missed {who} by a whisker",
    "Struck by a frozen chicken that fell off a passing plane": "a frozen chicken fell out of a clear sky and went through the bench {who} had just left",
    "Sat on by a very large and very sleepy cow": "a very large and very sleepy cow sat down exactly where {who} had been standing",
    "Tripped over the cat at the top of the stairs. The cat was fine": "{who} tripped over the cat at the top of the stairs and caught the banister with one finger",
    "Carried off by an unusually ambitious kite": "an ambitious kite lifted {who} clean off the ground, then changed its mind",
    "Stepped on a rake, then another rake, then a third rake": "{who} stepped on a rake, then another rake, and stopped one short of the third",
    "Electrocuted by a toaster that had finally had enough": "the toaster threw a blue spark the length of the kitchen. It missed {who}. It looked sorry it had",
    "Lost a staring contest with a swan, then lost everything else": "{who} looked away from a swan just in time. It's still looking",
    "Fell asleep in a deckchair and was folded up for winter": "{who} woke up in a deckchair as somebody began to fold it",
    "Buried under an avalanche of unread post": "the unread post gave way, and {who} got out from under it with a second to spare",
    "Crushed by a vending machine while shaking it for a stuck chocolate bar": "a vending machine rocked forward as {who} shook it, thought about it, and rocked back",
    "Walked into a lamp post while reading their horoscope, which said 'Watch out'": "{who}'s horoscope said 'Watch out'. {who} looked up, and there was the lamp post",
    "Sneezed so hard they fell off a pier": "{who} sneezed so hard on the pier that only the railing was left to discuss it with",
    "Mistook a bottle of drain cleaner for lemonade in the dark": "{who} got as far as pouring a glass of drain cleaner in the dark before noticing that the glass had gone",
    "Hit by a meteorite the size of a satsuma. The odds were astronomical": "a meteorite the size of a satsuma went through {who}'s hat. {who} was holding it at the time",
    "Swallowed by a sinkhole that opened in the car park at the big shop": "a sinkhole opened in the car park at the big shop, one space along from {who}",
    "Pecked to death by a gang of geese outside the library": "a gang of geese had {who} up against the library wall, and then, for some reason, let {who} go",
    "Fell into a vat of jam at the summer fair": "{who} went into the jam at the summer fair up to one elbow, and was pulled out by the vicar",
    "Ran with scissors. Everyone had warned them": "{who} ran with scissors, tripped, and pinned their own sleeve to a tree",
    "Trampled by a stampede at the January sales": "the January sales opened early, and {who} got behind a pillar just in time",
}

# The flag of a character who has had a close shave and hasn't shaken it off.
CLOSE_SHAVE_FLAG = "on_borrowed_time"

# The card booked for the day after a close shave: the chance to put it right.
CLOSE_SHAVE_CARD = "shave_morning_after"
