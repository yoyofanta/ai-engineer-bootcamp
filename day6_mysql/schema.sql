CREATE DATABASE IF NOT EXISTS ai_demo;
USE ai_demo;

CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL,
    email VARCHAR(100),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE chat_sessions (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    title VARCHAR(100),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE chat_messages (
    id INT PRIMARY KEY AUTO_INCREMENT,
    session_id INT NOT NULL,
    user_id INT NOT NULL,
    role VARCHAR(20) NOT NULL,
    content TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE documents (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    file_name VARCHAR(255) NOT NULL,
    file_path VARCHAR(500) NOT NULL,
    status VARCHAR(20) DEFAULT 'uploaded',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO users (username, email)
VALUES ('yoyo', 'yoyo@example.com');

INSERT INTO chat_messages (user_id, role, content)
VALUES (1, 'user', '你好，请介绍一下 FastAPI');

INSERT INTO chat_messages (user_id, role, content)
VALUES (1, 'assistant', 'FastAPI 是一个用于构建 API 的 Python 框架');

INSERT INTO documents (user_id, file_name, file_path, status)
VALUES (1, 'python_intro.pdf', '/files/python_intro.pdf', 'uploaded');

SELECT * FROM users;

SELECT * FROM chat_messages
WHERE user_id = 1;

SELECT * FROM chat_messages
WHERE role = 'assistant';

UPDATE documents
SET status = 'processed'
WHERE id = 1;