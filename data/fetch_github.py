import csv, os ,requests

user ="iulist"
def fetch_repos(user:str):
    url = f"https://api.github.com/users/{user}/repos?per_page=100"
    r= requests.get(url, timeout=10)
    r.raise_for_status()
    return r.json()

def save_csv(rows, path="repos.csv"):
    fields = ["name","stargazers_count","forks_count","language","html_url"]
    with open(path, "w", newline='', encoding="utf-8") as f:
        w=csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow( {k: r.get(k) for k in fields} )
    print(f"saved {path}")

if __name__ == "__main__":
    repos=  fetch_repos(user)
    save_csv(repos,"data/repos.csv")