import requests
import pandas as pd
import time

BASE_URL = "https://openlibrary.org/subjects/computer_science.json"

limit_per_request = 1000   # الحد الأقصى في كل طلب
total_books_needed = 5000

all_books = []
offset = 0

print("🚀 بدء استخراج كتب الإعلام الآلي من Open Library ...")

while len(all_books) < total_books_needed:

    params = {
        "limit": limit_per_request,
        "offset": offset
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code != 200:
        print("❌ حدث خطأ في الاتصال")
        break

    data = response.json()
    works = data.get("works", [])

    if not works:
        print("⚠️ لا توجد بيانات أخرى")
        break

    for book in works:

        title = book.get("title")

        authors = ", ".join(
            [author["name"] for author in book.get("authors", [])]
        )

        first_publish_year = book.get("first_publish_year")

        edition_count = book.get("edition_count")

        key = book.get("key")
        book_url = f"https://openlibrary.org{key}" if key else None

        cover_id = book.get("cover_id")
        cover_url = f"https://covers.openlibrary.org/b/id/{cover_id}-L.jpg" if cover_id else None

        all_books.append({
            "Title": title,
            "Authors": authors,
            "First Publish Year": first_publish_year,
            "Edition Count": edition_count,
            "Book URL": book_url,
            "Cover URL": cover_url
        })

    print(f"✅ المجموع الحالي: {len(all_books)}")

    offset += limit_per_request
    time.sleep(1)

df = pd.DataFrame(all_books)

df.to_csv("openlibrary_computer_science_books.csv",
          index=False,
          encoding="utf-8")

print("\n🎉 انتهى الاستخراج")
print("📊 العدد الكلي:", len(df))
print("📁 تم حفظ الملف: openlibrary_computer_science_books.csv")
