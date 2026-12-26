import requests
import time

def osint(user_target):
    link = {
        "Github":f"https://github.com/{user_target}",
        "Instragram":f"https://www.instagram.com/{user_target}",
        "Facebook":f"https://www.facebook.com/{user_target}",
        "Tiktok":f"https://www.tiktok.com/@{user_target}",
        "X":f"https://x.com/{user_target}",
        "Reddit":f"https://reddit.com/user/{user_target}/about.json"
    }
    print(f"target:\n{user_target} on Proses!\n")
    time.sleep(5)
    
    
    headers = {"User-Agent":"Mozilla/5,0"}
    try:
        for name,url in link.items():
            respon = requests.get(url=url,headers=headers,timeout=3)
            if respon.status_code == 200:
                print(f'[+] Target Has Found {name} : {url}')
            else:
                print('[-] Target was not Found')
    except requests.exceptions.RequestException as e:
        print('[!] error : ',type(e).__name__)
    

target = str(input("Enter User Target: "))    

if __name__ == "__main__":
    osint(user_target=target)