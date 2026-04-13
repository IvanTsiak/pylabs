from ukr_bible import Bible

bible = Bible()

random_v = bible.random_verse()
print(f"({random_v.book_long} {random_v.chapter}-{random_v.verse}) {random_v.text}")