# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sport_big_steve_calls [sports_and_competitions/big_steve_calls.py]: play_like_your_life_depends_on_it, become_the_goalkeeper (in 8 to 25 days); sign_the_contract_quickly on a win (in 8 to 25 days)
# --- End of story links ---

# Mistaken for a Pro

EVENT = {
    "id": "sport_mistaken_athlete",
    "title": "Mistaken for a Pro",
    "description": (
        "You wander into the stadium looking for the toilets and a coach "
        "grabs you by the shoulders. 'Big Steve! You made it!' Before you "
        "can explain, you're in a kit with 'BIG STEVE' on the back.\n\n"
        "The cup final is about to kick off. 60,000 fans are chanting "
        "your (not your) name."
    ),
    "options": [
        {
            "label": "Play like your life depends on it",
            "description": "You've watched football. Basically the same thing.",
            "critical_success": "You score a hat-trick: one with your knee, one with your back, one by accident. You lift the cup, and the real Big Steve asks for your autograph.",
            "success": "You score with your face in the 89th minute. The real Big Steve, watching from the toilets, weeps with pride. You are offered a contract.",
            "mild_success": "You score once, then spend the rest of the match looking for the ball. The team wins and you're carried round the pitch, slightly confused.",
            "mild_failure": "You get a few touches of the ball and one hard tackle to the ankle. You limp off at half-time to polite applause.",
            "failure": "You score a magnificent goal. In your own net. Twice. The fans write a song about you. It is not a nice song.",
            "critical_failure": "You're tackled by three players, the referee and the mascot at once. You're stretchered off to a standing ovation and spend a week in a neck brace.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "stress": "+S"},
            "failure_effects": {"health": -25, "happiness": "-S"},
            "sets": {"personality": {"active": "+1"}},
        },
        {
            "label": "Become the goalkeeper",
            "description": "Just stand there and be big.",
            "critical_success": "You save a penalty with your face, a free kick with your stomach and the final shot with pure terror. Player of the Match. Big Steve is now a legend.",
            "success": "You stand completely still and every shot somehow hits you. The papers call it 'the greatest goalkeeping display ever'. You were just frozen in fear.",
            "mild_success": "You let in two, but save a last-minute penalty by falling over at the right moment. The team wins and the fans chant 'BIG STEVE'.",
            "mild_failure": "You let in seven goals, but one save is so dramatic that it makes every highlight video. Mostly the funny ones.",
            "failure": "You spend the match sitting in the goal eating a sandwich someone threw at you. The final score is 14-0.",
            "critical_failure": "You swing on the crossbar, because Big Steve would. The whole goal comes down on your head. Forty thousand people hold a minute's silence for Big Steve.",
            "checks": {"stress": -1, "health": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "deadly": "Brought the crossbar down on themselves while pretending to be Big Steve",
        },
        {
            "label": "Fake an injury immediately",
            "conduct": "shifty",
            "description": "Roll around until they take you off.",
            "critical_success": "Your collapse is so moving the stadium falls silent. A film studio signs you for a war epic and you never touch a ball again.",
            "success": "Your performance is so dramatic that a theatre director in the crowd casts you in their next play. You never have to touch a ball again.",
            "mild_success": "You're subbed off, but the stretcher bearers drop you twice on the way. You sit out the match on a nice warm bench.",
            "mild_failure": "The physio sees right through you and sends you back on with a plaster. You spend the rest of the match limping convincingly.",
            "failure": "The physio sprays you with the magic spray and you are declared 'fully fit'. You are put straight back on. Now everyone is watching you.",
            "critical_failure": "You're carried straight into an ambulance. The hospital puts your leg in a full cast for an injury you don't have, and you can't explain without confessing.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
        },
        {
            "label": "Sign the contract quickly",
            "description": "Before anyone realises.",
            "critical_success": "You sign a five-year contract, a boot deal and a photo deal, then retire the next morning with a sore toe. The money is spectacular.",
            "success": "You sign a three-year deal and immediately retire 'due to a sore toe'. The money is excellent. Nobody ever finds out.",
            "mild_success": "You only get a short loan deal. You sit on the bench for one match and get paid for it. Not bad at all.",
            "mild_failure": "The club notices the signature doesn't match. They tear up the contract and charge you for the kit.",
            "failure": "The real Big Steve turns up just as you're signing. He is enormous. He is not happy. He takes the pen.",
            "critical_failure": "Big Steve arrives with lawyers, agents and a very large bodyguard. You're sued for identity theft, kit theft and pen theft, all at once.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"money": "+M", "stress": "-S"},
        },
    ],
}
