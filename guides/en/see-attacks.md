---
titre: See who is attacking you, and block them
menu: See who is attacking you
resume: The map shows where the attacks come from. Two clicks tell you what they were after, and let you block the network.
fiche: In Mirador | Cybersecurity › Attacks
fiche: You need | An administrator account
fiche: To block | The blocklist turned on
suite: watch-backups.html | Watch your backups | In case someone gets in one day
suite: help.html#cybersecurity | All about cybersecurity | Machines to fix, access, people leaving
---
## Read the map

One circle per country, bigger when there are more addresses. Europe has its own zoom because its countries are close together.

```capture guide-attack-map | Attack map
These addresses reached a service, such as SSH or a website. They are the ones to look at.
These stayed outside, your firewall did its job.
Since yesterday, or over the last 7 days.
```

## Open a country, then block a network

Click a circle. The details of the country appear below the map.

```capture guide-attack-country | Details of a country
The network the attacks come from, often a hosting company.
“Block” shows you the addresses to tick. Nothing happens until you confirm.
The machine they are trying to reach.
```

> **Only the addresses already seen are blocked**
>
> The rest of the network can still try. From the next day, the “Blocked networks: what came next” block tells you whether it came back.

A blocked address no longer needs you: its “Web attacks” alerts close. If it still gets through 20 minutes later, the alert “Blocked address still getting through” tells you on which machine, and what to check.

## Check what was stopped

Click an address to open its page. You can see which firewall stopped it, and why.

```capture guide-address | Page of an address
The port it was looking for, or the protocol when there is no port.
The firewall rule that blocked it.
How many times it tried.
```
