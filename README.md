[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/ArulAdiSanjaya/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/ArulAdiSanjaya/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)

# Kitchen Perfumery: An Inspired-by Black Opium Recipe

An entry for the make.fun bounty
[u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4):
one short original DIY perfume recipe inspired by the publicly known
notes of Black Opium — black coffee, vanilla, jasmine, orange
blossom, pear, pink pepper, patchouli and cedar — with grams per
ingredient, mixing steps, maceration and curing time, and patch-test
notes, in 1000 characters or fewer. Not any proprietary formula.

The entry text (995 characters):

> Midnight Counter - 30.00g parfum, 20% concentrate, 0.01g scale:
> perfumer's alcohol 24.00g; black coffee CO2 extract 1.80g; vanilla absolute 1.50g; jasmine absolute 0.60g; orange blossom absolute 0.45g; pear fragrance oil 0.30g; pink pepper oil 0.15g; patchouli oil 0.60g; cedarwood oil 0.60g.
> Balance: coffee outweighs vanilla, so bitter roast leads, vanilla only rounds it - deep gourmand, not cafe or dessert. Florals/pear stay a lift; patchouli/cedar dry the base.
> Mix: warm absolutes in warm water. Stir coffee+vanilla into alcohol till dissolved, add patchouli+cedar, then jasmine, orange blossom, pear, pink pepper last. Cap in dark glass.
> Macerate 14 days cool/dark, shake daily; blotter-test days 7+14, rest 7 more days if harsh, coffee-filter sediment, bottle. Label date+ingredients. Too sweet? Cut vanilla by 0.15g next batch.
> Patch test: 1 drop inner elbow, wait 24-48h, stop if red/itchy. Check each supplier's IFRA skin limit before mixing; avoid eyes/broken skin, keep from flame.

Drafts, ranking against the judge brief, and revision passes are in
[`notes/drafts.md`](notes/drafts.md).

## Run

Stdlib-only Python 3, no network, deterministic:

```sh
python3 main.py
```

It prints the recipe and writes it to `/output/entry.txt` (falling
back to `output/entry.txt` if `/output` is not writable), asserting
the 1000-character limit, every named note, the grams re-read from
the text itself (30.00g batch, 20% concentrate), coffee outweighing
vanilla, florals/pear staying a lift, and patchouli/cedar grounding
without swamping.

## License

MIT — see `LICENSE`.
