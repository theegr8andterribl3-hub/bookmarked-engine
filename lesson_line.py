lessons = [
    {"title": "Multiplying by 0 and 1", "done": True, "needs_review": False},
    {"title": "Multiplying by 2", "done": True, "needs_review": True},
    {"title": "Multiplying by 5", "done": False, "needs_review": False},
    {"title": "Multiplying by 10", "done": False, "needs_review": False},
]

def next_lesson(lessons):
    for lesson in lessons:
        if lesson["done"] == False:
            return lesson
    return None

def rate(lesson, rating):
    if rating == "got_it":
        lesson["done"] = True
        lesson["needs_review"] = False
    elif rating == "getting_there":
        lesson["done"] = True
        lesson["needs_review"] = True
    elif rating == "needs_more":
        lesson["done"] = False
        lesson["needs_review"] = True

def review_list(lessons):
    for lesson in lessons:
        if lesson.get("needs_review"):
            print(lesson["title"])

up_next = next_lesson(lessons)
if up_next == None:
    print("All lessons done! Time to add more.")
else:
    print("Up next:", up_next["title"])

print("---")
rate(up_next, "needs_more")
print("After 'Needs more':", next_lesson(lessons)["title"])

rate(up_next, "got_it")
print("After 'Got it':", next_lesson(lessons)["title"])

print("---")
print("Review list:")
review_list(lessons)