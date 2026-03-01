import hrequests
from bs4 import BeautifulSoup
import mysql.connector

connector = mysql.connector.connect(
    host="localhost",
    user="root",
    database="rei",
    password="?"
)
cursor = connector.cursor()


for i in range(1,24):
    url = f"https://www.rei.com/c/camping-and-hiking/f/scd-deals?page={str(i)}"
    response = hrequests.get(url)
    soup = BeautifulSoup(response.text,"html.parser")
    products = soup.find_all("li", class_="VcGDfKKy_dvNbxUqm29K")

    for product in products:
        brand = product.find("span", class_="nL0nEPe34KFncpRNS29I").text
        title = product.find("span", class_="Xpx0MUGhB7jSm5UvK2EY").text
        price = product.find("div",class_="wKj5r3LozHWJf0OtkWPp").find("span").text
        link = "https://www.rei.com/" + product.find("a").get("href")
        sql ="INSERT INTO datas_table (brand,title,price,link) VALUES(%s,%s,%s,%s)"
        values = (brand,title,price,link)
        cursor.execute(sql,values)
        # print(cursor.rowcount)
connector.commit()
