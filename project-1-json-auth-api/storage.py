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
        users = load_users()
        for existing_user in users['users']:
                if existing_user['username']  == username:
                    return True
                
        return False

        
    except(FileNotFoundError):
        print('file not found')
        return False 
        
def get_next_id():
    users = load_users()

    if not users['users']:
        return 1

    user_ids = []

    for user in users['users']:
        user_ids.append(user['id'])

    return max(user_ids) + 1
