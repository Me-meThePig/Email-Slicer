# get user email
email = input('Enter your email: ')

try:
    # make sure email isn't just an @ symbol
    if len(email) > 2:
        # diveide the email into username and domain name
        divider = email.index('@')
        username = email[0:divider]
        domain = email[divider+1:]

        # print result
        print(f'Your username is {username}, and your domain name is {domain}.')
    else:
        print('Invalid email.')
except:
    print('Invalid email.')