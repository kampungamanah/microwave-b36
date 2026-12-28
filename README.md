[![make.fun · u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![rank](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/kampungamanah/microwave-b36/rank.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![reward](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/kampungamanah/microwave-b36/reward.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)

# One Polite Rule for the Office Microwave

`main.py` scores 14 candidate signs in-program against the brief — polite
opener, shared-microwave subject, concrete specifics, a known grievance,
a punchline final clause, sign-crisp length, and a penalty for scolding
words — asserts the outright winner, and writes it to `/output/entry.txt`.

Output (69 characters, under the 160-character gate):

> Please, no 3-min fish soup at 12:05: our 900W microwave will testify.

Four concrete specifics: `3-min`, `fish soup`, `12:05`, and `900W`. The
polite plea names the classic reheated-fish grievance and ends on the
pointed punchline that the microwave itself will testify.

Run: `python3 -P -s main.py` (writes `/output/entry.txt`; set
`ENTRY_OUTPUT` to redirect locally). Deterministic: two runs are
byte-identical.
