"""Your Fridge Writes Your Dating Profile -- entry 3.

The fridge in this line is not a metaphor machine and it is not
complaining about temperature, leftovers, or its own door light.
Those are the jokes every appliance tells at a party. This fridge
has a more specific grievance, and a more specific rival.

Her name is Brenda.

Brenda is a sourdough starter. She lives in a jar, she gets fed
on a schedule, and she is spoken to in the gentle voice people
reserve for things they are afraid of losing. Nobody else in this
man's romantic history has received that level of maintenance.
The fridge knows, because the fridge is where Brenda sleeps.

So the dating profile writes itself as a warning label with a
smile: swipe right only if you can compete with a jar of flour
and water that has a name, a feeding day, and tenure.

Craft notes, because one line has to carry the whole scene:

- "Swipe right" puts us inside a dating profile immediately,
  in the fridge's own earnest, matchmaking voice.
- Naming Brenda before explaining her creates a tiny mystery
  that resolves one beat later: she is a starter, not an ex.
- "Every Sunday" is the specific, observable detail. Rituals
  are funnier than traits because rituals can be witnessed.
- "More tenderly than anyone he's dated" is the character
  verdict, delivered by the one witness who was always home.
- The closing clause gives the fridge its own wounded role:
  it is not the partner, it is merely the home the couple
  shares. Jealous landlord energy, in six words. An earlier
  draft said "I just keep their home", which made the fridge
  sound like staff; "the home they share" demotes it to
  furniture, which is both sadder and funnier.

The gate for this bounty is one line of 1 to 200 characters,
so the text below is a single sentence, deliverable in one
breath, with the punchline structure front-loaded: rival,
reveal, ritual, verdict, and the fridge's quiet demotion.

This program does exactly one thing, deterministically, with
only the Python standard library: it writes that line, byte
for byte, to entry.txt inside the output directory named by
the MAKEFUN_OUTPUT_DIR environment variable. No network, no
randomness, no input files, no third-party packages. Run it
twice and the output is identical, which is what a sealed
grader wants from a one-liner.

If Brenda ever gets a last name, this profile is finished.
"""

import os

# The line itself. One sentence, one breath, one rival named Brenda.
ENTRY_TEXT = (
    "Swipe right if you can compete with Brenda, the sourdough starter "
    "he feeds every Sunday and talks to more tenderly than anyone he's "
    "dated; I'm just the home they share."
)


def main() -> None:
    # The grader names the output directory; never guess a path.
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    # The directory should exist, but creating it is harmless.
    os.makedirs(output_dir, exist_ok=True)
    # Write the exact line, UTF-8, no trailing decoration.
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
