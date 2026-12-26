# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   celeb_rex_submarine_premiere [celebrity_encounters/rex_submarine_premiere.py]: do_his_chat_show_interview on a win (in 8 to 20 days)
# --- End of story links ---

# The Body Double

EVENT = {
    "id": "celeb_body_double",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Body Double",
    "description": (
        "A casting agent stops you in the street, squints, and gasps. "
        "You look 'almost exactly' like action-film legend Rex Granitejaw, "
        "if he'd been left out in the rain.\n\n"
        "Rex refuses to do his own stunts, his own interviews or his own "
        "birthday parties. They need you today. The pay is ridiculous."
    ),
    "options": [
        {
            "label": "Do the helicopter stunt",
            "description": "Jump from a helicopter onto a moving lorry.",
            "critical_success": "You land on the lorry, leap back up to the helicopter and land again. The crew chants your name. Rex gets an award, you get a fortune.",
            "success": "You land perfectly on the lorry, roll, and stand up dramatically in slow motion. The director cries. Rex takes all the credit, but you get a huge bonus.",
            "mild_success": "You nail the landing but split your trousers in slow motion. They keep the shot and take the costume out of your bonus.",
            "mild_failure": "You miss the lorry and land in a hedge. Two cracked ribs, a week in hospital, and the hedge gets a credit in the film.",
            "failure": "You land in a lorry full of custard. The shot is so good they keep it in the film. Rex is now known for 'the custard scene'. You spend a month in hospital.",
            "critical_failure": "You miss the lorry, bounce off the custard and land in a pond of furious swans. You spend two months in traction.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+M", "stress": "+S"},
            "failure_effects": {"health": "-XXL", "happiness": "-S"},
            "deadly": "Missed the lorry full of custard during a helicopter stunt",
        },
        {
            "label": "Do his chat show interview",
            "description": "Talk about 'your' new film. You haven't seen it.",
            "critical_success": "Your invented plot is so good that the studio orders three sequels. The host asks if Rex has 'always been this charming'.",
            "success": "You invent a plot involving a time-travelling submarine. The audience loves it so much the studio rewrites the actual film to match.",
            "mild_success": "The interview goes well until the host asks for your co-star's name and you say 'Rex'. Everyone laughs. It's fine. Mostly.",
            "mild_failure": "You describe the ending, then a different ending, then a third. The audience is baffled and Rex's agent sends a stern email.",
            "failure": "You confidently describe the film as 'a gentle romance about bees'. It's a war film. Rex's career takes a strange turn into bee movies.",
            "critical_failure": "The real Rex walks on set mid-interview. You both claim to be Rex. The host settles it with a quiz about Rex. You lose.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "social": "+M"},
        },
        {
            "label": "Attend his family birthday",
            "description": "It's his gran's 90th. She has bad eyesight.",
            "critical_success": "Gran declares you the favourite grandchild. You leave with the biggest slice of cake and a hand-knitted jumper with 'Rex' on it.",
            "success": "Gran adores you and says you're 'much nicer than usual'. You leave with three slices of cake and an invitation to Christmas.",
            "mild_success": "Gran loves you, but you have to lead the family conga for an hour. Your feet may never recover.",
            "mild_failure": "Gran keeps asking why Rex's nose looks smaller. You spend most of the party hiding behind the trifle.",
            "failure": "Gran's eyesight is perfect. She knows instantly. She doesn't tell anyone, but she makes you do the washing up and win the pub quiz for her.",
            "critical_failure": "You blow out Gran's candles, drop the cake and call every cousin by the wrong name. Rex is banned from Christmas forever.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+M", "stress": "-XS"},
        },
        {
            "label": "Turn it down",
            "description": "You have dignity. And a dentist appointment.",
            "critical_success": "You walk away and are snapped up by a rival studio that wants someone with 'real dignity'. Rex's film flops spectacularly.",
            "success": "You walk away proudly. A week later Rex's film flops and you feel smug for a month.",
            "mild_success": "You feel proud for exactly one day, until you see the new body double on a billboard looking great in your place.",
            "mild_failure": "You make your dentist appointment, but the dentist only wants to talk about Rex Granitejaw's teeth.",
            "failure": "They hire a mannequin instead. The mannequin gets an award. You watch it from your sofa.",
            "critical_failure": "The mannequin that replaced you becomes a global star with its own perfume. Its face is on every bus you take.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
    ],
}
