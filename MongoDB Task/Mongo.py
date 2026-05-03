from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["mongo_task"]

students = db["students"]
departments = db["departments"]

def print_collection(title, collection):
    print(f"\n{title}")
    for doc in collection.find():
        print(doc)

print("=== MongoDB Task Started ===")
print("Connected to MongoDB successfully.\n")

# Reset collections
students.delete_many({})
departments.delete_many({})

# 1) Insert
print("1) Creating collections and inserting documents...")

students.insert_many([
    {"_id": 1, "name": "Ali", "age": 20},
    {"_id": 2, "name": "Sara", "age": 21},
    {"_id": 3, "name": "Omar", "age": 22}
])

departments.insert_many([
    {"_id": 1, "dept_name": "CS"},
    {"_id": 2, "dept_name": "IT"},
    {"_id": 3, "dept_name": "IS"}
])

print("Documents inserted successfully.")

print_collection("Students after insertion:", students)
print_collection("Departments after insertion:", departments)

# 2) Delete
print("\n2) Deleting one document from each collection...")

students.delete_one({"_id": 3})
departments.delete_one({"_id": 3})

print("Deleted documents with _id = 3.")

print_collection("Students after deletion:", students)
print_collection("Departments after deletion:", departments)

# 3) Add Score
print("\n3) Adding Score arrays...")

students.update_one({"_id": 1}, {"$set": {"Score": [1, 2, 0]}})
students.update_one({"_id": 2}, {"$set": {"Score": [1, 2, 3, 0]}})

departments.update_one({"_id": 1}, {"$set": {"Score": [2, 4, 0]}})
departments.update_one({"_id": 2}, {"$set": {"Score": [2, 4, 6, 0]}})

print("Score arrays added.")

print_collection("Students after adding Score:", students)
print_collection("Departments after adding Score:", departments)

# 4) Apply logic
print("\n4) Applying Score logic...")

students.update_one({"_id": 1}, {"$set": {"Score.2": 5}})
students.update_one({"_id": 2}, {"$set": {"Score.3": 6}})

departments.update_one({"_id": 1}, {"$set": {"Score.2": 5}})
departments.update_one({"_id": 2}, {"$set": {"Score.3": 6}})

print("Score logic applied successfully.")

print_collection("Students after Score logic:", students)
print_collection("Departments after Score logic:", departments)

# 5) Multiply
print("\n5) Multiplying Score by 20...")

for doc in students.find():
    if "Score" in doc:
        new_score = [x * 20 for x in doc["Score"]]
        students.update_one({"_id": doc["_id"]}, {"$set": {"Score": new_score}})

for doc in departments.find():
    if "Score" in doc:
        new_score = [x * 20 for x in doc["Score"]]
        departments.update_one({"_id": doc["_id"]}, {"$set": {"Score": new_score}})

print("Score values multiplied by 20.")

print_collection("Students after multiplication:", students)
print_collection("Departments after multiplication:", departments)

# 6) One-to-many
print("\n6) Creating one-to-many relationship...")

students.update_one({"_id": 1}, {"$set": {"department_id": 1}})
students.update_one({"_id": 2}, {"$set": {"department_id": 1}})

print("Students assigned to department 1.")

print_collection("Students after relationship:", students)
