start_day = int(input("Enter the starting day number (0-6, where 0 is Sunday): "))
stay_length = int(input("How many nights will you be away? "))

return_day = (start_day + stay_length) % 7

print(f"You will return home on day number {return_day}.")

