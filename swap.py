from datetime import datetime


# 1. تعريف القاعات (7 كبار + 3 صغار)

halls = []

# القاعات الكبيرة (250 كرسي)
for i in range(1, 8):
    halls.append({"id": f"H{i}", "size": 250})

# القاعات الصغيرة (80 كرسي)
for i in range(8, 11):
    halls.append({"id": f"H{i}", "size": 80})


# 2. الأفلام وتوزيعها على القاعات

schedule = [
    {"movie": "الست", "hall": "H1", "time": "18:00"},
    {"movie": "المشروع X", "hall": "H2", "time": "18:00"},
    {"movie": "خريطة رأس السنة", "hall": "H3", "time": "18:00"},
    {"movie": "الدشاش", "hall": "H4", "time": "18:00"},
    {"movie": "المستريحة", "hall": "H5", "time": "18:00"},
    {"movie": "طلقني", "hall": "H6", "time": "18:00"},
    {"movie": "البحث عن رامبو", "hall": "H7", "time": "18:00"},
    {"movie": "إن غاب القط", "hall": "H8", "time": "18:00"},
    {"movie": "الملحد", "hall": "H9", "time": "18:00"},
    {"movie": "سنو وايت", "hall": "H10", "time": "18:00"}
]


bookings = []


def swap_low_high_movies(bookings, schedule, halls):
    # 1. نحسب عدد التذاكر لكل فيلم
    ticket_counts = {}
    for b in bookings:
        count = len(b["seats"]) if b["type"] == "family" else 1
        movie = b["movie"]
        if movie in ticket_counts:
            ticket_counts[movie] += count
        else:
            ticket_counts[movie] = count

    # 2. نحدد حجم كل قاعة
    hall_sizes = {}
    for h in halls:
        hall_sizes[h["id"]] = h["size"]

    # 3. نقسم الأفلام حسب حجم القاعة
    big = []
    small = []
    for s in schedule:
        movie = s["movie"]
        hall = s["hall"]
        size = hall_sizes[hall]
        sales = ticket_counts.get(movie, 0)

        if size >= 250:
            big.append({"movie": movie, "hall": hall, "sales": sales})
        elif size <= 80:
            small.append({"movie": movie, "hall": hall, "sales": sales})

    # 4. نختار أقل فيلم مبيعات في الكبيرة
    if len(big) > 0:
        worst_big = big[0]
        for film in big:
            if film["sales"] < worst_big["sales"]:
                worst_big = film
    else:
        print("There are no movies in the big halls.")
        return

    # 5. نختار أعلى فيلم مبيعات في الصغيرة
    if len(small) > 0:
        best_small = small[0]
        for film in small:
            if film["sales"] > best_small["sales"]:
                best_small = film
    else:
        print(" There are no movies in the small halls.")
        return

    # 6. نبدّل لو فيه فرصة
    if best_small["sales"] > worst_big["sales"]:
        for s in schedule:
            if s["movie"] == worst_big["movie"]:
                s["hall"] = best_small["hall"]
            elif s["movie"] == best_small["movie"]:
                s["hall"] = worst_big["hall"]
        print(f"Halls changed, Done '{worst_big['movie']}' و '{best_small['movie']}'")
    else:
        print("No need to switch")


if __name__ == "__main__":
    print(f"\n📅Daily operation: {datetime.now().date()}")
    swap_low_high_movies(bookings, schedule, halls)
