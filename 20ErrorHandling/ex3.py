# Write a function get_name that accepts a dictionary and returns the value of key name. Ensure KeyError is handled.
def get_name(data):
    try:
        return data["name"]
    except KeyError:
        return "KeyError: 'name' key not found"


person = {"name": "Roshan", "age": 20}
print(get_name(person))

person = {"age": 20}
print(get_name(person))