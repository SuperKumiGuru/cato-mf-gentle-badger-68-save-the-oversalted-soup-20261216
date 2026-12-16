# Rescue plan for oversalted vegetable soup: 5-step fix that adds unsalted bulk (no food wasted).
"""Save the Oversalted Soup — rescue plan."""

import os

def main():
    plan = (
        "1. Bring the soup back to a steady simmer if it has cooled.\n"
        "2. Dice one medium potato into cubes and add it; cook for 10 minutes.\n"
        "3. Stir in 1 cup cooked rice or a handful of pasta, cook until tender (about 5 min).\n"
        "4. Off the heat, add juice of half a lemon and a quarter teaspoon of sugar; stir to dissolve.\n"
        "5. Taste again: if still salty, add one splash of water and a knob of butter.\n"
        "\n"
        "This works because unsalted bulk dilutes salt per bite while starch absorbs brine,\n"
        "acid raises your tongue's salt threshold, and butter coats receptors so less salt registers."
    )

    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(plan)

if __name__ == "__main__":
    main()
