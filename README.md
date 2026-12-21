[![make.fun](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/kampungamanah/good-girl-b29/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/kampungamanah/good-girl-b29/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

# Good Girl-Inspired Kitchen Perfume

A program that writes one short DIY recipe for an inspired-by perfume built
only from the public Carolina Herrera Good Girl notes, for the make.fun
bounty "Good Girl, Inspired: A Kitchen Perfumery Recipe".

## Mechanism

`main.py` builds the recipe text from a structured ingredient table (note,
grams, role) and validates it in-program before writing it to
`/output/entry.txt`:

- 1–1000 characters, UTF-8, not only whitespace (the sealed gate);
- all seven notes named exactly — almond, coffee, tuberose, jasmine sambac,
  tonka bean, cacao, vanilla — each with its gram weight;
- the gram weights are parsed back out of the printed recipe text and
  summed in-program: oils total 6.0 g, plus 24.0 g perfumer alcohol = a
  30.0 g batch at 20% fragrance strength, cross-checked against the table
  so printed weights can never drift from the formula; the 15 g tester
  halves are likewise parsed and checked (3.0 g + 12.0 g);
- a curing time in days, a patch-test mention, broken-skin and dilution
  safety, a worked 15 g small-batch example, six numbered steps, four
  failure fixes, and a storage note.

The program is deterministic, standard library only, and uses no network.

## Winner benchmark and counts

Built to meet or beat the quantified-formula benchmark:

- grams per ingredient with a stated total batch size: 7 note weights in a
  6.0 g oil blend, 24.0 g alcohol, 30 g total (21 gram amounts in the text);
- numbered beginner steps with timing: 6 steps (stir 1 min, stir 1 min,
  stir 2 min, shake 30s, daily shaking for 7 days, strip-test);
- maceration/cure time in days: 14–21 days, plus 7 more if harsh;
- patch-test and allergen safety: 24h inner-elbow patch test, stop on
  red/itchy/burning, keep off broken skin and eyes, away from flames,
  maximum 20% fragrance, vanilla/coffee/tonka irritation caution;
- worked small-batch example: 15 g tester by halving all grams
  (3.0 g oils + 12.0 g alcohol);
- failure fixes: 4 (too sweet, coffee bitter, florals lost, fades fast),
  each with gram adjustments;
- storage: dark, cool, sealed; use within 6 months;
- recipe length: 990 characters (limit 1000), counted and asserted
  in-program.

Note proportions read true to the brief: a bright floral heart (tuberose
1.2 g, jasmine sambac 1.2 g), a coffee–cacao middle (1.0 g, 0.5 g), and a
sweet almond–tonka–vanilla base (0.8 g, 0.7 g, 0.6 g), all weighable to
0.1 g on a kitchen scale.

## How to run

```sh
python3 main.py
```

This validates the recipe and writes it to `/output/entry.txt`, printing
the character count, gram-amount count, per-note parsed weights, the
parsed oil and batch totals, and the fix/storage check. Running it twice
produces byte-identical output.
