CREATE TABLE myapp_movie (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(200) NOT NULL,
    year INTEGER NOT NULL,
    description TEXT,
    image_url VARCHAR(200),
    rating DECIMAL(3,1) DEFAULT 0.0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE django_migrations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    app VARCHAR(255) NOT NULL,
    name VARCHAR(255) NOT NULL,
    applied DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO django_migrations (app, name, applied) VALUES ('myapp', '0001_initial', datetime('now'));
