from fastapi import FastAPI, Body

app = FastAPI()

courses_db = [
    {'id' : 1, 'instructor' : 'Tolga', 'title' : 'Python', 'category' : 'Development' },
    {'id' : 2, 'instructor' : 'Ahmet Talha', 'title' : 'Linux', 'category' : 'Development' },
    {'id' : 3, 'instructor' : 'Alp Emre', 'title' : 'Database', 'category' : 'Development' },
    {'id' : 4, 'instructor' : 'Deniz', 'title' : 'Art', 'category' : 'History of Art' },
    {'id' : 5, 'instructor' : 'Kerem', 'title' : 'Music', 'category' : 'Music' },
    {'id' : 6, 'instructor' : 'Tolga', 'title' : 'Ubuntu', 'category' : 'Development' }
]

#uvicorn main:app --reload

# WEB GELİŞTİRME UYGULAMALARINDA ASENKRON ŞEKİLDE ÇALIŞIRIZ
# @app, FastAPI uygulamasını temsil eder.
# .get, Bu rotanın bir HTTP GET isteği(veri alma) beklediğini söyler


#GET İşlemleri
@app.get("/")
async def hello_world():
    return {"message": "Hello World"}


@app.get("/courses")
async def get_all_courses():
    return courses_db



#Path Parameter İle Sorgu
@app.get("/courses/{course_title}")
async def get_course(course_title : str):
    for course in courses_db:
        if course.get('title') == course_title:
            return course

#"/courses/{course_title}"), Buradaki süslü parantez {} bir Path Parameter (Yol Parametresi) tanımlar.
# Yani kullanıcı tarayıcıya /courses/Python yazdığında, "Python" değeri otomatik olarak değişkene aktarılır.


@app.get("/courses/{course_id}")
async def get_course_by_id(course_id : str):
    for course in courses_db:
        if course.get('id') == course_id:
            return course

#Patikalar(Path) çakıştığında üstteki çalışır


@app.get("/courses/byid/{course_id}")   #Bu çalışır
async def get_course_by_id(course_id : int):
    for course in courses_db:
        if course.get('id') == course_id:
            return course



#Query Parameter İle Sorgu
@app.get("/courses/")
async def get_category_by_query(category: str):
    courses_to_return = []
    for course in courses_db:
        if course.get('category') == category:
            courses_to_return.append(course)
    return courses_to_return



#Path ve Query Birleşik Sorgu
@app.get("/courses/{course_instructor}/")
async def get_instructor_category_by_query(course_instructor: str, category: str):
    courses_to_return = []
    for course in courses_db:
        if course.get('instructor') == course_instructor and course.get("category") == category:
            courses_to_return.append(course)
    return courses_to_return


#POST İşlemleri
@app.post("/courses/create_course")
async def create_course(new_course = Body()):
    courses_db.append(new_course)



#UPDATE İşlemleri
@app.put("/courses/update_course")
async def update_course(updated_course =  Body()):
    for index in range(len(courses_db)):
        if courses_db[index].get("id") == updated_course.get("id"):
            courses_db[index].update(updated_course)



#DELETE İşlemleri
@app.delete("/courses/delete_course/{course_id}")
async def delete_course(course_id: int):
    for index in range(len(courses_db)):
        if courses_db[index].get("id") == course_id:
            courses_db.pop(index)
            break










