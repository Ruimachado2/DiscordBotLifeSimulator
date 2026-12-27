# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   home_sock_treaty [home_life/sock_treaty.py]: negotiate_with_the_socks on a big win (in 7 to 10 days)
# --- End of story links ---

# The Odd Sock Rebellion

EVENT = {
    "id": "home_odd_sock_rebellion",
    "title": "The Odd Sock Rebellion",
    "description": "You open the sock drawer and find a note pinned inside, in what looks like fluff: 'WE ARE NOT A PAIR. WE ARE INDIVIDUALS.'\n\nEvery sock you own is now a different colour, length or level of holey. The left ones are on a sit-in beside the radiator.",
    "options": [
        {
            "label": "Negotiate with the socks",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_sock_matcher",
                            },
                        ],
                    },
                    "mild_success": "The socks have heard about your machine. They sign, under protest.",
                    "success": "You mention, casually, the sock matcher in the shed. The socks sign at once. Everything matches.",
                    "failure": "The socks remember the machine. They have heard what it does to the others. Talks end.",
                    "critical_failure": "This is about the machine. A sock that has seen the inside of it steps forward as a witness.",
                },
            ],
            "description": "Everyone has a right to be heard. Even footwear.",
            "critical_failure": "The socks hear your speech, vote you out and elect a leader: a tube sock called Gary. You now take instructions from Gary.",
            "failure": "You offer reasonable terms. The socks laugh in cotton and hide the other left one for good measure.",
            "mild_failure": "A few socks agree to pair up on weekdays. The rest are keeping their options open.",
            "mild_success": "Most of the socks accept a compromise. They will match, but only if nobody calls it a 'pair'.",
            "success": "The socks sign a treaty written in biro on a bin bag. For one glorious week, everything matches.",
            "critical_success": "The socks are so moved they pair up, form a choir and hum something stirring while you get dressed. Your feet have never felt so respected.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Wear them mismatched with pride",
            "description": "One blue, one stripey, one with a hole. Own it.",
            "critical_failure": "You wear a sock with a hole in a shoe shop. The assistant sees. Everyone in the shop sees. A child asks if you are poor.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "mild_failure": "Someone at the shop notices and says 'brave'. You are not sure if that was a compliment.",
                }
            ],
            "failure": "Your mismatched socks get a few funny looks, and one of them keeps slipping down into your shoe like a deflating balloon.",
            "mild_failure": "Someone at work notices and says 'brave'. You are not sure if that was a compliment.",
            "mild_success": "People assume you did it on purpose. You let them. You are, briefly, interesting.",
            "success": "Your socks become a talking point. A stranger says it's a bold look and asks where you got the stripey one.",
            "critical_success": "A passing fashion blogger takes your photo and calls it 'chaotic sock couture'. You are an icon for a weekend.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Turn the house upside down",
            "description": "Find the missing halves. All of them.",
            "critical_failure": "You crawl behind the washing machine and get stuck. It takes a neighbour, butter and a long conversation about your life choices to free you.",
            "failure": "You find eleven left socks, none of them yours, and a tooth that you hope is a pet's.",
            "mild_failure": "You find three matching pairs and a lone sock that is suspiciously warm.",
            "mild_success": "You recover most of the socks from the back of the dryer. A couple remain at large, probably living their best lives.",
            "success": "Under the sofa, behind the fridge and inside a boot: every sock, accounted for and paired. You feel like a detective.",
            "critical_success": "You find the lost socks and the missing TV remote, a ten pound note and a tin of sweets from 2009. The sweets are fine. Probably.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"fitness": "+S", "stress": "-S"},
            "money_gained": {"critical_success": 10},
        },
        {
            "label": "Buy a pack of identical black socks",
            "description": "Boring. Reliable. Impossible to mismatch.",
            "critical_failure": "You buy twelve pairs of identical black socks and promptly lose one of each. Now you have twelve odd socks and no idea which go together.",
            "failure": "The new socks are all very slightly different shades of black. You can only tell in daylight, which is the worst time.",
            "mild_failure": "The socks are fine, but thin. By Thursday you've worn through a toe and feel quietly betrayed by capitalism.",
            "mild_success": "The socks do the job. There is no joy in it, but there is no hole either.",
            "success": "You get a bargain bag of sensible socks and a loyalty card. Mornings are now calm and efficient.",
            "critical_success": "The socks are so comfortable you float through your day. You also get a surprise refund for an earlier pack you forgot you bought.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_lost": {
                "critical_failure": "-XS",
                "failure": "-XS",
                "mild_failure": "-XS",
                "mild_success": "-XS",
                "success": "-XS",
            },
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
