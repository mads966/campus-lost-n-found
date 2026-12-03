from django.contrib.auth.models import Group

def create_groups():

  # Create the two groups
  regular_users, created = Group.objects.get_or_create(
    name="RegularUser"
  )

  admins, created = Group.objects.get_or_create(
    name="Admin"
  )

  print("User groups initialized.")
