def check_username(user_names):
   # print ("hello")
    for user in user_names:
        #print (user)
        if (len(user)<5 or len(user)>20):
            return False
        for c in user:
            if not((c.isdigit() or c.islower() or c == '_')):
                return_value = False
    return True
print (check_username(['articccc', 'testttt', 'test-ing']))
    
