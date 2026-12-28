"""
Shared by the two cards where the channel names somebody (not a card: files
starting with "_" are skipped). An option with "accuses" always works if
they did it and never does if they didn't (engine/mystery.py): the three
success texts are for the culprit, the three failure texts for somebody
innocent. The confession is told by the engine, as it depends on the case.
"""

# role: (label, description, the six texts from best to worst)
ACCUSATIONS: dict[str, tuple[str, str, list[str]]] = {
    "neighbour": (
        "Accuse Mr Pemberton",
        "He has a telescope and he's always up.",
        [
            "You lay it all out so neatly that he applauds. Then he hands the inspector his own notes on himself: dated, timed and signed.",
            "He looks at his slippers for a long time. 'I'd have reported me sooner or later,' he says.",
            "You mix up two of the clues, but he owns up anyway, to correct you.",
            "He was watching the street at the time. He can prove it. He can prove where everyone was, except the one that matters.",
            "He has it all in a notebook, minute by minute, and it wasn't him. There's now a page about you.",
            "He sues you, then the inspector, then the telescope. It wasn't him, and he has eleven witnesses, all of them himself.",
        ],
    ),
    "baker": (
        "Accuse Doreen",
        "Number 14. Up before the milk.",
        [
            "You've hardly started when she puts the kettle on. 'I wondered who'd get there,' she says, and there's a slice cut for you already.",
            "She puts down her rolling pin. 'Well,' she says. 'I did leave a note.'",
            "Your speech goes on a bit. She confesses to get to the end of it.",
            "She was baking for the church at the time, and the whole church says so, with crumbs.",
            "It wasn't her. She isn't cross, only disappointed, and she takes the biscuits back.",
            "It wasn't her. She says so in front of the whole street, and tells them what's really in your apple crumble.",
        ],
    ),
    "vendor": (
        "Accuse Mr Frost",
        "The ice cream man. Nobody's ever sure where he's been.",
        [
            "You finish, and somewhere a chime plays all by itself. He takes off his paper hat and holds out both wrists, which are very cold.",
            "He nods slowly. 'You'll want to look in the freezer,' he says.",
            "You accuse him a bit too loudly and it sets off the van. He confesses over the top of it.",
            "He was selling ice cream at the time, two towns over, in the snow. There was a queue.",
            "It wasn't him. He drives off without a word, and it hails on your house and nobody else's.",
            "It wasn't him. He gives you a free cone to show there are no hard feelings. It tastes of this exact moment.",
        ],
    ),
    "magician": (
        "Accuse Maurice",
        "The magician. Things do go missing round him.",
        [
            "You ask him to pick a card. It says IT WAS ME. He bows, and you get the only standing ovation of either of your lives.",
            "He tries to vanish. When the smoke clears he's still there, holding the evidence.",
            "You get his name wrong twice, but a dove comes out of his sleeve and tells on him with its face.",
            "He was sawing somebody in half at the time. Both halves back him up.",
            "It wasn't him, and he's so hurt that he cries scarves for an hour.",
            "It wasn't him. He tries to prove it with a trick, and now the inspector's trousers are missing as well.",
        ],
    ),
    "fixer": (
        "Accuse Big Sue",
        "The handywoman. She does own every tool in town.",
        [
            "You go through it step by step. She listens, nods and tightens one of your arguments. 'There,' she says. 'Now it holds. It was me.'",
            "She wipes her hands and sighs. 'I was going to put it back,' she says. 'Better.'",
            "The board falls down halfway through your speech. She fixes it, and then confesses.",
            "She was under a boat at the time. The boat confirms it, and nobody asks how.",
            "It wasn't her. She unfixes your gate on the way home.",
            "It wasn't her. She says no more about it, but every tap in your house now runs warm and says your name.",
        ],
    ),
    "librarian": (
        "Accuse Mrs Quill",
        "The head librarian. It's always the quiet ones, and she's the quietest.",
        [
            "You whisper the whole accusation, and she's so impressed by your manners that she whispers back a full confession, with footnotes.",
            "She closes her book, marks the page and holds out her wrists. 'Shh,' she tells the handcuffs.",
            "You raise your voice at the end. She confesses mainly to make you lower it.",
            "She was stamping books at the time. The stamps are dated. Of course they're dated.",
            "It wasn't her. Your library card stops working before you've finished the sentence.",
            "It wasn't her. She doesn't say a word. She writes one, on a card, laminates it and leaves.",
        ],
    ),
}

SOLVED = {
    "flags": ["mystery_solved", "-mystery_open"],
    "rep": {"neighbours": "+2", "council": "+1"},
}


def accusations(last_chance: bool) -> list[dict[str, object]]:
    """The six suspects as options. A wrong last chance closes the case."""

    options: list[dict[str, object]] = []

    for role, (label, description, texts) in ACCUSATIONS.items():
        best, good, fair, poor, bad, worst = texts
        option: dict[str, object] = {
            "label": label,
            "description": description,
            "accuses": role,
            "critical_success": best,
            "success": good,
            "mild_success": fair,
            "mild_failure": poor,
            "failure": bad,
            "critical_failure": worst,
            "effects": {"happiness": "+M", "money": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "sets": SOLVED,
            "standing": {
                "failure": {"neighbours": "-1"},
                "critical_failure": {"neighbours": "-2"},
            },
        }

        if last_chance:
            option["failure_sets"] = {"flags": ["mystery_unsolved", "-mystery_open"]}

        options.append(option)

    return options
