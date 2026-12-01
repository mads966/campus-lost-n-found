class User:
  def  __init__(self, userID, username, passwordHash, email, permission):
    self.userID = userID
    self.username = username
    self.passwordHash = passwordHash
    self.email = email
    self.permission = permission

  def updateUsername(self, username):
    self.username = username

  def changePassword(self, passwordHash):
    self.passwordHash = passwordHash

  def updateEmail(self, email):
    self.email = email

  def deleteAccount(self):
    pass
    
  def isAdmin(self):
    return self.permission == "Admin"

  def isUser(self):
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

    
    
