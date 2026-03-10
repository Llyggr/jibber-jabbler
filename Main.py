import utiligagger as ug
import random
import os

choices = os.listdir('dataset')
choices.sort()
for i, v in enumerate(choices):
    print(f'[{str(i)}] {v}')
choiceidx = int(input("Choose a dataset: "))
dataset_name = choices[choiceidx]
dataset = ug.get_file_contents(f'dataset/{dataset_name}')
all_words = dataset.split(" ")

initial_word = input("Pick a starting word (Empty for random): ")
while initial_word == '':
    initial_word = random.choice(all_words)

unique_words = {}
previous_word = ''
for word in all_words:
    if not word in unique_words:
        unique_words[word] = {}

        if not previous_word == '':
            if not word in unique_words[previous_word]:
                unique_words[previous_word][word] = 1
            else:
                unique_words[previous_word][word] += 1
    else:
        if not word in unique_words[previous_word]:
            unique_words[previous_word][word] = 1
        else:
            unique_words[previous_word][word] += 1
    previous_word = word

try: del unique_words['']
except: pass

def weighted_dict_to_list(input: dict) -> list:
    output = []
    for k, v in input.items():
        for _ in range(v):
            output.append(k)
    return output

output = initial_word
previous_word = initial_word
for _ in range(300):
    new_word = random.choice(weighted_dict_to_list(unique_words[previous_word]))
    output += " " + new_word
    previous_word = new_word
    if (output[-1] == '.') and (random.randint(0, 10) == 1):
        output += '\n\n'
    if previous_word == '':
        break
print()
print(output)