from database import session_local
from models import User

db=session_local()


try:
    new_user=User (
        username="demo_user",
        email="abc@gmail.com",
        hashed_password="abc"
    )
    db.add(new_user)
    db.commit()


    db.refresh(new_user)
    print("User inserted successfully!")
    print("User ID:", new_user.id)
    print("Username:", new_user.username)

except Exception as e:
    db.rollback()
    print("Error:",e)

finally:
    db.close()