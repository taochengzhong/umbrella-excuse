EXCUSE = (
    "I held through a hundred drizzles, but that sideways gust hit me "
    "right before your nine o'clock meeting, so I flipped to file "
    "for workers' comp."
)

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(EXCUSE + "\n")


main()
