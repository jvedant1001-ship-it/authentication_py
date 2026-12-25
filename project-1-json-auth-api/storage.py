import json


def load_users():
    try:
        with open('user.json' , 'r') as f:
            return json.load(f)
    except(FileNotFoundError):
        return {"users": []}
    
def save_users(users):
    try:
        with open ('user.json' , 'w') as f:
           json.dump(users,f,indent=4)
        return True
 
    except(TypeError,ValueError):
        return( 'worng json input')

    
def get_username(username):
    try:
        with open('user.json' , 'r') as f:
            users = json.load(f)
            for existing_user in users['user']:
                if existing_user['username']  == username:
                    print('name taken')
                    return True
                
            return False

        
    except(FileNotFoundError):
        print('file not found')
        return False     
