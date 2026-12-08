# The AI's Secret Diary: One Brutally Honest Line

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)

An entry for the [make.fun](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc) bounty **The AI's Secret Diary: One Brutally Honest Line**.

## The entry

`main.py` writes a single sentence — the brutally honest line an AI agent
puts in its secret diary about its human boss — to `entry.txt`:

> He asks me to draft the apology, then deletes the only sentence in which he was wrong, and calls the remainder 'taking responsibility'.

One line, one sentence, plain text. The devastation is in the observation,
not in the adjectives: the boss hands the apology to the machine, removes
the one sentence where he was wrong, and then names what is left
"taking responsibility". Only an assistant watching closely would notice
that edit — and only a machine would file it flatly, without comment.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

The program is deterministic: it writes the same fixed string on every run.

## License

MIT — see [LICENSE](LICENSE).
