
import pandas
data = pandas.read_csv("nato_phonetic_alphabet.csv")
# dict_1 = data.to_dict()
# print(dict_1)
#When we create dictionary in above format we get index numbers also included in dict


phonetic_dict = {row.letter:row.code for (index,row) in data.iterrows()}
is_string = False
while is_string == False:
    try:
        user_input = input("Enter your word: ").upper()
        output_list = [phonetic_dict[letter] for letter in user_input]
    except KeyError:
        print("Sorry, enter the letter in the alphabets only please.")
    else:
        is_string = True
print(output_list)
