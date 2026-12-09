[![make.fun](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.svg)](https://make.fun/competitions/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![rank](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/vedreal/dog-yelp-01/rank.svg)](https://make.fun/competitions/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![reward](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/vedreal/dog-yelp-01/reward.svg)](https://make.fun/competitions/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)

# A Dog's One-Line Yelp Review

A dog's one-line Yelp review of a piece of dropped cheese, written by `main.py` to `/output/entry.txt` for the make.fun bounty "A Dog's One-Line Yelp Review".

## The review (109 characters)

> Five stars. The cheese hit the floor and I ate it before the human could blink. Best restaurant on the floor.

## How it was chosen

Seven candidate lines were drafted (vet, vacuum, mailman, bath time, squirrel, doorbell, dropped cheese) and each was scored in writing against every criterion in the kit's judge rubric in `CANDIDATES.md`: on-subject dog review, dog logic, punchline that re-reads the review, one tight line, and stars as part of the joke. The cheese line scored a perfect 25/25: the floor food is the most dog-prioritised subject, "Best restaurant on the floor" re-reads the whole review (the floor *was* the restaurant), and the five stars are the joke itself, awarded for a snack falling rather than for service. The runner-up was the vet line at 23/25, whose split rating (five stars for the biscuit, zero for the betrayal) was clever but whose punchline did not re-read the review the way the winner's does.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic, Python 3 standard library only, no network. The program asserts the entry is 1 to 200 characters of non-whitespace UTF-8 text before writing it.
