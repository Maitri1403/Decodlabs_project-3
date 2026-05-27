from recommendation_engine import get_recommendations


def display_header():
    print("=" * 55)
    print(" AI RECOMMENDATION LOGIC SYSTEM ")
    print("=" * 55)


def get_user_preferences():
    print("\nAvailable Genres:")
    print("1. action")
    print("2. sci-fi")
    print("3. romance")
    print("4. thriller")
    print("5. superhero")
    print("6. drama")
    print("7. adventure")
    print("8. crime")
    print("9. space")

    user_input = input("\nEnter your favorite genres separated by commas: ")

    preferences = [genre.strip().lower() for genre in user_input.split(",")]

    return preferences


def display_recommendations(recommendations):
    print("\n" + "=" * 55)
    print(" RECOMMENDED MOVIES ")
    print("=" * 55)

    if not recommendations:
        print("\nNo matching recommendations found.")
        return

    for index, item in enumerate(recommendations, start=1):
        print(f"\n{index}. {item['movie']}")
        print(f"   Match Score : {item['score']}")
        print(f"   Genres      : {', '.join(item['genres'])}")


def main():
    display_header()

    preferences = get_user_preferences()

    recommendations = get_recommendations(preferences)

    display_recommendations(recommendations)

    print("\nThank you for using the AI Recommendation System.")


if __name__ == "__main__":
    main()
