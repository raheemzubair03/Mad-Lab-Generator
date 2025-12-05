
def get_user_input(prompt):
    """
    Helper function to get non-empty input from the user.
    """
    while True:
        word = input(prompt).strip()
        if word:
            return word
        print("Input cannot be empty. Please try again.")

def main():
    print("Welcome to the Mad Libs Story Generator!")
    print("Please provide the following words:")

    # Prompting the user for words
    adjective1 = get_user_input("Enter an adjective: ")
    noun1 = get_user_input("Enter a noun: ")
    verb1 = get_user_input("Enter a verb: ")
    adjective2 = get_user_input("Enter another adjective: ")
    noun2 = get_user_input("Enter another noun: ")
    verb2 = get_user_input("Enter another verb: ")
    place = get_user_input("Enter a place: ")

    # Predefined story template
    story = f"""
Once upon a time, in a very {adjective1} land, there lived a {noun1}.
Every day, it would {verb1} happily around the {adjective2} {noun2}.
One day, it decided to {verb2} all the way to {place}, where it found many unexpected surprises.
And from that day on, the {noun1} never forgot how {adjective1} the world could be.
"""

    print("Here is your story:")
    print(story)

if __name__ == "__main__":
    main()