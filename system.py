import sqlite3
import sys

connection = None
c = None
loggedInUser = None  # track the current user's usr (id)

# taken from the week 6 lab sample code, connects to the database
def connect(path):
    global connection, c  # IMPORTANT: every function that uses sqlite3 should start with this line

    connection = sqlite3.connect(path)
    c = connection.cursor()
    c.execute('PRAGMA foreign_keys = ON;')  # enable foreign keys
    connection.commit()
    return 
    
# prompts user to log in, register, or exit program
def loginOrRegister():
    print('\nWelcome to Twitter (formerly X). Would you like to Sign In [sign in], Reigster [register], or Exit [exit]?')
    while(1):  
        openProgramChoice = input('> ').lower()
        match openProgramChoice:
            case 'sign in':
                signIn()
                break
            case 'register':
                register()
                break
            case 'exit':
                print('exiting program...')
                sys.exit(0)
                break
            case _:
                print('invalid input. Would you like to Sign In [sign in], Reigster [register], or Exit [exit]?')
    homeScreen()
    return

# gets user's id and password, authenticates it, and signs them in
def signIn():
    global connection, c, loggedInUser
    
    # enter and check username
    while(1):
        userID = input('Please enter your user ID: ')
        c.execute("SELECT * FROM users WHERE usr = ?;",userID)
        userInfo = c.fetchall()
        if(userInfo):
            break
        else:
            print('User ID not found.')
            
    # enter and check password
    while(1):
        passID = input('Please enter your password (case-sensitive): ')
        c.execute("SELECT * FROM users WHERE usr = ? AND pwd = ?;", (userID, passID))
        userInfo = c.fetchall()
        if(userInfo):
            break
        else:
            print('Incorrect password.')
    loggedInUser = userID
    return
          
# allows the user to input a name, email, and phone number. then the program makes a unique id and places them in the users database
def register():
    global connection, c, loggedInUser
    newUserName = input('Please enter your preferred name: ')
    newUserEmail = None
    newUserPhoneNumber = None
    # get email
    while(1):
        newUserEmail = input('Please enter your email: ')
        
        # makes sure the email has a '@' and a '.'
        if('@' in newUserEmail and '.' in newUserEmail):
            periodPositions = [pos for pos, char in enumerate(newUserEmail) if char == '.']  # creates a list of all period indexes (so we can use the index of the last period)
            
            # makes sure the @ isnt the first character and the last period used isnt the last character, isnt before the @, and isnt the one right after the @ 
            # this removes the following invalid email formats: "@xxxx.com", "xxxx@.com", "xxxx.@com", "xxxx@com."
            if(newUserEmail.find('@') > 0 and periodPositions[-1] > newUserEmail.find('@')+1 and periodPositions[-1] < len(newUserEmail)-1):
                break
            else:
                print('Invalid email.')
        else:
            print('Invalid email.')
    
    # get phone number
    while(1):
        newUserPhoneNumber = input('Please enter your phone number: ')
        
        # makes sure the phone number is 10 digits
        if(len(newUserPhoneNumber) == 10):
            try:
                int(newUserPhoneNumber)
                break
            except:
                print('Phone number must be a number.')
            
        else:
            print('Invalid phone number.')
            
    # get password
    newUserPassword = input('Please enter a password (case-sensitive): ')
    
    # generate user id
    newUserID = 1
    unused = False
    c.execute("SELECT usr FROM users")
    usedIDs = c.fetchall()
    #print(usedIDs)
    
    # find first available id over the number 0
    while(not unused):
        unused = True
        for id in usedIDs:
            if(newUserID == id[0]):
                newUserID += 1
                unused = False
    
    # add to database
    c.execute("INSERT INTO users(usr,name,email,phone,pwd) VALUES (?,?,?,?,?);",(newUserID,newUserName,newUserEmail,newUserPhoneNumber,newUserPassword))
    connection.commit()
    loggedInUser = newUserID
    return

# you get redirected here after logging in or registering
def homeScreen():
    global connection, c, loggedInUser
    c.execute("SELECT * FROM users WHERE usr = ?;",loggedInUser)
    currentUserInfo = c.fetchall()[0]  # the tuple of the logged in user's info
    
    print(f"\nWelcome to your home screen, {currentUserInfo[1]}!")
    
    # get user input and call associated functions
    while(1):
        print("Options: search for tweets or users [search], compose a tweet [tweet], list followers [followers], logout [logout]")
        userInput = input("> ").lower()
        match userInput:
            # if the user chooses the search option, let them decide between searching tweets and users
            case 'search':
                print('Would you like to search Tweets [tweets] or Users [users]?')
                searchMode = input("> ").lower()
                while(1):
                    match searchMode:
                        case 'tweets':
                            searchTweets()
                            break
                        case 'users':
                            searchUsers()
                            break
                        case _:
                            print('invalid search mode')
                break
            case 'tweet':
                composeTweet()
                break
            case 'followers':
                listFollowers()
                break
            case 'logout':
                print('logging out...')
                loggedInUser = None
                loginOrRegister()
                break
            case _:
                print('invalid option')
    return

def searchTweets():
    global connection, c, loggedInUser
    print('\nThis is the search tweets function.')
    return

def searchUsers():
    global connection, c, loggedInUser
    print('\nThis is the search users function.')
    return

def composeTweet():
    global connection, c, loggedInUser
    print('\nThis is the compose tweet function.')
    return

def listFollowers():
    global connection, c, loggedInUser
    print('\nThis is the list followers function.')
    return


def main():
    global connection, c
    path = sys.argv[1]  # takes file name from command line arguments
    #path = './prj-sample.db'  # use this if you dont wanna pass something through each time you run the program. otherwise, comment it out pls!
    connect(path)
    loginOrRegister()

if __name__ == '__main__':
    main()