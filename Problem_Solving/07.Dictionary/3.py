# Q3. Safe Access
# Given book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}, use get() to print the title, the price and the publisher. If the publisher is missing, print Not Available.

book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}

title=book.get("title")
author=book.get("author")
publisher=book.get("publisher","Not Available")
print(title,author,publisher)