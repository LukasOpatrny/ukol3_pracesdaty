from bs4 import BeautifulSoup

# --- 1) Načtení HTML ze souboru ---
with open("data.html", "r", encoding="utf-8") as f:
    html = f.read()

# --- 2) Parsování HTML pomocí BeautifulSoup ---
soup = BeautifulSoup(html, "html.parser")

# --- 3) Strukturovaný výpis dat ---
print("Nadpis (h1):")
print(soup.find("h1").get_text())

print("\nOdstavce (p):")
for p in soup.find_all("p"):
    print("-", p.get_text())

print("\nPoložky seznamu (li):")
for li in soup.find_all("li"):
    print("-", li.get_text())

# --- BONUS: Uložení dat zpět do nového HTML ---
new_html = soup.prettify()

with open("vystup.html", "w", encoding="utf-8") as f:
    f.write(new_html)

print("\nSoubor 'vystup.html' byl vytvořen.")
