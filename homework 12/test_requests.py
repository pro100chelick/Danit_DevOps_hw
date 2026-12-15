import json
import requests

BASE_URL = "http://127.0.0.1:5000/students"
RESULTS_FILE = "results.txt"

_out = open(RESULTS_FILE, "w", encoding="utf-8")


def log(text=""):
    """Вивід у консоль і запис у results.txt."""
    print(text)
    _out.write(text + "\n")


def show(step, response):
    log(f"{step}")
    log(f"{response.request.method} {response.request.url} -> {response.status_code}")
    log(json.dumps(response.json(), ensure_ascii=False, indent=2))
    log("-" * 60)


def main():
    ids = []

    show("1. Отримати всіх студентів (GET)", requests.get(BASE_URL))

    log("2. Створити трьох студентів (POST)")
    students = [
        {"first_name": "Іван", "last_name": "Петренко", "age": 20},
        {"first_name": "Марія", "last_name": "Коваленко", "age": 21},
        {"first_name": "Олег", "last_name": "Шевченко", "age": 22},
    ]
    for s in students:
        r = requests.post(BASE_URL, json=s)
        show("   POST", r)
        ids.append(r.json()["id"])
    first, second, third = ids

    show("3. Отримати всіх студентів (GET)", requests.get(BASE_URL))
    show("4. Оновити вік другого студента (PATCH)",
         requests.patch(f"{BASE_URL}/{second}", json={"age": 25}))
    show("5. Отримати другого студента (GET)", requests.get(f"{BASE_URL}/{second}"))
    show("6. Оновити імʼя, прізвище та вік третього студента (PUT)",
         requests.put(f"{BASE_URL}/{third}",
                      json={"first_name": "Андрій", "last_name": "Мельник", "age": 30}))
    show("7. Отримати третього студента (GET)", requests.get(f"{BASE_URL}/{third}"))
    show("8. Отримати всіх студентів (GET)", requests.get(BASE_URL))
    show("9. Видалити першого студента (DELETE)", requests.delete(f"{BASE_URL}/{first}"))
    show("10. Отримати всіх студентів (GET)", requests.get(BASE_URL))

    _out.close()


if __name__ == "__main__":
    main()
