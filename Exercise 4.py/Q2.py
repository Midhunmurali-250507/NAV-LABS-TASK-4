# Q2: Movie Recommendation Overlap
user1_movies = {
    m.strip().lower()
    for m in input("User 1 movies (comma-separated): ").split(",")
    if m.strip()
}
user2_movies = {
    m.strip().lower()
    for m in input("User 2 movies (comma-separated): ").split(",")
    if m.strip()
}
common = user1_movies & user2_movies
either = user1_movies ^ user2_movies
print("\nCommon movies:", ", ".join(common) if common else "None")
print("Watched by either but not both:", ", ".join(either) if either else "None")
