# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_super_ouija_group_chat [supernatural/after_super_ouija_group_chat.py]: burn_the_ouija_board on a loss (in 2 to 8 days)
#   after_super_ouija_group_chat_well [supernatural/after_super_ouija_group_chat_well.py]: burn_the_ouija_board on a win (in 2 to 8 days)
# --- End of story links ---

# The Ouija Board Joined the Group Chat

EVENT = {
    "id": "super_ouija_group_chat",
    "stages": ["teen", "young_adult"],
    "title": "The Ouija Board Joined the Group Chat",
    "description": 'Your friends played with a Ouija board at a sleepover. Since then, a new member called "GH0ST_1781" has been in the group chat. Nobody added it.\n\nIt types only in capital letters, reacts to everything with a skull and keeps asking who ate its biscuits in 1781.',
    "options": [
        {
            "label": "Make it the group admin",
            "description": "Why fight it?",
            "critical_success": "GH0ST_1781 is the best admin ever. It bans spammers, sorts out arguments and predicts every exam question.",
            "success": "It runs the chat brilliantly, if strictly. No memes after 10 p.m.",
            "mild_success": 'It renames the group "THE BISCUIT INQUIRY" but is otherwise reasonable.',
            "mild_failure": "It removes everyone except you and keeps asking you about the biscuits.",
            "failure": "It changes everyone's profile picture to a portrait of a very cross man in a wig.",
            "critical_failure": "It sends your search history to the group. Then to your mum. Then to the 1780s.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Solve the biscuit mystery",
            "description": "Somebody in 1781 has some explaining to do.",
            "critical_success": "You crack it: the biscuits were eaten by the ghost's own dog. It thanks you, logs off and leaves you a crumb of good luck.",
            "success": "Some local history research and you work it out. The ghost is satisfied and sends a single, respectful skull.",
            "mild_success": "You find a suspect, but the ghost wants more evidence. The inquiry continues.",
            "mild_failure": "You accuse the wrong 1781 baker. The ghost is outraged on his behalf.",
            "failure": "The ghost decides YOU ate the biscuits, through some sort of time crime. You are blamed in every message.",
            "critical_failure": "You accidentally prove it was your own ancestor. The ghost now haunts your whole family, starting with your gran.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
        },
        {
            "label": "Leave the group",
            "description": "Start a new chat without the ghost.",
            "critical_success": "You start a new chat and everyone joins. The ghost waves goodbye with a little skull and seems to understand.",
            "success": "The new chat is ghost-free and peaceful. For now.",
            "mild_success": "The new chat works, but every message arrives slightly cold.",
            "mild_failure": "GH0ST_1781 joins the new chat first. It's waiting for you.",
            "failure": "Everyone leaves the old chat except you. You're alone in a group with a ghost.",
            "critical_failure": 'It follows you to every app on your phone. Your calculator now only says "BISCUITS".',
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "+XS"},
        },
        {
            "label": "Burn the Ouija board",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "ghost_bad_haunter",
                            }
                        ],
                    },
                    "success": "The board burns and GH0ST_1781 leaves the chat. Gerald, your house ghost, says good riddance: 'No manners, the lot of them.'",
                    "failure": "You set off the smoke alarm. Your house ghost Gerald pretends it was him, to impress the chat.",
                },
            ],
            "description": "Very dramatic. Very final.",
            "critical_success": "The board goes up in a puff of purple smoke and the ghost leaves the chat with a dignified farewell poem.",
            "success": "The board burns and the ghost disappears from the chat. Everyone agrees not to talk about it.",
            "mild_success": 'The board burns, but the ghost leaves one last message: "RUDE".',
            "mild_failure": "The board won't light. It does, however, smile.",
            "failure": "You set off the smoke alarm and the ghost posts a video of it to the group.",
            "critical_failure": "The board burns and the ghost moves into the smoke alarm, which now goes off whenever anyone eats a biscuit.",
            "checks": {"health": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
    ],
}
