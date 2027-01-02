# The Big Promotion

EVENT = {
    "id": "work_promotion",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Big Promotion",
    "description": (
        "Your boss calls you into their office. There's a cake shaped "
        "like a briefcase on the desk. \"We're considering you for a "
        'promotion," they say. "But so is Derek."\n\n'
        "Derek is standing right outside the door, glaring at the cake."
    ),
    "options": [
        {
            "label": "Present a brilliant plan",
            "description": "Slides. Charts. A laser pointer.",
            "critical_success": "Your plan is so good the board promotes you past your own boss. Derek takes notes. The cake is yours.",
            "success": "Your presentation is so good the board gives you a standing ovation and a raise.",
            "mild_success": "You get the promotion, but the projector dies halfway and you finish the presentation with hand puppets. They still bought it.",
            "mild_failure": "The slides work, the charts work, but the laser pointer runs out of battery. Derek has better fonts. Derek wins.",
            "failure": "The laser pointer is actually a cat toy. The office cat attacks the projector.",
            "critical_failure_effects": {"social": -30, "happiness": -20},
            "critical_failure": "Your slides open on your holiday photos. Then your search history. The board gives Derek the job and you a moment of silence.",
            "checks": {"intelligence": 1, "job_performance": 1},
            "effects": {"happiness": "+M", "stress": "+M", "job_performance": "+M"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"income": "+5", "personality": {"driven": "+1"}},
        },
        {
            "label": "Charm the bosses",
            "key": "out_schmooze_derek",
            "description": "Compliments. Coffee. A golf day.",
            "critical_success": "You charm everyone so well that the board, the cleaners and Derek all vote for you. Derek isn't sure why.",
            "success": "Everyone loves you. Derek is promoted sideways into a broom cupboard.",
            "mild_success": "You get the job, but you had to let the director win at golf eleven times. Your swing will never recover.",
            "mild_failure": "Your coffee runs are good, but Derek brings pastries. The board is fond of you, but fonder of pastries.",
            "failure": "Derek is even better at golf than you. And schmoozing. And cake.",
            "critical_failure_effects": {"stress": 35},
            "critical_failure": "You hit the director with a golf ball on the first hole. Derek drives them to hospital, and to a decision.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "+S"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
            "sets": {"income": "+4"},
        },
        {
            "label": "Let Derek have it",
            "description": "You don't want the stress anyway.",
            "critical_success": "Derek is so grateful you get the whole cake, a nicer chair and a promise of fewer meetings. You've never been so calm.",
            "success": "Derek is so grateful he gives you the briefcase cake. Life is calm and delicious.",
            "mild_success": "Derek is grateful and gives you a slice of cake. It's the handle of the briefcase. It's mostly icing.",
            "mild_failure": "Derek is promoted and starts calling you 'buddy' in a slightly managerial way. It's fine. It's not fine.",
            "failure": "Derek becomes your boss. His first act is banning cake.",
            "critical_failure": "Derek becomes your boss, bans cake, moves your desk next to the bins and sends you a list of your faults every week, with nothing nice in it.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Threaten to quit",
            "description": "Big risk, big reward.",
            "critical_success": "They panic, triple your raise and give you Derek's parking space. Derek now parks in the next town.",
            "success": "They panic and double your raise. You're now the most expensive person on your floor.",
            "mild_success": "They give you the raise, but sulkily. Your boss now says 'ah, the expensive one' every time you walk in.",
            "mild_failure": "They accept your resignation with surprising warmth and a leaving card that's suspiciously already signed. You're out of a job.",
            "failure": "They think you don't really mean it, and let you go anyway. Your desk is cleared before you finish your coffee.",
            "critical_failure": "They accept your resignation before you finish the sentence. Security, Derek and the cake all escort you out together.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "+M"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"income": "+8"},
            "failure_sets": {"income": 0},
        },
        {
            "label": "Put your degree on the desk",
            "description": "Derek doesn't have one.",
            "critical_success": "'I did wonder who the goose was complaining about,' says your boss, an old classmate. The job is yours, with a raise and the cake.",
            "success": "Your boss reads it, looks at Derek, and gives you the job.",
            "mild_success": "You get the job, on condition you never bring up university again.",
            "mild_failure": "Your boss asks what you remember from it. A long silence follows.",
            "failure": "Derek has two, it turns out.",
            "critical_failure": "You drop the framed certificate on the briefcase cake. Derek gets the job and you get the bill for the frame.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
            "conditions": {
                "experiences": [
                    "degree",
                ],
            },
            "sets": {
                "income": "+4",
            },
        },
    ],
}
