🌟 Objective

To develop a RESTful API for a blog application that allows users to create, read, update, and delete blog posts, as well as manage comments.
This project demonstrates CRUD operations, user authentication (JWT), and database integration using Flask and MySQL.

🧩 Features:
👤 User Registration & Login (JWT-based authentication)
✍️ Create, Read, Update, and Delete Blog Posts
💬 Manage Comments (Add, View, Update, Delete)
🔒 Role-based Access (only authenticated users can modify content)
⚙️ Validation and error handling for all endpoints


🗂️ Technologies Used:

| Category             | Technology            |
| -------------------- | --------------------- |
| Programming Language | Python                |
| Framework            | Flask                 |
| Database             | MySQL                 |
| Authentication       | JWT (JSON Web Tokens) |
| API Testing Tool     | Postman               |
| Version Control      | Git & GitHub          |


🧱 Database Schema:

Users Table
| Column   | Type     | Description        |
| -------- | -------- | ------------------ |
| id       | INT (PK) | Unique user ID     |
| username | VARCHAR  | User name          |
| email    | VARCHAR  | User email         |
| password | VARCHAR  | Encrypted password |


Posts Table
| Column     | Type     | Description                     |
| ---------- | -------- | ------------------------------- |
| id         | INT (PK) | Unique post ID                  |
| title      | VARCHAR  | Post title                      |
| content    | TEXT     | Post content                    |
| author_id  | INT (FK) | ID of user who created the post |
| created_at | DATETIME | Post creation time              |
| updated_at | DATETIME | Last update time                |

Comments Table
| Column     | Type     | Description           |
| ---------- | -------- | --------------------- |
| id         | INT (PK) | Unique comment ID     |
| post_id    | INT (FK) | Associated post ID    |
| content    | TEXT     | Comment content       |
| author_id  | INT (FK) | ID of comment author  |
| created_at | DATETIME | Comment creation time |

🚀 API Endpoints
🧍 User Authentication
| Method | Endpoint    | Description                    |
| ------ | ----------- | ------------------------------ |
| `POST` | `/register` | Register a new user            |
| `POST` | `/login`    | Authenticate and get JWT token |

📰 Blog Posts
| Method   | Endpoint      | Description       |
| -------- | ------------- | ----------------- |
| `POST`   | `/posts`      | Create a new post |
| `GET`    | `/posts`      | View all posts    |
| `GET`    | `/posts/<id>` | View single post  |
| `PUT`    | `/posts/<id>` | Update a post     |
| `DELETE` | `/posts/<id>` | Delete a post     |

💬 Comments
| Method   | Endpoint                 | Description                  |
| -------- | ------------------------ | ---------------------------- |
| `POST`   | `/comments`              | Add a comment                |
| `GET`    | `/comments?post_id=<id>` | View all comments for a post |
| `GET`    | `/comments/<id>`         | View a specific comment      |
| `PUT`    | `/comments/<id>`         | Update a comment             |
| `DELETE` | `/comments/<id>`         | Delete a comment             |


🧪 How to Run the Project:
1️⃣ Clone the Repository
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>

2️⃣ Install Dependencies
pip install flask flask_sqlalchemy flask_jwt_extended

3️⃣ Run the Application
python app.py


4️⃣ Test Using Postman:
Use the following URL structure:
http://127.0.0.1:5000/

🧾 Deliverables:
✅ Fully functional RESTful API for blog posts and comments
✅ Database schema and setup
✅ Authentication using JWT
✅ Postman API documentation (API_Documentation.txt)
✅ GitHub repository with complete code

👩‍💻 Developer:
Divyashri Nayak,
Full Stack Developer Intern
