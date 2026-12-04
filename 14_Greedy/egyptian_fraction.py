
def egyptian_fraction(numerator, denominator):

    if numerator <= 0 or denominator <= 0:
        print("Please enter positive numbers")
        return

    print("Egyptian Fraction:")

    while numerator != 0:

        # Find the smallest unit fraction
        unit_denominator = (denominator + numerator - 1) // numerator

        print(f"1/{unit_denominator}", end="")

        numerator = (
            numerator * unit_denominator - denominator
        )

        denominator = denominator * unit_denominator

        if numerator != 0:
            print(" + ", end="")

    print()


numerator = 6
denominator = 14

egyptian_fraction(numerator, denominator)
