# Disney Movie Finder
# Created by Rebeka Nyambati
#
# This program recommends Disney and Pixar movies
# based on the user's selected moods.


# Movie database

movies = [

    # Pixar Films

    {
        "title": "Toy Story",
        "film_studio": "Pixar",
        "moods": ["Funny", "Adventure", "Family"],
        "release_year": 1995
    },

    {
        "title": "A Bug's Life",
        "film_studio": "Pixar",
        "moods": ["Funny", "Adventure", "Family"],
        "release_year": 1998
    },

    {
        "title": "Toy Story 2",
        "film_studio": "Pixar",
        "moods": ["Funny", "Adventure", "Family"],
        "release_year": 1999
    },

    {
        "title": "Monsters, Inc.",
        "film_studio": "Pixar",
        "moods": ["Funny", "Adventure", "Family"],
        "release_year": 2001
    },

    {
        "title": "Finding Nemo",
        "film_studio": "Pixar",
        "moods": ["Adventure", "Funny", "Family"],
        "release_year": 2003
    },

    {
        "title": "The Incredibles",
        "film_studio": "Pixar",
        "moods": ["Adventure", "Funny", "Family"],
        "release_year": 2004
    },

    {
        "title": "Cars",
        "film_studio": "Pixar",
        "moods": ["Funny", "Adventure", "Family"],
        "release_year": 2006
    },

    {
        "title": "Ratatouille",
        "film_studio": "Pixar",
        "moods": ["Funny", "Family", "Adventure"],
        "release_year": 2007
    },

    {
        "title": "WALL-E",
        "film_studio": "Pixar",
        "moods": ["Romance", "Adventure", "Emotional"],
        "release_year": 2008
    },

    {
        "title": "Up",
        "film_studio": "Pixar",
        "moods": ["Adventure", "Funny", "Emotional"],
        "release_year": 2009
    },

    {
        "title": "Toy Story 3",
        "film_studio": "Pixar",
        "moods": ["Funny", "Adventure", "Emotional"],
        "release_year": 2010
    },

    {
        "title": "Brave",
        "film_studio": "Pixar",
        "moods": ["Adventure", "Magic", "Family", "Emotional"],
        "release_year": 2012
    },

    {
        "title": "Inside Out",
        "film_studio": "Pixar",
        "moods": ["Funny", "Emotional", "Family"],
        "release_year": 2015
    },

    {
        "title": "Finding Dory",
        "film_studio": "Pixar",
        "moods": ["Adventure", "Funny", "Family"],
        "release_year": 2016
    },

    {
        "title": "Coco",
        "film_studio": "Pixar",
        "moods": ["Emotional", "Family", "Adventure", "Magic"],
        "release_year": 2017
    },

    {
        "title": "Incredibles 2",
        "film_studio": "Pixar",
        "moods": ["Adventure", "Funny", "Family"],
        "release_year": 2018
    },

    {
        "title": "Toy Story 4",
        "film_studio": "Pixar",
        "moods": ["Funny", "Adventure", "Emotional"],
        "release_year": 2019
    },

    {
        "title": "Onward",
        "film_studio": "Pixar",
        "moods": ["Adventure", "Magic", "Emotional", "Family"],
        "release_year": 2020
    },

    {
        "title": "Soul",
        "film_studio": "Pixar",
        "moods": ["Emotional", "Adventure", "Family"],
        "release_year": 2020
    },

    {
        "title": "Luca",
        "film_studio": "Pixar",
        "moods": ["Adventure", "Funny", "Family"],
        "release_year": 2021
    },

    {
        "title": "Turning Red",
        "film_studio": "Pixar",
        "moods": ["Funny", "Family", "Emotional"],
        "release_year": 2022
    },

    {
        "title": "Elemental",
        "film_studio": "Pixar",
        "moods": ["Romance", "Funny", "Emotional", "Family"],
        "release_year": 2023
    },

    {
        "title": "Inside Out 2",
        "film_studio": "Pixar",
        "moods": ["Funny", "Emotional", "Family"],
        "release_year": 2024
    },


    # Disney Princess Films

    {
        "title": "Snow White and the Seven Dwarfs",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Magic", "Romance", "Family"],
        "release_year": 1937
    },

    {
        "title": "Cinderella",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Magic", "Romance", "Family"],
        "release_year": 1950
    },

    {
        "title": "Sleeping Beauty",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Magic", "Romance", "Adventure"],
        "release_year": 1959
    },

    {
        "title": "The Little Mermaid",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Romance", "Adventure", "Magic"],
        "release_year": 1989
    },

    {
        "title": "Beauty and the Beast",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Romance", "Magic", "Emotional"],
        "release_year": 1991
    },

    {
        "title": "Aladdin",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Adventure", "Funny", "Romance", "Magic"],
        "release_year": 1992
    },

    {
        "title": "Pocahontas",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Adventure", "Romance", "Emotional"],
        "release_year": 1995
    },

    {
        "title": "Mulan",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Adventure", "Funny", "Family", "Emotional"],
        "release_year": 1998
    },

    {
        "title": "The Princess and the Frog",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Romance", "Magic", "Funny", "Family"],
        "release_year": 2009
    },

    {
        "title": "Tangled",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Adventure", "Funny", "Romance", "Magic"],
        "release_year": 2010
    },

    {
        "title": "Frozen",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Magic", "Family", "Adventure", "Emotional"],
        "release_year": 2013
    },

    {
        "title": "Moana",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Adventure", "Magic", "Family"],
        "release_year": 2016
    },

    {
        "title": "Raya and the Last Dragon",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Adventure", "Magic", "Family"],
        "release_year": 2021
    },


    # Other Disney Films

    {
        "title": "The Lion King",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Adventure", "Emotional", "Family"],
        "release_year": 1994
    },

    {
        "title": "Hercules",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Adventure", "Funny", "Magic"],
        "release_year": 1997
    },

    {
        "title": "Tarzan",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Adventure", "Romance", "Emotional"],
        "release_year": 1999
    },

    {
        "title": "The Emperor's New Groove",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Funny", "Adventure", "Family"],
        "release_year": 2000
    },

    {
        "title": "Atlantis: The Lost Empire",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Adventure", "Magic", "Family"],
        "release_year": 2001
    },

    {
        "title": "Lilo & Stitch",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Funny", "Family", "Emotional"],
        "release_year": 2002
    },

    {
        "title": "Treasure Planet",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Adventure", "Family", "Emotional"],
        "release_year": 2002
    },

    {
        "title": "Wreck-It Ralph",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Funny", "Adventure", "Family"],
        "release_year": 2012
    },

    {
        "title": "Big Hero 6",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Adventure", "Funny", "Emotional"],
        "release_year": 2014
    },

    {
        "title": "Zootopia",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Funny", "Adventure", "Family"],
        "release_year": 2016
    },

    {
        "title": "Encanto",
        "film_studio": "Walt Disney Animation Studios",
        "moods": ["Magic", "Family", "Funny", "Emotional"],
        "release_year": 2021
    }
]


# Recommend movies based on the user's selected moods
def recommend_movies():

    print("\n🎬 Choose Your Mood")
    print("-------------------")

    print("Available moods:")
    print("1. Funny")
    print("2. Adventure")
    print("3. Family")
    print("4. Romance")
    print("5. Emotional")
    print("6. Magic")

    print("\nYou can choose up to two moods.")

    # Mood choices
    mood_options = {
        "1": "Funny",
        "2": "Adventure",
        "3": "Family",
        "4": "Romance",
        "5": "Emotional",
        "6": "Magic"
    }

    # Get the user's choices
    choices = input(
        "\nEnter your mood numbers (example: 1, 4): "
    ).split(",")

    # Make sure no more than two moods are selected
    if len(choices) > 2:
        print("\nPlease choose no more than two moods.")
        return

    selected_moods = []

    # Turn the numbers into mood names
    for choice in choices:

        choice = choice.strip()

        if choice in mood_options:
            selected_moods.append(mood_options[choice])

        else:
            print("\nInvalid mood choice.")
            return

    # Make sure the same mood is not selected twice
    if len(set(selected_moods)) != len(selected_moods):
        print("\nPlease choose two different moods.")
        return

    print("\nYou selected:", ", ".join(selected_moods))

    # Movies that match both moods
    matching_movies = []

    # Movies that match only one mood
    other_movies = []

    selected_moods_lower = [
        mood.lower()
        for mood in selected_moods
    ]

    # Look through the movie list
    for movie in movies:

        movie_moods = [
            mood.lower()
            for mood in movie["moods"]
        ]

        # Count the number of matching moods
        mood_matches = sum(
            mood in movie_moods
            for mood in selected_moods_lower
        )

        # Add movies that match both moods first
        if mood_matches == len(selected_moods_lower):
            matching_movies.append(movie)

        # Save movies that match one mood as backups
        elif mood_matches > 0:
            other_movies.append(movie)

    # Show up to 7 recommendations
    recommendations = matching_movies[:7]

    # Add single-mood matches if there are not enough
    if len(recommendations) < 7:

        remaining_spots = 7 - len(recommendations)

        recommendations.extend(
            other_movies[:remaining_spots]
        )

    print("\n🍿 Movie Recommendations")
    print("------------------------")

    # Display the recommendations
    for movie in recommendations:

        print(f"""
🎬 {movie["title"]}
Film Studio: {movie["film_studio"]}
Release Year: {movie["release_year"]}
Moods: {", ".join(movie["moods"])}
""")

    # Message if nothing matches
    if not recommendations:
        print("Sorry, no movies were found.")


# Run the program
recommend_movies()
