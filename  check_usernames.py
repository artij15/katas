def check_username(user_names):
    return_value = False
    print(user_names)
    for user in user_names:
        print (user)
        if len(user)<5 or len(user)>20:
            return False
        for c in user:
            if (c.isdigit() or c.islower() or c == '_'):
                return_value = True
            else:
                return_value = False
        
    return return_value
    print (check_username('articccc', 'test', 'testing'))
    
