---
titre: Get the alerts
resume: At first, Mirador works out the alerts but sends nothing. You have time to see whether they suit you, then you turn them on.
fiche: In Mirador | Settings › Notifications
fiche: You need | An administrator account
suite: see-attacks.html | See who is attacking you | The map, and the button to block them
suite: server-administration.html | Silences from the command line | For your maintenance scripts
---
## See what would go out

Open the Alerts page. Everything there would have been sent to you. If an alert is no use to you, now is the time to adjust it.

```capture guide-alerts | Alerts page, grouped by machine
You are on it? Open this menu and pick a duration next to “Acknowledge”: Mirador stops reminding you.
Working on the machine? One hour of silence for all its alerts.
What already happened, with the times.
```

An alert goes off too early? Open it and click “Set up”. You change its threshold for that machine, its group or the whole fleet.

## Choose where the messages go

One channel is enough to start with. Telegram is the quickest to set up, and you can add a second one that takes over if the first goes down.

```capture guide-channels | Notifications page
Click the channel you want: Telegram, the app, an email…
Once the test message has reached you, enable sending.
```

## Test before you rely on it

Each channel has a “Test” button. Wait until you see the message on your phone, then click “Enable sending”. Shadow mode ends, and the next alerts really go out.

> **Plan for Mirador itself going down**
>
> If the server stops, it can no longer warn you. The heartbeat, further down the same page, sends a sign of life to an outside service that rings in its place.
