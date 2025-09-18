##########################################
# Engine = The road from your Python app to PostgreSQL.
# Session = Your car that drives on that road carrying queries (add, update, delete, fetch).
# sessionmaker = A car factory. You configure it once, and then you can produce as many Session() cars as you need.
##########################################

from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

## getting the database details
db_url = "postgresql://postgres:1234@localhost:5432/rahul"

# function to create a connection engine between Python and your database (PostgreSQL here)
engine = create_engine(db_url)

# to create a new database connection or any request, we requires a session  
session = sessionmaker(autoflush=False, bind=engine)