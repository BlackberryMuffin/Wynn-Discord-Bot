# basic function to check if a url works
# rn it just checks if it starts with https:// or http://
# currently only used for checking whether an image url is a real or not so i dont have to put every image for it to work
def verify_url(url: str) -> bool:
    return url.startswith(("http://", "https://"))