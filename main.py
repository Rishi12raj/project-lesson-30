class Reverse:
    def __init__(self, s=""):
        self.s = s

    def get_reversed_string(self):
        return self.s[::-1]

user_input = input("Enter a word to reverse: ")
my_reverse_object = Reverse(user_input)
reversed_word = my_reverse_object.get_reversed_string()
print(f"The reversed word is: {reversed_word}")