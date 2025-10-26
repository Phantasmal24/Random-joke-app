import requests

def get_random_joke():
    """Features a random joke from the JokeAPI"""
    url = "https://v2.jokeapi.dev/joke/Any?type=single"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            
            # We have to check if the API returned an error
            if data["error"] == True:
                return "Oops, the joke factory is closed. Try again!"
            return data["joke"]
        else:
            return "Error: Could not connect to the joke server."
    except Exception as e:
        return f"An unxpected error occured: {e}"

if __name__ == "__main__":
    print("Welcome to the randome Joke Generator!")
    print("\nHere's your joke: ")
    print("----------------------------------")

    joke = get_random_joke()
    print(joke)

    print("----------------------------------")