# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   family_pepper_grinder_inquiry [family_chaos/pepper_grinder_inquiry.py]: sabotage_the_competition on a win (in 4 to 10 days)
# --- End of story links ---

# The Great Reunion Cook-Off

EVENT = {
    "id": "family_reunion_cookoff",
    "title": "The Great Reunion Cook-Off",
    "description": (
        "The family reunion was meant to be a quiet picnic. Then Aunt "
        "Gwendolyn said Uncle Derek's potato salad was 'a bit wet', and "
        "now there are three barbecues, a judging panel, and a trophy "
        "made from a melted-down gravy boat.\n\n"
        "Every relative is in an apron. Grandad has brought a blowtorch."
    ),
    "options": [
        {
            "label": "Cook your signature dish",
            "description": "You've been perfecting this for years. Sort of.",
            "critical_success": "The judges ask for the recipe, Grandad hands you the blowtorch as a mark of respect, and the potato salad feud is officially declared over until the next reunion.",
            "success": "Your dish is so good that Aunt Gwendolyn and Uncle Derek stop arguing and cry into the same tea towel. You lift the gravy boat trophy high.",
            "mild_success": "Your dish comes a respectable second, just behind Uncle Derek's potato salad, which is still a bit wet. Derek will mention it at every reunion forever.",
            "mild_failure": "Your dish is mostly cooked, apart from the middle, which is mostly frozen. The judges give you a polite 'participation' sticker.",
            "failure": "Your signature dish sets off every smoke alarm in a three-mile radius. The fire brigade arrive, taste it, and politely ask you to stop.",
            "critical_failure": "Grandad offers to help with the blowtorch. Your dish, the barbecue, Aunt Gwendolyn's eyebrows and you are all gone in one bright second.",
            "deadly": "Let Grandad help with the blowtorch",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_florian_apron"]},
                    "success": "You tie on Chef Florian's apron. It still smells of lobster, and the judges go quiet with respect. You lift the gravy boat trophy high.",
                    "mild_success": "The apron promises more than the dish delivers. Second place, behind the wet potato salad.",
                    "failure": "Even the apron can't save it. Every smoke alarm for three miles goes off.",
                }
            ],
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+L", "social": "+M"},
        },
        {
            "label": "Sabotage the competition",
            "conduct": "shifty",
            "description": "A little extra salt in the right places.",
            "critical_success": "Your sabotage is so subtle that Aunt Gwendolyn and Uncle Derek each blame the other. You win the trophy, and both thank you for being the sensible one.",
            "success": "Nobody suspects a thing. You win by default and carry the shame quietly, but also the trophy, quite loudly.",
            "mild_success": "You win, but you accidentally salted your own dish too. You lift the trophy with a very dry mouth and drink an entire jug of squash.",
            "mild_failure": "You salt the wrong pan. Gran's trifle now tastes of the sea, nobody suspects a thing, and you have to eat three bowls to keep it that way.",
            "failure": "You are caught red-handed with a pepper grinder in Gran's trifle. You are banished to the kids' table for the next 15 reunions.",
            "critical_failure": "Grandad catches you salting the dishes and chases you round the garden with the blowtorch. The family now frisk you for condiments at every gathering.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "money": "+XS", "stress": "-S"},
        },
        {
            "label": "Volunteer as judge",
            "description": "All the food, none of the cooking.",
            "critical_success": "You judge with such wisdom that the family engraves your name on the gravy boat. The feud ends, for this year, in one enormous group hug.",
            "success": "You eat 37 dishes, give everyone a diplomatic 'joint first place' and are hailed as the family's wisest member. Nobody remembers who won.",
            "mild_success": "You pick a fair winner, but you've eaten 37 dishes. You spend the rest of the reunion lying on a picnic blanket, being fanned by cousins.",
            "mild_failure": "You give first place to Uncle Derek's potato salad. Aunt Gwendolyn says you cheated and sits on the far side of the garden all afternoon, so that you notice.",
            "failure": "You eat 37 dishes and declare the cat's food bowl the winner by mistake. Two branches of the family no longer speak to you.",
            "critical_failure": "You eat so much you fall asleep mid-judging and are carried home like a sack. When you wake up, both sides of the family have declared you their enemy.",
            "checks": {"health": 1, "social": 1},
            "effects": {"social": "+L", "happiness": "+M", "health": "+XS"},
        },
        {
            "label": "Order a takeaway",
            "description": "Enter a Burger Baron meal and say you made it.",
            "critical_success": "The judges call your 'homemade' burger the finest thing they've ever eaten. Burger Baron sees the trophy photo online and hangs it in every branch.",
            "success": "The judges call it 'suspiciously perfect' but give you first place anyway. You will never tell anyone this secret.",
            "mild_success": "You come third, behind two relatives who actually cooked. Aunt Gwendolyn asks for the recipe and you have to invent one on the spot.",
            "mild_failure": "Uncle Derek finds a Burger Baron napkin in your apron pocket. Nobody says anything, but the judges quietly mark you down to last.",
            "failure": "The delivery driver shouts 'BURGER BARON ORDER FOR YOU!' across the garden mid-judging. Grandad turns off the blowtorch in disgust.",
            "critical_failure": "The Burger Baron mascot delivers your order in person, dancing, and asks Grandad to sign for it. You are disowned until pudding.",
            "checks": {"money": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+M", "money": "-S"},
        },
        {
            "label": "Serve Nan's real gravy",
            "description": "From the envelope behind the cow.",
            "conditions": {"flags": ["nans_gravy_heir"]},
            "critical_success": "One jug. Aunt Gwendolyn weeps, Uncle Derek puts it on his potato salad and declares it finally dry enough, and Nan hands you the trophy herself.",
            "success": "The judges taste it and fall silent. The feud stops for the whole afternoon and the gravy boat is yours.",
            "mild_success": "It's very nearly Nan's. She tells you so, in front of everyone, fondly.",
            "mild_failure": "You've brought only gravy to a barbecue. People are confused.",
            "failure": "You boil it over the coals until it's so thick you could mend the fence with it.",
            "critical_failure": "You drop the jug on Nan. Nothing is said for the rest of the reunion, by anyone.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "social": "+M"},
        },
        {
            "label": "Do your famous road barbecue",
            "description": "The one they still talk about.",
            "critical_success": "Gwendolyn and Derek queue twice and agree on something for the first time in years.",
            "success": "Your barbecue wins easily, by a great many sausages.",
            "mild_success": "A respectable second, with good smoke.",
            "mild_failure": "Burnt on the outside and on the inside.",
            "failure": "The smoke settles on the judging table.",
            "critical_failure": "Grandad helps with the blowtorch.",
            "effects": {
                "happiness": "+M",
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "social": "-S",
            },
            "conditions": {
                "happened": [
                    {
                        "event": "pub_meat_mountain",
                        "option": "throw_a_barbecue",
                        "outcome": "win",
                    },
                ],
            },
        },
    ],
}
