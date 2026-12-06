
# Personal Book Manager

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)

## Description

Personal Book Manager is a simple book management application developed using Python.

## Features

- Add multiple books
- Display books
- Save books
- Load saved books
- Assign priority to books
- Support three priority levels: low, medium, high

## Requirements

- Python
- python-dotenv

## Installation

Install the required packages using:

```bash
pip install -r requirements.txt
```

## Environment Setup

Create a `.env` file in the project folder.

The `.env.example` file is a template that shows the required environment variables.

Add the following variable to your `.env` file:

```env
BOOK_MANAGER_ADMIN_PASSWORD=your_password_here
```

Replace `your_password_here` with your own password.

**Important:** Never upload `.env` to GitHub. Keep `.env.example` in the repository.

## Run the Program

The main file of the project is `main.py`.

Run the program using:

```bash
python main.py
```

## Screenshot

![Project Screenshot](images/screenshot.png)


## Book Priority

Each book can have one of three priority levels:

- **low**: Low priority
- **medium**: Medium priority
- **high**: High priority

The priority of each book is saved along with its name in the JSON file.


## Project Structure

```text
project/
├── main.py
├── books.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── images/
    └── screenshot.png
```

