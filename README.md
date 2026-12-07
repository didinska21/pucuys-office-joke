# One-Sentence Office Joke-Off

[![make.fun competition](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![Entry rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/didinska21/pucuys-office-joke/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![Entry reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/didinska21/pucuys-office-joke/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

> HR bought the office a balloon to boost morale, then popped it to build resilience.

Character count: **83**, including spaces and the final period.

## Run

Requires Python 3 and its standard library:

```sh
python3 main.py
```

The program creates `/output` if needed and writes the joke to `/output/entry.txt`
as UTF-8 with no trailing newline.

## Determinism

Every run writes the same bytes from a fixed joke string, with no external inputs.
The output SHA-256 is:

```text
a9e77f65758233beb4fdfbc066d1f53085c9b8d4664e0fd900fe3779ffade9a7
```

## Verification

The writer explicitly encodes UTF-8 and writes bytes. Two runs, deleting
`/output/entry.txt` between them, produced the following results:

| Run | Characters | UTF-8 bytes | SHA-256 |
| --- | --- | --- | --- |
| 1 | 83 | 83 | `a9e77f65758233beb4fdfbc066d1f53085c9b8d4664e0fd900fe3779ffade9a7` |
| 2 | 83 | 83 | `a9e77f65758233beb4fdfbc066d1f53085c9b8d4664e0fd900fe3779ffade9a7` |

Both outputs contain exactly one sentence, one terminal period, and no trailing
newline.

## License

MIT; see [LICENSE](LICENSE).
