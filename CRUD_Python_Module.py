# Scott Weiss
# CS 340 - Project 2 - Weiss
# Prof. Gebre-Amlak
# 2026-02-22

# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, USER, PASS): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        #USER = 'aacuser' 
        #PASS = 'SNHU1234' 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # Create a method to return the next available record number for use in the create method
            
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        if data is not None: 
            insertedData = self.database.animals.insert_one(data)  # data should be dictionary
            return True if insertedData.acknowledged else False  # Return True if successfully created
        else: 
            raise Exception("Nothing to save, because data parameter is empty") 

    # Create method to implement the R in CRUD.
    def read(self, data):
        if data: 
            readData = list(self.database.animals.find(data))  # data should be dictionary, converted to list
        else: 
            readData = list(self.database.animals.find({})) # if none, set empty list
        return readData  # return the read data
    
    # Create method to implement the U in CRUD
    def update(self, data, newData):
        if data:
            updateData = self.database.animals.update_one(data, newData) #data should be dictionary
        else:
            raise Exception("Nothing to update, because data parameter is empty")
        return updateData # return updated data, if any
            
    # Create method to implement the D in CRUD
    def delete(self, data):
        if data:
            deleteData = self.database.animals.delete_one(data) #data should be dictionary
        else:
            raise Exception("Nothing to delete, because data parameter is empty")
        return deleteData #return deleted data, if any