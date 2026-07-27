playlists = {
    "user1": {
        "Favourites": ["Song1", "Song2"]
    }
}

user = input("Enter username: ")
playlist = input("Enter playlist name: ")
song = input("Enter song name: ")

if user not in playlists:
    playlists[user] = {}

if playlist not in playlists[user]:
    playlists[user][playlist] = []

playlists[user][playlist].append(song)

print("\nUpdated Playlists")
print(playlists)