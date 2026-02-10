# Exercise 1: Async Image Downloader
import asyncio

# List of fake URLs to "download"
urls = [
    "http://example.com/image1.jpg",
    "http://example.com/image2.jpg",
    "http://example.com/image3.jpg",
]

async def download_image(url):
    print(f"Starting download: {url}")
    # TODO: Use asyncio.sleep(2) to simulate a network delay
    # Print when finished
    pass

async def main():
    # TODO: Use asyncio.gather to run download_image for all URLs concurrently
    pass

if __name__ == "__main__":
    asyncio.run(main())
