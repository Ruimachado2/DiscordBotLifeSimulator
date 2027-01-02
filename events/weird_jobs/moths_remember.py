# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_moth_lighthouse [weird_jobs/moth_lighthouse.py]: keep_the_light_burning_all_night, go_out_into_the_fog_to_guide_them on a win (in 5 to 14 days)
# --- End of story links ---

# Follows getting the moths home (job_moth_lighthouse).

EVENT = {
    "id": "job_moths_remember",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "The Moths Remember",
    "description": "Moths have been visiting your porch light. Every night since the fog, there have been a few more. Tonight there's a group of three hundred, with a very old one at the front holding what looks like a scroll made of jumper.",
    "after": [
        {
            "event": "job_moth_lighthouse",
            "option": "keep_the_light_burning_all_night",
            "outcome": "win",
            "in_days": [5, 14],
        },
        {
            "event": "job_moth_lighthouse",
            "option": "go_out_into_the_fog_to_guide_them",
            "outcome": "win",
            "in_days": [5, 14],
        },
    ],
    "options": [
        {
            "label": "Accept the honour",
            "description": "Stand very still in your slippers.",
            "critical_success": "They settle on you as a living cloak and you are named Friend of the Flight. Your jumpers will never be touched again.",
            "success": "The old moth bows. You are given a button, which is clearly a great deal of money to a moth.",
            "mild_success": "The ceremony is long and very quiet. You think you were thanked.",
            "mild_failure": "You sneeze. They begin again from the start.",
            "failure": "The scroll is a bill for the fog.",
            "critical_failure": "The honour is that they are all staying.",
            "effects": {"happiness": "+L"},
            "checks": {"happiness": 1},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Offer them an old jumper",
            "description": "A thank-you for the thank-you.",
            "critical_success": "They eat it in the shape of your initials. It is the finest thing anyone has made of your laundry.",
            "success": "A feast. They leave one sleeve for you, to be polite.",
            "mild_success": "They're polite about it, but it's mostly polyester.",
            "mild_failure": "They choose a different jumper, the good one.",
            "failure": "Word gets round. There are now three thousand moths.",
            "critical_failure": "They eat the jumper you have on.",
            "effects": {"social": "+S", "happiness": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"happiness": "-S", "stress": "+XS"},
        },
        {
            "label": "Switch off the porch light",
            "description": "It's late, even for moths.",
            "critical_success": "They understand, leave the scroll on the step and drift home. It makes a lovely scarf.",
            "success": "They go, in an orderly way, and you sleep very well.",
            "mild_success": "They wait in the dark a bit, then go.",
            "mild_failure": "They find the kitchen light.",
            "failure": "The old moth taps the window all night.",
            "critical_failure": "They think the lighthouse has gone out and get lost in your house.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
