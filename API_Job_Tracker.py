
# import libraries
import os
import requests
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Initialize and load the variables from your .env file
load_dotenv()

# EXTRACT FUNCTION
# function will "knock on the door" of the RemoteOK API and ask for data.    
def extract_jobs():
    url = "https://remoteok.com/api"
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    response = requests.get(url, headers=headers)
    data = response.json()
    
    # skips the first item in the list which contains metadata about the API response
    return data[1:]

# TRANSFORM FUNCTION

# This function will take the data from the API and transform it into a format that can be easily loaded into a database.
def transform_jobs(raw_data):
    df = pd.DataFrame(raw_data)
    
    # Filter foronly "data" or "engineer" in the position column
    mask = df['position'].str.contains('data|engineer', case=False, na=False)
    df = df[mask]
    
    # Convert lists like ['python', 'sql'] to "python, sql"
    df['tags'] = df['tags'].apply(lambda x: ", ".join(x) if isinstance(x, list) else x)
    
    return df

# LOAD FUNCTION

# This function will take the transformed data and load it into a PostgreSQL database.
def load_to_db(df):
    # Grab credentials from your .env file
    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")
    host = os.getenv("POSTGRES_HOST")
    db = os.getenv("POSTGRES_DB")
    port = os.getenv("PORT")
    
    # Create the connection engine using SQLAlchemy
    connection_uri = f"postgresql://{user}:{password}@{host}:{port}/{db}"
    engine = create_engine(connection_uri)
    
    # Push to the table named "remote_job_leads"
    df.to_sql('remote_job_leads', engine, if_exists='replace', index=False)
    print("Transfer Complete!")



# RUN THE ETL PROCESS

# # Execute the pipeline functions
# if __name__ == "__main__":
#     # 1. Pull the data
#     raw_job_data = extract_jobs()
    
#     # 2. Clean the data
#     cleaned_df = transform_jobs(raw_job_data)
    
#     # 3. Store the data
#     load_to_db(cleaned_df)



# Run the pipeline
raw_data = extract_jobs()
clean_df = transform_jobs(raw_data)
load_to_db(clean_df)

# print(clean_df.head())
print(clean_df.head())
