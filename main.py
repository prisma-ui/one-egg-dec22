import os

LINE = "Fry the egg in chili crisp, slide it onto garlic-rubbed toast, "
LINE += "and finish with a squeeze of lemon — the runny yolk does the sauce work for free."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Approach note: one egg is a constraint that forces
# real choices about texture, seasoning and contrast.
# The upgrade comes from technique and supporting
# players, not from burying the egg under garnish.

# Revision check: instructions must be cookable, not
# merely admirable -- clear order, clear cues, ordinary
# equipment. A seriously upgraded breakfast should
# still be breakfast, not a science project.
