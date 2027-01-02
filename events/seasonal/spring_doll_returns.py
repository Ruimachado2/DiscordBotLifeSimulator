# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   season_spring_cursed_cleaning [seasonal/spring_cursed_cleaning.py]: any option (in 4 to 10 days)
# --- End of story links ---

# Days after the spring clean: the small wooden doll is not finished with you.

EVENT = {
    "id": "season_spring_doll_returns",
    "once": True,
    "after": {"event": "season_spring_cursed_cleaning", "in_days": [4, 10]},
    "title": "The Doll Again",
    "description": "You open the cupboard for a tin of beans and there it is, the small wooden doll from the spring clean. Whatever you did with it, it's sitting on the beans as if it has always lived there. It has brought a friend. The friend is slightly smaller and not yet smiling.",
    "options": [
        {
            "label": "Lay on a little tea party",
            "description": "Manners cost nothing.",
            "critical_success": "They're thrilled. By morning the whole house is spotless and every lost thing you ever had is lined up on the table.",
            "success": "A polite tea party. They leave your keys on your pillow as a thank you.",
            "mild_success": "They seem content, apart from the little one, who wanted squash.",
            "mild_failure": "You pour the little one first. This is wrong.",
            "failure": "Every teapot in the house is now warm and smiling.",
            "critical_failure": "A third one arrives, for the cake.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Donate the pair to the jumble sale",
            "description": "Someone will love them.",
            "critical_success": "A collector pays handsomely for 'a matched set' and lives very far away.",
            "success": "They sell for a pound each. The cupboard is just a cupboard again.",
            "mild_success": "They sell, but the buyer is your neighbour.",
            "mild_failure": "You buy them back by mistake in a mixed box.",
            "failure": "Nobody will buy them and the vicar won't keep them.",
            "critical_failure": "They win the raffle. So do you. The prize is them.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Take them to someone who knows dolls",
            "description": "There's a doll lady with a shop and a bell.",
            "critical_success": "The doll lady says they're lucky ones, if thanked. You thank them. Your luck turns warm all over.",
            "success": "She glues the little one a smile and sends you home reassured.",
            "mild_success": "She looks, says 'mm' and charges you for the mm.",
            "mild_failure": "She closes the shop and draws the blind.",
            "failure": "She has hundreds of them. They all turn to look at yours.",
            "critical_failure": "She swaps them for a much bigger one.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "money": "-S"},
        },
        {
            "label": "Shut the cupboard and eat out",
            "description": "The beans are theirs now.",
            "critical_success": "You have the best dinner of the year and come home to find they've moved on, leaving the beans in alphabetical order.",
            "success": "A nice meal. The cupboard is quiet when you get back.",
            "mild_success": "You eat out until it gets expensive.",
            "mild_failure": "They're at the restaurant.",
            "failure": "The cupboard door is open when you get home. So is the front door.",
            "critical_failure": "The little one is in your coat pocket. It's smiling now.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "money": "-S"},
        },
    ],
}
