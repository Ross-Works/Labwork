# Create a class Employee that has:
# 	attributes: name, dob, age, salary, skill_sets.
# Create class Developer inheriting Employee that has:
# 	Additional  attribute: github_link, is_fullstack.
# 	method: show_profile that returns {name} has skills: s1, s2. Git: {git_link}.
# Create class HR inheriting Employee that has:
# 	Additional  attribute: is_manager, onboard_rate.
# 	method: show_profile that returns {name} has skills: s1, s2. Onboard rate: {rate}.
# 5 developers and 2 HR joined the company. Create objects for them with random attribute.
# Create list developers_list with all developer objects and list hr_list with all HR objects.
# Loop through developers_list to display developer's name with both Python and Git skill.

class Employee:
    def __init__(self, name, dob, age, salary, skill_sets):
        self.name = name
        self.dob = dob
        self.age = age
        self.salary = salary
        self.skill_sets = skill_sets

class Developer(Employee):
    def __init__(self, name, dob, age, salary, skill_sets, github_link, is_fullstack):
        super().__init__(name, dob, age, salary, skill_sets)
        self.github_link = github_link
        self.is_fullstack = is_fullstack

    def show_profile(self):
        print(f"{self.name} has skills: {', '.join(self.skill_sets)}. Git: {self.github_link}")

class HR(Employee):
    def __init__(self, name, dob, age, salary, skill_sets, is_manager, onboard_rate):
        super().__init__(name, dob, age, salary, skill_sets)
        self.is_manager = is_manager
        self.onboard_rate = onboard_rate

    def show_profile(self):
        print(f"{self.name} has skills: {', '.join(self.skill_sets)}. Onboard rate: {self.onboard_rate}")


d1 = Developer("Ram", "2000-01-10", 26, 50000, ["Python", "Git"], "github.com/ram", True)
d2 = Developer("Hari", "1999-03-15", 27, 55000, ["Java", "Git"], "github.com/hari", False)
d3 = Developer("Sita", "2001-07-20", 25, 48000, ["Python", "HTML"], "github.com/sita", True)
d4 = Developer("Gita", "1998-09-25", 28, 60000, ["Python", "Git", "React"], "github.com/gita", True)
d5 = Developer("John", "1997-11-05", 29, 65000, ["C++", "Git"], "github.com/john", False)

h1 = HR("Rabindra", "1995-05-10", 31, 45000, ["Communication", "Management"], True, 90)
h2 = HR("Roshan", "1996-08-18", 30, 47000, ["Recruitment", "Leadership"], False, 85)

developers_list = [d1, d2, d3, d4, d5]
hr_list = [h1, h2]

print("Developer Profiles")
for developer in developers_list:
    developer.show_profile()

print("HR Profiles")
for hr in hr_list:
    hr.show_profile()

print("Developers with Python and Git skills")

for developer in developers_list:
    if "Python" in developer.skill_sets and "Git" in developer.skill_sets:
        print(developer.name)