# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_postal_redirect_mix_up [bureaucracy/postal_redirect_mix_up.py]: write_back_to_dennis, let_dennis_have_it on a win (in 5 to 12 days)
# --- End of story links ---

# Follows the postal redirect: Dennis Pocock of Hull has read enough of your post to feel like family.

EVENT = {
    "id": "admin_dennis_comes_to_stay",
    "title": "Dennis from Hull",
    "description": "There's a man on your step with a small suitcase and a carrier bag full of your old post. 'Dennis,' he says. 'Pocock. Hull.' He has read every leaflet meant for you. He knows your boiler is due a service and he's worried about it.",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [
        {
            "event": "admin_postal_redirect_mix_up",
            "option": "write_back_to_dennis",
            "outcome": "win",
            "in_days": [5, 12],
        },
        {
            "event": "admin_postal_redirect_mix_up",
            "option": "let_dennis_have_it",
            "outcome": "win",
            "in_days": [5, 12],
        },
    ],
    "options": [
        {
            "label": "Invite Dennis in",
            "description": "He's come all the way from Hull.",
            "critical_success": "Dennis stays two nights, services the boiler, sorts five years of your paperwork and leaves a pasty in the fridge. You'll exchange cards for ever.",
            "success": "You have a lovely evening going through the post together. He's circled the best offers for you.",
            "mild_success": "He's pleasant enough, but he does call your boiler 'our boiler'.",
            "mild_failure": "Dennis stays for the weekend and has opinions about where you keep the mugs.",
            "failure": "He stays a week and starts answering your front door as 'the occupier'.",
            "critical_failure": "Dennis fixes the boiler. The boiler was not broken. It is now, and Dennis has gone back to Hull.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ask what else was in your post",
            "description": "There may be something good in that bag.",
            "critical_success": "At the bottom is a premium bond certificate you'd never have seen. It's won. Dennis has been guarding it very carefully.",
            "success": "There's a refund cheque in there, ironed flat. Dennis is very proud of the ironing.",
            "mild_success": "There's a voucher for a garden centre, only slightly expired. Dennis recommends the café.",
            "mild_failure": "It's all menus. Dennis has tried them and wants to tell you about each one.",
            "failure": "There's a bill Dennis has been too polite to mention, now with a late fee.",
            "critical_failure": "There's a letter you wrote to yourself as a child, which Dennis has read and would like to discuss.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+XS"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Visit him in Hull next time instead",
            "description": "Meet him halfway. All the way, in fact.",
            "critical_success": "Hull is magnificent. Dennis shows you the best bench, the best bakery and his album of your envelopes. You come home glowing.",
            "success": "A grand day out. Dennis waves you off at the station with a bag of buns.",
            "mild_success": "You go for an afternoon. It rains, but the chips are good.",
            "mild_failure": "You arrive to find Dennis has gone to surprise you. You pass each other on the motorway.",
            "failure": "Dennis's neighbours think you're the impostor. It's a long afternoon.",
            "critical_failure": "You get on the wrong train and end up somewhere with no Dennis and no way home till morning.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Take the post and say goodbye",
            "description": "Firm, but fair.",
            "critical_success": "Dennis understands completely, hands over the bag, neatly filed and colour-coded, and shakes your hand like a statesman.",
            "success": "He gives you the bag and catches the next train, quite content.",
            "mild_success": "He goes, looking a bit deflated. You get your post, mostly.",
            "mild_failure": "He hands over the bag but keeps the seed catalogue, as he thinks it's only fair.",
            "failure": "He goes, and your post starts going to Hull again the next morning. Coincidence, he writes.",
            "critical_failure": "Dennis is so hurt that he returns your post one item at a time, and you have to pay for each stamp.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS", "happiness": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
