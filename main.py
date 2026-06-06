import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

# वेबसाइट URL
BASE_URL = "https://riceeducation.in/"

# request headers (important for real sites)
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

response = requests.get(BASE_URL, headers=HEADERS)
soup = BeautifulSoup(response.text, "html.parser")

data = []
sr = 1

# nav find करने की कोशिश
nav = soup.find("nav")

if not nav:
    print("Nav not found, trying header...")
    nav = soup.find("header")

if not nav:
    print("Menu not found!")
    exit()

# top level UL
ul = nav.find("ul")

if not ul:
    print("UL not found!")
    exit()

# main menu loop
for li in ul.find_all("li", recursive=False):

    main_a = li.find("a", href=True)
    if not main_a:
        continue

    main_name = main_a.get_text(strip=True)
    main_url = urljoin(BASE_URL, main_a["href"])

    sub_ul = li.find("ul")

    # अगर submenu है
    if sub_ul:
        for sub_li in sub_ul.find_all("li"):
            sub_a = sub_li.find("a", href=True)
            if not sub_a:
                continue

            sub_name = sub_a.get_text(strip=True)
            sub_url = urljoin(BASE_URL, sub_a["href"])

            # skip dummy links
            if sub_url.endswith("#"):
                continue

            data.append([
                sr,
                main_name,
                main_url,
                sub_name,
                sub_url
            ])
            sr += 1

    else:
        # no submenu
        if main_url.endswith("#"):
            continue

        data.append([
            sr,
            main_name,
            main_url,
            "",
            ""
        ])
        sr += 1


# DataFrame बनाना
columns = ["SR", "Main Menu", "Main URL", "Sub Menu", "Sub URL"]
df = pd.DataFrame(data, columns=columns)

# Excel export
file_name = "menu_riceeducation.xlsx"
df.to_excel(file_name, index=False)

print(f"✅ Excel file created: {file_name}")