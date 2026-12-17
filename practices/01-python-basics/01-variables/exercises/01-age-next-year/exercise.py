# Exercise: py.l01.e04
# Write your program inside main.
# Print the result. Do not return it.


def main():
    age = int(input())
    while age < 0:
        age = int(input())
    age += 1
    print(age)

if __name__ == "__main__":
    main()
