import os
from dotenv import load_dotenv
from sqlalchemy.engine import URL

basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '.env'))


def _database_url():
    database_url = os.environ.get('DATABASE_URL')
    if database_url:
        return database_url

    return URL.create(
        drivername='mysql+pymysql',
        username=os.environ.get('MYSQL_USER', 'root'),
        password=os.environ.get('MYSQL_PASSWORD', ''),
        host=os.environ.get('MYSQL_HOST', 'localhost'),
        port=int(os.environ.get('MYSQL_PORT', '3306')),
        database=os.environ.get('MYSQL_DATABASE', 'portfolio_db'),
    ).render_as_string(hide_password=False)


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'sorna_balaji_default_secret_key_9981'

    SQLALCHEMY_DATABASE_URI = _database_url()
        
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME')
    ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD')