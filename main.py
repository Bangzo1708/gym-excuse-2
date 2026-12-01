"""Round-2 entry for "The Funniest Gym Excuse" (u-ronigrv-the-funniest-gym-excuse-59c7324c).

Writes one line -- the funniest excuse for skipping the gym TODAY -- to
/output/entry.txt. Fully deterministic: a single fixed constant, no network,
no randomness, no clock, no environment input.

QUALITY STEP -- three genuinely different candidates, judged against the
brief's five criteria (in order of importance):
  1. Plainly a one-line excuse for skipping the gym today.
  2. Bigger laugh: a turn the reader does not see coming, payoff landing on
     the last few words.
  3. Sounds like something a real person would actually say, grounded in a
     recognisable reason to miss the gym.
  4. One specific, vivid detail, not a vague claim or a joke anyone could
     have written.
  5. Fits in one breath, every word doing work.

Candidate A:
  "I was all set for the gym until my knee started clicking every time I
  stand up, ever since I tried to impress my nephew with a cartwheel at his
  birthday party."
  - Criterion 1: yes, clearly a gym-skipping excuse for today.
  - Criterion 2: strong turn -- a sore knee sounds like a normal excuse,
    then the cause flips it: a grown adult doing a cartwheel to impress a
    child. The payoff ("at his birthday party") lands on the final words
    and reframes the whole line.
  - Criterion 3: very real -- everyone knows the uncle who overdoes it at
    a family party and pays for it the next day.
  - Criterion 4: one vivid, specific detail -- the cartwheel at the
    nephew's birthday party. Nobody else's excuse has that image.
  - Criterion 5: tight, one breath, no padding.

Candidate B:
  "Can't make the gym today -- I spent the morning assembling a flat-pack
  wardrobe and my arms have already done a full workout, just without the
  music or the mirrors."
  - Criterion 1: yes. Criterion 2: decent turn (flat-pack as workout) and
    a neat payoff ("without the music or the mirrors"), but the joke is
    telegraphed halfway through -- the reader sees "already done a workout"
    coming. Criterion 3: very relatable. Criterion 4: flat-pack wardrobe
    is specific, but "already did a workout" is a well-worn excuse shape.
  - Weaker than A on criteria 2 and 4: the surprise arrives earlier and
    the core gag is more familiar.

Candidate C:
  "Skipping the gym today because my gym shoes are still soaking wet from
  when I had to wade across the car park in the rain to rescue my shopping
  trolley."
  - Criterion 1: yes. Criterion 2: weak -- no real turn; wet shoes are a
    mild inconvenience, and the payoff ("rescue my shopping trolley") is
    odd rather than funny. Criterion 3: plausible, but wading across a car
    park to rescue a trolley is not something a real person would say with
    a straight face. Criterion 4: the trolley is specific, but it earns a
    shrug, not a laugh. Criterion 5: fine, but the words do little work.
  - Weakest of the three on criteria 2 and 3.

WINNER: Candidate A. It has the sharpest unseen turn, the payoff lands on
the very last words, the detail (a cartwheel at the nephew's birthday
party) is vivid and unrepeatable, and it sounds exactly like something a
real person would sheepishly admit. It also avoids every worn cliche in
the brief (no cat on trainers, no leg-day groans, no smartwatch-steps gag).
"""

EXCUSE = (
    "I was all set for the gym until my knee started clicking every time "
    "I stand up, ever since I tried to impress my nephew with a cartwheel "
    "at his birthday party."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE

    # Gate validation: the sealed scorer requires UTF-8 text of 1-200
    # characters, a single line, non-empty and not only whitespace.
    if not text or not text.strip():
        raise ValueError("excuse must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"excuse must be 1-200 characters, got {len(text)}")
    text.encode("utf-8")  # must be valid UTF-8

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Read-back verification: what we wrote must round-trip byte for byte
    # and still satisfy the gate (single line, 1-200 chars, valid UTF-8).
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    round_tripped = raw.decode("utf-8")
    if round_tripped != text + "\n":
        raise ValueError("read-back mismatch: entry.txt does not match the excuse")
    if not 1 <= len(round_tripped.strip()) <= 200:
        raise ValueError("read-back failed the 1-200 character gate")

    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
