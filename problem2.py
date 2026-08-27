class Employee:
    def __init__(self, name, salary,language):
        self.name = name
        self.salary = salary
        
    def show_info(self):
        return f'{self.name} earns {self.salary}'
    def code(self):
        return f'{self.name} is coding in {self.language} '
    
    
class Developer(Employee):
    def __init__(self):
        super().__init__()
        self.language = language
        
developer1 = Developer('shubu', 50000, 'python')
print(developer1.show_info())
print(developer1.code())


