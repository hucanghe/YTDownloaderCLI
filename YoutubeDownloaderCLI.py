from pytube import YouTube
import os

def download_video_cli():
    print("=== YouTube Video Downloader ===")
    
    # Get URL from user
    url = input("Enter YouTube URL: ").strip()
    
    if not url:
        print("URL cannot be empty!")
        return
    
    try:
        # Create YouTube object
        yt = YouTube(url)
        
        # Display video info
        print(f"\nVideo Title: {yt.title}")
        print(f"Duration: {yt.length // 60}:{yt.length % 60:02d}")
        print(f"Author: {yt.author}")
        print(f"Views: {yt.views:,}")
        
        # Get available streams
        print("\nAvailable streams:")
        streams = yt.streams.filter(progressive=True, file_extension='mp4')
        for i, stream in enumerate(streams):
            print(f"{i+1}. {stream.resolution} - {stream.mime_type}")
        
        # Let user choose quality
        choice = input("\nEnter stream number (or press Enter for highest quality): ").strip()
        
        if choice:
            stream = streams[int(choice) - 1]
        else:
            stream = streams.order_by('resolution').desc().first()
        
        # Download path
        download_path = input("Enter download path (or press Enter for Downloads): ").strip()
        if not download_path:
            download_path = os.path.expanduser("~/Downloads")
        
        # Download
        print(f"\nDownloading {stream.resolution} video...")
        stream.download(output_path=download_path)
        print("Download completed successfully!")
        
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    download_video_cli()