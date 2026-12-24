# Question 1. Stable shelf labels.
# Write is_stable_label and main.
# Keep the function names.
# Remove raise NotImplementedError when you write each part.


def is_stable_label(text): # A1A1
    if text == "":
        return False
    count = 0
    for i in range(len(text)):
        for j in range(len(text)):
            if text[i] == text[j]:
                count += 1
        if count > 2:
            return False
        count = 0    
    return True

def main():
    label = input("Enter a shelf label: ")
    count_stable = 0
    while label != "END":
        if is_stable_label(label):
            count_stable += 1
        label = input("Enter a shelf label: ")
    print(f"Number of stable labels: {count_stable}")


if __name__ == "__main__":
    main()
