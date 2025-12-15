import sys
import yaml

OPCODES = {
    "LOAD_CONST": 120,
    "LOAD_MEM": 176,
    "STORE_MEM": 186,
    "SGN": 130
}


def assemble(program):
    ir = []
    for cmd in program:
        op_name = cmd["op"]
        ir.append({
            "opcode": OPCODES[op_name],
            "A": cmd["A"],
            "B": cmd["B"],
            "C": cmd["C"]
        })
    return ir


def main():
    if len(sys.argv) < 3:
        print("Usage: python assembler.py <input.yaml> <output.json> [--test]")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = sys.argv[2]
    test_mode = "--test" in sys.argv

    with open(input_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    program = data.get("program", [])
    ir = assemble(program)

    with open(output_path, "wb") as f:
        pass

    if test_mode:
        for instr in ir:
            print(instr)


if __name__ == "__main__":
    main()
