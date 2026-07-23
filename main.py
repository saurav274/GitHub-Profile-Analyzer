import requests

username= input("Enter GitHub Username: ")

url = f"https://api.github.com/users/{username}" # URL for user profile
repo_url = f"https://api.github.com/users/{username}/repos" # URL for Repo

try:
    # request for user profile
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()

    # Second request for repos
    repo_response = requests.get(repo_url, timeout=10)
    repo_response.raise_for_status()
    repo_data=repo_response.json()

    top_repo = max(repo_data, key=lambda repo: repo["stargazers_count"]) # Finds top repo on basis of maximum stars

    # Checks if user have no repos
    if repo_data:
        top_repo = max(repo_data, key=lambda repo: repo["stargazers_count"])
    else:
        top_repo = None

    # Counts how many languages user had used
    language_counts = {}
    for repo in repo_data:
        lang=repo.get("language")
        if lang:
            if lang in language_counts:
                language_counts[lang] += 1
            else:
                language_counts[lang] = 1 

    # Sort languages on descending  order
    sorted_languages = sorted(
        language_counts.items(),
        key=lambda item: item[1],
        reverse = True
    )

    # Shows user profile
    print('''===================================
        🐙 GitHub Profile
===================================''')
    print("📛 Username: ",data["login"])
    print("Account Type: ",data["user_view_type"])
    print("📅Created at: ",data["created_at"])
    print("👤Name: ",data["name"])
    print("🏢Company: ",data["company"] or "Not specified")
    print("📍Location: ",data["location"]or "Not specified")
    print("Email: ",data["email"]or "Not specified")
    print("Twitter Username: ",data["twitter_username"]or "Not specified")
    print("📝Bio: ",data["bio"]or "Not specified")
    print("📦Public Repos: ",data["public_repos"])
    print("Public Gists: ",data["public_gists"])
    print("👥Followers: ",data["followers"])
    print("➡️ Following: ",data["following"])
    print("===================================")
    # Shows languages used by user
    print("\n💻 Languages Used")
    print("-------------------------")
    for language,count in sorted_languages:
        print(f"{language}: {count}")

    # Shows user's top repo
    print("-------------------------")
    if top_repo:
        print("\nTop Repo")
        print("-------------------------")
        print("Repo Name: ",top_repo["name"])
        print("Total stars: ",top_repo["stargazers_count"])
        print("Watchers: ",top_repo["watchers_count"])
        print("Language used: ",top_repo["language"])
        license_info = top_repo.get("license")
        if license_info:
            print("License:", license_info["name"])
        else:
            print("License: Not specified")
    else:
        print("\nTop Repo")
        print("-------------------------")
        print("No public repositories found.")
# Error Handling
except requests.exceptions.HTTPError:
    print("GitHub user not found.")
except requests.exceptions.ConnectionError:
    print("Your internet connection disconnected")
except requests.exceptions.RequestException as e:
    print(e)