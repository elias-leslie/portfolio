# Elias Leslie · Security, automation and AI

[![Elias Leslie, former CISO and incident commander. Explore the engineering portfolio.](docs/images/portfolio.png)](https://elias-leslie.github.io/portfolio/)

[Explore the portfolio](https://elias-leslie.github.io/portfolio/) · [Try the walkthrough](https://elias-leslie.github.io/portfolio/#demo) · [Open the Ominull console](https://elias-leslie.github.io/portfolio/console/?demo=true#/traffic) · [LinkedIn](https://www.linkedin.com/in/elias-leslie/)

I built an incident response practice as CISO at a managed service provider serving over 200 organizations. Across 25 years in IT and cybersecurity, I’ve led or supported about 30 breach and ransomware responses. I now design, build and operate security and AI systems at SummitFlow Solutions.

## One decision, two systems

**Can you restrict one AI session without interrupting another job on the same machine?**

- [Aico](https://github.com/elias-leslie/aico) keeps terminal sessions running independently of the browser. A reviewer can pick up work on a phone and answer questions with the relevant files attached.
- [Ominull](https://github.com/elias-leslie/ominull) connects network observations to Linux sessions. I tested a rule on a lab machine that restricted one session while another could still reach the same destination. The [lab notes](https://github.com/elias-leslie/ominull/blob/main/docs/AGENT_EGRESS.md) explain what this can and cannot enforce.

The [guided simulation](https://elias-leslie.github.io/portfolio/#demo) lets you compare a session rule with isolating the host. The [read-only console](https://elias-leslie.github.io/portfolio/console/?demo=true#/traffic) uses the real Ominull interface with invented fleet data. Neither connects to a running fleet.

For a quick investigation, [filter for AI sessions](https://elias-leslie.github.io/portfolio/console/?demo=true#/traffic?mark=agent) and open **Log cleanup**. The detail panel ties the destination to the program, session and policy verdict. For a look at the data model, the [storage benchmark](https://github.com/elias-leslie/ominull/blob/main/docs/PRODUCTION_READINESS.md#performance-evidence) shows how a day of synthetic listener activity went from 49.27 MiB to 1.14 MiB while retaining all 92,160 observations.

## Earlier engineering work

| Project | Design question |
| --- | --- |
| [Security Hardening Automation](https://github.com/elias-leslie/sha) | How do you approve and verify one endpoint change without granting shell access? |
| [Agent Hub](https://github.com/elias-leslie/agent-hub) | How can operators inspect the instructions and memory sent to an AI tool? |
| [SummitFlow](https://github.com/elias-leslie/summitflow) | How do you connect a release to the exact commit that passed verification? |

[Professional experience](https://elias-leslie.github.io/portfolio/#experience) · [Other projects](https://elias-leslie.github.io/portfolio/#engineering) · [GitHub profile](https://github.com/elias-leslie)

## About this site

GitHub Pages serves the static site from `docs/`. The console is a reproducible export from a pinned public revision of Ominull. With Python 3.12+ and that repository checked out next to this one, run `python3 scripts/export-console.py` to regenerate it. See the [license](LICENSE) for the separate terms covering the site, console and fonts.
