import os

PITCH = (
    "1 kg of pizza, ~160 g protein. Dough: 200 g Greek yoghurt + 200 g self-raising flour + 2 eggs. "
    "Top: 300 g chicken breast, 150 g low-fat mozzarella, tomato sauce, oregano. Bake 220 C, 15 min. "
    "Crispy base, bubbling cheese, juicy chicken - a full kilo you actually crave, built from shop staples, first-try simple."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)

if __name__ == "__main__":
    main()