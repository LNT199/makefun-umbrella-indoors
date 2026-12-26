"""Print the umbrella's contest excuse and save it when possible."""

entry = "Daniel, you opened me indoors eleven times just to check I still worked, so I flipped inside out in the storm and let everyone at the bus stop check too."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
