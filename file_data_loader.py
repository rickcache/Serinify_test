import json

class DataLoad:

    def json_load_register(self, file_name):
        with open(file_name) as f:
            data = json.load(f)
            return [
                (
                    item["r_fullname"],
                    item["r_address"],
                    item["r_email"],
                    item["r_phone"],
                    item["r_password"]
                )
                for item in data["users"]
            ]
            
    def json_load_login(self, file_name):
        with open(file_name) as f:
            data = json.load(f)
            return [
                (
                    item["email"],
                    item["password"]
                )
                for item in data["users"]
            ]
            
        
    def json_load_thought(self, file_name):
        with open(file_name) as f:
            data = json.load(f)
            return [
                (
                    item["thought"]
                )
                for item in data["users"]
            ]            
            
          
    def json_load_journal(self, file_name):
        with open(file_name) as f:
            data = json.load(f)
            return [
                (
                    item["day"]
                )
                for item in data["users"]
            ]                    
    
    
    def json_load_edit(self, file_name):
        with open(file_name) as f:
            data = json.load(f)
            return [
                (
                    item["e_name"],
                    item["e_address"],
                    item["e_email"],
                    item["e_phone"]
                )
                for item in data["users"]
            ]                    
