movies = {}

while True:
    print("\n--- Movie Rating System ---")
    print("1. Add rating")
    print("2. View ratings")
    print("3. Average rating")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter movie name: ")
        rating = int(input("Enter rating (1-5): "))
        movies[name] = rating
        print("Rating added ✅")

    elif choice == "2":
        if len(movies) == 0:
            print("No ratings yet")
        else:
            for movie, rate in movies.items():
                print(movie, ":", rate)

    elif choice == "3":
        if len(movies) == 0:
            print("No data")
        else:
            avg = sum(movies.values()) / len(movies)
            print("Average rating =", avg)

    elif choice == "4":
        print("Thank you 🎬")
        break

    else:
        print("Invalid choice ❌")