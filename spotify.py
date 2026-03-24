import re
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials  
import pandas as pd
import matplotlib.pyplot as plt

# Spotify API credentials
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id='38c28b1be81b4e28901873cd20c4ad0e',  # Replace with your Spotify API client ID
    client_secret='7032e98a2b5c40738974ddda511f6c94'  # Replace with your Spotify API client secret
))


# Track URL
track_url = "https://open.spotify.com/track/56zZ48jdyY2oDXHVnwg5Di?si=a912fae74fa94cd2"
# Extract track ID
track_id = re.search(r'track/([a-zA-Z0-9]+)', track_url).group(1)

# Fetch track metadata
track = sp.track(track_id)

# Extract metadata
track_data = {
    "Track Name": track.get('name', 'N/A'),
    "Artist": track['artists'][0]['name'] if track.get('artists') else 'N/A',
    "Album": track['album']['name'] if track.get('album') else 'N/A',
    "Release Date": track['album']['release_date'] if track.get('album') else 'N/A',
    "Popularity": track.get('popularity', 0),   
    "Duration (min)": track.get('duration_ms', 0) / 60000
}
# Display data
print(f"\nTrack Name: {track_data['Track Name']}")
print(f"Artist: {track_data['Artist']}")
print(f"Album: {track_data['Album']}")
print(f"Release Date: {track_data['Release Date']}")
print(f"Popularity: {track_data['Popularity']}")
print(f"Duration (min): {track_data['Duration (min)']:.2f}")

# Convert to DataFrame
df = pd.DataFrame([track_data])
print("\nTrack metadata DataFrame")
print(df)

# Save to CSV
df.to_csv('track_metadata.csv', index=False)

# Visualization
features = ['Popularity', 'Duration (min)']  
values = [track_data[feature] for feature in features]

plt.bar(features, values)
plt.title("Track Metadata")
plt.xlabel("Features")
plt.ylabel("Values")
plt.show()