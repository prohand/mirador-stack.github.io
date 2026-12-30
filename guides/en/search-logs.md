---
titre: Search the logs
resume: The logs from all your machines and containers are in one place. Find an error without opening ten terminals.
fiche: In Mirador | Logs
fiche: You need | At least one agent installed
suite: get-alerts.html | Get the alerts | Choose where they arrive
suite: help-alerts.html | Help on alerts | The settings in detail
---
## Find the right lines

Open Logs and type a word. Mirador looks for whole words. For an exact phrase, put it in quotes: `"connection refused"`.

```capture guide-logs | Logs page, searching for “error” over 6 hours
One or more words. The field next to it removes what gets in your way.
Keep only the errors, or the warnings as well.
Messages that are almost the same, counted together. Very handy when a program repeats the same error a thousand times.
Be warned the next time these lines arrive.
```

On the chart, drag to zoom in on the moment you care about. The list follows.

## Start from an alert

You got an alert and want to know what was going on at the time? Open the alert's page or the machine's page: the logs from the same period are already there, next to the charts.

## Be warned next time

When a search shows you a real problem, turn it into an alert. Click “Alert”, then “Alert on this search”.

```capture guide-log-alert | An alert based on the search
How many lines it takes to trigger the alert, and over how long. Each machine is counted separately.
The severity. It also decides how you are notified.
```

The alert counts lines that arrive from now on. Older ones don't trigger it.

> **A search you run often?**
>
> Save it with “★ Searches”. You will also find a few ready-made ones there, such as system errors over the last 24 hours.
