import os

ENTRY = "I didn't forget. I remembered at 11:58, panicked, and sent 'happy birthday!!' to the group chat planning your surprise party. Surprise."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)

if __name__ == "__main__":
    main()
