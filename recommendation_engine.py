from data import movies


def calculate_similarity(user_preferences, movie_genres):
    score = 0

    for preference in user_preferences:
        if preference in movie_genres:
            score += 1

    return score


def get_recommendations(user_preferences):
    recommendations = []

    for movie in movies:
        similarity_score = calculate_similarity(
            user_preferences,
            movie["genres"]
        )

        if similarity_score > 0:
            recommendations.append({
                "movie": movie["name"],
                "score": similarity_score,
                "genres": movie["genres"]
            })

    recommendations.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return recommendations
