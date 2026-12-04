#!/usr/bin/env python3
"""Write one complete omelette recipe to /output/entry.txt."""
import os

# Gate: UTF-8 text, 1-1000 characters.
TEXT = """Brown-Butter Gruyère Omelette (serves 1)
3 large eggs, 1 tbsp milk, 1/2 tsp salt, pepper, 1 tbsp butter, 30g grated Gruyère, 1 tsp chopped chives, 1/2 tsp lemon zest.
1. Whisk eggs, milk, salt and pepper 30 seconds, until no streaks remain.
2. Melt butter in a 20cm nonstick pan on medium-low, 1 minute, until foaming and faintly nutty.
3. Add eggs. Stir slowly in small circles 60-90 seconds, scraping the base, until soft curds form and the top still looks wet.
4. Lower heat, add Gruyère, cover 20 seconds. Fold in half onto a warm plate, rest 30 seconds, top with chives and zest.
Variations: (1) Kimchi-cheese: fold in 40g chopped drained kimchi and 30g mozzarella; top with 1/2 tsp sesame seeds. (2) Miso mushroom: fry 60g sliced mushrooms in the butter 2 minutes first, whisk 1 tsp white miso into the eggs, top with spring onion.
Tips: low heat keeps it golden, never rubbery; remove while the centre is glossy, as it finishes on the plate; a warm plate keeps the fold soft."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
