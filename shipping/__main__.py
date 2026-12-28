import argparse
from importlib import import_module

parser = argparse.ArgumentParser()
parser.add_argument("design", choices=list("abc"))
parser.add_argument("channel", choices=["shop", "counter"])
parser.add_argument("method")
parser.add_argument("subtotal", type=int, help="integer cents")
args = parser.parse_args()
quote = import_module(f"shipping.{args.design}").quote
print(quote(args.channel, args.method, args.subtotal))
