from bs4 import BeautifulSoup
import csv

with open("Stefon_clubs.html", "r", encoding='utf8') as f:
    markup = f.read().strip()
soup = BeautifulSoup(markup, 'html.parser')

table = soup.find('table').find('tbody')

with open('raw and utilities/clubs_raw.tsv', mode='r', newline='', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter='\t')
    for row in reader:
        new_tag = soup.new_tag('tr')
        for cell in row:
            new_cell = soup.new_tag('td')
            new_cell.string = cell
            new_tag.append(new_cell)
        table.append(new_tag)

with open("Stefon_clubs_table.html", "w", encoding='utf8') as f:
    f.write(str(table.prettify(formatter="html5")))