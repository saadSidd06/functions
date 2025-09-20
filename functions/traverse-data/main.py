# Traverse Data Assignment
print("\nTRAVERSE DATA")

def loadTextFile(file_path, convert_to_num=False):
    temp = []


    # Open the file in read mode
    file = open(file_path, "r")


    # Iterate through each line in the file
    for line in file:
        # Remove leading and trailing whitespaces
        line = line.strip()


        # Convert to a number if specified
        if convert_to_num:
            line = int(line)


        # Append the processed line to the temporary list
        temp.append(line)


    # Close the file
    file.close()


    # Return the list of data
    return temp

# Traverse Survey Data
survey_results = loadTextFile('F:/CS30/functions/traverse-data/survey-results.txt', False)
yes = 0
no = 0
maybe = 0

for n in range(len(survey_results)):
    if survey_results[n] == "Yes":
        yes = yes + 1
    elif survey_results[n] == "No":
        no = no + 1
    else:
        maybe = maybe + 1

print(f"\nYes ({yes}), No ({no}), Maybe ({maybe})")

# Traverse Age Data
age_data = loadTextFile('F:/CS30/functions/traverse-data/age-data.txt', True)
under_18 = 0
eighteen_35 = 0
thirty_six_65 = 0
above_65 = 0

for n in range(len(age_data)):
    if age_data[n] < 18:
        under_18 = under_18 + 1
    elif 18 <= age_data[n] <= 35:
        eighteen_35 = eighteen_35 + 1
    elif 35 < age_data[n] <= 65:
        thirty_six_65 = thirty_six_65 + 1
    else:
        above_65 = above_65 + 1

print(f"\nUnder 18 ({under_18}), 18 to 35 ({eighteen_35}), 36 to 65 ({thirty_six_65}), Above 65 ({above_65})")

# Traverse Number Data
number_data = loadTextFile('F:/CS30/functions/traverse-data/number-data.txt', True)
even = 0
odd = 0

for n in range(len(number_data)):
    if number_data[n] % 2 == 1:
        odd = odd + 1
    else:
        even = even + 1

print(f"\nEven ({even}), Odd ({odd})")