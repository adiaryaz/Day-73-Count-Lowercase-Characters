def count_lowercase_characters(input_string):
    count = 0

    for char in input_string:
        if char.islower():
            count += 1

    return count


user_input = input("Enter a string: ")

lowercase_count = count_lowercase_characters(user_input)
print(f"The number of lowercase characters in the string is: {lowercase_count}")