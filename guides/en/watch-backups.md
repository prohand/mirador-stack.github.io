---
titre: Watch your backups
resume: A backup that fails makes no noise. Mirador watches for you, and warns you about a failure, a delay or an odd size.
fiche: In Mirador | Infrastructure › Backups
fiche: Recognised | Proxmox, restic, borg, Veeam…
suite: backup-restore.html | Back up Mirador itself | Encrypted copies and restore
suite: get-alerts.html | Get the alerts | To hear about it the same morning
---
## See what failed

Problems come first. One line per backup, whatever the tool.

```capture guide-backups | Backups page
How many to look at this morning. If it says zero, you can move on.
The error message from the tool, without digging through its logs.
The backup should have run, and nothing was heard from it.
```

Mirador also looks at the duration and the size. A 2 GB backup instead of 6 may have “succeeded”, but it deserves a look.

Click the small squares of a backup: you see its last runs, and why one of them is orange.

## Track what Mirador found

At the bottom of the page, Mirador offers the backups it recognised. Until you track them, they never alert.

```capture guide-backups-detected | Detected backups
Tick the ones that matter to you.
“Track the selection”: Mirador then expects them every day, with a 2-hour margin.
One backup is different, once a week for example? “Track” sets how often it is expected.
```

A Proxmox backup sent to your Proxmox Backup Server is seen on both sides. Mirador then puts the second one under “Already covered”.

## Find what is not backed up

This is often where the bad surprises hide: the VM added in a hurry on a Friday, and never put in a backup job.

```capture guide-coverage | Coverage tab
The Coverage tab lists the VMs and machines without any known backup.
This machine does not need one? Say so here, with the reason, and it leaves the list.
```

## Add a tool Mirador does not know

Click “Add a backup”. Mirador gives you a secret address, which your script calls when it is done. It works like Healthchecks.io.

```terminal
$ if ./my-backup.sh; then curl -fsS "$ADDRESS"; else curl -fsS "$ADDRESS/fail"; fi
```

No call at the expected time? Mirador counts the backup as late, and tells you.

> **Mirador watches, it does not touch anything**
>
> It does not start backups and does not restore anything. Do a real restore test now and then: the Restore tests tab keeps the date and reminds you.
