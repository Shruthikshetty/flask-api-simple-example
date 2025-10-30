#This file will be the main entry point to start the application

from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run()