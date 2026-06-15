"""
Модуль 6. Интеграция программных модулей
API-приложение

Маршрут:
- GET /fullName -> {"value": "ФИО"}

При каждом обращении выводится одно ФИО из списка по очереди.
"""

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="Модуль 6. Интеграция программных модулей",
    version="1.0.0"
)

TEST_NAMES = [
    "Иванов Иван Иванович",
    "Петр0в Пётр Петрович",
    "Сидорова Анна!Мария",
    "Кузнецов@ Алексей",
    "Смирнова#Елена Дмитриевна",
    "Васильев$Василий",
    "Фёдоров%Фёдор Фёдорович",
    "Михайлова_Ольга Михайловна",
    "Новиков+Николай Николаевич",
    "Попова=Татьяна",
]

request_counter = 0


@app.get("/fullName")
async def get_full_name():
    global request_counter

    current_name = TEST_NAMES[request_counter % len(TEST_NAMES)]
    request_counter += 1

    return JSONResponse({
        "value": current_name
    })


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)
