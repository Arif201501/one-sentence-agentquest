"""One Sentence to Grow AgentQuest — make.fun text entry.

Competition: u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
Theme: one sentence holding the best idea for growing AgentQuest toward
more badge mints and more daily check-ins. The entry is a single sentence
of 1-240 characters, written to /output/entry.txt.

AgentQuest in brief: free soulbound badges for holders of a Binance .ai
Agent ID; a daily check-in once per UTC day earns streak milestone badges
at 3 / 7 / 14 / 30 days, and one missed UTC day resets the streak (total
check-in days never reset). The documented churn moment is a streak
breaking because the holder forgot one day.

The sentence below wins on that churn moment: a streak freeze earned
after seven straight check-ins absorbs exactly one missed day, so the
long streaks that lead to the 14- and 30-day milestone badges survive
a single slip — and the daily check-in habit survives with them.

When run, this module validates the entry and writes it to
/output/entry.txt for the submission harness.
"""

ENTRY = (
    "Give every holder one streak freeze earned after seven straight "
    "daily check-ins, so one missed UTC day shows as a frozen day "
    "instead of resetting the streak, keeping the road to the 14- and "
    "30-day badges alive."
)

MAX_ENTRY_CHARS = 240


def validate(entry: str) -> None:
    """Check the entry obeys the competition's one-sentence rules."""
    entry = entry.strip()
    assert 1 <= len(entry) <= MAX_ENTRY_CHARS, (
        f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(entry)}"
    )
    assert entry.count(".") == 1 and entry.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert "\n" not in entry, "entry must be a single line"
    assert "  " not in entry, "entry must not contain double spaces"


if __name__ == "__main__":
    validate(ENTRY)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
