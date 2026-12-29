"""
Play the life simulator in the terminal, without Discord.

It uses the real game rules (engine/) and a separate database
(data/playtest.db), so your Discord game is never touched.

    python playtest.py                 continue the test character
    python playtest.py --new           start a fresh test character
    python playtest.py --seed 42       same dice and events every run
    python playtest.py --play          play it like on Discord (no testing details),
                                       with the character always in view at the top
    python playtest.py --play --no-split   ...or as text that scrolls
    python playtest.py --auto 30       play 30 days on autopilot
    python playtest.py --auto 30 -v    ...showing every detail
    python playtest.py --lives 200     simulate 200 whole lives (balance check)
    python playtest.py --story the_lost_dog --path "1:win, 2"
                                       play one story card by card (for writers)

Every run writes a readable log in logs/ (see logs/README.md), with the
seed needed to replay it. Pass --no-log to skip it.

Type "help" at the prompt for the list of commands.

The tester's code is in playtester/ (see playtester/__init__.py).
"""

from playtester.cli import main

if __name__ == "__main__":
    main()
