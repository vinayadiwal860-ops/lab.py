
from itertools import product

class Gate:
    """A digital logic gate."""

    def __init__(self, name, operation):
        self.name = name
        self.operation = operation

    def __call__(self, *inputs):
        return self.operation(*inputs)

# Basic logic gates
AND = Gate("AND", lambda a, b: a & b)
OR = Gate("OR", lambda a, b: a | b)
XOR = Gate("XOR", lambda a, b: a ^ b)
NOT = Gate("NOT", lambda a: 1 - a)
NAND = Gate("NAND", lambda a, b: 1 - (a & b))
NOR = Gate("NOR", lambda a, b: 1 - (a | b))

class Circuit:
    """A simple combinational circuit."""

    def __init__(self, inputs, outputs):
        self.inputs = inputs
        self.outputs = outputs

    def evaluate(self, values):
        signals = dict(zip(self.inputs, values))

        for name, function in self.outputs.items():
            signals[name] = function(signals)

        return signals

    def truth_table(self):
        print("\n" + " | ".join(self.inputs + list(self.outputs)))
        print("-" * 40)

        for values in product([0, 1], repeat=len(self.inputs)):
            result = self.evaluate(values)

            row = [result[name] for name in
                   self.inputs + list(self.outputs)]

            print(" | ".join(map(str, row)))

# Half Adder Circuit
def half_adder(signals):
    a = signals["A"]
    b = signals["B"]

    return {
        "SUM": XOR(a, b),
        "CARRY": AND(a, b)
    }

# Build the circuit
adder = Circuit(
    inputs=["A", "B"],
    outputs={
        "SUM": lambda s: half_adder(s)["SUM"],
        "CARRY": lambda s: half_adder(s)["CARRY"]
    }
)

if __name__ == "__main__":
    print("================================")
    print("       LOGICLAB SIMULATOR")
    print("================================")

    print("\nHalf Adder Truth Table:")
    adder.truth_table()

    print("\nInteractive Half Adder")
    print("Enter 0 or 1 for each input.")

    try:
        a = int(input("Input A: "))
        b = int(input("Input B: "))

        if a not in (0, 1) or b not in (0, 1):
            raise ValueError("Inputs must be 0 or 1.")

        result = half_adder({"A": a, "B": b})

        print("\nCircuit Output")
        print("SUM   =", result["SUM"])
        print("CARRY =", result["CARRY"])

    except ValueError as error:
        print("Error:", error)
