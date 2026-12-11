import requests

def get_data_from_api():
    url = "https://prod-main-api-704464-00tre1p1erm.compute.instacloud-edge.com/api/v1/public/quotes/quote/random"
    response = requests.get(url).json()
    if response["success"] and "data" in response:
        authorName = response["data"]["author"]
        authorContent = response["data"]["content"]
        return authorName, authorContent
    else:
        raise Exception("Failed to fetch User Data..")

def main():
    try:
        authorName, authorContent = get_data_from_api()
        print(f"authorName: {authorName}\n authorContent: {authorContent}")
    except Exception as e:
        print(f"Error:{e}")

if __name__ == "__main__":
    main()