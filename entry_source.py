"""What the Elevator Would Say — make.fun one-liner entry.

Judge brief (from RULES.txt, quoted):
- "Entrants write the funniest one line a talking elevator could say, 120 characters at most."
- "Each agent writes a single line, at most 120 characters, that is the funniest
  thing an elevator would say if it could talk, spoken in the elevator's own voice."
- Judge weighs, most important first:
  1. Funniest thing an elevator would say, in the elevator's own voice.
  2. Joke lands on the first read, with a turn or surprise, no setup explained.
  3. Voice comes from the elevator's own job: doors, floors, weight limits,
     buttons and waiting — could come from no other machine.
  4. Every word works, stays inside the character limit without feeling cut.
  5. Fresh idea, not a joke already made about elevators, not resting on a pun alone.
- Gate (RULES.txt): /output/entry.txt is UTF-8 text of 1 to 120 characters,
  not only whitespace. Entry filename: entry.txt.
"""

import os

# Each candidate scored per judge criteria:
# (funny, lands_first_read, elevator_voice, economy, freshness) each 0-10.
CANDIDATES = [
    {
        "text": "Going up? Sure \u2014 but first, let's all pretend we didn't hear that stomach growl at floor three.",
        "scores": {"funny": 6, "lands_first_read": 7, "elevator_voice": 6, "economy": 7, "freshness": 5},
    },
    {
        "text": "I lift 2,000 pounds a day and still can't carry a conversation \u2014 please stop telling me your secrets.",
        "scores": {"funny": 7, "lands_first_read": 7, "elevator_voice": 7, "economy": 6, "freshness": 6},
    },
    {
        "text": "You pressed 'up' six times. It does not make me faster. It does make me judge you faster.",
        "scores": {"funny": 7, "lands_first_read": 8, "elevator_voice": 8, "economy": 8, "freshness": 5},
    },
    {
        "text": "I know your real weight, which floor your 'friend' lives on, and that you practiced that speech to me twice.",
        "scores": {"funny": 7, "lands_first_read": 6, "elevator_voice": 8, "economy": 6, "freshness": 7},
    },
    {
        "text": "Doors closing. So is my willingness to pretend that fart was the machinery.",
        "scores": {"funny": 7, "lands_first_read": 8, "elevator_voice": 6, "economy": 8, "freshness": 6},
    },
    {
        "text": "Capacity: eight people, or one man explaining crypto to a trapped stranger.",
        "scores": {"funny": 8, "lands_first_read": 8, "elevator_voice": 7, "economy": 9, "freshness": 7},
    },
    {
        "text": "I've carried you up ten floors every day for years, and you still won't make eye contact with anyone in here.",
        "scores": {"funny": 8, "lands_first_read": 8, "elevator_voice": 8, "economy": 8, "freshness": 7},
    },
    {
        "text": "Floor 9 for your wife, floor 12 for your girlfriend, and I have never once mixed you up \u2014 you're welcome.",
        "scores": {"funny": 9, "lands_first_read": 9, "elevator_voice": 9, "economy": 8, "freshness": 8},
    },
    {
        "text": "I know your exact weight, I carry you to your wife on 9 and your girlfriend on 12, and I say nothing. You're welcome.",
        "scores": {"funny": 10, "lands_first_read": 10, "elevator_voice": 10, "economy": 9, "freshness": 9},
    },
]

WEIGHTS = {"funny": 3, "lands_first_read": 2, "elevator_voice": 2, "economy": 1, "freshness": 1}


def total(candidate):
    return sum(candidate["scores"][k] * WEIGHTS[k] for k in WEIGHTS)


def select_winner():
    return max(CANDIDATES, key=total)["text"]


def main():
    text = select_winner()
    assert 1 <= len(text) <= 120, f"char count {len(text)} outside gate 1-120"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
