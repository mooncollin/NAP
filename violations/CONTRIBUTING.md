# Contributing

## Adding an official record

Create one file in `data/officials/`, named for the act, for example:

`data/officials/2025-hr1-house-smith-john.json`

Fields (see `schema/official-record.schema.json`):

- `id` — unique, lowercase, hyphens. Match the filename without `.json`.
- `official` — the person's name as it appears in the source.
- `office` — the office held at the time of the act.
- `level` — `federal`, `state`, `county`, or `city`.
- `location` — where the office sits, for example `United States`, `Nebraska`, `Douglas County, Nebraska`, `Omaha, Nebraska`.
- `act_type` — `vote`, `sponsorship`, `signing`, `executive-order`, `levy`, `budget`, or `other`.
- `measure` — the bill, ordinance, order, or resolution, with its number where it has one.
- `date` — the date of the act, `YYYY-MM-DD`.
- `category` — one of the categories in the README.
- `description` — one plain sentence saying what the person did.
- `source_url` — the official source showing this individual's act. Roll calls, clerk journals, legislature vote pages, the Federal Register, published minutes.

One file per person per act. A vote by thirty people is thirty files; that keeps pull requests small and avoids merge conflicts when several people add records at once.

## Adding a Reddit entry

Create one file in `data/reddit/`, named for the user and date, for example:

`data/reddit/2026-01-15-example-user.json`

Fields (see `schema/reddit-entry.schema.json`):

- `id` — unique, lowercase, hyphens. Match the filename without `.json`.
- `username` — the Reddit username, without the `u/`.
- `permalink` — the full permalink to the comment or post.
- `subreddit` — where it was posted, without the `r/`.
- `date` — the date posted, `YYYY-MM-DD`.
- `quote` — the verbatim text showing the advocacy. Copy it exactly.
- `category` — one of the categories in the README.
- `note` — optional, one sentence of context if the quote needs it.

## Before you open the pull request

Run the validator:

```
python3 scripts/validate.py
```

It checks required fields, categories, dates, URLs, and duplicate ids. It cannot check whether the source actually shows the act or the quote is really advocacy — that is the review.

## Review

A reviewer checks three things:

1. The source resolves and shows this person's own act, or the quote verbatim.
2. The act or quote meets the standard in the README.
3. The category and description are accurate and plain.

If whether it counts is a judgment call, the reviewer flags it for the maintainer instead of merging.
