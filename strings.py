s = "python"
print(s[0])
print(s[5])
print(s[-1])

data = "programming"

print(data[:2])
print(data[3:7])
print(data[3:])
print(data[:-1])
print(data[::-1])
print(data[::2])
print(len(data))
print(data.upper())
print(data.lower())
print(data.title())

print(data.startswith("pro"))
print(data.endswith("pro"))
print(data.find("gram"))
print(data.replace("gram", "gramm"))
print(data.replace("gramming", "gram"))

print(data.split(','))
print(f"I like {data}")
print("-".join(list(data)))