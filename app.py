from flask import Flask, request, jsonify
from flask_mysql_connector import MySQL
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
CORS(app)

# ---------------- Database Configuration ----------------
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''   # if you have set a MySQL password, add it here
app.config['MYSQL_DATABASE'] = 'blog_api'

mysql = MySQL(app)

# ---------------- JWT Configuration ----------------
app.config['JWT_SECRET_KEY'] = 'your_secret_key_here'  # change this key
jwt = JWTManager(app)

# ---------------- USER REGISTER ----------------
@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    email = data.get('email')
    password = generate_password_hash(data.get('password'))

    cursor = mysql.connection.cursor()
    cursor.execute("INSERT INTO users (username, email, password) VALUES (%s, %s, %s)", (username, email, password))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"message": "User registered successfully"}), 201

# ---------------- USER LOGIN ----------------
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    cursor = mysql.connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
    user = cursor.fetchone()
    cursor.close()

    if not user or not check_password_hash(user['password'], password):
        return jsonify({"message": "Invalid credentials"}), 401

    token = create_access_token(identity=str(user['id']))
    return jsonify({"token": token}), 200

# ---------------- CREATE POST ----------------
@app.route('/posts', methods=['POST'])
@jwt_required()
def create_post():
    data = request.get_json()
    title = data.get('title')
    content = data.get('content')
    author_id = get_jwt_identity()

    cursor = mysql.connection.cursor()
    cursor.execute("INSERT INTO posts (title, content, author_id) VALUES (%s, %s, %s)", (title, content, author_id))
    mysql.connection.commit()
    cursor.close()

    return jsonify({"message": "Post created successfully"}), 201

# ---------------- GET ALL POSTS ----------------
@app.route('/posts', methods=['GET'])
def get_posts():
    cursor = mysql.connection.cursor(dictionary=True)
    cursor.execute("SELECT posts.*, users.username FROM posts JOIN users ON posts.author_id = users.id ORDER BY posts.id DESC")
    posts = cursor.fetchall()
    cursor.close()
    return jsonify(posts)

# ---------------- GET SINGLE POST ----------------
@app.route('/posts/<int:post_id>', methods=['GET'])
def get_post(post_id):
    cursor = mysql.connection.cursor(dictionary=True)
    cursor.execute("SELECT posts.*, users.username FROM posts JOIN users ON posts.author_id = users.id WHERE posts.id=%s", (post_id,))
    post = cursor.fetchone()
    cursor.close()
    if not post:
        return jsonify({"message": "Post not found"}), 404
    return jsonify(post)

# ---------------- UPDATE POST ----------------
@app.route('/posts/<int:post_id>', methods=['PUT'])
@jwt_required()
def update_post(post_id):
    author_id = get_jwt_identity()
    data = request.get_json()
    title = data.get('title')
    content = data.get('content')

    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM posts WHERE id=%s AND author_id=%s", (post_id, author_id))
    post = cursor.fetchone()
    if not post:
        cursor.close()
        return jsonify({"message": "Post not found or unauthorized"}), 404

    cursor.execute("UPDATE posts SET title=%s, content=%s WHERE id=%s", (title, content, post_id))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"message": "Post updated successfully"})

# ---------------- DELETE POST ----------------
@app.route('/posts/<int:post_id>', methods=['DELETE'])
@jwt_required()
def delete_post(post_id):
    author_id = get_jwt_identity()
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM posts WHERE id=%s AND author_id=%s", (post_id, author_id))
    post = cursor.fetchone()
    if not post:
        cursor.close()
        return jsonify({"message": "Post not found or unauthorized"}), 404

    cursor.execute("DELETE FROM posts WHERE id=%s", (post_id,))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"message": "Post deleted successfully"})

# ---------------- ADD COMMENT ----------------
@app.route('/comments', methods=['POST'])
@jwt_required()
def add_comment():
    data = request.get_json()
    post_id = data.get('post_id')
    content = data.get('content')
    author_id = get_jwt_identity()

    cursor = mysql.connection.cursor()
    cursor.execute("INSERT INTO comments (post_id, author_id, content) VALUES (%s, %s, %s)", (post_id, author_id, content))
    mysql.connection.commit()
    cursor.close()

    return jsonify({"message": "Comment added successfully"}), 201

# ---------------- GET COMMENTS FOR A POST ----------------
@app.route('/comments/<int:post_id>', methods=['GET'])
def get_comments(post_id):
    cursor = mysql.connection.cursor(dictionary=True)
    cursor.execute("SELECT comments.*, users.username FROM comments JOIN users ON comments.author_id = users.id WHERE post_id=%s", (post_id,))
    comments = cursor.fetchall()
    cursor.close()
    return jsonify(comments)

# ---------------- UPDATE COMMENT ----------------
@app.route('/comments/<int:comment_id>', methods=['PUT'])
@jwt_required()
def update_comment(comment_id):
    author_id = get_jwt_identity()
    data = request.get_json()
    content = data.get('content')

    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM comments WHERE id=%s AND author_id=%s", (comment_id, author_id))
    comment = cursor.fetchone()
    if not comment:
        cursor.close()
        return jsonify({"message": "Comment not found or unauthorized"}), 404

    cursor.execute("UPDATE comments SET content=%s WHERE id=%s", (content, comment_id))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"message": "Comment updated successfully"})

# ---------------- DELETE COMMENT ----------------
@app.route('/comments/<int:comment_id>', methods=['DELETE'])
@jwt_required()
def delete_comment(comment_id):
    author_id = get_jwt_identity()
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM comments WHERE id=%s AND author_id=%s", (comment_id, author_id))
    comment = cursor.fetchone()
    if not comment:
        cursor.close()
        return jsonify({"message": "Comment not found or unauthorized"}), 404

    cursor.execute("DELETE FROM comments WHERE id=%s", (comment_id,))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"message": "Comment deleted successfully"})

# ---------------- MAIN ----------------
if __name__ == '__main__':
    app.run(debug=True)
