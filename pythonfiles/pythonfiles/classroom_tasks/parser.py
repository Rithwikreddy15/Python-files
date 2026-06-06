import argparse
import sys
print(sys.argv[0])
parser=argparse.ArgumentParser()
parser.add_argument("name")
parser.add_argument("age")

args=parser.parse_args()

print(args.name)
print(args.age)

