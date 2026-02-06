FROM python:3.8.10
 
# Environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_DISABLE_PIP_VERSION_CHECK=1
 
# Set work directory
WORKDIR /app
 
# Install dependencies
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt
 
# Copy project files
COPY . /app/
 
EXPOSE 8030
