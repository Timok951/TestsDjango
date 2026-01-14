from faker import Faker 
from PIL import Image
import io
from locust import HttpUser, task, SequentialTaskSet, TaskSet, constant_throughput, between
import random

fake = Faker("ru_RU")

class UserTests(TaskSet):
    
        def on_start(self):
                self.client.headers = {"Authorization": 'Basic QWRtaW46TmFpbDE4MjU2'}

        @task(1) 
        def see_users(self):
            self.client.get("api/user/")

        @task(2)
        def see_user(self):
               self.client.get("api/user/?1")
        

class WebsiteUser(HttpUser):
        wait_time = constant_throughput(0.1)

        tasks = [
                UserTests
        ]


"""
for i in range(15):
   print (fake.email(domain="isipt"))

image_bytes = fake.image()

imag = Image.open(io.BytesIO(image_bytes)) """

""" class StudentTests(TaskSet):
    def on_start(self):
        self.client.post("/login/", data={
            "username":"admin",
            "password": "Qwerty_123"
        }) 

        @task 
        def add_student(self):
            student_data = {
                "name":fake.middle_name_male(),
                "firstname":fake.first_name_male(),
                "lastName": fake.last_name_male(),
                "corpEmail": fake.email(domain="mpt.ru"),
                "university": random.choice([
                    "c3c273984",
                    "jdaho8348",
                    "hslf3uhfslh"
                ]),
                "pasport.series":str(fake.random_int(min=1000, max=9999)),
                "pasport.number":str(fake.random_int(min=1000, max=9999))

            }

            self.client.post("/students/add", data=student_data)


class WebsiteUser(HttpUser):
    wait_time = constant_throughput(2)

    tasks = [
        StudentTests
    ] """