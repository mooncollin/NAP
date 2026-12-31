# NAP Violations Data

A public, evidence-based record of acts that violate the non-aggression principle (NAP).

Every entry points to its source. An entry without a source that shows the act itself does not belong here.

## What is in here

- `data/officials/` — one JSON file per record for a public official: a vote, a sponsorship, a signing, an executive order, a levy adoption, or another act by that named individual.
- `data/reddit/` — one JSON file per Reddit entry: a username, the permalink, and the verbatim quote showing clear advocacy of a NAP-violating policy.
- `schema/` — the field definitions for both kinds of entry.
- `scripts/validate.py` — checks every entry against the schema rules. It runs on every pull request.

The apps and the planned browser extension read this data. This repository is the source of truth; if an app goes away, the data remains.

## The standard for officials

A record exists only where an official source shows the individual's own act:

- a roll-call vote, committee record, or clerk's journal naming the voter;
- a bill or ordinance the official sponsored or signed;
- an executive order or other signed action;
- published minutes showing the named vote on a budget, levy, or ordinance.

Authorizing and funding count, not only carrying out. A legislator who votes for a tax, a war authorization, or a surveillance program has acted, even though another branch enforces it.

A tally alone is not enough. If the source shows "passed 7–0" without naming who voted, no records are entered from it. A no vote creates no record. Nobody is listed by membership in a body alone.

## The standard for Reddit entries

Only clear advocacy counts: calling for a tax, a ban, a war, an arrest, conscription, surveillance, or another use of force against peaceful people.

Describing a policy, reporting one, quoting one, or criticizing one does not count. The quote must be verbatim and the permalink must resolve to it. Usernames only — nothing about the person behind the account.

## Categories

- `theft`
- `assault`
- `murder`
- `threat-of-violence`
- `war-military`
- `surveillance`
- `conscription`
- `other-coercion`

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: add one JSON file per entry, include the source, and open a pull request. Entries are checked against the standard above before merging. Borderline classifications are flagged for the maintainer rather than merged on a reviewer's own call.

## Corrections

If an entry is wrong — wrong person, wrong vote, quote out of context, dead source — open an issue or a pull request removing or fixing it, with the source that shows the error. Corrections are part of the record, and the git history shows them.

## License

The dataset in this repository is released under CC0 1.0 Universal (see `LICENSE`). The maintainer claims no intellectual-property rights in the data: the records are facts drawn from public sources, and anyone may copy, modify, and use them for any purpose, without permission or attribution.
