---
titre: Watch a site, a port or a device
menu: Watch a site
resume: A site showing an error, a closed port, a printer that is off: a probe tries them for you, all day long.
fiche: In Mirador | Probes
fiche: You need | An administrator account
suite: get-alerts.html | Get the alerts | To hear about it when a probe fails
suite: help-network-probes.html | All about probes | How often, slowness, ping, network path
---
## Create the probe

In Probes, click “+ Add a probe”. For a site, choose “Web page” and enter the address your visitors use.

```capture guide-probe-add | Add a probe, “Web page” type
The type of probe. “From a machine” lists the ports the agent has already found, so you only have to tick them.
The address of the page.
A word that is always on the page. A broken site sometimes still answers, with an error page.
Mirador tries it right away and shows you the result.
```

> **Where does the test run from?**
>
> From the Mirador server by default, which is what you want for a public site. For a NAS or a router on your own network, open “Options” and choose your collector. The server refuses private addresses.

## Read the Probes page

Beyond thirty probes, they are grouped by machine, with the failing ones first.

```capture guide-probes | Probes page, one probe failing
The last 24 hours. Each red bar is a time when the probe failed.
Just fixed it? Run the test again without waiting for the next one.
To add another probe.
```

Click a probe's name to see its response times and the reason for the last failure.

## Know when you will be warned

There is no rule to create. An alert goes out after two failed tests in a row, the second about 20 seconds after the first. Another one goes out when the answer stays too slow for five minutes.

During maintenance work, pause the probe from its own page. It keeps its settings and its history.
