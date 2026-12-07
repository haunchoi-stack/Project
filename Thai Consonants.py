import random

# Thai consonants: letter -> name
thai_consonants = {
    "ก": "gaw gai",
    "ข": "kho khai",
    "ฃ": "kho khuat",
    "ค": "kho khwai",
    "ฅ": "kho khon",
    "ฆ": "kho ra kang",
    "ง": "ngo ngu",

    "จ": "cho chan",
    "ฉ": "cho ching",
    "ช": "cho chang",
    "ซ": "so so",
    "ฌ": "cho choe",

    "ญ": "yo ying",
    "ฎ": "do cha da",
    "ฏ": "to pa tak",
    "ฐ": "tho than",
    "ฑ": "tho montho",
    "ฒ": "tho phu thao",
    "ณ": "no nen",

    "ด": "do dek",
    "ต": "to tao",
    "ถ": "tho thung",
    "ท": "tho thahan",
    "ธ": "tho thong",
    "น": "no nu",

    "บ": "bor baimai",
    "ป": "por pla",
    "ผ": "pho phueng",
    "ฝ": "fo fa",
    "พ": "pho phan",
    "ฟ": "fo fan",
    "ภ": "pho sam phao",

    "ม": "mo ma",
    "ย": "yo yak",
    "ร": "ro ruea",
    "ล": "lo ling",
    "ว": "wo waen",

    "ศ": "so sala",
    "ษ": "so ruesi",
    "ส": "so suea",
    "ห": "ho hip",
    "ฬ": "lo chu la",
    "อ": "o ang",
    "ฮ": "ho nok huk"
}


def play_game():
    score = 0


    rounds = 10

    print("\n🇹🇭 Thai Consonant Practice 🇹🇭")
    print("Type the consonant name.")
    print("Example: ก = gaw gai")
    print()

   
    questions = list(thai_consonants.keys())
    random.shuffle(questions)

    
    questions = questions[:rounds]

    for i, letter in enumerate(questions):
        answer = input(f"{i+1}/{rounds}  {letter} = ").lower().strip()

        if answer == thai_consonants[letter]:
            print("Correct!")
            score += 1
        else:
            print("Correct answer: {thai_consonants[letter]}")

        print()

    print(" Finished!")
    print(f"Score: {score}/{rounds}")

    if score == rounds:
        print("Perfect!")
    elif score >= rounds * 0.7:
        print("Good job!")
    else:
        print(" Keep practicing!")


while True:
    play_game()

    again = input("\nPlay again? (y/n): ").lower()

    if again != "y":
        print("Sawasdee ")
        break
