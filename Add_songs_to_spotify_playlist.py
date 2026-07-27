def add_song_to_playlist(playlists, user, playlist_name, song_title, artist):

    if user not in playlists:
        playlists[user] = {}

    if playlist_name not in playlists[user]:
        playlists[user][playlist_name] = []

    playlists[user][playlist_name].append({
        "title": song_title,
        "artist": artist
    })


playlists = {}

n = int(input("Enter number of songs to add: "))

for i in range(n):
    user = input("\nEnter username: ")
    playlist = input("Enter playlist name: ")
    title = input("Enter song title: ")
    artist = input("Enter artist: ")

    add_song_to_playlist(playlists, user, playlist, title, artist)

print("\nPlaylists")
print(playlists)