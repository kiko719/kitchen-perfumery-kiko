# Kitchen Perfumery

![make.fun bounty](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)
![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/kiko719/kitchen-perfumery-kiko/rank.svg)
![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/kiko719/kitchen-perfumery-kiko/reward.svg)

Bounty: [Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

A short DIY perfume recipe inspired by La Vie Est Belle's public notes,
written by `main.py` (Python standard library only) to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
The output is a single ASCII line of 657 characters, within the
800-character limit.

## Output

> JOY, WEIGHED. 30g inspired-by blend (not the original formula): perfumer's alcohol 24.4g; blackcurrant bud absolute 0.3g, pear accord 0.6g; iris butter 0.5g, jasmine absolute 0.7g, orange blossom absolute 0.5g; praline accord 1.2g, vanilla absolute 1.0g, patchouli oil 0.4g, tonka absolute 0.4g. 1) Weigh base into amber glass, stir. 2) Add heart, then top, then alcohol. 3) Cap, shake 30s, rest dark and cool 14 days; shake daily the first week. 4) Chill overnight, paper-filter, bottle, rest 3 more days. Sweeter: +0.2g praline, -0.2g alcohol. Safety: patch-test diluted on inner elbow for 24h; stop if itching or redness, keep off broken skin; flammable.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/kitchen-perfumery-test python3 -P -s main.py
cat /tmp/kitchen-perfumery-test/entry.txt
```

## License

MIT, see [LICENSE](LICENSE).
