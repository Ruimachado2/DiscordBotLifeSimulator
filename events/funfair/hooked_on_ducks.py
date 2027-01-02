# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fair_admiral_requirements [funfair/admiral_requirements.py]: go_for_the_old_duck on extreme success (in 2 to 5 days), if its conditions hold
# --- End of story links ---

# Hooked on Ducks

EVENT = {
    "id": "fair_hooked_on_ducks",
    "once": True,
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Hooked on Ducks",
    "description": (
        "The hook-a-duck stall promises that every duck is a winner. One duck at the back has "
        "been going round since 1987 and has never been caught. It is looking at you."
    ),
    "options": [
        {
            "label": "Go for the old duck",
            "description": "Ignore the easy ones.",
            "critical_success": "You hook the famous old duck. The stallholder takes off her hat and hands you a goldfish called Admiral, who has been waiting for a worthy owner.",
            "success": "You catch the old duck. The whole queue applauds and you walk off with a stuffed banana the size of a canoe.",
            "mild_success": "You get the old duck halfway out before it wriggles free. The stallholder gives you a small whistle for nerve.",
            "mild_failure": "The duck ducks. You win a plastic ring from a different, lesser duck.",
            "failure": "You lean too far and put your whole arm in the trough. The old duck floats past, unmoved.",
            "critical_failure": "You fall in head first and the old duck sits on you. Eight inches of water turns out to be plenty. The duck wins.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "-XS", "happiness": "+M"},
            "critical_success_sets": {"pets": "+1"},
            "failure_sets": {"flags": ["mood_soggy"]},
            "deadly": "Drowned in the hook-a-duck trough",
        },
        {
            "label": "Take the nearest duck",
            "description": "A winner is a winner.",
            "critical_success": "Underneath your duck is the golden sticker. The stallholder weeps and gives you the top shelf.",
            "success": "You win a blow-up hammer. It makes you far happier than it should.",
            "mild_success": "You win a pencil with a troll on it. It's a good pencil.",
            "mild_failure": "Your duck's prize is another go, and the other go's prize is nothing.",
            "failure": "Your duck has no sticker at all. The stallholder says that's never happened, in a voice that says it happens hourly.",
            "critical_failure": "The duck squirts you in the eye. A crowd of small children finds this the best thing at the fair.",
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
        },
        {
            "label": "Cheer on a stranger",
            "description": "Stand by and offer advice.",
            "critical_success": "Your coaching wins a small girl the giant banana. Her whole family adopts you for the afternoon.",
            "success": "Your tips work. The stranger shakes your hand and calls you the Duck Sage.",
            "mild_success": "The stranger catches something small and nods politely at you.",
            "mild_failure": "Your advice is ignored, and the stranger does far better without it.",
            "failure": "You shout 'left!' and they go left, into the candyfloss queue.",
            "critical_failure": "The stranger is the stallholder's husband, who has run this stall for thirty years. He explains ducks to you for an hour.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+S"},
        },
    ],
}
