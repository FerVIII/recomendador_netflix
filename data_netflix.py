import kagglehub

# Download latest version
path = kagglehub.dataset_download("satpreetmakhija/netflix-movies-and-tv-shows-2021")

print("Path to dataset files:", path)