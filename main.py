# SPDX-License-Identifier: MIT
import os

# Golden Waist Balm: waist-balm class. One 50g jar bottle:
# 20g beeswax + 20g shea + 7.5g coconut + 2.5g fragrance (5%, 50 drops).
RECIPE = (
    "Golden Waist Balm, a J'adore-inspired waist balm for one 50g "
    "jar bottle: melt 20g beeswax, 20g shea butter and 7.5g "
    "coconut oil in a heatproof bowl over simmering water, off "
    "heat, then count in 2.5g fragrance oils (5%, 50 drops) base "
    "first: musk 5, vanilla 5, cedar 3, blackberry 2; then heart: "
    "jasmine 5, lily-of-the-valley 3, tuberose 3, freesia 2, rose "
    "5, orchid 2, plum 2, violet 3; then top last: pear 5, melon "
    "2, magnolia 3, peach 2, mandarin 2, bergamot 1. Pour in, set "
    "1 hour. Rest cool and dark 7 days; sniff-test day 3, jasmine "
    "should bloom first. Rub a coin-size dab over waist, neck "
    "and wrists: pear sparkles, jasmine-rose blooms, "
    "musk-vanilla-cedar trails 6-8 hours. Patch test a dab "
    "rubbed on your inner forearm, wait 24 hours, skip broken "
    "skin, wash off if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
