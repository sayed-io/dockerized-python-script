# FROM BASE IMAGE
FROM python:3.12-slim

# MAKE WORKING DIRECTORY
WORKDIR /app

# copy requirements
COPY requirements.txt .  

# INSTALL REQUIREMENTS
RUN pip install --no-cache-dir -r requirements.txt

# COPY SOURCE CODE
COPY process_data.py  .

CMD [ "python", "process_data.py" ]
