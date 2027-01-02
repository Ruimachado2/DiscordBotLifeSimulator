# The Theory Test

EVENT = {
    "id": "home_theory_test",
    "stages": ["teen", "young_adult"],
    "min_age": 17,
    "conditions": {
        "experiences": ["-driving"],
    },
    "weight": 4,
    "title": "The Theory Test",
    "description": "The booklet of road rules is as thick as a sandwich, and your test is on Friday. So is the driving test, thanks to a very lucky booking.",
    "options": [
        {
            "label": "Revise all week",
            "description": "Highlighters at the ready.",
            "critical_success": "Full marks on the theory and a flawless drive. The examiner asks for your autograph.",
            "success": "You pass both and have the licence by teatime.",
            "mild_success": "You pass both, by one point.",
            "mild_failure": "You fail the theory on stopping distances.",
            "failure": "You revise the wrong booklet. It was about boats.",
            "critical_failure": "You fall asleep in the test and dream of roundabouts.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "intelligence": "+M",
                "stress": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Get Mum to test you",
            "description": "Over supper.",
            "critical_success": "Mum turns out to know every page and you pass easily.",
            "success": "You pass both, and Mum takes the credit.",
            "mild_success": "You pass, after many suppers.",
            "mild_failure": "You and Mum disagree about box junctions, and she was wrong.",
            "failure": "Supper ends in tears.",
            "critical_failure": "Mum's rules are from another age and you fail on all of them.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "intelligence": "+S",
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Trust your instincts",
            "description": "You've seen cars.",
            "critical_success": "Every guess is right. Nobody can explain it.",
            "success": "You pass just by being brave.",
            "mild_success": "You pass, and frankly shouldn't have.",
            "mild_failure": "You fail quickly.",
            "failure": "You fail both.",
            "critical_failure": "You drive round the roundabout the wrong way and the examiner gets out at the next lights.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+L",
            },
            "difficulty": "hard",
            "checks": {
                "happiness": 1,
            },
            "failure_effects": {
                "happiness": -15,
                "stress": 15,
            },
        },
        {
            "label": "Cancel and take up walking",
            "description": "Another year, perhaps.",
            "critical_success": "You feel wonderful and discover a shortcut to everywhere.",
            "success": "Fresh air does you good.",
            "mild_success": "Your shoes pinch.",
            "mild_failure": "The fee isn't refunded.",
            "money_lost": {
                "mild_failure": "-XS",
            },
            "failure": "It rains very hard.",
            "critical_failure": "You trip over the booklet on the way out.",
            "effects": {
                "fitness": "+M",
                "stress": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
