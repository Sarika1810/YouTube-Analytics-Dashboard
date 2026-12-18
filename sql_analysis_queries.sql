
-- YouTube Analytics 2027
-- SQL Data Analysis Queries

USE youtube_analytics_2027;

-- 1. Total Videos
SELECT COUNT(*) AS total_videos
FROM videos;

-- 2. Total Views
SELECT SUM(views) AS total_views
FROM videos;

-- 3. Total Likes
SELECT SUM(likes) AS total_likes
FROM videos;

-- 4. Total Dislikes
SELECT SUM(dislikes) AS total_dislikes
FROM videos;

-- 5. Total Comments
SELECT SUM(comment_count) AS total_comments
FROM videos;

-- 6. Top 10 Most Viewed Videos
SELECT title, channel_title, views
FROM videos
ORDER BY views DESC
LIMIT 10;

-- 7. Top 10 Channels by Views
SELECT channel_title, SUM(views) AS total_views
FROM videos
GROUP BY channel_title
ORDER BY total_views DESC
LIMIT 10;

-- 8. Category-wise Video Count
SELECT category_id, COUNT(*) AS total_videos
FROM videos
GROUP BY category_id
ORDER BY total_videos DESC;

-- 9. Average Views
SELECT AVG(views) AS average_views
FROM videos;

-- 10. Average Likes
SELECT AVG(likes) AS average_likes
FROM videos;
