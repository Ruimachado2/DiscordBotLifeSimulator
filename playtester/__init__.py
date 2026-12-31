"""
The offline tester's code. Run it with: python playtest.py

    cli.py          the command line: options, then the right mode
    interactive.py  you pick the options; the prompt's commands
    autopilot.py    --auto: simulated voters play day after day
    story_run.py    --story: play one story card by card, picking each branch
    lives.py        --lives: many whole lives, summarised
    balance.py      --balance: many lives in parallel, and a report of
                    how often everything happens (with targets)
    run_lock.py     only one --balance at a time on this computer
    actions.py      playing a day, typed votes, "set" changes
    view_tester.py  normal mode: the character, the draw, the hall, the story
    view_event.py   normal mode: an event card with odds, and a day's report
    view_play.py    --play: the status, poll and results as players see them
    screen.py       --play's split screen: pages, scrolling and the prompt
    dashboard.py    the box at the top of it: the character at a glance
    keys.py         reading one key at a time, for the split screen
    menus.py        the shop and activities: what's on offer, picks, votes
    sql.py          the "sql" command: run your own query on the database
    output.py       colours, bars, and fitting text to a width
    runlog.py       the logs written to logs/
    life_stats.py   numbers counted across lives, for the log summaries
    log_text.py     text helpers for the logs
    session.py      state shared during one run (lucky, vetoes...)
    games_check.py  checks that games in one database stay apart
                    (python -m playtester.games_check)
    emoji_list.py   writes docs/emoji_list.md: every emoji in the game, with
                    repeats and alternatives (python -m playtester.emoji_list)
"""
