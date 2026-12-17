# Challenge: Workshop Inventory Filters

# 1. Build a list of the tools that are currently in stock, then print the
#    count and each tool's name.
# Expected output:
# 3 tools in stock:
# hammer
# tape measure
# sander

# 2. Build a list of the tools priced under $50, then print the count and
#    each tool as "name - $price".

# Expected output:
# 3 tools under $50:
# hammer - $12.50
# tape measure - $8.00
# sander - $34.00

# 3. Build a list of used tools, then print the count and each
#    tool's name.

# Expected output:
# 2 used tools:
# table saw
# sander

tools = [
    {
        "name": "cordless drill",
        "price": 89.0,
        "in_stock": False,
        "condition": "new",
    },
    {
        "name": "hammer",
        "price": 12.5,
        "in_stock": True,
        "condition": "new",
    },
    {
        "name": "table saw",
        "price": 450.0,
        "in_stock": False,
        "condition": "used",
    },
    {
        "name": "tape measure",
        "price": 8.0,
        "in_stock": True,
        "condition": "new",
    },
    {
        "name": "sander",
        "price": 34.0,
        "in_stock": True,
        "condition": "used",
    },
]

def tools_in_stock(tools):
  in_stock = []
  for tool in tools:
    if(tool['in_stock']):
      in_stock.append(tool)
  return in_stock

stock_tools = tools_in_stock(tools)
print(f"{len(stock_tools)} tools in stock: ")
for tool in stock_tools:
  print(f"{tool['name']}")

print()
print()
print()

def tools_under_50(tools):
  under_50 = []
  for tool in tools:
    if(tool['price'] < 50):
      under_50.append(tool)
  return under_50

tools_under_50 = tools_under_50(tools)
print(f"{len(tools_under_50)} tools under $50: ")
for tool in tools_under_50:
  print(f"{tool['name']} - ${tool['price']}")

print()
print()
print()

def used_tools(tools):
  used_tools= []
  for tool in tools:
    if (tool['condition'] == 'used'):
      used_tools.append(tool)
  return used_tools

used_tools = used_tools(tools)
print(f"{len(used_tools)} used tools: ")
for tool in used_tools:
  print(f"{tool['name']}")