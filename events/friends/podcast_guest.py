# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   friend_podcast_sponsor [friends/podcast_sponsor.py]: say_yes on a win (in 8 to 20 days)
# --- End of story links ---

# The Podcast Guest

EVENT = {
    "id": "friend_podcast_guest",
    "stages": ["young_adult", "adult"],
    "title": "The Podcast Guest",
    "description": (
        "One of your friends has started a podcast about their sourdough starter (the live mix used to make bread). They have two listeners, one of them their mum. Episode nine needs a guest.\n\nThey are looking at you in a very hopeful way."
    ),
    "options": [
        {
            "label": "Say yes",
            "text_variants": [
                {
                    "conditions": {"experiences": ["master_baker"]},
                    "success": "As a real master baker, you talk about water in dough for forty minutes. Your friend says it's the best episode yet, and means it.",
                    "failure": "On air, you tell your friend they are feeding the starter all wrong. They do not speak to you for the rest of the recording.",
                }
            ],
            "description": "Be a good friend. Talk about bread.",
            "critical_success": "You are a natural. The episode is shared by an actual stranger and the starter gets a fan club of eleven.",
            "success": "You chat happily for forty minutes. Your friend says it is the best episode yet, which is true by default.",
            "mild_success": "You ramble a bit, but the starter has a good time. Your friend edits out the middle.",
            "mild_failure": "You say 'um' two hundred times. Your friend leaves them all in to keep it real.",
            "failure": "You call the starter 'the yeast thing' and your friend does not speak to you for the whole recording.",
            "critical_failure": "You accidentally say the starter is 'a bit smelly'. The mum leaves a one-star review.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Suggest a better topic",
            "description": "Anything but bread.",
            "critical_success": "Your idea is a hit: the podcast becomes a hobby-swap show and your friend is thrilled with you.",
            "success": "Your friend agrees to a bonus episode on 'things in your cupboard'. It goes down well.",
            "mild_success": "Your friend listens politely, then does the bread episode anyway.",
            "mild_failure": "Your friend says your idea is 'only for a few people', and you wish you had never suggested it.",
            "failure": "Your friend takes it very personally. The starter gets a little sulky too.",
            "critical_failure": "Your friend's next episode is a thirty-minute rant about unhelpful friends. You are not named, but everybody knows.",
            "checks": {"intelligence": 1},
            "effects": {"social": "-S", "stress": "+XS"},
        },
        {
            "label": "Listen to the other episodes first",
            "description": "Do your research.",
            "critical_success": "You notice something that links eight episodes and share a brilliant idea. The starter gets a name and exactly two devoted fans.",
            "success": "You find the show weirdly soothing. You turn up as a decent guest and a happy listener.",
            "mild_success": "Three episodes in, you know more about flour than you ever wanted to. The research helps a bit.",
            "mild_failure": "You fall asleep during episode four. It is very calming.",
            "failure": "You hear your friend call you 'no fun at all' in episode six. Listening was a mistake.",
            "critical_failure": "You hear your friend say something unkind about your cooking in episode two. You have now been hurt by a podcast.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
        },
        {
            "label": "Pretend to be out of town",
            "conduct": "shifty",
            "description": "Stay away on purpose.",
            "critical_success": "Your friend invites someone else, who becomes a regular. You get all the credit for the introduction and none of the work.",
            "success": "Your friend finds another guest and you slip away unnoticed. You feel only a little guilty.",
            "mild_success": "You get away with it, but you can see them posting 'guest cancelled' in the group chat.",
            "mild_failure": "Your friend sees you in the shop the next day. You have to wave at them from the cereal aisle.",
            "failure": "Your friend asks how the 'trip' went. You make up a story and soon run out of things to say.",
            "critical_failure": "Your friend plays your voicemail on the podcast as an example of 'sourdough-hating friends'. People actually laugh.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "-M"},
        },
    ],
}
