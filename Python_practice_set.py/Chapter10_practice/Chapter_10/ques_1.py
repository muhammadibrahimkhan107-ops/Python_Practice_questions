class Programmer:
    company = "Microsoft"
    def __init__(self, name, language, salary):
        self.name = name
        self.language = language
        self.salary = salary

p = Programmer("Ibrahim", "Javascript" , 1200000)
print(p.name, p.language, p.salary, p.company)        
    