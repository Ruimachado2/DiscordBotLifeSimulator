# Professional Mattress Tester

EVENT = {
    "id": "job_mattress_tester",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Professional Mattress Tester",
    "description": (
        "Snoozeworth Beds Ltd. has hired you as their new Senior Mattress Tester. Your job is to sleep. Professionally. In a shop window. While customers watch.\n\nOn your first day, a supervisor with a clipboard, named Nigel, tells you that the last tester 'simply wasn't sleepy enough'."
    ),
    "options": [
        {
            "label": "Sleep with total commitment",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "net_apostrophe_crusade"}]},
                    "success": "Nigel looks up from his clipboard. 'Actually,' he says, 'you're the person who fixed the greengrocer's apostrophe.' You sleep so beautifully that he forgives you and makes you Head of Naps.",
                    "failure": "Your snoring cracks the shop window. Nigel has not forgotten your apostrophe post. 'Actually,' he says, and writes up the damage in your review with perfect punctuation.",
                }
            ],
            "description": "Eight hours. Full pyjamas. Nightcap.",
            "critical_success": "You sleep so perfectly that customers buy every mattress in the shop hoping to sleep like you. Nigel makes you Chief Dreamer, with a velvet name badge.",
            "success": (
                "You sleep so beautifully that a crowd gathers. Someone "
                "films it. 'Peaceful Window Sleeper' gets two million views "
                "and Nigel promotes you to Head of Naps."
            ),
            "mild_success": "You sleep beautifully for four hours, then sleepwalk into the stockroom. The customers are charmed. Nigel is less charmed.",
            "mild_failure": "You can't sleep with people watching, so you pretend. Your fake snores are unconvincing and a child asks loudly why you're blinking.",
            "failure": (
                "You snore so loudly the shop window cracks. Three customers "
                "flee, a dog howls in sympathy, and Nigel adds 'acoustic "
                "damage' to your performance review."
            ),
            "critical_failure": "You sleep so deeply you miss closing time, the whole next day and half of Wednesday. Nigel wakes you with a megaphone and a written warning.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"money": "+S", "happiness": "+M", "stress": "-M"},
            "sets": {"personality": {"active": "-1"}},
        },
        {
            "label": "Write brutally honest reviews",
            "description": "Every spring deserves your opinion.",
            "critical_success": "Your reviews are so beloved you get your own column in the Snoozeworth catalogue, a bonus and a mattress named after you.",
            "success": (
                "Your review of the 'Cloud Emperor 3000' ('like being hugged by a polite marshmallow') becomes the official advert line. You get a bonus."
            ),
            "mild_success": "Your review makes it onto the box, but only the first half: 'like being hugged'. The rest is quietly changed to 'by a cloud'.",
            "mild_failure": "Your review of the 'Dream Duke' is honest, but 'adequate for a medium-sized dog' doesn't make the box. Nigel makes a note.",
            "failure": (
                "You describe the flagship model as 'a lasagne made of "
                "regret'. It is printed on every box by mistake. Sales "
                "collapse. Nigel weeps into his clipboard."
            ),
            "critical_failure": "You describe a mattress as 'haunted'. It sells out to ghost hunters, who all return it, furious that it isn't haunted enough.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "money": "+XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "job_sofa_crash_tester"}]},
                    "success": "Clive at Plumpington taught you how to write a good report. 'Should be fine,' you write of the Cloud Emperor, and Nigel calls it the best review in the business.",
                    "mild_success": "You review the mattress as if you had been fired at it from a cannon. Nigel cuts that part.",
                    "failure": "You judge the mattress as if it were a sofa. Nigel does not allow sofa talk in his window.",
                }
            ],
        },
        {
            "label": "Bounce on every bed",
            "description": "Quality control means vertical testing.",
            "critical_success": "You bounce so high you touch the ceiling and set a world record. Your new sport becomes an Olympic demonstration event.",
            "success": (
                "You discover one mattress has the perfect bounce and invent "
                "a new sport on the spot. Children queue to watch. You are a "
                "local legend."
            ),
            "mild_success": "You find the perfect bounce, but also the ceiling fan. The children love it. Your hair will never be quite right again.",
            "mild_failure": "You bounce off a futon onto a waterbed, which bursts. You're fine, but the shop now has a small indoor lake.",
            "failure": (
                "You bounce off a king-size, through a display of pillows, "
                "and land in the bargain bin. You are now on sale for 40% off."
            ),
            "critical_failure": "You bounce through the shop window, over the roofs and very nearly out of sight. You miss every mattress on the way down. Nigel marks you as damaged stock.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+L", "health": "+S", "social": "+S"},
            "deadly": "Bounced out of a bed shop and never came down",
        },
        {
            "label": "Start a union for the beds",
            "key": "unionise_the_display_beds",
            "description": "Workers' rights. Also, beds' rights.",
            "critical_success": "The union wins nap breaks, cocoa, a mattress allowance and a mandatory lullaby. Nigel joins and is the first to fall asleep at meetings.",
            "success": (
                "The other testers join you and you win longer naps and "
                "free hot cocoa. Nigel signs the agreement in his sleep."
            ),
            "mild_success": "You win longer naps, but the agreement also says everyone must wear matching nightcaps. Itchy, but it's a start.",
            "mild_failure": "Two testers come to the meeting. You vote to strike, but the mattress you protest on is so comfy that nobody notices the strike.",
            "failure": (
                "Nobody comes to the meeting because everyone fell asleep. "
                "Including you. Nigel finds you face-down on a bunk bed "
                "holding a protest sign that just says 'zzz'."
            ),
            "critical_failure": "Nigel joins the union and is elected leader. The first motion is shorter naps. It passes unanimously, because everyone was asleep.",
            "conditions": {"social": {"min": 50}},
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S", "money": "+XS"},
        },
    ],
}
