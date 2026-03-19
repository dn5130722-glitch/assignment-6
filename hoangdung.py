#1
numbers = []

while True:
    user_input = input("Enter a number (or press Enter to quit): ")
    if user_input == "":
        break
    
    try:
        numbers.append(float(user_input))
    except ValueError:
        print("Invalid input. Please enter a number.")

# Sort in descending order and slice the first five
numbers.sort(reverse=True)
top_five = numbers[:5]

print(f"The five greatest numbers are: {top_five}")


#2
seasons = ("Winter", "Spring", "Summer", "Autumn")

month = int(input("Enter the number of the month (1-12): "))

# Logic: Dec(12), Jan(1), Feb(2) are Winter. 
# (month % 12) // 3 maps: 12,1,2 -> 0 | 3,4,5 -> 1 | 6,7,8 -> 2 | 9,10,11 -> 3
index = (month % 12) // 3
print(f"The season is {seasons[index]}.")



#3
names = set()

while True:
    name = input("Enter a name (or press Enter to quit): ")
    if name == "":
        break
    
    if name in names:
        print("Existing name")
    else:
        print("New name")
        names.add(name)

print("\nList of names entered:")
for n in names:
    print(n)


#4    
def analyze_text(text):
    words = text.lower().split()
    total_count = len(words)
    
    # Create frequency dictionary
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    
    # Sort by value (count) descending and take top 5
    sorted_freq = sorted(freq.items(), key=lambda item: item[1], reverse=True)[:5]
    top_five_dict = dict(sorted_freq)
    
    sum_top_five = sum(top_five_dict.values())
    proportion = (sum_top_five / total_count) * 100
    
    print(f"Top 5: {top_five_dict}")
    print(f"Total number of words: {total_count}")
    print(f"Proportion of 5 most common words: {sum_top_five} / {total_count} = {proportion:.2f}%")

# Example usage:
sample_text = "the world is mine the world is mine the world out out out out"
analyze_text(sample_text)




#5
def remove_odds(numbers):
    # Keep only numbers where number % 2 == 0
    return [num for num in numbers if num % 2 == 0]

def main():
    original_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    filtered_list = remove_odds(original_list)
    
    print(f"Original list: {original_list}")
    print(f"Cut-down list (evens only): {filtered_list}")

if __name__ == "__main__":
    main()