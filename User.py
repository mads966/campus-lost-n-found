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

class RegularUser(User):
  def __init__(self, userID, username, passwordHash, email
