# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   twilight_marrow_show [twilight/marrow_show.py]: enter_your_marrow, spy_on_dennis_s_marrow on a loss (in 3 to 9 days)
# --- End of story links ---

# The week after the village show: Dennis from number nine can't let the marrows lie.

EVENT = {
    "id": "twilight_marrow_rematch",
    "stages": ["senior"],
    "once": True,
    "after": [
        {
            "event": "twilight_marrow_show",
            "option": "enter_your_marrow",
            "outcome": "loss",
            "in_days": [3, 9],
        },
        {
            "event": "twilight_marrow_show",
            "option": "spy_on_dennis_s_marrow",
            "outcome": "loss",
            "in_days": [3, 9],
        },
    ],
    "title": "Dennis and the Marrow",
    "description": "There's a knock. It's Dennis from number nine, holding the last of his marrow in a tea cosy. 'About the show,' he says. 'I've been thinking. Next year's seeds are in my pocket. So is a proposal.'",
    "options": [
        {
            "label": "Join forces with Dennis",
            "description": "Two sheds, one super-marrow.",
            "critical_success": "You pool your secrets: tea, soft jazz and your late-night pep talks. The seedling is already the size of a boot. Friends at last.",
            "success": "You shake on it over the seed tray. It turns out Dennis is very good company when he isn't winning.",
            "mild_success": "You agree to share the jazz records, but not the fertiliser. It's a start.",
            "mild_failure": "You can't agree on whose name goes first on the label. He takes his cosy home.",
            "failure": "He only wanted your seeds. He has them now, and a head start.",
            "critical_failure": "The joint seedling is named Dennis. Just Dennis.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
        },
        {
            "label": "Challenge him to a weigh-off",
            "description": "Bathroom scales on the front lawn, at dawn.",
            "critical_success": "Your courgettes, carried in a sack, outweigh everything he owns. The street declares you champion of the lawn.",
            "success": "Your spare marrow tips the scales by one ounce. Sweet, small, perfect revenge.",
            "mild_success": "A draw. You both claim it.",
            "mild_failure": "The scales are his. You have doubts about the scales.",
            "failure": "He wins, on your own lawn, in front of the postie.",
            "critical_failure": "You lift the marrow wrong and your back announces its retirement.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S"},
            "critical_failure_effects": {"health": -35, "fitness": -20},
        },
        {
            "label": "Offer him a jar of something",
            "description": "Peace, in chutney form.",
            "critical_success": "Dennis tastes it, goes quiet and admits it beats any marrow he ever grew. He tells everyone. Everyone.",
            "success": "He takes the jar with real dignity and returns it washed, which round here is love.",
            "mild_success": "He takes the jar and asks what's in it. Twice.",
            "mild_failure": "He thinks you're giving him your leftovers. You were.",
            "failure": "The lid sticks. You both wrestle with it in a very long silence.",
            "critical_failure": "The jar has fermented. It goes off in your hands on his doorstep like a small cannon, and the lid gets there first. Dennis takes his hat off.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-M"},
            "deadly": "Taken out by an exploding jar of chutney",
        },
        {
            "label": "Say your marrow days are over",
            "description": "Retire undefeated-ish.",
            "critical_success": "Dennis removes his cap. 'A legend,' he says, and means it. You sleep wonderfully.",
            "success": "You hang up your watering can and enjoy a summer without measuring anything.",
            "mild_success": "You retire, but keep one small seed in a drawer, just in case.",
            "mild_failure": "Dennis says that's what a loser would say, and leaves whistling.",
            "failure": "You miss it at once. You find yourself measuring a turnip.",
            "critical_failure": "Dennis tells the whole village you forfeited. There is a certificate.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
    ],
}
