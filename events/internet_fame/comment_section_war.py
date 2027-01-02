# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   net_souplord_tea [internet_fame/souplord_tea.py]: challenge_them_to_a_soup_off on high success (in 5 to 16 days)
# --- End of story links ---

# The Great Spoon Debate

EVENT = {
    "id": "net_spoon_war",
    "once": True,
    "title": "The Great Spoon Debate",
    "description": (
        "A stranger called xX_SoupLord_Xx replied to your post on "
        "Threadlo saying you hold a spoon 'like a medieval peasant'. You "
        "replied. They replied. That was nine days ago.\n\n"
        "The thread now has 80,000 comments, two lawyers, a mathematician "
        "and a historian. Your local news wants a statement."
    ),
    "options": [
        {
            "label": "Write a 40-page reply",
            "key": "write_a_40_page_rebuttal",
            "description": "With footnotes. And diagrams.",
            "critical_success": "Your essay wins a medal from the Royal Society of Cutlery. SoupLord asks to become your apprentice and changes their username to SoupStudent.",
            "success": "Your essay 'On the Correct Holding of Spoons' is so convincing that a university teaches it to students. SoupLord apologises in rhyme.",
            "mild_success": "Your essay wins the argument, but only on page 39. Nobody reads that far except SoupLord, who quietly gives in and goes to bed.",
            "mild_failure": "Your rebuttal is excellent but has a typo on page one: 'spoom'. The thread is now entirely about the spoom.",
            "failure": "SoupLord replies with a 41-page rebuttal. Page 41 is just a photo of you eating soup badly. It is devastating.",
            "critical_failure": "You accidentally send all 40 pages to your local paper instead. They print only the diagrams, upside down, under the headline 'Local Spoon Crisis'.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+L", "happiness": "+M", "stress": "+S"},
        },
        {
            "label": "Challenge them to a soup contest",
            "key": "challenge_them_to_a_soup_off",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "money_lifetime_supply", "option": "build_a_spoon_fortress"}
                        ]
                    },
                    "success": "You arrive with a choice of eighty thousand spoons. The crowd is in awe before you've had a mouthful. SoupLord turns out to be lovely.",
                    "failure": "Faced with 80,000 spoons you pick a left-handed one. Minestrone everywhere within four seconds.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "money_lifetime_supply", "option": "become_a_spoon_musician"}
                        ]
                    },
                    "success": "You arrive with a choice of eighty thousand spoons. The crowd is in awe before you've had a mouthful. SoupLord turns out to be lovely.",
                    "failure": "Faced with 80,000 spoons you pick a left-handed one. Minestrone everywhere within four seconds.",
                },
            ],
            "description": "Meet face to face, with bowls of soup.",
            "critical_success": "You eat the soup flawlessly with a spoon in each hand. The crowd chants your name, SoupLord bows and a soup company names a bowl after you.",
            "success": "You meet in a car park with 300 spectators. You eat the soup flawlessly. SoupLord turns out to be a lovely retired teacher and you become good friends.",
            "mild_success": "You only just win, and there's soup in your eyebrow. SoupLord points this out every year on your birthday.",
            "mild_failure": "You spill a single drop at the very end. The judges call it a draw, the internet calls it a loss, and you're a meme for a week.",
            "failure": "You spill minestrone on your shirt within four seconds. The video is titled 'Peasant Confirmed'. It is shown at your cousin's wedding.",
            "critical_failure": "You trip on the way to the table and wear the soup like a hat. 300 spectators film it. The clip is on the evening news, twice.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M", "stress": "-XS"},
        },
        {
            "label": "Switch to chopsticks",
            "description": "No more spoons at all.",
            "critical_success": "You eat a whole bowl of soup with chopsticks in under a minute. The internet goes silent, then explodes. SoupLord sends you a gold spoon in surrender.",
            "success": "You post a video eating soup with chopsticks. It takes six hours but the internet declares you a legend. SoupLord logs off forever.",
            "mild_success": "You finish with chopsticks, but it takes nine hours and the soup is stone cold. The internet calls you 'a legend, technically'.",
            "mild_failure": "You give up after an hour and drink straight from the bowl. Someone films it. You are now a peasant AND a quitter.",
            "failure": "You've been eating one bowl of soup for three days now. You are very hungry and very stubborn.",
            "critical_failure": "You poke yourself in the eye with a chopstick and fall face-first into the bowl. It's a very deep bowl. The clip is titled 'Peasant Drowns in Minestrone', and for once it's accurate.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "deadly": "Drowned in minestrone to prove a point about spoons",
        },
        {
            "label": "Log off and go outside",
            "description": "Go and feel some real grass.",
            "critical_success": "You find a four-leaf clover and the perfect bench. When you log back on, the whole thread has decided you were right all along.",
            "success": "You go for a long walk, feel at peace, and come back to find the thread has moved on to arguing about forks.",
            "mild_success": "You enjoy the fresh air, though you keep checking your phone in your pocket. It's peaceful, more or less.",
            "mild_failure": "It rains. You shelter in a café whose menu is entirely soup, and everyone watches how you hold the spoon.",
            "failure": "Someone recognises you in the park and shouts 'PEASANT GRIP!' A small crowd forms. A child hands you a spoon to demonstrate.",
            "critical_failure": "You walk straight into a documentary crew filming 'The Spoon Wars'. They follow you home and interview your neighbours about your grip.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "health": "+S"},
        },
    ],
}
