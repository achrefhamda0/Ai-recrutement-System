class Candidate :
    def __init__(self, cin,name, age, email, skills, experience):
        self.cin = cin
        self.name = name
        self.age = age
        self.email = email
        self.skills = skills
        self.experience = experience
    def display_info(self):
        print(f"Cin: {self.cin}, Name: {self.name}, Age: {self.age}, Email: {self.email}, Skills: {self.skills}, Experience: {self.experience} years")