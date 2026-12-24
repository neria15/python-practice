# Exercise: py.l01.e04
# Write your program inside main.
# Print the result. Do not return it.


def main():
    age = int(input())
    while age < 0:
        age = int(input())
    print(age+1)

if __name__ == "__main__":
    main()
