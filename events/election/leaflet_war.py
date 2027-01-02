# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   election_campaign_launch [election/campaign_launch.py]: any option except withdraw_quietly (next day)
# Always books:
#   election_hustings [election/hustings.py]: any option (next day)
# --- End of story links ---

# Running for the Council, part three (after election_campaign_launch):
# the leaflet war. Leads to election_hustings.

EVENT = {
    "id": "election_leaflet_war",
    "title": "The Leaflet War",
    "description": (
        "It's leaflet season. Every letterbox in town is a battlefield. The goat's leaflets are a single word, 'BRAMBLE', and a picture of the goat looking into the distance, calm and important.\n\nPeople are keeping them. One man has framed his. You need leaflets, and you need them now."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Flood the town with glossy leaflets",
            "description": "Full colour. Thick paper. Every door, twice.",
            "critical_success": "Your leaflets are so glossy people use them as mirrors. Every house in town has one on the fridge.",
            "success": "Ten thousand leaflets, delivered by teatime. Your face is on every doormat in town.",
            "mild_success": "The leaflets go out, though half of them land in the same three letterboxes.",
            "mild_failure": "The printer gets your face slightly green. People think you're ill. Some send soup.",
            "failure": "A gust of wind takes the lot. The council fines you for littering the whole high street.",
            "critical_failure": "The leaflets blow into the goat's field. The goat eats every one, gets ill, and the council sends you the vet's bill and a stern letter.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-M", "happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"rep": {"council": "-1"}},
            "followup": {"event": "election_hustings", "in_days": 1},
            "failure_followup": {"event": "election_hustings", "in_days": 1},
            "money_lost": {"critical_failure": "-S", "failure": "-S"},
        },
        {
            "label": "Hand-write them, door to door",
            "description": "Personal. Heartfelt. Slow.",
            "critical_success": "Each note is so kind that three people cry on their doorstep and one gives you a cake. Word spreads fast.",
            "success": "Your hand aches, but people love a hand-written note. Several pin yours up next to the goat's.",
            "mild_success": "You get round half the town. The half you reach seems quite keen.",
            "mild_failure": "Your handwriting is so bad people think it's a ransom note. Two ring the police.",
            "failure": "You get bitten by a dog, chased by a cat and lectured by a man about bins. Nobody reads the note.",
            "critical_failure": "You hand-write five hundred leaflets in the rain. They become five hundred blue puddles.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "followup": {"event": "election_hustings", "in_days": 1},
            "failure_followup": {"event": "election_hustings", "in_days": 1},
            "text_variants": [
                {
                    "conditions": {
                        "rep": {
                            "neighbours": {
                                "min": 3,
                            },
                        },
                    },
                    "success": "The street already likes you. They invite you in at every door and your note goes on the fridge, above the goat.",
                    "mild_success": "Friendly faces at most doors, and only one dog.",
                },
                {
                    "conditions": {
                        "rep": {
                            "neighbours": {
                                "max": -3,
                            },
                        },
                    },
                    "success": "Your own street still isn't speaking to you, but a hand-written note softens a few of them.",
                    "mild_success": "Half the doors stay shut. You know which half.",
                    "failure": "The people who tipped over your bins are very pleased to see you, and tip over your leaflets.",
                },
            ],
        },
        {
            "label": "Answer your rival's attack leaflets",
            "description": "Your rival has joined the race just to print leaflets about you.",
            "conditions": {"cast": {"rival": "met"}},
            "critical_success": "Your reply leaflet is so witty that your rival withdraws and moves to the next town for a bit. The goat seems impressed.",
            "success": "You answer every one of your rival's claims, with diagrams. Your rival sulks. The town is on your side.",
            "mild_success": "Your reply is fine. Your rival's second leaflet is worse. It's a draw, and you both feel very clever.",
            "mild_failure": "Your rival answers your answer. You answer that. The town gets tired of both of you. Your rival starts digging.",
            "failure": "Your rival's next leaflet has a photo of you from years ago that you'd hoped was gone. It's out there now.",
            "critical_failure": "Your rival prints your old diary, in full, in colour, and posts it through every door. The town now knows things.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"rival": "-1"}},
            "failure_sets": {"cast": {"rival": "-1"}, "flags": ["election_scandal"]},
            "followup": {"event": "election_hustings", "in_days": 1},
            "failure_followup": {"event": "election_hustings", "in_days": 1},
        },
        {
            "label": "Make goat-proof leaflets",
            "description": "Laminated. Bitter-tasting. Slightly spiky.",
            "critical_success": "The goat tries one, spits it out and looks at you with new respect. The paper calls it 'a turning point'.",
            "success": "Your leaflets survive the goat. People find that oddly reassuring.",
            "mild_success": "Most survive. The goat eats a couple anyway, out of spite, and looks unwell.",
            "mild_failure": "They're so spiky that the postman refuses to deliver them. You do it yourself, carefully.",
            "failure": "The council says laminated leaflets break three recycling rules and one about 'spikes'.",
            "critical_failure": "The bitter coating comes off on everyone's hands. The whole town tastes like your campaign for a week.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "followup": {"event": "election_hustings", "in_days": 1},
            "failure_followup": {"event": "election_hustings", "in_days": 1},
            "text_variants": [
                {
                    "conditions": {"cast": {"mentor": "met"}},
                    "success": "{mentor} shows you a laminating trick from the old days. The leaflets survive the goat, the rain and a toddler.",
                    "failure": "{mentor} insists on a coating that turns out to be very flammable and very against the rules.",
                },
            ],
        },
        {
            "label": "Visit doors after dark",
            "key": "canvass_after_dark_by_invitation",
            "description": "You can only come in if they ask.",
            "critical_failure": "Nobody asks you in. You stand on doorsteps until dawn and leave smoking.",
            "failure": "'Not at this hour,' says every door, and one produces garlic.",
            "mild_failure": "You're invited into one house, by a man who only wants to talk about drains.",
            "mild_success": "A few night owls let you in. It counts.",
            "success": "No candidate has ever visited people who work nights or can't sleep. They're yours.",
            "critical_success": "Every door opens. You're so charming that the whole street asks you in, for ever.",
            "conditions": {
                "form": "vampire",
            },
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["election_endorsed"],
            },
            "followup": {
                "event": "election_hustings",
                "in_days": 1,
            },
            "failure_followup": {
                "event": "election_hustings",
                "in_days": 1,
            },
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
