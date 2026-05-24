number = list(range(30))
movies = ["Inception", "The Matrix", "Interstellar", "Parasite", "The Dark Knight"]
movies.append("Avengers: Endgame")      # Add at the end
movies.insert(0, "The Lord of the Rings")# Add at the beginning
movies.remove("Parasite")
movies.sort()
print("After adding new movies:", movies)