class User:
  def  __init__(self, userID, username, passwordHash, email, permission):
    self.userID = userID
    self.username = username
    self.passwordHash = passwordHash
    self.email = email
    self.permission = permission

  def updateUsername(username):
    self.username = username

  def changePassword(passwordHash):
    self.passwordHash = passwordHash

  def updateEmail(email):
    self.email = email

  def deleteAccount():
    pass
    
  def isAdmin():
    return self.permission == "Admin"

  def isUser():
    return not self.isAdmin()
    
  def flagReport(self, reportID):
    pass


class RegularUser(User):
  def __init__(self, userID, username, passwordHash, email):
    super().__init__(userID, username, passwordHash, email, "User")
    self.lostReports = []
    self.foundReports = []
    self.possibleMatches = []

  def submitLostReport(self):
    pass

  def submitFoundReport(self):
    pass

  def editReport(self, reportID):
    pass

  def removeReport(self, reportID):
    pass



class Admin(User):
  def __init__(self, userID, username, passwordHash, email):
    super().__init__(userID, username, passwordHash, email, "Admin")

    self.reportsToReview[]

    def removeReport(self, reportID):
      #remove report from databases

    def removeUser(self, userID):

    def reviewReport(self, reportID):

    
    
