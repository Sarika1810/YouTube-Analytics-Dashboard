USE youtube_analytics_2027;

CREATE TABLE IF NOT EXISTS videos (
    record_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    video_id VARCHAR(30),
    trending_date DATE,
    title TEXT,
    channel_title VARCHAR(255),
    category_id INT,
    publish_time DATETIME,
    tags LONGTEXT,
    views BIGINT,
    likes BIGINT,
    dislikes BIGINT,
    comment_count BIGINT,
    thumbnail_link VARCHAR(500),
    comments_disabled BOOLEAN,
    ratings_disabled BOOLEAN,
    video_error_or_removed BOOLEAN,
    description LONGTEXT
);