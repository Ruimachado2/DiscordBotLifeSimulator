# Setting Up the Shared Life: a Guide for Server Admins

This guide is for the people who run a Discord server and want to add
the life simulator to it: what permissions the bot needs, how to set up
a channel for the game, and how to keep it running smoothly. It doesn't
explain the game itself: for that, point your players at the player
guide (`game_tutorial.md`).

---

## Contents

1. [Before you start](#1-before-you-start)
2. [Inviting the bot](#2-inviting-the-bot)
3. [Make a channel for the game](#3-make-a-channel-for-the-game)
4. [Channel permissions](#4-channel-permissions)
5. [Starting the first life](#5-starting-the-first-life)
6. [The admin commands](#6-the-admin-commands)
7. [Who counts as an admin](#7-who-counts-as-an-admin)
8. [Keeping commands tidy](#8-keeping-commands-tidy)
9. [Moving the game to another channel](#9-moving-the-game-to-another-channel)
10. [Useful tips](#10-useful-tips)
11. [When something goes wrong](#11-when-something-goes-wrong)

---

## 1. Before you start

- **You need the Administrator permission** on the server, both to
  invite the bot and to run the game's admin commands.
- **Someone has to host the bot.** It runs on a computer (or a small
  server) that stays on. That person keeps the bot's token and the
  game's saved data. If you're only the Discord admin, ask the host for
  the invite link.
- **One game per server.** Every server the bot is in gets its own
  character, history and players, and servers can't see each other's
  games. One game lives in one channel.
- **Times follow the host's clock.** Polls change over at fixed hours
  in the time zone of the computer the bot runs on, not each player's.
  If your community is mostly in one time zone, it helps if the host
  is too.

---

## 2. Inviting the bot

The host creates the bot once in the
[Discord Developer Portal](https://discord.com/developers/applications)
(New Application → Bot → Reset Token, and the token goes in the bot's
`.env` file as `DISCORD_TOKEN`).

**Privileged intents: leave them all off.** The bot doesn't read
messages, member lists or presence. Players use buttons and slash
commands, so "Message Content Intent", "Server Members Intent" and
"Presence Intent" can all stay switched off.

To invite it, the host makes a link under **OAuth2 → URL Generator**:

- **Scopes:** `bot` and `applications.commands` (the second one is what
  makes the slash commands appear).
- **Bot permissions:**

| Permission | Why the bot needs it |
|---|---|
| View Channels | To see the game's channel |
| Send Messages | To post polls, results, deaths and recaps |
| Embed Links | Polls and results are embeds (the coloured boxes) |
| Attach Files | To show the life's picture or GIF |
| Read Message History | To find its own poll again (to remove the buttons when a vote closes, and to restore them after a restart) |

That's all. It doesn't need Administrator, Manage Messages, Manage
Channels, Mention Everyone or any moderation permission, so don't give
it more than this. The permissions number for this set is `117760`, so
the link looks like:

```
https://discord.com/oauth2/authorize?client_id=YOUR_APP_ID&scope=bot+applications.commands&permissions=117760
```

Open the link, pick your server and press Authorise. The slash commands
usually show up within a few minutes of the bot first coming online. If
they don't, restart your Discord app (Ctrl+R on desktop).

---

## 3. Make a channel for the game

**We strongly recommend a channel just for the game**, for example
`#life-simulator` or `#the-shared-life`. The bot posts a lot: a poll
for every day of the character's life (one to three a day, more on
crazy days), the results, achievements, deaths, epitaph votes, shop and
activity votes, token spells and a weekly recap every Sunday evening.
In a busy general channel the polls get buried and the chat gets
drowned.

A good setup:

- **A category** called something like "🎲 The Shared Life".
- **`#life-simulator`**: the game channel, where the bot posts and
  people vote.
- **`#life-sim-chat`** (optional): a channel to argue about votes,
  plot, mourn and celebrate, so the game channel stays easy to read.
  Votes are buttons, so the game channel can work without any chatting
  at all.

Put a short channel topic on the game channel so newcomers know what it
is, for example:

> One shared life, decided by vote. Press a button on today's poll to
> vote; a D20 decides how it goes. Rules: see the pinned guide.

---

## 4. Channel permissions

Give the bot's role these in the game channel (they come from the
invite, but a channel's own settings can take them away):

- View Channel, Send Messages, Embed Links, Attach Files, Read Message
  History.

If the game channel is **private**, the bot can't see it until you add
it: Edit Channel → Permissions → Add members or roles → pick the bot.

Players need:

- **View Channel** and **Read Message History**, to see the polls.
- **Use Application Commands**, for `/status`, `/shop`, `/token` and
  the rest (on by default for `@everyone`).
- **Send Messages** is optional. Voting uses buttons, so you can make
  the game channel read-only for players (turn Send Messages off for
  `@everyone`) and send the talk to `#life-sim-chat`. Slash commands
  and buttons still work in a read-only channel.

Some ideas:

- **Read-only game channel** (bot can post, players can't type): the
  cleanest result. Pair it with a chat channel.
- **Slow mode** on the game channel if you'd rather let people talk
  there but keep it calm. Slow mode doesn't slow down votes or the bot.
- **An opt-in role**, for example `@Life Sim`, if only some members
  want to play: let that role see the channel and hide it from everyone
  else. Hand the role out with your usual role-picker.

---

## 5. Starting the first life

1. Go to the game channel.
2. Run **`/start`**. The game remembers the channel you ran it in:
   every poll, result and recap is posted there from now on.
   You can give the first life a name and a picture straight away
   (`name`, and `image` to upload or `image_url` for a link), or do it
   later with `/name`.
3. Pick a **pace** with `/pace`: how many polls (days of the
   character's life) there are each day.

| Pace | Polls change over at (host's time) |
|---|---|
| 1 a day | 01:00 |
| 2 a day (the default) | 01:00 and 13:00 |
| 3 a day | 09:00, 13:00 and 19:00 |

   On a crazy day there's also a new poll every two hours from 09:00 to
   01:00. You can change the pace at any time: the open poll still
   closes at its own time.

4. Optionally set how often players can start a shop, house hunting or
   activity vote, with `/shoplimit`, `/homelimit` and `/activitylimit`
   (0 to 3 a day, default 1;
   0 turns it off). Each of those votes lasts an hour.
5. Pin the player guide (or a link to it) in the game channel.

That's it: after `/start` the game runs itself. When the character
dies, the channel votes on their epitaph, and an admin starts the next
life with `/start` again.

---

## 6. The admin commands

These need the Administrator permission (see the next section).

| Command | What it does |
|---|---|
| `/start` | Starts the game in this channel, or the next life after a death. Optional name and picture |
| `/name` | Gives the current life a name and/or a picture or GIF (PNG, JPG, GIF or WEBP, up to 8 MB, or an https link) |
| `/portrait` | Gives one of the game's characters a picture, the same way: pick who from the list (Pib, Grizelda, the rival, the partner, the pets...), then upload or link it. When a poll features them, their picture shows big on the poll, and in `/gallery`. Pictures stay for every life. Pick someone and give no picture to see the one they have, or set `remove` to take it away |
| `/pace` | 1, 2 or 3 polls a day |
| `/shoplimit` | How many `/shop` votes players can start a day (0 to 3) |
| `/homelimit` | How many `/home` votes players can start a day (0 to 3) |
| `/activitylimit` | How many `/activity` votes players can start a day (0 to 3) |
| `/nextday` | Closes the open poll now and works out the result, instead of waiting for the change-over |
| `/reset` | **Wipes the current character** and starts over from scratch, with nothing inherited from the old life. There's no undo and no "are you sure?", so be careful |

Everyone else can use `/status`, `/achievements`, `/story`, `/voters`, `/hall`,
`/deaths`, `/recap`, `/gallery`, `/casefile`, `/predict`, `/shop`, `/home`, `/activity` and `/token`.

---

## 7. Who counts as an admin

The bot checks the **Administrator** permission itself. A moderator
role with lots of permissions but without Administrator can't run
`/start`, `/pace` or the others: they get "You need administrator
permissions to do that."

Server Settings → Integrations can *hide* commands from people, but it
can't let someone without Administrator use the admin commands. If you
want a "game master" who isn't a full admin, that isn't possible yet:
ask the host.

The bot never pings `@everyone`, `@here` or a role, whatever a nickname
or a life's name says, so it doesn't need the Mention Everyone permission.

---

## 8. Keeping commands tidy

Under **Server Settings → Integrations → (the bot) → Manage**, you can
choose where each command can be used and who sees it:

- **Limit the player commands to the game channels** (`#life-simulator`
  and `#life-sim-chat`), so `/shop` and `/token` don't clutter the rest
  of the server. They post in the game channel anyway: a shop vote or a
  token spell started anywhere else is announced in the game channel.
- **Admin commands are already hidden** from everyone without
  Administrator, so players don't see `/reset` in their command list.

---

## 9. Moving the game to another channel

The game stays in the channel where its first poll was posted. To move
it:

1. Run `/nextday` to close the open poll.
2. In the new channel, run `/start` before the next change-over hour.

The next poll is posted in the new channel and the game stays there.
The character, history and players come along; nothing is lost.

**Move the game before you delete or archive its channel.** If the
channel disappears while a poll is open, that poll can't close, and
`/start` refuses to start a new one elsewhere. Getting it unstuck then
needs the host.

---

## 10. Useful tips

- **Notifications.** The bot never pings anyone, so it won't wake
  people up, but the channel is busy. Suggest players set it to
  "Only @mentions" and check in when they like. If you want to remind
  people to vote, ping your opt-in role yourself now and then.
- **Pin the essentials**: the player guide and, after each `/start`,
  the message introducing the new life.
- **Pick a pace that suits your server.** A quiet server is happier
  with 1 or 2 polls a day, so each one gathers enough votes. Busy
  servers can go to 3.
- **Use `/nextday` sparingly.** It skips the rest of a poll's voting
  time; handy for testing or when everyone has voted, unfair when
  people are still on their way.
- **The bot can go offline safely.** When it comes back, open polls and
  votes get their buttons back, and a poll that should have closed while
  it was away is closed straight away. Nothing is lost.
- **Back up the saved game.** All games are saved in the host's `data/`
  folder (the database, the life pictures and the character pictures). Copying that folder now
  and then is all the backup it needs.
- **Give each life a look.** A name and a picture with `/name` makes
  every poll and result feel like *someone*. Players love voting on it.
  Pictures for Pib, the rival and the others with `/portrait` do the
  same for the people around them.
- **Let new players find it.** A line in your welcome or rules channel
  ("Vote on a shared life in #life-simulator!") brings people in.

---

## 11. When something goes wrong

| Problem | Likely cause and fix |
|---|---|
| The slash commands don't appear | The invite was missing the `applications.commands` scope: invite again with both scopes. Or wait a few minutes and restart Discord |
| "The application did not respond" | The bot is offline. Ask the host to start it |
| "You need administrator permissions to do that." | Your role doesn't have Administrator (see section 7) |
| `/start` says a voting session is already active | The game is already running. To move it, see section 9 |
| No new poll appeared | The bot can't post in the game channel (check its permissions, section 4) or the bot is offline. If the channel was deleted, ask the host (section 9) |
| Polls show as plain text, with no picture or coloured box | The bot is missing Embed Links or Attach Files in the channel |
| Buttons stay on old polls after a restart | The bot is missing Read Message History in the channel |
| Polls change over at odd times | They follow the host computer's clock (section 1) |
| A picture won't upload with `/name` or `/portrait` | It must be PNG, JPG, GIF or WEBP and 8 MB or less. Or give an https link instead |
