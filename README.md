# Commands to Initialize Database
Step-1: Open python shell in the project directory(folder)
Step-2: Run below commands
---
from book import db,app
with app.app_context():
 db.create_all()
---
