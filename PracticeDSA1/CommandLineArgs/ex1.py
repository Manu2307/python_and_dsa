import sys




a = int(sys.argv[1])
b = int(sys.argv[2])
total = a + b

print(f"Sum = {total}")




#we can use argparse also (this is more recommended in real projects)


import argparse

parser = argparse.ArgumentParser(description="Simple calculator")

# Define arguments
parser.add_argument("a", type=int, help="First number")
parser.add_argument("b", type=int, help="Second number")
parser.add_argument("--op", choices=["add", "sub", "mul", "div"], default="add", help="Operation")

args = parser.parse_args()

# Perform operation
if args.op == "add":
    result = args.a + args.b
elif args.op == "sub":
    result = args.a - args.b
elif args.op == "mul":
    result = args.a * args.b
elif args.op == "div":
    result = args.a / args.b

print(f"Result: {result}")
