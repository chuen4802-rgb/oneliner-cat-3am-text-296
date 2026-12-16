"""The Funniest One-Line Text From Your Cat at 3 A.M.

Candidate pool and elimination (judged in the brief's order:
on-topic / laugh strength / believable 3 A.M. cat text / originality /
specific-and-unexpected; each scored out of 10, total out of 50):

 #  candidate (all lowercase, texting voice)                                  scores        total  verdict
 1  you mumbled 'not the good cheese' in your sleep, so i checked            10/9/10/9/10    48   FINAL
    the fridge. it was the good cheese.
 2  your smart fridge says you're out of chicken. i investigated              10/9/9/8/9      45   strong, but smart-appliance
    thoroughly. the chicken is in me now.                                                       confession is a known shape
 3  your sleep app says you snored 41 times. i counted 42, and i              10/8/10/8/9     45   dry and specific; laugh is
    don't even have thumbs for counting                                                         a notch softer than #1
 4  i licked the butter, then the camera blinked red. we both saw             9/8/8/7/9       41   good standoff, camera angle
    what we saw                                                                                 seen in early titles
 5  your 3am grocery order said 'milk, eggs, dignity' — i added tuna          9/8/8/8/8       41   funny list, slightly
    and removed the dignity                                                                     constructed for a cat text
 6  the ice maker dropped ice at 3:01 without asking anyone. i am             9/7/10/7/8      41   very 3 A.M., punchline mild
    treating the kitchen as hostile territory
 7  the doorbell camera caught me at 2:58. deny everything, i was             9/8/8/8/9       42   neat, but 'framed' defence
    framed by a very handsome cat                                                               is a familiar joke frame
 8  i stepped on your keyboard and booked us a flight to 'jjjjjj'.            9/8/7/7/9       40   specific, keyboard-stepping
    pack tuna, no refunds                                                                       is well-trodden
 9  i dragged your sock to the water bowl for a baptism. it has seen          9/8/7/8/8       40   vivid, less clearly a text
    things now                                                                                  sent at 3 A.M.
10  the robot vacuum ate my tail, then apologized in beeps. we are            9/8/7/8/8       40   cute, vacuum-as-nemesis is
    in couples therapy now                                                                      a common cat trope
11  the neighbor's dog barked at 2:47, so i knocked your keys off             9/7/9/7/8       40   knock-things-off is the
    the counter in solidarity                                                                   oldest cat angle there is
12  your phone reminded you to 'hydrate and forgive yourself' — i             9/7/8/8/8       40   two jokes competing in
    drank your water, forgiveness pending                                                       one line
13  the motion sensor keeps texting you because i am doing laps past          9/7/9/7/7       39   meta and fun, no real twist
    it like it's a runway
14  i renamed your wifi 'feedthecat_5G' so every device in this house         9/7/6/8/8       38   not specifically 3 A.M.
    remembers the mission
15  i sat on your laptop and sent 'asdf' to your boss. tell him it            9/8/7/6/8       38   accidental-email gag is
    means 'synergy' in cat                                                                      overused
16  i put my paw on the thermostat. this house is now legally a sauna         9/7/7/7/8       38   'legally' filler, weak turn
    and i regret nothing
17  your calendar says 'dentist 9am' so i hid under the bed early.            9/7/7/7/8       38   solidarity beat is soft
    solidarity has limits
18  i found the red dot's home address. it's your presentation                9/7/6/7/8       37   red-dot jokes are saturated
    clicker. i have questions
19  your phone battery is at 4% and so is my patience for the cold            9/6/8/7/7       37   parallel-% gag, generic
    side of the bed
20  you said my name in your dream and then went quiet. i need the            9/6/10/8/7      40   intriguing, but no laugh
    sequel before you wake up                                                                   lands inside the line

Why #1 wins: it is unmistakably a 3 A.M. text (the human is asleep and
talking), the cat treats dream-talk as an actionable tip, and the flat
confirmation 'it was the good cheese' implies the investigation ended
with the evidence eaten — dry, specific, and a real turn inside one
sentence. It collides with none of the seen early angles (food-bowl
percentages, blue cup, shoe hairballs, toe counting, hidden AirPods,
fallen plant, sitting on faces, charging cables, rent/deposit,
building management sign-offs, hallway ghost, gravity re-tests,
crime-scene slippers, breakfast-now) and none of the stock lines
(u up / feed me / open the door / generic zoomies). Dream-talk plus
fridge forensics is a fresh scene, told in plain lowercase texting
voice with no meme scaffolding.
"""

import os
from pathlib import Path

ENTRY = (
    "you mumbled 'not the good cheese' in your sleep, so i checked "
    "the fridge. it was the good cheese."
)


def main() -> None:
    assert ENTRY, "entry must be non-empty"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 chars, got {len(ENTRY)}"
    ENTRY.encode("utf-8")  # must be valid UTF-8 text

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: exactly the one line, byte for byte.
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
    print(ENTRY)


if __name__ == "__main__":
    main()
