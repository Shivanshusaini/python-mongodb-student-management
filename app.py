from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError 
from pymongo.errors import BulkWriteError
# create a MongoClient object -client
#Make connection by passing local path
class MongoDBStudentManager:
    def __init__(self):    
        client = MongoClient("mongodb://localhost:27017/")
        print("Connected successfully!")

        mydb = client["Pythondb"]   #data base
        articles = mydb["articles"]

        self.student_mycollection = mydb["py_collection"]  #table 
        self.article_mycollection = mydb["articles"]
        
        # article = {
        #     "title": "Python OOP",
        #     "author": "Shivanshu",
        #     "views": 100
        # }

        # articles.insert_one(article)
    # Insert data -insert_many
    def add_student(self,id,student_name ,rollno, branch):
        student ={
            "_id":id,
            "name":student_name,
            "Roll_no":rollno,
            "Branch":branch
        }
        try:
            self.student_mycollection.insert_one(student)
            print(student_name,"add Successfully")

        except (DuplicateKeyError,BulkWriteError):
            print("Duplicate IDs Found!")
    
        # print("\n")
        # Insert data - Insert one
        # record = {
        #     "title": "MongoDB and Python",
        #     "description": "MongoDB is no SQL database",
        #     "tags": ["mongodb", "database", "NoSQL"],
        #     "viewers": 104
        # }
        # try:
        #     if self.student_mycollection.find_one({"title":"MongoDB and Python"}) is None:
        #         self.student_mycollection.insert_one(record)
        #         print("Article inserted successfully!")
        #     else:
        #         print("Article already exists!")
        # except DuplicateKeyError:
        #     print("Duplicate IDs Found!")
    def add_article(self, title, author, views):

        article = {
            "title": title,
            "author": author,
            "views": views
        }

        self.article_mycollection.insert_one(article)
        print("Article Added Successfully!")

    # Update
    def update_student(self,id,new_branch):
        result = self.student_mycollection.update_one( #     {"title": "MongoDB and Python"},
        #     {
        #     "$set":{
        #         "title": "MongoDB and Python updated",
        #         "description": "MongoDB is no SQL database",
        #         "tags": ["mongodb", "database", "NoSQL"],
        #         "viewers": 104
        #         }
        #     }
        {"_id":id},{"$set":{"Branch":new_branch}}
        )
        print("Matched documents :", result.matched_count)
        print("Modified documents:", result.modified_count)
        print("Document Updated Successfully!\n")

    # Delete 
    def delete_student(self, student_id):

        result = self.student_mycollection.delete_one(
            {"_id": student_id}
        )

        print("Deleted documents:", result.deleted_count)

    # READ (Final State)
    def get_students(self):
        print("Final Documents:\n")
        for document in self.student_mycollection.find():
            print(document)

    # GET ARTICLES

    def get_article(self):
        print("Final Documents:\n")
        for document in self.article_mycollection.find():
            print(document)
    
    def collection_clear(self):
        self.student_mycollection.delete_many({})
        print("Collection cleared!")

obj = MongoDBStudentManager()
# obj.add_student(1, "Vishwash", "1001", "CSE")
# obj.add_student(2, "Vishesh", "1002", "IT")
# obj.add_student(3, "Shivam", "1003", "ME")
# obj.add_student(4, "Yash", "1004", "ECE")

# obj.update_student(1,"DSA")
# obj.collection_clear()

# obj.get_students()
# obj.add_article("Python OOP", "Shivanshu", 100)
# obj.get_article()


while True:

    print("\n===== MENU =====")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Update Student Branch")
    print("4. Delete Student")
    print("5. Add Article")
    print("6. Show Articles")
    print("7. Clear Student Collection")
    print("8. Exit")

    choice = int(input("Enter Choice: "))

    match choice:

        case 1:
            student_id = int(input("Enter ID: "))
            name = input("Enter Name: ")
            roll_no = input("Enter Roll No: ")
            branch = input("Enter Branch: ")

            obj.add_student(student_id, name, roll_no, branch)

        case 2:
            obj.get_students()

        case 3:
            student_id = int(input("Enter Student ID: "))
            new_branch = input("Enter New Branch: ")

            obj.update_student(student_id, new_branch)

        case 4:
            student_id = int(input("Enter Student ID: "))

            obj.delete_student(student_id)

        case 5:
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            views = int(input("Enter Views: "))

            obj.add_article(title, author, views)

        case 6:
            obj.get_article()

        case 7:
            confirm = input(
                "Are you sure? (yes/no): "
            ).lower()

            if confirm == "yes":
                obj.collection_clear()

        case 8:
            print("Program Exited!")
            break

        case _:
            print("Invalid Choice!")