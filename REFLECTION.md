# Reflection

Name: Peeranat

Answer each question in 1–2 sentences.

**1. How many bugs did your tests catch in your first bug hunt, and how many at the end?**

> My first tests caught 6 of the 11 bugs. After I added tests for the cases in the hints, they caught all 11.

**2. Pick one bug your first tests missed. What kind of input did you not think of, and which test did you add to catch it?**

> My first tests only built fractions with a positive denominator, so they missed the bug in how the constructor handles a negative denominator. I added `test_negative_denominator_moves_sign_to_numerator`, which checks that `Rational(1, -2)` is stored as numerator `-1` and denominator `2`. I also added tests for `-3/-4` and for negative fractions that can be reduced, like `6/-8`.
