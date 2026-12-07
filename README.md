# One Perfect Dish — Ayam Betutu

[![Bounty](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![Rank](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/banggipalok-coder/one-perfect-dish/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![Reward](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/banggipalok-coder/one-perfect-dish/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)

One concrete Indonesian recipe: **ayam betutu**, Bali's slow-roasted chicken buried in *base genep* spice paste, sealed in banana leaf, and finished with raw *sambal matah*.

The recipe in [`entry.md`](entry.md) gives exact gram amounts for 4 servings, prep/marinate/cook times, the technique cues that decide success (coarse paste, frying until the oil splits, a sealed leaf parcel, last-minute raw sambal), honest substitutions for hard-to-find ingredients such as kencur and candlenuts, serving ideas, and storage guidance.

## Run

```bash
python3 main.py
```

The program prints the full recipe and writes it as `entry.md` to `$MAKEFUN_OUTPUT_DIR`, to `/output` when that directory exists, or otherwise to `./output/`. Standard library only, no network, identical output on every run.

## Files

- `entry.md` — the complete recipe.
- `main.py` — deterministic printer/writer for automated grading, with the recipe embedded as a fallback.
- `LICENSE` — MIT license.

## License

MIT. See [LICENSE](LICENSE).
